# Review round 1: corner-flats

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece standing in the street. Sizes in metres.

## Must fix

- **window frames on the ground floor lie in the same plane as the clay wall. MUST FIX (will flicker)**
  - Found in the numbers; the still renders do not show it (`02_closeup_corner.jpg` is the area).
  - The base box is .12 thick around y = 0, so its face is y = -.06. The frame in `lite` (y -.02, .08 thick) also ends at y = -.06.
  - Fix: base box `.12` -> `.08`, and its overhang `o` from `.06` to `.04`. The frames then stand out 2 cm. (The other `if o` tests still work.)

## Should fix or nice to have

- **no way in. SHOULD FIX (it stands by a crossroads)**
  - Fix: on the front at `i == 3`, in place of the shop: surround `(2.0, .14, 2.9)` at y -.05, z 1.45; door `(1.5, .06, 2.5)` at y -.12, z 1.25, `wood_door`; canopy `(2.6, 1.0, .14)` at y -.50, z 3.05. For one shop per side, start the `lite` at z .05 so it reads as a glass door.
- **the ledge over the shops jumps 10 cm at each corner. NICE**
  - Fix: front and back ledge length `L + .5` -> `L + .7`.

Verdict: FIX FIRST. All of it is done in the final piece.
