# Child with a ball

A standing child with two ponytails in a yellow top and a denim pinafore, holding a striped ball.

- **Size:** 0.39 m wide, 0.48 m deep, 1.14 m high.
- **Origin:** on the floor, in the middle; faces the front.
- **Files:** `person-child.glb`, `person-child.html` (viewer), `person-child.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ball`, `bobble_left`, `bobble_right`, `clip_1`, `clip_2`, `eye_left`, `eye_right`, `forearm_left`, `forearm_right`, `hair`, `hand_left`, `hand_right`, `head`, `leg_left`, `leg_right`, `pinafore`, `pocket`, `shoe_left`, `shoe_right`, `sock_left`, `sock_right`, `sole_left`, `sole_right`, `straps`, `top`, `top_neck`.

**To recolor:** pinafore is `pinafore_denim`, top is `top_yellow`. All materials: `ball_coral`, `ball_cream`, `shoe_coral`, `clip_brass`, `eye`, `skin`, `hair_brown`, `face`, `pinafore_denim`, `sock_white`, `sole_white`, `top_yellow`. Skin is in the painted picture of `face` and in `skin`; change both in `build.py`.

**Guessed:** everything; this is an invented figure, not a real person, made from our own shapes in `_shared/people.py`. The pattern and clothes are our own too.

**Checks:** `check_item.py` passes (26 parts, 26,652 triangles, 1.18 MB) and the viewer test passes. Reviews are in `reviews/`.
