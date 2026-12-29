# Review round 1: toilet-cubicle

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `toilet-cubicle.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. The door was also turned from 0 to 75 degrees in steps of 5. Metres, front is -y.

## Problems

- **MEDIUM: the hinges cut into the fixed panel when the door opens.**
  - Evidence: the barrels are 7 mm away from the pivot line, so from 10 degrees on they swing into `front_left`, up to 7 mm deep.
  - Change: `(-.0010, .0070, z - .04)` to `(0, 0, z - .04)`. The barrel then turns on its own spot, half sunk in the joint like a butt hinge.

## Checked and fine

- The door itself swings in free from 0 to 75 degrees, clear of the paper holder. Gaps beside it are 3 to 4 mm.
- 1.20 x 1.50, door 0.62 wide, 0.15 open below, top at 2.04: right for a public toilet. Lock 1.02 up, hook 1.65 up, paper 0.76 up and within reach.
- Lock has a green mark outside and a knob inside. The roll hangs on its arm. All fixed parts are joined; the door hangs on its hinges.
- The foot plate at the right front stands 20 mm past the 1.20 width; it does not hit the next cubicle's feet. The last cubicle of a row needs a wall on its left.
- Swatch material `laminate_walnut` exists. The text matches.

Verdict: FIX THEN PASS
