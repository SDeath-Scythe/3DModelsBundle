"""python3 walkthrough/tools/make_tv.py   what the televisions show: a welcome page and a film of the sea, drawn from nothing."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "page", "data"); W, H, K = 1024, 596, 2
F = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if b else "Regular"), s * K)
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def fade(im, cols, y0, y1, a=1.0):
    """A band of colours from y0 down to the bottom; the last colour goes on below y1."""
    p = np.asarray(im).astype(float); y = np.clip((np.arange(H * K) / K - y0) / (y1 - y0), 0, 1) * (len(cols) - 1)
    c = np.stack([np.interp(y, range(len(cols)), [rgb(q)[k] for q in cols]) for k in range(3)], 1)[:, None]; r = int(y0 * K); p[r:] = p[r:] * (1 - a) + c[r:] * a
    return Image.fromarray(p.astype(np.uint8))


def hill(d, y, h, k, s, col): d.polygon([(0, H * K)] + [(x * K, (y - h * (.5 + .5 * math.sin(x * k + s)) - h * .35 * math.sin(x * k * 2.3 + s * 2)) * K) for x in range(0, W + 8, 8)] + [(W * K, H * K)], fill=col)


def save(im, name): im.convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(OUT, name + ".webp"), quality=86); print(name, os.path.getsize(os.path.join(OUT, name + ".webp")))


def welcome():
    im = fade(Image.new("RGB", (W * K, H * K)), ["#16283f", "#3f4f74", "#d58a68", "#f3c58c"], 0, 440); d = ImageDraw.Draw(im, "RGBA")
    for j in range(40): x, y = (j * 397) % W, (j * 131) % 190; d.ellipse([x * K, y * K, x * K + 3, y * K + 3], fill=(255, 243, 210, 220))
    hill(d, 420, 60, .006, 1, "#8a5a5a"); hill(d, 470, 56, .008, 3, "#5f4150"); hill(d, 520, 50, .007, 5.2, "#38304a")
    say = lambda t, x, y, f, col, an="ls": d.text((x * K, y * K), t, font=f, fill=col, anchor=an)
    say("Welcome", 64, 168, F(88), "#ffffff"); say("We wish you a pleasant stay", 68, 218, F(31, False), "#fbe7cf"); say("19:30", W - 64, 96, F(44), "#ffffff", "rs")
    for j, (a, b) in enumerate((("Breakfast", "6:30 to 10:30"), ("Gym", "Floor 1"), ("Reception", "Dial 0"), ("Check-out", "12:00"))):
        x = 64 + j * 228; d.rounded_rectangle([x * K, 436 * K, (x + 212) * K, 540 * K], 18 * K, fill=(20, 24, 40, 160)); say(a, x + 22, 482, F(26), "#ffffff"); say(b, x + 22, 516, F(21, False), "#f3c58c")
    save(im, "tv-welcome")


def sea():
    im = fade(Image.new("RGB", (W * K, H * K)), ["#2b3f70", "#d9785a", "#f6c07a"], 0, 330); d = ImageDraw.Draw(im, "RGBA"); d.ellipse([594 * K, 254 * K, 686 * K, 346 * K], fill="#fff0c4"); hill(d, 336, 52, .009, 4.2, "#4a3f58")
    im = fade(im, ["#c98a66", "#3d6c86", "#123a55"], 336, H); d = ImageDraw.Draw(im, "RGBA")
    for j in range(90):
        y = 338 + (j / 90) ** 1.6 * 250; w = 14 + (y - 330) * .9 * abs(math.sin(j * 7.1)); x = 640 - w / 2 + math.sin(j * 3.7) * (y - 330) * .3
        d.rectangle([x * K, y * K, (x + w) * K, (y + 2 + j / 40) * K], fill=(255, 226, 170, int(255 * (.5 - .4 * j / 90))))
    for q, col in (([(300, 418), (300, 300), (372, 408)], "#f4ead8"), ([(290, 412), (290, 322), (246, 408)], "#f4ead8"), ([(236, 420), (380, 420), (352, 446), (260, 446)], "#3a2a2a")): d.polygon([(x * K, y * K) for x, y in q], fill=col)
    save(im, "tv-sea")


welcome(); sea()
