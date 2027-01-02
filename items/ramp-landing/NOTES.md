# Ramp landing

The flat dark granite part between the two halves of the ramp, 0.40 m high, where a wheelchair turns. It has a kerb on three sides.

- **Size:** 2.64 m wide, 1.50 m deep, 0.48 m high.
- **Origin:** on the floor, in the middle of the open side; both lanes of the ramp meet it on y = 0.
- **Files:** `ramp-landing.glb`, `ramp-landing.html` (viewer), `ramp-landing.blend`, `scripts/build.py`, `renders/`.

**Parts:** `body`, `kerb_*` (2), `kerb_back`, `top_*` (3).

**To recolor:** stone is `granite_dark`. All materials: `granite_dark`.

**Guessed:** the size, which gives a wheelchair a full turning circle.

**Checks:** `check_item.py` passes (7 parts, 660 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.
