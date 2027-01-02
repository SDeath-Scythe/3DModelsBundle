# Review round 1: bulb-vase
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model

## Problems
1. (high) The stems come through the wall of the neck. More than ten of them start on the outside of the vase, 2 to 3 cm under the lip, all round. Evidence: 03_closeup_neck, 01_hero; build.py lines 25 and 26, measured: stems cross the wall from z .141 to the lip, and reach 23.6 mm from the middle at the lip, where the opening is 16 mm. Change: start every stem on the other side of the neck from where it leans: (-.008 * cos t, -.008 * sin t, .130) for the white ones and -.006 for the red ones. The stems then cross in the neck and leave through the opening (at most 14 mm from the middle at the lip). Measure again: there must be no crossing.
2. (low) The blossom looks like white pointed leaves, like a small maple, not like dried flowers. Evidence: 02_closeup_blossom; build.py line 23, flat petals up to 15 mm long and a quarter as wide. Change: shorter and rounder petals (6 to 10 mm long, about half as wide, with six corners in place of four), and a small ball of 2 mm in the middle of each flower.

## Checked and fine
- Vase 17.5 cm wide and 16.7 cm high, 45 cm with the flowers: right for the middle of a long table
- The vase is smooth and matt, and stands flat
- White with a few wine-red sprigs, as in the title and the swatches
- Side twigs are joined to their stems
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
