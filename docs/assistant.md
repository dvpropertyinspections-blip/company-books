# Assistant and Claude features

Claude can read receipts, suggest categories, answer questions about your books and prepare changes. It's optional: everything else works without it.

![Assistant](img/assistant.png)

## Turning it on

1. Create an API key at [console.anthropic.com](https://console.anthropic.com/) (it starts with `sk-ant-`) and add some credit. Usage is billed to that account.
2. In the app, open **Setup → Claude**, paste the key, choose a model and press **Save key**. The app restarts.
3. Press **Test connection**, and make sure **Let Claude read receipts, suggest categories and answer questions** is ticked.

![Setup, Claude section](img/setup.png)

| Model | Use |
|---|---|
| Claude Sonnet 5.5 | recommended for receipts and the Assistant |
| Claude Opus 5.5 | most capable, costs more |
| Claude Haiku 5.5 | fastest and cheapest. Category suggestions always use it. |

The key is kept only on this device and is sent only to Anthropic. **Remove key** deletes it.

## What it does

- **Receipts**: reads each photo or PDF and matches it to a transaction. See [Receipts](receipts.html).
- **Suggest categories with Claude** on Transactions, for uncategorized ones.
- **Ask about this period** on Reports.
- **Assistant**: a conversation that can look up transactions, totals by category, month or payee, balances, deadlines, open invoices and bills, payments by vendor and the books check.

## Changes need your approval

Ask the Assistant to record or fix something (“Record a $45 lunch with a client on my Visa today”, “Categorize my uncategorized transactions”, “Run the books check and fix what you can”). It prepares the changes and shows them as a card: every addition, change, deletion and new rule is listed. **Nothing is saved until you press Apply.** **Discard** drops them. Applied changes appear in [Change history](backup.html#change-history) and can be undone.

The Assistant won't change invoice or bill payments, or anything in a closed period. It isn't your accountant: for tax decisions it gives numbers and trade-offs and suggests checking with your accountant.

## What is sent

Only what a task needs: the receipt image being read, the descriptions and amounts being categorized, or the figures the Assistant looks up for your question. Conversations aren't saved.
