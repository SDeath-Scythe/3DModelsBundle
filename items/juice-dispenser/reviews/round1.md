# juice-dispenser: review round 1

Verdict: **FIX**. The taps drip in front of the drip tray, and they hide the name signs.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **must: The taps miss the drip grid.** The spouts are at y -.163. The grid ends at y -.1515 and the pan at -.153, so juice lands on the steel rim, 7 mm from the front edge (picture 05).
   - Fix: make the base 40 mm deeper, .376 / .380 / .380 / .374 with `loc=(0, -.020, 0)`, so it runs from y -.210 to .170. Move `drip_pan` and `drip_grid` from y -.098 to -.142. Move the feet to `y * .150 - .020`. Tested in a copy: the grid runs from -.1955 to -.0885, under both spouts.
2. **must: The signs cannot be read.** ORANGE and HIBISCUS are right behind the tap spouts, and letters are covered from the front and in pictures 01 to 04.
   - Fix: put them on the tank fronts, above the levers: sign .088 x .0012 x .022 at (X, -.1057, .3950), letters at y -.1066. Tested in a copy: both read from every front view.
3. **should: The opened lever cuts into the tap.** At the end of the move the arm goes 1.6 mm into the top of `tap_orange_body`.
   - Fix: raise the start of the arm from .002 to .0038 above the pivot, and add a small black ball of radius .005 at the pivot so it does not float (not tested).
4. **could: The juice is pale in the renders.** Hibiscus comes out dusty pink; the viewer shows the right red. Fix: lower `glass_clear` from alpha .10 to .05.
5. **could: Pale triangles on the clear walls.** They show in the viewer, mostly with the lids up. `flat_faces` did not cure it. Not traced: it may be shadows falling on the glass, or the order in which clear faces are drawn.

## Checked and fine

- 480 mm wide, 579 mm high, tanks about 14 litres, 19 cm of room for a glass under the taps.
- The lids lift straight up and touch nothing. The lever tips toward the guest, which is right.
- No flicker, and the text is not mirrored.
