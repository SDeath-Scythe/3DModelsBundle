# Pedestrian crossing sign

A square blue road sign with a walking figure in a white triangle, on a steel post. It goes with `road-crossing`.

- **Size:** 0.62 m wide, 0.28 m deep, 2.70 m high.
- **Origin:** on the ground in the middle of the item. The sign faces the front.
- **Files:** `crossing-sign.glb`, `crossing-sign.html` (viewer), `crossing-sign.blend`, `scripts/build.py`, `renders/`.

**Parts:** `clip_*` (2), `face`, `footing`, `plate`, `post`, `triangle`, `walker`.

**To recolor:** face is `sign_blue`. All materials: `metal_galvanised`, `sign_blue`, `concrete_light`, `sign_white`, `sign_black`.

**Guessed:** size.

**Checks:** `check_item.py` passes (8 parts, 2,004 triangles, 0.13 MB) and the viewer test passes. Reviews are in `reviews/`.
