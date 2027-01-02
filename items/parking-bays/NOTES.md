# Three parking spaces

Three parking spaces side by side, with white lines on worn asphalt. It repeats sideways to any number.

- **Size:** 7.50 m wide, 5.40 m deep, 0.05 m high.
- **Origin:** on the ground in the middle; the surface is z = 0. You drive in from the front, and it repeats sideways.
- **Files:** `parking-bays.glb`, `parking-bays.html` (viewer), `parking-bays.blend`, `scripts/build.py`, `renders/`.

**Parts:** `asphalt`, `lines`.

**To recolor:** lines is `road_paint`. asphalt is `asphalt`. All materials: `asphalt`, `road_paint`.

**Guessed:** the wear.

**Checks:** `check_item.py` passes (2 parts, 66 triangles, 0.59 MB) and the viewer test passes. Reviews are in `reviews/`.
