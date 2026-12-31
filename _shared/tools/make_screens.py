"""python3 _shared/tools/make_screens.py   the pictures on the screens and on the paper of the reception desk, drawn from nothing."""
import os, random
from PIL import Image, ImageDraw, ImageFont
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
F = lambda s, b=True: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf" % ("Bold" if b else "Regular"), s)


def rooms(path):
    """The front desk's own program: every room as a tile, colored by its state, and today's arrivals beside them."""
    W, H = 1024, 640; im = Image.new("RGB", (W, H), "#eef0ee"); d = ImageDraw.Draw(im); r = random.Random(4)
    d.rectangle([0, 0, W, 62], fill="#23303a"); d.text((26, 16), "Front desk", font=F(27), fill="#ffffff")
    for i, t in enumerate(("Rooms", "Arrivals", "Bills")): d.text((300 + 140 * i, 20), t, font=F(22, i == 0), fill="#ffffff" if i == 0 else "#aab6bd")
    d.rectangle([300, 56, 376, 62], fill="#d9a441"); d.ellipse([W - 58, 14, W - 24, 48], fill="#d9a441")
    col = {"free": "#7fb08a", "guest": "#5f8fb4", "clean": "#e3b25a"}
    for f in range(6):
        y = 92 + 80 * f; d.text((22, y + 20), f"{7 - f}", font=F(24), fill="#5b666c")
        for k in range(6):
            x = 60 + 98 * k; c = col[r.choice(("free", "guest", "guest", "guest", "clean"))]
            d.rounded_rectangle([x, y, x + 88, y + 68], 9, fill=c); d.text((x + 12, y + 8), f"{7 - f}0{k + 1}", font=F(23), fill="#ffffff")
            d.rounded_rectangle([x + 12, y + 44, x + 12 + r.randint(30, 62), y + 52], 4, fill="#ffffff")
    for i, (k, c) in enumerate(col.items()):
        d.rounded_rectangle([60 + 150 * i, 590, 82 + 150 * i, 612], 5, fill=c); d.text((92 + 150 * i, 588), {"free": "Free", "guest": "Guest", "clean": "Cleaning"}[k], font=F(20, 0), fill="#3a444a")
    d.rounded_rectangle([676, 92, W - 24, 616], 14, fill="#ffffff"); d.text((700, 110), "Arriving today", font=F(24), fill="#23303a")
    for i in range(6):
        y = 158 + 62 * i; d.ellipse([700, y, 740, y + 40], fill=("#c7d3da", "#e6d3b4", "#cfdcc9")[i % 3]); d.rounded_rectangle([754, y + 4, 754 + r.randint(90, 150), y + 15], 5, fill="#6e7a80"); d.rounded_rectangle([754, y + 23, 754 + r.randint(50, 90), y + 32], 4, fill="#c3cacd")
    d.rounded_rectangle([700, 548, W - 48, 596], 24, fill="#23303a"); d.text((784, 560), "Check in", font=F(22), fill="#ffffff"); im.save(path, quality=90)


def pay(path):
    """A small payment screen, upright, with no bank or card brand on it."""
    W, H = 384, 320; im = Image.new("RGB", (W, H), "#f3f5f4"); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 44], fill="#23303a"); d.text((16, 9), "Payment", font=F(22), fill="#ffffff")
    d.text((W / 2, 92), "Hold card here", font=F(30), fill="#23303a", anchor="mm")
    for i in range(3): q = 26 + 24 * i; d.arc([W / 2 - q - 40, 200 - q, W / 2 + q - 40, 200 + q], -48, 48, fill="#2f7f86", width=9)
    d.rounded_rectangle([W / 2 - 96, 172, W / 2 - 40, 212], 6, fill="#d9a441"); d.rounded_rectangle([112, 276, W - 112, 290], 6, fill="#c3cacd"); im.save(path, quality=90)


def leaflets(path):
    """Four leaflet covers side by side, each with one of our own pictures."""
    W, H = 1024, 512; im = Image.new("RGB", (W, H), "#ffffff"); d = ImageDraw.Draw(im); w = W // 4
    for i, (pic, t, s, c) in enumerate((("art_town", "City walks", "Old streets by foot", "#7a4a34"), ("art_sea", "By the sea", "Beaches and boats", "#1f5a69"), ("art_dunes", "Desert day", "Dunes at sunset", "#8a452c"), ("art_arches", "Art and craft", "Markets and makers", "#a8583c"))):
        p = Image.open(os.path.join(O, pic + ".jpg")).convert("RGB"); k = max(w / p.width, 330 / p.height); p = p.resize((int(p.width * k) + 1, int(p.height * k) + 1)); x = (p.width - w) // 2; y = (p.height - 330) // 2
        im.paste(p.crop((x, y, x + w, y + 330)), (w * i, 0)); d.rectangle([w * i, 330, w * (i + 1) - 1, H], fill=c); d.text((w * i + 22, 356), t, font=F(33), fill="#ffffff"); d.text((w * i + 22, 402), s, font=F(20, 0), fill="#f1e6d8")
        for j in range(3): d.rounded_rectangle([w * i + 22, 446 + 16 * j, w * i + (190, 160, 110)[j], 453 + 16 * j], 3, fill="#e9d9c6")
    im.save(path, quality=90)


for f, n in ((rooms, "screen_rooms"), (pay, "screen_pay"), (leaflets, "print_leaflets")): f(os.path.join(O, n + ".jpg"))
