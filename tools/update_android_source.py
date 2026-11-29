from pathlib import Path
import re
import sys

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
ASSETS = ROOT / 'app/src/main/assets'

# 1) Remove the Android-only Study Space implementation and its startup hook.
html_path = ASSETS / 'index.html'
html = html_path.read_text(encoding='utf-8')
start_marker = '<script>\n\n/* StudyOS 11.12 — local-first Study Workspace */'
end_marker = 'window.addEventListener("DOMContentLoaded",()=>{try{wsInit()}catch(e){console.warn("Workspace init",e)}});\n</script>'
if start_marker not in html or end_marker not in html:
    raise SystemExit('Could not locate the Android Study Space script block; refusing to patch.')
start = html.index(start_marker)
end = html.index(end_marker, start) + len(end_marker)
html = html[:start] + '<!-- Android build: Study Space implementation intentionally excluded. -->' + html[end:]
html = html.replace("if(id==='workspace')id='dashboard';", '')
html = html.replace(",workspace:['فضای مطالعه','منابع، فایل‌ها و یادداشت‌های مطالعه']", '')

# 2) Give the AI planner the exact requested planning window, not a 7-day snapshot by default.
old = "function studyContextForAI(){\n const now=new Date(),today=localDateKey(now),rules=currentPlannerRules();"
new = "function studyContextForAI(windowOverride=null){\n const now=new Date(),today=localDateKey(now),rules=currentPlannerRules();\n const planStart=windowOverride?.start||today;\n const planDays=Math.max(1,Math.min(30,Number(windowOverride?.days)||rules.horizonDays));"
if old not in html:
    raise SystemExit('Could not locate studyContextForAI declaration.')
html = html.replace(old, new, 1)
old = "todayISO:today,todayJalali:formatJalaliDate(today,{year:'numeric',month:'long',day:'numeric'}),todayWeekday:weekdayFa(today),dateGuide:dateGuideForAI(today,rules.horizonDays)"
new = "todayISO:today,todayJalali:formatJalaliDate(today,{year:'numeric',month:'long',day:'numeric'}),todayWeekday:weekdayFa(today),requestedPlanWindow:{startISO:planStart,days:planDays},dateGuide:dateGuideForAI(planStart,planDays)"
if old not in html:
    raise SystemExit('Could not locate AI date guide snapshot.')
html = html.replace(old, new, 1)
old = "reviewHours:rules.reviewHours,horizonDays:rules.horizonDays,sortMode:rules.sortMode,plannerStyle:rules.plannerStyle,dailyCapacityOverrides:rules.dailyCapacityOverrides||{},dailyCapacityByDate:capacityMapForRange(today,rules.horizonDays,rules.availableHours,rules.dailyCapacityOverrides||{}),dailyCourseConstraints:rules.dailyCourseConstraints||{}"
new = "reviewHours:rules.reviewHours,horizonDays:planDays,sortMode:rules.sortMode,plannerStyle:rules.plannerStyle,dailyCapacityOverrides:rules.dailyCapacityOverrides||{},dailyCapacityByDate:capacityMapForRange(planStart,planDays,rules.availableHours,rules.dailyCapacityOverrides||{}),dailyCourseConstraints:rules.dailyCourseConstraints||{}"
if old not in html:
    raise SystemExit('Could not locate AI planner settings snapshot.')
html = html.replace(old, new, 1)
old = "const contextSnapshot=category==='action'?studyContextForAI():null;const studyContext=category==='data'?studyContextForAI():null;"
new = "const requestedWindow=category==='action'?aiRequestedPlanWindow(q,currentPlannerRules()):null;const contextSnapshot=category==='action'?studyContextForAI(requestedWindow):null;const studyContext=category==='data'?studyContextForAI():null;"
if old not in html:
    raise SystemExit('Could not locate AI context snapshot call site.')
