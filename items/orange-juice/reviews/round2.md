# Review round 2: orange-juice

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json, crossings measured on the saved model, the straw move tested at 21 steps, and the faces inside the cut of the slice checked

## Earlier problems
1. The lower third of the juice has another colour: fixed. The juice no longer meets the glass, and it has one colour from top to bottom.
2. The juice looks as if it floats: fixed. The thin foot now reads as a ring of glass.
3. The straw does not lift out: fixed. Its end stops at z .153, 5 mm over the rim, and it touches neither the glass nor the slice on the way.
4. The slice has no cut: partly fixed, see Problems. The cut is there and the rim sits in it.

## Problems
1. (medium) The inside of the cut is black. In the main picture it looks like a small black clip on the slice. Evidence: 01_hero_three_quarter, 02_closeup_slice, 03_closeup_juice and 07_back. Cause: flesh and pith are cut with the same tool, so their walls lie in exactly the same place (x -.0346 and -.0314), and two surfaces in one place shade each other black; in the viewer they can flicker. Change: give the three parts a cut of a different width, so that only the pith shows inside: pith .0036, flesh .0042, peel .0042, all with the middle at x -.0326 in place of -.0330. That also frees the lower inside edge of the cut, where the wall of the glass still goes .4 mm into the slice.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The cut is clean and pale inside, and the glass wall goes through it freely. Seen in the new final pictures.

Verdict: PASS
