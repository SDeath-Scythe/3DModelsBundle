# Dining chair: review round 3

Looked at: `scripts/build.py`; `dining-chair.glb` as it is in the folder, and a fresh build of the present script made outside the repo without pictures, both measured on their own. No new pictures yet, so judged from the numbers only. Sizes are in metres unless marked mm.

`check_item.py` on the fresh build: PASS (10 parts, 14,464 triangles, 0.45 MB).

## Round 2 point

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM open slot between the seat and the back | In the script yes, in the GLB no | Fresh build: no open point between seat and back; the seat goes at least 3.8 mm into the back all along (z .43 to .46), and 20 mm of band is left outside it. The same test on the round 2 script finds the slot, 128 mm wide and 12 mm deep. |

## Findings

- **HIGH: the GLB in the folder is old.** It is from 13:44, the script from 14:48. The old GLB still has the round 1 fault: the rear seat corners stick 45 mm out of the back. Change: run the build again, so that the GLB, the .blend and the pictures all come from the present script (14,464 triangles, not 14,014).
- **MEDIUM: the rear legs no longer meet the seat.** The rear corners of the seat were pulled in after round 1, but the legs stayed where they were. The top of each rear leg is 2.4 mm under the seat at its centre and up to 11 mm at its outer edge; only 13 percent of the top is within 1 mm. The cut top of the leg can be seen from behind. Round 2 wrote that the legs meet the seat; that is true for the front legs only. Change, in the `leg` loop: `p = Vector((sx * (.165 if sy < 0 else .150), sy * (.165 if sy < 0 else .150) - .01, SEAT - .0925))`, `q` as it is. Tested on its own: 0.5 mm at the centre and at most 1.0 mm at the edge, the same as the front legs to the eye.

## Checked and fine (fresh build)

- Size as before: .548 x .588 x .836. All four glides stand on z 0.
- No holes, folds or faces that cut through their own part. Only the seat and the back cross, as they should.

Verdict: FIX THEN PASS (one HIGH: build again, the GLB is old; one MEDIUM: move the tops of the rear legs in to .150)
