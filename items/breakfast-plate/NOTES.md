# Cooked breakfast

A white plate with two fried eggs, grilled tomatoes, cucumber, white cheese, olives, beans and a piece of flat bread.

- **Size:** 0.28 m wide, 0.28 m deep, 0.05 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `breakfast-plate.glb`, `breakfast-plate.html` (viewer), `breakfast-plate.blend`, `scripts/build.py`, `renders/`.

**Parts:** `flat_bread`, `food`, `plate`, `plate_line`.

**To recolor:** All materials: `bread_flat`, `egg_white`, `egg_yolk`, `tomato`, `tomato_in`, `cucumber_skin`, `cucumber_in`, `cheese_white`, `olive`, `beans`, `leaf_green`, `egg_edge`, `china_white`, `metal_gold`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (4 parts, 8,324 triangles, 0.32 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The cheese ran through the egg and the cucumber. There are fewer slices now and the cheese has its own place.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
