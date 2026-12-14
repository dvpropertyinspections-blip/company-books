# Purchases

## Bills

A bill is an invoice you receive and pay later. (Something you pay on the spot only needs the bank transaction and a receipt.) Bills count as expenses on their bill date, and their GST is claimed then.

**Purchases → New bill**: vendor, bill number, date, due date and lines with an amount before tax, the tax and an expense category. A receipt can be turned into a bill with **Make a bill**.

Pay bills the same way as [invoice payments](sales.html#getting-paid): the payment's category “Payment of a bill”, **Record payment** on a bill, or **Pay several bills** to cover many with one payment. Payments that match an open bill are linked on import.

## Vendors, contractors and staff

**Vendors and people** lists everyone you pay. Each has a **type**:

| Type | Use for | Slip |
|---|---|---|
| Supplier | stores, software, utilities | none |
| Contractor (fees for services) | self-employed people you pay for services | T4A, box 048, if more than $500 before GST in the calendar year |
| Construction subcontractor | if construction is most of your business | T5018, box 22 (including GST), if more than $500 |
| Staff (employee) | people on payroll | T4, from your payroll records |

Fill in **Shows on my bank statement as**: the words on your statement for them (for example `JORDAN LEE, E-TRANSFER JLEE`). Imported payments containing those words are tagged automatically, and the person's page offers to tag earlier matching payments. Add a mailing address, and for contractors a business number: both are needed for slips. Social insurance numbers are never stored in the app; your accountant collects those.

## Who you paid, and slips

![Who you paid](img/purchases.png)

**Who you paid** totals every payment by person for a calendar year, with GST, the amount before tax and which slip applies. Missing details are flagged in red. If some expense payments have nobody tagged, a link shows them so the totals are complete.

- **Download payments CSV**: every payment to each person, with totals.
- **Download slip list for accountant**: one line per contractor and staff member with the slip type, slip amount and missing details.

Slips are due at the end of February. When contractors need slips, a reminder appears among the [CRA deadlines](gst-and-tax.html#cra-deadlines).

Staff amounts are what you paid them from the bank (net pay). Gross pay and deductions for T4s come from your payroll records. Record net pay with the category “Salaries & wages” and source deductions sent to CRA with “Payroll remittance to CRA”.
