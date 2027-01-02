# Ramp, lower half

The first half of a wheelchair ramp in dark granite: 4.80 m long, climbing 0.40 m, which is 1 in 12. It has rough strips across and a kerb on both sides.

- **Size:** 1.32 m wide, 4.80 m deep, 0.48 m high.
- **Origin:** on the floor; the low edge is on y = 0 in the middle of the lane, and the ramp climbs towards y +.
- **Files:** `ramp-run.glb`, `ramp-run.html` (viewer), `ramp-run.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grip_*` (12), `kerb_*` (2), `lane`.

**To recolor:** strips are `strip_grip`, stone is `granite_dark`. All materials: `strip_grip`, `granite_dark`.

**Guessed:** the run's length and the turn half way, chosen so that the ramp stays at 1 in 12 in front of the building. Local rules can ask for other widths; check them before anything is built.

**Checks:** `check_item.py` passes (15 parts, 428 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.
