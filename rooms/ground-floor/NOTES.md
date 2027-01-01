# Hotel ground floor

The whole ground floor in one place. Guests have the front: the sliding entrance, a reception with a lounge and a small bar, the restaurant, the toilets, and the lifts and stairs straight ahead. Staff have the back: a front office behind the desk with work desks, a printer, filing cabinets, a key cabinet and a screen for the cameras, the laundry, a hall with the service lift, their own stairs, and the kitchen behind the restaurant. Behind the guest stairs a studded door leads out to a Moroccan courtyard with a fountain, open to the sky. It is put together only from the pieces in `items/`.

- **Size inside:** 25.1 m wide. The front hall is 7.3 m deep, and everything else stands behind it. The rooms are 2.70 m high, and both stairs climb 4.20 m to the first floor.
- **Files:** `ground-floor.glb`, `ground-floor.html` (viewer), `scripts/build.py`, `renders/`, `ground-floor.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the hall, on the line of the corridors above. Every floor of the hotel uses the same origin, so the floors stack.
- **Courtyard:** 12.6 x 12.6 m between its walls, in the group `courtyard`. `_shared/courtyard.py` puts it together, and `rooms/courtyard` is the same place by itself.
- **Floors:** the first floor is 4.20 m up. `_shared/hotel.py` holds the plan that all floors share, and `_shared/layouts.py` holds the rooms.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`, `courtyard`. A viewer can hide a group to look in.
- **Doors:** the entrance, the lift doors, the doors of the toilets (`bathroom-door_1`, `_3`, `_4`), the office (`_2`, `_5`), the staff hall and stairs (`fire-door_3` to `_5`), the laundry (`swing-door_1`), the kitchen (`swing-door_2`) and `fire_door` open on a tap in the viewer. `staff_entrance` on the left and `supply_door` on the right lead outside, to the steps that stand on the building.
- **Plan:** the rooms follow the [blueprint](../../walkthrough/blueprint/README.md). Staff come in on the left and deliveries on the right, so neither crosses the lobby.

**Guessed:** how the rooms lie beside each other, and everything behind the desk and the restaurant. The photos show the reception, the lounge and the restaurant as separate rooms. The order follows how hotels are usually planned.

**Changed after review:** screens hide the urinals from the hall, staff can get behind the desk, every seat in the lounge and the restaurant can be used, a rug and a table fill the middle, the bar and the desk are dressed, and the wall ends at the glass are closed. Later the floor was set out again after the blueprint, with the staff rooms and the kitchen behind.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
