# Road with a zebra crossing

The same road as `road-straight` with seven worn white bars for people to cross, and a stop line for each lane.

- **Size:** 6.00 m wide, 7.60 m deep, 0.05 m high.
- **Origin:** middle; the road surface is z = 0. It fits between two `road-straight`.
- **Files:** `road-crossing.glb`, `road-crossing.html` (viewer), `road-crossing.blend`, `scripts/build.py`, `renders/`.

**Parts:** `asphalt`, `gutters`, `lines`.

**To recolor:** asphalt is `asphalt`. lines is `road_paint`. All materials: `asphalt`, `concrete_light`, `road_paint`.

**Guessed:** number of bars and their wear.

**Checks:** `check_item.py` passes (3 parts, 332 triangles, 0.66 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The stop lines were on the wrong lanes and are swapped, so that each stands in front of the traffic that has to stop.
