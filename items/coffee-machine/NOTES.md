# Self service coffee machine

A black self service coffee machine with beans in the top, a touch screen with six drinks, and a cup on the drip tray.

- **Size:** 0.32 m wide, 0.47 m deep, 0.68 m high.
- **Origin:** under the machine, middle of its base.
- **Files:** `coffee-machine.glb`, `coffee-machine.html` (viewer), `coffee-machine.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `hopper_lid` opens in the viewer.

**Parts:** `bay_back`, `beans`, `beans_heap`, `body_back`, `cable_box`, `cup`, `cup_coffee`, `cup_handle`, `drip_grid`, `drip_tray`, `foot`, `foot_*` (4), `head`, `hopper`, `lid_grip`, `lid_plate`, `hopper_lid`, `icon_*` (6), `power_button`, `screen`, `screen_title`, `spout_block`, `spout_left`, `spout_right`, `trim_left`, `trim_right`, `vent`, `water_spout`, `word_*` (6).

**To recolor:** body is `plastic_black`. All materials: `plastic_dark`, `coffee_beans`, `plastic_black`, `china_white`, `coffee`, `metal_silver`, `glass_smoke`, `print_coffee`, `print_white`, `glass_black`.

**Guessed:** the whole piece. No brand.

**Checks:** `check_item.py` passes (41 parts, 85,081 triangles, 3.59 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The cup space has a dark back, the hopper holds more beans, and there is a vent at the back.
