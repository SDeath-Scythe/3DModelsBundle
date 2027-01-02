# Doughnut chair

Dining chair with a round woolly seat and a round woolly back with a small hole in its middle, on four dark wooden legs.

- **Size:** 0.48 m wide, 0.50 m deep, 0.89 m high.
- **Origin:** on the floor, middle of the seat; the seat faces the front.
- **Files:** `doughnut-chair.glb`, `doughnut-chair.html` (viewer), `doughnut-chair.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back`, `leg_back_left`, `leg_back_right`, `leg_front_left`, `leg_front_right`, `seat`, `seat_ring`.

**To recolor:** wool is `wool_loop`, wood is `wood_walnut`. All materials: `wool_loop`, `wood_walnut`.

**Guessed:** the joint between the back and the legs.

**Checks:** `check_item.py` passes (7 parts, 6,156 triangles, 0.57 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the legs are fixed to the ring under the seat, the back legs hold the back, and the grain runs round the ring.
