# Review round 1: kitchen-units

Looked at: pictures 01 and 02; `scripts/build.py`; `kitchen-units.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (119 parts, 11,260 triangles, 0.47 MB).

## Problems

- **HIGH: the sink has a 10 mm open gap all round its floor.**
  - Evidence: the bowl walls end at x +-0.210 and y +-0.150 from the middle of the sink, the floor plate is only +-0.200 by +-0.140 with square corners. Straight lines from above at 0.205 from the middle meet neither bowl nor floor and go into the cupboard. Picture 02 shows it as a black line round the sink floor.
  - Change: make the floor a rounded plate that is a little larger than the opening: `prism("sink_floor", rounded_rect(.424, .304, .052, 8), TOP - .2071, TOP - .2051, root, steel, plane="xy", loc=(SX, -.31, 0))`.
- **MEDIUM: the sink bowl cannot be seen from the outside.**
  - Evidence: the bowl is a single skin that faces inwards (72 open edges, not double sided). A browser does not draw it from below or behind, and the button "Open the sink cupboard" shows exactly that side: the drain and floor hang there with no bowl.
  - Change: use all eight rings that are already in the script (remove `[:4]`) with `closed=True`, so the bowl has an inside and an outside.
- **LOW: the hood chimney stops 0.25 under the ceiling.**
  - Evidence: it ends at z 2.45, rooms are 2.70 high.
  - Change: end it at 2.69 (`WZ1 + .54`), or put a top cap on it that looks finished.
- **LOW: two doors cut into their neighbours when opened.**
  - Evidence: no button opens them now, but `door_base_2` and `door_base_4` go up to 7 mm into the drawer fronts, and `door_wall_2` and `door_wall_4` touch the hood. `door_base_1` swings 18 mm past the end of the run, which matters next to a side wall.
  - Change: put each door pivot on the front face of the door (18.5 mm further forward) and move the door parts back by the same amount.

## Checked and fine

- 2.40 x 0.63 x 2.45, worktop 0.90 high and 0.60 deep, 0.55 free under the wall units, hood 0.70 above the hob. All normal sizes.
- Buttons: right way. The drawer slides 0.38 forwards (+z in the viewer) and stays 0.06 inside. The wall cupboard and the sink cupboard have their hinge on the left and -100 on y swings them to the front. None of the three touches anything on the way.
- Tap reaches over the bowl. Handles, lines, carcasses and worktop meet.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
