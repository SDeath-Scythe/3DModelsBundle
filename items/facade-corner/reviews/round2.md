# Review round 2: facade-corner

Looked at: all 7 pictures (together and the close ones enlarged), `scripts/build.py`, `item.json`. Sizes in metres unless marked mm.

## Good

- The side leg is now .38 / .30 long, so the blocks keep clear of the first window. Bevelled edges catch the light, the joints are even, picture 03 shows the piece.
- No holes, no black spots, nothing floats.

## Must fix

- **The viewer still opens on the wrong side** (asked for in the last round). `hero` in `item.json` is x -0.7, but the second leg faces +X, so the turn round the corner is hidden. Change: `"hero": [0.8, 0.25, 1]`.

## Nice to have

- The blocks are all the same white. Two or three whites that differ a little would look more like cut stone.

Verdict: FIX THEN PASS
