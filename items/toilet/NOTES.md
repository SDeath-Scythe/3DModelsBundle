# Toilet

A white ceramic toilet with a slim cistern on its back, two flush buttons, a seat and a lid that opens.

- **Size:** 0.39 m wide, 0.65 m deep, 0.78 m high.
- **Origin:** on the floor, middle; the back is on y = 0.
- **Files:** `toilet.glb`, `toilet.html` (viewer), `toilet.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `lid` and `seat` turn up on the hinge.

**Parts:** `cistern`, `cistern_lid`, `flush_button_full`, `flush_button_small`, `flush_ring`, `hinge_post_left`, `hinge_post_right`, `seat_lid`, `lid`, `pan`, `seat_ring`, `seat`, `water`.

**To recolor:** All materials: `ceramic_white`, `metal_chrome`, `plastic_white`, `water`.

**Guessed:** the whole shape. No photo showed one, so this is a common modern type.

**Checks:** `check_item.py` passes (11 parts, 8,148 triangles, 0.24 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The cistern is slimmer and the lid now opens past upright without touching it.
