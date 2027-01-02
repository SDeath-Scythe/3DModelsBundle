# Old town ink drawing

A wide ink drawing of an old town on a hill, in a walnut frame with a gold strip and a mount.

- **Size:** 1.40 m wide, 0.03 m deep, 0.82 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `art-old-town.glb`, `art-old-town.html` (viewer), `art-old-town.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `frame`, `glass`, `hanger_left`, `hanger_right`, `inner_strip`, `mount`, `print`.

**To recolor:** frame is `wood_dark`. All materials: `board_backing`, `wood_dark`, `glass_clear`, `metal_silver`, `metal_gold_soft`, `paper_mount`, `print_town`.

**Guessed:** the design. The picture is our own, made with `_shared/tools/make_art.py`.

**Checks:** `check_item.py` passes (8 parts, 204 triangles, 0.54 MB) and the viewer test passes. Reviews are in `reviews/`.
