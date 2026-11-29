<div align="center">

<img src="assets/studyos-banner.svg" alt="StudyOS — Plan Smarter. Study Better." width="100%"/>

<img src="assets/studyos-logo.svg" alt="StudyOS app icon" width="120"/>

# StudyOS Android

**Smart study planning · Focus sessions · Academic productivity**

An Android companion for StudyOS, designed to help students organize study time and stay focused on their academic goals.

[Android source](StudyOSAndroidSource.zip) · [Build workflow](.github/workflows/build-studyos-android.yml)

</div>

---

## Project documentation

- [Changelog](CHANGELOG.md)
- [Contributing guidelines](CONTRIBUTING.md)

## Overview

StudyOS brings study planning and productivity tools into an Android app experience. The Android project is currently distributed as a source ZIP, with GitHub Actions configured to build a debug APK.

## Project

- **Platform:** Android
- **Build automation:** GitHub Actions
- **Source package:** `StudyOSAndroidSource.zip`
- **APK workflow:** Manual run or source/workflow update

## Build the APK

1. Open the repository's **Actions** tab.
2. Select **Build StudyOS Android APK**.
3. Choose **Run workflow** and start the workflow on the default branch.
4. When the workflow finishes successfully, open its run page and download the `StudyOS-Android-APK` artifact.

The workflow currently builds a **debug APK**. It is not a signed production release.

## Build from source

Download `StudyOSAndroidSource.zip`, extract it, and open the extracted Android project in Android Studio. You can also use Gradle to assemble a debug build if your Android SDK and Java setup meet the project's requirements.

## Roadmap

- [ ] Improve repository documentation and visuals
- [ ] Verify and document Android features
- [ ] Test installation and behavior on supported devices
- [ ] Improve build workflow and release packaging
- [ ] Publish a verified APK release

## Notes

This repository is a work in progress. Features, compatibility, and release status may change as development continues. Please check the latest workflow run before using a generated APK.

---

<div align="center">

*Plan Smarter. Study Better.*

</div>
