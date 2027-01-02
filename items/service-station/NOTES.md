# Waiter station

Oak cabinet with doors, drawers and two open shelves that hold plates, glasses and menus for the waiters.

- **Size:** 1.41 m wide, 0.49 m deep, 1.98 m high.
- **Origin:** floor at the wall, middle; the wall is y = 0 and the cabinet stands 0.46 m out from it.
- **Files:** `service-station.glb`, `service-station.html` (viewer), `service-station.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Open the doors. Open the top drawer.

**Parts:** `back_board`, `bowls`, `carafe_*` (3), `cups`, `cutlery_*` (4), `dinner_plates`, `divider_*` (3), `door_front_left`, `door_front_right`, `door_left`, `door_pull_left`, `door_pull_right`, `door_right`, `drawer_*` (2), `drawer_floor_*` (2), `drawer_front_*` (2), `drawer_pull_*` (2), `drawer_sides_*` (2), `floor_board`, `glasses`, `inside_shelf`, `menu_end`, `menus`, `middle_board`, `napkins`, `plinth`, `roof_board`, `shelf_*` (2), `side_left`, `side_plates`, `side_right`, `spare_bowls`, `spare_plates`, `stone_top`, `wall_panel`.

**To recolor:** oak is `wood_oak`, top is `stone_grey`. All materials: `board_pale`, `stoneware_speckled`, `glass_clear`, `wood_oak`, `steel_brushed`, `menu_cover`, `canvas_cream`, `metal_black`, `stone_grey`, `panel_cream`.

**Guessed:** what lies in the cabinet and the drawers.

**Checks:** `check_item.py` passes (44 parts, 27,420 triangles, 1.29 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the doors turn on their front corner, the drawer holds real cutlery, and the glasses are clear.
