"""The hotel's blueprint as data: every room of every floor, with its walls, doors and routes.

Metres, seen from above. The front of the hotel is at negative y, which the sheet draws at the bottom.
draw.py turns this into the picture, and the floor scripts place their rooms by the same numbers.

A room is (name, x0, y0, x1, y1, who), with who one of
  guest  open to every guest      room   a bedroom, for the guest who booked it
  way    corridors, lifts, stairs staff  staff only
A door is (x, y, 'h' | 'v', width, who): 'h' in a wall that runs along x, 'v' in one along y.
"""

U1, U2, C, U3, U4 = (-12.54, -7.74), (-7.62, -2.82), (-2.70, 2.70), (2.82, 7.62), (7.74, 12.54)
FRONT, BACK = (-8.34, -1.02), (1.02, 8.34)
OUT = (-13.2, -8.9, 13.2, 8.9)
HALF = .90                                   # half the corridor

# The staff core stands in the same place on every floor, so the lift and the stairs line up.
STAFF_STAIRS = (-12.54, 1.02, -10.04, 8.34)
SERVICE_ROOM = (-9.92, 1.02, -7.74, 6.42)
SERVICE_LIFT = (-9.92, 6.54, -7.74, 8.34)
COURTYARD = (-6.20, 9.06, 6.40, 21.66)       # behind the hotel, one storey high; the gallery round its open middle is 1.80 m deep
COURT_OUT = (-6.45, 8.9, 6.65, 21.91)        # with its outer walls
FOOD_LIFT = (7.74, 7.44, 8.64, 8.34)         # kitchen below, event pantry above


def core(service):
    return [('Staff stairs', *STAFF_STAIRS, 'staff'), (service, *SERVICE_ROOM, 'staff'),
            ('Service lift', *SERVICE_LIFT, 'staff'),
            ('Lifts', -2.70, 1.02, 2.70, 5.72, 'way'), ('Guest stairs', -2.70, 5.84, 2.70, 8.34, 'way')]


CORE_DOORS = [(-11.29, .96, 'h', .9, 'staff'), (-8.83, .96, 'h', .9, 'staff'), (-8.83, 6.48, 'h', 1.0, 'staff'), (-9.98, 2.45, 'v', .9, 'staff'),
              (1.50, 3.36, 'h', .9, 'guest'), (1.8, 5.78, 'h', .9, 'guest')]

