# bathrobe: review round 1

Verdict: **FIX**. The wall hook cuts through the collar, the hidden collar pushes through the front, and a collar end sticks out below the belt.

Looked at: all seven renders, `item.json`, `scripts/build.py`, `check_item.py`, and `bathrobe.glb` measured in Blender, alone and together with `wall-hook.glb` at the same origin. Extra close-ups were rendered from the GLB. There is no photo, so it is judged against ordinary hotel robes. Sizes are metres with Z up, as in `build.py`. Left means -x, as in the part names.

`check_item.py`: PASS, 18 parts, 58,484 triangles, 1.73 MB.

## Findings

1. **must: The lower arm of `wall-hook` goes through the back of the collar.**
   - Where: `arm_low` is 5.7 mm inside `collar` at y -.026 to -.039, z -.031 to -.046, and its ball shows on the inside of the neck. The collar top is at z -.0149, the lower arm reaches down to -.0456.
   - Fix: Hang the robe 40 mm lower on a taller hanger hook. That is also closer to a real hanger: now it is only 56 mm from the top of the wire to the wood, and the loop is 24 mm wide inside.
     - Add `DROP = .040` and take it off every z of the robe and the wood: `ztop` (-.046 becomes -.086), `HEM` (-1.235 becomes -1.275), the six points of the sleeve path, the middle neck point in `joinneck` (-.050 becomes -.090), `zb` (-.540 becomes -.580), the pocket heights and the `hanger` heights.
     - Hanger hook: loop radius .0138 becomes .0205 and its centre z -.0121 becomes -.0188, so the inside of the loop stays on z = 0. Then the straight part: (.0100, -.0625, -.0400), (0, -.0640, -.0480), (0, YC, -.0600), (0, YC, -.0960).
     - The collar top is then at about -.055, 9 mm below the lower arm. Measure again: no overlap of `arm_low` or `arm_low_ball` with any robe part.
2. **must: The under side of the collar pushes through the front of the robe.**
   - Where: Left of the visible collar, from z -.42 down to the belt, x -.060 to -.020. The hidden band stands 1 to 4.4 mm in front of `robe_body` and shows as a pale triangle and a line (pictures 02 and 03).
   - Fix: The band is fully covered from v = .30 down, so end it there: in `collar_side(False)` start at v = .33 and not at `VW + .012`. For v over .20 also bring it closer to its own cloth: .0085 becomes .0045 and the extra `.003 * (i / m)` goes. Its face is then .0138 out, and the front panel over it is .0166 out.
3. **must: The lower end of the collar sticks out below the belt.**
   - Where: `collar` ends at z -.581, the belt ends at z -.5655. A 15 mm stub with a square corner shows left of the knot, and another one right of it (picture 03).
   - Fix: In `collar_side(True)` start at `VW - .014` and not at `VW + .012`. The end is then at about z -.550, behind the belt. The other side is solved by finding 2.
4. **should: The back of the collar is a stiff upright box with a kink at each side.**
   - Where: Picture 07. The band stands 72 mm high at the back of the neck, and all of its turn is squeezed into a few rows beside the neck. That leaves a hard vertical corner, a small open pocket, and a pointed end that sticks out over the shoulder on both sides.
   - Fix: In `joinneck` use 14 steps and not 7, spread the turn with `k * 1.15` and not `k * 1.6`, move the two side points in and down (`x * .90`, `p0.z + .020`), and lean the band over the back: `back = Vector((0, .45, -1))`. Look from behind and from above. Keep every point at y below -.005.
5. **should: The robe does not rest on its hanger.**
   - Where: The top of `hanger` is 16 mm below the top of the shoulder cloth at x .15 and 20 mm below it at x .19.
   - Fix: Raise the wood under the shoulders. Heights before `DROP`: x .090 z -.0840, x .150 z -.0990, x .190 z -.1125. The cloth is too thin there for the wood, so also open the start of the lists. `FRONT`: (0, .0040), (.005, .0095), (.012, .0115), (.030, .0160). `BACK`: (0, .0040), (.005, .0095), (.012, .0110), (.030, .0140). Add .004 to `VV`. Measure again: gap 0 to 3 mm, and no hanger point outside the cloth.
6. **should: The belt tails stand out in front of the robe.**
   - Where: `belt_tail_right` is 15 to 50 mm in front of the cloth and `belt_hem_right` at least 28 mm. Both tails bend outwards on the way down, where weight would pull them straight (picture 05).
   - Fix: New y offsets from `KY` for the five points. Right: +.002, +.004, +.002, 0, -.002. Left: +.002, 0, 0, -.007, -.011. Aim for 3 to 12 mm in front of the cloth.
7. **should: The sleeves look puffed at the shoulder.**
   - Where: Pictures 02, 04 and 07. The head of each sleeve is higher than the shoulder from x .21 outwards and then stays level to about x .25, with a hard crease round it. A robe on a hanger falls in one line.
   - Fix: Lower path points 2 and 3 by 12 mm (z -.192 and -.282 before `DROP`) and make the sleeve head slimmer: in `wx` .046 becomes .040 and .056 becomes .050.
8. **should: The pockets are too wide for the front.**
   - Where: Each is .150 wide at x .126. `pocket_right` starts at x .050, on the open front edge (x about .055). The outer edges reach x .207 to .219, where the front already turns to the side, and there `pocket_left` stands up to 6 mm off the cloth.
   - Fix: Pocket width .150 becomes .130, edge .154 becomes .134, middle .126 becomes .124. For the left pocket use the same rising offset as the cloth and not a fixed `lay`.
9. **should: Texture steps on the sleeves.**
   - Where: Zigzag patches on both shoulders. `loft` puts the texture on from the sides, and the direction jumps from face to face on the round sleeve.
   - Fix: Give the sleeves and cuffs their own UVs: distance round the ring / 3, and distance along the path / 3.
10. **nice: The belt stands off the back.**
    - Where: 2 to 7 mm of air behind `belt` at the back.
    - Fix: Back depth in `bring` .0450 becomes .0405.
11. **nice: The cuffs sink into the skirt.**
    - Where: The inner side of each cuff is at x .212, the skirt is at x .217 to .219 at the same height.
    - Fix: Last two x values of the sleeve path .284 and .286 become .290 and .296.
12. **nice: No belt loops.**
    - Fix: One loop on each side seam at belt height: a strip .012 wide, .055 high and .003 thick, just outside the belt.

## Checked and fine

- The hanger hook rests on the upper arm at the same origin: distance 0.01 mm, no wire point inside the arm. Finding 1 keeps this contact.
- The robe stays in front of the wall: the nearest point is y -.0024, near the hem. Only 27 points are held by the limit, so there is no flat patch to see.
- About 1.19 m from shoulder to hem and 0.70 m across the cuffs: right for one hotel size.
- The front opening, the inside of the neck, the sleeve ends and the hem show no holes. Names match, with left as -x.
