# The whole hotel

One page with the whole hotel in it. You see it from outside, open any floor from above, or walk in from the street, take a lift or the stairs, and go into every room.

<img src="pictures/01_outside.jpg" width="700" alt="The hotel from outside">

<img src="pictures/03_street.jpg" width="700" alt="Arriving from the street">

<img src="pictures/04_evening.jpg" width="700" alt="The hotel in the evening, with lit windows">

<img src="pictures/02_floor.jpg" width="700" alt="A bedroom floor with the top off">

- **Floors:** the ground floor (reception, restaurant, kitchen, toilets, laundry, front office), floor 1 (library, event hall with its pantry, meeting room, gym, billiard room, toilets, staff room) and floors 2 to 8 (five bedrooms, an apartment and a linen room on each). Floors 2 to 8 are the same model with their own room numbers. Every room stands where the [blueprint](blueprint/README.md) puts it, and the staff have their own stairs and lift from the ground to floor 8.
- **Outside:** the road with its crossing, the shops across it, the car park, and the streets of houses on every side with hills behind, all from `rooms/street`. In the view from outside, a house that stands in the way sinks into the ground.
- **Evening:** the button with the moon turns the day into evening. Windows, shops and street lamps light up, and the button turns it back to daylight.
- **To look around:** drag, and the view turns to the side you drag. The button with two arrows turns that round, for who prefers to pull the picture. **To walk:** use the round pad on a phone, or W A S D on a computer. You can also tap a place on the floor. **Rooms** lists every room on the floor.
- **Files:** everything the page needs is in `page/`. The ground floor loads first, and the others follow in the background while you look around.

## Open it on your computer

A browser won't load the floors from a double click, so start a small web server in this folder first:

```
python3 -m http.server 8000 --directory page
```

Then open `http://localhost:8000`. To put it on a website, upload the `page` folder as it is.

## How it is made

| Step | Command |
|---|---|
| 1. Export a floor and work out its light (about 20 minutes each) | `python3 walkthrough/tools/export_floor.py ground OUT/ground` (also `middle`, `bedroom`) |
| 2. Export the building and the street | `python3 walkthrough/tools/export_building.py OUT/building` (the street lands in `OUT/building_street`) |
| 3. Pack each one for the page | `node walkthrough/tools/pack.mjs OUT/ground walkthrough/page/data ground` (also `building`, and `OUT/building_street` as `street`) |
| 4. Try the page without a browser | `node walkthrough/tools/test_page.mjs /tmp/try_ 1280x800 "HOTEL.enter(0, 0, -14.5, 0); await wait(1); await shot('front')"` |

- The light is worked out once in Blender and kept as pictures, so a phone doesn't have to do it.
- Packing makes small things lighter: a shape may move by 2 to 6 mm, more for things that stand in many rooms.
- On a slow computer or phone the picture gets a little softer by itself, so that it keeps moving.
- A room is drawn only when you can see into it through an open door.
- Step 3 needs `three` 0.170 and `three-mesh-bvh` 0.9 in a folder of their own: give that folder as the last word of the command.
- To show another hotel, build its floors in `rooms/` from the same plan (`_shared/hotel.py`) and run the four steps again.
