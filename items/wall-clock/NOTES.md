# Wall clock

A round white clock with a steel rim and separate hands. Use a few in a row for world times.

- **Size:** 0.30 m wide, 0.04 m deep, 0.30 m high.
- **Origin:** middle of the dial; the back is on y = 0.
- **Files:** `wall-clock.glb`, `wall-clock.html` (viewer), `wall-clock.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `hand_hour`, `hand_minute` and `hand_second` turn.

**Parts:** `case`, `dial`, `dial_marks`, `glass`, `hand_axle`, `hand_cap`, `hand_hour_blade`, `hand_hour`, `hand_minute_blade`, `hand_minute`, `hand_second_blade`, `hand_second`.

**To recolor:** dial is `dial_white`. All materials: `metal_silver`, `dial_white`, `ink_black`, `glass_clear`, `hand_red`.

**Guessed:** dial design.

**Checks:** `check_item.py` passes (9 parts, 3,604 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.
