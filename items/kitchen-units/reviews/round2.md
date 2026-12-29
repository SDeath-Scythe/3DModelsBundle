# Kitchen units: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `kitchen-units.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (119 parts, 11,748 triangles, 0.49 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| HIGH gap round the sink floor | Yes | The floor plate is now .424 x .304 and joins the bowl all round. 7,000 straight lines from above over the whole sink all end on bowl or floor (02). |
| MEDIUM bowl not visible from outside | Yes | The bowl is a closed shape with an inside and an outside (no open edges). Lines from the front and from below meet its outside. |
| LOW hood chimney too short | Yes | It ends at z 2.69. |
| LOW two doors cut into their neighbours | No | No button opens them. `door_base_2` and `door_base_4` still go up to 7 mm into the drawer fronts, `door_wall_2` and `door_wall_4` still touch the hood. |

## Findings

No HIGH or MEDIUM left.

- **LOW: thin dark slot between worktop and sink.** The bowl ends at z .860 and the worktop starts at .864, so from standing height you look through a 4 mm slot into the cupboard, best seen at the back edge. Not named in round 1. Change: first ring `ring(SW_ + .020, SD + .020, .004, TOP - .0365)`, second to last ring height `TOP - .0475`, last ring `ring(SW_ + .021, SD + .021, .004, TOP - .0380)`. The rim then goes 10 mm under the worktop. Tested on its own: closed shape, 0.5 mm under the stone, no line gets through.
- **LOW: the door pivots**, as in the table.

## Checked and fine

- Buttons: `drawer_2` slides .38 to the front, `door_wall_1` and `door_base_1` turn -100 to the front. None of them touches anything on the way.

Verdict: PASS
