# Taxi stand sign

A yellow TAXI box with a checked band on a steel post, for the place where taxis wait. It shines at night.

- **Size:** 0.86 m wide, 0.30 m deep, 2.72 m high.
- **Origin:** on the ground in the middle of the item.
- **Files:** `taxi-sign.glb`, `taxi-sign.html` (viewer), `taxi-sign.blend`, `scripts/build.py`, `renders/`.

**Parts:** `checks_back`, `checks_front`, `collar`, `footing`, `plate`, `plate_clip_*` (2), `plate_text`, `post`, `sign_box`, `sign_rail_*` (2), `word_back`, `word_front`.

**To recolor:** box is `sign_yellow`. All materials: `sign_black`, `metal_charcoal`, `concrete_light`, `sign_white`, `metal_galvanised`, `sign_yellow`.

**Guessed:** size and lettering.

**Checks:** `check_item.py` passes (14 parts, 2,200 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.
