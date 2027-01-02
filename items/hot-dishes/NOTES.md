# Hot buffet food

Three steel pans of food: rice with almonds, scrambled eggs with tomatoes, and grilled vegetables. They fit the chafing dishes of `buffet-counter`.

- **Size:** 1.69 m wide, 0.33 m deep, 0.06 m high.
- **Origin:** in the middle; the rims of the pans are on z = 0.
- **Files:** `hot-dishes.glb`, `hot-dishes.html` (viewer), `hot-dishes.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `pan_1`, `pan_2` and `pan_3` lift out.

**Parts:** `pan_*_floor` (3), `pan_*_food` (3), `pan_*_steel` (3), `pan_*` (3).

**To recolor:** All materials: `metal_steel`, `rice`, `leaf_green`, `raisin`, `almond`, `egg_scrambled`, `tomato`, `pepper_red`, `courgette_skin`, `courgette_in`, `pepper_yellow`, `aubergine`, `mushroom`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (9 parts, 45,020 triangles, 1.64 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The food had square corners that came through the round corners of the pans. It follows them now, and each pan has a floor.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
