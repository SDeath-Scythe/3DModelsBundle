# Shower screen: review round 2

Looked at: no pictures yet, so judged from the numbers only (the shower panel uses the same glass and has pictures); `scripts/build.py`; `shower-screen.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (18 parts, 3,360 triangles, 0.13 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM door hangs on nothing | Yes | The rollers now sit on top of the rail (centre on the rail, groove 0.2 mm above it), with an axle to plates that reach 61 mm down over the glass. |
| MEDIUM glass looks frosted | Yes | Strength .16 is now .09 with a darker green tint. On the shower panel the same glass reads as clear. |

## Findings

No HIGH or MEDIUM left.

- **LOW: the roller edges cut 1.2 mm into the rail.** The groove is narrower than the rail. Hidden from most sides. Change in `roller_*`: radius .0240 becomes .0228 and .0245 becomes .0232. Tested: the roller then rests on the rail without cutting it.
- **LOW:** `glass_edge` is still defined and never used.

## Checked and fine

- The door slid in steps by the .56 in `item.json`: it moves left, touches nothing but the rail, stays 15 mm in front of the fixed pane and clear of the left post.
- Posts end at 1.924, rollers at 1.939.

Verdict: PASS
