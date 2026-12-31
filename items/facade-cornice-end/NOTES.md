# End piece for the roof cornice

A closed end for `facade-cornice`, where the cornice stops on a wall.

- **Size:** 0.82 m wide, 0.53 m deep, 0.67 m high.
- **Origin:** the back is on y = 0 and the foot on z = 0. The arm runs to the left of x = 0 and the end stands to the right. Flip it for the other end.
- **Files:** `facade-cornice-end.glb`, `facade-cornice-end.html` (viewer), `facade-cornice-end.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `bracket_*`, `foot`, `top`.

**To recolor:** stone is `render_white`. shadow board is `render_taupe`. All materials: `render_taupe`, `render_white`.

**Guessed:** the profile and the bracket.

**Checks:** `check_item.py` passes (4 parts, 130 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made after the review, which found the cornice cut off open at its front end.
