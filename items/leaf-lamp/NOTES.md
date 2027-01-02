# Leaf lamp

Large leaf-shaped hanging lamp of glowing yellow fabric with a white rim, hung nearly level.

- **Size:** 1.31 m wide, 0.59 m deep, 0.89 m high.
- **Origin:** on the ceiling (z = 0) above the middle of the lamp; its lowest point is 0.89 m below.
- **Files:** `leaf-lamp.glb`, `leaf-lamp.html` (viewer), `leaf-lamp.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ceiling_cup`, `cloth_above`, `cord_*` (2), `cord_foot_*` (2), `fabric_below`, `ribs`, `rim`.

**To recolor:** fabric is `fabric_glow`, rim and top is `canvas_cream`. All materials: `metal_black`, `canvas_cream`, `fabric_glow`, `rib_amber`.

**Guessed:** the curve of the leaf, the white top and the length of the cords.

**Checks:** `check_item.py` passes (9 parts, 5,956 triangles, 0.31 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the glow is lighter in the middle and amber towards the rim, and the ribs are finer.
