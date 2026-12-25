"""Cambria Hotel, 219 South Broad Street, Philadelphia.

Local -Y is west, toward Broad Street, and +X is south. Wall planes, roof
levels and the paired-floor ledges come from USGS lidar. Openings, panel
patterns and rooftop fittings are drawn by eye.
"""
from math import atan2, hypot
from art import ashlar, brass, brick, clear_glass, glass, metal, warm

# West face, north to south. It bows gently outward toward the corner.
FRONT = [(-8.1, -19.35), (5, -19.4), (9.5, -19.65), (13, -20.05), (17.3, -20.5)]
STAIR = [(-12.85, -4.6), (-12.85, -17.15), (-8.1, -17.15)]
COURT = [(-12.85, 4.9), (-7.3, 4.9), (-5, 3), (-5, -3.2), (-6.8, -4.6)]
EAST = [(16.9, 7.6), (16.9, 17.8), (12.7, 17.8), (12.7, 19.3), (-12.85, 19.3)]
TOWER = FRONT + [(17.3, -7.8), (15.6, -7.8), (15.6, 7.6)] + EAST + COURT + STAIR
PODIUM = FRONT + [(17.3, 7.6)] + EAST + STAIR[1:]

PLACE = dict(
    name="Cambria Hotel Philadelphia Downtown",
    at=[-75.16399417, 39.94853495],
    angle=-99.4,
    view=[1, -3, 27, 18.35, 60, 50],
    replace=[PODIUM],
    lot=dict(ground=[-13.9, -21.5, 18.1, 19.6], surface="plaza"),
)

BASE, PITCH, ROOF, PARAPET, CORNICE = 15.1, 6.7, 52.45, 53.85, 57.35
LEDGES = [BASE + PITCH * i for i in range(6)]
CREAM = ashlar("ddd2bd")
BAND = "eee9de"
FLANNEL = brick("8d8379")
BRONZE = metal("65574c")
SOFFIT = brass("b17b48")
DARK = glass("344b5c")
CORNER = glass("4b7181")
CHAR, GREY = "3b3b3f", "b7b7b6"
COPING = "a59e92"
DECK, UNIT = "77736c", "c9cbc9"
ROOM = ("b3a78f", "a59c89", "bdb097")


def front(x, out=0):
    for (a, b), (c, d) in zip(FRONT, FRONT[1:]):
        if x <= c or c == FRONT[-1][0]:
            return b + (d - b) * (x - a) / (c - a) - out


def facade(m, a, b):
    return m.wall((a, front(a)), (b, front(b)))


def strip(m, a, b, z, top, out, back, tint, cap=None):
    """A band that follows the bow of the Broad Street face."""
    xs = [a] + [x for x, _ in FRONT[1:-1] if a < x < b] + [b]
    ring = [(x, front(x, out)) for x in xs] + [(b, back), (a, back)]
    m.prism(ring, z, top, tint, cap=cap, bottom=True)


def occupied(face, floor, bay):
    seed = (face * 7919 + floor * 104729 + bay * 1299709 + 17) * 2654435761 % 2**32
    return (seed ^ seed >> 15) % 100 < 22


def room(face, floor, bay):
    return warm(ROOM[(face + floor + bay) % 3])


def body(m):
    m.prism(PODIUM, 0, 11.2, CREAM, cap=DECK)
    paints = {i: CREAM for i in range(11)} | {6: FLANNEL}
    ring = list(zip(TOWER, TOWER[1:] + TOWER[:1]))
    for i, (a, b) in enumerate(ring):
        m.quad((*a, 11.2), (*b, 11.2), (*b, ROOF), (*a, ROOF), paints.get(i, FLANNEL))
        # The west faces and the stair rise into other work at the roof.
        if i < 4 or i >= len(TOWER) - 3:
            continue
        x, y, w = (a[0]+b[0])/2, (a[1]+b[1])/2, hypot(b[0]-a[0], b[1]-a[1])
        t = atan2(b[1]-a[1], b[0]-a[0])
        nx, ny = (b[1]-a[1])/w, -(b[0]-a[0])/w
        m.box(x-nx*.13, y-ny*.13, ROOF, w, .3, PARAPET-ROOF, BAND, t, bottom=False)
    m.cap(TOWER, ROOF, DECK)


