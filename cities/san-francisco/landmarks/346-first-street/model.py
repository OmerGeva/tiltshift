"""346 First Street, an industrial building converted to lofts. See source.json.

+X faces First Street and +Y faces Guy Place. Metres from the survey point.
Levels are survey elevations less BASE, the sidewalk halfway along Guy Place.
"""
from art import glass, metal, window

BASE = 19.45
FRONT, NORTH, REAR, YARD, SOUTH, NOTCH = 17.2, 11.05, -20.95, -17.95, -11.3, -1.05

BODY = [(FRONT, SOUTH), (FRONT, NORTH), (REAR, NORTH), (REAR, NOTCH), (YARD, NOTCH), (YARD, SOUTH)]
LOFT = [(-6.3, SOUTH), (5.0, SOUTH), (5.0, -7.4), (11.4, -7.4), (11.4, 7.9),
        (4.3, 7.9), (4.3, -.6), (-6.3, -.6)]

PLACE = dict(name='346 First Street', at=[-122.394024, 37.786572], angle=44.91,
             group='building', order=140, view=[0, 2, 9, 19.15, 54, 118], detail=52,
             anchor=[-1, 0, 25], replace=[BODY])

WALL, BAND, SHADE = '3b4150', '444b5a', '2c313d'
CAP, ROOF, LOFT_WALL = '6f7480', '716f72', '555b66'
FRAME = metal('c9cdcb')
PANE, CURTAIN = glass('4d5f6c'), glass('a3b0b4')
ROOM = window('dcb98a')
DOOR = 'd8d9d5'

# Window bays as seen in the laser returns, in the building's own axes.
FIRST = [(-11.1, -7.05), (-5.9, -1.45), (-.4, 4.3), (5.45, 10.1)]
GUY = [(11.5, 16.0), (6.0, 11.0), (0, 4.5), (-5.5, -1.0), (-11.0, -6.4), (-16.5, -11.9), (-20.5, -17.75)]
COURT = [(-6.6, -1.5), (-10.9, -7.6)]
# Sill, transom and head of each window row.
ROWS = [(25.6, 27.15, 28.75), (30.25, 31.75, 33.25), (35.5, 37.2, 38.95)]
# The top sill rises with the hill along Guy Place.
RISE = [0, 0, .1, .15, .4, .4, .3]

# Occupied rooms by side, bay and row. The value is the number of panes lit.
LIT = {(0, 1, 2): 1, (0, 3, 1): 2, (0, 0, 0): 1, (1, 0, 1): 1, (1, 2, 2): 2, (1, 3, 0): 1,
       (1, 4, 1): 2, (1, 6, 2): 1, (1, 5, 0): 1, (2, 0, 1): 1}


def z(level):
    return level - BASE


def light(side, bay, row):
    """Which part of a loft window is lit: none, one centre light or both."""
    return LIT.get((side, bay, row), 0)


def loft_window(m, wall, s, width, row, side, bay, out, up=0):
    low, mid, top = (z(v) + up for v in row)
    n = ROWS.index(row)
    wide = width > 3.4
    edge = width * .15 if wide else 0
    half = (width - 2 * edge) / 2
    if m.detail:
        wall.panel(s, low - .07, width + .14, top - low + .14, FRAME, out)
    wall.panel(s, low, width, top - low, PANE, out + .03)
    lit = light(side, bay, n)
    k = -1 if (bay + n) % 2 else 1
    if lit:
        wall.panel(s + k * half / 2, low, half - .1, mid - low, ROOM, out + .06)
    if lit == 2:
        wall.panel(s + k * half / 2, mid + .04, half - .1, top - mid - .04, ROOM, out + .06)
    if (side + bay * 5 + n * 3) % 4 == 1:
        # Drawn curtains behind the other centre light.
        wall.panel(s - k * half / 2, low, half - .1, top - low, CURTAIN, out + .06)
    if m.detail:
        for a in ((-half, 0, half) if wide else (0,)):
            wall.panel(s + a, low, .1, top - low, FRAME, out + .1)
        wall.panel(s, mid - .05, width, .1, FRAME, out + .1)
        wall.box(s, low - .16, width + .3, .16, .12, BAND, out + .08)


