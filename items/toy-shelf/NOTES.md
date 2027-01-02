# Toy shelf

A low white shelf that children can reach, with six coloured boxes of toys, and a wooden train, a ring tower and a ball on top.

- **Size:** 1.20 m wide, 0.37 m deep, 1.00 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `toy-shelf.glb`, `toy-shelf.html` (viewer), `toy-shelf.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back`, `ball`, `bin_back_*` (6), `bin_floor_*` (6), `bin_front_*` (6), `bin_side_*_*` (12), `bin_toys_*` (6), `boiler`, `cab`, `car_*` (3), `chimney`, `coupling_*` (2), `divider_*_*` (4), `load_*` (2), `plinth`, `shelf_*` (2), `side_left`, `side_right`, `top`, `tower_foot`, `tower_head`, `tower_ring_*` (5), `wheel_*_*_*` (12).

**To recolor:** shelf is `paint_cream`. All materials: `paint_cream`, `paint_mustard`, `foam_coral`, `foam_mustard`, `foam_sky`, `foam_sage`, `foam_rose`, `paint_sky`, `paint_sage`, `paint_rose`, `paint_coral`, `wood_birch`, `ink_brown`.

**Guessed:** the toys and the size.

**Checks:** `check_item.py` passes (77 parts, 25,716 triangles, 0.99 MB) and the viewer test passes. Reviews are in `reviews/`.
