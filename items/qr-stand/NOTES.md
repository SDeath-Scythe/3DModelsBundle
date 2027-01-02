# QR menu stand

Small clear acrylic table stand with a white card and a printed square code that says "Menu" and "Point your camera here".

- **Size:** 9.6 cm wide, 7.1 cm deep, 14.2 cm high.
- **Origin:** on the table, middle of the foot; the card faces the front.
- **Files:** `qr-stand.glb`, `qr-stand.html` (viewer), `qr-stand.blend`, `scripts/build.py`, `renders/`.

**Parts:** `card`, `code`, `code_corner_*` (3), `code_dot_*` (3), `foot`, `leaning_part`, `plate_back`, `plate_front`, `word_camera`, `word_menu`.

**To recolor:** print is `print_ink`, card is `paper_white`. All materials: `glass_thin`, `paper_white`, `print_ink`.

**Guessed:** the words; the code is an invented pattern that leads nowhere.

**Checks:** `check_item.py` passes (13 parts, 8,484 triangles, 0.38 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the plates stand in the foot, and the print lies on the card.
