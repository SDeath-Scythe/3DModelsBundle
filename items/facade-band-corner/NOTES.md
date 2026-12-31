# Corner piece for the white band

The corner of `facade-band`: the white band with its bronze line turns 90 degrees round a building.

- **Size:** 0.51 m wide, 0.51 m deep, 0.30 m high.
- **Origin:** the outer corner of the two walls is at x = 0, y = 0, and the foot is on z = 0. One arm runs to the left along the front, the other goes back along the side. Flip it for the other corner.
- **Files:** `facade-band-corner.glb`, `facade-band-corner.html` (viewer), `facade-band-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band`, `strip`.

**To recolor:** stone is `render_white`. All materials: `render_white`, `metal_bronze`.

**Guessed:** the profile.

**Checks:** `check_item.py` passes (2 parts, 76 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made after the review, which found open ends where the bands met at the corners.
