# Sliding bathroom door

A light wood door that slides along the wall on a steel track, with a long upright handle. It closes an opening of 0.98 m, wide enough for a wheelchair.

- **Size:** 2.16 m wide, 0.13 m deep, 2.27 m high.
- **Origin:** on the floor, in the middle of the opening; the wall is on y = 0.
- **Files:** `sliding-door.glb`, `sliding-door.html` (viewer), `sliding-door.blend`, `scripts/build.py`, `renders/`.

**Parts:** `door_leaf`, `floor_guide`, `handle_back`, `handle_front`, `hanger_*` (2), `hanger_bolt_*` (2), `leaf`, `roller_*` (2), `stop_*` (2), `track`, `track_stand_*` (4).

**Moves:** `leaf` slides 1.03 m to x +.

**To recolor:** wood is `wood_honey`, track and handle are `steel_satin`. All materials: `steel_satin`, `wood_honey`.

**Guessed:** the track.

**Checks:** `check_item.py` passes (17 parts, 2,876 triangles, 0.21 MB) and the viewer test passes. Reviews are in `reviews/`.
