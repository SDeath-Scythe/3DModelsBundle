# Review round 1: dumbbell-rack

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `dumbbell-rack.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The move was stepped through in 40 steps to look for parts that go through each other. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (80 parts, 15,088 triangles, 0.59 MB).

## Problems

- **LOW: "Lift one out" pulls the handle through the lip of its hooks.**
  - Evidence: `dumbbell_front_5` slides up 0.10 and forward 0.30 in a straight line. From 2% to 13% of the way its handle cuts through both side plates, because the lip is 14 mm higher than the middle of the handle.
  - Change: in `item.json` use the top one, which has free space above it: `"node": "dumbbell_front_6", "slide": [0, 0.13, 0.02]`. Those 40 steps touch nothing.
- **LOW: the dumbbells hover 2 mm over their hooks.**
  - Evidence: the handle is thinner at the plates (radius 12.9 mm) than in the middle (14.2 mm), and the hooks fit the middle. The gap is 2.02 mm for all twelve.
  - Change: pass `z - .002` instead of `z` in both `bell(...)` calls.
- **LOW: the rack colour also changes the round plates on the dumbbells.**
  - Evidence: `*_disc_*` uses `steel_dark`, the material of the "Rack" swatch, so a blue rack gets blue dumbbell ends.
  - Change: give the discs a material of their own: `mat("disc_grey", "#4a4d52", .42, metal=.6)`.

## Checked and fine

- 0.42 x 0.44 x 1.13, with twelve dumbbells from 233 to 302 mm long. Real sizes for light to middle hex dumbbells.
- Six pairs, heavy at the bottom, as the text says. The tower, the hooks and the top plate match the photo.
- The heads clear each other, the bolts, the side plates and the base. No faces in one plane.
- The node in `moves` and the swatch material exist, and it moves up and towards the viewer as meant.

Verdict: PASS (three small changes suggested)
