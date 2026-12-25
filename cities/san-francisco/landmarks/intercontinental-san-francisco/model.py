"""InterContinental San Francisco. Local measurements in metres. See source.json.

Local -y is the Howard Street front, -x the Fifth Street end.
"""
from math import atan2, cos, hypot, sin

from art import along, curtain, edges, floodlit, glass, lit

PLACE = {'name': 'InterContinental San Francisco',
 'at': [-122.40477527, 37.78206039],
 'angle': 45.041,
 'group': 'building',
 'order': 96,
 'view': [0, 0, 46.6, 17.75, 54, -13],
 'detail': 54,
 'replace': [[[-40.34, 10.77], [-41.38, 7.93], [-40.85, 1.15], [-42.13, 1.13], [-42.94, -1.82],
              [-42.22, -12.7], [-42.99, -15.42], [-40.66, -20.4], [-32.81, -18.95], [-6.74, -18.97],
              [-6.77, -20.42], [0.32, -20.56], [0.36, -18.97], [1.61, -18.97], [1.58, -20.44],
              [8.66, -20.58], [8.7, -18.97], [9.97, -18.73], [9.94, -20.49], [18.83, -20.67],
              [18.89, -18.63], [22.28, -20.59], [23.14, -18.96], [25.92, -20.55], [26.89, -19.04],
              [29.8, -20.61], [30.78, -19.05], [33.67, -20.66], [34.55, -18.99], [37.37, -20.61],
              [38.3, -18.96], [41.18, -20.67], [42.4, -18.81], [42.99, 8.28], [42.27, 8.3],
              [42.26, 20.67], [-32.05, 19.94], [-31.19, 10.62]]]}


WHITE = 'eceeea'
STONE = 'd9dad3'
ROOF = 'b9bab5'
DECK = 'a5a7a5'
PLANT = '8d9496'
TEAL = curtain('347f8e')
DARK = glass('24505d')
FRAME = '6fabb4'

# The glass ends step up in tiers beside the slab. Counterclockwise from the south.
WEST_LOW = [(-33.6, .3), (-40.2, .3), (-41.4, -.7), (-41.9, -2.7), (-42.35, -5.7), (-42.5, -9),
            (-42.35, -12.4), (-41.9, -15.4),
            (-41.5, -17.3), (-40.6, -18.3), (-39.2, -18.6), (-33.6, -18.6)]
WEST_MID = [(-33.6, -2.7), (-39.4, -2.7), (-41, -4), (-42, -6.4), (-42.4, -9), (-42, -11.8),
            (-41, -14.1), (-39.4, -15.4), (-33.6, -15.4)]
EAST_LOW = [(9.2, -18.6), (18.7, -18.6), (18.7, -1.2), (17.7, .3), (9.2, .3)]
EAST_MID = [(9.2, -16.4), (14.9, -16.4), (16.4, -14.6), (17.6, -12), (18, -9.3), (17.6, -6.6),
            (16.4, -4), (14.9, -2), (9.2, -2)]
EAST_TOP = [(9.2, -12.8), (11, -14.4), (13.6, -14.4), (14.7, -11), (14.7, -7), (13.6, -2.1), (9.2, -2.1)]
PIERS = [-24.35, -16.15, -7.85, .4]
# Howard Street front of the lower wing, folded into shallow glass bays.
FOLDS = [(19.6, -18.7), (22.28, -20.59), (23.14, -18.96), (25.92, -20.55), (26.89, -19.04), (29.8, -20.61),
         (30.78, -19.05), (33.67, -20.66), (34.55, -18.99), (37.37, -20.61), (38.3, -18.96),
         (41.18, -20.67), (42.4, -18.81)]


def gable(y):
    """Shallow arch over both end walls."""
    return 103.1 - 2.8 * ((y + 9.2) / 10.8) ** 2


def bow(x):
    """North service bay in plan."""
    return 2.4 + 1.9 * (1 - ((x + 11.9) / 8.2) ** 2)


