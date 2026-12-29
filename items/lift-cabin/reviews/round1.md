# Review round 1: lift-cabin

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `lift-cabin.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes); two extra pictures of the inside with the front hidden, because the standard views show little of it. No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **LOW: the round plates of the back hand rail sit half on nothing.**
  - Evidence: the rail is at z 0.895 and its plates reach 0.873 to 0.917. The wood panel ends at 0.890 and the mirror, which is 6 mm further back, starts at 0.9025.
  - Change: raise the panel top to 0.935: `panel_back` height .74 to .785 and centre `.150 + .3925`; `mirror_back` height 1.215 to 1.170 and centre `.9475 + .585`.
- **LOW: the ten floor buttons are blank.**
  - Evidence: no part or picture on `button_1` to `button_10`, while the text promises floor buttons.
  - Change: add the numbers 1 to 10 in the same bars as the display, 0.8 mm proud of the button (loop `button_number_*` in the patch).
- **LOW: the speaker slots can flicker.**
  - Evidence: their faces are 0.4 mm in front of the button panel.
  - Change: `(.0006, .070, .003), (px - .0061,` to `(.0010, .070, .003), (px - .0063,`. The gap is then 0.8 mm.

## Checked and fine

- Inside 1.6 x 1.4 x 2.3, a common 10 to 13 person size. Opening 0.900 x 2.050, the same as `lift-doors`; nothing sticks out in front of y 0.002.
- `front` and `top` exist, and `cutaway` points the right way: front at the viewer, top up.
- Hand rail top at 0.912, buttons from 0.84 to 1.48, on the right by the door. The 3 and the arrow read the right way round.
- All parts are joined. Swatch material `wood_walnut` exists. 0.88 MB, 7,924 triangles, textures at most 1024.

Verdict: FIX THEN PASS
