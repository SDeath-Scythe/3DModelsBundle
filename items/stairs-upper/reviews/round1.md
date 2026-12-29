# Review round 1: stairs-upper

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `stairs-upper.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. Metres, front is -y.

## Problems

- **LOW: the last step up has no dark grip strips.**
  - Evidence: every step and the landing have two, `top_stone` has none.
  - Change in `_shared/stairs.py`, new line just before `    # railings` (fixes both stairs):
    `    for k in range(2): box(f"top_grip_{k+1}", (XO - XI - .12, .010, .0016), ((XO + XI) / 2, Y0 - .012 - .018 * k, ZT - .0002), root, strip_, bevel=0)`

## Checked and fine

- 18 rises of 0.1778 make 3.20. Going 0.280; twice the rise plus the going is 0.636: fine.
- Hand rail 0.89 above the step noses, 0.94 on the landing. Gaps between bars about 0.10. Every rail ends inside a post, so there is no open end; at the turn the rail steps up between the two posts, as real ones do. The end caps that share a plane are hidden inside the posts.
- All parts are joined, the flights, landing and upper edge meet without gaps, and no visible faces flicker. Swatch material `wood_walnut` exists. The text matches.
- On the highest floor nothing carries on, so the left side at the top would be an open drop there. `top_rail=True` in `_shared/stairs.py` covers that; use it when the hotel is put together.

Verdict: PASS (one optional small addition)
