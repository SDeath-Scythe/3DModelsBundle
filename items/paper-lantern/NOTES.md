# Paper lantern

Wide round hanging lantern of white paper over thin upright brown ribs, softly lit.

- **Size:** 0.63 m wide, 0.63 m deep, 1.05 m high.
- **Origin:** on the ceiling (z = 0); the lantern hangs 1.05 m down from it.
- **Files:** `paper-lantern.glb`, `paper-lantern.html` (viewer), `paper-lantern.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bulb`, `bulb_holder`, `ceiling_cup`, `cord`, `cross_wire_*` (2), `paper`, `ribs`, `ring_foot`, `ring_top`.

**To recolor:** paper is `paper_lit`, ribs is `wood_rib`. All materials: `globe_lit`, `metal_black`, `paper_lit`, `wood_rib`.

**Guessed:** the number of ribs and the length of the cord.

**Checks:** `check_item.py` passes (10 parts, 9,648 triangles, 0.31 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** a brighter and rounder shape.
