"""Draw the blueprint sheet: python3 draw.py OUT.jpg"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import plan as P                                                                      # noqa: E402

FONTS = Path(__file__).resolve().parents[1] / 'page' / 'fonts'
S = 2                                                  # drawn at twice the size, then shrunk
W, PX = 2640, 80
BG, PAPER, INK, SOFT, LINE = '#F4F1EC', '#FFFFFF', '#2A2622', '#857D74', '#D9D2C8'
ACC, TINT, WAY, ROOM = '#B4552D', '#F6DFD3', '#EFEBE4', '#FBF8F3'
FILL = {'guest': PAPER, 'room': ROOM, 'way': WAY, 'staff': TINT}


def font(size, weight=500):
    return ImageFont.truetype(str(FONTS / f'poppins-latin-{weight}-normal.woff2'), size * S)


class Sheet:
    def __init__(self, h):
        self.im = Image.new('RGB', (W * S, h * S), BG)
        self.d = ImageDraw.Draw(self.im)

    def text(self, x, y, s, size, color=INK, weight=500, anchor='la'):
        self.d.text((x * S, y * S), s, font=font(size, weight), fill=color, anchor=anchor)

    def width(self, s, size, weight=500):
        return font(size, weight).getlength(s) / S


class Floor:
    """One floor's plan with its corner at (left, top) on the sheet."""

    def __init__(self, sheet, floor, left, top):
        self.s, self.d, self.f, self.left, self.top = sheet, sheet.d, floor, left, top
        self.x0, self.y1 = P.OUT[0], P.OUT[3]

    def p(self, x, y):
        return ((self.left + (x - self.x0) * PX) * S, (self.top + (self.y1 - y) * PX) * S)

    def box(self, x0, y0, x1, y1, fill=None, line=None, w=2, r=0):
        a, b = self.p(x0, y1), self.p(x1, y0)
        self.d.rounded_rectangle([*a, *b], r * PX * S, fill=fill, outline=line, width=int(w * S))

    def line(self, pts, color, w):
        self.d.line([self.p(*q) for q in pts], fill=color, width=int(w * S), joint='curve')

    def dots(self, pts, color, gap=.36, r=.055):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            n = max(1, round(((bx - ax) ** 2 + (by - ay) ** 2) ** .5 / gap))
            for i in range(n + 1):
                x, y = self.p(ax + (bx - ax) * i / n, ay + (by - ay) * i / n)
                k = r * PX * S
                self.d.ellipse([x - k, y - k, x + k, y + k], fill=color)

    def label(self, x, y, name, sub='', color=INK, size=34, clear=None):
        a = self.p(x, y)
        lines = name.split('\n')
        h = len(lines) * size * 1.15 + (30 if sub else 0)
        yy = a[1] / S - h / 2
        who = next((r[5] for r in self.f['rooms'] if r[1] < x < r[3] and r[2] < y < r[4]), 'guest')
        for i, (t, z) in enumerate([(t, size) for t in lines] + ([(sub, 25)] if sub else [])):    # clear the ground behind
            w, top = self.s.width(t, z, 600) / 2 + 8, yy + i * size * 1.15 + 5
            self.d.rounded_rectangle([a[0] - w * S, top * S, a[0] + w * S, (top + z * 1.22) * S], 8 * S,
                                     fill=clear or FILL[who])
        for s in lines:
            self.s.text(a[0] / S, yy, s, size, color, 600, 'ma'); yy += size * 1.15
        if sub:
            self.s.text(a[0] / S, yy + 4, sub, 25, SOFT if color == INK else color, 500, 'ma')

    # ------------------------------------------------------------- furniture, only as much as tells the room
    def item(self, x0, y0, x1, y1, r=.05, fill='#E9E3DA', line='#B9AFA3'):
        self.box(x0, y0, x1, y1, fill, line, 1.6, r)

    def round(self, x, y, k, seats=0):
        for i in range(seats):
            from math import cos, sin, pi
            a = pi / 4 + i * 2 * pi / seats
            self.item(x + cos(a) * (k + .27) - .2, y + sin(a) * (k + .27) - .2,
                      x + cos(a) * (k + .27) + .2, y + sin(a) * (k + .27) + .2, .12, '#F3EFE8')
        self.item(x - k, y - k, x + k, y + k, k)

    def stairs(self, x0, y0, x1, y1, along):
        """Two flights side by side: along 'x' or 'y'."""
        self.box(x0, y0, x1, y1, None, '#B9AFA3', 1.6)
        n = 14
        for i in range(1, n):
            if along == 'x':
                x = x0 + (x1 - x0) * i / n; self.line([(x, y0), (x, y1)], '#C9C0B5', 1.4)
            else:
                y = y0 + (y1 - y0) * i / n; self.line([(x0, y), (x1, y)], '#C9C0B5', 1.4)
        if along == 'x':
            self.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], '#A79C90', 3)
        else:
            self.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], '#A79C90', 3)

    def lift(self, x0, y0, x1, y1, color='#A79C90'):
        self.box(x0, y0, x1, y1, '#FFFFFF', color, 2.4)
        self.line([(x0, y0), (x1, y1)], color, 1.6); self.line([(x0, y1), (x1, y0)], color, 1.6)

    def bed(self, x0, y0, x1, y1, pillows):
        """Head at the wall named by pillows: 'l' or 'r'."""
        self.item(x0, y0, x1, y1, .08, '#F3EFE8')
        k = .42
        x = x0 + .06 if pillows == 'l' else x1 - .06 - k
        m = (y0 + y1) / 2
        self.item(x, y0 + .1, x + k, m - .05, .1, '#FFFFFF'); self.item(x, m + .05, x + k, y1 - .1, .1, '#FFFFFF')

    def wc(self, x0, x1, y0, y1):
        """A toilets room: basins by the door, cubicles at the back."""
        n = 2
        w = (x1 - x0) / n
        self.item(x0 + .05, y0 + 1.05, x0 + .5, y0 + 2.65)
        for i in range(n):
            a = x0 + w * i
            self.box(a, y1 - 1.45, a + w, y1, None, '#B9AFA3', 2)
            self.item(a + w / 2 - .2, y1 - .7, a + w / 2 + .2, y1 - .05, .18, '#FFFFFF')

    # --------------------------------------------------------------------------------------------- the floor
    def shell(self):
        f, front = self.f, self.f['front']
        if f is P.ROOF:
            return self.roof_shell()
        self.box(P.OUT[0], front - .56 if front < -8 else front - .3, P.OUT[2], P.OUT[3], INK)
        if front > -8:                                                                   # the porch in front
            self.box(P.OUT[0], P.OUT[1], P.OUT[2], front - .3, '#E8E2D8')
        if f is P.GROUND:
            self.box(*P.COURT_OUT, INK)
        for name, x0, y0, x1, y1, who in f['rooms']:
            self.box(x0, y0, x1, y1, FILL[who])
        for x0, y0, x1, y1 in f['open']:                                                 # no wall here
            self.box(x0 - .07, y0, x1 + .07, y1, FILL['guest']) if x0 == x1 else self.box(x0, y0 - .07, x1, y1 + .07, FILL['way'])
        # windows and glass: front and back
        for u in (P.U1, P.U2, P.C, P.U3, P.U4):
            m = (u[0] + u[1]) / 2
            if front > -8:
                self.box(u[0] + .1, front - .24, u[1] - .1, front - .08, '#CFE0E6')
            elif u != P.C:
                self.box(m - .9, -8.78, m + .9, -8.44, '#CFE0E6')
            else:
                self.box(u[0], -8.78, u[1], -8.44, '#CFE0E6')
            if u not in (P.U1, P.C) and front < -8 and not (self.f is P.MIDDLE and u in (P.U2, P.U4)):
                self.box(m - .9, 8.44, m + .9, 8.78, '#CFE0E6')

    def roof_shell(self):
        """Rooms that stand back from the edge, with the open roof round them."""
        f, e = self.f, P.ROOF_EAST
        self.box(*P.OUT, '#DDD6CB', INK, 5)
        for i in range(1, 18):                                                           # the roof's tiles
            self.line([(P.OUT[0] + .1, P.OUT[1] + i), (P.OUT[2] - .1, P.OUT[1] + i)], '#D0C8BC', 1.2)
        for i in range(1, 27):
            self.line([(P.OUT[0] + i, P.OUT[1] + .1), (P.OUT[0] + i, P.OUT[3] - .1)], '#D0C8BC', 1.2)
        self.box(P.OUT[0], f['front'] - .3, e + .56, P.OUT[3], INK)
        for name, x0, y0, x1, y1, who in f['rooms']:
            self.box(x0, y0, x1, y1, FILL[who])
        for x0, y0, x1, y1 in f['open']:
            self.box(x0, y0 - .07, x1, y1 + .07, FILL['way'])
        for u in (P.U1, P.U2, P.C, P.U3):
            self.box(u[0] + .1, f['front'] - .24, u[1] - .1, f['front'] - .08, '#CFE0E6')
        self.box(e + .1, -5.6, e + .46, -2.2, '#CFE0E6')

    def doors(self):
        for x, y, way, w, who in self.f['doors']:
            c = ACC if who == 'staff' else INK
            deep = .34 if abs(x) > 12.6 or x == P.ROOF_EAST + .33 or y > 8.4 or y == self.f['front'] else .07
            if y == self.f['front']:
                self.box(x - w / 2, y - .32, x + w / 2, y + .02, PAPER); continue
            if way == 'h':
                self.box(x - w / 2, y - deep, x + w / 2, y + deep, PAPER if who != 'staff' else TINT)
                self.line([(x - w / 2, y - .1), (x - w / 2, y + .1)], c, 4); self.line([(x + w / 2, y - .1), (x + w / 2, y + .1)], c, 4)
            else:
                self.box(x - deep, y - w / 2, x + deep, y + w / 2, PAPER if who != 'staff' else TINT)
                self.line([(x - .1, y - w / 2), (x + .1, y - w / 2)], c, 4); self.line([(x - .1, y + w / 2), (x + .1, y + w / 2)], c, 4)

    def arrow(self, x, y, dx, dy, color, k=.3):
        """A solid arrowhead whose tip is at x, y."""
        a = self.p(x, y)
        u = k * PX * S
        nx, ny = -dy, dx
        self.d.polygon([a, (a[0] - dx * u + nx * u * .7, a[1] + dy * u - ny * u * .7),
                        (a[0] - dx * u - nx * u * .7, a[1] + dy * u + ny * u * .7)], fill=color)

    def core(self, room):
        self.line([(-2.7, 3.36), (2.7, 3.36)], INK, 9)
        self.stairs(-12.44, 4.33, -10.14, 8.24, 'y')
        self.lift(*P.SERVICE_LIFT, ACC)
        self.lift(-2.62, 3.48, -.98, 5.66); self.lift(-.82, 3.48, .82, 5.66)
        self.stairs(-1.9, 5.94, 1.5, 8.24, 'x')
        self.label(-11.29, 3.0, 'Staff\nstairs', '', ACC, 28)
        self.label(-8.83, 4.0, room, '', ACC, 28)
        self.label(-8.83, 7.44, 'Service\nlift', '', ACC, 28, '#FFFFFF')
        self.label(-.9, 4.55, 'Lifts', '', INK, 30, '#FFFFFF')
        self.label(-.2, 7.09, 'Stairs', '', INK, 30)


