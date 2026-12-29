# Review round 1: mirror-wall

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `mirror-wall.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The changes below were tried on a copy outside the repo, with a front picture. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (24 parts, 1,344 triangles, 0.36 MB).

## Problems

- **HIGH: the wood is too high and the mirror too short.**
  - Evidence: where the wall is seen clear of the machines, one photo shows the mirror (with its trim) 1.9 times as high as the wood part below it. In the model it is 1.13 times (1.165 to 1.031). With the top trim at 2.2 m, the wood should end near 0.76 m.
  - Change: `B, M0, M1 = .750, .782, 2.150`. The socket then goes up a little, as in the photo (about 70% of the way up the wood): z .420 to .520, .447 to .547 and .415 to .515.
- **LOW: the lines between the boards are dark, and in the photos they are light.**
  - Evidence: pictures 01 to 04 show dark brown grooves. Both photos that show the boards have thin cream lines.
  - Change: `mat("groove_dark", ...)` from "#2a1a10" to "#d8c9b0", and rename it `groove_light`. Keep the dark colour for `mirror_backing` in a material of its own.
- **LOW: the wood is redder and darker than in the photos.**
  - Evidence: average board colour (114, 49, 9) in picture 04, and (169, 100, 32) in the brightest photo.
  - Change: use "#ffffff" for `wood_orange` and `wood_trim`, and put "#ffffff" first in the swatch `colors`. On the copy this came closer.
- **LOW: every repeat brings a socket.**
  - Evidence: the text says that the section repeats side by side, so a long wall gets a socket every 1.2 m. The photos show one here and there.
  - Change: keep the socket parts under one empty (`socket`), so a room can hide it, or build a second version without it.

## Checked and fine

- 1.20 x 2.70, wall 0.12 thick with its face on y = 0, like the other wall sections. The rail stands out 40 mm.
- Half a groove at each side, and rails and skirting to the full width, so the sections join up. A 2 mm dark joint shows between two mirrors, as between real mirror panels.
- No faces in one plane, and no gaps. The socket is a right UK double socket, 146 x 86 mm.
- Swatch material `wood_orange` exists. `moves` is empty. The text matches the parts.

Verdict: FIX THEN PASS
