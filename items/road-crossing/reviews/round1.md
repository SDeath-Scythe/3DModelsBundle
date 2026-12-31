# Review round 1: road-crossing

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece on the live page. Sizes in metres.

## Good

- Seven bars of .5 with .5 between, 3.2 long: right size. The wear looks real.

## Must fix

- The stop lines are in the wrong lanes. The script says traffic keeps to the right, but a car that comes from +x and drives to -x has its right hand at +y, and the line at x 2.2 to 2.6 lies at y below 0. As built, both lines are where cars leave the crossing. The crossing signs in the street do stand for right-hand traffic, so the two disagree. Change: `(2.2 < x < 2.6 and .06 < y < E - .06) or (-2.6 < x < -2.2 and -E + .06 < y < -.06)`.

## Nice to have

- Seen from the kerb there is nothing for wheelchairs or prams: see dropped kerb in the street review.

Verdict: FIX THEN PASS
