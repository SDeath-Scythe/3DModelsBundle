# Hot breakfast buffet

A buffet counter, 2.4 m long, with a marble top over a pleated red cloth, three steel chafing dishes that keep food hot, and a stack of plates.

- **Size:** 2.41 m wide, 0.76 m deep, 1.21 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `buffet-counter.glb`, `buffet-counter.html` (viewer), `buffet-counter.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `chafer_1_lid` to `chafer_3_lid` roll open.

**Parts:** `body`, `chafer_*_burner` (3), `chafer_*_leg_*` (12), `chafer_*_lid_end_left` (3), `chafer_*_lid_end_right` (3), `chafer_*_lid_handle` (3), `chafer_*_lid_shell` (3), `chafer_*_lid` (3), `chafer_*_pan` (3), `cloth`, `plate_*` (10), `top`.

**To recolor:** cloth is `cloth_red`. All materials: `wood_dark`, `plastic_black`, `metal_steel`, `cloth_red`, `ceramic_white`, `marble_white`.

**Guessed:** the dishes and the plates.

**Checks:** `check_item.py` passes (43 parts, 30,648 triangles, 1.03 MB) and the viewer test passes. Reviews are in `reviews/`.