def inset(ring, d):
    """Inner line of a parapet on a gently turning counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i - 1], ring[(i + 1) % len(ring)]
        a = atan2(y - ay, x - ax)
        b = atan2(by - y, bx - x)
        nx, ny = -sin(a) - sin(b), cos(a) + cos(b)
        k = 2 * d / max(.6, nx * nx + ny * ny)
        out.append((x + nx * k, y + ny * k))
    return out


def tray(m, ring, z, deck, top, wall, rim=WHITE, floor=ROOF, d=.35):
    """Walls, a parapet with real thickness and the roof behind it."""
    inner = inset(ring, d)
    m.sides(ring, z, ring, top, wall)
    for (a, b), (c, e) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*e, top), (*c, top), rim)
    m.sides(inner[::-1], deck, inner[::-1], top, rim)
    m.cap(inner, deck, floor)


def rib(m, x, w, wall, front, z, top, paint):
    """A projecting vertical member. No hidden back face."""
    s = 1 if front < wall else -1
    a, b = x - s * w / 2, x + s * w / 2
    m.quad((a, front, z), (b, front, z), (b, front, top), (a, front, top), paint)
    m.quad((a, wall, z), (a, front, z), (a, front, top), (a, wall, top), paint)
    m.quad((b, front, z), (b, wall, z), (b, wall, top), (b, front, top), paint)
    m.quad((a, front, top), (b, front, top), (b, wall, top), (a, wall, top), paint)


def block(m, x0, x1, y0, y1, z, top, paint, cap=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, paint, top=cap, bottom=bottom)


def end_wall(m, x0, x1):
    n = 10 if m.detail else 6
    ys = [-20 + 21.5 * i / n for i in range(n + 1)]
    for a, b in zip(ys, ys[1:]):
        m.quad((x0, b, -3), (x0, a, -3), (x0, a, gable(a)), (x0, b, gable(b)), WHITE)
        m.quad((x1, a, -3), (x1, b, -3), (x1, b, gable(b)), (x1, a, gable(a)), WHITE)
        m.quad((x0, a, gable(a)), (x1, a, gable(a)), (x1, b, gable(b)), (x0, b, gable(b)), WHITE)
    m.quad((x0, -20, -3), (x1, -20, -3), (x1, -20, gable(-20)), (x0, -20, gable(-20)), LIGHT)
    m.quad((x1, 1.5, -3), (x0, 1.5, -3), (x0, 1.5, gable(1.5)), (x1, 1.5, gable(1.5)), WHITE)


LIGHT = floodlit('8f9691')


def slab(m):
    x0, x1, y0, y1 = -33, 9, -19.05, .95
    m.quad((x0, y0, -3), (x1, y0, -3), (x1, y0, 97.7), (x0, y0, 97.7), TEAL)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, 97.7), (x1, y1, 97.7), TEAL)
    m.quad((x0, y0, 97.7), (x1, y0, 97.7), (x1, y1, 97.7), (x0, y1, 97.7), DECK)
    end_wall(m, -34.2, -32.1)
    end_wall(m, 7.7, 9.8)

    # Howard Street: broad piers, with three slim fins in each bay.
    for x in PIERS:
        rib(m, x, 1.5, y0, -20.1, -3, 97.9, LIGHT)
        if x < -20 or x > 0:
            rib(m, x, 1.3, y1, 1.85, 19.7, 97.9, WHITE)
    lines = [-32.1] + PIERS + [7.7]
    for i, (a, b) in enumerate(zip(lines, lines[1:])):
        a, b = a + (.75 if i else 0), b - (.75 if i < 4 else 0)
        base = 19 if i < 3 else 37.6
        if m.detail:
            for t, step in ((.29, 88.5), (.5, 83.5), (.71, 86.8)):
                x = a + t * (b - a)
                rib(m, x, .46, y0, -19.8, base, step, WHITE)
                rib(m, x, .24, y0, -19.45, step, 97.2, WHITE)
        else:
            rib(m, (a + b) / 2, 1.05, y0, -19.7, base, 88, WHITE)
        if i < 3:
            # Tall street portals under a deep white head.
            block(m, a, b, -20.1, y0, 16.3, 19, WHITE, bottom=True)
            if m.detail:
                for x, w in ((a + .3, .6), (b - .3, .6)):
                    rib(m, x, w, y0, -19.75, -3, 16.3, WHITE)
                for z in (5.6, 11):
                    block(m, a + .6, b - .6, -19.3, y0, z, z + .35, FRAME)

    # Solid bowed bay and sloping machine-room roof on the north side.
    n = 8 if m.detail else 5
    xs = [-20.1 + 16.4 * i / n for i in range(n + 1)]
    arc = [(x, bow(x)) for x in xs]
    for (a, c), (b, d) in zip(arc, arc[1:]):
        m.quad((b, d, 0), (a, c, 0), (a, c, 103.2), (b, d, 103.2), WHITE)
        m.quad((a, c, 103.2), (a, c - .45, 103.2), (b, d - .45, 103.2), (b, d, 103.2), WHITE)
        m.quad((a, c - .45, 101.4), (b, d - .45, 101.4), (b, d - .45, 103.2), (a, c - .45, 103.2), STONE)
    m.cap([(-20.1, .9), (-3.7, .9)] + [(x, y - .45) for x, y in arc[::-1]], 101.4, DECK)
    west, east, south, north = -20.1, -3.7, -8.1, .9
    m.quad((west, south, 97.7), (east, south, 97.7), (east, south, 105.8), (west, south, 105.8), WHITE)
    m.quad((east, north, 101.4), (west, north, 101.4), (west, north, 103.95), (east, north, 103.95), STONE)
    m.quad((west, south, 105.8), (east, south, 105.8), (east, north, 103.95), (west, north, 103.95), 'f1f1ed')
    m.quad((west, north, 97.7), (west, south, 97.7), (west, south, 105.8), (west, north, 103.95), WHITE)
    m.quad((east, south, 97.7), (east, north, 97.7), (east, north, 103.95), (east, south, 105.8), WHITE)
    m.quad((west, 2.4, 0), (west, y1, 0), (west, y1, 103.2), (west, 2.4, 103.2), WHITE)
    m.quad((east, y1, 0), (east, 2.4, 0), (east, 2.4, 103.2), (east, y1, 103.2), WHITE)


def rooftop(m):
    # Pale screen around the open equipment wells.
    for a, b, c, d in ((-32.1, 7.7, -17.4, -16.9), (-32.1, -20.1, -1.7, -1.2), (-3.7, 7.7, -1.7, -1.2),
                       (-32.1, 7.7, -10.9, -10.1)):
        block(m, a, b, c, d, 97.7, 101.9, STONE)
    for a, b, c, d, top in ((-31, -21.6, -7.4, -2.8, 100.5), (-23.5, -20.6, -4.6, -2.6, 103.8),
                            (-27.4, -19.4, -14.3, -11.8, 101.5), (-14.6, -9.4, -15.8, -12, 100.9),
                            (-7, 6.6, -15.8, -11.6, 101.3), (-2.6, 6.9, -8, -2.6, 101.3)):
        block(m, a, b, c, d, 97.7, top, PLANT)
    if m.detail:
        for x, y, w, d, top in ((-5.6, -12.8, 3, 1.4, 103), (-3.5, -15, 3.4, 1.1, 102.5), (1.2, -12.9, 1.6, 1.6, 102.4),
                                (5, -12.9, 2.4, 2, 103), (-1.4, -4.2, 1.8, 2.4, 103), (2.2, -3.4, 1.4, 1.2, 103),
                                (5, -5.6, 2.8, 2.6, 102.9), (-24.2, -13, 1.6, 1.4, 102.3)):
            m.box(x, y, 101.3 if x > -20 else 101.5, w, d, top - (101.3 if x > -20 else 101.5), 'c6c9c6', bottom=False)
        for x in (-29, -26.4, -23.8):
            m.column(x, -5.9, 100.5, .9, .5, '596467', 10)
        for x in (-13.4, -10.6):
            m.column(x, -14, 100.9, .9, .5, '596467', 10)
    # Parked window-cleaning crane, the highest survey return.
    block(m, 3.4, 5.4, -10.6, -8.8, 101.3, 104.8, 'c6c9c6')
    block(m, -.2, 8.9, -10.6, -8.8, 104.8, 105.9, WHITE, bottom=True)
    m.box(-2.3, -9, 105, 5, .8, .7, WHITE, -.38)


def glass_ends(m):
    tray(m, WEST_LOW, -3, 87.4, 89.3, TEAL, FRAME, d=.2)
    tray(m, WEST_MID, 87.4, 93.3, 95.2, TEAL, FRAME, d=.2)
    tray(m, EAST_LOW, -3, 87.4, 89.3, TEAL, FRAME, d=.2)
    tray(m, EAST_MID, 87.4, 93.3, 95.2, TEAL, FRAME, d=.2)
    m.prism(EAST_TOP, 93.3, 98.3, TEAL, ROOF)
    # Two pale blades mark the joints in the Fifth Street curve.
    for y in (-15.3, -2.8):
        block(m, -42.75, -41.5, y - .24, y + .24, -3, 87.6, WHITE)
    if m.detail:
        # Openings high in the end wall.
        for y, w, z, h in ((-17, 1.6, 96.3, 2.1), (-17, 1.6, 90.7, 3.3), (-14, 2.4, 96.7, 2.2)):
            m.quad((-34.24, y + w / 2, z), (-34.24, y - w / 2, z), (-34.24, y - w / 2, z + h),
                   (-34.24, y + w / 2, z + h), '8f9a9e')
        # Storey joints wrap around the curves.
        for ring, low, high in ((WEST_LOW, 20.6, 86), (EAST_LOW, 26, 86), (WEST_MID, 92.2, 93), (EAST_MID, 92.2, 93)):
            z = low
            while z < high:
                for a, b in list(edges(ring)):
                    if a[0] == b[0] and a[0] in (-33.6, 9.2):
                        continue
                    strip(m, a, b, z, .22, FRAME)
                z += 3.05


def strip(m, a, b, z, h, paint, out=.07):
    d = hypot(b[0] - a[0], b[1] - a[1])
    x, y = (b[1] - a[1]) / d * out, (a[0] - b[0]) / d * out
    m.quad((a[0] + x, a[1] + y, z), (b[0] + x, b[1] + y, z),
           (b[0] + x, b[1] + y, z + h), (a[0] + x, a[1] + y, z + h), paint)


def base(m):
    # White canopies wrap the Fifth Street corner.
    long = [(-33.8, -20.5), (-33.8, .8), (-43, .8), (-43.7, -.5), (-43.8, -9), (-43.7, -17), (-42.9, -19.4),
            (-41.4, -20.6)]
    short = [(-33.8, -20.5), (-33.8, -13.4), (-42.6, -13.4), (-43.7, -14.8), (-43.7, -17.2), (-42.9, -19.4),
             (-41.4, -20.6)]
    for ring, top in ((long, 6.1), (long, 10.2), (short, 14.3), (short, 17.55)):
        m.prism(ring, top - .5, top, WHITE, bottom=True)
    block(m, -41.9, -40.2, .8, 10.6, 5.6, 6.1, WHITE, bottom=True)

    # Meeting-room bays stepping forward on Howard Street.
    for a, b in ((-6.9, .2), (1.5, 8.7), (9.9, 18.8)):
        block(m, a, b, -20.65, -18.5, -3, 36.7, TEAL, ROOF)
        block(m, a - .25, b + .25, -21.1, -18.9, 36.7, 37.6, WHITE, bottom=True)
        if m.detail:
            for z in (10, 14.4, 18.8, 23.2, 27.6, 32):
                strip(m, (a, -20.65), (b, -20.65), z, .25, 'b9d2d4')
    # The recess between the last bay and the folded wing.
    m.quad((18.8, -18.9, -3), (19.6, -18.7, -3), (19.6, -18.7, 23.2), (18.8, -18.9, 23.2), TEAL)

    # Terrace behind the tower, then the framed court beside the garage.
    tray(m, [(-40.4, .3), (19.7, .3), (19.7, 10.4), (-40.4, 10.4)], -3, 19.7, 22.2, TEAL, STONE)
    block(m, -31.9, 31.9, 10.4, 20, -3, 10.3, TEAL, DECK)
    for y in (10.85, 15.2, 19.6):
        block(m, -31.9, 31.8, y - .4, y + .4, 13.3, 14.4, WHITE, bottom=m.detail)
    for i in range(14):
        x = -31.5 + i * 4.84
        for a, b in ((11.25, 14.8), (15.6, 19.2)):
            block(m, x - .4, x + .4, a, b, 13.3, 14.4, WHITE, bottom=m.detail)
        if m.detail and i % 2 == 0:
            for y in (11, 19.5):
                block(m, x - .3, x + .3, y - .3, y + .3, 10.3, 13.3, WHITE)

    # Ballroom wing. The shallow ridge and sunken terrace follow the survey.
    x0, x1 = 19.7, 42.3
    wing = [(-5.5, 24.6), (5.7, 26.7), (13.5, 23.7)]
    for (a, za), (b, zb) in zip(wing, wing[1:]):
        m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), 'dcdcd5')
        m.quad((x0, b, -3), (x0, a, -3), (x0, a, za), (x0, b, zb), STONE)
        m.quad((x1, a, -3), (x1, b, -3), (x1, b, zb), (x1, a, za), STONE)
    m.quad((x1, 13.5, -3), (x0, 13.5, -3), (x0, 13.5, 23.7), (x1, 13.5, 23.7), STONE)
    m.quad((x0, -5.5, 19), (x1, -5.5, 19), (x1, -5.5, 24.6), (x0, -5.5, 24.6), STONE)
    # A skylight follows the ridge.
    m.quad((22.4, 6.4, 26.52), (40, 6.4, 26.52), (40, 7.4, 26.13), (22.4, 7.4, 26.13), glass('6d9298'))
    tray(m, [(31.9, 13.5), (42.3, 13.5), (42.3, 20.6), (31.9, 20.6)], -3, 23, 23.6, STONE)
    m.sides(FOLDS + [(42.4, -5.5)], -3, FOLDS + [(42.4, -5.5)], 19.8, TEAL)
    m.cap(FOLDS + [(42.4, -5.5), (18.7, -5.5), (18.7, -18.7)], 19.8, DECK)
    block(m, 18.7, 19.7, -5.5, .3, 19.8, 24.6, STONE)
    block(m, 18.7, 23.4, -16, -5.5, 19.8, 23.1, TEAL, ROOF)
    block(m, 37.3, 42.4, -16, -5.5, 19.8, 23.1, TEAL, ROOF)
    for a, b in zip(FOLDS, FOLDS[1:]):
        c, d = (a[0], a[1] + .4), (b[0], b[1] + .4)
        m.quad((*a, 19.8), (*b, 19.8), (*b, 23.2), (*a, 23.2), TEAL)
        m.quad((*d, 19.8), (*c, 19.8), (*c, 23.2), (*d, 23.2), STONE)
        m.quad((*a, 23.2), (*b, 23.2), (*d, 23.2), (*c, 23.2), WHITE)
        if m.detail:
            for z in (6.4, 10.6, 14.8, 19):
                strip(m, a, b, z, .3, 'b9d2d4')
    if m.detail:
        for y in (-8, -10.5, -13):
            block(m, 23.4, 37.3, y - .15, y + .15, 23.7, 24, WHITE, bottom=True)

    # Entrance canopy. A few shopfronts glow below it.
    block(m, -7.6, 42.4, -22.7, -20.7, 5.65, 6.1, WHITE, bottom=True)
    for i, (a, b) in enumerate(((-6.9, .2), (1.5, 8.7), (9.9, 18.8))):
        strip(m, (a + .3, -20.65), (b - .3, -20.65), .4, 4.9, DARK, .08)
        for t in ((.12, .3), (.55, .73))[i % 2:]:
            p, q = along((a, -20.65), (b, -20.65), t[0]), along((a, -20.65), (b, -20.65), t[1])
            strip(m, p, q, .7, 3.6, lit('dca866'), .14)
    for i, (a, b) in enumerate(zip(FOLDS, FOLDS[1:])):
        if i % 2 == 0:
            strip(m, along(a, b, .06), along(a, b, .94), .4, 4.9, DARK, .08)


def build(m):
    slab(m)
    rooftop(m)
    glass_ends(m)
    base(m)
