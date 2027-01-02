# Beer taps

A brass tower with three taps over a steel drip tray, with a red, a black and a green handle. Each handle pulls forward.

- **Size:** 0.48 m wide, 0.21 m deep, 0.56 m high.
- **Origin:** on its foot, in the middle; it stands on the counter and the taps look to the front.
- **Files:** `beer-tap.glb`, `beer-tap.html` (viewer), `beer-tap.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The three handles tilt forward.

**Parts:** `beam`, `body_*` (3), `collar`, `column`, `end_left`, `end_right`, `foot`, `grate`, `badge_*` (3), `grip_*` (3), `lever_*` (3), `handle_*` (3), `nut_*` (3), `shank_*` (3), `spout_*` (3), `tray`, `tray_well`.

**To recolor:** brass is `brass_polished`. All materials: `brass_polished`, `steel_brushed`, `steel_polished`, `grip_paint_1`, `grip_paint_2`, `grip_paint_3`, `rubber_black`.

**Guessed:** size and the shape of the handles.

**Checks:** `check_item.py` passes (30 parts, 11,928 triangles, 0.41 MB) and the viewer test passes. Reviews are in `reviews/`.
