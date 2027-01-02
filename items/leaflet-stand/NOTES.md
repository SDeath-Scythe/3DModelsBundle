# Leaflet stand

A clear stand with four stacks of leaflets about trips, for a reception desk. The covers are our own pictures.

- **Size:** 0.24 m wide, 0.15 m deep, 0.28 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `leaflet-stand.glb`, `leaflet-stand.html` (viewer), `leaflet-stand.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `leaflets_1` to `leaflets_4` lift out.

**Parts:** `back_*` (2), `foot`, `front_*` (2), `cover_*` (4), `paper_*` (4), `leaflets_*` (4), `lean`, `shelf_*` (2), `side_left`, `side_right`.

**To recolor:** All materials: `acrylic`, `acrylic_edge`, `print_leaflets`, `paper_white`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (17 parts, 1,596 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** A stack now slides out along its own lean, clear of the front pane.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
