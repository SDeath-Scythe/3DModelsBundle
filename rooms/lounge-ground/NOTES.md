# Restaurant ground floor

The whole ground floor of the restaurant: a terrace on the street, a lounge with the order counter, a hall with one long table, a courtyard with a tree, a fountain and a small stage, the stairs, the kitchen and the toilets.

- **Size:** 16.80 m wide and 22.92 m deep with the terrace. The lounge and the hall are 3.90 m high, the kitchen and the toilets 2.70 m. The courtyard is open to the sky, with walls of 4.61 m.
- **Files:** `lounge-ground.glb`, `lounge-ground.html` (viewer), `scripts/build.py`, `renders/`, `lounge-ground.json` (every piece used and how many times).
- **Origin:** on the floor, in the middle of the glass front. The terrace lies in front of it and the rooms behind it. All floors of the restaurant use the same origin, so they stack: a floor is 4.20 m high.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **Doors:** `entrance`, the three glass walls (`folding-glass_1` to `_3`), the arched doors to the courtyard (`arched-door-wall_1`) and the hall (`_2`), `kitchen_door`, `wash_door`, `wc1_door`, `wc2_door` and `supply_door` open on a tap in the viewer.
- **Plan:** every wall and table stands where the [blueprint](../../restaurant/README.md) says. `_shared/lounge.py` puts the rooms together for all floors.

**Guessed:** the kitchen, the toilets and the way the stairs turn. The photos show the terrace, the lounge, the hall and the courtyard.
