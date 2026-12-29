# Review round 1: bar-counter

Looked at: pictures 01 and 02; `scripts/build.py`; `bar-counter.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (33 parts, 5,096 triangles, 0.52 MB).

## Problems

- **MEDIUM: no room for knees or feet, although it is used with stools.**
  - Evidence: the top sticks out only 0.10 past the front panels, and the clear space between foot rail and panels is 51 mm (rail back at y -0.261, panels at y -0.210). A shoe does not fit and a seated guest cannot get close. Usual is 0.20 or more for the top and about 0.10 clear behind the rail.
  - Change: set `FY = -D / 2 + .20` and `RY = FY - .120`, and take another 0.10 off the depths of `plinth`, `side_*`, `shelf_*` and `divider_*` (for example `D - .138` becomes `D - .238`; the plinth centre moves from y .05 to y .10). The staff shelves are then still 0.36 deep.
- **LOW: the stone top hangs 2 mm above the body.**
  - Evidence: sides and front core stop at z 1.038, the top starts at z 1.040. A straight line at z 1.039 passes right through the counter from front to back, so a thin line of light can show.
  - Change: use `H - .1204` instead of `H - .122` for the heights of `front_core` and the sides, and set their centres to match, so the gap is 0.4 mm.

## Checked and fine

- 2.44 x 0.62 x 1.08, normal bar height. Panel seams line up, wood grain differs from panel to panel.
- Foot rail, brackets, plates and end caps are connected.
- Shelves, dividers and sides meet within 1 mm.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
