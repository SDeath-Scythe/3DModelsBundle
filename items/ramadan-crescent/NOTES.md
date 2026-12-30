# Ramadan crescent

A large standing crescent with lights on both sides, a hanging lantern and a star, for a lobby or a photo corner.

- **Size:** 1.20 m wide, 0.52 m deep, 1.42 m high.
- **Origin:** on the floor in the middle.
- **Files:** `ramadan-crescent.glb`, `ramadan-crescent.html` (viewer), `ramadan-crescent.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.

**To recolor:** the field and base are `paint_navy`, the edge `brass`, the lights `light_warm`.

**Guessed:** the whole piece. No photo was used.

**Left as it is:** The lit parts glow by themselves, but the model holds no lamp. A room has to add its own light.

**Checks:** `check_item.py` passes (10 parts, 9,928 triangles, 0.36 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
