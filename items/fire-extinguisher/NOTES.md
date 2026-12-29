# Fire extinguisher

A red fire extinguisher with a hose, a gauge and a safety pin, on a wall bracket.

- **Size:** 0.19 m wide, 0.23 m deep, 0.59 m high.
- **Origin:** on the wall, under the bottle; the back is on y = 0.
- **Files:** `fire-extinguisher.glb`, `fire-extinguisher.html` (viewer), `fire-extinguisher.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band`, `base_ring`, `bracket_arm_*` (2), `bracket_plate`, `carry_handle`, `cylinder`, `gauge`, `gauge_face`, `gauge_green`, `gauge_needle`, `handle_link`, `handle_pin`, `hose`, `hose_clip`, `hose_clip_ring`, `label`, `label_band`, `label_line_*` (4), `label_picture_*` (3), `nozzle`, `safety_pin`, `safety_ring`, `screw_*` (2), `seal_tag`, `squeeze_handle`, `valve`, `valve_body`.

**To recolor:** All materials: `metal_chrome`, `plastic_black`, `metal_silver`, `paint_red`, `label_white`, `gauge_green`, `label_blue`, `pin_yellow`.

**Guessed:** the label, which is plain blocks and lines.

**Checks:** `check_item.py` passes (34 parts, 9,832 triangles, 0.35 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The pin goes through the handle, and the nozzle no longer cuts into the bottle.
