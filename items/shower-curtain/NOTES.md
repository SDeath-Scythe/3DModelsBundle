# Shower curtain on a corner rail

A white curtain on a steel rail that goes round the corner of a shower of 1.20 by 1.20 m, shown drawn to the wall.

- **Size:** 1.25 m wide, 1.23 m deep, 2.00 m high.
- **Origin:** on the floor at the corner of the room, x = 0 and y = 0; the shower runs to x - and y -.
- **Files:** `shower-curtain.glb`, `shower-curtain.html` (viewer), `shower-curtain.blend`, `scripts/build.py`, `renders/`.

**Parts:** `curtain`, `rail`, `ring_*` (10), `wall_plate_*` (2).

**To recolor:** curtain is `curtain_white`, rail is `steel_satin`. All materials: `curtain_white`, `steel_satin`.

**Guessed:** the height of the rail.

**Checks:** `check_item.py` passes (14 parts, 19,756 triangles, 0.58 MB) and the viewer test passes. Reviews are in `reviews/`.
