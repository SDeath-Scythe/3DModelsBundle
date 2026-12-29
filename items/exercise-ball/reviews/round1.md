# Review round 1: exercise-ball

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `exercise-ball.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (2 parts, 32,592 triangles, 0.76 MB).

## Problems

None.

## Checked and fine

- 0.649 wide and 0.644 high, so "65 cm wide" is right. It sits on a flat spot about 12 cm across, as the text says.
- The rings are even and smooth from every side. The top and the bottom are closed.
- The plug is set into the skin and stands out 2 mm. No faces in one plane.
- The blue matches the ball in the photo. Swatch material `rubber_blue` exists. `moves` is empty.

Verdict: PASS
