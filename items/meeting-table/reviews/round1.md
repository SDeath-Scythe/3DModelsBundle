# Review round 1: meeting-table

Looked at: pictures 01 and 02; `scripts/build.py`; `meeting-table.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (15 parts, 35,612 triangles, 1.13 MB).

## Problems

- **LOW: the first colour dot is not the colour of the model.**
  - Evidence: `item.json` shows `#7a2438`, the script paints `#6b1f2c`.
  - Change: use `#6b1f2c` as the first colour.

## Checked and fine

- Top 1.80 x 0.80 at 0.75. With the skirt 1.85 x 0.82, so allow 1.85 when tables stand end to end.
- Pleats are even, turn the corners well and end 12 mm above the floor. The band covers the joint with the top, and the square corners of the top stay inside the band.
- The staff side is open, with 0.689 clear under the rail. Legs, rails and glides meet.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: PASS
