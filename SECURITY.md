# 🔒 Security Policy

## Reporting a vulnerability

Please do not publish exploit details or sensitive file samples in a public issue.

Instead, use GitHub's **Private vulnerability reporting** feature for this repository when it is enabled. Include the affected version, impact, reproduction steps, and any suggested mitigation. Do not send passwords, private keys, or personal files.

## Security design notes

- Hash calculation reads the selected file locally and does not upload its contents.
- The application does not implement antivirus scanning or malware detection.
- Authenticode status is provided by Windows PowerShell and depends on the machine's trust configuration.
- MD5 and SHA-1 are retained for compatibility and should not be selected for new security-sensitive designs.
- Always inspect source and verify release provenance before running downloaded executables.
