# Office chair: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `office-chair.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (39 parts, 15,924 triangles, 0.55 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM backrest not attached, bracket through the seat | Yes | The bracket goes 3.5 mm into the back shell and 10 mm into the seat pan. It stays 9 mm clear of the seat cushion and does not reach the back cushion (2.8 mm). Pictures 05 and 07 show one clean bend. |
| LOW first colour dot | Yes | `item.json` now starts with `#2d4a78`, the same as the script. |

## Findings

No HIGH or MEDIUM left.

## Checked and fine

- Button: the pivot is on the axis of the post (x 0, y 0). Turned in steps to 60 degrees, no turning part touches the base.
- Seat, arms and base as before.

Verdict: PASS
