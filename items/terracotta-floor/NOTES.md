# Herringbone brick floor

Fired clay bricks laid in a herringbone, 0.90 x 0.90 m, for the covered walk round a courtyard. It repeats in both directions.

- **Size:** 0.90 m wide, 0.90 m deep, 0.03 m high.
- **Origin:** the middle of the top; the tiles go down from z = 0.
- **Files:** `terracotta-floor.glb`, `terracotta-floor.html` (viewer), `terracotta-floor.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bricks`.

**To recolor:** All materials: `mortar`, `terracotta_1`, `terracotta_2`, `terracotta_3`, `terracotta_4`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (1 parts, 1,416 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** A brick that is cut at the edge now has the same colour and height on both sides, so the joints between two pieces no longer show.
