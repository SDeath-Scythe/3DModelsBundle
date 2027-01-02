"""Draw the restaurant's blueprint sheet: python3 restaurant/blueprint/draw.py OUT.jpg"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import plan as P

FONTS = Path(__file__).resolve().parents[2] / 'walkthrough' / 'page' / 'fonts'
S, W, H, PX = 2, 2640, 1770, 46
BG, INK, SOFT, LINE, ACC = '#F4F1EC', '#2A2622', '#857D74', '#D9D2C8', '#9A5B34'
FILL = dict(guest='#FFFFFF', staff='#F3E1D5', air='#E6ECE4', void='#EDE9E2', roof='#DDD6CB')
im = Image.new('RGB', (W * S, H * S), BG); d = ImageDraw.Draw(im)
def font(z, w=500): return ImageFont.truetype(str(FONTS / f'poppins-latin-{w}-normal.woff2'), int(z * S))
def text(x, y, s, z, c=INK, w=500, a='la'): d.text((x * S, y * S), s, font=font(z, w), fill=c, anchor=a)


class Plan:
    def __init__(self, floor, left, bottom): self.f, self.l, self.b = floor, left, bottom          # (left, bottom) = where x = 0, y = 0 lands
    def p(self, x, y): return ((self.l + x * PX) * S, (self.b - y * PX) * S)
    def box(self, x0, y0, x1, y1, fill=None, line=None, w=1.6, r=0):
        d.rounded_rectangle([*self.p(x0, y1), *self.p(x1, y0)], r * PX * S, fill=fill, outline=line, width=int(w * S))
    def line(self, pts, c, w): d.line([self.p(*q) for q in pts], fill=c, width=int(w * S), joint='curve')
    def it(self, x, y, w, h, r=.05, fill='#E9E3DA', line='#A99E91'): self.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill, line, 1.4, min(r, w / 2, h / 2))
    def seat(self, x, y, k=.46): self.it(x, y, k, k, .14, '#FBF8F3')
    def table(self, x, y, w=.7, h=None, seats='lr', round_=False):
        h = h or w
        for s in seats: dx, dy = dict(l=(-1, 0), r=(1, 0), t=(0, 1), b=(0, -1))[s]; self.seat(x + dx * (w / 2 + .26), y + dy * (h / 2 + .26))
        self.it(x, y, w, h, w / 2 if round_ else .05)
    def label(self, x, y, s, sub='', z=23, c=INK, bg=None):
        lines = s.split('\n'); X, Y = [v / S for v in self.p(x, y)]; h = len(lines) * z * 1.15 + (18 if sub else 0); y0 = Y - h / 2
        for t, q, w in [(t, z, 600) for t in lines] + ([(sub, 16, 500)] if sub else []):
            wd = font(q, w).getlength(t) / S / 2 + 7
            if bg: d.rounded_rectangle([(X - wd) * S, y0 * S, (X + wd) * S, (y0 + q * 1.3) * S], 5 * S, fill=bg)
            text(X, y0, t, q, SOFT if w == 500 else c, w, 'ma'); y0 += q * 1.15
    def dots(self, pts, c=INK, gap=.33, r=.05):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            n = max(1, round(math.hypot(bx - ax, by - ay) / gap))
            for i in range(n + 1):
                x, y = self.p(ax + (bx - ax) * i / n, ay + (by - ay) * i / n); k = r * PX * S; d.ellipse([x - k, y - k, x + k, y + k], fill=c)
    def shell(self, y0, ground=False):
        t = .24
        self.box(P.X0 - t, y0 - .12, P.X1 + t, P.MID + .2, INK); self.box(P.X0 - t, P.MID, P.X1 + t, P.BACK + t, INK)
        for n, a, b, c, e, who in self.f['rooms']: self.box(a, b, c, e, FILL[who])
    def doors(self):
        for x, y, way, w in self.f['doors']:
            a, b = (w / 2, .13) if way == 'h' else (.13 if abs(x) < 8 else .2, w / 2); self.box(x - a, y - b, x + a, y + b, '#FFFFFF')
    def stairs(self, up=True):
        x0, y0, x1, y1 = P.STAIRS; m = (y0 + y1) / 2
        for i in range(13): x = x0 + 1.38 + i * .235; self.line([(x, y0 + .05), (x, y1 - .05)], '#B9AFA3', 1.3)
        self.line([(x0 + 1.38, m), (x0 + 4.2, m)], '#8E857B', 3)
    def glass(self, x0, x1, y): self.box(x0, y - .1, x1, y + .06, '#BFD8E0')


g = Plan(P.GROUND, 470, 1290); u = Plan(P.UPPER, 1320, 1290); r = Plan(P.ROOF, 2170, 1290)

# ---------------------------------------------------------------- ground floor
g.box(-8.64, -6.9, 8.64, -4.8, '#E3DED6')                                         # pavement
g.shell(0)
g.box(-8.64, -4.92, 8.64, -.12, '#B9B2A8'); g.box(*P.TERRACE, FILL['air'])
for i in range(1, 7): g.line([(-8.4 + i * 2.4, -4.8), (-8.4 + i * 2.4, -.14)], '#D5DDD3', 1.2)
g.line([(-8.4, -2.4), (8.4, -2.4)], '#AEB7AB', 2)                                # edge of the floor above
for i in range(4): g.box(4.8, -4.8 - .3 * i - .3, 7.2, -4.8 - .3 * i, '#FFFFFF', '#A99E91', 1.3)
g.it(-2.1, -4.5, 12.3, .5, .05, '#C9D6BE', '#8FA083'); g.it(7.85, -4.5, .9, .5, .05, '#C9D6BE', '#8FA083')
g.glass(-4.8, 4.8, 0)
for x in (-7.2, -4.2, -1.2, 1.8):                                                 # rattan groups and square tables outside
    g.it(x, -1.1, 1.5, .7, .1, '#E2CDB4'); g.it(x, -2.0, .75, .75); g.it(x, -2.9, .7, .7, .1, '#E2CDB4')
for x, y in ((-5.7, -2.35), (-2.7, -2.35), (.3, -2.35), (3.55, -1.3)): g.table(x, y, .8, seats='tb')
# lounge: a banquette along the niches on the left wall, loose tables, the counter at the back on the right
g.it(-8.05, 4.1, .6, 7.2, .08, '#EFE6D8')
for y in (1.25, 2.70, 4.15, 5.60, 7.0): g.table(-7.3, y, .7, seats='r', round_=True)
for x, y in ((-4.6, 1.6), (-4.6, 4.1), (-4.6, 6.5)): g.table(x, y, .9, seats='lrtb', round_=True)
for x, y in ((-1.55, 1.55), (1.0, 1.55), (4.0, 1.55)): g.table(x, y, .8, seats='lr')
g.it(-1.9, 4.15, 1.56, .92, .4); [g.seat(-1.9 + a, 4.15 + b) for a in (-.38, .38) for b in (-.75, .75)]
g.it(1.35, 4.15, .7, .7, .35); g.it(.42, 4.15, .75, .75, .25, '#FBF8F3'); g.it(2.28, 4.15, .75, .75, .25, '#FBF8F3')
g.it(6.57, 6.0, 3.66, .7, .05, '#D9C7B2'); g.it(5.09, 6.45, .7, 1.0, .05, '#D9C7B2'); g.it(6.9, 8.2, 2.42, .4, .03, '#D9C7B2')
g.it(5.34, 8.12, .6, .55, .03, '#D9C7B2'); g.it(8.12, 7.28, .55, .6, .03, '#D9C7B2')                              # the staff walk in between the two on the left
for x in (-2.9, 2.9): g.it(x, 3.0, .6, .6, .03, '#CFC8BD', '#8E857B')
# hall with the long table
g.it(-6.35, 13.95, 1.0, 7.2, .5); [g.seat(-6.35 + s * .77, y + .84 * j) for s in (-1, 1) for y in (10.89, 14.49) for j in range(4)]
g.it(-8.15, 9.75, .5, 1.4, .05, '#D9C7B2')
g.seat(-4.05, 9.03); g.seat(-4.05, 10.47); g.it(-4.05, 9.75, .9, .78, .05); g.table(-4.25, 16.55, .8, seats='tb')
# courtyard: a tree, a fountain, a stage
g.it(-.3, 12.9, 1.7, 1.7, .85, '#FFFFFF', '#9FB3A9'); g.it(-.3, 12.9, 1.0, 1.0, .5, '#B7CBB0', '#8FA083')
g.it(-.3, 17.45, 3.0, 1.3, .6, '#FFFFFF'); g.it(-.3, 17.75, 1.9, .5, .25, '#EFE0C4')
g.it(-2.55, 9.45, .9, .9, .1, '#CFE0E6', '#9FB3A9')
for x, y in ((-2.45, 11.55), (1.75, 13.75)): g.table(x, y, .8, seats='tb')
g.table(1.75, 9.75, 1.0, seats='ltb', round_=True); g.it(-2.35, 15.95, .75, .75, .25, '#FBF8F3'); g.it(-1.5, 15.4, .4, .4, .2)
g.stairs()
# kitchen and toilets
g.it(5.55, 13.05, 1.8, .6, .03, '#E7C9B4'); g.it(6.2, 11.5, 3.9, .7, .03, '#E7C9B4'); g.it(5.4, 14.57, 4.8, .6, .03, '#E7C9B4')
for a in (3.35, 8.05): g.it(a, 17.36, .62, .4, .18)
for a in (6.55, 7.55): g.it(a, 15.25, .5, .42, .1)
g.doors()
g.dots([(6.0, -6.6), (6.0, 3.0), (3.6, 3.0), (3.6, 9.2)]); g.dots([(3.6, 7.5), (-.3, 7.5), (-.3, 11.2)]); g.dots([(-.3, 7.5), (-6.0, 7.5), (-6.0, 9.8)])
g.dots([(2.72, 11.9), (2.72, 15.7), (4.9, 15.7), (4.9, 17.0)])
g.label(3.9, -3.3, 'Terrace', '81 m²', bg=FILL['air']); g.label(1.1, 6.0, 'Lounge', '141 m²', 28, bg='#FFFFFF'); g.label(6.65, 7.15, 'Counter', '', 19)
g.label(-6.3, 9.25, 'Hall', '46 m²', 22, bg='#FFFFFF'); g.label(.35, 15.45, 'Courtyard', '61 m²', 20, bg=FILL['air']); g.label(6.4, 9.75, 'Stairs', '', 18, bg='#FFFFFF')
g.label(5.4, 12.65, 'Kitchen', '20 m²', 21, ACC, FILL['staff']); g.label(4.5, 17.4, 'Toilet', '', 16); g.label(6.9, 17.4, 'Toilet', '', 16)
g.label(6.0, -6.6, 'Entrance', '', 20, '#FFFFFF', INK)

# ---------------------------------------------------------------- upper floor
def below(f):                                                                      # what you look down on behind the building
    for i in range(1, 10): y = 8.52 + i * .96; f.line([(P.HALL[0], y), (P.HALL[1], y)], '#D0C8BC', 1)
    for i in range(1, 22): x = P.COURT[0] + i * .29; f.line([(x, 8.6), (x, 18.0)], '#DFD9CF', 1.6)
    f.it(6.9, 13.1, 1.5, 1.5, .05, '#FFFFFF'); f.it(6.9, 13.1, 1.1, 1.1, .55); f.it(4.5, 13.1, .9, .9, .45, '#FFFFFF')
    f.label(-6.0, 13.3, 'Roof of\nthe hall', '', 18, SOFT, FILL['roof']); f.label(-.3, 13.3, 'Folding fabric roof\nover the courtyard', '', 18, SOFT, FILL['void']); f.label(5.7, 15.9, 'Kitchen roof', '', 18, SOFT, FILL['roof'])
u.shell(P.OVER)
u.glass(P.X0, P.X1, P.OVER); below(u)
u.line([(-3.54, 3.0), (-3.54, 8.4)], INK, 5); u.line([(-8.4, 3.0), (-3.54, 3.0)], INK, 5)
for x in (-7.3, -4.9, -2.5, -.1, 2.3, 4.7, 7.1): u.table(x, -1.45, .8, seats='lr')
for x in (-6.1, -2.9, 1.1, 5.1): u.table(x, 1.0, .9, seats='lrtb', round_=True)
u.it(-6.05, 5.72, 2.6, 1.04, .5); [u.seat(-6.05 + a, 5.72 + b) for a in (-.8, 0, .8) for b in (-.82, .82)]; u.seat(-7.65, 5.72); u.seat(-4.45, 5.72)
for x in (-1.7, 1.1): u.table(x, 4.3, .8, seats='lr')
u.table(4.2, 4.9, 1.1, seats='lrtb', round_=True)
for y in (3.9, 6.3):                                                              # sofas along the right wall
    u.it(7.95, y, .8, 2.44, .1, '#E2CDB4'); [(u.it(7.1, y + s * .61, .7, .7, .35), u.it(6.22, y + s * .76, .75, .75, .25, '#FBF8F3')) for s in (-1, 1)]
u.it(-2.55, 8.03, 1.4, .5, .05, '#D9C7B2')
for x in (-2.9, 2.9): u.it(x, 3.0, .6, .6, .03, '#CFC8BD', '#8E857B')
u.stairs(); u.doors(); u.dots([(3.75, 9.2), (3.75, 6.9), (-4.4, 6.9)]); u.dots([(2.45, 6.9), (2.45, 2.4), (-5.6, 2.4)])
u.label(-.35, 5.35, 'Upper lounge', '155 m²', 28, bg='#FFFFFF'); u.label(-5.95, 7.6, 'Private room', '26 m²', 20, bg='#FFFFFF'); u.label(6.4, 9.75, 'Stairs', '', 18, bg='#FFFFFF')
u.label(0, -3.7, 'Slatted canopy over the terrace', '', 18, SOFT)
for i in range(37): x = -8.4 + i * .4667; u.line([(x, -4.7), (x, -2.66)], '#C9A98F', 2)
u.label(0, -3.7, 'Slatted canopy over the terrace', '', 18, ACC, BG)

# ---------------------------------------------------------------- roof
r.shell(P.OVER); below(r)
for i in range(1, 70): y = P.OVER + i * .155; r.line([(P.X0, y), (P.X1, y)], '#DADFD4', 1)
for x, y, k in ((-6.9, -.9, 0), (-3.6, -.9, 0), (-.3, -.9, 0), (3.0, -.9, 0), (6.6, -.9, 0), (-6.9, 2.6, 1), (-3.6, 2.6, 0), (-.3, 2.6, 1), (3.0, 2.6, 0), (6.6, 2.6, 0), (-6.9, 6.0, 0), (-3.6, 6.0, 1), (-.3, 6.0, 0)):
    r.table(x, y, 1.1 if k else .75, seats='lrtb' if k else 'lr', round_=bool(k))
r.line([(-8.2, 8.2), (1.6, 8.2)], ACC, 6); r.line([(8.2, 4.6), (8.2, 8.2)], ACC, 6)
for y in (7.45, 4.65): r.it(6.9, y, 1.5, .75, .1, '#E2CDB4')
r.it(6.9, 6.1, .75, .75)
r.stairs(); r.doors(); r.dots([(3.75, 9.2), (3.75, 4.4), (-5.4, 4.4)])
r.label(-1.9, 4.4, 'Roof deck', '181 m²', 28, bg=FILL['air']); r.label(6.4, 9.75, 'Stair house', '', 18, bg='#FFFFFF')
r.label(-3.3, 7.55, 'Slatted screens', '', 17, ACC, FILL['air'])

# ---------------------------------------------------------------- titles, a cut through the building and the key
text(80, 62, 'Restaurant blueprint', 58, INK, 600); text(82, 142, 'Three levels, 17 by 23 m. Rooms that the photos do not show (kitchen, toilets, stairs, exact sizes) are sensible guesses.', 25, SOFT)
for i, q in enumerate((g, u, r)):
    text(q.l - 8.64 * PX, 238, q.f['title'], 36, INK, 600); text(q.l - 8.64 * PX, 290, q.f['about'], 21, SOFT)
    d.line([((q.l - 8.64 * PX) * S, 334 * S), ((q.l + 8.64 * PX) * S, 334 * S)], fill=LINE, width=2 * S)
yy = 1640
for i, (c, s) in enumerate((('#FFFFFF', 'For guests'), (FILL['staff'], 'Staff only'), (FILL['air'], 'Open air'), (FILL['roof'], 'Closed roof'), ('#BFD8E0', 'Glass'))):
    x = 82 + i * 190; d.rounded_rectangle([x * S, yy * S, (x + 30) * S, (yy + 30) * S], 6 * S, fill=c, outline='#A99E91', width=2); text(x + 42, yy + 15, s, 21, INK, 500, 'lm')
for i in range(5): d.ellipse([(1042 + i * 11) * S, (yy + 12) * S, (1048 + i * 11) * S, (yy + 18) * S], fill=INK)
text(1106, yy + 15, 'Way through', 21, INK, 500, 'lm')
x = 1330; d.line([(x * S, (yy + 15) * S), ((x + 5 * PX) * S, (yy + 15) * S)], fill=INK, width=4 * S); text(x + 5 * PX + 14, yy + 15, '5 m', 21, INK, 600, 'lm')
text(1690, yy + 15, 'Ceilings 3.9 m, 4.2 m from floor to floor, terrace 0.6 m above the street', 21, SOFT, 500, 'lm')
im = im.resize((W, H), Image.LANCZOS); im.save(sys.argv[1], quality=92)
