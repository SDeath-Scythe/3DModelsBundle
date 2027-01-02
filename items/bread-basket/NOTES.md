# Bread basket

Round rolls, croissants and three flat breads on a linen cloth in a woven basket, for the breakfast buffet.

- **Size:** 0.44 m wide, 0.30 m deep, 0.21 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `bread-basket.glb`, `bread-basket.html` (viewer), `bread-basket.blend`, `scripts/build.py`, `renders/`.

**Parts:** `basket`, `cloth`, `flat_breads`, `handle_left`, `handle_right`, `rim_*` (2), `rolls`.

**To recolor:** All materials: `weave_reed`, `fabric_napkin`, `bread_flat`, `cane`, `bread_crust`, `sesame`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (8 parts, 14,080 triangles, 0.88 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The rim cut through the cloth, which now lies over it. The reed had the wrong pattern and is plain now.
