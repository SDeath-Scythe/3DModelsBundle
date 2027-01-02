# Turkish eggs

Two poached eggs on yoghurt with chilli butter, dill and toasted bread, in a speckled bowl.

- **Size:** 19.6 cm wide, 19.6 cm deep, 9.8 cm high.
- **Origin:** on the table, middle of the bowl.
- **Files:** `turkish-eggs.glb`, `turkish-eggs.html` (viewer), `turkish-eggs.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bowl`, `bread_*` (2), `butter_*` (11), `chilli_flakes`, `dill`, `egg_left`, `egg_right`, `yoghurt`, `yolk`, `yolk_pool`.

**To recolor:** bowl is `stoneware_speckled`, chilli butter is `chilli_butter`. All materials: `stoneware_speckled`, `bread_toasted`, `bread_crust`, `chilli_butter`, `chilli_red`, `herb_green`, `egg_white`, `yoghurt`, `egg_yolk`.

**Guessed:** the way it is plated.

**Checks:** `check_item.py` passes (21 parts, 35,768 triangles, 1.05 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the yolk runs out of a cut in the egg without a break, and the bread slices stand apart.
