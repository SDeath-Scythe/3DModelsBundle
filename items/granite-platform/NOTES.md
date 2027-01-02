# Granite platform

A raised platform in dark granite, 2.4 by 2.4 m and 80 cm high, for a terrace or the floor in front of an entrance. It repeats side by side.

- **Size:** 2.40 m wide, 2.40 m deep, 0.80 m high.
- **Origin:** on the ground, middle of the front edge; the front is on y = 0. The walking surface is z = 0.80.
- **Files:** `granite-platform.glb`, `granite-platform.html` (viewer), `granite-platform.blend`, `scripts/build.py`, `renders/`.

**Parts:** `body`, `front_*` (2), `top_*_*` (9).

**To recolor:** stone is `granite_dark`. All materials: `granite_dark`.

**Guessed:** height.

**Checks:** `check_item.py` passes (12 parts, 1,200 triangles, 0.32 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The sides are granite now, not metal.
