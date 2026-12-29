# Review round 1: luggage-cart

Looked at: pictures 01 and 02; `scripts/build.py`; `luggage-cart.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (40 parts, 18,160 triangles, 0.61 MB). The open edges it lists are the four post feet; they face outwards and are closed off by the posts.

## Problems

None found.

## Checked and fine

- 1.10 x 0.62 x 1.85, deck 0.24 high, hanging rail at 1.79. Right shape for a hotel bellman cart.
- Hoops, top rail, knobs and post feet meet. The bumper goes all the way round and is the widest part.
- All four 153 mm wheels touch the floor at z 0, each has its own swivel pivot above it, and they clear the deck.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: PASS
