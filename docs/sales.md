# Sales

Invoices, estimates, recurring invoices, customers and who owes you. Invoices count as revenue on their invoice date (accrual), and payments clear what's owing.

![Sales](img/sales.png)

## Invoices

**New invoice** opens the editor:

![An invoice](img/invoice.png)

- **Customer**: pick one, or **+ New customer…** to add one without leaving.
- **Number** continues from your highest invoice number (starting at 1001). **Date** and **Payment due** use your payment terms.
- **Lines**: description, quantity, price, tax (GST 5%, HST 13–15%, zero-rated, exempt or none) and the income category. Totals and tax update as you type.
- **Notes / terms** start with your default note from Setup.

Buttons:

| Button | What it does |
|---|---|
| Save draft | keeps it as a draft. Drafts don't count as revenue and show on Home until sent. |
| Save and mark as sent | makes it count, and shows email text ready to copy |
| Download PDF | a letter-size PDF with your logo, business number, lines, taxes and notes |
| Email text | subject and message to paste into your email, with the customer's address shown. An overdue invoice gets a polite reminder instead. |
| Record payment | see below |
| Void | cancels a sent invoice but keeps it on record; **Restore** brings it back |
| Delete | only for invoices with no payments |

## Getting paid

When a customer pays:

- **Usually automatic:** import the bank CSV. A deposit that matches one open invoice's balance, or several of one customer's invoices that add up exactly, is linked to them.
- **From the deposit:** set its category to “Customer payment of an invoice” and tick the invoices it covers. You can pay part of one. Anything left over stays as credit.
- **From the invoice or Sales page:** **Record payment** / **Receive a payment**, tick the invoices, then either pick the matching bank deposit or record the payment now with a date and account.

## Estimates

**Estimates → New estimate** works like an invoice with a “valid until” date. Track it as sent, accepted or declined. **Turn into invoice** copies it into a new draft invoice.

## Recurring invoices

**Recurring → New recurring invoice**: choose the customer, lines, how often (weekly, monthly, quarterly, yearly), the next date and days until payment is due. On each date a draft invoice is created the next time the app is opened, ready to check and send. Recurring invoices also feed the [cash forecast](gst-and-tax.html#cash-forecast).

## Customers and who owes you

**Customers** lists everyone with what they owe; **Edit** changes their name, email, phone and billing address.

**Who owes you** is the aged receivables report: each customer's unpaid balance split into not due yet, 1–30, 31–60, 61–90 and over 90 days late.

![Aged receivables](img/aging.png)

Invoices more than 60 days overdue appear in the [Books check](dashboard.html#books-check) with a one-tap payment reminder.
