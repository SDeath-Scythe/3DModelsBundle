# wall-hook: review round 1

Verdict: **PASS**. No faults in the hook itself. One clash with `bathrobe` is fixed in the robe, not here.

Looked at: all seven renders, `item.json`, `scripts/build.py`, `check_item.py`, and `wall-hook.glb` measured in Blender, alone and together with `bathrobe.glb` at the same origin. There is no photo, so it is judged against ordinary hotel robe hooks. Sizes are metres with Z up, as in `build.py`.

`check_item.py`: PASS, 5 parts, 6,288 triangles, 0.17 MB. No open edges in the GLB.

## Findings

1. **nice: The lower hook leaves little room for a towel.**
   - Where: There is only 11.4 mm between the top of `arm_low_ball` (z -.0218) and the underside of `arm`. A towel loop goes in, a bunched towel does not.
   - Fix: Lower the last four points of `arm_low` by 8 mm: z -.0360, -.0480, -.0465, -.0370. Only do this if the robe goes down by .050 and not .040 (see the review of `bathrobe`, finding 1), because the lowest point then becomes about -.0536.
2. **nice: Nothing shows how the plate is fixed.**
   - Where: The plate is a plain disc in pictures 01, 02 and 04.
   - Fix: Add a small grub screw hole under the plate rim: a dark cylinder of radius .0014, axis z, at (0, -.0030, Z - .0252).
3. **nice: The docstring is 3 mm off.**
   - Where: The lowest point of the top of the arm is at y -.059 (z .0000). At y -.062 it is z +.0001. Nothing to see, the hanger still rests.
   - Fix: Write 59 mm, or leave it.

## Together with the bathrobe

- The hanger hook rests on the arm: distance 0.01 mm at y -.062, no hanger point inside the arm, and the arm is at most 0.06 mm inside the wire. Good.
- `arm_low` goes 5.7 mm into the robe's `collar` and comes out on its other side, at y -.026 to -.039 and z -.031 to -.046. `arm_low_ball` touches it too. Fix it in `bathrobe`: hang the robe lower on a taller hanger hook. The hook can stay as it is.

## Checked and fine

- Back of `wall_plate` is on y = 0 and nothing goes behind it.
- Plate 51 mm across, 96 mm out from the wall, hooks 76 mm from top to bottom: right for a double robe hook.
- Both arms start inside the plate and both balls sit on their arms. No floating parts, no holes, names match.