def broad_street(m):
    # Two recessed storeys, stone at the sidewalk, then a glazed third floor.
    base = facade(m, -3.1, 16.9)
    base.box(base.length/2, 0, base.length, .3, 4.9, FLANNEL, .14)
    for i in range(6):
        s = 1.8 + i * 3.28
        base.panel(s, 5.25, 2.45, 4.75, DARK, .1)
        if i in (1, 4):
            base.panel(s, 5.4, 2.2, 2.0, warm("b5a68a"), .17)
        if i < 5:
            base.panel(s + .3, 1.0, 2.6, 2.7, glass("405561") if i % 2 else warm("b09f82"), .37)
        if m.detail:
            for z in (6.8, 8.5):
                base.box(s, z, 2.45, .1, .09, BRONZE, .2)
            base.box(s, 5.25, .08, .1, 4.75, BRONZE, .2)
    if m.detail:
        for i in range(5):
            s = 2.1 + i * 3.28
            for dx in (-1.3, -.43, .43, 1.3):
                base.box(s + dx, 1.0, .07, .1, 2.7, BRONZE, .42)
            base.box(s, .85, 2.8, .2, .15, BAND, .42)
            base.box(s, 3.7, 2.8, .7, .12, BRONZE, .6)
    # Entrance, canopy and drum door. The canopy fascia is deliberately blank.
    door = facade(m, -7.9, -3.1)
    door.panel(2.4, .1, 4.3, 4.9, glass("3d4d55"), .08)
    door.panel(2.4, 5.7, 4.3, 4.3, DARK, .08)
    door.panel(1.1, .3, 1.5, 3.1, warm("efc98d"), .16)
    m.column(-5.1, -20.1, 0, 1.25, 3.4, glass("56666b"), 12 if m.detail else 8, cap=BRONZE)
    m.column(-5.1, -20.1, 3.4, 1.42, .7, BRONZE, 12 if m.detail else 8)
    m.box(-5.65, -21.1, 5.05, 4.3, 3.5, .55, BRONZE)
    m.box(-5.65, -21.1, 4.98, 3.9, 3.1, .06, warm("eac78f"), top=False)
    for x in (-7.5, -3.8):
        m.box(x, -19.9, 5.6, .09, .09, 2.2, BRONZE)
    m.light(-5.4, -22, 4.4, 4.5, "ffca88")
    strip(m, -8.1, 17.45, 10.25, 11.3, .3, -17.4, BAND)
    glaze = facade(m, -7.7, 16.9)
    glaze.panel(glaze.length/2, 11.45, glaze.length, 2.75, DARK, .1)
    for i in range(8):
        s = (i + .5) * glaze.length / 8
        if i in (1, 2, 5):
            glaze.panel(s, 11.6, 2.55, 2.3, warm("ab9c82"), .17)
        if i:
            glaze.box(s - glaze.length/16, 11.3, .34, .22, 3.0, BAND, .12)
    # Five narrow stacks between full-height piers.
    for i in range(5):
        x = -6.05 + 3.62 * i
        w = facade(m, x - 1.0, x + 1.0)
        for j, z in enumerate(LEDGES):
            tall = 5.15 if j == 5 else 5.75
            w.panel(1, z + .5, 1.9, tall, DARK, .07)
            for k in range(2):
                floor = 2*j + k
                if not (j == 5 and k) and occupied(1, floor, i):
                    w.panel(.62, z + 1.0 + 3.05*k, 1.0, 1.9, room(1, floor, i), .14)
            if m.detail:
                w.box(1, z + 3.2, 1.9, .12, .38, BRONZE, .12)
                w.box(1.22, z + .5, .08, .12, tall, BRONZE, .12)
                w.box(1, z + .5, 1.9, .12, .14, BRONZE, .12)
                w.panel(1.6, z + .8, .62, 2.0, GREY, .16)
                w.panel(1.6, z + 3.8, .62, 1.7, GREY, .16)
    for i in range(6):
        x = -7.72 + 3.62 * i
        w = facade(m, x - .36, x + .36)
        w.box(w.length/2, BASE, w.length, .5, 38.6, BAND, .1)
        # Outriggers carry the piers forward to the deep cornice.
        w.box(w.length/2, 53.7, .5, .8, 3.1, BAND, 0)