def facade(m, wall, bays, side, rise=None, low_row=0):
    """The concrete frame. Bays are given as distances along the wall."""
    rise = rise or [0] * len(bays)
    # The top storey stands slightly proud of the lower frame.
    m.box(*wall.xy(wall.length / 2, .1), z(34.15), wall.length, .2, z(35.35) - z(34.15),
          BAND, wall.angle)
    cuts = [0] + [v for b in bays for v in b] + [wall.length]
    for a, b in zip(cuts[::2], cuts[1::2]):
        if b - a > .3:
            wall.box((a + b) / 2, z(24.9) if low_row == 0 else z(29), b - a, .22,
                     z(39.45) - z(24.9 if low_row == 0 else 29), WALL, .11)
    wall.box(wall.length / 2, z(39.4), wall.length, .24, .75, WALL, .12)
    for i, (a, b) in enumerate(bays):
        for row in ROWS[low_row:]:
            up = rise[i] if row is ROWS[2] else 0
            loft_window(m, wall, (a + b) / 2, b - a, row, side, i, .04, up)


def shell(m):
    m.sides(BODY, -4, BODY, z(40.15), WALL)
    m.cap(BODY, z(40.15), ROOF)

    def parapet(a, b, top, t=.3):
        """A low wall whose outer face follows the building from A to B."""
        w = m.wall(a, b)
        w.box(w.length / 2, z(40.05), w.length, t, top - 40.05, WALL, -t / 2 + .01, CAP)

    parapet((FRONT, SOUTH), (FRONT, -6.6), 40.65)
    parapet((FRONT, -6.6), (FRONT, -.6), 41.2)
    parapet((FRONT, -.6), (FRONT, NORTH), 40.55)
    parapet((FRONT, NORTH), (11.2, NORTH), 40.55)
    parapet((11.2, NORTH), (-6.5, NORTH), 41.15)
    parapet((-6.5, NORTH), (REAR, NORTH), 41.35)
    parapet((REAR, NORTH), (REAR, NOTCH), 41.4)
    parapet((REAR, NOTCH), (YARD, NOTCH), 41.4)
    parapet((YARD, NOTCH), (YARD, SOUTH), 41.4)


def first_street(m):
    wall = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    facade(m, wall, [(a - SOUTH, b - SOUTH) for a, b in FIRST], 0)
    # Shallow ledge over the third bay, then the entrance below it.
    wall.box(1.95 - SOUTH, z(29.36), 5.0, .85, .18, BAND, .55)
    s = 1.95 - SOUTH
    wall.panel(s, z(18.3), 3.4, 3.9, SHADE, .04)
    wall.panel(s, z(18.4), 2.1, 3.1, PANE, .08)
    wall.panel(s, z(21.6), 2.1, .5, ROOM, .08)
    wall.box(s, z(22.25), 3.7, .7, .16, BAND, .4)
    for a, b in (FIRST[0], FIRST[1], FIRST[3]):
        c = (a + b) / 2 - SOUTH
        wall.panel(c, z(22.3), 2.2, 1.1, PANE, .05)
        if m.detail:
            for k in (-1.1, 0, 1.1):
                wall.panel(c + k, z(22.3), .08, 1.1, FRAME, .09)
    if m.detail:
        for k in (-1.05, 0, 1.05):
            wall.panel(s + k, z(18.4), .09, 3.7, FRAME, .12)
    m.light(FRONT + 1.0, 1.95, z(22), 3.2, 'ffcf91')


def guy_place(m):
    wall = m.wall((FRONT, NORTH), (REAR, NORTH))
    facade(m, wall, [(FRONT - b, FRONT - a) for a, b in GUY], 1, RISE)
    # Two garage doors where the survey shows openings, and square vents.
    for u, w, low, h in ((8.1, 4.0, 17.8, 3.3), (-8.7, 3.8, 19.2, 2.75)):
        s = FRONT - u
        wall.panel(s, z(low), w + .3, h + .15, SHADE, .03)
        wall.panel(s, z(low), w, h, DOOR, .07)
        if m.detail:
            for k in range(1, 4):
                wall.panel(s, z(low) + h * k / 4, w, .04, 'a9aba8', .1)
    for i, (a, b) in enumerate(GUY[:6]):
        s = FRONT - (a + b) / 2
        wall.panel(s, z(22.75), .95, .85, FRAME, .05)
        if m.detail:
            wall.panel(s, z(22.84), .77, .67, SHADE, .09)
    m.light(-8.7, NORTH + 1.0, z(22.2), 2.8, 'ffcf91')


def yard(m):
    wall = m.wall((YARD, NOTCH), (YARD, SOUTH))
    facade(m, wall, [(NOTCH - b, NOTCH - a) for a, b in COURT], 2, [.4, .4])


