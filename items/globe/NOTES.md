# Floor globe

A floor globe with a map of the world, in a brass ring on a walnut stand with three legs.

- **Size:** 0.49 m wide, 0.48 m deep, 1.12 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `globe.glb`, `globe.html` (viewer), `globe.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `globe_ball` turns on its tilted axis.

**Parts:** `globe_ball`, `pin_north`, `pin_north_cap`, `pin_south`, `pin_south_cap`, `axis`, `column`, `cradle`, `cradle_cheek_back`, `cradle_cheek_front`, `foot_*` (3), `hub`, `hub_drop`, `leg_*` (3), `meridian`, `meridian_marks`.

**To recolor:** All materials: `map_world`, `metal_brass`, `wood_walnut`, `mark_dark`.

**Guessed:** the whole piece. No photo shows a library.

**Checks:** `check_item.py` passes (19 parts, 16,348 triangles, 0.98 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The text now says which parts are brass and which are walnut.
