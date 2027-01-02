# Desert dunes painting

A canvas of desert dunes at sunset in a slim oak frame, with a dark gap all round. The picture is our own.

- **Size:** 1.24 m wide, 0.04 m deep, 0.84 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `art-dunes.glb`, `art-dunes.html` (viewer), `art-dunes.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `canvas`, `canvas_edge`, `frame`, `hanger_left`, `hanger_right`, `shadow_gap`.

**To recolor:** frame is `wood_oak`. All materials: `board_black`, `print_dunes`, `fabric_canvas`, `wood_oak`, `metal_silver`.

**Guessed:** the design. The picture is our own, made with `_shared/tools/make_art.py`.

**Checks:** `check_item.py` passes (7 parts, 176 triangles, 0.49 MB) and the viewer test passes. Reviews are in `reviews/`.
