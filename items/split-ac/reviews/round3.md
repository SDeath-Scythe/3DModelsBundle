# Split air conditioner: review round 3

Reviewed: the new pictures 00 to 07, `scripts/build.py`, `check_item.py`, and `split-ac.glb` measured on its own. Heights are Z above the item's origin.

`check_item.py`: PASS (10 parts, 2,132 triangles, 0.10 MB).

## Round 2 points

| Point | Fixed? | Evidence |
|---|---|---|
| M1 dark body shows through the white panel | Yes | The black line is gone in 01 to 04. The front of `shell_back` is now 11 to 12 mm behind the front of `front_panel` from z = 0.106 to 0.240, 14 mm at z = 0.248 where the line was, and more on the curve. On top it is 12 mm lower. The panel is 3.5 mm thick, so the two no longer come near each other. |
| L1 unit hangs in the cornice | Yes | The room scripts now hang it at 2.18 m. Its top is at 2.477, 83 mm under the cornice (2.56). The room files built so far are older and still have the old unit at 2.28, so `apartment`, `double-room`, `twin-room` and `meeting-room` need to be built again. |

## Findings

No new HIGH or MEDIUM.

- **LOW: a black slot along the back of the top.** 06 and 07: the white top ends 4 mm before the wall, and the dark body is now 12 mm lower there. It cannot be seen at the height it hangs. Change, if wanted: start `outer` at `(-.0005, H)`.
- **LOW: the hanging height is not written down.** Change: put "hangs at 2.18 m" in `NOTES.md`.

## Checked and fine

- Both flaps, the fins, the seam and the display are where they were, and no part touches the panel except the seam line that sits on it. The closed flaps do not cut into the body or the end caps.
- 0.90 x 0.216 x 0.297 m, back on y = 0.
- The viewer file holds this same GLB.

Verdict: PASS
