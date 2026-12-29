# Glass entrance: review round 2

Looked at: the low quality test pictures 00 to 07 (doors closed; open doors judged from the GLB); `scripts/build.py`; `entrance-glass.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (38 parts, 3,992 triangles, 0.15 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM button opens only one door | Yes | `item.json` has two buttons: `door_left` +80 and `door_right` -80. |
| MEDIUM open door cuts into the post | Yes | The pivots are now on the outer face of the leaf. Both doors turned at 2, 10, 20, 40, 60 and 80 degrees: no part touches post, transom, threshold or the other door. |
| LOW panes do not reach their frames | Yes | Every pane now sits 2.6 to 4 mm inside its frame on all sides. |

## Findings

No HIGH or MEDIUM left.

## Checked and fine

- Both doors open outwards, away from the room, and stand clear of each other (1.15 between them at 80 degrees).
- Closed, the doors are where they were. Handles and fixings moved with the leaf and are still joined to it.

Verdict: PASS
