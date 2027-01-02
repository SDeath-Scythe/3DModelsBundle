# Bill tray

Small oak tray with a dark green bill folder, a printed receipt inside and two wrapped mints. The folder opens.

- **Size:** 24.0 cm wide, 16.0 cm deep, 2.0 cm high.
- **Origin:** on the table, middle of the tray.
- **Files:** `bill-tray.glb`, `bill-tray.html` (viewer), `bill-tray.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Open the folder.

**Parts:** `cover`, `cover_word`, `folder_back`, `folder_cover`, `folder_spine`, `mint_*` (2), `receipt`, `receipt_item_*` (4), `receipt_line`, `receipt_price_*` (4), `receipt_title`, `tray`.

**To recolor:** folder is `leather_green`, tray is `wood_oak`. All materials: `print_gold`, `leather_green`, `mint_efe9dc`, `mint_a9c4b0`, `paper_white`, `print_ink`, `wood_oak`.

**Guessed:** the whole set; the photos do not show it.

**Checks:** `check_item.py` passes (18 parts, 20,400 triangles, 1.00 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the cover stops before it reaches the rim, and there is a picture of the open folder.
