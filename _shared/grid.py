"""Suspended office ceiling, 2.4 x 2.4 m: sixteen 60 cm tiles in a white metal grid. The lowest face is z = 0 and looks down."""
from hotelkit import *

S, P, BAR = 2.40, .60, .024
SPOTS = ((-.90, -.30), (.30, .90))                          # staggered, so the lights keep an even pattern when sections join


def grid_ceiling(root, kind):
    tile = mat("tile_mineral", "#eae8e2", .9, normal="paint_n.jpg", nstr=.55)
    bar = mat("metal_white", "#f4f3ef", .4)
    n = round(S / P)
    # the bars: full width between tiles, half width on the outer edge so the next section completes them
    def strip(name, a0, a1, c, w, ax):
        L, m = a1 - a0, (a0 + a1) / 2
        return box(name, (L, w, .012) if ax == "x" else (w, L, .012), (m, c, .0060) if ax == "x" else (c, m, .0060), root, bar, bevel=0)
    for i in range(n + 1):
        c = -S / 2 + P * i; e = i in (0, n); w = BAR / 2 if e else BAR
        cc = c + (BAR / 4 if i == 0 else -BAR / 4 if i == n else 0)
        strip(f"grid_long_{i+1}", -S / 2, S / 2, cc, w, "x")
        for j in range(n):
            y0, y1 = -S / 2 + P * j + BAR / 2, -S / 2 + P * (j + 1) - BAR / 2
            strip(f"grid_cross_{i+1}_{j+1}", y0 + .0002, y1 - .0002, cc, w, "y")
    q = P - BAR - .0006
    for i in range(n):
        for j in range(n):
            x, y = -S / 2 + P * (i + .5), -S / 2 + P * (j + .5)
            lit = any(math.hypot(x - a, y - b) < .01 for a, b in SPOTS)
            if not lit: box(f"tile_{i+1}_{j+1}", (q, q, .010), (x, y, .0130), root, tile, bevel=.0015, seg=1, uv=.3); continue
            k = 1 + sum((a, b) < (x - .01, y) for a, b in SPOTS)
            if kind == "panel":
                glow = mat("light_panel", "#ffffff", .4, emit="#fff8ea", estr=2.2)
                f = q / 2
                loft(f"panel_frame_{k}", [[Vector((sx * (f - d), sy * (f - d), z)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for d, z in ((0, .014), (0, .004), (.016, .004), (.016, .014))], root, bar, cap=False, closed=False, smooth=20, loc=(x, y, 0))
                box(f"panel_light_{k}", (q - .0322, q - .0322, .006), (x, y, .0090), root, glow, bevel=0)
                box(f"panel_back_{k}", (q - .001, q - .001, .010), (x, y, .0195), root, bar, bevel=0)
                continue
            steel = mat("metal_silver", "#cfcfce", .22, metal=1)
            glow = mat("light_warm", "#fff3dc", .4, emit="#ffe2b8", estr=4)
            R, h = .075, q / 2
            bm = bmesh.new(); N = 48; A = [math.pi / 4 + 2 * math.pi * t / N for t in range(N)]
            sq = lambda t: (math.cos(t) * h / max(abs(math.cos(t)), abs(math.sin(t))), math.sin(t) * h / max(abs(math.cos(t)), abs(math.sin(t))))
            r = {(z, o): [bm.verts.new((*(sq(t) if o else (R * math.cos(t), R * math.sin(t))), z)) for t in A] for z in (.008, .018) for o in (0, 1)}
            for t in range(N):
                u = (t + 1) % N
                for a_, b_ in (((.008, 0), (.008, 1)), ((.008, 1), (.018, 1)), ((.018, 1), (.018, 0)), ((.018, 0), (.008, 0))):
                    bm.faces.new([r[a_][t], r[a_][u], r[b_][u], r[b_][t]])
            from_bm(f"tile_light_{k}", bm, root, tile, loc=(x, y, 0), uv=.3, smooth=30)
            L = dict(loc=(x, y, .004))
            lathe(f"light_trim_{k}", [(R - .003, .0042), (R - .003, .0006), (R + .003, -.0010), (R + .014, .0008), (R + .016, .0038)], root, bar, 48, **L)
            lathe(f"light_reflector_{k}", [(R - .004, .0042), (R - .010, .025), (.040, .058), (.040, .059), (R - .0085, .026), (R - .0025, .0044)], root, steel, 48, **L)
            lathe(f"light_bulb_{k}", [(0, .0465), (.016, .0470), (.032, .0495), (.0398, .0560), (.0398, .062), (0, .062)], root, glow, 32, **L)
            lathe(f"light_can_{k}", [(0, .080), (R - .0022, .080), (R - .0022, .013), (R - .0005, .013), (R - .0005, .0815), (0, .0815)], root, steel, 32, **L)
