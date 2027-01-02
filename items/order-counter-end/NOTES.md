# Order counter corner

Rounded corner piece for the order counter, with the same upright white ribs and pale stone top running round a quarter circle.

- **Size:** 0.72 m wide, 0.72 m deep, 1.05 m high.
- **Origin:** floor, at the inner corner; the piece fills the quarter to the front left, 0.7 m each way, and counters join at x = 0 and y = 0.
- **Files:** `order-counter-end.glb`, `order-counter-end.html` (viewer), `order-counter-end.blend`, `scripts/build.py`, `renders/`.

**Parts:** `foot`, `post`, `ribs`, `shelf_*` (3), `stone_top`.

**To recolor:** ribs is `paint_white`, top is `stone_grey`. All materials: `foot_dark`, `wood_oak`, `paint_white`, `stone_grey`.

**Guessed:** the door for the staff inside.

**Checks:** `check_item.py` passes (7 parts, 2,236 triangles, 0.29 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** an oak post holds the inner corner, and the stone top lines up with the straight counter.
