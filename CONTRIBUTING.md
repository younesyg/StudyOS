# Contributing to StudyOS Android

Thanks for helping improve StudyOS Android.

## Development principles

- Keep changes scoped and explain their purpose.
- Do not claim features are implemented unless they have been verified in the source or on-device.
- Preserve the existing Android build workflow unless a build-system change is explicitly intended.
- Keep secrets, signing keys, passwords, tokens, and private configuration out of Git.
- Test changes before marking them complete.

## Android source updates

1. Review the current Android source and relevant project configuration.
2. Make a focused change.
3. Build and test the app where possible.
4. Record user-visible changes in `CHANGELOG.md`.
5. Update documentation if build or setup steps change.

## APK workflow

The repository's GitHub Actions workflow builds a debug APK. It can be started manually from the Actions tab. The generated artifact is temporary and has a limited retention period; it is not a permanent release.

## Pull requests and commits

Use descriptive commit messages. Include a short summary of what changed, how it was tested, and any known limitations.
