# Key cabinet

A grey steel cabinet for the front office wall with the spare keys of the rooms on forty numbered hooks. The door closes.

- **Size:** 0.58 m wide, 0.52 m deep, 0.55 m high.
- **Origin:** on the wall: the back is on y = 0 and the foot on z = 0. It is built with its door open.
- **Files:** `key-cabinet.glb`, `key-cabinet.html` (viewer), `key-cabinet.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The door closes.

**Parts:** `back`, `door_leaf`, `door_lock`, `door_words`, `door`, `end_*` (2), `hooks`, `keys`, `number_*` (40), `side_left`, `side_right`, `strip_*` (5), `tags_*` (3).

**To recolor:** cabinet is `steel_grey`. All materials: `steel_grey`, `zinc`, `steel_black`, `brass_key`, `steel_light`, `tag_1`, `tag_2`, `tag_3`.

**Guessed:** everything; the numbers are only for show.

**Checks:** `check_item.py` passes (58 parts, 21,560 triangles, 1.02 MB) and the viewer test passes. Reviews are in `reviews/`.