html = html.replace(old, new, 1)
old = "افق horizonDays یعنی کل بازه از todayISO تا todayISO + horizonDays - 1؛ برنامه باید برای همه روزهای دارای ظرفیت مثبت در dateGuide جلسه داشته باشد"
new = "بازه دقیق درخواست را از requestedPlanWindow.startISO و requestedPlanWindow.days بخوان؛ dateGuide و dailyCapacityByDate دقیقاً برای همین بازه ساخته شده‌اند. اگر requestedPlanWindow موجود نبود، از todayISO و settings.horizonDays استفاده کن؛ برنامه باید برای همه روزهای دارای ظرفیت مثبت در dateGuide جلسه داشته باشد"
if old not in html:
    raise SystemExit('Could not locate AI planning-window instruction.')
html = html.replace(old, new, 1)

old = r"function aiRequestedPlanWindow(query,rules){const today=localDateKey(new Date()),q=String(query||'').replace(/\u200c/g,'');const m=q.match(/(\d{1,2}|[۰-۹]{1,2})\s*(?:روز|days?)/i);if(m)return{start:today,days:Math.max(1,Math.min(30,Number(normalizeDigits(m[1]))))};const hasToday=/امروز|\btoday\b/i.test(q),hasTomorrow=/فردا|\btomorrow\b/i.test(q);if(hasToday&&hasTomorrow)return{start:today,days:2};if(hasTomorrow&&!hasToday)return{start:addISODays(today,1),days:1};if(hasToday&&!hasTomorrow)return{start:today,days:1};return{start:today,days:rules.horizonDays};}"
new = r"function aiRequestedPlanWindow(query,rules){const today=localDateKey(new Date()),q=String(query||'').replace(/\u200c/g,'');const m=q.match(/(\d{1,2}|[۰-۹]{1,2})\s*(?:روز|days?)/i);let requestedDays=m?Number(normalizeDigits(m[1])):null;if(!requestedDays){const words={'بیست و نه':29,'بیست و هشت':28,'بیست و هفت':27,'بیست و شش':26,'بیست و پنج':25,'بیست و چهار':24,'بیست و سه':23,'بیست و دو':22,'بیست و یک':21,'بیست':20,'نوزده':19,'هجده':18,'هفده':17,'شانزده':16,'پانزده':15,'چهارده':14,'سیزده':13,'دوازده':12,'یازده':11,'ده':10,'نه':9,'هشت':8,'هفت':7,'شش':6,'پنج':5,'چهار':4,'سه':3,'دو':2,'یک':1,'اول':1};for(const [word,count] of Object.entries(words)){if(new RegExp(word+'\\s*روز').test(q)){requestedDays=count;break;}}}if(requestedDays)return{start:today,days:Math.max(1,Math.min(30,requestedDays))};const hasToday=/امروز|\btoday\b/i.test(q),hasTomorrow=/فردا|\btomorrow\b/i.test(q);if(hasToday&&hasTomorrow)return{start:today,days:2};if(hasTomorrow&&!hasToday)return{start:addISODays(today,1),days:1};if(hasToday&&!hasTomorrow)return{start:today,days:1};return{start:today,days:rules.horizonDays};}"
if old not in html:
    raise SystemExit('Could not locate AI request-window parser.')
html = html.replace(old, new, 1)

# 3) Do not silently replace a failed AI plan with the local rule engine, which cannot
# understand arbitrary natural-language day/course restrictions.
old = "if(!action&&isExplicitPlanBuildRequest(q)&&!/[؟?]/.test(answer)&&!/ابهام|مشخص کن|کدام روز|چه ساعتی|ترجیح می.?دهی/.test(answer)){window.__studyOSLastPlanRequest=q;const localDraft=buildLocalAIPlanProposal();if(localDraft){action=localDraft;answer='پیش‌نویس برنامه بر اساس اطلاعات فعلی StudyOS آماده شد. این برنامه هنوز ذخیره نشده و می‌توانی جلسه‌ها را ویرایش یا حذف کنی.';}}"
new = "if(!action&&isExplicitPlanBuildRequest(q)&&!/[؟?]/.test(answer)&&!/ابهام|مشخص کن|کدام روز|چه ساعتی|ترجیح می.?دهی/.test(answer)){answer='مدل نتوانست پیش‌نویس ساختاریافته و قابل‌اعتبارسنجی تولید کند؛ برای جلوگیری از نادیده‌گرفتن محدودیت‌های متنی تو، برنامه جایگزین خودکار نساختم. لطفاً دوباره تلاش کن یا محدودیت‌ها را روشن‌تر بنویس.';}"
if old not in html:
    raise SystemExit('Could not locate local AI fallback block.')
