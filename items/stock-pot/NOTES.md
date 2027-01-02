# Stock pot

A tall steel cooking pot with two handles and soup in it. The lid lifts.

- **Size:** 0.41 m wide, 0.33 m deep, 0.32 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `stock-pot.glb`, `stock-pot.html` (viewer), `stock-pot.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `lid` lifts off.

**Parts:** `base`, `handle_left`, `handle_left_plate_a`, `handle_left_plate_b`, `handle_right`, `handle_right_plate_a`, `handle_right_plate_b`, `lid_handle`, `lid_shell`, `lid`, `pot`, `soup`.

**To recolor:** All materials: `metal_steel`, `soup`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (11 parts, 5,516 triangles, 0.19 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The handle plates stood off the round wall. They now follow it.
