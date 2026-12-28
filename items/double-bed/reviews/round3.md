# Double bed: review round 3

Reviewed: pictures 01 to 07 at full size, enlarged crops of the corners, and `double-bed.glb` measured on its own in Blender.
Heights are Z above the floor, in metres. The foot end is at -Y. "Outside" means outside the green base (x = +-0.893, y = -0.990).
`check_item.py` was not run again.

## Round 2 points

| Point | Fixed? | Evidence |
|---|---|---|
| M5 foot corners stick out, crumpled | Yes | 01, 04, 06: each corner is now two soft vertical folds with a level hem, no flap. Reach is 0.087 (left) and 0.081 (right), was 0.13 and 0.17. That is 1 to 2 cm over the 7 cm suggested, and looks natural. |
| M5 cloth crosses itself | **Mostly** | 110 crossing triangle pairs, was 229 (41 left, 69 right). They sit in the crease between the two folds, about z = 0.33 to 0.44. See N4. |
| N1 left pillow gap | **No** | 1 mm at the outer end, 7 to 8.5 mm over the inner half (was 8 to 10). 03 still shows a thin dark line. The right pillow is within about 6 mm. |
| N2 `NOTES.md` wrong | **No** | Not changed since the rebuild. See below. |
| N3 pillow backs lumpy (optional) | No | 07: still dented. A headboard hides them. |

## Measured

| What | Value |
|---|---|
| Overall | x -0.980 to 0.961, y -1.071 to 1.000, z 0 to 1.130 (1.94 x 2.07 x 1.13 m) |
| Duvet outside the base, straight sides | up to 0.057 |
| Duvet outside the base, straight foot | up to 0.057 |
| Duvet outside the base, foot corners | left 0.087, right 0.081 |
| Hem height | 0.333 to 0.346; covers the base top (0.370) by 24 to 37 mm |
| Triangles, file | 136,592; 3,234,168 bytes |
| Holes, flipped faces | none in any part; every part is closed |
| Duvet against mattress, base, pillows, cushions | no crossing |
| Runner against duvet | lies about 2 mm above it, no crossing |
| Viewer | `double-bed.html` contains exactly the current GLB |

## Still to fix

### LOW

**N2. `NOTES.md` does not match the model.** Four lines are wrong:
- The duvet reach: it says 0.12 m at the foot corner. It is 0.09 m at the corners and 0.06 m along the sides and foot.
- The `duvet` row says it was made with a cloth simulation. It is now a shaped surface.
- The checks line says 116,928 triangles and 2.80 MB. It is 136,592 triangles and 3.23 MB (3.08 MiB).
- It says all review points are fixed. Update it after this round.

**N4. A thin crossing is left in the crease of each foot corner.**
- Evidence: 05, a small ragged dark notch in the crease at the left of the picture (about x = 137, y = 465), and a tiny nick in the hem beside the fold (about x = 183, y = 518). It is easy to miss in 01 and 04, but someone who zooms in on the viewer can find it.
- Likely cause: the crease is sharper than the 16 mm cloth can turn, so the thickened outer faces meet.
- Fix: round the valley between the folds (in `fold`, use a power of 1 or more in place of .8, or a shallower wave), or make the cloth thinner there. Then check for zero crossings.

### Optional

- **N1:** turn the left pillow by under 1 degree, or let its edge press in a little.
- **N3:** smooth the pillow backs.
- **N5 (new, LOW):** a few low points of the bow (28 of 2,192) go into the duvet, by 9.5 mm at most. They are under the bow and do not show in 02, 04 or 05.

## Result

Nothing HIGH or MEDIUM is left. The bed looks right in every picture, and the duvet corners now read as real cloth.
Fix N2 and N4 before release. Both are small, and N4 needs new pictures of the corners only to confirm it.

Verdict: FIX THEN PASS
