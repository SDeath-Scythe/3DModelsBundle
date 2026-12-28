# Reading lamp: review round 3

Reviewed: the new pictures 00 to 07, `scripts/build.py`, `item.json`, `check_item.py`, and `reading-lamp.glb` measured on its own, with the head turned in steps of 5 degrees. Judged without the reference photos.

`check_item.py`: PASS (10 parts, 4,372 triangles, 0.16 MB).

## Round 2 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM which lamp is right | Not answered | Still a white spotlight, and there is no `NOTES.md` that says why. |
| LOW wall plate looks dented | Yes | The flat front now has flat normals (0 degrees off out to 39 mm). The soft darker area left in 03 is light and shadow. |
| LOW facets on collar and switch ring | Yes | 48 segments on both, round in 03. |
| LOW viewer text promises more than it shows | Yes | The text says "on a curved arm", and a "Turn the head" button turns `lamp_head` by 35 degrees. |

## Findings

- **MEDIUM: the choice of lamp is still not written down.** The model needs no change for this if the photos show a white spotlight. Change: add `items/reading-lamp/NOTES.md` with one line, for example "The photos show a white metal spotlight on a short arm, so that is what we built", or, if they do not show the lamp clearly, "The lamp type is a guess". If the photos show a chrome lamp with a fabric shade, change the head and plate as round 1 describes.

## Checked and fine

- The pivot is in the centre of the ball (y = -0.066, z = 0.058). Turned up to 60 degrees either way, the head stays 39 mm or more from the wall plate and 16 mm or more from the wall.
- Plate, collar, arm, ball and head all join, and nothing pokes through.
- The viewer file holds this same GLB and has the button.

Verdict: FIX THEN PASS (only the line in `NOTES.md`, no new build needed)
