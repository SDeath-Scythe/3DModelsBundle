# Hand shower with mixer

A chrome slide rail with a hand shower, a hose and a wall mixer with two knobs.

- **Size:** 0.32 m wide, 0.22 m deep, 1.36 m high.
- **Origin:** on the floor under the rail; the back is on y = 0.
- **Files:** `shower-set.glb`, `shower-set.html` (viewer), `shower-set.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `slider` moves up and down, the mixer knobs turn.

**Parts:** `hose`, `hose_nut_low`, `hose_outlet`, `mixer_body`, `knob_left`, `knob_left_grip`, `knob_left_mark`, `mixer_knob_left`, `knob_right`, `knob_right_grip`, `knob_right_mark`, `mixer_knob_right`, `rail`, `rail_mount_bottom`, `rail_mount_top`, `handle`, `head_face`, `head_nozzles`, `head_shell`, `head`, `holder_cone`, `hand_shower`, `slider_arm`, `slider_clamp`, `slider`, `wall_flange_left`, `wall_flange_right`.

**To recolor:** All materials: `metal_hose`, `metal_chrome`, `mark_red`, `mark_blue`, `plastic_white`.

**Guessed:** rail height, mixer type.

**Checks:** `check_item.py` passes (22 parts, 14,432 triangles, 0.53 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hand shower tilts down, and the red and blue marks are on the usual sides.
