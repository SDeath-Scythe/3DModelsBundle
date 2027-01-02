# Review round 1: arch-floor-mirror

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file; plus one extra close picture of the foot

## Problems
1. (medium) The mirror floats above the floor: 4.4 mm at the back edge of its foot and about 8 mm at the front edge. Evidence: the dark line under the foot in 03_closeup_foot; the lowest point of the frame is z = .0044. In build.py the height of "lean" is .0006 + .0300 * sin(t), but when the mirror leans back its back edge is the lowest and is already at 0, so nothing has to be added. Change: use .0006 only. The top still touches the wall, because only the height changes.

## Checked and fine
- Top touches the wall at y=0 and the foot stands 24 cm in front, a lean of about 7 degrees, which is safe and normal
- 1 m wide and about 1.89 m high, as described
- Glass and wooden back sit inside the brass edge with no gap
- Arch and rounded lower corners are smooth
- Name, text and swatch are right

Verdict: FIX THEN PASS