def bay_window(m, w, s, width, z, tall, face, bays, floors=2):
    """A glazed corner room, two storeys to a frame."""
    w.panel(s, z, width, tall, CORNER, .22)
    each = width / bays
    for k in range(floors):
        for b in range(bays):
            if occupied(face, int(z) + k, b):
                w.panel(s - width/2 + (b+.5)*each, z + .55 + 3.1*k, each - .3, 2.0,
                        room(face, k, b), .29)
    if m.detail:
        for b in range(bays + 1):
            w.box(s - width/2 + b*each, z, .1, .16, tall, "c9c3ac", .27)
        for h in (.05, .28, .5, .74, .97):
            w.box(s, z + tall*h, width, .16, .1, "c9c3ac", .27)


def corners(m):
    west = facade(m, 12.05, 17.3)
    south = m.wall((17.3, -20.5), (17.3, -7.8))
    east = m.wall((16.9, 7.6), (16.9, 17.8))
    turn = m.wall((16.9, 17.8), (12.7, 17.8))
    for j, z in enumerate(LEDGES):
        tall, floors = (5.0, 2) if j == 5 else (5.8, 2)
        bay_window(m, west, west.length/2 + .1, west.length - .2, z + .42, tall, 2, 3, floors)
        bay_window(m, south, 3.0, 5.9, z + .42, tall, 3, 3, floors)
        # Quiet stone and flannel panels fill the rest of the return.
        for k in range(2):
            low = z + .45 + 2.95*k
            south.panel(7.0, low, 1.4, 2.7, FLANNEL, .07)
            if (j + k) % 2:
                south.panel(9.0, low + .1, 2.4, 2.4, GREY, .07)
            south.panel(12.0, low, .85, 2.7, FLANNEL, .07)
        south.panel(10.95, z + .45, .55, 5.6 if j < 5 else 4.4, DARK, .08)
        rest = 4.0 if j == 5 else 5.8
        east.panel(4.05, z + .45, .6, rest, DARK, .08)
        east.panel(5.8, z + .45, 1.9, rest, FLANNEL, .07)
        if j % 2:
            east.panel(2.0, z + 3.0, 2.5, 1.2, GREY, .07)
        bay_window(m, east, 8.65, 2.9, z + .42, rest, 4, 2, 1 if j == 5 else 2)
        bay_window(m, turn, 1.45, 2.8, z + .42, rest, 5, 2, 1 if j == 5 else 2)
    # Third-floor ribbon continues around the south side.
    for w, face in ((south, 0), (m.wall((15.6, -7.7), (15.6, 7.6)), 1), (east, 2)):
        w.panel(w.length/2, 11.5, w.length - .5, 2.6, DARK, .08)
        w.panel(3 + face, 11.75, 2.0, 2.0, warm("ab9c82"), .15)
        if m.detail:
            for i in range(1, int(w.length / 1.9)):
                w.box(i * 1.9, 11.5, .1, .14, 2.6, BAND, .1)


def south_middle(m):
    w = m.wall((15.6, -7.8), (15.6, 7.6))
    for i, s in enumerate((3.6, 8.3, 13.1)):
        for floor in range(11):
            z = BASE + .5 + 3.35 * floor
            w.panel(s, z + 1.05, 1.6, 1.75, DARK, .1)
            if occupied(6, floor, i):
                w.panel(s - .1, z + 1.15, 1.25, 1.5, room(6, floor, i), .17)
            w.panel(s, z + .02, 1.6, .85 if (floor + i) % 2 else .5, CHAR, .1)
            if (floor + i) % 2:
                w.panel(s + 1.75, z + .5, 1.6, 2.1, GREY, .08)
            if m.detail:
                w.box(s + .15, z + 1.05, .07, .1, 1.75, BRONZE, .13)
                w.box(s, z + .95, 1.7, .16, .1, BAND, .12)


def rear(m):
    """Regular room windows on the alley, north wing and light court. Estimated."""
    sides = [((12.7, 19.3), (-12.85, 19.3), 7, 7), ((-12.85, 19.3), (-12.85, 4.9), 4, 8),
             ((-5, 3), (-5, -3.2), 2, 9), ((-12.85, 4.9), (-7.3, 4.9), 1, 10)]
    for a, b, n, face in sides:
        w = m.wall(a, b)
        for i in range(n):
            s = (i + .5) * w.length / n
            for j in range(6):
                z = BASE + .5 + 6.7 * j
                w.panel(s, z + .5, 1.65, 2.3 if j == 5 else 5.4, DARK, .08)
                for k in range(1 if j == 5 else 2):
                    if occupied(face, 2*j + k, i):
                        w.panel(s, z + .95 + 3.35*k, 1.35, 1.55, room(face, 2*j+k, i), .15)
                if m.detail:
                    if j < 5:
                        w.box(s, z + 2.75, 1.7, .1, 1.05, CHAR if (i+j) % 2 else GREY, .1)
                    w.box(s + .3, z + .5, .07, .1, 2.3, BRONZE, .12)
    # Tall plain panels on the north stair and lift core.
    w = m.wall((-12.85, -4.6), (-12.85, -17.15))
    for s in (3.1, 9.4):
        w.panel(s, BASE, 2.6, 41, CREAM, .08)
    w.panel(6.25, BASE, .7, 41, DARK, .08)
    if m.detail:
        w = m.wall((12.7, 19.3), (-12.85, 19.3))
        for s in (4, 11, 18):
            w.panel(s, .1, 2.8, 3.1, metal("77746d"), .08)


