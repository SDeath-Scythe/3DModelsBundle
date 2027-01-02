# The whole hotel

One page with the whole hotel in it. You see it from outside, open any floor from above, or walk in from the street, take a lift or the stairs, and go into every room.

<img src="pictures/01_outside.jpg" width="700" alt="The hotel from outside">

<img src="pictures/03_street.jpg" width="700" alt="Arriving from the street">

<img src="pictures/04_evening.jpg" width="700" alt="The hotel in the evening, with lit windows">

<img src="pictures/13_guided_tour.jpg" width="700" alt="The fourteen stops of the guided tour">

<img src="pictures/02_floor.jpg" width="700" alt="A bedroom floor with the top off">

<img src="pictures/12_bar.jpg" width="700" alt="The bar in the reception">

<img src="pictures/08_wedding.jpg" width="700" alt="The event hall set for a wedding">

<img src="pictures/11_roof_floor.jpg" width="700" alt="The roof floor with its top off: hammam, spa, lounge, playroom and the machines">

<img src="pictures/09_hammam.jpg" width="700" alt="The hammam on the roof floor">

<img src="pictures/10_terrace.jpg" width="700" alt="The roof terrace in the evening">

<img src="pictures/06_courtyard.jpg" width="700" alt="The Moroccan courtyard">

<img src="pictures/07_evening_inside.jpg" width="700" alt="The restaurant in the evening">

- **Guided tour:** Start the tour shows the best rooms one after another, each with a short text. You can pause, go back or forward, or stop at any room and walk on from there. The stops are a list at the top of `page/tour.js`: change a line there to change a text or what the camera looks at.
- **Floors:** the ground floor (reception with its bar, restaurant, kitchen, toilets, laundry, front office, and a Moroccan courtyard behind the stairs, open to the sky), floor 1 (library, event hall set for a wedding with its pantry, meeting room, prayer room, gym, billiard room, toilets, staff room), floors 2 to 8 (five bedrooms, one of them for a guest in a wheelchair, an apartment and a linen room on each) and the roof floor (hammam, spa, kids' playroom, a lounge and a terrace over the town, with the hotel's machines outside behind a staff door). Floors 2 to 8 are the same model with their own room numbers. Every room stands where the [blueprint](blueprint/README.md) puts it, and the staff have their own stairs and lift all the way up.
- **People:** a receptionist, a waiter and guests stand or sit on the ground floor and in the playroom. They don't move.
- **For a wheelchair:** a ramp beside the entrance steps, and room 05 on every bedroom floor.
- **Sound:** the button with the loudspeaker turns on the fountain, quiet lobby music and the bell of the lift. It starts off. The files are in `page/sounds`, made by our own code (see `sounds/` in this repo).
- **Outside:** the road with its crossing, the shops across it, the car park, and the streets of houses on every side with hills behind, all from `rooms/street`. You see the town from the windows upstairs too. In the view from outside, a house that stands in the way sinks into the ground.
- **Evening:** the button with the moon turns the day into evening. Windows, shops and street lamps light up. Inside, the ceiling lamps go down, the bedside lamps come on and the televisions show a picture. The button turns it back to daylight.
- **Televisions:** in a room with one, a button turns it on or off, by day too. You can also tap the screen.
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
| 1. Export a floor and work out its light (about 40 minutes each, by day and by evening) | `python3 walkthrough/tools/export_floor.py ground OUT/ground` (also `middle`, `bedroom`, `roof`) |
| 2. Export the building and the street | `python3 walkthrough/tools/export_building.py OUT/building` (the street lands in `OUT/building_street`) |
| 3. Pack each one for the page | `node walkthrough/tools/pack.mjs OUT/ground walkthrough/page/data ground` (also `building`, and `OUT/building_street` as `street`) |
| 4. Try the page without a browser | `node walkthrough/tools/test_page.mjs /tmp/try_ 1280x800 "HOTEL.enter(0, 0, -14.5, 0); await wait(1); await shot('front')"` |

- The light is worked out once in Blender and kept as pictures, so a phone doesn't have to do it.
- Packing makes small things lighter: a shape may move by 2 to 6 mm, more for things that stand in many rooms.
- On a slow computer or phone the picture gets a little softer by itself, so that it keeps moving.
- A room is drawn only when you can see into it through an open door.
- Step 3 needs `three` 0.170 and `three-mesh-bvh` 0.9 in a folder of their own: give that folder as the last word of the command.
- To show another hotel, build its floors in `rooms/` from the same plan (`_shared/hotel.py`) and run the four steps again.
