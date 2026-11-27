#!/usr/bin/env python3
"""Lint Malayalam for the written register. usage: spoken_lint.py file.txt | reel.json"""
import json, re, sys

FORMAL = {
    "ചെയ്യുക": "ചെയ്യൂ / ചെയ്താ മതി", "ആകുന്നു": "ആണ്", "ചെയ്യുന്നതാണ്": "ചെയ്യും", "ചെയ്യേണ്ടതാണ്": "ചെയ്യണം",
    "ലഭിക്കും": "കിട്ടും", "ലഭിക്കുന്ന": "കിട്ടുന്ന", "സാധിക്കും": "പറ്റും", "കഴിയും": "പറ്റും", "നൽകും": "തരും / കൊടുക്കും",
    "നൽകുന്നു": "തരുന്നുണ്ട്", "നൽകുന്നതാണ്": "തരാം", "ആവശ്യമാണ്": "വേണം", "ആവശ്യമില്ല": "വേണ്ട", "ആരംഭിക്ക": "തുടങ്ങ-",
    "പൂർത്തിയാക്ക": "തീർക്ക-", "ഉപയോഗിക്ക": "use ചെയ്യ-", "സഹായിക്കുന്നു": "help ചെയ്യും", "എന്നാൽ ": "പക്ഷേ ",
    "കൂടാതെ": "പിന്നെ", "അതിനാൽ": "അതോണ്ട്", "എന്തെന്നാൽ": "കാരണം", "പ്രകാരം": "(drop it)", "മുഖേന": "വഴി",
    "സംബന്ധിച്ച്": "കുറിച്ച് / (drop it)", "ഉപഭോക്താ": "customer", "ഉപയോക്താ": "user", "വ്യാപാര": "business",
    "സ്ഥാപന": "കട / company", "വിശദാംശ": "details", "ഉണ്ടായിരിക്കും": "ഉണ്ടാവും", "ശ്രദ്ധിക്കുക": "ശ്രദ്ധിക്കണേ",
    "വളരെ ": "നല്ല / ഭയങ്കര ", "ഇപ്രകാരം": "ഇങ്ങനെ", "അപ്രകാരം": "അങ്ങനെ", "നിർമ്മിക്ക": "ഉണ്ടാക്ക-", "പരിശോധിക്ക": "നോക്ക- / check ചെയ്യ-",
    "ആവശ്യപ്പെട": "ചോദിക്ക-", "അനുവാദം": "OK / സമ്മതം", "സന്ദേശ": "message", "ഉത്തരവ്": "order",
}
PARTICLES = ["തന്നെ", "അത്രേയുള്ളൂ", "കേട്ടോ", "അല്ലേ", "പിന്നെ", "ശരിക്കും", "ഒന്ന് ", "മതി", "ഇല്ലേ"]

def lines_of(path):
    raw = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        return [b["say"] for b in json.loads(raw)["beats"]]
    return [l.strip() for l in raw.splitlines() if l.strip()]

def main(path):
    beats = lines_of(path); issues = 0; sents = []; words = 0
    for i, beat in enumerate(beats, 1):
        for s in [x.strip() for x in re.split(r"(?<=[.?!])\s+", beat) if x.strip()]:
            n = len(s.split()); sents.append(n); words += n
            flags = [f"{k.strip()} -> {v}" for k, v in FORMAL.items() if k in s]
            if n > 9: flags.append(f"{n} words in one breath, split it")
            if re.search(r"\d", s): flags.append("digit in a spoken line, write the number in words")
            if s.endswith("ുന്നു."): flags.append("ends in -ുന്നു, the written present; try -ും or -ുന്നുണ്ട്")
            if flags:
                issues += len(flags); print(f"beat {i}: {s}")
                for f in flags: print(f"    ! {f}")
    text = " ".join(beats); used = [p.strip() for p in PARTICLES if p in text]
    q = sum(1 for b in beats for c in b if c == "?")
    avg = sum(sents) / max(1, len(sents))
    print("-" * 60)
    print(f"{len(beats)} beats · {len(sents)} sentences · {words} words · {avg:.1f} words a sentence")
    print(f"at 2.3 words a second: about {words / 2.3:.0f}s")
    print(f"particles used: {', '.join(used) if used else 'none (add one or two)'}")
    print(f"questions: {q}" + ("" if q else " (add one the listener is already asking)"))
    score = max(0, 100 - issues * 12 - (0 if used else 10) - (0 if q else 8) - (10 if avg > 7 else 0))
    print(f"SPOKEN SCORE {score}  {'PASS' if score >= 80 else 'REWRITE'}")

if __name__ == "__main__":
    main(sys.argv[1])
