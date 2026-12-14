# Company Books

**Bookkeeping for a small Canadian corporation, on your own computer and phone.** Invoices, bills, bank and credit card imports, receipt scanning, reconciliation, GST/HST, CRA deadlines, contractor slips, a cash forecast and a year-end package for your accountant. Windows and Android apps, with your books saved on the device.

**[⬇ Download the latest Windows and Android apps](https://github.com/dvpropertyinspections-blip/company-books/releases/latest)** · **[📖 Full documentation](https://dvpropertyinspections-blip.github.io/company-books/)** · **[▶ Try it in your browser](https://dvpropertyinspections-blip.github.io/company-books/app/)**

![Home screen](https://dvpropertyinspections-blip.github.io/company-books/img/home.png)

## Features

| | |
|---|---|
| **Sales** | Invoice PDFs with your logo, estimates that become invoices, recurring invoices, payment reminders, aged receivables |
| **Bank and cards** | CSV import from RBC, Scotiabank, BMO, CIBC and most banks; full history from Wave; rules and learned categories; splits; transfers matched on both sides |
| **Receipts** | Photos, PDFs or whole folders, read by Claude (vendor, date, total, GST) and attached to the right transaction |
| **Purchases** | Bills, vendors, contractors and staff, totals paid per person, T4A and T5018 slip lists |
| **Reconcile** | Tick off each bank and card statement to a zero difference |
| **GST and tax** | GST/HST return lines 101–109, tax set-aside, CRA deadlines, 13-week cash forecast, shareholder loan |
| **Reports** | Income statement, balance sheet, general ledger, trial balance, and a one-click year-end .zip with QuickBooks import files and every receipt |
| **Books check** | Duplicates, missing receipts and GST numbers, tax-code mistakes, gaps, personal-looking charges, missed deadlines |
| **Assistant** | Ask about your numbers or have it record and fix things; every change waits for your approval |
| **Safety** | Daily auto-backups on Windows, backup and restore anywhere, change history with undo, closing past periods |

<table><tr>
<td><img src="https://dvpropertyinspections-blip.github.io/company-books/img/dashboard-top.png" alt="Dashboard"></td>
<td><img src="https://dvpropertyinspections-blip.github.io/company-books/img/receipts.png" alt="Receipts"></td>
</tr><tr>
<td><img src="https://dvpropertyinspections-blip.github.io/company-books/img/invoice.png" alt="Invoice"></td>
<td><img src="https://dvpropertyinspections-blip.github.io/company-books/img/reconcile.png" alt="Reconcile"></td>
</tr><tr>
<td><img src="https://dvpropertyinspections-blip.github.io/company-books/img/plan.png" alt="Plan: cash forecast and CRA deadlines"></td>
<td><img src="https://dvpropertyinspections-blip.github.io/company-books/img/check.png" alt="Books check"></td>
</tr></table>

<p>
<img src="https://dvpropertyinspections-blip.github.io/company-books/img/mobile-home.png" width="200" alt="Phone: home">
<img src="https://dvpropertyinspections-blip.github.io/company-books/img/mobile-transactions.png" width="200" alt="Phone: transactions">
<img src="https://dvpropertyinspections-blip.github.io/company-books/img/mobile-menu.png" width="200" alt="Phone: menu">
<img src="https://dvpropertyinspections-blip.github.io/company-books/img/mobile-dark.png" width="200" alt="Phone: dark mode">
</p>

*Screenshots show a made-up company with invented data. They're retaken automatically every time the docs are built.*

## Install

| | Windows | Android |
|---|---|---|
| File | `CompanyBooks-Setup-*.exe`, or `CompanyBooks-Portable-*.exe` to run without installing | `CompanyBooks.apk` |
| Where data lives | This PC, plus a daily backup in `Documents\Company Books\Auto backups` | The phone's app storage |
| First run | SmartScreen may warn the app is unrecognised (it isn't code-signed): **More info → Run anyway** | Allow installing from your browser or file manager |

The two devices don't sync. Move your books with **⋮ → Download backup** on one and **⋮ → Restore a backup** on the other. [Install guide](https://dvpropertyinspections-blip.github.io/company-books/install.html)

### Keep Android updates installing smoothly (do this once)
Android only installs an update over the old app if both are signed with the same key. Add these repository secrets (**Settings → Secrets and variables → Actions → New repository secret**): `KEYSTORE_B64` (your keystore file, base64), `KS_PASS` (its password) and `KS_ALIAS` (default `companybooks`). Without them the build makes a debug APK, and installing a newer debug build means uninstalling the old one first, which deletes the books on the phone. [How to make a keystore](https://dvpropertyinspections-blip.github.io/company-books/install.html#signing-key-do-this-once)

## Claude features (optional)
Receipt reading, category suggestions and the Assistant use Claude with your own API key from console.anthropic.com. Enter it in **Setup → Claude**. Usage is billed to that account and the key is stored only on the device. Everything else works offline without it. [Assistant guide](https://dvpropertyinspections-blip.github.io/company-books/assistant.html)

## Documentation
[Getting started](https://dvpropertyinspections-blip.github.io/company-books/getting-started.html) ·
[Transactions](https://dvpropertyinspections-blip.github.io/company-books/transactions.html) ·
[Receipts](https://dvpropertyinspections-blip.github.io/company-books/receipts.html) ·
[Sales](https://dvpropertyinspections-blip.github.io/company-books/sales.html) ·
[Purchases](https://dvpropertyinspections-blip.github.io/company-books/purchases.html) ·
[Reconcile](https://dvpropertyinspections-blip.github.io/company-books/reconcile.html) ·
[GST and tax](https://dvpropertyinspections-blip.github.io/company-books/gst-and-tax.html) ·
[Reports and year-end](https://dvpropertyinspections-blip.github.io/company-books/reports.html) ·
[Dashboard and check](https://dvpropertyinspections-blip.github.io/company-books/dashboard.html) ·
[Backups and devices](https://dvpropertyinspections-blip.github.io/company-books/backup.html) ·
[Setup reference](https://dvpropertyinspections-blip.github.io/company-books/setup.html) ·
[Questions](https://dvpropertyinspections-blip.github.io/company-books/faq.html)

The same pages are in [`docs/`](docs/) as Markdown.

## How the code is laid out
- `src/artifact.html`: the whole app, as it runs inside Claude. Make changes here.
- `tools/make_local.py`: turns it into `www/index.html` for the apps (local storage, offline libraries and fonts, the ⋮ menu, Setup → Claude).
- `www/local-runtime.js`: on-device storage for records and receipt files, saving files, and the optional Claude connection.
- `scripts/vendor.js`: copies jsPDF, JSZip, pdf.js and the fonts into `www/vendor` for offline use.
- `electron/`: the Windows app. `capacitor.config.json`: the Android app.
- `docs/` and `tools/build_docs.py`: the documentation site. `tools/screenshots.py`: fills the app with a sample company and takes the screenshots.
- `.github/workflows/build.yml` builds the apps and publishes a release on every push to `main`; `pages.yml` builds and publishes the docs site.

More in [For developers](https://dvpropertyinspections-blip.github.io/company-books/developers.html).

---
Company Books helps you keep good books. It isn't tax or accounting advice; your accountant has the final say.
