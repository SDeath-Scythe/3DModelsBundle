# Stack of towels

Three folded white towels with two rolled ones on top, for a shelf or the end of a bed.

- **Size:** 0.41 m wide, 0.32 m deep, 0.26 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `towel-stack.glb`, `towel-stack.html` (viewer), `towel-stack.blend`, `scripts/build.py`, `renders/`.

**Parts:** `roll_*_cloth` (2), `roll_*` (2), `towel_*_band` (3), `towel_*_cloth` (3), `towel_*` (3).

**To recolor:** towels is `fabric_towel`. All materials: `fabric_towel`, `fabric_band`.

**Guessed:** the whole stack.

**Checks:** `check_item.py` passes (8 parts, 17,664 triangles, 0.63 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The ends of the rolls show the spiral and the sides show the layers.