def pill(sheet, x, y, s, size, fill, color, pad=24):
    w = sheet.width(s, size, 600) + pad * 2
    h = size * 1.9
    sheet.d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], h * S / 2, fill=fill)
    sheet.text(x + w / 2, y + h / 2, s, size, color, 600, 'mm')
    return w


def tag(f, x, y, s, fill, size=27):
    """A small pill centred on a plan point."""
    a = f.p(x, y)
    w = f.s.width(s, size, 600) + 36
    pill(f.s, a[0] / S - w / 2, a[1] / S - size * .95, s, size, fill, '#FFFFFF', 18)


def ground(f):
    f.shell()
    f.item(-7.1, -.95, -3.3, -.3, .05, '#DCD2C4')                                          # the desk
    f.round(0, -2.35, .55)
    f.item(-12.4, -5.6, -11.8, -2.4, .05, '#DCD2C4')                                       # the bar
    for y in (-5.2, -4.4, -3.6, -2.8):
        f.item(-11.6, y - .18, -11.24, y + .18, .18, '#F3EFE8')
    for x, y in ((-9.6, -4.9), (-5.9, -4.9)):
        f.item(x - 1.0, y - 1.15, x + 1.0, y - .55, .12, '#F3EFE8'); f.item(x - .5, y - .3, x + .5, y + .15, .06)
        f.item(x - 1.0, y + .4, x - .35, y + 1.0, .12, '#F3EFE8'); f.item(x + .35, y + .4, x + 1.0, y + 1.0, .12, '#F3EFE8')
    for x in (4.35, 6.70, 9.05, 11.40):
        for y in (-4.94, -2.42):
            if (x, y) != (11.40, -2.42):                                                   # the drinks stand there
                f.round(x, y, .42, 4)
    f.item(4.0, .15, 9.8, .75, .05, '#DCD2C4')                                             # the buffet
    f.wc(2.82, 5.16, 2.74, 7.52); f.wc(5.28, 7.62, 2.74, 7.52)
    f.item(-7.5, 7.5, -2.95, 8.2); f.item(-4.6, 5.0, -3.3, 6.6)                           # laundry machines, folding table
    f.item(-6.0, 2.0, -4.2, 2.7)
    f.item(12.0, 1.7, 12.45, 5.6); f.item(9.3, 2.6, 10.9, 5.2, .04, '#DCD2C4')           # cooking line, island
    f.item(7.84, 1.6, 8.3, 6.6)
    f.item(9.2, 7.7, 11.2, 8.24)
    f.lift(*P.FOOD_LIFT, ACC)
    f.core('Service\nhall'); courtyard(f)
    f.doors()
    f.dots([(0, -8.3), (0, -3.3)], INK); f.dots([(-.4, -2.9), (-3.6, -1.6)], INK); f.dots([(0, -1.6), (0, 2.6)], INK)
    f.dots([(.4, -2.7), (3.2, -2.7)], INK); f.dots([(0, 1.82), (3.6, 1.82)], INK)
    f.dots([(-13.25, 2.48), (-9.4, 2.48)], ACC); f.dots([(-8.83, 2.45), (-8.83, 6.1)], ACC); f.dots([(-8.83, 4.7), (-6.9, 4.7)], ACC)
    f.dots([(13.25, 7.61), (11.6, 7.61), (11.4, 5.9), (11.4, 1.4), (11.34, -.9)], ACC); f.dots([(11.4, 6.4), (8.2, 7.0)], ACC)
    f.dots([(0, 2.6), (1.9, 2.9), (1.9, 12.6)], INK)
    f.arrow(0, -7.75, 0, 1, INK, .42)
    f.arrow(-12.6, 2.48, 1, 0, ACC, .36); f.arrow(12.6, 7.61, -1, 0, ACC, .36)
    f.label(-9.55, -1.6, 'Lounge and bar', '34 m²'); f.label(-5.2, -1.85, 'Reception', '')
    f.label(7.75, -1.2, 'Restaurant', '71 m²'); f.label(-5.22, 1.6, 'Front office', '', ACC, 28)
    f.label(-5.6, 6.0, 'Laundry', '', ACC, 30)
    f.label(5.22, 2.2, 'Toilets', '', INK, 28); f.label(4.1, 4.95, 'Men', '', INK, 26); f.label(6.55, 4.95, 'Women', '', INK, 26)
    f.label(10.1, 3.9, 'Kitchen', '35 m²', ACC, 32)
    f.label(-1.35, 2.35, 'Lift lobby', '', INK, 28)
    tag(f, 2.6, -8.3, 'Main entrance', INK)
    # the ramp beside the steps: two runs of 1 in 12 and a landing to turn on
    f.item(-14.4, -10.22, -9.6, -8.9, 0, '#E3DDD3'); f.item(-14.4, -11.54, -9.6, -10.22, 0, '#E3DDD3'); f.item(-15.9, -11.54, -14.4, -8.9, 0, '#D3CABD'); f.item(-9.6, -10.22, -8.1, -8.9, 0, '#D3CABD')
    f.dots([(-9.6, -10.88), (-15.15, -10.88), (-15.15, -9.56), (-8.85, -9.56), (-8.85, -8.75), (-1.0, -8.75)], INK)
    f.label(-12.0, -10.22, 'Ramp', '1 in 12', INK, 28, '#E3DDD3')
    f.label(.1, 17.35, 'Moroccan courtyard', '159 m²', INK, 36, '#E3ECE6')


