# Review round 1: concrete-floor
Looked at: all 7 pictures, scripts/build.py, item.json, the floor texture on its own and laid out 2 by 2

## Problems
1. (medium) The cracks are too regular once sections are joined. Both run front to back, about half a section apart (at 28% and 79% of the width), so a whole floor shows evenly spaced, parallel cracks every 2.1 m. Evidence: 06_top_down, and the texture laid out 2 by 2. Change: in the texture, keep one long crack that runs on into the next section. Turn the other into a short branch that leaves the first one at an angle and dies out inside the section.
2. (medium) The crack is a smooth, rounded squiggle, like a drawn line. Real cracks in concrete are jagged, with short straight runs, sharp kinks and a changing width. Evidence: 02_closeup_crack. Change: draw it with straight pieces of 3 to 15 cm joined at sharp angles, let its width change along the way, and add one or two thin side cracks.
3. (medium) The crack is not a hairline and looks blurred up close. The texture is 1024 pixels over 4.2 m, so one pixel is 4 mm and the crack is about 7 mm wide. Evidence: 02_closeup_crack; build.py line 11 (one texture over the whole section). Change: make the floor texture 2048 pixels and the crack 1 to 1.5 pixels wide (2 to 3 mm).
4. (low) Between the clouds the surface is completely plain up close, with none of the fine sand specks that polished concrete shows. Evidence: 02_closeup_crack. Change: add faint, small light and dark specks to the same texture.

## Checked and fine
- Top is at z=0 and the slab is 6 cm thick below it
- 4.20 m square; clouds and cracks meet at the edges with no visible step
- The cracks also show on the edge of the slab, in the right place
- Dull shine and grey tone suit the style
- Text in item.json matches the model

Verdict: FIX THEN PASS
