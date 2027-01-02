# Review round 1: ribbed-glass
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model

## Problems
1. (medium) The top of the glass cannot be seen. In the main picture the glass seems to end where the ribs end, and the lip is lost against the floor. The foot has no outline either. Evidence: 01_hero, 06_top_down, 07_back; build.py line 12 uses the clear glass for all of it. Change: give the lip (z above .0900) and the foot (z under .0025) the darker "glass_edge" used in glass() of _shared/dishes.py.
2. (medium) The ribs look like grey stripes painted on a smooth glass. Every groove is one flat grey band with hard sides and a square end. Evidence: 02_closeup_ribs, 03_closeup_foot; build.py line 12, glass_groove with alpha .30 over more than a fifth of the surface. Change: make the grey band much thinner and lighter (alpha .14, and < .15 in place of < .36). Let the shape show the ribs instead: a rounder rib, with power 1 in place of .8, and 12 steps per rib in place of 8. End the band at z .066, where the groove starts to run out.

## Checked and fine
- 7.3 cm wide and 9.2 cm high: right for a short water glass
- 24 ribs, as written in build.py; the lip above them is smooth, as the text says
- The water stays inside the glass (.35 mm from the wall) and has a clean surface
- The thick foot is there
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