def courtyard(f):
    """An open court with a fountain, and a covered gallery round it behind arches."""
    x0, y0, x1, y1 = P.COURTYARD
    g = 1.8
    a, b, c, d = x0 + g, y0 + g, x1 - g, y1 - g
    f.box(x0, y0, x1, y1, WAY)
    f.box(a, b, c, d, '#E3ECE6')                                                           # open to the sky
    for i in range(11):                                                                    # its tiles
        t = i * (c - a) / 10
        f.line([(a + t, b), (a + t, d)], '#D3E0D8', 1.2); f.line([(a, b + t), (c, b + t)], '#D3E0D8', 1.2)
    for i in range(6):                                                                     # the columns of the arches
        t = i * (c - a) / 5
        for x, y in ((a + t, b), (a + t, d), (a, b + t), (c, b + t)):
            f.item(x - .13, y - .13, x + .13, y + .13, .13, '#A79C90', '#8E857B')
    m, n = (x0 + x1) / 2, (y0 + y1) / 2
    f.item(m - 1, n - 1, m + 1, n + 1, 1, '#FFFFFF', '#9FB3A9'); f.item(m - .7, n - .7, m + .7, n + .7, .7, '#CFE0E6', '#9FB3A9'); f.item(m - .2, n - .2, m + .2, n + .2, .2, '#FFFFFF', '#9FB3A9')
    for x in (m - 3.55, m + 3.55):
        for y in (n - 3.55, n + 3.55):
            f.item(x - .28, y - .28, x + .28, y + .28, .28, '#BFD2C4', '#9FB3A9')
    for s in (-1, 1):                                                                      # seats under the gallery
        f.item(m + s * 5.84 - .22, n - .22, m + s * 5.84 + .22, n + .22, .22)
        for y in (n - .75, n + .75):
            f.item(m + s * 5.80 - .33, y - .33, m + s * 5.80 + .33, y + .33, .14, '#F3EFE8')


