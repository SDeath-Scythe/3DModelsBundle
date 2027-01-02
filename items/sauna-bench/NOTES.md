# Sauna benches

Two slatted wood benches for `sauna-cabin`, one above the other, with a back rest and two head rests.

- **Size:** 1.96 m wide, 1.02 m deep, 1.43 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `sauna-bench.glb`, `sauna-bench.html` (viewer), `sauna-bench.blend`, `scripts/build.py`, `renders/`.

**Parts:** `apron_high`, `apron_low`, `back_post_*` (3), `back_slats`, `head_rest_*_*` (12), `head_rest_foot_*` (2), `leg_high_*_*` (6), `leg_low_*_*` (6), `rail_high_*` (3), `rail_low_*` (3), `seat_high`, `seat_low`.

**To recolor:** wood is `wood_spa`. All materials: `wood_spa`.

**Guessed:** heights, slats and the head rests.

**Checks:** `check_item.py` passes (40 parts, 4,488 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.
