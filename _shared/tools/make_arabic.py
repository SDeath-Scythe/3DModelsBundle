"""Shapes Arabic words into outlines and saves them in _shared/arabic.json, because Blender can't join Arabic letters by itself.

    pip install uharfbuzz fonttools brotli shapely
    python3 _shared/tools/make_arabic.py FONT          (.otf, .ttf or .woff2)

Then build ramadan-sign and ramadan-calendar again. Never put a font file in the repo: this repo is public.

The owner always uses the Thmanyah font. The outlines in the repo come from thmanyahserifdisplay-Black.otf. Its licence allows
design work, but not sharing or hosting the font file. Get it from https://font.thmanyah.com. Every word is saved as a list of shapes, [outline, hole, hole ...], one unit = the size of the font.
"""
import io, json, pathlib, sys
import uharfbuzz as hb
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon
from shapely.ops import unary_union

WORDS = ["رمضان كريم", "رمضان", "كريم"] + ["".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(n)) for n in range(1, 31)]
tt = TTFont(sys.argv[1]); tt.flavor = None; buf = io.BytesIO(); tt.save(buf)
font = hb.Font(hb.Face(buf.getvalue())); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); em = tt["head"].unitsPerEm


def flat(glyph, dx, dy, n=8):
    pen = DecomposingRecordingPen(gs); gs[glyph].draw(pen); out, cur = [], []
    for op, a in pen.value:
        if op == "moveTo": cur = [a[0]]
        elif op == "lineTo": cur.append(a[0])
        elif op == "curveTo":
            p0, (p1, p2, p3) = cur[-1], a
            cur += [tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * p1[k] + 3 * (1 - t) * t * t * p2[k] + t ** 3 * p3[k] for k in (0, 1)) for t in (i / n for i in range(1, n + 1))]
        elif op == "qCurveTo":
            pts = list(a); p0 = cur[-1]
            for i, c in enumerate(pts[:-1]):
                e = pts[-1] if i == len(pts) - 2 else tuple((c[k] + pts[i + 1][k]) / 2 for k in (0, 1))
                cur += [tuple((1 - t) ** 2 * p0[k] + 2 * (1 - t) * t * c[k] + t * t * e[k] for k in (0, 1)) for t in (i_ / n for i_ in range(1, n + 1))]; p0 = e
        elif op in ("closePath", "endPath") and len(cur) > 2: out.append([((x + dx) / em, (y + dy) / em) for x, y in cur]); cur = []
    return out


def word(text):
    b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); b.direction = "ltr" if text.isdigit() else "rtl"; hb.shape(font, b); x = 0; solid, holes = [], []
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        assert i.codepoint, f"the font has no letter for {text}"
        cs = [Polygon(c).buffer(0) for c in flat(order[i.codepoint], x + p.x_offset, p.y_offset)]
        for k, c in enumerate(cs):                               # a contour inside another one of the same letter is a hole
            (holes if sum(d.contains(c.representative_point()) for j, d in enumerate(cs) if j != k and d.area > c.area) % 2 else solid).append(c)
        x += p.x_advance
    g = unary_union(solid).difference(unary_union(holes)).simplify(.0008); g = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
    x0, y0, x1, y1 = unary_union(g).bounds; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    ring = lambda r: [[round(px - cx, 5), round(py - cy, 5)] for px, py in list(r.coords)[:-1]]
    return dict(w=round(x1 - x0, 4), h=round(y1 - y0, 4), shapes=[[ring(q.exterior)] + [ring(h) for h in q.interiors if Polygon(h).area > 1e-5] for q in g if q.area > 1e-5])


out = {w: word(w) for w in WORDS}
p = pathlib.Path(__file__).resolve().parents[1] / "arabic.json"; p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print(p, p.stat().st_size, {w: (v["w"], v["h"], len(v["shapes"])) for w, v in list(out.items())[:5]})