def middle(f):
    f.shell()
    for x in (-11.9, -10.6, -9.3):
        f.item(x - .35, -8.1, x + .35, -6.2, .08)
    f.item(-8.35, -7.6, -7.85, -4.9); f.item(-9.3, -4.4, -8.0, -3.0, .1, '#F3EFE8')
    f.item(-6.5, -6.6, -3.9, -5.2, .08, '#D6E3DD', '#9FB3A9')                              # the pool table
    f.item(-7.5, -3.4, -7.0, -1.8, .05, '#DCD2C4'); f.item(-3.6, -3.4, -2.95, -1.7, .12, '#F3EFE8')
    f.item(-2.62, -7.6, -2.25, -1.8, .02, '#DCD2C4'); f.item(2.25, -7.6, 2.62, -1.8, .02, '#DCD2C4')
    f.item(-.6, -6.6, .6, -4.9, .06)
    for x, y in ((-1.4, -3.6), (.7, -3.6)):
        f.item(x, y, x + .75, y + .75, .16, '#F3EFE8')
    for x, y in ((6.23, -3.83), (7.73, -6.63), (4.63, -6.63)):
        f.round(x, y, .72, 6)
    f.item(11.3, -7.3, 12.4, -3.2, .04, '#DCD2C4')                                         # the stage
    f.item(4.4, 3.0, 6.0, 7.0, .3, '#DCD2C4')
    for y in (3.5, 4.4, 5.3, 6.2):
        f.item(3.75, y - .22, 4.2, y + .22, .12, '#F3EFE8'); f.item(6.2, y - .22, 6.65, y + .22, .12, '#F3EFE8')
    f.wc(-7.62, -5.28, 2.74, 7.52); f.wc(-5.16, -2.82, 2.74, 7.52)
    f.item(8.8, 2.4, 9.3, 6.4)
    for i in range(4):                                              # the prayer room: carpet, niche, screen, two places to wash, shoes
        for j in range(4): f.item(9.50 + .765 * i, 3.32 + 1.255 * j, 10.22 + .765 * i, 4.53 + 1.255 * j, .2, '#CFE0D6')
    f.item(10.3, 8.12, 11.72, 8.34, .04, '#F3EFE8'); f.item(9.5, 2.98, 10.7, 3.24, .03); f.item(9.5, 1.15, 9.95, 1.9, .06, '#FFFFFF'); f.item(9.5, 2.0, 9.95, 2.75, .06, '#FFFFFF'); f.item(12.15, 1.7, 12.5, 2.8, .05, '#DCD2C4')
    f.lift(*P.FOOD_LIFT, ACC)
    f.core('Staff\nroom')
    f.doors()
    f.dots([(0, 2.6), (0, .2)], INK); f.dots([(-11.34, 0), (11.7, 0)], INK)
    for x, y in ((-11.34, -1.6), (-5.22, -1.6), (4.6, -1.6), (8.4, -1.6), (7.02, 1.6), (11.7, 1.6)):
        f.dots([(x, 0), (x, y)], INK)
    f.dots([(0, 1.82), (-3.6, 1.82)], INK)
    f.dots([(8.2, 7.0), (8.4, 6.4), (8.4, .3)], ACC)
    f.label(-10.6, -3.7, 'Gym', '35 m²'); f.label(-5.2, -4.2, 'Billiard\nroom', '35 m²')
    f.label(0, -7.45, 'Library lounge', ''); f.label(7.3, -2.35, 'Event hall', '71 m²')
    f.label(5.22, 2.35, 'Meeting room', '35 m²', INK, 30); f.label(8.55, 1.95, 'Pantry', '', ACC, 24); f.label(11.02, 5.6, 'Prayer\nroom', '22 m²', INK, 30)
    f.label(-5.22, 2.2, 'Toilets', '', INK, 28); f.label(-6.35, 4.95, 'Men', '', INK, 26); f.label(-3.9, 4.95, 'Women', '', INK, 26)
    f.label(-1.35, 2.35, 'Lift lobby', '', INK, 28)


