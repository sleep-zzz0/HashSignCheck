# 📜 Changelog

All notable changes to HashSignCheck are recorded here.

## [1.0.0] — Unreleased

### ✨ Added
- English-first interface with seven selectable languages: English, Vietnamese, Spanish, French, German, Japanese, and Simplified Chinese.
- Redesigned dark desktop interface, emoji-enhanced labels, and custom application icon.
- Per-algorithm selection and single-pass multi-hash calculation.
- Live progress reporting for background hash calculation.
- JSON report export with file metadata, fingerprints, and signature inspection data.
- File metadata panel and quick open-folder action.
- Dedicated Hash Studio and Signature Inspector workspaces.
- GitHub Actions workflows for tests, Windows EXE artifacts, and tagged releases.
- Custom Personal Use & Community Support License (PUCSL v1.0).

### 🔧 Improved
- Centralized translation dictionary with English fallback.
- Better background task handling and stale-task invalidation.
- Expanded unit tests for selected algorithms, progress, empty files, and byte formatting.
- Updated README, Vietnamese README, security policy, and contribution guide.

### 🔐 Security notes
- Hash calculation remains local; no file content uploads or analytics are included.
- Authenticode inspection relies on Windows PowerShell and the local Windows trust configuration.
