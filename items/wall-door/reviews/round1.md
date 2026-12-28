# Review round 1: wall-door

Looked at: No pictures yet; judged from the script and the GLB.

## Problems

- **MEDIUM: the opening only suits room-door, nothing takes bathroom-door.** The bathroom door frame is .820 wide: in this .976 opening it leaves 78 mm each side, and its trim ends at .454 while the opening edge is at .488, so a 34 mm slot stays open on both sides. Change: keep this item, and build a second section from the same script with `DOOR_W = .826`, `DOOR_H = 2.094` (for example wall-door-bathroom).

## Checked and fine

1.80 x .12 x 2.70, opening .976 x 2.094, face on y = 0. Room-door fits with 3 mm play and its trim covers the gap. Ends are square and flush.

## Verdict

**FIX THEN PASS**
