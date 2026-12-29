# hairdryer: review round 1

Verdict: **FIX**. The dryer floats above its fork, and the nozzle does not touch the dryer.

Looked at: all seven renders, `item.json`, `scripts/build.py`, `check_item.py`, and `hairdryer.glb` measured in Blender, with extra close-ups rendered from it. There is no photo, so it is judged against ordinary hotel wall dryers. Sizes are metres with Z up, as in `build.py`.

`check_item.py`: PASS, 20 parts, 20,534 triangles, 0.82 MB. The open edges of `dryer_intake_grid` close in the GLB, and those of `dryer_trim` are hidden behind the end of the barrel.

## Findings

1. **must: The dryer floats above the fork.**
   - Where: The top of `fork` is at z .0230 and the lowest point of `dryer_barrel` at z .0258, so there are 2.8 mm of air. The handle does not touch the fork either (2.1 mm). Nothing holds the dryer, and the gap shows from the side and from below.
   - Fix: `ZB = R + .0040` becomes `ZB = R + .0012`. The widest radius over the fork is R + .0012, so the barrel then rests on it. Measure again: gap 0 to 0.2 mm.
2. **should: The nozzle does not touch the dryer.**
   - Where: `dryer_nozzle` starts with radius .0206 inside an opening of radius .0215. That leaves 0.9 mm of air all round, and 2.6 mm to the trim ring. It shows as a dark ring behind the nozzle in picture 03.
   - Fix: `r0 = R - .0140` becomes `r0 = R - .0130`, so the neck is .0216 and sits 0.1 mm in the barrel. Move the shoulder rings of the nozzle from x .0866 to x .0842, so that they meet the trim, which ends at x .0840. Move the ring before them from .0860 to .0838.
3. **nice: There is a star shaped hole in the middle of the air intake.**
   - Where: Picture 02 and a close-up from the back. The six bars cross in the middle and leave a small dark star.
   - Fix: Add a round hub to `dryer_intake_grid`: radius .0034, x -.0708 to -.0736.
4. **nice: The wall unit has no screws.**
   - Where: The comment in `build.py` says "two screws' covers", but there are none.
   - Fix: Add two caps of radius .0035 and .0008 high on the front at (0, -.0395, +.060) and (0, -.0395, -.025), or correct the comment.
5. **nice: The light is hard to see.**
   - Where: `light` has a radius of 2.8 mm and stands out 0.7 mm at most.
   - Fix: Put a grey ring of radius .0042 round it.

## Checked and fine

- `wall_plate` has its back on y = 0. The cord stays 12 mm away from the wall.
- Wall unit 104 x 176 x 40 mm, dryer 191 mm long with nozzle and 72 mm thick, handle about 100 mm below the fork: all right.
- The handle fits between the arms of the fork, which are 35.6 mm apart, and can be lifted out upwards and to the front.
- The coiled cord goes from the handle to the unit with no break, does not cross itself where it hangs, and ends in both sleeves.
- The nozzle is open, with the grid behind it, and shows no back-faces. Names match.
