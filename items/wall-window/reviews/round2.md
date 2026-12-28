# Wall section with a window opening: review round 2

Reviewed: no pictures yet, so only the geometry was judged, `scripts/build.py`, `check_item.py`, and `wall-window.glb` measured on its own and together with `window.glb` and `curtains.glb`.

`check_item.py`: PASS (2 parts, 252 triangles, 0.06 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| LOW: older build, bent shading on the sill | No | The GLB is still the 12:51 one. The sill's flat faces are still shaded up to 16.8 degrees off. |
| LOW: sill stops before the back of the wall | No | The sill still ends at y = 0.109, and the wall at 0.200. No note about the window's position. |

## New findings

### HIGH

None.

### MEDIUM

None in this item. The rooms place the window too low and too far forward, so that it cuts through this sill. That is a fix for the room scripts, and it is in the window's review.

### LOW

**L1. Build again.** This clears the bent shading on the sill. Make the 7 pictures and the viewer at the same time.

**L2. Bare wall behind the sill, 91 mm deep and 20 mm lower.** It cannot be seen from inside. Fix: a sill 0.221 deep, centred on y = 0.0895, or a line in `NOTES.md`: window at y = 0.066, z = 0.6205.

**L3. The paint pattern jumps by half a tile at the joint with the other sections.** Evidence: read from the GLB: this wall's edges sit at 0.37 of a tile and those of `wall-plain` at 0.87. The paint is a very soft relief, so it hardly shows. Fix: move this wall's pattern by half a tile (0.20 m) sideways.

## Checked and fine

- 2.40 x 0.20 x 2.70 m, two steps of the wall grid. Room face on y = 0, ends square. The extra thickness is on the outside.
- Opening 1.80 x 1.70 m, from 0.60 m up. On the sill (top 0.6205) the window fits, with 2 mm at each side and 3.5 mm above. Measured at y = 0.066, it touches neither the wall nor the sill.
- The sill stands 21 mm out into the room, and the sheers hang clear of it.

Verdict: PASS
