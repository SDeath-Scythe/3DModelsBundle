FIX

Overall: good size and slope (1.97 m high, 13.6 degrees from upright), level treads 0.281 m apart, and the hooks fit the bookcase rail (rail radius 11 mm, hook 12.8 mm inside, same height 1.868). Hung on the bookcase (worked out from the numbers, not rendered together) it clears the closed doors and the shelves. The wheels are the wrong way round.

## Must
1. The wheels can't roll along the bookcase. Their axles lie along x, the same direction as the rail, so they only roll towards and away from the shelves, while the hooks slide sideways. The text says the ladder slides along the rail.
   Fix: turn both wheels 90 degrees, axle along y. Tyre, hub and axle `axis="y"` (tyre y -0.009 to 0.009 around the wheel centre at y -0.504, z 0.045). Fork upright in world space, not tilted with the ladder: two plates 0.032 x 0.003 x 0.075 at y -0.504 +-0.0156, z 0.0245 to 0.0995, with a brass block 0.026 x 0.032 x 0.026 above the tyre at y -0.504, z 0.0955 to 0.1215. Start the stiles at local z 0.050 in place of 0.030, so the block ends inside the stile and the tyre (top at z 0.0895) stays clear. Width grows to about 0.50 m, which still fits the 1.20 m rail.

## Should
1. The hook doesn't look joined to its plate. The strip has a hard kink and comes out through the plate just under its top edge.
   Fix: one straight strip from inside the plate to the top of the ring: points (y -0.030, z 1.883) and (y -0.015, z 1.883), then the ring from 0 to 170 degrees in 15 degree steps.

## Could
1. No screws in the plates: two brass heads of radius 0.004 per hook plate, 0.060 apart.
2. `wheel_left_fork_inner` is the outer plate on the left side (x -0.223). Swap the names there.
3. The lower tread is 0.34 m up, the others 0.28 m apart. Lowering it by 0.03 m would be kinder, not needed.
