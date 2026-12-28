# Review round 1: wall-clock

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (9 parts, 3,604 triangles, 0.16 MB).

## Problems

- **LOW: the hands do not quite agree.** The second hand is at 30 seconds, but the minute hand is at 50 degrees (8 min 20 s).
  Change: minute hand 51 degrees, hour hand 304.25.

## Checked and fine

0.30 across, 41 mm deep, back on the wall line. All three hands have their pivot in the middle of the dial and point to 12 when their turn is 0. Each was turned a full circle in 3 degree steps: no hand touches the marks, the glass or the case. The hands are 0.6 mm apart, the marks stand 0.7 mm in front of the dial. 60 marks with 12 longer ones, easy to read from the entrance. For a web page: clockwise is a minus turn on the three.js Z axis.

Verdict: PASS
