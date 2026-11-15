"""hw_clean.py - tidy text pasted from ChatGPT / websites / Word before it goes to hw_parser.
Whitespace and invisible-character cleanup only (never touches [ ] | * # _ so parser syntax stays safe)."""
import re

_ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff\u00ad"), None)
_REPLACE = {
    "\u00a0": " ", "\u2009": " ", "\u202f": " ", "\u2003": " ", "\u2002": " ",   # odd spaces
    "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',                 # smart quotes
    "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u2026": "...",              # dashes, ellipsis
    "\t": "  ",
}


def clean_text(text):
    t = (text or "").replace("\r\n", "\n").replace("\r", "\n").translate(_ZERO_WIDTH)
    for a, b in _REPLACE.items():
        t = t.replace(a, b)
    out = []
    for ln in t.split("\n"):
        body = ln.strip(" ")
        lead = len(ln) - len(ln.lstrip(" "))                  # keep leading indent (nested lists)
        out.append((" " * lead + re.sub(r" {2,}", " ", body)) if body else "")
    t = "\n".join(out)
    t = re.sub(r"\n{3,}", "\n\n", t)                          # many blank lines -> one paragraph gap
    return t.strip("\n")