def bedroom(f, x0, front, bath_left):
    """A 4.8 m room on the front or the back row, its bathroom by the corridor."""
    q = (lambda y: -y) if front else (lambda y: y)

    def it(a, b, c, d, *k):
        lo, hi = sorted((q(b), q(d))); f.item(x0 + a, lo, x0 + c, hi, *k)
    bx = (0, 2.6) if bath_left else (2.2, 4.8)
    lo, hi = sorted((q(1.02), q(3.3)))
    f.box(x0 + bx[0], lo, x0 + bx[1], hi, '#EDF1F1', '#8E857B', 3)
    it(bx[0] + .15, 2.45, bx[1] - .7, 3.15, .2, '#FFFFFF'); it(bx[0] + .2, 1.15, bx[0] + .62, 1.75, .18, '#FFFFFF')
    lo, hi = sorted((q(4.3), q(6.2)))
    f.bed(x0 + (.1 if bath_left else 2.6), lo, x0 + (2.2 if bath_left else 4.7), hi, 'l' if bath_left else 'r')
    a = 3.95 if bath_left else .1
    it(a, 4.2, a + .7, 6.4, .04, '#DCD2C4'); it(2.0, 7.2, 2.8, 8.0, .2, '#F3EFE8')


def accessible(f, x0):
    """Room 05, for a wheelchair: a wide bathroom behind a sliding door, and a circle of 1.50 m to turn in."""
    f.box(x0 + 2.4, 1.02, x0 + 4.8, 4.68, '#EDF1F1', '#8E857B', 3)
    f.item(x0 + 3.6, 1.1, x0 + 4.75, 2.25, .05, '#DDE6E6'); f.item(x0 + 2.55, 1.1, x0 + 3.05, 1.75, .18, '#FFFFFF'); f.item(x0 + 4.1, 4.0, x0 + 4.75, 4.4, .15, '#FFFFFF')
    f.bed(x0 + 2.6, 5.85, x0 + 4.7, 7.5, 'r'); f.item(x0 + .05, 2.4, x0 + .6, 4.2, .04, '#DCD2C4'); f.item(x0 + .1, 5.0, x0 + .6, 6.2, .04, '#DCD2C4')


