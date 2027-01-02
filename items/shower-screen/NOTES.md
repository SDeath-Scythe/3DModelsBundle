# Sliding shower screen

The front of a shower in clear glass: one fixed and one sliding panel between chrome posts. The door slides open.

- **Size:** 1.20 m wide, 0.08 m deep, 1.94 m high.
- **Origin:** on the floor, middle, on the line of the glass. It stands on the front edge of `shower-tray`.
- **Files:** `shower-screen.glb`, `shower-screen.html` (viewer), `shower-screen.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door` slides 0.59 m sideways.

**Parts:** `bottom_guide`, `door_glass`, `door_handle`, `door_handle_post_high`, `door_handle_post_low`, `door_seal`, `roller_*` (2), `roller_axle_*` (2), `roller_plate_*` (2), `door`, `fixed_clamp_*` (2), `fixed_glass`, `post_left`, `post_right`, `top_rail`.

**To recolor:** All materials: `metal_chrome`, `glass_clear`, `rubber_clear`.

**Guessed:** rollers and handle.

**Checks:** `check_item.py` passes (18 parts, 3,360 triangles, 0.13 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The rollers sit on the rail with visible axles and the glass is clearer.
