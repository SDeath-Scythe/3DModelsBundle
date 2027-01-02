# Iced coffee

Tall glass of iced coffee with milk below, coffee above, ice cubes at the top and a black straw.

- **Size:** 7.2 cm wide, 7.2 cm deep, 20.0 cm high.
- **Origin:** on the table, middle of the glass.
- **Files:** `iced-coffee.glb`, `iced-coffee.html` (viewer), `iced-coffee.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Lift the straw.

**Parts:** `coffee`, `glass`, `ice_*` (3), `straw`, `straw_lift`.

**To recolor:** straw is `straw_black`. All materials: `coffee_milk`, `glass_thin`, `glass_edge`, `ice_clear`, `straw_black`.

**Guessed:** the straw.

**Checks:** `check_item.py` passes (6 parts, 7,936 triangles, 0.24 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the straw passes between the ice, and the glass has a thick foot.