def bedrooms(f):
    f.shell()
    bedroom(f, -12.54, True, True); bedroom(f, -7.62, True, True)
    bedroom(f, -7.62, False, False); accessible(f, 2.82); bedroom(f, 7.74, False, False)
    # the apartment: a living room with a kitchen, then the bedroom with its bathroom by the corridor
    f.item(2.87, -3.4, 3.45, -1.1, .04, '#DCD2C4'); f.item(4.75, -3.19, 5.55, -2.39, .05)
    for x, y in ((5.15, -2.2), (5.15, -3.38), (4.56, -2.79), (5.74, -2.79)):
        f.item(x - .2, y - .2, x + .2, y + .2, .08, '#F3EFE8')
    f.item(5.85, -7.1, 6.7, -5.15, .14, '#F3EFE8'); f.item(4.8, -6.7, 5.4, -5.55, .06)
    f.line([(7.68, -8.34), (7.68, -1.02)], '#8E857B', 6); f.box(7.6, -8.17, 7.76, -7.27, ROOM)
    f.box(7.74, -3.42, 10.14, -1.02, '#EDF1F1', '#8E857B', 3); f.item(7.84, -1.8, 9.5, -1.1, .2, '#FFFFFF'); f.item(7.9, -2.9, 8.32, -2.3, .18, '#FFFFFF')
    f.bed(7.8, -6.35, 9.9, -4.25, 'l'); f.item(10.6, -1.68, 12.3, -1.08, .04, '#DCD2C4'); f.item(12.0, -6.0, 12.45, -4.6, .04, '#DCD2C4')
    f.item(-1.9, -7.3, .1, -6.55, .12, '#F3EFE8'); f.item(-1.4, -6.2, -.4, -5.7, .06)
    f.item(1.2, -6.6, 1.95, -5.85, .16, '#F3EFE8'); f.item(1.2, -5.2, 1.95, -4.45, .16, '#F3EFE8')
    for y in (4.6, 5.4):
        f.item(-9.85, y, -9.4, y + .7)
    f.core('Linen\nroom')
    f.doors()
    f.dots([(0, 2.6), (0, .2)], INK); f.dots([(-8.94, 0), (8.94, 0)], INK)
    for x, y in ((-8.94, -1.5), (-4.02, -1.5), (6.42, -1.5), (-6.42, 1.5), (4.02, 1.5), (8.94, 1.5)):
        f.dots([(x, 0), (x, y)], INK)
    f.dots([(-8.83, 6.1), (-8.83, .3)], ACC)
    for x, y, n in ((-9.0, -6.95, '01'), (-6.35, -6.95, '02'), (-3.8, 6.9, '06'), (4.0, 6.9, '05'), (8.9, 6.9, '04')):
        f.label(x, y, 'Room ' + n, '35 m²', INK, 32)
    f.label(5.0, -4.35, 'Apartment\n03', '71 m²', INK, 32)
    f.label(0, -3.4, 'Lounge', ''); f.label(-1.35, 2.35, 'Lift lobby', '', INK, 28)


