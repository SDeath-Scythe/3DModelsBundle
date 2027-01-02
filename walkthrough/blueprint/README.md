# Blueprint

Where every room of the hotel goes, floor by floor. The floors in `rooms/` are placed by it.

![Blueprint](../pictures/05_blueprint.jpg)

## The rules it follows

- **Guests and staff cross as little as possible.** The staff stairs and the service lift stand in the same back corner on every
  floor, with a room for linen, lockers or carts in front of them. The kitchen's staff have their own door to the outside.
- **The kitchen touches what it serves.** It is behind the restaurant, has its own delivery door, and a small food lift goes up
  to the pantry of the event hall. It is half the size of the restaurant.
- **The desk sees the door.** Reception faces the way in, the office is right behind it, and the lifts are straight ahead.
- **Noise stays away from quiet.** The gym is in the far corner, not beside the meeting room, and no bedroom is on that floor.
- **Events stay together.** The event hall and the meeting room share one side, with the pantry between them and a lounge to
  gather in before the doors open.
- **The courtyard is a quiet place at the end of a straight walk.** It stands behind the hotel. Guests reach it from the lift
  lobby, through a studded door under the stairs, and never pass a staff door on the way.
- **The roof is shared, but not mixed.** The spa fills the quiet end, next to the staff lift that brings its towels. The playroom is
  at the other end, past the lifts. The machines stand on the open roof behind a staff door, where nobody hears them.
- **Every public floor has toilets near the lifts.**
- **A guest in a wheelchair gets everywhere.** A ramp of 1 in 12 stands beside the entrance steps, with a flat landing where it
  turns. Room 05, the back room nearest the lifts, has a wide bathroom with a sliding door and a shower without a step.
- **The prayer room is on floor 1, away from the music of the gym.** It takes half of the old pantry, has its own place to wash,
  and no window, so nobody looks in. Which wall the niche is on must be set from the true direction at the real hotel.
- **Two ways out.** The guest stairs are in the middle and the staff stairs at one end. Upstairs both have an exit sign over
  the door, and anyone can push through them.

## Files

- `plan.py`: every room, wall opening and door as numbers in metres. Running it checks that no rooms overlap and that every door
  leads somewhere.
- `draw.py OUT.jpg`: draws the picture above from those numbers.
