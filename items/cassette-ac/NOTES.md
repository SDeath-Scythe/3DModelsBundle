# Ceiling air conditioner

A square white air conditioner for an office ceiling, with a grille and four air flaps. It covers one 60 cm tile of `ceiling-grid`.

- **Size:** 0.62 m wide, 0.62 m deep, 0.05 m high.
- **Origin:** on the ceiling, z = 0; only the thin cover hangs below.
- **Files:** `cassette-ac.glb`, `cassette-ac.html` (viewer), `cassette-ac.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** the four flaps turn.

**Parts:** `grille_bar_*` (17), `grille_frame`, `grille_rib_*` (3), `panel_frame`, `receiver`, `corner_*` (4), `flap_pin_*_l` (4), `flap_pin_*_r` (4), `flap_*` (4), `flap_pivot_*` (4), `side_*` (4), `slot_floor`, `status_led`.

**To recolor:** All materials: `plastic_white`, `plastic_grey`, `rubber_black`, `led_green`.

**Guessed:** the inside. No brand.

**Checks:** `check_item.py` passes (41 parts, 2,640 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The receiver and the small light now follow the slope of the cover.
