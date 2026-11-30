<div align="center">

<img src="assets/studyos-banner.svg" alt="StudyOS — Plan Smarter. Study Better." width="100%"/>

<img src="assets/studyos-logo.svg" alt="StudyOS app icon" width="120"/>

# StudyOS

**Study planning · Focus sessions · Academic productivity**

One repository for StudyOS Android and Windows desktop builds.

</div>

---

## Downloads / Builds

### Android APK
1. Open **Actions**.
2. Select **Build StudyOS Android APK**.
3. Run workflow and download artifact `StudyOS-Android-APK`.

### Windows Portable EXE
The Windows build is created by GitHub Actions on a hosted Windows runner. No Windows build tools are required on your computer.

**Setup (one time):**
- Upload the provided Windows source bundle to `windows/StudyOSWindowsSource.zip` (see Windows bundle setup notes).
- Open **Actions → Build StudyOS Windows Portable** and select **Run workflow**.

The workflow artifact is named `StudyOS-Windows-Portable-11.37` and contains the portable executable.

## Source layout

- `StudyOSAndroidSource.zip`: Android project source used by the APK workflow
- `windows/StudyOSWindowsSource.zip`: Electron desktop source bundle (uploaded once)
- `.github/workflows/build-studyos-android.yml`: Android build
- `.github/workflows/build-studyos-windows.yml`: Windows portable build

## Notes

The Android and Windows build workflows are independent. The Windows packaging is a first pass and must be tested on a real Windows machine before it is treated as a verified release.
