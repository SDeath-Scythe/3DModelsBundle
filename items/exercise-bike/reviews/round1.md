# Review round 1: exercise-bike

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `exercise-bike.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The changes below were tried on a copy outside the repo: all 38 parts then hold together, the slit is gone and the console faces the rider. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (38 parts, 13,268 triangles, 0.46 MB), with a note about 64 open edges on `post_collar`. It does not look for parts that float.

## Problems

- **HIGH: the console faces away from the rider.**
  - Evidence: the rider sits at y 0.135 and looks towards -y. The screen points to (0, -0.82, 0.57), so the rider sees only its back. Pictures 03, 05 and 07 show this.
  - Change: put `Matrix.Rotation(math.pi, 4, "Z") @` before the 55 degree turn in `C`. The back of the console then sits higher over the post, so change the last section of `front_post` to `fp(-.349, 1.165, .050, .046)`. Turn the views to match, or they will show its back: `hero=(-1, .75, .35)` in `finish` and `"hero": [-1, 0.35, -0.75]` in `item.json`.
- **HIGH: the saddle floats 8 mm over its slide.**
  - Evidence: saddle underside z 0.870 to 0.872, slide top 0.864. The nearest points are 8 mm apart. Picture 05 shows the gap.
  - Change: in `seat_slide` change both .864 to .884.
- **HIGH: the white body floats 10 mm over the base beam.**
  - Evidence: body underside z 0.0885, beam top 0.078. Nothing else joins the base (7 parts) to the bike.
  - Change: in `side` change the first two points to `(-.36, .075), (.20, .075)`.
- **HIGH: there is a dark slit in both sides of the body, in front of the saddle post.**
  - Evidence: picture 02, just above the red stripe. The side faces fold over themselves there: 36 faces (5.6 cm2) look inwards. The outline between (.09, .585) and (.02, .50) points almost straight at the middle that the end cap shrinks to.
  - Change: in `side` change `(.09, .585), (.02, .50), (-.10, .455)` to `(.11, .58), (-.005, .485), (-.10, .46)`.
- **LOW: the ends of the pedal pins lie in the same plane as the pedals.**
  - Evidence: both end at x 0.204, silver on black, 1.3 cm2 on each pedal. This flickers up close.
  - Change: let the pins stand out 2 mm: start x `min(x, x + sx * .10) + sx * .002`.
- **LOW: `console` and `seat_knob` stop 1 mm short of the post and the sleeve.**
  - Evidence: 1.15 mm and 1.0 mm.
  - Change: the console is solved by the longer post above. Start the knob at x .030 instead of .032.
- **LOW: `post_collar` has no inner wall.**
  - Evidence: 64 open edges. The post hides it.
  - Change: close the profile: `[(0, 0), (.050, 0), (.046, .05), (0, .05)]`.

## Checked and fine

- 0.49 x 0.98 x 1.25, saddle 0.95 high, cranks 150 mm. Right for an upright bike and like the white one in the photos.
- `cranks` exists, its pivot is on the axle, and a turn of +360 about x goes the way a rider pedals forwards. The pedals clear the body, the round cover and the floor all the way round. The viewer turns by angle, so a full turn does show.
- Swatch material `body_white` exists. The text matches the model.

Verdict: FIX THEN PASS
