# Claude skills by @yaseenbuilds

Free skills you can add to Claude. Each one is a small folder that teaches Claude one job and the rules for doing it properly. Made for shops, job seekers and creators in Kerala and the Gulf.

Ee skills ellaam free aanu. ZIP download cheythu Claude-il upload cheythaal mathi.

## The skills

| Skill | What it does | Download |
|---|---|---|
| **shop-quotation** | A customer's list (photo or WhatsApp message) plus your price list becomes a quotation in one fixed format. Rates come only from your price list. Anything unclear is flagged, not guessed. | [zips/shop-quotation.zip](zips/shop-quotation.zip) |
| **ml-spoken** | Turns written, notice-board Malayalam into Malayalam the way a person talks, and scores the result. | [zips/ml-spoken.zip](zips/ml-spoken.zip) |
| **gulf-cv** | A few lines about you become a one-page CV for a Gulf job, with a short cover note. It writes only what you told it and asks for what is missing. | [zips/gulf-cv.zip](zips/gulf-cv.zip) |
| **salary-tracker** | Paste a month of bank SMS and get an Excel file showing where the money went, by category. | [zips/salary-tracker.zip](zips/salary-tracker.zip) |

## How to add a skill to Claude

1. Download the ZIP. Do not unzip it.
2. In Claude, open **Settings → Capabilities** and turn on **Create and edit files**.
3. Open **Customize → Skills**, press **+**, choose **Upload a skill**, and pick the ZIP.
4. Start a new chat and ask in your own words. Claude picks the skill when the job comes up.

Malayalam-il:

1. ZIP download cheyyuka. Thurakkanda.
2. Claude → Settings → Capabilities → "Create and edit files" on aakkuka.
3. Claude → Customize → Skills → "+" → Upload a skill → ZIP kodukkuka.
4. Puthiya chat thurannu chodikkuka.

Custom skills can be uploaded on every Claude plan, including Free, according to Anthropic's help page "Use skills in Claude".

## What to ask, once a skill is added

- **shop-quotation:** send the customer's list and your price list, then: "Ithinu oru quotation undaakki tharamo?"
- **ml-spoken:** paste your Malayalam, then: "Ithu samsaarikkunna pole aakki tharamo?"
- **gulf-cv:** write your name, job, years, companies, what you did, education, visa status and notice period, then: "Oru CV venam."
- **salary-tracker:** paste a month of bank SMS, then: "Ente shambalam evide poyi?"

## Read this before you use them

- **Check the result yourself.** A quotation, a CV and a money summary all carry your name. The skills flag what they could not read; you still read the final file.
- **shop-quotation** never invents a rate. No price list, no rates.
- **gulf-cv** does not promise a job. It makes the CV clean and true.
- **salary-tracker:** delete OTP messages before pasting, and never give a PIN, password or CVV. The skill does not ask for them. It shows numbers; it gives no investment advice.
- **ml-spoken** includes a small Python script (`spoken_lint.py`) that scores a text. The other three skills are instructions only, with no code.

## What is in this repo

```
shop-quotation/    the skill folder, readable here
ml-spoken/
gulf-cv/
salary-tracker/
zips/              the same four skills, packed for upload
examples/          demo input and output (demo names, demo numbers)
```

Everything in `examples/` is invented demo data.

## Who made this

Muhammed Yaseen, [@yaseenbuilds](https://www.instagram.com/yaseenbuilds/) on Instagram. Free to use and change.
