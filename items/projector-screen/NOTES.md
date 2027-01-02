# Projector screen

A pull-down screen, 2.4 m wide, in a white case. It shows a sample welcome slide that you can change.

- **Size:** 2.60 m wide, 0.10 m deep, 1.77 m high.
- **Origin:** middle; the back is on y = 0 and the pull loop hangs a little below z = 0.
- **Files:** `projector-screen.glb`, `projector-screen.html` (viewer), `projector-screen.blend`, `scripts/build.py`, `renders/`.

**Parts:** `border`, `case_end_left`, `case_end_right`, `case_front`, `lower_bar`, `lower_bar_end_left`, `lower_bar_end_right`, `picture`, `pull_loop`, `roller`, `sheet_back`, `wall_bracket_left`, `wall_bracket_right`.

**To recolor:** All materials: `fabric_black`, `plastic_grey`, `metal_white`, `print_welcome`, `fabric_grey`.

**Guessed:** the whole screen. No photo showed one. The welcome slide is our own design.

**Checks:** `check_item.py` passes (13 parts, 2,290 triangles, 0.12 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The case now holds the roller.
