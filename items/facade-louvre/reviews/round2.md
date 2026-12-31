# Review round 2: facade-louvre

Looked at: all 7 pictures (together and the close ones enlarged), `scripts/build.py`, the GLB (measured). Sizes in metres unless marked mm.

## Good

- The white upright edges close the saw-tooth ends and make a neat frame from the front. The slanted boards throw a good shadow.

## Must fix

- **Grey and black marks on the outside of both edges** (01, 02 left side, 05). The boards run to x -.600 and .600, and the outer faces of the edges are at the same place, so two faces fight and will flicker. Change: boards from `-W / 2 + .02` to `W / 2 - .02`; the edges are .045 wide and still cover the ends.

## Nice to have

- The top of the brown wall shows as a thin line above the last board (04).

Verdict: FIX THEN PASS
