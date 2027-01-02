# Review round 1: niche-wall

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file, and the code that makes the color buttons work

## Problems
1. (medium) The back of the niche looks like a flat lit plastic sheet, not plaster. It is smooth, has one color and is brightest in the middle, far from the light line, and darker right beside it. Evidence: 02_closeup_niche, 04_front; build.py `plaster_lit`, estr=.30, no picture or bumps. Change: give niche_back the same picture and bumps as the wall, take the glow down to about .10, and make it brightest at the edge beside the light and weaker towards the middle (a picture with a soft bright border will do).
2. (medium) The "Light" color buttons hardly change anything. A button changes only the base color of light_warm, but the line gets its look from its own glow, which stays orange. Evidence: item.json swatch "Light"; _shared/viewer/main.js changes m.color only. Change: let the viewer also set the glow color when a material glows, or take this swatch out. Other lit items use the same kind of swatch.
3. (low) The text says "hidden line of warm light", but the line can be seen in every picture from the front. Evidence: 01, 02, 04_front. Change the text to "A tall recess with a thin line of warm light round its back."
4. (low) The plaster looks olive-brown, not sand. Evidence: 04_front and 03_closeup_ledge; the sand color is multiplied with the grey-green limewash picture. Change: use a warm or neutral grey version of that picture for plaster_rough, so the sand color comes through.

## Checked and fine
- Ledge, back and wall close off the niche, no holes
- The light line stands 2 mm free of the side and the back; it can not be seen
- Niche is 1.16 m wide, 0.48 to 2.6 m high and about 25 cm deep, good for its use
- Ledge front lies 3 mm inside the wall face, nothing sticks out
- Arch is smooth

Verdict: FIX THEN PASS
