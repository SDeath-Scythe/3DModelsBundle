FIX

Overall: convincing cart with a sensible load, sizes right (body 0.86 x 0.50, tray at 1.12, bar at 0.96 m). Two clear faults where parts cut into each other. The repo check prints PASS, it doesn't look for these.

## Must
1. The steel ring comes out through the hem of the bag at all four corners: bright metal patches about 10 cm long, seen in the hero and top views. The ring has corners of radius 0.050, the hem follows a rounder shape (`bag()`), up to 16 mm further in.
   Fix: draw the ring with the same shape: `tube("bag_ring", bag(.985, .290, .420, 0), r, root, steel, 16, closed=True)`, placed after `def bag`. Tried in a copy: no contact between ring and bag, and no metal shows. (A ring radius of 0.100 is not enough, it then comes out on the inside.)
2. The pillowcases are pushed into the sheets: `sheets_right` ends at x 0.280, `pillowcases` begins at 0.256, so they share 24 mm and the front edges mix. The pillowcases also go 2 mm into the right end panel (0.407 against 0.405).
   Fix: centres at x -0.246 (`sheets_left`), 0.070 (`sheets_right`), 0.313 (`pillowcases`). Tried in a copy: all clear, gaps 11 and 19 mm, 15 mm to the end panel.

## Should
1. The shelf under the bag floats: it ends at x -0.433, the cart base begins at -0.430, a 3 mm gap with nothing holding it.
   Fix: 0.310 wide in place of 0.300, centre bx + 0.017 in place of bx + 0.012 (7 mm into the base).
2. The caster stems come up through the base: they end at z 0.168, the base top is 0.166. Two small steel discs show in front of the sheets, and the back two poke into the linen.
   Fix: stem length 0.024 in place of 0.030 (ends at 0.162).
3. The bag looks like basket work: one thread is about 9 mm.
   Fix: `uv=.12` in place of `.35` on `bag`, `nstr` .35.

## Could
1. About 15 cm of the tray is empty between the green bottles and the wall at x 0.130. Fill it with a stack of small soaps or a box of cards, 0.10 x 0.30 x 0.03.
2. The side of each folded piece is a flat slab, see the laundry shelf review (same `_shared/linen.py`).
