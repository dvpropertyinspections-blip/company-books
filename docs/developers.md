# For developers

## How it fits together

```
src/artifact.html        the whole app: one HTML file (markup, styles, script), as it runs inside Claude
        │  tools/make_local.py
        ▼
www/index.html           the same app for Windows, Android and the browser
www/local-runtime.js     on-device services the app asks for through window.claude.use(...)
www/vendor/              jsPDF, JSZip, pdf.js and fonts (made by scripts/vendor.js; not in git)
electron/                Windows shell: window, Save dialog, daily auto-backup
capacitor.config.json    Android shell (Capacitor 6)
docs/                    this site, in Markdown
tools/build_docs.py      renders docs/ into the site
tools/screenshots.py     fills the app with a sample company and takes the screenshots
```

The app talks to its environment only through `window.claude.use(name)`. Inside Claude those services are hosted; `local-runtime.js` provides the same interface on the device:

| Service | Local version |
|---|---|
| `db` | documents in IndexedDB, with `doc().get/set/update/delete/onSnapshot` and `collection().where/orderBy/limit/get/onSnapshot` |
| `assets` | receipt and logo files in IndexedDB, addressed as `asset:<id>`; `fetch()` and `<img src>` understand those URLs |
| `downloads` | the Windows Save dialog (Electron IPC), the Android share sheet (Capacitor Filesystem + Share), or a browser download |
| `sample` | the Anthropic Messages API with the user's own key, including tool use and images; `null` when no key is set |

## Data model

Collections in `db`: `txns`, `receipts`, `rules`, `customers`, `vendors`, `invoices` (invoices, estimates and recurring templates), `bills`, `recon`, `plans`, `filings`, `dismissed`, `changes` (history), plus `config/settings`. A backup is these collections as JSON.

Amounts are dollars with two decimals; money out is negative. Reports are built on the fly as double-entry postings (`txPost`, `invPost`, `billPost`) and summed by `summary()` and `balances()`.

## Building

```
npm install
python3 tools/make_local.py     # src/artifact.html → www/index.html
npm run vendor                  # libraries and fonts → www/vendor
npm start                       # run the Windows app (Electron)
npm run dist:win                # build the Windows installer locally
npx cap add android && npx cap sync android    # then open android/ in Android Studio
```

## Workflows

- **Build Windows and Android apps** (`.github/workflows/build.yml`): on every push to `main`, builds the APK (signed when the `KEYSTORE_B64`, `KS_PASS` and `KS_ALIAS` secrets exist) and the Windows Setup and Portable `.exe`, then publishes a release `v1.0.<run number>` with all three.
- **Docs site** (`.github/workflows/pages.yml`): builds this site, takes fresh screenshots, puts the browser version of the app under `/app/` and deploys to GitHub Pages.

## Changing the app

Edit `src/artifact.html` (or edit the artifact in Claude and copy it here), then run `python3 tools/make_local.py`. Each replacement in that script must match exactly once; if a change to the app breaks one, the script stops and names it, so fix the pattern rather than let a broken page through.
