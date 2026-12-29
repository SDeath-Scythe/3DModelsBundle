# Review round 1: lift-directory

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `lift-directory.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. Metres, front is -y.

## Problems

- **MEDIUM: all the lettering can flicker.**
  - Evidence: all 12 lines of lettering are 0.4 mm in front of the board.
  - Change: `-.0204, z)` to `-.0210, z)` in `left` (gap 1.0 mm).
- **MEDIUM: the floor number 1 reads as a capital I.**
  - Evidence: `floor_2` is a plain bar (pictures 01 and 04).
  - Change: add `one` to `_shared/lettering.py` (text in the review of `sign-digits`); `from lettering import letters` to `from lettering import letters, one`; in `left`, `res=5, **k); o.location` to `res=5, **k)`, then the line `    if text == "1": one(o)`, then `    o.location`.
- **LOW: a comma is missing where a line breaks.**
  - Evidence: "Event hall, meeting room" / "gym, billiards, library", and "Restaurant, lounge" / "public toilets".
  - Change: `if ", " in s else ""), .0190` to `if ", " in s else "") + ("," if s.count(", ") > 1 else ""), .0190`.
- **LOW: the brass frame is open at the back.**
  - Evidence: `cap=False` leaves a 10 mm wide open strip behind it, all round, seen from the back.
  - Change: `root, brass, cap=False, smooth=35)` to `root, brass, closed=True, smooth=35)`.

## Checked and fine

- 0.460 x 0.640, back on y = 0, frame 14 mm wide. The words fit and nothing touches the frame. No hotel is named.
- Board, frame and lines are joined. Swatch material `plate_dark` exists. The text matches.
- The floors on it (G, 1, 2 to 8, rooms 201 to 808) must match the hotel when it is put together.

Verdict: FIX THEN PASS
