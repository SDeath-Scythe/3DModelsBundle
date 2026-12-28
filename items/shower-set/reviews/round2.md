# Shower set: review round 2

Looked at: no pictures yet, so judged from the numbers only; `scripts/build.py`; `shower-set.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (22 parts, 14,432 triangles, 0.53 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| HIGH hand shower sprays at the wall | Yes | The spray now points along (0, -.82, -.57): out into the room and down. The handle still ends 15 mm inside the head. |
| MEDIUM hose goes through the rail | Yes | The hose passes in front of the rail with 4.2 mm to spare, and 28 mm to the slider. |
| LOW red and blue marks swapped | Yes | Red is on the left, blue on the right. |

## Findings

No HIGH or MEDIUM left.

- **LOW: the hose stops 1.8 mm short of the handle.** Change: in the last hose point `e + dn * .002` becomes `e - dn * .004`.

## Checked and fine

- The hose stays in front of the wall everywhere and touches no other part than its nut and the outlet.

Verdict: PASS
