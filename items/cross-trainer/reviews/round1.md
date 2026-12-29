# Review round 1: cross-trainer

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `cross-trainer.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The changes below were tried on a copy outside the repo: the arms then run straight over the tracks and all 69 parts hold together. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (69 parts, 20,968 triangles, 0.64 MB).

## Problems

- **HIGH: the pedal arms run outwards at an angle and miss their rollers.**
  - Evidence: the middle of each arm goes from x 0.154 at the crank to x 0.192 at the back, but the roller and the track are at x 0.155. In picture 02 the arm ends beside its roller, the outer fork plate is inside the arm and the inner one stands free. In picture 06 the foot plates sit 27 mm off the tracks. The cause: `e = (roll - pin)` measures from the pin at x 0.118, while the arm starts at x 0.155.
  - Change: `e = (roll - V(x, pin.y, pin.z)).normalized()`.
- **LOW: the foot plates hover 1 mm over the arms.**
  - Evidence: `foot_plate_*` and `pedal_arm_*` are 0.98 mm apart.
  - Change: in `m` change `n * .062` to `n * .060`.
- **LOW: the inner ends of the crank pins lie in the same plane as the cranks.**
  - Evidence: both at x 0.104, 3 cm2 each. Both are silver, so it hardly shows.
  - Change: start the pins at `sx * .106` and end them at `sx * .158`.

## Checked and fine

- 0.61 x 1.60 x 1.69. The size, the bent handles, the black wheel cover and the long pedals match the photos.
- The console and the fixed handle face the person on the pedals. The rods meet their joints, and the handles meet the pin.
- No inward faces on the wheel cover.
- Swatch material `metal_silver` exists. `moves` is empty. The text matches: two handles and big foot plates.

Verdict: FIX THEN PASS