html = html.replace(old, new, 1)

# Remove now-unused local fallback function.
start_marker = 'function buildLocalAIPlanProposal(){'
if start_marker in html:
    start = html.index(start_marker)
    next_marker = '\nfunction '
    end = html.find(next_marker, start + len(start_marker))
    if end < 0:
        raise SystemExit('Could not find end of local AI fallback function.')
    html = html[:start] + html[end+1:]

# 4) Validate AI output against the configured block length and number of blocks/day.
start_marker = 'function validateAIPlan(action){'
end_marker = '\nfunction applyAiPlanDirect(action)'
if start_marker not in html or end_marker not in html:
    raise SystemExit('Could not locate AI plan validator.')
start = html.index(start_marker)
end = html.index(end_marker, start)
validator = '''function validateAIPlan(action){
 const errors=[];
 const tasks=action?.tasks;
 if(!Array.isArray(tasks)||!tasks.length||tasks.length>100)return{ok:false,errors:['فهرست جلسه‌ها خالی یا بیش از ۱۰۰ مورد است.']};
 const courses=new Map(data.courses.map(c=>[String(c.id),c]));
 const rules=currentPlannerRules();
 const windowInfo=aiRequestedPlanWindow(window.__studyOSLastPlanRequest||'',rules);
 const guide=dateGuideForAI(windowInfo.start,windowInfo.days);
 const windowEnd=guide[guide.length-1]?.dateISO;
 const dailyTotals={},dailyCounts={};
 tasks.forEach((t,i)=>{
  const c=courses.get(String(t.courseId));
  if(!c){errors.push(`جلسه ${i+1}: شناسه درس معتبر نیست`);return;}
  const date=String(t.date||'');
  const validDate=/^\\d{4}-\\d{2}-\\d{2}$/.test(date)&&!Number.isNaN(new Date(date+'T12:00:00').getTime());
  if(!validDate)errors.push(`جلسه ${i+1}: تاریخ معتبر نیست`);
  else{
   if(date<windowInfo.start||date>windowEnd)errors.push(`جلسه ${i+1}: تاریخ خارج از افق درخواست است`);
   if(c.exam&&date>c.exam)errors.push(`جلسه ${i+1}: تاریخ بعد از امتحان درس است`);
   if(!courseAllowedOnDate(c.id,date))errors.push(`جلسه ${i+1}: درس «${c.name}» با محدودیت‌های همان روز مجاز نیست`);
   dailyCounts[date]=(dailyCounts[date]||0)+1;
  }
  const hours=Number(t.hours);
  if(!Number.isFinite(hours)||hours<=0||hours>18)errors.push(`جلسه ${i+1}: مدت مطالعه نامعتبر است`);
  else{
   if(hours>rules.blockHours+.001)errors.push(`جلسه ${i+1}: مدت ${hours} ساعت از سقف ${rules.blockHours} ساعت برای هر بلوک بیشتر است`);
   if(validDate)dailyTotals[date]=(dailyTotals[date]||0)+hours;
  }
  if(t.topicId!=null){
   const topic=(c.topics||[]).find(x=>String(x.id)===String(t.topicId));
   if(!topic||topic.status==='done'||topic.name!==t.topic)errors.push(`جلسه ${i+1}: مبحث با شناسه واقعی تطابق ندارد یا تکمیل شده است`);
  }else if((c.topics||[]).length){
   errors.push(`جلسه ${i+1}: برای این درس باید مبحث واقعی انتخاب شود`);
  }
 });
 Object.entries(dailyTotals).forEach(([date,total])=>{
  const cap=capacityForDate(date,rules.availableHours,rules.dailyCapacityOverrides||{});
  if(total>cap+.001)errors.push(`مجموع برنامه روز ${formatJalaliDate(date)} برابر ${total.toFixed(2)} ساعت است و از ظرفیت ${cap} ساعته بیشتر می‌شود.`);
 });
 Object.entries(dailyCounts).forEach(([date,count])=>{
  if(count>rules.blocksPerDay)errors.push(`تعداد بلوک‌های روز ${formatJalaliDate(date)} (${count}) از سقف ${rules.blocksPerDay} بلوک بیشتر است.`);
 });
 const covered=new Set(tasks.map(t=>t.date));
 const missing=guide.filter(d=>capacityForDate(d.dateISO,rules.availableHours,rules.dailyCapacityOverrides||{})>0&&aiHasEligibleCourseOnDate(d.dateISO)&&!covered.has(d.dateISO));
 if(missing.length&&aiPlanHasRemainingWork(tasks))errors.push(`افق برنامه کامل نیست؛ روزهای پوشش‌نیافته: ${missing.map(d=>formatJalaliDate(d.dateISO)).join('، ')}.`);
 return{ok:errors.length===0,errors};
}'''
html = html[:start] + validator + html[end:]
needle = "   aiPendingAction=normalized.action;action=normalized.action;if(activeConversation){activeConversation.aiDraft=JSON.parse(JSON.stringify(action));persistActiveConversation().catch(e=>console.warn('AI draft persistence failed',e));}"
replacement = """   const verified=validateAIPlan(normalized.action);if(!verified.ok){host.insertAdjacentHTML('beforeend',`<div class="logitem ai-error"><b>برنامه AI با محدودیت‌های فعلی سازگار نیست</b><br>${esc(verified.errors.join('؛ '))}</div>`);aiPendingAction=null;return;}
   aiPendingAction=normalized.action;action=normalized.action;if(activeConversation){activeConversation.aiDraft=JSON.parse(JSON.stringify(action));persistActiveConversation().catch(e=>console.warn('AI draft persistence failed',e));}"""
