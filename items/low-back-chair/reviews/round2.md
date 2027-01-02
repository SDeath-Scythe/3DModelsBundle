# Review round 2: low-back-chair

Looked at: all seven pictures (01 to 07); joints also measured in the model.

## Earlier problems
- back legs end in bare stumps outside the board: partly fixed. They now overlap the board by about 2.5 cm, but the flat-cut tops still stick out behind it (02, 03, 07).
- grain changes at a hard line: fixed. It follows the bend from arm to arm (02).

## Problems
1. (low) The flat tops of the back legs stand out behind the board, with a light cut face on the right one (02, 07). Change: line `leg(f"leg_back_{n}", ...)`: floor (s * .261, .300, 0), top (s * .162, .171, .5900), top thickness .0095 instead of .0125; the tops then end inside the lower edge of the board.
2. (low) The front leg tops stick out 6 mm on the inner side of the arms, with a dark slit under the arm (02). Change: same line, `leg_front`: top (s * .268, -.180, .6880).

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The leg tops no longer show behind the board or inside the arms. Seen in the new final pictures.

Verdict: PASS
