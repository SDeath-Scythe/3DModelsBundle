# Notepad and pen

A yellow lined pad with a red binding and a black pen, one for each place at a meeting.

- **Size:** 0.15 m wide, 0.21 m deep, 0.02 m high.
- **Origin:** middle of the underside.
- **Files:** `notepad.glb`, `notepad.html` (viewer), `notepad.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** the pen is its own part.

**Parts:** `binding`, `card`, `line_*` (20), `pages`, `pen`, `pen_button`, `pen_clip`, `pen_clip_foot`, `pen_ring`, `pen_tip`.

**To recolor:** paper is `paper_yellow`. All materials: `tape_red`, `paper_grey`, `ink_line`, `paper_yellow`, `plastic_black`, `metal_silver`.

**Guessed:** the pen.

**Checks:** `check_item.py` passes (29 parts, 948 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The pages and the card end at the binding, so nothing overlaps.