if needle not in html:
    raise SystemExit('Could not locate showAiAction normalized plan block.')
html = html.replace(needle, replacement, 1)

html_path.write_text(html, encoding='utf-8')

# 5) Align cache and documentation with the bundled 11.29 Android build.
sw_path = ASSETS / 'sw.js'
sw = sw_path.read_text(encoding='utf-8')
sw = sw.replace('StudyOS 11.27', 'StudyOS 11.29').replace('studyos-local-v11.27', 'studyos-local-v11.29')
sw_path.write_text(sw, encoding='utf-8')

readme_path = ASSETS / 'README_STUDYOS_11_FA.md'
readme_path.write_text('''# StudyOS 11.29 — Android Local Edition

این بسته، نسخهٔ محلی StudyOS برای اندروید است. اطلاعات در حافظهٔ محلی همین دستگاه نگهداری می‌شوند و برای داده‌های اصلی به Supabase نیاز نیست.

## امکانات
- مدیریت درس‌ها، مباحث، امتحان‌ها و اولویت‌ها
- برنامه‌ریز خودکار و برنامه‌ریز هوشمند مبتنی بر دستورهای متنی
- برنامه‌ریز دستی و تقویم هفتگی
- پومودوروی مستقل و ثبت جلسات تمرکز
- گزارش عملکرد و پشتیبان‌گیری از داده‌ها
- تنظیمات ظاهری و شخصی‌سازی

## تفاوت نسخهٔ اندروید
قابلیت «فضای مطالعه» در نسخهٔ اندروید ارائه نمی‌شود. این تغییر فقط مخصوص بستهٔ اندروید است و فایل‌های نسخهٔ وب را تغییر نمی‌دهد.

## نگهداری داده‌ها
اطلاعات برنامه در ذخیره‌ساز محلی WebView نگهداری می‌شوند. حذف داده‌های برنامه یا پاک‌کردن حافظهٔ آن می‌تواند اطلاعات محلی را حذف کند؛ از بخش تنظیمات به‌طور منظم فایل پشتیبان JSON تهیه کن و آن را در محل امنی نگه دار.

## قابلیت‌های نیازمند اینترنت
ارتباط با دستیار هوشمند و بازکردن سرویس‌های بیرونی به اینترنت نیاز دارند. سایر داده‌های اصلی برنامه به‌صورت محلی نگهداری می‌شوند.

## وضعیت آزمون
ساخت APK در GitHub Actions بررسی شده است. آزمون نصب و رفتار روی دستگاه واقعی باید جداگانه انجام شود.
''', encoding='utf-8')

