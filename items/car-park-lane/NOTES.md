# Car park lane

A plain asphalt lane, 12 m long, between rows of parked cars, with a dashed middle line and open sides. It repeats end to end.

- **Size:** 12.00 m wide, 7.60 m deep, 0.05 m high.
- **Origin:** on the ground in the middle; the surface is z = 0. It repeats along x.
- **Files:** `car-park-lane.glb`, `car-park-lane.html` (viewer), `car-park-lane.blend`, `scripts/build.py`, `renders/`.

**Parts:** `asphalt`, `lines`.

**To recolor:** asphalt is `asphalt`. line is `road_paint`. All materials: `asphalt`, `road_paint`.

**Guessed:** the wear.

**Checks:** `check_item.py` passes (2 parts, 40 triangles, 0.59 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** New piece: review found road gutters running across the car park.
