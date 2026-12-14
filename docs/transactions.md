# Transactions

Every bank and credit card transaction lives here. Each has a date, description, amount (negative is money out), account, category and sales tax, and can carry receipts, a memo, who was paid and a link to the invoice or bill it pays.

![Transactions](img/transactions.png)

## Importing bank and card files

1. In online banking, download transactions as **CSV** (RBC, Scotiabank, BMO, CIBC, TD, ATB, Tangerine and most others work).
2. Open **Import** and drop the file, or press **Choose CSV file**.
3. Check the mapping. The app finds the date, description and amount columns on its own, including banks that split money out and money in into two columns, and works out the date format.
   - **This file is for**: the account it belongs to. The app remembers this for files with the same name pattern.
   - **Flip signs**: tick it if purchases show as positive. Common on credit card files; it's ticked for you when most amounts are positive.
4. The preview shows how many rows are new, how many were already imported and how many were categorized automatically. Press **Import**.

![Importing a CSV](img/import.png)

Importing the same dates twice is safe: rows already in your books are skipped. Rows dated on or before the **Books closed up to** date are skipped too.

After importing, the app attaches any receipts that were waiting for these transactions, and links deposits to unpaid invoices and payments to open bills when the amount matches (one invoice, or several from the same customer that add up exactly).

## Import from Wave

In Wave: **Settings → Data export → Export accounting transactions**. Wave emails you a CSV. Drop it on **Import**; the app recognises it as a Wave file.

- **Import Wave history up to and including**: a cut-off date, so Wave history and your new bank CSVs don't overlap. Import bank CSVs only for dates after it.
- **Wave bank and card accounts**: map each to one of your accounts, create a new one, or skip it.
- **Wave categories**: prefilled where the names match. Anything left as “Needs a category” comes in uncategorized.

Only bank and credit card lines are imported. GST that Wave recorded on a line is kept; where Wave had none, none is claimed.

## Categories

Pick a category in the list, or open the transaction. Categories are grouped as Income, Cost of sales, Expenses, Balance sheet and Other, each with a suggested GIFI code for the T2 return and a usual sales tax. You can rename, hide or add categories in [Setup](setup.html#categories).

A few special ones:

| Category | Meaning |
|---|---|
| Transfer between my accounts | moving money between your own accounts, or paying the credit card. Pick the other account. Each side is matched with the other, so nothing counts twice. |
| Customer payment of an invoice | opens a window to choose which invoices the deposit pays. |
| Payment of a bill | the same for bills. |
| Shareholder loan | money you put in or take out personally. See [Shareholder loan](gst-and-tax.html#shareholder-loan). |
| GST payment or refund (CRA) / Corporate tax instalment (CRA) | payments to and from CRA. |
| Personal, not business | left out of the books. On a personal card it simply disappears; on a business account it counts as a shareholder withdrawal. |
| Split between categories | one payment covering several categories, each with its own amount and tax. |

### How categories are filled in for you

In order: your **rules** (description contains some text), the category you gave the **last similar transaction**, then a few **keywords** (bank fees, interest, payroll, transfers, card payments). Anything filled in from history or keywords is marked **suggested** until you check it. With Claude turned on, **Suggest categories with Claude** handles up to 120 uncategorized transactions at once; those are marked suggested too.

To make a rule, open a transaction, set its category and tick **Always use this category when the description contains…**. It applies to future imports and to everything uncategorized right now. Rules are listed and editable in Setup.

## Editing a transaction

![Editing a transaction](img/transaction-edit.png)

- **GST/HST amount**: leave blank to work it out from the tax code; type the amount from the receipt to override.
- **Paid to**: tag the vendor, contractor or staff member. Totals per person feed the [slips](purchases.html#who-you-paid-and-slips).
- **Split between categories**: add parts until they add up to the total.
- **Memo**: a note for your accountant. It's in the export.
- **Add receipt**: attach a photo or PDF.

## Filters and bulk changes

Search by description, amount or memo, and filter by account, year and **Show**: needs a category, suggested but not checked, expense without receipt, has receipt, possible duplicates, not reconciled, or expense with nobody tagged.

**Select several** lets you tick rows (or **Select all shown**) and then set a category, move them to another account, tag who was paid, mark them checked or delete them in one go. Every bulk change is one entry in [Change history](backup.html#change-history), so it can be undone in one step.
