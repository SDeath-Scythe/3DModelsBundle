"""A folding wooden stand for a holy book, made of two crossed boards, with a closed green book on it. The book carries a gold star and no writing. It faces the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("book-stand")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3); gr, go, pg = mat("book_green", "#1f4d3d", .5, normal="linen_n.jpg", nstr=.3), mat("gold_print", "#d2ad5c", .3, metal=1), mat("paper_edge", "#efe4c8", .9)
W, T, A = .24, .014, math.radians(40)                               # two boards, each at 40 degrees, that cross 0.11 m above the floor
def board(name, s, cut):
    """One board seen flat (x across, u along it), with feet cut out of its lower end and a round top; s says which way it leans."""
    L0, L1 = -.165, .190; foot = [(-W / 2, L0), (-W / 2 + .05, L0), (-W / 2 + .065, L0 + .035), (-.02, L0 + .060), (.02, L0 + .060), (W / 2 - .065, L0 + .035), (W / 2 - .05, L0), (W / 2, L0)]
    top = [(W / 2, L1 - .05)] + [(W / 2 - .025 + .025 * math.cos(t), L1 - .025 + .025 * math.sin(t) - .0) for t in (math.pi / 2 * i / 6 for i in range(7))] + [(.0 + .04 * math.cos(t), L1 - .0 + .020 * math.sin(t)) for t in (math.pi * i / 8 for i in range(9))] + [(-(W / 2 - .025) - .025 * math.sin(t), L1 - .025 + .025 * math.cos(t)) for t in (math.pi / 2 * i / 6 for i in range(7))]
    p = empty(name, root, (0, 0, .126)); p.rotation_euler = (s * (math.pi / 2 - A), 0, 0); n = 5; w = W / n
    prism(name + "_up", [(x, z) for x, z in foot[:1] if False] + [(-W / 2, .012), (W / 2, .012)] + top, -T / 2, T / 2, root, wood, bevel=.0015, parent=p, uv=2)
    prism(name + "_down", foot[::-1][::-1] + [(W / 2, -.012), (-W / 2, -.012)], -T / 2, T / 2, root, wood, bevel=.0015, parent=p, uv=2)
    for i in range(n):
        if i % 2 == cut: box(f"{name}_knuckle_{i+1}", (w - .0012, T, .0244), (-W / 2 + w * (i + .5), 0, 0), root, wood, .001, parent=p)
board("board_front", 1, 0); board("board_back", -1, 1); rod("pin", .0030, W + .004, (0, 0, .126), root, go, 14, .0005, axis="x")
# the book lies in the V, closed, a little open to the reader
bk = empty("book", root, (0, .079, .2265)); bk.rotation_euler = (A, 0, 0); box("book_pages", (.150, .204, .030), (.003, 0, .0), root, pg, .001, parent=bk)
for i, s in enumerate((-1, 1), 1): box(f"book_cover_{i}", (.166, .220, .0036), (0, 0, s * .0170), root, gr, .0012, parent=bk)
box("book_spine", (.0036, .220, .0376), (-.0812, 0, 0), root, gr, .0014, parent=bk)
def star(r, t=.765, k=8): return [((r if i % 2 == 0 else r * t) * math.sin(math.pi * i / k), (r if i % 2 == 0 else r * t) * math.cos(math.pi * i / k)) for i in range(2 * k)]
prism("book_star", star(.034), .0186, .0194, root, go, plane="xy", parent=bk)
for i, (x0, x1, y0, y1) in enumerate(((-.070, .070, .0965, .0985), (-.070, .070, -.0985, -.0965), (-.070, -.068, -.0965, .0965), (.068, .070, -.0965, .0965)), 1): box(f"book_line_{i}", (x1 - x0, y1 - y0, .0006), ((x0 + x1) / 2, (y0 + y1) / 2, .0190), root, go, 0, parent=bk)
finish(a, {"02_book": dict(direction=(-.35, -1, 1.0), box=((-.1, -.1, .12), (.1, .1, .28)), lens=65)}, hero=(-.6, -1, .6))
