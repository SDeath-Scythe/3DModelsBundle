# Tray ceiling: review round 3

Looked at: `scripts/build.py`; `ceiling-tray.glb` as it is in the folder, and a fresh build of the present script made outside the repo without pictures, both measured on their own. No new pictures yet, so judged from the numbers only. Sizes are in metres unless marked mm.

`check_item.py` on the fresh build: PASS (62 parts, 8,864 triangles, 0.39 MB).

## Round 2 point

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM glow on a face you can see | In the script yes, in the GLB no | Fresh build: eight rings `cove_wash_1` to `_8` at z .1388 to .1394, 0.6 mm under `frame_middle`. They cover 5.8 percent of the ceiling in a view from below at an angle, 7.0 percent from eye height under the middle and 6.1 percent from 3.4 m away. The glow falls evenly from .50 to .02. The GLB in the folder has none of these rings: 0 percent in all three views. |

## Findings

- **HIGH: the GLB in the folder is old.** It is from 13:43, the script from 14:48. It has 53 parts and holds neither the rings nor `cove_glow` from round 1. Change: run the build again, so that the GLB, the .blend and the pictures all come from the present script (62 parts, 8,864 triangles). The script needs no change.

## Checked and fine (fresh build)

- Size as before: 3.600 x 3.600 x .300, lowest face at z 0.
- No two parts cross and none lie on each other. No holes, folds or faces that cut through their own part.

## Still to look at

- How strong the glow looks in the viewer. Numbers cannot show that. If it is too weak or too strong, change only the .5 in the `cove_wash` line.

Verdict: FIX THEN PASS (one HIGH: build again, the GLB is old; no change to the script)
