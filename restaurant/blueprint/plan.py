"""The restaurant's blueprint as data: its rooms, doors, heights and where the furniture stands.

Metres, seen from above. The street is at negative y, which the sheet draws at the bottom. draw.py turns this into the picture,
and the walkthrough places every piece by the same numbers.

A room is (name, x0, y0, x1, y1, who): guest = open to every guest, staff = staff only, air = under the open sky, void = nothing at this height.
A door is (x, y, 'h' | 'v', width): 'h' in a wall that runs along x, 'v' in one along y.
"""
RISE = 4.20                                   # from one floor to the next; the ceilings are at 3.90
STREET = -.60                                 # the pavement lies four steps below the terrace
WALL, T = 3.90, .12                           # height of a wall section, thickness of a wall

X0, X1 = -8.40, 8.40                          # inside faces of the outer walls
FRONT, MID, BACK = 0.0, 8.40, 18.12           # glass front of the lounge, its back wall, back of the building
OVER = -2.40                                  # the upper floor stands this far out over the terrace
TERRACE = (-8.40, -4.80, 8.40, 0.0)
HALL, COURT, CORE = (-8.40, -3.60), (-3.48, 2.88), (3.00, 8.40)          # left, middle and right strip behind the lounge, along x
STAIRS = (3.00, 8.52, 8.40, 11.02)
KITCHEN = (3.00, 11.14, 8.40, 14.90)
WASH = (3.00, 15.02, 8.40, 16.38)              # basins, in front of the two toilets
WC1, WC2 = (3.00, 16.50, 5.64, 18.12), (5.76, 16.50, 8.40, 18.12)

GROUND = dict(title='Ground floor', about='Terrace, lounge, long-table hall and courtyard', rooms=[
    ('Terrace', *TERRACE, 'air'), ('Lounge', X0, FRONT, X1, MID, 'guest'), ('Hall', HALL[0], 8.52, HALL[1], BACK, 'guest'),
    ('Courtyard', COURT[0], 8.52, COURT[1], BACK, 'air'), ('Stairs', *STAIRS, 'guest'), ('Kitchen', *KITCHEN, 'staff'),
    ('Basins', *WASH, 'guest'), ('Toilet', *WC1, 'guest'), ('Toilet', *WC2, 'guest')],
    doors=[(6.0, 0, 'h', 1.9), (-6.0, 8.46, 'h', 1.2), (-.30, 8.46, 'h', 1.9), (3.75, 8.46, 'h', 1.2), (-3.54, 14.4, 'v', 1.9),
           (2.94, 12.4, 'v', 1.0), (2.94, 15.7, 'v', .9), (4.9, 16.44, 'h', .8), (6.5, 16.44, 'h', .8), (8.46, 14.2, 'v', 1.0)])
UPPER = dict(title='Upper floor', about='Window tables over the street and a private room', rooms=[
    ('Upper lounge', X0, OVER, X1, MID, 'guest'), ('Stairs', *STAIRS, 'guest'),
    ('Hall roof', HALL[0], 8.52, HALL[1], BACK, 'roof'), ('Open to the courtyard', COURT[0], 8.52, COURT[1], BACK, 'void'),
    ('Kitchen roof', CORE[0], 11.14, CORE[1], BACK, 'roof')],
    doors=[(3.75, 8.46, 'h', 1.2), (-3.54, 6.9, 'v', 1.2)])
ROOF = dict(title='Rooftop', about='Open deck with a view over the city', rooms=[
    ('Roof deck', X0, OVER, X1, MID, 'air'), ('Stair house', *STAIRS, 'guest'),
    ('Hall roof', HALL[0], 8.52, HALL[1], BACK, 'roof'), ('Courtyard', COURT[0], 8.52, COURT[1], BACK, 'void'),
    ('Kitchen roof', CORE[0], 11.14, CORE[1], BACK, 'roof')],
    doors=[(3.75, 8.46, 'h', 1.2)])
