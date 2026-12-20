# 🤝 Contributing to HashSignCheck

Thank you for considering a contribution! Bug reports, documentation updates, translation fixes, accessibility improvements, and code changes are welcome.

## 🧭 Before you start

1. Check existing issues and pull requests to avoid duplicate work.
2. For a large change, open an issue first to discuss the approach.
3. Keep changes focused and explain the user benefit.
4. Do not submit code, icons, fonts, screenshots, or other assets unless you have the rights to contribute them.

## 🧪 Local checks

```powershell
python -m unittest discover -s tests -v
python src/hashsigncheck.py
```

For a Windows executable build:

```powershell
python -m pip install -r requirements-build.txt
python -m PyInstaller --clean --noconfirm --onefile --windowed --name HashSignCheck --icon assets\hashsigncheck.ico src\hashsigncheck.py
```

## 🌐 Translation contributions

- English (`en`) is the source language and default interface language.
- Vietnamese (`vi`) must remain available.
- Add or improve language strings in the `TEXT` dictionary in `src/hashsigncheck.py`.
- Preserve format placeholders such as `{count}`, `{error}`, `{path}`, and `{version}`.
- Keep security wording accurate; do not describe a matching hash or valid signature as proof that a file is safe.

## 📦 Pull requests

Please include:

- A clear summary of the change.
- The reason for the change.
- Test results, or a note explaining why testing was not possible.
- Screenshots for visible UI changes, when useful.

By intentionally submitting a contribution, you confirm that you have the right to submit it and agree to the contribution terms in [LICENSE](LICENSE). Do not include third-party material without compatible permission and attribution.

## 💙 Support

Stars, constructive feedback, translations, issue triage, and voluntary sponsorship are appreciated. Financial support is optional and is never required to use the official application for permitted personal purposes.
