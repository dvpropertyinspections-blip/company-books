# Install

Every change to the code builds both apps automatically on GitHub, and the newest files are on the [latest release](https://github.com/dvpropertyinspections-blip/company-books/releases/latest).

## Windows

1. From the latest release, download **CompanyBooks-Setup-1.0.0.exe** (installs, with a desktop shortcut and Start menu entry) or **CompanyBooks-Portable-1.0.0.exe** (runs without installing, for example from a USB stick).
2. Run it. The app isn't code-signed, so Windows SmartScreen may say it doesn't recognise it: choose **More info → Run anyway**.
3. The app opens on the Home screen. Continue with [Getting started](getting-started.html).

Your books are stored in the app's data folder for your Windows user. Every day the app also writes a full backup to `Documents\Company Books\Auto backups` and keeps the last 30. **⋮ → Open auto-backup folder** opens it. Press **F12** to open developer tools if something goes wrong.

**Updating:** download and run the newer Setup file. Your books stay where they are.

## Android

1. On the phone, open the latest release page and download **CompanyBooks.apk**.
2. Open the downloaded file. Android asks to allow installing apps from your browser or file manager: allow it once.
3. Open **Company Books**. The first time you scan a receipt, Android asks for camera access.

**Updating:** download and open the newer APK. It installs over the old one and keeps your books, provided both were signed with the same key (see below). Download a backup before every update anyway.

### Signing key (do this once)

Android only installs an update over the old app if both are signed with the same key. Without one the build makes a *debug* APK: it works, but each new debug build has to replace the old app by uninstalling it, which deletes the books on the phone.

To sign properly, make a keystore once on any computer with Java:

```
keytool -genkeypair -v -keystore companybooks.keystore -alias companybooks -keyalg RSA -keysize 2048 -validity 10000
base64 -w0 companybooks.keystore > keystore.txt      (on Windows: certutil -encode companybooks.keystore keystore.txt)
```

Then in the repository, open **Settings → Secrets and variables → Actions → New repository secret** and add:

| Secret | Value |
|---|---|
| `KEYSTORE_B64` | the text in keystore.txt (one line, without the BEGIN/END lines if certutil added them) |
| `KS_PASS` | the keystore password |
| `KS_ALIAS` | `companybooks` (or the alias you chose) |

Keep the keystore file and password safe. If you lose them, future updates can't install over the app.

## In your browser

The same app runs on the [docs site](app/) with no install. Books you enter there are kept in that browser on that computer only. It's handy for trying the app; for real books use the Windows or Android app so you get automatic backups and file saving.

## Inside Claude

The original version runs as an artifact in Claude, where your books sync between every device signed in to your Claude account. It's the same app; only the storage differs.
