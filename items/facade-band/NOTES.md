# Stone band for an outside wall

A white moulded band with a thin bronze line that runs round a building between floors. It repeats side by side.

- **Size:** 2.40 m wide, 0.22 m deep, 0.30 m high.
- **Origin:** the back is on y = 0 and it comes forward.
- **Files:** `facade-band.glb`, `facade-band.html` (viewer), `facade-band.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band`, `strip`.

**To recolor:** stone is `render_white`. All materials: `render_white`, `metal_bronze`.

**Guessed:** the profile.

**Checks:** `check_item.py` passes (2 parts, 48 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The bronze line was hidden under the edge and now sits on the front. `facade-band-corner` takes it round a corner.
