# Review round 1: bus-shelter

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece on the live page. Sizes in metres.

## Good

- 3.6 wide, 2.4 clear height, seat at .48: right. Glass, seat and lit map read well.

## Must fix

- The bus sign is missing. The text at the top of the script promises a round bus sign on the roof edge, and there is none, so from along the road nothing says bus stop. Change: a round sign .45 across, blue with a white bus shape, on both sides, on a short post at the front corner over the panel, facing along the road.
- The lit panel hangs in the air. Its case starts at y -.145 and the post ends at y -.10, and nothing holds it. Change: case from y -1.095 to -.10 (depth .995, centre -.5975) and a leg .06 x .06 from the ground to z .42 at y -1.06.

## Nice to have

- The three map lines cross in a knot. Keep them .04 apart all the way.

Verdict: FIX THEN PASS
