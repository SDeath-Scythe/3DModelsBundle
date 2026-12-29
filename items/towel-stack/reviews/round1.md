# Review round 1: towel-stack

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `towel-stack.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes); the script was newer than its draft, so a fresh build was measured and pictured too. No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **MED: the ends of the rolls are flat discs, not rolled cloth.**
  - Evidence: picture 03 shows a smooth disc with a small hole. The end cap is one face pulled to the middle, which covers the spiral.
  - Change: close each end along the strip itself, 3 mm rounded (new `cloth()` in the patch, used for rolled and folded towels). In `rolled`, `h = e * .47` to `e * .45` so the turns show.
- **MED: the sides of the folded towels are crumpled where the caps cross themselves.**
  - Evidence: picture 02: sharp ridges run together in the middle of each side, and the layers are hidden.
  - Change: the same `cloth()`. Each fold then shows as a soft layer.
- **LOW: the woven band floats at its ends and sticks out of the towel.**
  - Evidence: the towel thins over its last 25 mm but the band does not, so a slit opens under it; it also ends 0.8 mm outside the cloth.
  - Change: thin the towel over the last 6 mm only (`xs` in the patch), and end the band 7 mm in from each side. Raise it from .0008 to .0011 so it does not flicker.

## Checked and fine

- Folded towels 0.40 x 0.30, six cm each, rolls 0.30 long and about 7 cm thick. Right sizes.
- Everything touches and nothing goes below the floor. Swatch material `fabric_towel` exists.
- 0.63 MB and 17,664 triangles after the change (0.79 MB and 24,404 before).

Verdict: FIX THEN PASS
