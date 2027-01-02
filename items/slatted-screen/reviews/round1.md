# Review round 1: slatted-screen
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra straight front view

## Problems
1. (low) All eight boards are the same board. Every one has the same piece of the wood picture, so the dark patches stand under each other in columns and the dark line is at the same height on each. Evidence: 04_front, 07_back; board_1 to board_4 have identical uv (u .31 to .43, v -.71 to 1.13). Change: after making each board, shift its uv by a different amount (for example u + .137 * i and v + .61 * i), and turn every third one round.

## Checked and fine
- 1.88 m wide over the feet, 1.11 m high, posts 7 cm, boards 11 cm: real sizes
- Boards, rails, side strips and posts touch; no gap shows at the ends
- Foot plates with four bolts each; bolts sit on the plate and clear of the post
- Foot plates (15 cm) fit on the 40 cm cap of white-parapet
- Same look from the front and the back
- Text in item.json and the line in pieces.py are correct; no moves

Verdict: FIX THEN PASS
