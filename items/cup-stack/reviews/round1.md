# Review round 1: cup-stack
Looked at: all 7 pictures, scripts/build.py, item.json, and the stacked cups measured. It has no moves

## Problems
1. (medium) The cups pass through each other. Each cup is only 17.2 mm higher than the one below, and with that step its wall is 1.1 mm inside the wall of the lower cup all the way round, so there is no opening between rim and cup. Evidence: measured on the saved model (every pair in all three towers); 02_closeup_rims; build.py lines 10 to 14. Change: a step of .0270 in place of .0172 and no sideways shift (the two .0006 terms); the walls then stay free by 0.1 mm. The highest tower becomes about 22 cm.
2. (low) The sand cups have a few large brown spots near the foot, at the same place on each cup, and short dark lines on the rims. They look like dirt or chips, not like speckled clay. Evidence: 01_hero_three_quarter, 04_front, 06_top_down; the texture is far too large (build.py line 8, no uv size given). Change: give the cups and saucers uv=.2, or use the plain sand colour without the texture.

## Checked and fine
- Cup size is real: 7.9 cm wide, 7.3 cm high, with a hollow foot; saucers 11.7 cm
- The saucers lie in each other without touching wrongly, and the pile stays on the tray
- Towers and saucers stand on the tray and do not touch each other
- Walnut tray has a good grain and soft edges
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
