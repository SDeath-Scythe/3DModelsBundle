# Review round 1: sheer-curtain
Looked at: all 7 pictures, scripts/build.py, item.json, measured gaps between runners and cloth

## Problems
1. (medium) Most runners do not hold the cloth. They stand in a straight row with even spacing, but the folds are uneven, so some hang up to 2.5 cm behind the cloth and others stand in front of it. Evidence: 02_closeup_rail (the 4th to 6th runner from the left show in front); measured gaps of 0 to 26 mm; build.py line 24. Change: put one runner at each fold's back point (the values in at[], where the cloth is at y = .012), and let it overlap the top 5 mm of the cloth.
2. (medium) It does not look sheer. In every picture the cloth is solid cream; nothing behind it shows, and no light comes through. Evidence: 01, 04_front, 07_back; build.py line 9 (alpha .84). Change: lower alpha to about .55 to .60, and take one picture with a light behind it.
3. (medium) Height and text do not agree with the rooms. The text says that the rail is on the ceiling, but its top is at 3.34 m and the ceilings are at 3.90 m, so it would hang free, 56 cm below. Evidence: build.py lines 1 and 8. Change: set Z to 3.90 if it goes on the ceiling. If it belongs on the wall above a window, keep 3.34, add small wall brackets behind the rail and change line 1 to "from a slim white rail above the window".
4. (low) The folds are very stiff. They run straight from top to bottom and end in a dead level hem, so from the side they look like flat slats. Evidence: 01, 03_closeup_hem. Change: make the folds softer below the top third (wider, a little more sideways drift and a few that merge), and let the hem rise and fall by 5 to 10 mm.

## Checked and fine
- The hem stops 1.5 cm above the floor: right
- Folds have different widths and depths and stay clear of each other
- Rail is straight and as wide as the curtain (2.40 m)
- Cloth colour suits the style

Verdict: FIX THEN PASS
