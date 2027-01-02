# Diamond relief panel

White outside wall section, 1.2 m wide, covered in a raised lattice of tall diamonds.

- **Size:** 1.20 m wide, 0.28 m deep, 3.90 m high.
- **Origin:** on the ground, middle; the outside face is on y = 0 and the wall goes back from it.
- **Files:** `diamond-panel.glb`, `diamond-panel.html` (viewer), `diamond-panel.blend`, `scripts/build.py`, `renders/`.

**Parts:** `foot`, `lattice`, `wall`.

**To recolor:** plaster is `render_white`. All materials: `render_white`.

**Guessed:** the size of the diamonds.

**Checks:** `check_item.py` passes (3 parts, 1,224 triangles, 0.11 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the lattice is closed at the sides and ends cleanly on the foot.
