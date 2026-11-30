# Contributing to StudyOS

Thanks for your interest in improving StudyOS.

## Development principles

- Keep changes scoped and explain their purpose.
- Do not claim features are implemented unless verified in source or on-device.
- Preserve platform-specific workflows unless a build-system change is intended.
- Keep secrets, signing keys, passwords, tokens, and private configuration out of Git.
- Test changes before marking them complete, and clearly state testing limitations.

## Platform source updates

1. Review the current source and relevant platform configuration.
2. Make a focused change and consider Web, Windows (Tauri/WebView2), and Android impacts.
3. Build and test the affected platform where possible.
4. Record confirmed user-visible release changes in `CHANGELOG.md`.
5. Update setup and security documentation when instructions or behavior change.

## Build workflows

GitHub Actions provides separate Android and Windows build workflows. Workflow artifacts are temporary and have retention limits; release assets are published only according to each workflow's trigger and configuration. Read the relevant workflow before relying on a particular artifact or release.

## Pull requests and commits

Use descriptive commit messages. Include a short summary, how the change was tested, and any known limitations. Avoid submitting secrets or user data in logs, screenshots, test fixtures, or commit history.
