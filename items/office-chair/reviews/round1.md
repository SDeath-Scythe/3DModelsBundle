# Review round 1: office-chair

Looked at: pictures 01 and 02; `scripts/build.py`; `office-chair.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (39 parts, 15,668 triangles, 0.54 MB). It does not look for parts that hang free.

## Problems

- **MEDIUM: the backrest is not attached, and its bracket goes through the seat.**
  - Evidence: the bracket ends 7.9 mm behind the back shell and touches it nowhere, so the whole backrest hangs free. Lower down the bracket passes 13 mm inside the rear edge of the seat cushion (cushion to y 0.237, bracket from about y 0.21).
  - Change: lead the bracket under and behind the cushion and into the shell: `(0, .120, SEAT - .075)`, `(0, .235, SEAT - .078)`, `(0, .268, SEAT - .020)`, `(0, .262, .56)`, `(0, .226, .68)`, each minus `Z` as now.
- **LOW: the first colour dot is not the colour of the model.**
  - Evidence: `item.json` shows `#2f4f86`, the script paints `#2d4a78`.
  - Change: use `#2d4a78` as the first colour.

## Checked and fine

- Seat 0.478 high and 0.48 wide, arms 0.68, back top 0.955, base 0.59 across. Arms go under the meeting table rail (0.689) with 7 mm to spare.
- Button: right way. The pivot is on the axis of the gas post (x 0, y 0). Seat, back, arms, lever and tilt box all turn together, and touch nothing on the base.
- All ten castor wheels touch the floor. Post, sleeve, hub and arms are connected.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
