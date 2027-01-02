# Review round 2: niche-wall

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; one extra picture of the niche from the front; the viewer code for the color buttons

## Earlier problems
1. Back like a lit plastic sheet: fixed. The back now has a plaster picture and bumps, is brightest beside the light line and gets darker to the middle (02_closeup_niche, 04_front).
2. "Light" buttons hardly change anything: partly fixed. The viewer now changes the glow of the line too, but not the glow on the back of the niche, see Problems.
3. "Hidden" line in the text: fixed.
4. Olive-brown plaster: fixed well enough. The wall now reads as warm sand or ochre (accepted).

## Problems
1. (low) The third "Light" button gives a pale blue line, but the glow on the back beside it stays orange, so light and glow do not match. Evidence: item.json colors the material light_warm only; the orange glow is baked into niche_glow.jpg on plaster_lit, which no button touches. Change: take "#9fd0ff" out of the "Light" colors in item.json. The two warm colors go well with the glow.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The pale blue light is gone from the colour buttons, and the back of the niche is a little softer. Seen in the new final pictures.

Verdict: PASS
