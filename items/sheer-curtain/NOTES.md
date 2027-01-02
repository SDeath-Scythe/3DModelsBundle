# Sheer curtain

Thin cream curtain that hangs in even folds from a slim white rail, 2.4 m wide.

- **Size:** 2.40 m wide, 0.16 m deep, 3.35 m high.
- **Origin:** floor below the middle of the rail; the wall is y = 0.09 and the top of the rail is at z = 3.34. Curtains hang side by side every 2.40 m.
- **Files:** `sheer-curtain.glb`, `sheer-curtain.html` (viewer), `sheer-curtain.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bracket_*` (2), `curtain`, `rail`, `runners`, `wall_plate_*` (2).

**To recolor:** curtain is `cloth_sheer`. All materials: `paint_white`, `cloth_sheer`.

**Guessed:** the depth of the folds, the rail and its brackets.

**Checks:** `check_item.py` passes (7 parts, 7,104 triangles, 0.33 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** thinner cloth, runners that hold each fold and a rail on wall brackets.
