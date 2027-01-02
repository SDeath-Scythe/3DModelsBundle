# Review round 2: loaded-fries

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json

## Earlier problems
1. The fries seem to swim in soup: fixed. A ring of fries lies low against the wall, and what is below them is dark and reads as shadow (02_closeup_top, 06_top_down).
2. The text speaks of "the pictures": fixed. It now names the fries, both sauces, the herbs and the onions.

## Problems
1. (low) The crisp onions do not look like onions. They are small solid blocks with straight edges in one brick-brown colour, and read as cubes of bacon or bits of brick, while the text says crisp onions. Evidence: 02_closeup_top; build.py, scatter onions (kind chip, .0052). Change: make them thin, curled strips, for example with shaving(): about 45 pieces, 9 by 2.5 mm and .6 mm thick, in a golden brown (#b9772f).

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The onions are thin curled strips. Seen in the new final pictures.

Verdict: PASS
