# Curtains and sheers: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `curtains.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (26 parts, 58,336 triangles, 1.61 MB).

## Findings

### HIGH

None.

### MEDIUM

**M1. The sheers hang on nothing.**
- Evidence: 01 and 03: an open strip between the top of the sheers and the rail. Measured: both sheers end at z = 2.625 and `rail_back` starts at 2.647, so there is a 22 mm gap with no gliders. The grey drapes do have gliders.
- Fix: add gliders for each sheer, as for the drapes: about 12 per side at y = `YS`, 24 mm high, centred at `TOP - .0255`.

**M2. The rail does not reach the ceiling, and it runs into the cornice.**
- Evidence: measured: the brackets end at z = 2.687, 13 mm below the 2.70 ceiling they should hang from. With the `cornice` item on the same wall, `rail_back` and its three brackets are inside `cornice_body`, which comes down to z = 2.56.
- Fix: make the brackets 26 mm high, centred at `TOP + .0265`, so that they end at 2.6995. Then leave the cornice off the window wall and say so in `NOTES.md`. If the cornice must stay, set `TOP` to about 2.54 and use wall brackets.

### LOW

**L1. The tie ropes go into the cloth.**
- Evidence: measured: up to 15.5 mm into `drape_right` and 8 mm into `drape_left`. It is hard to see in 02.
- Fix: make the loop larger, `+ .020` instead of `+ .012` for `rx` and `ry`.

**L2. The hook plates go past the wall section.**
- Evidence: measured: `tie_hook_plate_right` reaches x = 1.203, and the wall section ends at 1.200.
- Fix: move both hooks 10 mm inwards.

**L3. The two sheers only just meet in the middle.**
- Evidence: measured: both end at x = 0.007, with no overlap.
- Fix: let them overlap by about 40 mm.

## What is good

- The drapes are the strong part: even pleats, a natural sweep into the ties, a good flare below.
- The ropes and tassels look right, and the sheers let light through.
- Covers a 2.36 m rail, hems 9 to 15 mm above the floor. Wall side on y = 0, extends to -Y.

Verdict: FIX THEN PASS
