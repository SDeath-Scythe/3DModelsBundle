# Review round 2: microphone-stand

Looked at: all pictures in renders/, scripts/build.py, item.json, the line in restaurant/pieces.py; the arm at 0, -7, -14, -21 and -28 degrees and both cables tested against all parts on the saved model

## Earlier problems
1. Head like a light bulb: fixed. It is a round dark ball with crossed steel wires and a ring, and reads as a microphone at once.
2. Lower half knobbly like bamboo: fixed. The cable makes about four long turns.
3. Cable cuts the arm and a gap opens at the joint: fixed. At all five angles the two cable ends stay together on the joint's axis and nothing else touches.
4. Hard corners in the cable behind the microphone: not fixed, see Problems.

## Problems
1. (low) The cable behind the microphone still has two hard corners, like bent wire. Evidence: 02_closeup_microphone; measured: two bends of about 100 and 130 degrees, each made in only two steps (49 + 49 and 59 + 70 degrees). Change: start the turns on the arm about 3 cm further from the plug, put two more points in a wide bend between them (radius about 15 mm), and use 8 steps in smooth_path for this part.
2. (low) The cable goes through the heavy foot. It sinks into the top about 8 cm from the middle and comes out from under the edge. Evidence: 07_back, 06_top_down; measured: at 11.3 cm from the middle the cable is at 20 mm height, the foot's top there at 27 mm. Change: keep the cable on top and let it drop outside the edge: replace the point (.060, .145, .010) by points in the same direction at 6, 10, 13.8 and 15.8 cm from the middle with heights 36, 32, 29 and 12 mm, then go on along the floor.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The cable bends softly behind the microphone, and it lies on top of the foot until it drops over the edge. Seen in the new final pictures.

Verdict: PASS
