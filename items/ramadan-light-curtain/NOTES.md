# Ramadan light curtain

Twelve strings of small lights on a brass rod, for a wall or a window. Each one ends in a crescent or a star.

- **Size:** 1.86 m wide, 0.06 m deep, 1.39 m high.
- **Origin:** the wall is y = 0 and the top is z = 0; it hangs down from there.
- **Files:** `ramadan-light-curtain.glb`, `ramadan-light-curtain.html` (viewer), `ramadan-light-curtain.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.

**To recolor:** the frames are `gold_light`, the lights `light_warm`, the rod `brass`.

**Guessed:** the whole piece. No photo was used.

**Left as it is:** The lit parts glow by themselves, but the model holds no lamp. A room has to add its own light.

**Checks:** `check_item.py` passes (21 parts, 12,536 triangles, 0.52 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
