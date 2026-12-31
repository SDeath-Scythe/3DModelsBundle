# Review round 1: facade-fin

Looked at: all 7 pictures, `scripts/build.py`, `check_item.py` (PASS, 13 parts, 236 triangles), the piece in the building GLB (measured, plus close pictures of my own) and in the page pictures. HIGH = must fix, MEDIUM = should fix, LOW = nice to have. Sizes in metres.

## Problems

- **HIGH: the ends collide with the bands.** The row of fins runs from z 11.40 to 24.20, and the bands fill 11.25 to 11.55 and 24.05 to 24.35. The fin stands out .40 and the band .20, so the sawn-off ends hang in front of the band, halfway up it (page pictures `e_topR.jpg` and `e_sideR.jpg`).
  Change on the building: start at 11.55 and end at 24.05, which is four sections with z scale .9766. Then the fin stands on one band and stops under the next.
- **MEDIUM: too deep.** At .40 deep and 2.54 apart, the fins hide half of every window from a slanting view, and the side reads as brown boards instead of thin lines (`e_left.jpg`).
  Change: .24 deep: `[(-.022, -.06), (-.026, -.21), (-.010, -.24), (.010, -.24), (.026, -.21), (.022, -.06)]`.
- **MEDIUM: it does not read as bronze.** In all pictures it is flat orange, like a varnished plank. One smooth face with no edge light. On the page it is matt pink-brown.
  Change: darker, browner metal (about #7d5b38, roughness .42), a 3 mm bevel on the long edges, and a shallow groove (.02 wide, .006 deep) along each side.
- **MEDIUM: 03_from_below is an empty grey picture.** The camera is under the studio floor.
- **LOW: uneven brackets.** At .30, 1.60 and 2.90 they are 1.30 apart, but .60 apart across a floor joint. On the building this gives pairs of black dots. Change: two brackets at .80 and 2.40, which stay 1.60 apart all the way up.
- **LOW: the bolts are hidden** behind the blade in every view but the top one. Fine to leave out.

## Checked and fine

Arms go 7 mm into the blade and through the plate. Sections stack without a gap.

The square patches of different brown on the page come from the page, not from this item. See `rooms/hotel-building/reviews/round-outside-walls.md`.

Verdict: FIX THEN PASS
