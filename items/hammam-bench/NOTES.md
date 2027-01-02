# Hammam bench

A marble bench for the wall of a hammam, 1.60 m long, with blue star tiles in three pointed arches under the seat.

- **Size:** 1.60 m wide, 0.46 m deep, 0.46 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `hammam-bench.glb`, `hammam-bench.html` (viewer), `hammam-bench.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arch_*` (3), `body`, `plinth`, `seat`, `tiles_*` (3).

**To recolor:** All materials: `marble_grey`, `marble_red`, `zellige_wall`.

**Guessed:** length and the arches.

**Checks:** `check_item.py` passes (9 parts, 3,300 triangles, 0.51 MB) and the viewer test passes. Reviews are in `reviews/`.
