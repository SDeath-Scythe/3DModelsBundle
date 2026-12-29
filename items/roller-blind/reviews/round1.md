# roller-blind: review round 1

Verdict: **PASS**. Clean and believable. Only the chain needs work.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `roller-blind.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 13 parts, 23,988 triangles, 0.91 MB.

## Findings

1. **should: The beads on the chain are too far apart.**
   - Where: Picture 02: beads 4.4 mm wide sit every 12.5 mm, so it reads as a string with knots. A real blind chain has a bead about every 6 mm.
   - Fix: Set the spacing to .0060. That adds about 12,000 triangles. To save them, use 6 sides instead of 8.
2. **nice: The chain goes round nothing.**
   - Where: At the top the loop of radius .019 has only the 8 mm pin inside it. You see this from below, because the case is open there.
   - Fix: Add a grey wheel of radius .0165 and width .006 at x .911, on the roller's middle line.
3. **nice: The clip holds only the wall side of the loop.**
   - Where: `chain_clip` covers y -.0267 to 0. The front strand hangs free at y -.065, and the loop ends 7 mm below the clip.
   - Fix: Put a small wheel of radius .0165 in the bottom of the loop, held by a clip that reaches out to y -.050.
4. **nice: The end caps stand 2 mm above the case.**
   - Where: They reach z 2.402 and the case ends at 2.400, so the item cannot sit flush under a ceiling.
   - Fix: Lower the caps' top to H + .0002.

## Checked and fine

- The cloth is 0.7 mm thick, closed, leaves the back of the roll and ends inside the bottom bar. It is 16 mm clear of the case's back.
- The chain is 9 mm away from the cloth. No parts float and no faces flicker. The text is true and plain.
