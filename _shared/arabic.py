"""Arabic words as lettering. Neither Blender nor a plain font joins Arabic letters, so this picks each letter's joined shape and puts the line in the order the eye sees it."""
import unicodedata
from lettering import *

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"       # DejaVu Sans Bold, a free font; only the outlines of the letters used end up in a model
FORMS = {}                                                          # letter -> its shapes: alone, end, start, middle
for c in range(0xFE80, 0xFEF5):
    try: kind, base = unicodedata.decomposition(chr(c)).split()
    except ValueError: continue
    FORMS.setdefault(chr(int(base, 16)), {})[kind.strip("<>")] = chr(c)


def shaped(text):
    """The text with joined letters, left to right as it is drawn."""
    out = []
    for w in text.split(" "):
        w = w.replace("لا", "\ufefb"); s = ""
        for i, c in enumerate(w):
            f = FORMS.get(c)
            if not f: s += c; continue
            before = i > 0 and "initial" in FORMS.get(w[i - 1], {}); after = "initial" in f and i + 1 < len(w) and ("final" in FORMS.get(w[i + 1], {}) or w[i + 1] == "\ufefb")
            s += f["medial" if before and after else "final" if before and "final" in f else "initial" if after else "isolated"]
        out.append(s[::-1])
    return " ".join(out[::-1])


def arabic(name, text, size, root, m, loc=(0, 0, 0), **k):
    """Like letters(), for an Arabic word."""
    return letters(name, shaped(text), size, root, m, loc, font=FONT, **{"spacing": 1.0, "res": 6, **k})
