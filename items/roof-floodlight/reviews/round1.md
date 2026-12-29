# Review round 1: roof-floodlight

Looked at: pictures 02 and 05; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own; the tilt tried from 0 to 60 degrees. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: "Tilt down" never points the lamp down.**
  - Evidence: the glass looks 24 degrees up, and the move turns it 22 degrees, so it ends 2 degrees above level.
  - Change: in `item.json` turn `34` in place of `22`. It then looks 10 degrees down. Clear of the fork up to 36 degrees; at 40 the rim hits it.

## Checked and fine

- 0.40 wide, 0.93 high. Foot, bolts, pole, fork and lamp touch each other.
- The move turns the right way.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
