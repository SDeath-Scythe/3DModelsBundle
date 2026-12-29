# Buffet counter: review round 2

Looked at: the low quality test pictures 00 to 07 (lids closed; open lids judged from the GLB); `scripts/build.py`; `buffet-counter.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (43 parts, 30,648 triangles, 1.03 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM open dish shows a flat plate | Yes | The pan is now 45 mm deep inside: rim at z 1.050, floor at 1.005, facing up. An empty pan, which is fine. |
| LOW handles do not touch the lids | Yes | Each handle goes 1.1 mm into its lid. |
| LOW two counters side by side overlap | No | The cloth is still 2.412 wide. The restaurant sets the counters 2.404 apart, so the cloths go 8 mm into each other at the floor. |

## Findings

No HIGH or MEDIUM left.

- **LOW: the overlap above.** Easiest in the restaurant: x -1.4075 and 1.0075, which is 2.415 apart.

## Checked and fine

- Lid buttons: all three turned to -100 on x in steps, front edge up, touching nothing. Open they reach y .387, 12 mm past the top.

Verdict: PASS
