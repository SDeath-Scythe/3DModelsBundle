# Hotel gym, review round 1

**Looked at:** the five final renders, the viewer pictures (outside and both inside spots), the build and test log, `build.py`, `item.json`, `_shared/assemble.py`, `_shared/viewer/main.js`, the reference photos, and `gym.glb` read back into Blender. Measured: size and place of every item, which items cut into each other, plan gaps, the widest walking route to each machine, the door swing in steps of 10 degrees, faces in one plane, and 90,000 rays. The changes in points 1 to 3 were tried on copies outside the repo: 1 and 2 with the viewer test, 3 with a build without pictures.
**Not covered:** the viewer on a real phone or graphics card.

## Findings

**1. HIGH: from outside the mirror is a dark grey panel.** The first picture of the viewer shows six flat grey plates (90, 92, 93) with their joints, and nothing reflected. The real mirror lies only 0.8 mm in front of the plates, and from that far away the viewer cannot tell which one is in front, so the plates win. At 4 mm the right half was still grey.
*Change (tested):* in `_shared/viewer/main.js`, in the `if (M.mirror)` part, hide the plates and pull the mirror forward:

    // after the line "const ax = d.x < d.z ? ...":
    o.visible = false;                                   // the real mirror takes its place
    // after "r.position.copy(m); ...":
    Object.assign(r.material, { polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 });

The first picture then shows the bench, the ball, the machines and the curtains in the mirror over its whole width.

**2. MEDIUM: the mirror is much too dark from inside.** The reflected right wall is (112, 105, 97) and the real one (173, 166, 157). The door looks almost black. The Reflector's own standard colour makes everything darker by more than half.
*Change (tested):* in the options of `new Reflector(...)`, `clipBias: .001` to `clipBias: .001, color: 0xbcbcbc`. The reflected wall is then (175, 168, 159), the same as the real one.

**3. MEDIUM: all six wall sections still have their socket.** The GLB holds six `socket` parts, and the pictures show one every 1.2 m. `R.leave_out("socket", keep=(1, 4))` finds nothing, because in a room the part is called `mirror-wall_2/socket`, not `socket`.
*Change (tested):* in `leave_out` in `_shared/assemble.py`, `o.name.split(".")[0] == part` to `o.name.split("/")[-1].split(".")[0] == part`. Only the sockets of sections 2 and 5 are then left, as meant.

**4. LOW: two kinds of skirting.** The mirror wall has a white one, 10 cm high, and the other three walls the red marble one. In the photos it is light all round. A white skirting would be an item of its own, so note it.

**5. LOW: seen in the mirror, the floor near the front wall is almost white** (242, 239, 236). It is the glare of the viewer's lamp on the floor. No change needed.

**6. LOW: other differences from the photos, for the notes.** The photos have striped blinds and a narrow window, a picture in beige and brown, and one treadmill of a newer kind. The room uses the curtains, the window and the blue picture from this repo, and the same treadmill twice.

**7. LOW: no NOTES.md yet.**

## Checked and fine

- Log: PASS for the outside view, both inside spots, walking (2.47 m and 2.21 m) and the door.
- The mirror inside shows the right room the right way round: door on the left with its handle on the right, AC, clock, window on the right.
- All machines, the rack, the ball and the planter stand at z 0 to 0.001. No machine cuts into a wall or into another one.
- Gaps: treadmills 31 cm apart and 61 cm from the window wall, cross trainer 36 cm from the treadmill and 51 cm from the bike, bench 53 cm from the ball. Behind the treadmills 2.5 m are free.
- Walking: at least 1.0 m wide to the treadmills, the cross trainer and the bench, 56 cm to the side of the bike and 58 cm to the dumbbells.
- The door swings from 0 to 80 degrees and touches nothing. Its lower edge is 6 mm above the floor.
- Both inside spots are free: 40 cm around the one at the door, 90 cm around the other.
- No ray leaves the room, so there are no gaps between wall sections. The floor shows no line where its sections meet.
- The only faces in one plane are the small teeth of the cornices in two corners. They have the same material, so nothing flickers.
- The machines face the mirror as in the photos, and the wood, the trims and the mirror have the right heights.

Verdict: FIX THEN PASS
