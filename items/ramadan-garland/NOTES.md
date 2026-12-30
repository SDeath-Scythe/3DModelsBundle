# Ramadan garland

A 1.80 m string of lights with golden crescents and stars.

- **Size:** 1.80 m wide, 0.04 m deep, 0.36 m high.
- **Origin:** in the middle, at the height of its two ends (z = 0). Put the next one 1.80 m further and the ends meet.
- **Files:** `ramadan-garland.glb`, `ramadan-garland.html` (viewer), `ramadan-garland.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.

**To recolor:** the frames are `gold_light`, the lit faces and bulbs `light_warm`, the cable `wire_green`.

**Guessed:** the whole piece. No photo was used.

**Left as it is:** The lit parts glow by themselves, but the model holds no lamp. A room has to add its own light.

**Checks:** `check_item.py` passes (20 parts, 6,652 triangles, 0.28 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
