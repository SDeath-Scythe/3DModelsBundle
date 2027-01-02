# Review round 1: monstera-pot
Looked at: all 7 pictures, scripts/build.py, item.json, every leaf measured against every stem, leaf and the pot, plus an extra close view of the top

## Problems
1. (high) The stems go up past the leaves and bend back down into them from above, like small hooks. At eight of the leaves the hook stands 17 to 25 mm above the leaf. Evidence: 02_closeup_leaves (top leaves), 04_front; build.py line 40 (the last two path points make the curve shoot over). Change: end each stem just below the leaf: bring the last part in along the leaf's own direction and stop at the start of its midrib, from below. Keep every point of the stem lower than the leaf there.
2. (medium) Two upper leaves (the 11th and 12th) have another leaf's stem running straight through them. Evidence: measured; 02_closeup_leaves. Change: turn these two leaves by 15 to 20 degrees or move them outwards until no stem touches them.
3. (medium) The leaves are flat green shapes with no midrib and no side veins, so up close they look like cut paper or plastic. Evidence: 02_closeup_leaves, 03_closeup_pot. Change: add a slim, lighter midrib as a raised line, a shallow fold along it, and a faint lighter vein into each lobe.
4. (low) All leaves are the same green with the same number of equal lobes. Evidence: 06_top_down. Change: use two or three greens (the young top leaves lighter), and let the cuts vary in depth from leaf to leaf.

## Checked and fine
- No leaf cuts through another leaf or through the pot
- Stems start in the soil; soil fills the pot and touches its wall
- Pot is 41 cm wide and 35 cm high, plant is 1.47 m: right for a floor plant
- Pot stands flat on z=0
- Fifteen leaves, as the text says; text is correct

Verdict: FIX THEN PASS
