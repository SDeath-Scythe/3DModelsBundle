# Plain outside wall section

A plain outside wall section in cream stone, 1.2 m wide and one floor high. Put `facade-plain-shifted` to the right of it and the stones run on.

- **Size:** 1.20 m wide, 0.25 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-plain.glb`, `facade-plain.html` (viewer), `facade-plain.blend`, `scripts/build.py`, `renders/`.

**Parts:** `wall`.

**To recolor:** stone is `stone_cream`. All materials: `stone_cream`.

**Guessed:** wall thickness of 0.25 m.

**Checks:** `check_item.py` passes (1 parts, 12 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dec 31: the wall got real stone in place of plain colour. The stone pattern is 2.4 m wide, so it takes two sections before it repeats.