def ledges(m):
    for i, z in enumerate(LEDGES):
        low, top, out = (14.3, 15.4, .45) if i == 0 else (z-.35, z+.35, .28)
        strip(m, -8.1, 17.3 + out, low, top, out, -19, BAND)
        m.box(17.3 + out/2, -13.4, low, out, 11.4, top-low, BAND)
        m.box(15.7, -.1, z-.2, .3, 15.3, .42, BAND)
        m.box(17.02, 12.75, low, .35, 10.7, top-low, BAND)
        m.box(14.95, 17.95, low, 4.4, .4, top-low, BAND)
        if m.detail:
            m.box(-.1, 19.4, z-.15, 25.6, .24, .3, BAND)
            m.box(-12.95, 12.1, z-.15, .24, 14.4, .3, BAND)


def crown(m):
    # An L-shaped cornice with a warm underside, held above the terrace.
    strip(m, -8.35, 14.9, 56.8, CORNICE, 1.0, -17.6, BAND, COPING)
    strip(m, 14.9, 17.75, 56.8, CORNICE, 1.0, -7.75, BAND, COPING)
    strip(m, -8.0, 14.9, 56.71, 56.79, .75, -17.8, SOFFIT)
    strip(m, 14.9, 17.5, 56.71, 56.79, .75, -8.1, SOFFIT)
    # The outer frame returns to the ground floors at both ends.
    m.box(16.65, -7.75, 11.2, 2.15, .4, 45.55, BAND)
    m.box(-8.2, -18.75, 10.3, .35, 2.7, 46.5, BAND)
    strip(m, -8.1, 17.3, ROOF, 53.7, .02, -19, CREAM)
    m.box(17.15, -13.9, ROOF, .3, 11.9, 1.25, CREAM)
    for y in (-14.6, -10.9):
        m.box(17.0, y, 53.7, .6, .5, 3.05, BAND)
    if m.detail:
        w = facade(m, -7.8, 17)
        w.box(w.length/2, 54.55, w.length, .07, .08, BRONZE, -.2)
        w.panel(w.length/2, 53.7, w.length, .85, clear_glass("9fc0c8"), -.2)
    # North core and its overhanging louvred crown.
    core = [(-12.85, -17.15), (-8.1, -17.15), (-8.1, -4.6), (-12.85, -4.6)]
    m.prism(core, ROOF, 59.3, FLANNEL, cap=False)
    m.box(-10.95, -11.0, 59.3, 5.5, 13.6, .65, BAND, top=COPING)
    m.box(-10.95, -11.0, 59.22, 5.2, 13.3, .06, SOFFIT, top=False)
    if m.detail:
        for i in range(17):
            m.box(-13.35, -17.4 + i*.8, 58.6, .8, .12, .6, BRONZE)
        for i in range(6):
            for y in (-17.5, -4.4):
                m.box(-12.9 + i*.8, y, 58.6, .12, .7, .6, BRONZE)


def unit(m, x, y, z, w, d, h, fans=2):
    m.box(x, y, z, w, d, h, UNIT, bottom=False)
    if m.detail:
        for i in range(fans):
            t = (i + .5) / fans - .5
            m.column(x + (t*w if w > d else 0), y + (t*d if d >= w else 0), z+h, .42, .1, CHAR, 10)


