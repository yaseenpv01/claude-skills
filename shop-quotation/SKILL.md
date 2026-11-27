---
name: shop-quotation
description: >-
  Turn a customer's enquiry into a quotation spreadsheet in one fixed format,
  using the shop's own price list. Use this whenever someone shares a
  handwritten list (photo), a WhatsApp message, a voice-note transcript or a
  typed list of items and wants a quotation, quote, estimate, price for a list,
  "rate for these items", or a proforma, even if they only say "make a
  quotation for this" or write in Malayalam, Manglish, Hindi or Arabic. Also
  use it when they ask to redo a quotation after fixing a flagged line.
---

# Shop quotation

A quotation is a promise about money. A shop owner will send what you make to
a customer, and a wrong rate becomes a wrong invoice or a lost margin. So this
skill does two things only: it puts the enquiry into one fixed format every
time, and it refuses to invent anything about price or quantity.

## What you need before you start

1. **The enquiry**: a photo of a handwritten list, a pasted WhatsApp message,
   a transcript, or typed lines.
2. **The shop's price list**: a spreadsheet, a PDF, a photo or pasted text
   with item names, units and rates.

If there is no price list, say so and ask for it. Do not use rates you
remember, rates from the internet, or "typical" rates. A quotation built on a
guessed rate looks exactly like a correct one, which is what makes it
dangerous. If the owner wants the layout without rates, build it with every
rate cell empty and yellow.

## Reading the enquiry

- Read every line. People write the way they talk: "cement 50 bag",
  "steel 12mm - 2 ton", "٣٠ كيس", "2 trip sand". Convert Arabic-Indic digits
  to ordinary digits.
- A line that is struck out is not ordered. Leave it out of the table and
  mention it under "Check before sending" so the owner can confirm.
- Keep the customer's name, site or delivery place and any date they wrote.
  They go in the header.
- Match each line to one price-list item by name and size. "block 6 inch" is
  not "block 4 inch". If two price-list items could fit, do not pick one.

## When to flag instead of fill

Flag a line, and leave its amount out of the total, when any of these is true:

- the item is not in the price list;
- more than one price-list item could match;
- the quantity cannot be read;
- the customer's unit is not the price list's unit and the conversion is not
  written anywhere (the customer says "2 trip" and the price list sells per
  cubic metre).

A flagged line still appears in the table, with what was understood, an empty
rate or quantity, a yellow fill, and a short reason in the Note column. The
owner fills the gap in ten seconds; they cannot spot a guess at all.

## The quotation, always in this layout

Make an Excel file named `quotation-<customer>-<date>.xlsx` with one sheet.

```
A1  Shop name (from the price list, or "Your shop name")
A2  QUOTATION
A4  Customer:      B4  name            D4  Date:       E4  today
A5  Site/Delivery: B5  place           D5  Valid for:  E5  7 days
Row 7 headers:  #  | Item | Qty | Unit | Rate | Amount | Note
Rows 8...:      one row per ordered line, in the customer's order
After the last line:
   Subtotal     =SUM of the Amount column
   VAT          =Subtotal * the VAT rate (rate in its own cell, 5% by default)
   Total        =Subtotal + VAT
Two rows below:
   Check before sending
   one line per flag, and any struck-out line
```

Rules for the sheet:

- Amount is a formula (`=Qty*Rate`), and so are Subtotal, VAT and Total. When
  the owner types a missing rate, the total must update by itself.
- The VAT rate sits in its own labelled cell so a shop in another country, or
  a zero-rated sale, changes one cell. Use 5% unless the price list or the
  owner says otherwise.
- "Valid for 7 days" is a default. If the owner gave a validity, use theirs.
- Currency: use the one in the price list. Do not add a symbol the price list
  does not use.
- Flagged rows are filled yellow. Nothing else is yellow.
- Keep it plain: one font, a bold header row, thin borders. The owner may
  paste their logo later.

## What to say when you hand it over

Keep the reply short and in the language the owner wrote in:

1. the file;
2. how many lines were priced and the total so far;
3. each flagged line with its reason, as a question the owner can answer in a
   word ("Sand: you sell per m3, the customer wrote 2 trip. How many m3?");
4. one reminder that they should look it over before sending it.

When the owner answers a flag, update that row, clear its yellow fill and note,
and give the file again.

## Example

Enquiry (photo of a handwritten list): "cement 50 bag, steel 12mm - 2 ton,
block 6" - 1500 nos, ~~block 4"~~, sand 2 trip, safety helmet 15".
Price list has cement, steel 12mm, block 6", block 4" and sand per m3, and no
helmets.

Result: three priced rows (cement, steel, block 6"); sand flagged because the
price list is per m3 and the customer wrote trips; helmets flagged because
there is no rate; block 4" listed under "Check before sending" as struck out.
The total covers the three priced rows and says so.
