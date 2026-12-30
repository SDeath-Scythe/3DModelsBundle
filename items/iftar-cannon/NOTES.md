# Iftar cannon

A small decorative cannon on a wooden carriage, like the ones fired at sunset to end the fast.

- **Size:** 0.54 m wide, 0.97 m deep, 0.49 m high.
- **Origin:** on the floor in the middle.
- **Files:** `iftar-cannon.glb`, `iftar-cannon.html` (viewer), `iftar-cannon.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.
- **Moving parts:** `barrel` tilts on its pins; `wheel_left` and `wheel_right` turn on the axle.

**To recolor:** the barrel is `brass`, the wood `wood_cedar`, the iron `iron_black`.

**Guessed:** the whole piece. No photo was used.

**Checks:** `check_item.py` passes (27 parts, 12,528 triangles, 0.79 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
