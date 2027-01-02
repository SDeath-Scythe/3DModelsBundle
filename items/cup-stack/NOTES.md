# Stacked cups

Three stacks of cups without handles in sand, white and sage, on a small tray beside a pile of matching saucers.

- **Size:** 0.44 m wide, 0.15 m deep, 0.22 m high.
- **Origin:** on the counter, middle of the tray.
- **Files:** `cup-stack.glb`, `cup-stack.html` (viewer), `cup-stack.blend`, `scripts/build.py`, `renders/`.

**Parts:** `cup_sage_*` (4), `cup_sand_*` (6), `cup_white_*` (5), `saucer_*` (8), `tray`.

**To recolor:** sand cups is `cup_sand`, sage cups is `cup_sage`. All materials: `cup_sage`, `cup_sand`, `cup_white`, `wood_walnut`.

**Guessed:** the number of cups.

**Checks:** `check_item.py` passes (24 parts, 22,572 triangles, 0.90 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the cups stand clear of each other, and the speckles are finer.
