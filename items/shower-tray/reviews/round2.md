# Shower tray: review round 2

Looked at: no pictures yet, so judged from the numbers only; `scripts/build.py`; `shower-tray.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (4 parts, 2,676 triangles, 0.08 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM back of the drain is under the tray | No | At y .275 the tray is still at z .0348 and the ring top at .0302, the same as in round 1. 108 of 288 points of the ring are under the tray. |

## Findings

- **MEDIUM: the flat round spot is not round.** `rounded_rect` has points only at its four corners, so the "circle" made from it has long straight sides and cuts across the drain. The ring before it (t .2) also lies inside that circle at the back. Change, three steps. (1) In `rr`, add 15 points on each straight side: after every 9th point `p` with next point `q`, add `p.lerp(q, j / 16)` for j 1 to 15. (2) Set `DY = .20`. (3) Replace the `for t` loop and the two lines after it: `C = [Vector((DX, DY, H - .048)) + Vector((p.x - DX, p.y - DY, 0)).normalized() * .062 for p in last]`, then one ring `[q.lerp(p, s) for p, q in zip(last, C)]` for each s in .75, .5, .25, 0, then a last ring `[Vector((DX + .3 * (q.x - DX), DY + .3 * (q.y - DY), H - .048)) for q in C]`. Tested on its own: the tray is flat at z .027 all round out to a radius of .058 (the drain ring is .055), it has no folds, the steepest place is 15 degrees, and it has about 4,200 triangles.

## Checked and fine

- Outer size and flat edge have not changed, so the shower screen still fits.
- The present tray has no holes or folds.

Verdict: FIX THEN PASS (one MEDIUM: the flat spot round the drain)
