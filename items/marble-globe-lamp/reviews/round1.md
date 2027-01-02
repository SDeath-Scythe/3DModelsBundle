# Review round 1: marble-globe-lamp
Looked at: all 7 pictures, scripts/build.py, item.json, measured sizes

## Problems
1. (medium) The marble has a visible seam down the front, just left of the middle. Every vein stops dead along a straight vertical line. Evidence: 02_closeup_lamp (enlarged); build.py line 14 (the texture is put on from separate sides, not wrapped round). Change: wrap the texture once round the cylinder, with the seam at the back (grain_round does this).
2. (low) The colour dots for the globe hardly do anything. They change only the surface colour, and the globe's own light is stronger. Evidence: item.json, second swatch; globe_lit has its own light at strength 1.3. Change: remove the "Globe" swatch.
3. (low) The globe looks like plain cream plastic more than a lamp that is on. Evidence: 01, 02, 03 (its lower half turns beige-grey). Change: raise its light from 1.3 to about 2.

## Checked and fine
- Globe sits in the marble with no gap, and no glass comes through the stone
- Cord, grip and ceiling cup all touch; ceiling is z=0
- 17 cm globe and 15 cm stone are good sizes; 1.50 m drop is fine
- Vein size suits the small cylinder
- Text in item.json is correct

Verdict: FIX THEN PASS
