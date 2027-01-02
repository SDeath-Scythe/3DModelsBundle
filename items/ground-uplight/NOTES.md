# Ground uplight

Small round light that lies flush in the paving, with a steel ring and a bright glass.

- **Size:** 0.13 m wide, 0.13 m deep, 0.12 m high.
- **Origin:** middle; the top of the paving is z = 0, and the can goes down below it.
- **Files:** `ground-uplight.glb`, `ground-uplight.html` (viewer), `ground-uplight.blend`, `scripts/build.py`, `renders/`.

**Parts:** `can`, `glass`, `ring`, `screw_*` (3).

**To recolor:** light is `light_warm`, ring is `steel_brushed`. All materials: `metal_black`, `light_warm`, `steel_brushed`.

**Guessed:** the size.

**Checks:** `check_item.py` passes (6 parts, 1,200 triangles, 0.05 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the can closes against the ring, so no light leaks out below.
