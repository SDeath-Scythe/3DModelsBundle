# Two-lane road section

A stretch of two lane road with a dashed line in the middle, edge lines and a gutter on both sides. It repeats end to end.

- **Size:** 12.00 m wide, 7.60 m deep, 0.05 m high.
- **Origin:** middle; the road surface is z = 0 and it goes down from there. The road runs left to right.
- **Files:** `road-straight.glb`, `road-straight.html` (viewer), `road-straight.blend`, `scripts/build.py`, `renders/`.

**Parts:** `asphalt`, `gutters`, `lines`.

**To recolor:** asphalt is `asphalt`. lines is `road_paint`. All materials: `asphalt`, `concrete_light`, `road_paint`.

**Guessed:** lane width, the age of the asphalt and the line widths.

**Checks:** `check_item.py` passes (3 parts, 100 triangles, 0.65 MB) and the viewer test passes. Reviews are in `reviews/`.
