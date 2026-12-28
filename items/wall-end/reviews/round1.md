# Review round 1: wall-end

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own; also the corridor pictures. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (7 parts, 564 triangles, 0.43 MB).

## Problems

- **LOW: the skirting runs into the side skirtings in both corners.** It is the full 1.80 wide and 14.3 mm deep. The side walls' skirtings (14 mm deep) also run right into the corner, and all tops are at 0.100. That leaves a 14 x 14 mm patch in each corner where two marble pictures lie on the same plane and can flicker.
  Change: make the skirting box `W - .0284` wide, so it ends against the face of the side skirtings.
- **LOW: the quick pictures are older than the model.** Pictures 01 and 02 show no skirting; the GLB has one.
  Change: nothing in the script, just check picture 01 of the final set.

## Checked and fine

1.80 wide, 2.78 high: 8 mm above the underside of the raised corridor ceiling (2.772), so the end is closed. The mirror is 0.90 x 1.90 with its lower edge at 0.25, a normal full length mirror. The frame is 30 mm deep and stands 0.5 mm off the wall, the glass sits 13 mm behind the frame front and is held 5 mm inside it on every side. No faces of different colours closer than 0.3 mm.

Verdict: PASS
