# Review round 1: shower-set

Looked at: Pictures 01, 02; GLB measured.

## Problems

- **HIGH: the hand shower sprays at the wall.** The nozzle side points along (0, .95, -.31), so straight back. Picture 02 shows only the plain chrome back of the head from the front. Change: `h2.rotation_euler = (math.radians(-75), 0, 0)` and location (0, -.008, .172). Tested: spray direction becomes (0, -.82, -.57), out and down, and the handle still ends inside the head shell.
- **MEDIUM: the hose goes through the slide rail.** Around z 1.60 the hose is 9 mm inside the rail (picture 02, below the slider). Change the hose point `(-.012, -.060, 1.58)` to about `(-.030, -.092, 1.50)`, so it passes in front, and check hose against rail for overlap.
- **LOW: red mark is on the right, blue on the left.** Hot is on the left as you face it. Change: swap the two colours.

## Checked and fine

Mixer at 1.05, rail 1.22 to 1.92, all fixed to y = 0, no floating parts. Slider has 0.2 mm play on the rail, so it can move (the hose will not follow).

## Verdict

**FIX THEN PASS**
