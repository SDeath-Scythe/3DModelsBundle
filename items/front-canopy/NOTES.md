# Slatted street canopy

Canopy section of upright wooden slats in a deep red-brown steel frame, fixed to the wall above a terrace.

- **Size:** 3.20 m wide, 2.20 m deep, 0.26 m high.
- **Origin:** underside of the frame, middle of the back edge; the wall is y = 0. Sections sit side by side every 3.20 m.
- **Files:** `front-canopy.glb`, `front-canopy.html` (viewer), `front-canopy.blend`, `scripts/build.py`, `renders/`.

**Parts:** `beam_back`, `beam_front`, `beam_left`, `beam_right`, `bolt_left_*` (4), `bolt_right_*` (4), `cross_bar_*` (2), `slat_*` (23), `wall_plate_left`, `wall_plate_right`.

**To recolor:** steel frame is `steel_maroon`, slats is `wood_slat`. All materials: `steel_maroon`, `steel_brushed`, `wood_slat`.

**Guessed:** the depth, the number of slats and how it is fixed to the wall.

**Checks:** `check_item.py` passes (39 parts, 3,700 triangles, 0.24 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the slats now run from the wall to the street, two of them wider; the four outer beams have one height and meet in cut corners; calmer grain.
