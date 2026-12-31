# Review round 1: kerb

Looked at: `scripts/build.py`, the exported size and the piece on the live page. There were no pictures of the piece alone yet. Sizes in metres.

## Good

- Stones .60 long and .12 high with a rounded edge: right.
- Normals in the exported file are correct.

## Must fix

- A dark line runs along the whole edge of every kerb on the live page. It is `joint_bed`: its front is at y -.146 up to z .109, but the stone is rounded back to y -.142 at z .100 and about -.133 at z .109, so the mortar sticks out through the round edge. Change: top of the bed at z .065, so size (2.4, B - .006, .121), centre z .0045.

## Nice to have

- A lowered kerb (top at .02) for the crossing, with two sloping end stones.

Verdict: FIX THEN PASS
