# Review round 2: floor-wood

The rebuilt `floor-wood.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (33 parts, 396 triangles, 0.29 MB).

## Round 1 problems

- Underlay in one plane with the plank ends, left and right: **fixed**. It is 1 mm shorter on each side, and picture 03 has no black band any more.
- Straight line every 2.4 m: **fixed**. At all 24 plank corners along the edge the tone and the grain now match the next section. The room pictures show no line.

## New

- Nothing that shows. At the front and back edges the underlay ends 0.6 mm behind the planks. That is on purpose, because it closes the joint between two sections.

Verdict: PASS
