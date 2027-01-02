# Six-sided paving

A square of ground, 2.4 x 2.4 m, in grey six-sided paving stones. It repeats in both directions.

- **Size:** 2.40 m wide, 2.40 m deep, 0.06 m high.
- **Origin:** middle; the walking surface is z = 0 and it goes down from there.
- **Files:** `pavers.glb`, `pavers.html` (viewer), `pavers.blend`, `scripts/build.py`, `renders/`.

**Parts:** `sand_bed`, `stones_*` (3).

**To recolor:** main stone is `paver_1`. All materials: `sand`, `paver_1`, `paver_2`, `paver_3`.

**Guessed:** paver size and pattern.

**Checks:** `check_item.py` passes (4 parts, 2,784 triangles, 0.24 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Stones cut at the edge have no bevel there, so a field of sections shows no straight line.
