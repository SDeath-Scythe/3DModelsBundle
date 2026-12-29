# Review round 1: treadmill

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `treadmill.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The changes below were tried on a copy outside the repo: all parts then hold together and nothing flickers. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (57 parts, 11,696 triangles, 0.47 MB). It does not look for parts that float.

## Problems

- **HIGH: the uprights, handles and console are not joined to the machine.**
  - Evidence: nothing in the group of 30 parts (uprights, their feet, handles, console) touches the base. The uprights start at x 0.375. The base rails end at x 0.343 (32 mm away), and the motor cover ends at 0.3675 (7.5 mm away). Pictures 01 and 07 show the gap at the foot of the uprights.
  - Change: add a bracket in the upright loop: `box(f"upright_bracket_{s}", (.075, .070, .050), (sx * .355, .800, .066), root, silver, bevel=.003)`. It runs from inside the base rail into the upright.
- **LOW: the plates under the uprights hang 26 mm above the floor.**
  - Evidence: `upright_foot_*` runs from z 0.026 to 0.056, and they look like feet that miss the floor (pictures 05 and 07).
  - Change: height .030 to .0555 and centre z .0410 to .02825, so they stand on z 0.0005.
- **LOW: the badge floats over the motor cover.**
  - Evidence: the gap under it is 1 mm at the back and 7 mm at the front, because the cover slopes 5 degrees there and the badge is turned the other way. Picture 05 shows it.
  - Change: centre z .2835 to .2788, and turn `math.radians(-1)` to `math.radians(5.3)`.
- **LOW: the cross bar stops short of the uprights and runs along their front edge.**
  - Evidence: its ends are at x 0.372 and the uprights start at 0.375. The bar is centred on y 0.640, but at that height the upright runs from about y 0.637 to 0.722.
  - Change: `cyl("cross_bar", .017, .764, (-.382, .680, 1.040), ...)`.
- **LOW: `bottle_holder_*` is a flat plate, not a holder.**
  - Evidence: 8 x 90 x 100 mm, with nothing to hold a bottle.
  - Change: rename it to `console_clamp_*`, or give it a cup.

## Checked and fine

- 0.89 x 1.94 x 1.29. The belt is 0.51 wide and its top is at 0.175. Right for a gym treadmill, and like the grey one in the photos.
- The console faces the runner. The stop button is red, as the text says.
- The belt is one closed loop round both rollers. No faces of two parts in one plane.
- Swatch materials `metal_silver` and `plastic_grey` exist. `moves` is empty.

Verdict: FIX THEN PASS
