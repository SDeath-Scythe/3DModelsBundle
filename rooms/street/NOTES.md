# Street and town around the hotel

The road, pavements and car park in front of the hotel, and the shops, houses, flats, mosque and hills around it, put together only from the pieces in `items/`. It uses 32 kinds of piece, 1,411 in all.

- **Size:** 367.41 m wide and deep with the hills, 27.17 m high; the front street is about 114 m long. 6.2 MB, 770,324 triangles.
- **Files:** `street.glb`, `street.html` (viewer), `scripts/build.py`, `renders/`, `street.json` (every piece used and how many times).
- **Origin:** the same as `hotel-building`, so the two fit together with no moving: the hotel stands at 0, 0 and the street begins where its pavers end.
- **Groups:** `road`, `pavement`, `things`, `neighbours` (right at the hotel's street), `town_road`, `town_pavement`, `town` (the houses further away) and `hills`. Hide `town`, `town_road` and `town_pavement` to get only the front street.
- **To change it:** `row("t f f", start, line, turn)` in the script sets a row of houses along a line, one letter for each house. `house()` puts the concrete under a house and the tank on its roof, and takes the white and the cream house in turn. For another hotel, keep the script and change the lines where the hotel's own ground ends.

**Guessed:** all of it. The town is a plain one made to suit the hotel, and it does not copy a real place.

**Left as it is:** the houses, the bus, the trucks and the hills are background and have no inside, only the shops across the road have a shallow one. Only the front street has kerbs. There are no trees or parked cars, and no people.

**Changed after review:** the first town had houses standing in the side streets and in each other, bare ground beside the hotel, and houses floating above the sand. Every house now stands on concrete, clear of the roads, and a small check of every footprint found no two in one place. The parking places beside the hotel faced the wall and are turned round. The car park has lanes of its own in place of road pieces. A second kind of house stands between the first ones, so a street does not repeat one house. Before that, in the first round, the pavement across the road was joined to the houses and the bus stop was moved away from the door of the flats.

**Checks:** the viewer passes outside, from every spot and walking. Reviews are in `reviews/`.
