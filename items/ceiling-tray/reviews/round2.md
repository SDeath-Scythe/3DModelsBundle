# Tray ceiling: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `ceiling-tray.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (54 parts, 8,608 triangles, 0.37 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM cove light does not show in a browser | No | `cove_glow` is there and glows, but it sits on the upright side of the cove, and the lower frame hides that side from almost everywhere. Seen the way the viewer opens, 0 of 6,745 points on the ceiling show it. Standing at eye height under the middle: 0. From 3.4 m away: under 1 percent. The orange in pictures 01 to 03 is still light bouncing off the paint. Round 1 named the wrong face for the glow. |

## Findings

- **MEDIUM: put the glow on the face you can see.** That is the underside of `frame_middle`, just inside the lip; the same bands there cover 5 to 12 percent of the view. Keep `cove_glow` and add eight thin rings that fade towards the middle: `for i in range(8): frame(f"cove_wash_{i+1}", w2 - .040 - .060 * i, d2 - .040 - .060 * i, .0296, H1 - .0012, H1 - .0006, mat(f"light_wash_{i+1}", "#f3f1ec", .9, emit="#ffc27a", estr=.5 * (1 - i / 8) ** 1.5))`, after `frame_middle`. Tested on its own: the rings lie 0.6 mm under the frame and touch nothing. Then look at it in the viewer and adjust the .5.

## Checked and fine

- `cove_glow` keeps 0.6 mm to everything round it, so it does not flicker.
- Outer edge, beams and downlights as before.

Verdict: FIX THEN PASS (one MEDIUM: eight glow rings under `frame_middle`)
