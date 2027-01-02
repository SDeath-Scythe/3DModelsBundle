# Crossroads

A crossroads, 13 m wide, with stop lines and gutters. Roads made of `road-straight` join it on all four sides.

- **Size:** 13.00 m wide, 13.00 m deep, 0.05 m high.
- **Origin:** on the ground in the middle; the surface is z = 0.
- **Files:** `road-junction.glb`, `road-junction.html` (viewer), `road-junction.blend`, `scripts/build.py`, `renders/`.

**Parts:** `asphalt`, `gutters`, `lines`.

**To recolor:** lines is `road_paint`. asphalt is `asphalt`. All materials: `asphalt`, `concrete_light`, `road_paint`.

**Guessed:** the wear.

**Checks:** `check_item.py` passes (3 parts, 588 triangles, 0.66 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The stop lines were in the wrong lane, and gutters ran on into the crossing. Both are fixed.
