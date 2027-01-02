# Granite entrance steps

Four dark granite steps with metal edges, 2.4 m wide, that go up to `granite-platform`. Repeat them for wider stairs.

- **Size:** 2.40 m wide, 1.30 m deep, 0.64 m high.
- **Origin:** the back is on y = 0 and the steps come forward and down to z = 0.
- **Files:** `entrance-steps.glb`, `entrance-steps.html` (viewer), `entrance-steps.blend`, `scripts/build.py`, `renders/`.

**Parts:** `body`, `grip_*` (4), `tread_*` (4).

**To recolor:** stone is `granite_dark`. All materials: `granite_dark`, `strip_grip`.

**Guessed:** step size, 0.16 m high and 0.32 m deep.

**Checks:** `check_item.py` passes (9 parts, 132 triangles, 0.29 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The stone treads and the body no longer share a face, and the top step meets the platform.
