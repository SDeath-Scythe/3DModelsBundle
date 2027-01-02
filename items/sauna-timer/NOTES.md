# Sauna timer and thermometer

A wood board for the sauna wall with a sand timer that turns over and a round dial that shows the heat.

- **Size:** 0.17 m wide, 0.09 m deep, 0.46 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `sauna-timer.glb`, `sauna-timer.html` (viewer), `sauna-timer.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `sand_glass` turns over.

**Parts:** `axle`, `board`, `dial`, `dial_marks`, `dial_rim`, `mark_*` (3), `needle`, `needle_hub`, `glass`, `holder_back`, `holder_foot`, `holder_rod_*` (2), `holder_top`, `sand_high`, `sand_low`, `sand_glass`.

**To recolor:** wood is `wood_spa`. All materials: `brass_polished`, `wood_spa`, `dial_white`, `print_dark`, `needle_red`, `glass_clear`, `sand_rose`.

**Guessed:** the marks on the dial. No brand.

**Checks:** `check_item.py` passes (18 parts, 3,790 triangles, 0.24 MB) and the viewer test passes. Reviews are in `reviews/`.
