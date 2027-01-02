# Room safe

A small grey steel safe with number keys, a display and a round handle. Its door opens.

- **Size:** 0.40 m wide, 0.39 m deep, 0.24 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `room-safe.glb`, `room-safe.html` (viewer), `room-safe.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door` turns on its left edge.

**Parts:** `back`, `bottom`, `bolt_*` (2), `bolt_case`, `display`, `door_plate`, `handle_grip`, `handle_knob`, `handle_rose`, `hinge_*` (2), `key_*` (12), `keypad`, `text_bar_*` (15), `door`, `felt`, `foot_*` (4), `frame_bottom`, `frame_left`, `frame_right`, `frame_top`, `side_left`, `side_right`, `top`.

**To recolor:** case is `paint_safe`. All materials: `paint_safe`, `metal_silver`, `metal_dark`, `glass_black`, `key_white`, `plastic_black`, `light_green`, `carpet_charcoal`.

**Guessed:** the whole piece. No photo showed one.

**Checks:** `check_item.py` passes (52 parts, 4,536 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The word on the display no longer flickers.
