# Review round 1: hand-dryer

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `hand-dryer.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. Metres, front is -y.

## Problems

- **MEDIUM: the sensor eye is buried in the case.**
  - Evidence: `eye` ends at y -0.139, but the case there is at about -0.141. It touches nothing and shows in no picture.
  - Change: `-.1390, -.1290, root, black` to `-.1434, -.1290, root, black`.
- **MEDIUM: the air outlet looks plugged.**
  - Evidence: the mouth is a pale steel plate on a black nozzle (picture 02), so there is no opening to see. It is also only 0.6 mm in front, so it can flicker.
  - Change: swap the two colours and lower the mouth. In `outlet`: `-.0170, .0100, root, black, plane="xy"` to `-.0170, .0100, root, steel, plane="xy"`. In `outlet_mouth`: `-.0176, -.0168, root, steel` to `-.0180, -.0168, root, black`. Tried: it reads as a dark slot in a steel nozzle, and the nozzle takes the case colour from the swatch.

## Checked and fine

- 0.270 x 0.310 x 0.146: normal. The case is closed, the light glows, the waves sit on the front face.
- The back is on y = 0 (0.2 mm). Swatch material `steel_brushed` exists. The text matches.

Verdict: FIX THEN PASS
