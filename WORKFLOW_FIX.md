# GitHub Actions workflow fix (v1.0.0)

This source package removes optional pip caching from the Windows workflow. The test job runs only standard-library unit tests and does not install packages, so a pip cache directory may never be created. On cleanup, the older setup-python cache integration could fail when that directory was absent.

The workflows now use current Node.js 24-compatible major versions:
- `actions/checkout@v7`
- `actions/setup-python@v7`
- `actions/upload-artifact@v7`

No application version was changed: HashSignCheck remains **1.0.0**.
