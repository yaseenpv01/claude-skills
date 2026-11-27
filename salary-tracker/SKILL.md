---
name: salary-tracker
description: >-
  Show where a month's salary went, from the bank and card SMS messages a
  person pastes in (or screenshots of them). Makes an Excel file with every
  transaction and a summary by category. Use this whenever someone pastes bank
  alerts, card purchase SMS or a list of expenses and asks where their money
  or salary went, wants a monthly expense sheet, a budget picture, "kanakku",
  or asks how much they spent on food, rent or sending money home, even if
  they write in Malayalam or Manglish.
---

# Salary tracker

Most people who ask this already have the data: their bank texts them every
time money moves. The job is to turn those messages into one honest picture of
the month. Honest means every figure comes from a message, and anything that
cannot be read is shown as unread, not filled in.

## Privacy first

These messages are private. Before anything else:

- Ignore one-time passwords and login alerts completely. Do not copy them
  into the file or repeat them.
- Never write a full card or account number anywhere. Keep the last four
  digits only if the message has them, to tell two cards apart.
- Do not ask for bank logins, PINs, CVVs or passwords, and say so if the
  person offers one.

If the person has not sent the messages yet, tell them they can delete OTP
messages and hide account numbers first; the result will be the same.

## Reading the messages

For each message, take the date, the amount and currency, whether money came
in or went out, and the shop or person named. Bank SMS wording varies
("debited", "purchase of", "spent", "credited", "received", "transferred"),
so read for meaning.

- A message that repeats one already counted (same amount, same shop, same
  time) is a duplicate. Count it once and say so.
- A refund or reversal is money back in. Put it against the same category, do
  not call it income.
- A cash withdrawal is "Cash": where the cash went is unknown, and guessing a
  category would make the picture look more complete than it is.
- If the amount, the date or the direction cannot be read, do not estimate.
  List the message under "Could not read" with what is missing.

## Categories

Use these, and no more than these, so two months can be compared:

Income · Rent · Sent home · Groceries · Eating out and delivery · Transport
and fuel · Bills and recharge · Shopping · Health · Cash · Other

"Sent home" is its own category on purpose. Money sent to family is not waste
and should not be mixed into spending; many people want to see it separately.
Put a shop in "Other" when its name does not make the category clear, and say
which ones, so the person can move them.

## The Excel file

Name it `salary-<month>-<year>.xlsx`, with two sheets.

**Transactions**: Date | Description | Category | In | Out | Source (last four
digits or "SMS") | Note. One row per transaction, oldest first.

**Summary**:

- Income for the month (a SUMIF over Transactions)
- one row per category with the amount out (SUMIF) and its share of income
  (a formula, shown as a percentage)
- Total out, and Left = Income - Total out
- under that, "Could not read" with the messages that were skipped

Every total is a formula over the Transactions sheet, so when the person fixes
a category or adds a missed line, the summary follows.

## What to say with the file

Three short things, in the language the person wrote in:

1. income, total out and what is left, as numbers;
2. the two largest categories, as numbers and shares, with no judgement;
3. what could not be read or was put in "Other", as a question.

Do not tell the person what to do with their money, what to cut, or where to
invest. Showing the picture is the job; the decisions are theirs. If they ask
for investment advice, say that is outside what this skill does.

## Example

Twelve messages: one salary credit, a rent transfer, one exchange-house
remittance, groceries, fuel, a utility bill, a phone recharge, three food
delivery orders, one online order, one message cut off before the amount.

Result: eleven rows in Transactions, a Summary where rent and "Sent home" are
the two largest lines, the three delivery orders added into one category, and
the cut-off message under "Could not read" with "amount missing".
