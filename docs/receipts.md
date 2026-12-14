# Receipts

Keep a photo or PDF of every receipt: CRA can deny input tax credits that aren't backed by one.

![Receipts](img/receipts.png)

## Adding receipts

- **Scan receipt** (the green button) opens the camera on a phone, or a file picker on a computer. You can pick many at once.
- **Choose a folder** on the Receipts page takes every photo and PDF in a folder, including sub-folders. Dragging a folder onto the page works too.
- From a transaction's edit window, **Add receipt** attaches straight to it.

Photos are shrunk to about 1800 pixels before saving. A file you already uploaded (same name and size) is skipped.

## Automatic reading and matching

With a Claude API key added (see [Assistant](assistant.html)) and “Let Claude…” ticked in Setup, each receipt is read for the vendor, date, total, GST/HST, tax type, currency, the vendor's GST number, invoice number, what was bought and a likely category. Two are read at a time; progress shows at the top.

Then it's matched to a bank or card transaction with the same amount within about 45 days, scoring closer dates and matching vendor words higher. When one candidate is clearly best it's attached automatically, and the transaction gets the receipt's category (as a suggestion) and its exact GST. Otherwise the receipt waits under **Needs attention** with up to three likely transactions to pick from.

Without Claude, each receipt waits for you to enter its details (**Edit details**) or attach it with **Find transaction**.

## A receipt with no bank transaction

- **Paid personally / cash** records it as paid by you personally. It's an expense of the company and the amount is added to what the company owes you through the [shareholder loan](gst-and-tax.html#shareholder-loan).
- **Make a bill** turns a supplier invoice you'll pay later into a [bill](purchases.html#bills), creating the vendor if needed.

## Fixing a receipt

**Edit details** lets you correct anything that was misread. For purchases of $100 or more, type the supplier's GST/HST number from the receipt: the [Books check](dashboard.html#books-check) flags receipts without one, because CRA needs it to support the input tax credit.

The **Read again** button sends a receipt to Claude again; **Detach** unhooks it from its transaction; **Delete** removes it and its file.

In the year-end package every attached receipt is included, named `date_vendor_amount`.
