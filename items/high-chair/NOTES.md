# High chair

High wooden chair for a small child, with a tray, a foot rest and a safety strap.

- **Size:** 0.52 m wide, 0.64 m deep, 0.93 m high.
- **Origin:** on the floor, middle; the child faces the front.
- **Files:** `high-chair.glb`, `high-chair.html` (viewer), `high-chair.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Lift the tray off.

**Parts:** `arm_left`, `arm_right`, `back_board_*` (3), `buckle`, `foot_rest`, `leg_back_left`, `leg_back_right`, `leg_front_left`, `leg_front_right`, `rail_back`, `rail_front`, `seat`, `side_rail_left`, `side_rail_right`, `strap_middle`, `strap_waist`, `stretcher_back`, `stretcher_left`, `stretcher_right`, `tray`, `tray_clip_left`, `tray_clip_right`, `tray_plate`, `tray_rim`.

**To recolor:** wood is `wood_oak`, tray is `paint_white`. All materials: `wood_oak`, `metal_black`, `webbing_grey`, `paint_white`.

**Guessed:** everything: it is not in the photos, but a restaurant needs one.

**Checks:** `check_item.py` passes (25 parts, 7,112 triangles, 0.42 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the seat lies on its rails, the straps are fixed at both ends and the boards reach the legs.
