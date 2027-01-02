# Restaurant chair

A dark green padded chair with long channels in its curved back, on slim black legs.

- **Size:** 0.55 m wide, 0.59 m deep, 0.84 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `dining-chair.glb`, `dining-chair.html` (viewer), `dining-chair.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back`, `glide_*` (4), `leg_*` (4), `seat`.

**To recolor:** fabric is `fabric_velvet_dark`. All materials: `fabric_velvet_dark`, `metal_black`.

**Guessed:** underside and leg fixings.

**Checks:** `check_item.py` passes (10 parts, 14,464 triangles, 0.45 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The legs now start inside the seat, so no gap shows.
