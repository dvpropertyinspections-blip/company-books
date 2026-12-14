# Company Books

Accounting for a small Canadian corporation: invoices, bills, bank and card imports, receipt scanning, reconciliation, GST/HST, CRA deadlines, contractor slips, dashboard and a year-end package for your accountant.

This repository builds two apps from the same code. Both keep **all your data on the device**:

| | Windows | Android |
|---|---|---|
| Where data lives | This PC (app data folder), plus a daily backup file in `Documents\Company Books\Auto backups` | The phone's app storage |
| Install | `CompanyBooks-Setup-*.exe` or the portable `.exe` | `CompanyBooks.apk` |

The two devices do **not** sync with each other. To move your books, use **⋮ → Download backup** on one device and **⋮ → Restore a backup** on the other.

## Get the apps
1. Open the **Actions** tab, or the **Releases** list on the right of the repository page.
2. Every push to `main` builds both apps and publishes a release with the files.
3. Windows: run the Setup file. Windows SmartScreen may warn that the app is unrecognised (it isn't code-signed): choose **More info → Run anyway**.
4. Android: download the APK on the phone, open it and allow installing from this source.

## Keep Android updates installing smoothly (do this once)
Android only installs an update over the old app if both are signed with the same key. Add these repository secrets (**Settings → Secrets and variables → Actions → New repository secret**):
- `KEYSTORE_B64`: the base64 text of your keystore file
- `KS_PASS`: its password
- `KS_ALIAS`: the key alias (default `companybooks`)

Without them the build makes a debug APK. That works, but installing a newer debug build means uninstalling the old one first, which deletes the books on the phone. Back up first.

## Claude features (optional)
Receipt reading, category suggestions and the Assistant call Claude with your own API key from console.anthropic.com. Enter it in **Setup → Claude**. Usage is billed to that account, and the key is stored only on the device. Everything else works offline without it.

## How the code is laid out
- `src/artifact.html`: the app as it runs inside Claude.
- `tools/make_local.py`: turns it into `www/index.html` for the apps (local storage, design, menus).
- `www/local-runtime.js`: on-device storage for records and receipt files, saving files, and the optional Claude connection.
- `electron/`: the Windows app. `capacitor.config.json`: the Android app.

To rebuild the page after changing `src/artifact.html`: `python3 tools/make_local.py`.
