---
name: ml-spoken
description: >-
  Turn written, textbook Malayalam into Malayalam the way a person actually
  talks, and check a script for stiff, machine-sounding lines. Use whenever a
  reel script, voiceover, caption, ad, WhatsApp reply or DM is in Malayalam,
  when the user says "this sounds computer generated", "make it like a person
  talking", "natural Malayalam", "samsaarikkunna pole", or before any
  Malayalam line is recorded or sent to a text-to-speech voice.
---

# ml-spoken

Written Malayalam and spoken Malayalam are two registers. A script in the
written one sounds like a news bulletin or a government notice the moment it
is said out loud, and no voice fixes that. This skill rewrites into the spoken
register and then checks the result with a tool that actually runs.

```bash
python3 spoken_lint.py script.txt          # one line per sentence
```

## The test

Read the line as if to a friend who runs a shop, across a tea glass. If you
would not say it that way to them, it is not done.

## Rules

1. **Verbs end the way speech ends.** ചെയ്യുക, ആകുന്നു, ചെയ്യുന്നതാണ്,
   ചെയ്യേണ്ടതാണ് are notice-board forms. Speech uses ചെയ്യൂ, ചെയ്താ മതി,
   ചെയ്യണം, ചെയ്തോളും, ആണ്.
2. **Spoken words over Sanskritised ones.** കിട്ടും not ലഭിക്കും. പറ്റും not
   സാധിക്കും. തരും not നൽകും. വേണം not ആവശ്യമാണ്. തുടങ്ങാം not ആരംഭിക്കാം.
   പക്ഷേ not എന്നാൽ. പിന്നെ not കൂടാതെ.
3. **English stays English where a Malayali says it in English.** order,
   customer, menu, stock, reply, try, check, free, comment. Do not translate
   them. ഉപഭോക്താവ് for customer is the fastest way to sound like a machine.
4. **Short sentences. One breath each.** Eight words or fewer. A list of three
   becomes three sentences.
5. **Particles carry the feeling.** തന്നെ, അത്രേയുള്ളൂ, കേട്ടോ, അല്ലേ, ഒന്ന്,
   പിന്നെ, ശരിക്കും. One or two per reel, never one per line.
6. **Contractions are allowed and are what a person does.** ചോദിച്ചാ for
   ചോദിച്ചാൽ, തുടങ്ങുമ്പോ for തുടങ്ങുമ്പോൾ, എന്താന്ന് for എന്താണെന്ന്,
   കൊടുത്താ മതി. Keep them light so every region follows.
7. **Questions the listener is already asking.** "എങ്ങനെ തുടങ്ങും?" then the
   answer. It gives the voice somewhere to rise.
8. **Numbers in words for a voice, digits on screen.** മൂന്ന്, ഇരുപത്തിരണ്ട്.
9. **Address one person.** നിങ്ങളുടെ കട, not ബിസിനസ് ഉടമകൾ.
10. **Never promise in a stiff voice what a friend would say plainly.** "ഞാൻ
    പറഞ്ഞു തരാം" beats "വിശദാംശങ്ങൾ നൽകുന്നതാണ്".

## A reference line

"കടയിലെ WhatsApp orders ഇനി paper-ൽ എഴുതണ്ട. ഈ AI Malayalam-ൽ തന്നെ order
എടുത്തോളും." and "Address, പേര്, പിന്നെ ഒരു ശരി. അത്രേയുള്ളൂ." Match that
register. A comfortable speaking pace is 2.1 to 2.6 words a second.

## Output

The rewritten lines, the lint result, and one sentence on what changed. If the
lint is clean but a line still reads like a notice, say so and rewrite it; the
tool catches words, not rhythm.

Made by @yaseenbuilds. Free to use and change.
