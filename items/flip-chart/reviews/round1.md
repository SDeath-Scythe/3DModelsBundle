# Review round 1: flip chart

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes); the reference photos. The changes below were built on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 31 parts, 5,128 triangles, 0.20 MB, lowest point z 0.0005.

## Problems

- **HIGH: the two front legs go through the board and the paper.**
  - Evidence: they start behind the board at the top (y 0.1385) and end in front of it (y -0.30), but the board leans back only 9 degrees. `leg_left_upper` and `leg_right_upper` cut through `board_face`, `pad` and `front_sheet`. Pictures 01 and 04 show the legs coming out of the paper halfway down, and picture 07 shows them going in at the back.
  - Change: in the legs line, the front feet `(-.42, -.30, .0)` to `(-.42, -.13, .0)` and `(.42, -.30, .0)` to `(.42, -.13, .0)`. The legs then run down behind the board, 4 mm or more from the frame, and touch only the head at the top. A test picture shows a clean board.
- **LOW: the stand is not the one in the photos.**
  - Evidence: the photo with the flip chart shows one pole on a round base with wheels. Three legs are also a common, real kind, and the text says three legs.
  - Change: none needed, unless it has to match the photo.

## Checked and fine

- 0.87 wide, 1.83 high, board 0.70 x 1.02, paper 0.60 x 0.86. With the new feet it is 0.82 deep and still stands well: the board's weight is between the front and back feet.
- The clamp bar and knobs hold the pad, the pens lie on the tray, and the front sheet curls forward without touching the tray.
- No loose parts and no faces of two parts in one plane. No swatches or moves.

Verdict: FIX THEN PASS
