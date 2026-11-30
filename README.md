<div align="center">

<img src="assets/studyos-banner.svg" alt="StudyOS — Plan Smarter. Study Better." width="100%"/>

<img src="assets/studyos-logo.svg" alt="StudyOS app icon" width="120"/>

# StudyOS

**برنامه‌ریزی هوشمند مطالعه · تمرکز · بهره‌وری آموزشی**

**Smart Study Planning · Focus · Academic Productivity**

یک دستیار برای برنامه‌ریزی مطالعه، مدیریت زمان و پیگیری پیشرفت؛ در وب، ویندوز و اندروید.

An all-in-one study planner for organizing study sessions, managing time, and tracking progress across Web, Windows, and Android.

</div>

---

## 🌐 نسخه وب | Web App

**استفاده آنلاین از StudyOS، بدون نیاز به نصب:**

[**ورود به StudyOS Web →**](https://studyosplanner.pages.dev/)

Access StudyOS directly in your browser—no installation required.

## 📱 نسخه اندروید | Android

نسخه اندروید برای استفاده روی گوشی و تبلت.

Android build for phones and tablets.

**ساخت APK از GitHub Actions:**
1. وارد تب **Actions** شوید.
2. Workflow با نام **Build StudyOS Android APK** را انتخاب کنید.
3. روی **Run workflow** بزنید و پس از پایان، Artifact با نام `StudyOS-Android-APK` را دریافت کنید.

**Build the APK using GitHub Actions:**
1. Open **Actions**.
2. Select **Build StudyOS Android APK**.
3. Run the workflow and download the `StudyOS-Android-APK` artifact.

## 🖥️ نسخه ویندوز | Windows Desktop

نسخه دسکتاپ قابل حمل (Portable)؛ ساخت فایل اجرایی توسط GitHub Actions انجام می‌شود و به نصب ابزارهای ساخت روی کامپیوتر شما نیاز ندارد.

Portable Windows desktop build, packaged by GitHub Actions without requiring build tools on your own computer.

**ساخت نسخه ویندوز | Build Windows Portable:**
1. بسته سورس ویندوز را در فایل `StudyOSWindowsSource.zip` قرار دهید (طبق راهنمای راه‌اندازی ویندوز).
2. در **Actions**، Workflow با نام **Build StudyOS Windows Portable** را انتخاب کنید.
3. روی **Run workflow** بزنید و Artifact نسخه ویندوز را دریافت کنید.

## 📦 ساختار ریپازیتوری | Repository Structure

- `StudyOSAndroidSource.zip` — سورس پروژه اندروید | Android source bundle
- `StudyOSWindowsSource.zip` — سورس دسکتاپ ویندوز | Windows desktop source bundle
- `assets/` — لوگو و بنر پروژه | Project logo and banner
- `.github/workflows/build-studyos-android.yml` — ساخت APK اندروید | Android APK workflow
- `.github/workflows/build-studyos-windows.yml` — ساخت نسخه Portable ویندوز | Windows portable workflow

نسخه وب در حال حاضر از طریق وب‌سایت رسمی StudyOS ارائه می‌شود و سورس آن در این ریپازیتوری قرار نگرفته است.

The web app is currently hosted separately; its source is not included in this repository.

## ✨ امکانات کلی | Highlights

- برنامه‌ریزی و سازمان‌دهی مطالعه | Study planning and organization
- مدیریت زمان و جلسات تمرکز | Time management and focus sessions
- پیگیری روند و پیشرفت تحصیلی | Study progress tracking
- دسترسی از وب، ویندوز و اندروید | Web, Windows, and Android access

## ⚠️ وضعیت پروژه | Project Status

ساخت اندروید و ویندوز از طریق Workflowهای مستقل انجام می‌شود. خروجی ویندوز هنوز نیازمند آزمایش روی دستگاه واقعی است؛ بنابراین تا زمان تست، آن را نسخه آزمایشی در نظر بگیرید.

Android and Windows builds use independent workflows. The Windows package should be tested on a real Windows device before being considered a verified release.