def terrace(m, x0, x1, y0, y1, floor, top, sides, deck):
    """Low roof deck walls. Sides are named by the axis they face."""
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z(40.15), x1 - x0, y1 - y0, floor - 40.15, deck, bottom=False)
    t = .22
    for side in sides:
        x = {'w': x0, 'e': x1}.get(side, (x0 + x1) / 2)
        y = {'s': y0, 'n': y1}.get(side, (y0 + y1) / 2)
        w, d = (t, y1 - y0) if side in 'we' else (x1 - x0 - t - .02, t)
        m.box(x, y, z(40.15), w, d, top - 40.15, LOFT_WALL, top=CAP, bottom=False)


def roof(m):
    # The set-back loft storey, an L in two broad steps.
    top = z(43.25)
    m.sides(LOFT, z(40.1), LOFT, top, LOFT_WALL)
    m.cap(LOFT, top, ROOF)
    if m.detail:
        for a, b in zip(LOFT, LOFT[1:] + LOFT[:1]):
            if a[1] == b[1] == SOUTH:
                continue
            w = m.wall(a, b)
            w.box(w.length / 2, top - .1, w.length, .2, .24, 'a58f7b', .02)
    # Glazed doors to the decks, and clerestories looking over Guy Place.
    east = m.wall((11.4, -7.4), (11.4, 7.9))
    north = m.wall((4.3, -.6), (-6.3, -.6))
    west = m.wall((-6.3, -.6), (-6.3, SOUTH))
    head = m.wall((11.4, 7.9), (4.3, 7.9))
    for i, (wall, s, w) in enumerate(((east, 3.4, 3.4), (east, 9.0, 3.0), (east, 13.1, 2.4),
                                      (north, 2.8, 2.8), (north, 7.6, 2.8), (west, 7.3, 3.2),
                                      (head, 3.5, 3.6))):
        wall.panel(s, z(40.55), w, 2.1, ROOM if i in (0, 4) else PANE, .04)
        if m.detail:
            for k in (-.5, 0, .5):
                wall.panel(s + k * w, z(40.55), .09, 2.1, FRAME, .08)
            wall.panel(s, z(42.6), w + .09, .09, FRAME, .08)
    terrace(m, 11.52, 16.75, -6.75, -.75, 40.25, 41.2, 'sn', '8f7f6d')
    terrace(m, -15.6, -6.42, -10.2, -5.3, 40.35, 41.35, 'wsn', '9a8872')
    # Roof hatches on the pale strip behind the First Street parapet.
    m.box(14.0, 5.0, z(40.15), 5.0, 10.8, .07, 'bdb7a9', bottom=False)
    for y in (6.2, 1.2):
        m.box(14.5, y, z(40.22), 1.4, 2.6, .7, CAP, top=glass('a9bcc4'), bottom=False)
    # Lift overrun box, service box at the notch and the vents seen from above.
    m.box(6.1, .1, top, 1.1, 1.1, 1.0, metal('9da2a3'), bottom=False)
    m.box(-17.3, -.4, z(40.15), 1.5, 1.0, 1.4, 'b8ab92', bottom=False)
    m.box(-1.0, -10.6, top, 1.3, 1.8, .75, metal('9da2a3'), bottom=False)
    if m.detail:
        # Furniture on the rear deck.
        m.box(-10.8, -7.8, z(40.35), 1.9, 1.0, .75, 'c1b59f', bottom=False)
        m.box(-14.2, -7.0, z(40.35), .9, 2.6, .6, '5f7750', bottom=False)
        for x, y in ((-16.5, 9.0), (-13.9, 3.2), (-15.6, 1.9), (-10.2, 8.8), (-10.8, 1.8),
                     (-5.4, 8.8), (-7.6, 1.2), (-1.3, 3.2), (1.7, 2.8), (-11.3, -2.6), (-1.2, 8.8)):
            m.column(x, y, z(40.15), .28, .6, metal('c3c6c4'), 8)
        for x, y in ((8.2, 5.2), (9.8, 3.6), (8.0, -3.8), (-2.1, -3.0), (2.4, -3.6), (0, -6.3), (-4.4, -7.2)):
            m.column(x, y, top, .22, .5, metal('c3c6c4'), 8)


def build(m):
    shell(m)
    first_street(m)
    guy_place(m)
    yard(m)
    roof(m)
