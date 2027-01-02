# Kerb stones

Four grey kerb stones with a round upper edge, for the line between the road and the pavement. They repeat end to end.

- **Size:** 2.40 m wide, 0.15 m deep, 0.18 m high.
- **Origin:** middle; the road surface is z = 0 and the stones stand 12 cm above it. The road side is the front.
- **Files:** `kerb.glb`, `kerb.html` (viewer), `kerb.blend`, `scripts/build.py`, `renders/`.

**Parts:** `joint_bed`, `stone_*` (4).

**To recolor:** concrete is `concrete_light`. All materials: `mortar_dark`, `concrete_light`.

**Guessed:** stone length and height.

**Checks:** `check_item.py` passes (5 parts, 108 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The bed under the stones is lower, so it no longer shows beside the road.
