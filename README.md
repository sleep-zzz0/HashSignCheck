<div align="center">

WARNING: THIS APP IS STILL IN THE DEMO PHASE. IF YOU WANT THE FULL EXPERIENCE, [CLICK HERE](https://github.com/sleep-zzz0/HashSignCheck/issues) AND SUBMIT A REQUEST—I’LL SEE EVERYTHING!

# ◈ HashSignCheck
### 🔐 File Integrity  ·  🛡️ Digital Signature Intelligence  ·  ✨ Local-First Security

[![Windows](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6?style=for-the-badge&logo=windows)](https://www.microsoft.com/windows)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Build](https://img.shields.io/github/actions/workflow/status/YOUR-GITHUB-USERNAME/HashSignCheck/build-windows.yml?branch=main&style=for-the-badge&logo=githubactions&label=Windows%20Build)](https://github.com/YOUR-GITHUB-USERNAME/HashSignCheck/actions/workflows/build-windows.yml)
[![Release](https://img.shields.io/github/v/release/YOUR-GITHUB-USERNAME/HashSignCheck?style=for-the-badge&logo=github)](https://github.com/YOUR-GITHUB-USERNAME/HashSignCheck/releases)
[![Downloads](https://img.shields.io/github/downloads/YOUR-GITHUB-USERNAME/HashSignCheck/total?style=for-the-badge&logo=github)](https://github.com/YOUR-GITHUB-USERNAME/HashSignCheck/releases)
[![License](https://img.shields.io/badge/license-Personal%20Use%20%26%20Support-8B5CF6?style=for-the-badge)](LICENSE)

🌐Official link: shttps://hashsigncheck.github.io

**A polished desktop toolkit for checking file fingerprints and Windows Authenticode signatures.**

[🚀 Download](#-download) · [✨ Features](#-features) · [🌐 Languages](#-languages) · [🧰 Build](#-build-from-source) · [📜 License](#-license)

</div>

---

## 🌟 Welcome to HashSignCheck!

HashSignCheck is a desktop utility designed to help you answer two important questions:

- **🔎 Is this file byte-for-byte identical to the version I expected?**
- **🛡️ Does Windows recognize a trusted Authenticode signature for this file?**

It brings hash calculation, hash comparison, certificate details, and report export into one clean interface. Processing is local-first: file contents are read on your device and are **not uploaded by HashSignCheck**.

> [!IMPORTANT]
> A matching hash proves that two inputs have the same digest; it does **not** prove that a file is safe. A valid digital signature means Windows accepted the signature under the current trust configuration; it is **not** a malware scan. An unsigned file is not automatically malicious.

## ✨ Features

| Feature | What it does |
|---|---|
| 🔐 **10 hash algorithms** | MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA3-256, SHA3-512, BLAKE2b, and BLAKE2s |
| ⚡ **Single-pass calculation** | Computes selected digests while streaming the file in chunks |
| 📊 **Live progress** | Displays calculation progress without freezing the interface |
| 🧪 **Hash verification** | Compares a calculated digest with a value you provide using constant-time comparison |
| 📋 **Clipboard tools** | Copy an individual fingerprint or all calculated fingerprints |
| 💾 **JSON reports** | Export file details, calculated hashes, and signature inspection results |
| 🛡️ **Authenticode inspection** | Reads Windows signature status and signer certificate information |
| 📜 **Certificate details** | Displays signer, issuer, thumbprint, serial number, validity dates, and timestamp signer |
| 🌐 **Language selector** | Switch the interface between seven languages |
| 🎨 **Dark desktop UI** | Dark navy styling, clear status colors, emoji details, and a custom application icon |
| 📴 **Local-first operation** | Hash calculation does not need an Internet connection or upload the inspected file |

### 🧬 Supported hash algorithms

| Algorithm | Typical digest length | Notes |
|---|---:|---|
| MD5 | 128-bit | Legacy compatibility only |
| SHA-1 | 160-bit | Legacy compatibility only |
| SHA-224 | 224-bit | SHA-2 family |
| SHA-256 | 256-bit | Recommended general-purpose choice |
| SHA-384 | 384-bit | SHA-2 family |
| SHA-512 | 512-bit | SHA-2 family |
| SHA3-256 | 256-bit | SHA-3 family |
| SHA3-512 | 512-bit | SHA-3 family |
| BLAKE2b | Up to 512-bit | Fast cryptographic hash |
| BLAKE2s | Up to 256-bit | Compact BLAKE2 variant |

> 💡 **Security tip:** Prefer SHA-256, SHA-384, SHA-512, SHA3, or BLAKE2 for modern integrity workflows. MD5 and SHA-1 remain available for compatibility and investigation of older files.

## 🌐 Languages

The interface includes a language selector with these options:

- 🇺🇸 English — default language
- 🇻🇳 Tiếng Việt
- 🇪🇸 Español
- 🇫🇷 Français
- 🇩🇪 Deutsch
- 🇯🇵 日本語
- 🇨🇳 简体中文

English is the default. Vietnamese is included as a required first-class option. Some less common messages in the additional translations may fall back to English.

## 🚀 Download
> 🏷️ Before publishing, replace `YOUR-GITHUB-USERNAME` in the badge and release URLs with your GitHub username or organization.


### 🪟 Windows executable

**Recommended:** download the latest official build from GitHub Releases:

[![Download latest](https://img.shields.io/badge/⬇️%20Download-Latest%20Windows%20EXE-2563EB?style=for-the-badge)](https://github.com/YOUR-GITHUB-USERNAME/HashSignCheck/releases/latest/download/HashSignCheck.exe)

If no release is available yet:

1. Open the repository's **Actions** tab.
2. Select **🪟 Build Windows EXE**.
3. Open a successful workflow run.
4. Download the `HashSignCheck-Windows-*` artifact.
5. Extract the ZIP and run `HashSignCheck.exe`.

> ⚠️ The first launch may display a Microsoft Defender SmartScreen warning if the executable is not code-signed. Only run builds you trust, and review the source code and build workflow. HashSignCheck does not currently ship with a commercial code-signing certificate.

## 🖥️ Interface preview

<p align="center">
  <img src="assets/hashsigncheck.png" alt="HashSignCheck application icon" width="128" />
</p>

**Two focused workspaces:**

- 🔐 **Hash Studio** — choose algorithms, calculate fingerprints, compare a known digest, copy values, and export JSON.
- 🛡️ **Signature Inspector** — inspect the Windows Authenticode status and available signer certificate fields.

## 🧰 Build from source

### Requirements

- Windows 10 or Windows 11 for the packaged `.exe` and Authenticode inspection.
- Python 3.10 or newer.
- Internet access only to install the build dependency. Runtime hash calculation is local and offline-capable.

### ⚡ One-command Windows build

1. Install Python and enable **Add Python to PATH**.
2. Download or clone this repository.
3. Double-click `build_windows.bat`.
4. Find the application at `dist\HashSignCheck.exe`.

### 🛠️ Manual build

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements-build.txt
python -m PyInstaller --clean --noconfirm --onefile --windowed --name HashSignCheck --icon assets\hashsigncheck.ico src\hashsigncheck.py
```

### ▶️ Run from source

```powershell
python src/hashsigncheck.py
```

### 🧪 Run tests

```powershell
python -m unittest discover -s tests -v
```

## 🤖 GitHub Actions automation

This repository includes ready-to-use workflows:

| Workflow | Trigger | Result |
|---|---|---|
| 🪟 **Build Windows EXE** | Push to `main` / `master`, pull request, or manual run | Tests the code and uploads a standalone Windows executable as an artifact |
| 🚀 **Build and publish release** | Push a tag such as `v1.0.0` | Builds `HashSignCheck.exe` and attaches it to a GitHub Release |

### Publish a release

```bash
git add .
git commit -m "Release HashSignCheck 1.0.0"
git push origin main
git tag v1.0.0
git push origin v1.0.0
```

The release workflow will create a GitHub Release and attach `dist/HashSignCheck.exe`.

## 🔒 Privacy & security

- 📍 **Local processing:** selected file contents are read locally for hashing.
- 🚫 **No telemetry:** the application does not include analytics or tracking code.
- ☁️ **No file uploads:** HashSignCheck does not send inspected files to a server.
- 🪟 **Windows trust model:** Authenticode results come from Windows PowerShell and depend on local trust stores, policy, and system configuration. Windows may perform certificate or revocation lookups according to your system settings.
- 🧠 **Use good judgment:** file hashes and digital signatures are useful signals, not a complete security verdict.

## 💖 Support the project

Community support is always appreciated — and completely optional!

- ⭐ Star the repository to help others discover it.
- 🐛 Report bugs with clear reproduction steps.
- 💡 Suggest features or improvements.
- 🤝 Submit contributions through a pull request.
- ☕ Offer voluntary sponsorship or donations if the project maintainer enables them.

**You do not need to donate or pay to use the official application for permitted personal use.** Please do not impersonate the project, remove attribution, or redistribute unofficial copies as your own work.

## 🤝 Contributing

Bug reports, documentation fixes, translation improvements, and code contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request. By submitting a contribution, you agree to the contribution terms in the project license.

## 📜 License

HashSignCheck uses the **Personal Use & Community Support License (PUCSL) v1.0**. It permits personal, non-commercial use and private modifications, and welcomes voluntary community support.

It does **not** permit unauthorized redistribution, resale, sublicensing, commercial exploitation, plagiarism, or falsely claiming the project as your own. See [LICENSE](LICENSE) for the full terms.

> ⚖️ This is a custom source-available license, not an OSI-approved open-source license. If you need commercial use or redistribution rights, request written permission from the project maintainer.

---

<div align="center">

### ◈ HashSignCheck — Know your file. Trust with evidence. 🔐

**Made for careful file verification.** 💙

</div>
