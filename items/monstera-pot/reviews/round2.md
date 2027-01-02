# Review round 2: monstera-pot

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; every leaf tested against every stem, leaf, the pot and the soil; two extra close pictures of the top

## Earlier problems
1. Stems bend over the leaves: fixed. Every stem comes from below and ends at the foot of its midrib; the highest one reaches 2.5 mm above its leaf, hidden under the thick start of the midrib.
2. Stems run through two leaves: fixed. No stem runs through a leaf any more. The stem of the top leaf only grazes the edge of one leaf below it, by about 1 mm (accepted). No leaf touches another leaf, the pot or the soil.
3. No midrib or veins: fixed. Each leaf has a light raised midrib and a vein into the lobes (02_closeup_leaves).
4. All leaves alike: partly fixed, accepted. The lobes now differ in width and the leaves in size and tilt; the green is still one color.

## Problems
None.

Verdict: PASS
