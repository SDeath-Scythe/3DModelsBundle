# Review round 3: facade-one-window

Looked at: all 7 pictures (together and the close ones enlarged), `scripts/build.py`, the GLB (triangles read, straight lines tried from front to back). Sizes in metres unless marked mm.

## Good

- Surround, hood, sill and vent make this a rich, believable window. The opening is now white from the front.

## Must fix

- **An open slot runs under the whole window.** The sill top is at z .968 and the window frame starts at z .997, so there is a 29 mm gap, 1.3 m wide, and a straight line passes right through the wall. It shows as a line under the frame in 02 and 03, with a brown speck at the right end, and in 07. Change: sill centre at `Z0 + .019` in place of `Z0 - .012`, so its top is at .999 and closes on the frame. Then check that the surround still meets the sill from below.

## Nice to have

- The vent ribs are plain bars on a flat board. Fine from the street.

Verdict: FIX THEN PASS
