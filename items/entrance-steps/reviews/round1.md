# Review round 1: entrance-steps

Looked at: pictures 01 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **HIGH: dark wedges under the treads at both sides.**
  - Evidence: seen in pictures 01 and 03. The body slopes up inside each tread, so body and tread share the same end surface at x -1.20 and 1.20, 96 cm2 on each of three treads, with two different stone patterns that flicker.
  - Change: in `poly` use `i * R - .03 if i else 0` in place of `i * R`, so the body stays flat under each tread.
- **LOW: a 9.5 mm crack between the last tread and the platform.**
  - Evidence: the tread ends at y 0, the platform's front stone is at y 0.0095.
  - Change: let the last tread end at y `.012` in place of `0`.
- **LOW: the text says five steps, the model has four.**
  - Evidence: top tread at z 0.64; the platform at 0.80 is the fifth.
  - Change the text: "Four steps, 2.4 m wide. The platform makes the fifth. Repeat it for wider stairs."

## Checked and fine

- Rise 0.16, tread 0.32 with a 24 mm nose. Comfortable real sizes.
- Grip strips lie 3 mm above the treads. Ends flat, so it repeats sideways.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
