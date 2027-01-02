# Place setting

One place at the table: a woven mat, a dinner plate with a folded napkin and a small bread plate.

- **Size:** 0.45 m wide, 0.32 m deep, 0.13 m high.
- **Origin:** on the table top, under the middle. The guest sits at the front.
- **Files:** `plate-setting.glb`, `plate-setting.html` (viewer), `plate-setting.blend`, `scripts/build.py`, `renders/`.

**Parts:** `dinner_plate`, `dinner_plate_line`, `napkin`, `napkin_inner`, `place_mat`, `place_mat_hem`, `side_plate`, `side_plate_line`.

**To recolor:** mat is `fabric_linen`. napkin is `fabric_napkin`. All materials: `china_white`, `metal_gold`, `fabric_napkin`, `fabric_linen`, `fabric_hem`.

**Guessed:** the whole piece. The photos show bare tables. No knife or fork.

**Checks:** `check_item.py` passes (8 parts, 15,708 triangles, 0.50 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The mat has a finer weave, and the bread plate is bigger and sits on the mat.
