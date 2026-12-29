# Dining chair: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `dining-chair.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (10 parts, 14,014 triangles, 0.44 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| HIGH seat corners stick out of the back | Yes | No point of the seat is outside the band any more; at least 19 mm of the band is left outside it. Pictures 05 and 07 are clean. |
| MEDIUM hard corners in the top line | Yes | The top now falls in a soft curve: z .836 at 60 degrees, .808 at 40, .720 at 20, .635 at 0 (02, 04). |
| LOW not centred on its origin | No | y still runs from -.270 to .318. Fine if `NOTES.md` says so. |

## Findings

- **MEDIUM: new open slot between the seat and the back.** Picture 06 shows the floor through it, behind the middle of the seat. It is about 105 mm wide and up to 12 mm deep: the seat ends at y .212, the inside of the back is at y .223 to .224. The cause is in `rr()`: `rounded_rect` has no points along its straight rear side, so pulling in the two corners pulls the whole rear side forward with them. Change: add points along that side before they are pulled in. Take the list first, `Q = rounded_rect(W - .04 - 2 * g, D - .06 - 2 * g, max(.012, r - g), 10)`, then `x0, y0 = Q[10]` and `Q[11:11] = [(x0 * (1 - j / 8), y0) for j in range(1, 16)]`, and loop over `Q`. Tested on its own: the slot is gone, the seat is still a closed shape, and there is still 19 mm of band outside the seat.

## Checked and fine

- Legs meet the seat (0.5 mm) and stand on their glides.

Verdict: FIX THEN PASS (one MEDIUM: the slot behind the seat, 15 extra points in `rr()`)
