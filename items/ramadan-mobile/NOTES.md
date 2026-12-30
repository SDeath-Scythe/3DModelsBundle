# Ramadan mobile

A brass ring for the ceiling with crescents, stars and small lanterns at different heights.

- **Size:** 0.69 m wide, 0.64 m deep, 1.03 m high.
- **Origin:** on the ceiling, z = 0; it hangs down from there.
- **Files:** `ramadan-mobile.glb`, `ramadan-mobile.html` (viewer), `ramadan-mobile.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.

**To recolor:** crescents and stars are `gold_light`, ring and lanterns `brass`, lit stars `light_warm`.

**Guessed:** the whole piece. No photo was used.

**Left as it is:** The lit parts glow by themselves, but the model holds no lamp. A room has to add its own light.

**Checks:** `check_item.py` passes (28 parts, 6,572 triangles, 0.28 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
