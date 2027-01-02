# The whole restaurant

One page with the whole restaurant in it. You see it from outside, open any floor from above, or walk in from the street, sit on the terrace, go through the lounge to the courtyard, and take the stairs up to the roof.

<img src="pictures/01_outside.jpg" width="700" alt="The restaurant from outside">

<img src="pictures/02_street.jpg" width="700" alt="Arriving from the street">

<img src="pictures/03_evening.jpg" width="700" alt="The restaurant in the evening">

<img src="pictures/04_lounge.jpg" width="700" alt="The lounge with the glowing niches">

<img src="pictures/05_courtyard.jpg" width="700" alt="The courtyard with its tree and stage">

<img src="pictures/06_hall.jpg" width="700" alt="The hall with the long table">

<img src="pictures/07_upper_floor.jpg" width="700" alt="The upper lounge behind its wide window">

<img src="pictures/08_roof.jpg" width="700" alt="The roof terrace in the evening">

<img src="pictures/09_floor_from_above.jpg" width="700" alt="The ground floor with its top off">

- **Guided tour:** Start the tour shows the best places one after another, each with a short text. You can pause, go back or forward, or stop anywhere and walk on from there. The stops are a list at the top of `page/tour.js`: change a line there to change a text or what the camera looks at.
- **Floors:** the ground floor (terrace, lounge with the counter, hall with one long table, courtyard, kitchen and toilets), the upper floor (a long lounge behind the window and a private room) and the roof terrace. Every room stands where the [blueprint](../blueprint/blueprint.jpg) puts it.
- **People:** waiters and guests stand or sit on every floor. They don't move.
- **Sound:** the button with the loudspeaker turns on the fountain and quiet music. It starts off. The files are in `page/sounds`, made by our own code (see [sounds](../../sounds)).
- **Outside:** the street with its parking places and shops, and the town with hills behind it, all from [lounge-street](../../rooms/lounge-street). You see the town from the windows and the roof too. In the view from outside, a house that stands in the way sinks into the ground.
- **Evening:** the button with the moon turns the day into evening. Windows, shops and lamps light up. The button turns it back to daylight.
- **To look around:** drag, and the view turns to the side you drag. The button with two arrows turns that round, for who prefers to pull the picture. **To walk:** use the round pad on a phone, or W A S D on a computer. You can also tap a place on the floor. **Rooms** lists every room.
- **Files:** everything the page needs is in `page/`. The building and the ground floor load first, and the others follow while you look around.

## Open it on your computer

A browser won't load the floors from a double click, so start a small web server in this folder first:

```
python3 -m http.server 8000 --directory page
```

Then open `http://localhost:8000`. To put it on a website, upload the `page` folder as it is.

## How it is made

| Step | Command |
|---|---|
| 1. Export a floor and work out its light (about 15 minutes each, by day and by evening) | `python3 restaurant/walkthrough/tools/export_floor.py ground OUT/ground` (also `upper`, `roof`) |
| 2. Export the building and the street | `python3 restaurant/walkthrough/tools/export_building.py OUT/building` (the street lands in `OUT/building_street`) |
| 3. Pack each one for the page | `node restaurant/walkthrough/tools/pack.mjs OUT/ground restaurant/walkthrough/page/data ground` (also `upper`, `roof`, `building`, and `OUT/building_street` as `street`) |
| 4. Try the page without a browser | `node restaurant/walkthrough/tools/test_page.mjs /tmp/try_ 1280x800 "PAGE.enter(0, 0, 3, 0); await wait(1); await shot('lounge')"` |

- The light is worked out once in Blender and kept as pictures, so a phone doesn't have to do it.
- On a slow computer or phone the picture gets a little softer by itself, so that it keeps moving.
- A room is drawn only when you can see into it through an open door or through glass.
- To show another restaurant, change the plan in `restaurant/blueprint/plan.py` and the rooms in `_shared/lounge.py`, and run the four steps again.
