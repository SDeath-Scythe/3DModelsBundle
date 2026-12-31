# Meeting room sign

A dark door sign with a table with eight chairs in brass and the word MEETING, for the door of the meeting room.

- **Size:** 0.16 m wide, 0.01 m deep, 0.22 m high.
- **Origin:** middle of the plate; the back is on y = 0.
- **Files:** `sign-meeting.glb`, `sign-meeting.html` (viewer), `sign-meeting.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back_box`, `chair_high`, `chair_left_*` (3), `chair_low`, `chair_right_*` (3), `plate`, `table`, `word`.

**To recolor:** picture and word is `brass_brushed`. plate is `plate_dark`. All materials: `plate_dark`, `brass_brushed`.

**Guessed:** design and size; it is the same plate as the staff sign.

**Checks:** `check_item.py` passes (12 parts, 3,369 triangles, 0.11 MB) and the viewer test passes. Reviews are in `reviews/`.
