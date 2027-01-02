# Guest in a dishdasha

A standing guest in a long white dishdasha, an embroidered cap and sandals, with the hands behind the back.

- **Size:** 0.70 m wide, 0.48 m deep, 1.73 m high.
- **Origin:** on the floor, in the middle; faces the front.
- **Files:** `person-guest-dishdasha.glb`, `person-guest-dishdasha.html` (viewer), `person-guest-dishdasha.blend`, `scripts/build.py`, `renders/`.

**Parts:** `beard`, `cap_side`, `cap_top`, `dishdasha`, `eye_left`, `eye_right`, `foot_left`, `foot_right`, `front_trim`, `hair`, `hand_left`, `hand_right`, `head`, `neck_trim`, `sandal_left`, `sandal_right`, `sandal_sole_left`, `sandal_sole_right`, `tassel`.

**To recolor:** dishdasha is `dishdasha_white`, its edge is `trim_cream`. All materials: `hair_grey`, `cap_stitched`, `cap_cream`, `dishdasha_white`, `eye`, `skin`, `trim_cream`, `face`, `sandal_brown`, `sole_dark`. Skin is in the painted picture of `face` and in `skin`; change both in `build.py`.

**Guessed:** everything; this is an invented figure, not a real person, made from our own shapes in `_shared/people.py`. The pattern and clothes are our own too.

**Checks:** `check_item.py` passes (19 parts, 22,372 triangles, 0.85 MB) and the viewer test passes. Reviews are in `reviews/`.
