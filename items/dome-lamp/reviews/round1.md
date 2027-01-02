# Review round 1: dome-lamp
Looked at: all 7 pictures, scripts/build.py, item.json, the material list in the GLB, plus extra views of the top and the bulb

## Problems
1. (medium) The "Light" colour choice never appears. item.json names the material light_warm, but the model has no such material; the bulb is called globe_lit. Evidence: item.json, second swatch; build.py line 19. Change: remove the "Light" swatch. Only changing the name would not help, because the bulb's own light hides the surface colour.
2. (medium) The dome is not smooth. Its outline is made of straight pieces with visible corners, most of all near the top. Evidence: 02_closeup_top; build.py line 12 (only 11 steps from top to rim). Change: use 28 or more steps for U, closer together near the top, for both the outer and the inner face.
3. (medium) The bulb has corners like a cut stone. Evidence: 03_from_below; build.py line 19. Change: draw it as a smooth curve with 12 or more steps.
4. (low) The bulb hangs on a plain black tube, 16 cm long and 3.6 cm thick, which looks like a stick. Evidence: 03_from_below; build.py line 18. Change: use a 6 cm holder under the top, and bring the bulb up to it.
5. (low) "A little lower on one side" is too weak: the rim drops 11 cm over 52 cm. Evidence: build.py lines 1 and 11; 04_front. Change: write "Its rim is clearly lower on one side", or lower .055 in line 11 to about .035.

## Checked and fine
- Shade has real thickness and a rounded rim, with no holes
- Neck, cord and ceiling cup are in line over the top of the shade and touch
- Bulb stays inside the shade
- 52 cm is right for a wide lamp over a table
- Ceiling is z=0

Verdict: FIX THEN PASS
