"""A board with the times of the five daily prayers, in Arabic and in English, with a clock at the top. 0.60 m wide and 0.86 m high. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from arabic import *

a = args()
root = start("prayer-clock")
W, H = .60, .86; dark, br, lit, wood = mat("plate_dark", "#22262b", .38, coat=.3), mat("brass_brushed", "#c8a45c", .28, metal=1), mat("digits_lit", "#ffd9a0", .5, emit="#ffc879", estr=2.2), mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3)
gold = mat("letters_gold", "#dcb866", .5); glass = mat("screen_black", "#08090b", .15, coat=.5)
for i, s in enumerate((-1, 1), 1): box(f"frame_side_{i}", (.030, .040, H), (s * (W / 2 - .015), -.020, 0), root, wood, .003, grain="z"); box(f"frame_end_{i}", (W - .0604, .040, .030), (0, -.020, s * (H / 2 - .015)), root, wood, .003)
box("board", (W - .0604, .022, H - .0604), (0, -.011, 0), root, dark, .001)
arabic("title_arabic", "مواقيت الصلاة", .044, root, gold, (0, -.0224, .350)); letters("title", "PRAYER TIMES", .020, root, gold, (0, -.0224, .308), spacing=1.3, res=6)
box("clock_screen", (.300, .006, .110), (0, -.0250, .215), root, glass, .002)
def digits(n, t, x, z, size): letters(n, t, size, root, lit, (x, -.0284, z), spacing=1.12, res=5)
digits("clock_digits", "12:05", 0, .215, .098); rows = [("FAJR", "الفجر", "5:12"), ("DHUHR", "الظهر", "12:15"), ("ASR", "العصر", "3:20"), ("MAGHRIB", "المغرب", "5:38"), ("ISHA", "العشاء", "7:05")]
for i, (en, ar, t) in enumerate(rows):
    z = .100 - .108 * i; box(f"line_{i+1}", (.500, .002, .0016), (0, -.0228, z + .054), root, br, 0); letters(f"name_{i+1}", en, .021, root, gold, (-.190, -.0224, z), spacing=1.15, res=5); arabic(f"name_arabic_{i+1}", ar, .036, root, gold, (.190, -.0224, z), res=5)
    box(f"time_screen_{i+1}", (.150, .006, .070), (0, -.0250, z), root, glass, .002); digits(f"time_{i+1}", t, 0, z, .056)
finish(a, {"02_rows": dict(direction=(-.35, -1, .1), box=((-.27, -.03, -.25), (.27, 0, .14)), lens=65)}, hero=(-.35, -1, .08))
