# Review round 1: round-duct
Looked at: all 7 pictures, scripts/build.py, item.json, measured sizes

## Problems
1. (low) The raised joint does not cover the place where two sections meet. It starts 2.5 mm inside the end, so a bare butt line stays visible beside it. Evidence: build.py line 11 (joint centre at -L/2 + .030, width .055), 03_open_end. Change: centre the joint on the end (x = -L/2), so that it also grips the next section's plain end. The model is then 2.7 cm longer on that side, but sections still join every 2.40 m.
2. (low) Text: a duct hangs from straps, not "on" them. Evidence: item.json text. Change: "Hangs from two straps below the bare ceiling. Sections join in one long line."
3. (low) "Thick white air duct" can be read as a thick wall, but the wall is 4 mm. Evidence: build.py line 1. Change: write "wide white air duct".

## Checked and fine
- Section is exactly 2.40 m, open at both ends, and both ends have the same size
- Strap, tab, bolt, rod and ceiling cup all touch; nothing floats
- Ceiling is z=0, duct centre 45 cm below it, 20 cm of air above: fine
- 50 cm across is right for a large room
- Inside is closed and clean, no holes

Verdict: PASS
