# Standby generator

A standby generator in a closed green steel case on a black base, so the hotel keeps its lights when the city's power goes. The control panel opens.

- **Size:** 3.07 m wide, 1.20 m deep, 1.91 m high.
- **Origin:** on the floor, in the middle; the control panel looks to the front.
- **Files:** `generator.glb`, `generator.html` (viewer), `generator.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The door of the panel opens and the cap of the exhaust lifts.

**Parts:** `door_back_*` (3), `door_front_*` (3), `exhaust`, `exhaust_collar`, `fuel_tray`, `gauge_*` (2), `handle_back_*` (3), `handle_front_*` (3), `hinge_back_*` (3), `hinge_front_*` (3), `house`, `intake`, `intake_dark`, `lamp_amber`, `lamp_green`, `lamp_red`, `lift_eye_*` (2), `name_plate`, `name_words`, `needle_*` (2), `outlet`, `outlet_dark`, `panel_door_leaf`, `panel_door_pull`, `panel_door_window`, `panel_door`, `panel_plate`, `panel_ready`, `panel_screen`, `panel_words`, `rain_cap_lid`, `rain_cap`, `skid_back`, `skid_cross_*` (4), `skid_front`, `stop_button`, `vent_back_*` (3), `vent_back_*_dark` (3), `vent_front_*` (2), `vent_front_*_dark` (2), `warning`, `warning_bolt`.

**To recolor:** house is `steel_green`. All materials: `steel_green`, `zinc`, `steel_dark`, `rubber_black`, `gauge_white`, `glow_amber`, `glow_green`, `glow_red`, `steel_light`, `glass_smoke`, `panel_dark`, `glow_screen`, `stop_red`, `sign_yellow`.

**Guessed:** everything; it is no brand's machine.

**Checks:** `check_item.py` passes (64 parts, 10,496 triangles, 0.48 MB) and the viewer test passes. Reviews are in `reviews/`.
