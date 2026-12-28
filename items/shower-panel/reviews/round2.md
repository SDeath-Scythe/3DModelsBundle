# Shower panel: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `shower-panel.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (7 parts, 1,000 triangles, 0.04 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM top bar holds nothing | Yes | Both clamps now go up to z 1.897, 3.5 mm into the bar (bar from 1.8935). The bar goes 4.5 mm into the wall channel, which ends at 1.914, just above it. |
| LOW 5.5 mm short of the shower screen | No | The panel is still 0.750 long. |
| LOW glass not in its channels | No | Still 0.5 mm of air at the wall channel and at the bottom channel. |

## Findings

No HIGH or MEDIUM left.

- **LOW: both open points above.** Change, if taken: `W = .755`, and the glass `(W - .0210, G, H - .025)` at `(.0070, 0, .0075 + (H - .025) / 2)`. It then sits 4.5 mm inside both channels. The bathroom must then place the panel at `R.y1 - .3775`.

## Checked and fine

- The glass reads as clear with a light green tint (01, 02, 04).
- No part hangs free.

Verdict: PASS