def rooftop(m):
    # The rooftop restaurant wraps around a glazed garden room.
    block = [(-8.1, -15.2), (2.4, -15.2), (2.4, -7.5), (14.9, -7.5), (14.9, -3.6), (-8.1, -3.6)]
    m.prism(block, ROOF, 56.35, FLANNEL, cap="8b867d")
    w = m.wall((-8.1, -15.2), (2.4, -15.2))
    w.panel(5.2, 52.7, 9.4, 2.9, DARK, .08)
    for s in (2.2, 7.4):
        w.panel(s, 52.9, 1.9, 2.3, warm("e4b476"), .15)
    m.wall((14.9, -3.6), (-8.1, -3.6)).panel(6.5, 52.7, 8, 2.8, DARK, .08)
    m.box(5.5, -11.4, ROOF, 6.0, 7.3, 3.5, glass("688891"), top=glass("8eabb2"), bottom=False)
    if m.detail:
        for i in range(7):
            m.box(2.6 + i*.97, -11.4, 55.95, .09, 7.3, .1, BAND)
        for i in range(8):
            m.box(5.5, -14.95 + i*1.01, 55.95, 5.9, .09, .1, BAND)
    # White tent over the corner terrace.
    x0, x1, y0, y1 = 9.3, 14.7, -15.8, -7.8
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    ridge = [(12, -13.2), (12, -10.4)]
    m.quad((x0, y0, 55.1), (x1, y0, 55.1), (*ridge[0], 56.6), (*ridge[0], 56.6), "ecebe4")
    m.quad((x1, y0, 55.1), (x1, y1, 55.1), (*ridge[1], 56.6), (*ridge[0], 56.6), "ecebe4")
    m.quad((x1, y1, 55.1), (x0, y1, 55.1), (*ridge[1], 56.6), (*ridge[1], 56.6), "ecebe4")
    m.quad((x0, y1, 55.1), (x0, y0, 55.1), (*ridge[0], 56.6), (*ridge[1], 56.6), "ecebe4")
    m.prism(ring, 54.85, 55.1, "e2e0d8", cap=False)
    for x, y in ring:
        m.box(x, y, ROOF, .12, .12, 2.5, BRONZE)
    m.light(12, -11.8, 54.6, 4, "ffc884")
    # Rooftop plant and bar shelters.
    unit(m, -2.1, -6.2, 56.35, 4.6, 2.5, 2.2, 4)
    unit(m, -.8, -11.4, 56.35, 3.0, 1.7, 1.2)
    unit(m, -6.6, -8.4, 56.35, 1.6, 2.8, 1.6)
    unit(m, -6.4, -12.2, 56.35, 1.5, 3.0, 1.4)
    m.box(4.4, -1.0, ROOF, 3.4, 3.5, 2.6, "d8d5ca", bottom=False)
    m.box(.6, -1.0, ROOF, 2.4, 1.7, 2.55, "e6e3d9", bottom=False)
    m.box(4, 15.6, 55.85, 12.1, 2.5, .25, "e9e8e2")
    m.box(4, 15.9, ROOF, 11.4, 1.0, 1.2, "8c6847", bottom=False)
    for x in (-1.8, 4, 9.8):
        for y in (14.6, 16.6):
            m.box(x, y, ROOF, .13, .13, 3.4, BRONZE)
    # Northeast plant room, screen and lift overrun.
    m.prism([(-12.85, 4.9), (-3.2, 4.9), (-3.2, 8.7), (-7.3, 8.7), (-7.3, 17.3), (-12.85, 17.3)],
            ROOF, 56.05, FLANNEL, cap=DECK)
    for x, y, w, d in ((-12.7, 11.1, .3, 12.4), (-7.45, 13, .3, 8.6), (-8, 5.05, 9.6, .3),
                       (-3.35, 6.8, .3, 3.8)):
        m.box(x, y, 56.05, w, d, .85, BAND, bottom=False)
    m.box(-10.9, 13.9, 56.05, 3.6, 4.4, 4.1, CREAM, top=DECK, bottom=False)
    unit(m, -10.2, 9.0, 56.05, 2.2, 4.2, 2.05, 4)
    if m.detail:
        for i in range(9):
            x, y = -1 + 2.7*(i % 5), 4.3 + 4.5*(i // 5)
            m.box(x, y, ROOF, .8, .8, .72, "8a6a4c")
            for q in (-.75, .75):
                m.box(x + q, y, ROOF, .4, .45, .45, CHAR)
        for x in (-4.4, -2.8):
            m.column(x, 11.5, ROOF, .28, 1.5, UNIT, 8)


def build(m):
    body(m)
    broad_street(m)
    corners(m)
    south_middle(m)
    rear(m)
    ledges(m)
    crown(m)
    rooftop(m)
