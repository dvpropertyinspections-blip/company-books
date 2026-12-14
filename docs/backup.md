# Backups, history and devices

## Backups

**⋮ → Download backup** (or Setup → Download full backup) saves one `.json` file with every transaction, invoice, bill, customer, vendor, rule, reconciliation, plan and setting. Do it every month, and before every update. The [Books check](dashboard.html#books-check) reminds you after 30 days.

On Windows the app also saves a backup every day to `Documents\Company Books\Auto backups` and keeps the last 30. **⋮ → Open auto-backup folder** opens it.

Receipt photos are not inside the backup file. They stay in the app; the year-end package includes them.

## Restoring

**⋮ → Restore a backup** and choose the file. A table compares what's in the backup with your books now. Choose:

- **Put back everything in the backup, and keep anything added since**, or
- **Make the books exactly match the backup** (deletes anything added since; type RESTORE to confirm).

Tick **Also restore Setup** to bring back company details, accounts and categories. A restore is one entry in Change history.

## Moving between devices

Windows, Android and the browser each keep their own books and don't sync. To move your books, download a backup on one device, copy the file over (email, USB or cloud drive) and restore it on the other. Treat one device as the main one so you don't enter things in two places.

## Change history

**⋮ → Change history** lists every edit, newest first, with what changed. **Undo** puts things back as they were, including bulk changes, imports, restores and changes made by the Assistant. History is kept for a year.

![Change history](img/history.png)

## Closing a period

Set **Books closed up to** in Setup after your accountant has filed. Transactions, invoices and bills on or before that date can't be changed, deleted or imported until you move the date.
