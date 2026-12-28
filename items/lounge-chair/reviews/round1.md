# Review round 1: lounge-chair

Looked at: pictures 01 and 02; `scripts/build.py`; `lounge-chair.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (12 parts, 41,382 triangles, 1.11 MB).

## Problems

- **LOW: the chair is not centred on its origin.**
  - Evidence: it runs from y -0.337 to 0.388 and x -0.386 to 0.383, so its middle is 25 mm behind the origin.
  - Change: move the shell, seat and legs 25 mm to the front, or note it in `NOTES.md`.
- **LOW: the first colour dot is not the colour of the model.**
  - Evidence: `item.json` shows `#a8713f`, the script paints `#9b6d47`.
  - Change: use `#9b6d47` as the first shell colour.

## Checked and fine

- 0.77 x 0.73 x 0.76, seat 0.448 high, 0.58 wide and 0.61 deep, arms 0.62. All normal for a lobby tub chair.
- The quilting is real relief, even all the way round, and fades out cleanly at the edges.
- Every leg enters the shell (11 mm at the front, 24 mm at the back) and stands on its glide. The seat cushion sits 1.5 mm above its platform, which does not show.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: PASS
