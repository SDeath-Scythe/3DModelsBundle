# Cue rack

A dark wood rack for the wall of a billiard room, with six cues, a green felt shelf and two cubes of chalk. A cue comes out.

- **Size:** 0.82 m wide, 0.14 m deep, 1.52 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `cue-rack.glb`, `cue-rack.html` (viewer), `cue-rack.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** each cue lifts out.

**Parts:** `back_board_left`, `back_board_right`, `back_bottom`, `back_top`, `chalk_*` (2), `clip_*` (6), `clip_bar`, `clip_foot_*` (6), `cue_*` (6), `cup_*` (6), `shelf`, `shelf_felt`, `shelf_lip`, `top_shelf`.

**To recolor:** wood is `wood_dark`. All materials: `wood_dark`, `chalk_blue`, `rubber_black`, `cue_tip`, `cue_white`, `cue_maple`, `cue_black`, `cue_brown`, `metal_brass`, `felt_green`.

**Guessed:** the whole rack. No photo showed one.

**Checks:** `check_item.py` passes (35 parts, 8,580 triangles, 0.55 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The cues no longer go through the top shelf, and a cue now comes forward as it lifts out.
