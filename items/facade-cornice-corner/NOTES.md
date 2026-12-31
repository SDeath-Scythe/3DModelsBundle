# Corner piece for the roof cornice

The corner of `facade-cornice`: the roof cornice turns 90 degrees round a building, with a bracket on each side.

- **Size:** 0.82 m wide, 0.82 m deep, 0.67 m high.
- **Origin:** the outer corner of the two walls is at x = 0, y = 0, and the foot is on z = 0. One arm runs to the left along the front, the other goes back along the side. Flip it for the other corner.
- **Files:** `facade-cornice-corner.glb`, `facade-cornice-corner.html` (viewer), `facade-cornice-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `bracket_*` (2), `foot`, `top`.

**To recolor:** stone is `render_white`. shadow board is `render_taupe`. All materials: `render_taupe`, `render_white`.

**Guessed:** the profile and the brackets.

**Checks:** `check_item.py` passes (5 parts, 182 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made after the review, which found the cornices running through each other at the corners.