GROUND = {
    'title': 'Ground floor', 'about': 'Arrive, check in, eat, sit in the courtyard', 'front': -6.44,
    'rooms': core('Service hall') + [
        ('Lounge and bar', -12.54, -6.44, -7.68, .90, 'guest'),
        ('Reception', -7.68, -6.44, 2.70, .90, 'guest'),
        ('Restaurant', 2.82, -6.44, 12.54, .90, 'guest'),
        ('Front office', -7.62, 1.02, -2.82, 3.60, 'staff'), ('Laundry', -7.62, 3.72, -2.82, 8.34, 'staff'),
        ('Hall', 2.82, 1.02, 7.62, 2.62, 'guest'),
        ('Men', 2.82, 2.74, 5.16, 7.52, 'guest'), ('Women', 5.28, 2.74, 7.62, 7.52, 'guest'),
        ('Kitchen', 7.74, 1.02, 12.54, 8.34, 'staff'), ('Courtyard', *COURTYARD, 'guest')],
    'open': [(-7.68, -6.44, -7.68, .90), (-2.7, .96, 2.7, .96)],
    'doors': CORE_DOORS + [
        (0, -6.44, 'h', 2.0, 'guest'), (2.76, -2.70, 'v', 2.6, 'guest'), (2.76, 1.82, 'v', .9, 'guest'),
        (3.99, 2.68, 'h', .9, 'guest'), (6.45, 2.68, 'h', .9, 'guest'),
        (-7.00, .96, 'h', .8, 'staff'), (-7.68, 4.7, 'v', 1.0, 'staff'), (-3.5, 3.66, 'h', .9, 'staff'),
        (11.34, .96, 'h', 1.0, 'staff'), (-12.87, 2.48, 'v', 1.0, 'staff'), (12.87, 7.61, 'v', 1.0, 'staff'), (1.90, 8.70, 'h', 1.3, 'guest')],
}
MIDDLE = {
    'title': 'Floor 1', 'about': 'Events on one side, leisure on the other', 'front': -8.34,
    'rooms': core('Staff room') + [
        ('Corridor', -12.54, -.90, 12.54, .90, 'way'),
        ('Gym', -12.54, -8.34, -7.74, -1.02, 'guest'), ('Billiard room', -7.62, -8.34, -2.82, -1.02, 'guest'),
        ('Library lounge', -2.70, -8.34, 2.70, -.90, 'guest'),
        ('Event hall', 2.82, -8.34, 12.54, -1.02, 'guest'),
        ('Hall', -7.62, 1.02, -2.82, 2.62, 'guest'),
        ('Men', -7.62, 2.74, -5.28, 7.52, 'guest'), ('Women', -5.16, 2.74, -2.82, 7.52, 'guest'),
        ('Meeting room', 2.82, 1.02, 7.62, 8.34, 'guest'), ('Event pantry', 7.74, 1.02, 9.36, 8.34, 'staff'), ('Prayer room', 9.48, 1.02, 12.54, 8.34, 'guest')],
    'open': [(-2.7, -.96, 2.7, -.96), (-2.7, .96, 2.7, .96)],
    'doors': CORE_DOORS + [
        (-11.34, -.96, 'h', .9, 'guest'), (-5.22, -.96, 'h', .9, 'guest'), (4.6, -.96, 'h', 1.6, 'guest'),
        (8.4, -.96, 'h', 1.6, 'guest'), (-2.76, 1.82, 'v', .9, 'guest'), (-6.45, 2.68, 'h', .9, 'guest'),
        (-3.99, 2.68, 'h', .9, 'guest'), (7.02, .96, 'h', .9, 'guest'), (8.55, .96, 'h', .9, 'staff'), (11.7, .96, 'h', .9, 'guest')],
}
BEDROOMS = {
    'title': 'Floors 2 to 8', 'about': 'Five bedrooms and an apartment', 'front': -8.34,
    'rooms': core('Linen room') + [
        ('Corridor', -12.54, -.90, 12.54, .90, 'way'),
        ('Room 01', -12.54, -8.34, -7.74, -1.02, 'room'), ('Room 02', -7.62, -8.34, -2.82, -1.02, 'room'),
        ('Lounge', -2.70, -8.34, 2.70, -.90, 'guest'),
        ('Apartment 03', 2.82, -8.34, 12.54, -1.02, 'room'),
        ('Room 06', -7.62, 1.02, -2.82, 8.34, 'room'), ('Room 05', 2.82, 1.02, 7.62, 8.34, 'room'),
        ('Room 04', 7.74, 1.02, 12.54, 8.34, 'room')],
    'open': [(-2.7, -.96, 2.7, -.96), (-2.7, .96, 2.7, .96)],
    'doors': CORE_DOORS + [
        (-8.94, -.96, 'h', .9, 'guest'), (-4.02, -.96, 'h', .9, 'guest'), (6.42, -.96, 'h', .9, 'guest'),
        (-6.42, .96, 'h', .9, 'guest'), (4.02, .96, 'h', .9, 'guest'), (8.94, .96, 'h', .9, 'guest')],
}
ROOF_EAST = 7.62                              # the roof's rooms end here; the open roof behind this line is for the machines
ROOF = {
    'title': 'Roof floor', 'about': 'Spa on one side, children on the other, machines outside', 'front': -6.44,
    'rooms': core('Spa linen') + [
        ('Corridor', -12.54, -.90, ROOF_EAST, .90, 'way'),
        ('Massage', -12.54, -6.44, -7.74, -1.02, 'guest'), ('Spa', -7.62, -6.44, -2.82, -1.02, 'guest'),
        ('Roof lounge', -2.70, -6.44, 2.70, -.90, 'guest'),
        ('Playroom', 2.82, -6.44, ROOF_EAST, -1.02, 'guest'),
        ('Hammam', -7.62, 1.02, -2.82, 5.90, 'guest'), ('Steam room', -7.62, 6.02, -2.82, 8.34, 'guest'),
        ('Hall', 2.82, 1.02, 7.62, 2.62, 'guest'),
        ('Men', 2.82, 2.74, 5.16, 7.52, 'guest'), ('Women', 5.28, 2.74, 7.62, 7.52, 'guest')],
    'open': [(-2.7, -.96, 2.7, -.96), (-2.7, .96, 2.7, .96)],
    'doors': CORE_DOORS + [
        (-3.99, -.96, 'h', .9, 'guest'), (-7.68, -2.2, 'v', .9, 'guest'), (-3.99, .96, 'h', .9, 'guest'), (-5.22, 5.96, 'h', .9, 'guest'),
        (4.02, -.96, 'h', .9, 'guest'), (2.76, 1.82, 'v', .9, 'guest'), (3.99, 2.68, 'h', .9, 'guest'), (6.45, 2.68, 'h', .9, 'guest'),
        (0, -6.44, 'h', 1.8, 'guest'), (ROOF_EAST + .33, 0, 'v', 1.0, 'staff')],
}
FLOORS = {'ground': GROUND, 'middle': MIDDLE, 'bedroom': BEDROOMS, 'roof': ROOF}


def check():
    """No two rooms may overlap, and no door may open into nothing."""
    bad = []
    for key, f in FLOORS.items():
        rs = f['rooms']
        for i, a in enumerate(rs):
            for b in rs[i + 1:]:
                w = min(a[3], b[3]) - max(a[1], b[1]); h = min(a[4], b[4]) - max(a[2], b[2])
                if w > .001 and h > .001:
                    bad.append(f'{key}: {a[0]} overlaps {b[0]}')
        for x, y, way, w, who in f['doors']:
            sides = [(x, y - .5), (x, y + .5)] if way == 'h' else [(x - .5, y), (x + .5, y)]
            hit = [any(r[1] <= p <= r[3] and r[2] <= q <= r[4] for r in rs) for p, q in sides]
            if not any(hit) or (not all(hit) and abs(x) < 12.6 and y != f['front'] and x != ROOF_EAST + .33):
                bad.append(f'{key}: the door at {x}, {y} opens into nothing')
    return bad


if __name__ == '__main__':
    problems = check()
    print('\n'.join(problems) or 'the blueprint is sound')
    for key, f in FLOORS.items():
        area = {}
        for r in f['rooms']:
            area[r[5]] = area.get(r[5], 0) + (r[3] - r[1]) * (r[4] - r[2])
        total = sum(area.values())
        print(key, {k: f'{v:.0f} m2, {v / total:.0%}' for k, v in area.items()})
