# Ribbed order counter

One 1.2 m section of the order counter, with a front of upright white half-round ribs, a pale stone top and open shelves at the back.

- **Size:** 1.20 m wide, 0.72 m deep, 1.05 m high.
- **Origin:** floor, middle of the section; guests stand in front (the minus y side).
- **Files:** `order-counter.glb`, `order-counter.html` (viewer), `order-counter.blend`, `scripts/build.py`, `renders/`.

**Parts:** `foot`, `ribs`, `shelf_*` (3), `shelf_foot`, `side_left`, `side_right`, `stone_top`.

**To recolor:** ribs is `paint_white`, top is `stone_grey`. All materials: `foot_dark`, `paint_white`, `wood_oak`, `stone_grey`.

**Guessed:** the shelves on the staff side.

**Checks:** `check_item.py` passes (9 parts, 1,544 triangles, 0.27 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the foot strip ends in front of the oak sides.
