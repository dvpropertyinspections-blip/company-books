# Getting started

Set up once, then the routine is: import the bank, drop in receipts, send invoices, reconcile monthly, and hand your accountant one .zip at year-end.

## 1. Company details

Open **Setup** (on a phone, **More → Setup**, or **⋮ → Setup**).

- **Company name, business number, email, phone and address** appear on invoices and in the year-end package.
- **Fiscal year ends**: the last day of your company's tax year. Reports, the dashboard and CRA deadlines use it.
- **GST filing period**: monthly, quarterly or annual, as on your CRA account.
- **Invoice payment terms** and a **default invoice note** (for example how to pay you by e-Transfer).
- **Logo**: a PNG or JPEG for invoice PDFs.

Every field is explained in the [Setup reference](setup.html).

## 2. Bank accounts and credit cards

Add every account the business uses:

| Type | Use it for |
|---|---|
| **Bank account** | chequing and savings |
| **Business credit card** | a card in the company's name. Its CSV imports like a bank's. |
| **Personal card used for business** | your own card. Business purchases on it become money the company owes you; mark everything else “Personal, not business”. |

Pick an **opening balances date** (usually the first day of the fiscal year you start with) and enter each account's balance on the statement for that day. For a credit card, enter the amount owing. Then press **Save setup**.

## 3. Bring in your history

- **From Wave:** in Wave, go to Settings → Data export → *Export accounting transactions*. Drop the CSV on **Import**. You match Wave's accounts and categories to this app's before anything is saved. See [Import from Wave](transactions.html#import-from-wave).
- **From your bank:** download a CSV from online banking for each account and drop it on **Import**. See [Importing bank files](transactions.html#importing-bank-and-card-files).

## 4. Receipts

Press **Scan receipt** (bottom right) or open **Receipts** and choose photos, or a whole folder. With a Claude API key (see [Assistant](assistant.html)) each receipt is read and attached automatically; without one you attach them yourself. See [Receipts](receipts.html).

## 5. The monthly routine

1. Import each bank and card CSV.
2. Fix anything on Home: transactions that need a category, suggestions to check, receipts waiting.
3. Record customer payments against invoices (most match automatically on import).
4. [Reconcile](reconcile.html) each account against its statement.
5. Look at the [Books check](dashboard.html#books-check) and the [Plan](gst-and-tax.html) page.
6. **⋮ → Download backup** and keep the file somewhere safe.

## Home screen

![Home](img/home.png)

The green band shows net profit for the fiscal year so far, money in and out for the last six months, revenue, expenses, what customers owe you and what to set aside for tax. Below it are shortcuts, a to-do list (each card opens the matching filtered list), upcoming deadlines, overdue invoices and the latest transactions. With Claude turned on, you can type a question straight into the box under the shortcuts.

On a phone the main sections are along the bottom: Home, Assistant, Sales, Transactions, Receipts and More.
