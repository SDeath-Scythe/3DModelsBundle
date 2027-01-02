# Review round 1: limewash-wall

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file; plus one extra test picture of four sections side by side

## Problems
1. (medium) The same dark patch comes back at the same place in every section, and twice in one section (at about 0.9 m and 3.3 m high). In a row of walls the pattern is easy to see. Evidence: 04_front in 00_all_views shows the two patches one above the other; the test picture of four sections shows a regular grid of them; build.py line 9 lays one 2.4 m picture on a wall 3.9 m high. Change: in _shared/textures/limewash.jpg make the big dark and light patches much weaker (about half the contrast) and spread them evenly, so no single patch stands out. Keep the edges that join. The other limewash walls and the column use the same picture and get better with it.
2. (low) The brush marks look like creases in cloth in some places, because each stroke has a light and a dark edge. Evidence: 03_closeup_foot, right of the middle, and the right edge of 02_closeup_limewash. Change: in the same picture, soften the light-and-dark edges of the strokes and keep only a soft change of tone.

## Checked and fine
- 2.40 m wide, 3.90 m high, 12 cm thick, face on y=0, foot on the floor
- The picture runs on into the next section with no visible joint line
- Color is a warm grey-green as the text says
- Name and text are right

Verdict: FIX THEN PASS
