# Wishbone chair

Wooden dining chair with a round bent top rail, a back in the shape of a Y and a seat woven from paper cord.

- **Size:** 0.56 m wide, 0.49 m deep, 0.76 m high.
- **Origin:** on the floor, middle of the seat; the seat faces the front.
- **Files:** `wishbone-chair.glb`, `wishbone-chair.html` (viewer), `wishbone-chair.blend`, `scripts/build.py`, `renders/`.

**Parts:** `leg_back_left`, `leg_back_right`, `leg_front_left`, `leg_front_right`, `seat_cords`, `seat_inside`, `seat_rail_back`, `seat_rail_front`, `seat_rail_left`, `seat_rail_right`, `stretcher_back`, `stretcher_front`, `stretcher_left`, `stretcher_right`, `top_rail`, `y_back`.

**To recolor:** wood is `wood_walnut`, cord is `paper_cord`. All materials: `wood_walnut`, `paper_cord`, `cord_shadow`.

**Guessed:** the sizes of the bent parts.

**Checks:** `check_item.py` passes (16 parts, 11,184 triangles, 0.71 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the back legs end inside the top rail; slightly darker cord; the grain follows the top rail.