def roof(f):
    f.shell()
    f.item(-12.0, -5.2, -10.0, -4.4, .1, '#F3EFE8'); f.item(-12.0, -3.2, -10.0, -2.4, .1, '#F3EFE8')        # massage beds
    f.item(-8.4, -5.6, -7.85, -4.2, .05, '#DCD2C4')
    f.item(-7.55, -6.37, -5.45, -4.67, .04, '#DCC7A8', '#A98E6B')                                           # the sauna
    f.item(-7.45, -6.27, -5.55, -5.75, .03, '#EAD9BE', '#A98E6B'); f.item(-5.95, -5.4, -5.55, -4.95, .03, '#8E857B')
    f.item(-7.3, -2.75, -5.9, -2.2, .05, '#DCD2C4')                                                        # its desk
    for x in (-4.5, -3.5):
        f.item(x - .33, -6.2, x + .33, -4.5, .12, '#F3EFE8')
    f.item(-1.9, -5.6, .0, -4.85, .12, '#F3EFE8'); f.item(-1.4, -4.5, -.4, -4.0, .06); f.item(.9, -5.0, 1.6, -4.3, .16, '#F3EFE8')
    f.item(2.95, -6.3, 4.65, -4.6, .2, '#F6DFD3', '#D9A98E')                                               # the ball pit
    for i in range(5):
        for j in range(5):
            f.item(3.17 + i * .32, -6.09 + j * .32, 3.31 + i * .32, -5.95 + j * .32, .07, '#B4552D' if (i + j) % 3 == 0 else '#9FB3A9' if (i + j) % 3 == 1 else '#FFFFFF')
    f.item(5.75, -6.3, 7.5, -5.0, .06, '#DCC7A8', '#A98E6B')                                               # the playhouse
    f.round(6.1, -2.9, .42, 4); f.item(7.25, -4.4, 7.55, -2.0, .04, '#DCD2C4')
    f.item(-6.02, 2.66, -4.42, 4.26, .5, '#FFFFFF', '#9FB3A9')                                             # the warm stone
    for y in (2.3, 3.5, 4.7):
        f.item(-7.57, y - .25, -7.15, y + .25, .18, '#CFE0E6', '#9FB3A9'); f.item(-3.29, y - .25, -2.87, y + .25, .18, '#CFE0E6', '#9FB3A9')
    f.item(-7.57, 7.75, -2.87, 8.29, .03, '#DCE8E4', '#9FB3A9'); f.item(-7.57, 6.4, -7.05, 7.75, .03, '#DCE8E4', '#9FB3A9')
    f.wc(2.82, 5.16, 2.74, 7.52); f.wc(5.28, 7.62, 2.74, 7.52)
    f.core('Spa\nlinen')
    # the machines
    for y in (5.9, 7.5):
        f.item(8.7, y - .6, 9.9, y + .6, .6, '#FFFFFF')
    f.item(10.9, 5.2, 12.7, 8.3, .05, '#FFFFFF'); f.item(11.2, 5.5, 12.4, 6.6, .55, '#E9E3DA'); f.item(11.2, 6.9, 12.4, 8.0, .55, '#E9E3DA')
    for x in (9.0, 10.4, 11.8):
        f.item(x - .5, 3.0, x + .5, 4.0, .5, '#FFFFFF'); f.item(x - .1, 3.4, x + .1, 3.6, .1, '#A79C90')
    for j in range(3):
        for i in range(3):
            f.item(8.7 + i * 1.3, -6.9 + j * 1.9, 9.9 + i * 1.3, -5.4 + j * 1.9, .02, '#5E7488', '#3F5263')
    f.doors()
    f.dots([(0, 2.6), (0, -7.6)], INK); f.dots([(-3.99, 0), (4.02, 0)], INK)
    for y in (-1.5, 1.6):
        f.dots([(-3.99, 0), (-3.99, y)], INK)
    f.dots([(4.02, 0), (4.02, -1.5)], INK); f.dots([(0, 1.82), (3.6, 1.82)], INK); f.dots([(-3.99, -1.7), (-4.6, -2.2), (-8.3, -2.2)], INK)
    f.dots([(-8.83, 6.1), (-8.83, 0), (-4.4, 0)], ACC); f.dots([(4.5, 0), (9.4, 0), (10.4, 2.4)], ACC)
    f.label(-10.9, -1.6, 'Massage', '26 m²', INK, 30); f.label(-5.1, -3.55, 'Spa and\nsauna', '26 m²', INK, 30)
    f.label(0, -2.4, 'Roof lounge', ''); f.label(5.0, -4.1, 'Playroom', '26 m²', INK, 30)
    f.label(-5.22, 1.55, 'Hammam', '23 m²', INK, 28); f.label(-4.9, 7.1, 'Steam', '', INK, 28)
    f.label(5.22, 2.2, 'Changing rooms', '', INK, 26); f.label(4.1, 4.95, 'Men', '', INK, 26); f.label(6.55, 4.95, 'Women', '', INK, 26)
    f.label(-1.35, 2.35, 'Lift lobby', '', INK, 28); f.label(0, -7.9, 'Terrace', '', INK, 30, '#DDD6CB')
    f.label(10.6, -1.0, 'Solar panels', '', ACC, 28, '#DDD6CB'); f.label(10.4, 2.35, 'Satellite dishes', '', ACC, 28, '#DDD6CB'); f.label(10.6, 4.65, 'Water and cooling', '', ACC, 28, '#DDD6CB')


