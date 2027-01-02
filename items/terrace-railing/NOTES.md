# Terrace railing

A silver railing with thin upright bars, 2.4 m long, for the edge of a terrace. It repeats side by side.

- **Size:** 2.40 m wide, 0.09 m deep, 1.00 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `terrace-railing.glb`, `terrace-railing.html` (viewer), `terrace-railing.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bar_*` (18), `post_*` (3), `post_foot_*` (3), `rail_low`, `rail_top`.

**To recolor:** metal is `metal_silver`. All materials: `metal_silver`.

**Guessed:** bar spacing.

**Checks:** `check_item.py` passes (26 parts, 2,128 triangles, 0.10 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The end posts moved in, so two railings in a row no longer overlap.
