# Ramp, upper half

The second half of the wheelchair ramp in dark granite: it starts at 0.40 m and climbs to 0.80 m over 4.80 m, with the same rough strips and kerbs as `ramp-run`.

- **Size:** 1.32 m wide, 4.80 m deep, 0.88 m high.
- **Origin:** on the floor; the low edge is on y = 0 in the middle of the lane, and the ramp climbs towards y +.
- **Files:** `ramp-run-high.glb`, `ramp-run-high.html` (viewer), `ramp-run-high.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grip_*` (12), `kerb_*` (2), `lane`.

**To recolor:** strips are `strip_grip`, stone is `granite_dark`. All materials: `strip_grip`, `granite_dark`.

**Guessed:** same as `ramp-run`.

**Checks:** `check_item.py` passes (15 parts, 428 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.
