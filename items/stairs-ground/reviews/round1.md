# Review round 1: stairs-ground

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `stairs-ground.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The grip strip change was built on a copy of `stairs-upper` only; the landing change was not tried. Metres, front is -y.

## Problems

- **LOW: the last step up has no dark grip strips.**
  - Evidence: every step and the landing have two, `top_stone` has none.
  - Change in `_shared/stairs.py`, new line just before `    # railings` (fixes both stairs):
    `    for k in range(2): box(f"top_grip_{k+1}", (XO - XI - .12, .010, .0016), ((XO + XI) / 2, Y0 - .012 - .018 * k, ZT - .0002), root, strip_, bevel=0)`
- **LOW: the landing is a little shallower than the flight is wide.**
  - Evidence: 1.12 against 1.15. The usual rule is at least as deep as the flight.
  - Change, only if the stairwell has 3 cm to spare: `LAND=1.12` to `LAND=1.15`.

## Checked and fine

- 24 rises of 0.175 make 4.20. Going 0.262; twice the rise plus the going is 0.612: comfortable.
- Hand rail 0.89 above the step noses, 0.94 on the landing. Gaps between bars about 0.10. Every rail ends inside a post, so there is no open end; at the turn the rail steps up between the two posts, as real ones do. The end caps that share a plane are hidden inside the posts.
- All parts are joined, the flights, landing and upper edge meet without gaps, and no visible faces flicker. Swatch material `wood_walnut` exists. The text matches.
- For stacking: this one is 0.56 deeper than `stairs-upper` and both are centred on y = 0. To line up the fronts, move one by 0.281 in y.

Verdict: PASS (one optional small addition)