changelog_path = ASSETS / 'CHANGELOG_11.29_FA.txt'
changelog = changelog_path.read_text(encoding='utf-8')
changelog = changelog.replace('The APK has not yet been built or device-tested.', 'The APK build was validated with GitHub Actions; physical-device testing is still pending.')
changelog = changelog.replace('APK هنوز ساخته یا روی دستگاه آزمایش نشده است.', 'ساخت APK با GitHub Actions با موفقیت بررسی شده است؛ آزمون روی دستگاه واقعی همچنان باقی است.')
changelog += '''\n\nAndroid-only maintenance:\n- Remove the unused Study Space implementation from the Android package without changing the web version.\n- Align the Service Worker cache and Android documentation with version 11.29.\n- Build the AI planning context for the exact requested date range.\n- Reject AI drafts that exceed configured daily block count or per-block duration.\n- Do not silently substitute a generic local plan when an AI draft cannot be validated.\n- Enable Android's system file picker for restoring a JSON backup.\n'''
changelog_path.write_text(changelog, encoding='utf-8')

# 6) Enable the system file picker for the existing JSON backup restore input.
activity_path = ROOT / 'app/src/main/java/com/studyos/local/MainActivity.java'
activity = activity_path.read_text(encoding='utf-8')
activity = activity.replace('import android.webkit.WebViewClient;\n', 'import android.webkit.WebViewClient;\nimport android.webkit.WebChromeClient;\nimport android.webkit.ValueCallback;\n')
activity = activity.replace('    private WebView webView;\n', '    private WebView webView;\n    private ValueCallback<Uri[]> fileChooserCallback;\n    private static final int FILE_CHOOSER_REQUEST_CODE = 2101;\n')
needle = '        webView.setWebViewClient(new WebViewClientCompat() {'
if needle not in activity:
    raise SystemExit('Could not locate WebViewClient setup.')
activity = activity.replace(needle, '''        webView.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileChooserCallback != null) fileChooserCallback.onReceiveValue(null);
                fileChooserCallback = callback;
                try {
                    startActivityForResult(params.createIntent(), FILE_CHOOSER_REQUEST_CODE);
                    return true;
                } catch (Exception error) {
                    fileChooserCallback = null;
                    callback.onReceiveValue(null);
                    return false;
                }
            }
        });
        webView.setWebViewClient(new WebViewClientCompat() {''', 1)
needle = '    @Override public void onBackPressed() {'
if needle not in activity:
    raise SystemExit('Could not locate onBackPressed method.')
activity = activity.replace(needle, '''    @Override protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == FILE_CHOOSER_REQUEST_CODE && fileChooserCallback != null) {
            Uri[] results = WebChromeClient.FileChooserParams.parseResult(resultCode, data);
            fileChooserCallback.onReceiveValue(results);
            fileChooserCallback = null;
        }
    }
    @Override protected void onDestroy() {
        if (fileChooserCallback != null) {
            fileChooserCallback.onReceiveValue(null);
            fileChooserCallback = null;
        }
        super.onDestroy();
    }
    @Override public void onBackPressed() {''', 1)
activity_path.write_text(activity, encoding='utf-8')

print('Android source patch applied successfully.')
