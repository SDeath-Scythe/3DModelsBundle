# Review round 1: entrance-glass

Looked at: pictures 01 and 02; `scripts/build.py`; `entrance-glass.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (38 parts, 3,992 triangles, 0.15 MB).

## Problems

- **MEDIUM: the "Open the doors" button opens only one door.**
  - Evidence: `item.json` names only `door_left`. `door_right` stays shut, while label and text speak of both doors.
  - Change: use two buttons: "Open the left door" with `door_left`, `[0, 80, 0]`, and "Open the right door" with `door_right`, `[0, -80, 0]`. One button cannot do both, because the two doors turn opposite ways.
- **MEDIUM: an open door cuts into the post beside it.**
  - Evidence: the pivot is in the middle of the 45 mm thick leaf. Turned in steps, the hinge stile goes 1.3 mm into the post at 20 degrees, 8.3 mm at 40 and 17.5 mm at 80, over the full height. Both doors do it.
  - Change: put the pivot on the outer face of the leaf, `empty(f"door_{s}", root, (sx * DW, y + .0225, 0))`, and take .0225 off the y of every part that hangs on it (leaf parts, glass, handles, fixings). The closed door stays where it is and the open one swings clear.
- **LOW: the fixed panes and the door panes do not reach their frames.**
  - Evidence: a 1 mm slit is left at the edges of the side and top panes, and 0.5 to 1 mm round the door glass.
  - Change: make each pane 10 mm wider and higher, so its edge sits 4 to 5 mm inside the frame.

## Checked and fine

- 2.40 x 2.70, frame 0.10 deep, fits the wall grid. Each door is 0.80 x 2.14, clear opening 1.60.
- Turning by +80 on the left and -80 on the right opens the doors outwards, away from the room, which is right for an entrance.
- Handles 0.75 to 1.65 high on both sides, joined to the stiles. Flat threshold of 8 mm.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
