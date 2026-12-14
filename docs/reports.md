# Reports and year-end

Choose any period with **From** and **To**, or a quick pick (the last three fiscal years and calendar quarters).

![Reports](img/reports.png)

- **Income statement**: revenue, cost of sales, gross profit, expenses and net income before tax, each line with its suggested GIFI code.
- **GST/HST return figures** for the period (see [GST and tax](gst-and-tax.html)).
- **Balance sheet** at the end date: bank balances, receivables, equipment, GST owing or refundable, card balances, payables, shareholder loan and equity.

## Year-end package for your accountant

**Download accountant package (.zip)** builds one file with:

| File | Contents |
|---|---|
| README.txt | period, totals and a guide to every file |
| transactions.csv | every bank and card transaction: category, GIFI, tax code, GST split, linked invoice or bill, receipt file names, memo, checked and reconciled |
| general-ledger.csv | double-entry lines for every transaction, invoice and bill |
| trial-balance-activity.csv | account totals for the period |
| income-statement.csv, balance-sheet.csv, gst-hst-summary.csv | the statements |
| invoices.csv, bills.csv | with what's still owing |
| reconciliations.csv | every statement reconciled |
| chart-of-accounts.csv | accounts with suggested GIFI codes |
| quickbooks-journal-entries.csv | import in QuickBooks Online: Settings → Import data → Journal entries |
| quickbooks-bank-files/ | Date, Description, Amount files for QuickBooks bank uploads |
| payments-by-vendor, contractor-and-staff-slips | totals by person and slip amounts |
| receipts/ | every receipt and bill image, named date_vendor_amount |

Above the button, warnings list anything to fix first: uncategorized transactions, unchecked suggestions, expenses without receipts and accounts not reconciled to the end date.

Each file can also be downloaded on its own. Dates in the QuickBooks files use the format chosen in Setup.

## Closing a year

When your accountant has filed, set **Books closed up to** in Setup to the year-end. Nothing dated on or before it can be changed, deleted or imported until you move the date back.

## Ask about your books

With Claude turned on, the box at the bottom of Reports answers questions about the chosen period, such as “Which expenses grew most?”.
