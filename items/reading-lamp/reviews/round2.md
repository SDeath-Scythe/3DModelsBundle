# Reading lamp: review round 2

Reviewed: the new pictures 00 to 07, `scripts/build.py`, and `reading-lamp.glb` measured on its own. Judged without the reference photos.
The lamp was built and rendered again, but `build.py` has not changed since round 1.

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| H1 a different kind of lamp from the one described | Not answered | Still a white spotlight, and no note says why. See below. |
| L1 flat wall plate shaded like a lens | No | 03: the same light and dark sweep. The normals on the flat front lean up to 3 degrees. |
| L2 collar looks many-sided | No | 03: straight facets round the collar and the switch ring. Still 28 segments. |

## Findings

- **MEDIUM: which lamp is right is still open (was H1).** All views. As a hotel reading lamp the white spotlight is believable and well made, so this is only about matching the place. Change: look at the photos again. If they show a white spotlight, write that in `NOTES.md` and this point is closed. If they show a chrome lamp with a fabric shade, change the head and plate as round 1 describes.
- **LOW: the wall plate looks dented.** Views 03 and 05. Change: add a ring `(R_PLATE - .006, -.017)` to the `wall_plate` profile just before the centre point, so the flat front keeps flat normals.
- **LOW: facets on the collar and switch ring.** View 03. Change: 48 segments on both.
- **LOW: the viewer text promises more than it shows.** `item.json` says "jointed arm" and "the head tilts", but the arm is one bent tube and there is no button. Change: add a `moves` entry that turns `lamp_head`, or write "on a curved arm".

## Checked and fine

- 90 mm plate, 153 mm reach, 58 mm head: right for a headboard lamp. The back is on the wall line.
- Plate, arm, ball and head all touch. The reflector and warm light look good (02, 04).

Verdict: FIX THEN PASS
