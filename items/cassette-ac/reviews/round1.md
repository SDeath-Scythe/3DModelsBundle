# Review round 1: ceiling air conditioner

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes); the reference photos. The changes below were built on a copy outside the repo and measured again. Heights are z above the ceiling (minus is down) and front is -y, in metres.

Measured: 41 parts, 2,640 triangles, 0.16 MB.

## Problems

- **LOW: the receiver window and the green light hover under the panel.**
  - Evidence: the panel slopes about 15 degrees there, but both parts are level. The receiver is 0.8 mm off at its inner edge and 5.2 mm at its outer edge (picture 03 shows the shadow). `status_led` touches nothing: 1.9 mm off at the nearest point.
  - Change: receiver centre `(H - .058, -(H - .018), -.0312)` to `(H - .058, -(H - .022), -.0296)` and `rot=(0, 0, 0)` to `rot=(math.radians(-15.2), 0, 0)`. Light position `(H - .085, -(H - .018), -.0318)` to `(H - .085, -(H - .022), -.0299)`, and add `rot=(math.radians(-15.2), 0, 0)`. Both then sit in the panel and stand out by 1.4 mm and 0.65 mm.

## Checked and fine

- 0.62 x 0.62 and 5 cm deep below the ceiling, so it covers one 60 cm tile.
- Wide white frame, four dark slots, square grille in the middle: as in the photos.
- The four flaps tip down on the outer side, which is the right way for air that blows outwards. They do not cut into the corners (4 mm clear).
- The flap pins are within 0.35 mm of the corner faces, but inside the corners, where nobody sees it.
- No swatches or moves.

Verdict: FIX THEN PASS