def sheet(out):
    ph = (P.OUT[3] - P.OUT[1]) * PX
    head, gap, foot = 470, 320, 672
    more = (P.COURT_OUT[3] - P.OUT[3]) * PX                                                 # the courtyard behind the ground floor
    tops = [head + 150 + (more if i == 0 else more + 170 + i * (ph + gap)) for i in range(4)]         # 170: the ramp in front of the ground floor
    H = int(tops[-1] + ph + foot)
    s = Sheet(H)
    left = (W - (P.OUT[2] - P.OUT[0]) * PX) / 2
    s.text(left, 92, 'Hotel blueprint', 104, INK, 600)
    s.text(left, 212, 'every room where it belongs', 72, ACC, 600)
    x = left
    for who, name, c in (('guest', 'Guests', INK), ('staff', 'Staff only', ACC)):
        s.d.rounded_rectangle([x * S, 352 * S, (x + 52) * S, 404 * S], 12 * S, fill=FILL[who], outline=c, width=3 * S)
        s.text(x + 70, 378, name, 34, INK, 500, 'lm'); x += 110 + s.width(name, 34)
        x += 20
    for name, c in (('Guest route', INK), ('Staff route', ACC)):
        for i in range(4):
            s.d.ellipse([(x + i * 24) * S, 371 * S, (x + i * 24 + 12) * S, 383 * S], fill=c)
        s.text(x + 110, 378, name, 34, INK, 500, 'lm'); x += 150 + s.width(name, 34)
    for (key, f), top, fn in zip(P.FLOORS.items(), tops, (ground, middle, bedrooms, roof)):
        up = top - (more if key == 'ground' else 0)
        w = pill(s, left, up - 112, f['title'], 42, INK, '#FFFFFF', 34)
        s.text(left + w + 28, up - 72, f['about'], 38, SOFT, 500, 'lm')
        fl = Floor(s, f, left, top); fn(fl)
        if key == 'ground':
            s.text(left - 14, fl.p(0, 3.2)[1] / S, 'Staff', 27, ACC, 600, 'rm')
            s.text(left - 14, fl.p(0, 2.85)[1] / S, 'door', 27, ACC, 600, 'rm')
            r = fl.p(13.2, 0)[0] / S + 14
            s.text(r, fl.p(0, 8.05)[1] / S, 'Delivery', 27, ACC, 600, 'lm'); s.text(r, fl.p(0, 7.75)[1] / S, 'door', 27, ACC, 600, 'lm')
    y = tops[-1] + ph + 90
    s.text(left, y, 'What is where, and why', 52, INK, 600)
    notes = ['Roof floor: new, for the spa and the playroom, with the machines kept outside',
             'Moroccan courtyard: new, behind the lifts, through the back wall of the stairs',
             'Kitchen: new, right behind the restaurant, with its own delivery door',
             'Laundry: off the guest floor, next to the service lift',
             'Staff stairs and service lift: new, so carts never meet guests',
             'Event hall and meeting room: together, with a pantery above the kitchen',
             'Prayer room: on floor 1, in half of the old pantry, with its own place to wash',
             'Room 05: for a guest in a wheelchair, the back room nearest the lifts',
             'Ramp: beside the entrance steps, 1 in 12, with a landing to turn on',
             'Gym: in the far corner, away from the meeting room',
             'Toilets: on every public floor, a few steps from the lifts']
    notes[5] = notes[5].replace('pantery', 'pantry')
    for i, n in enumerate(notes):
        a, b = n.split(': ', 1)
        yy = y + 96 + i * 56
        s.d.ellipse([left * S, (yy + 14) * S, (left + 16) * S, (yy + 30) * S], fill=ACC)
        s.text(left + 36, yy, a, 34, INK, 600); s.text(left + 36 + s.width(a + '  ', 34, 600), yy, b, 34, SOFT, 500)
    im = s.im.resize((W, H), Image.LANCZOS)
    im.save(out, quality=92)
    print(out, im.size)


if __name__ == '__main__':
    bad = P.check()
    if bad:
        sys.exit('\n'.join(bad))
    sheet(sys.argv[1])
