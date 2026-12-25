"""Phillip Burton Federal Building. Local measurements in metres. See source.json."""
from art import ashlar, glass, leaf, rectangle, warm, window

PLACE = {'name': 'Phillip Burton Federal Building',
 'at': [-122.41809519, 37.78192164],
 'angle': 9.151,
 'group': 'building',
 'order': 97,
 'view': [0, 0, 45.3, 17.23, 54, 23],
 'detail': 54,
 'replace': [[[15.57, -19.07], [61.25, -19.05], [61.26, 27.41], [-61.25, 27.4], [-61.26, -19.06],
              [-15.52, -19.07], [-15.5, -27.41], [15.59, -27.32]]]}

# Tower faces from lidar returns. Piers stand proud of the glass on every side.
X, SOUTH, NORTH = 61.23, -19.78, 26.7
PROUD, PIER = .48, 1.65
# Two-storey granite base, 17 office floors, two louvred plant rows, roof edge.
BASE, STOREY, OFFICES, TOP, ROOF = 9.7, 4.21, 17, 89.65, 88.5
LOUVRE = BASE + STOREY * OFFICES
SILL, HEAD = 1.15, 3.36
SCREEN = 95.6

GRANITE = ashlar('ddd8cc')
PANEL = 'a2a4a3'
BRONZE = '4b4640'
SPANDREL = '999d9e'
GLASS = '4a5459'
ROOFING = 'c6c5c0'
PLANT = 'aeb0ae'
CONCRETE = 'c9c2b3'


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def chance(*key):
    """Stable value in 0–1, so both detail levels light the same rooms."""
    n = 2166136261
    for k in key:
        n = (n ^ (k + 37)) * 16777619 & 0xffffffff
        n ^= n >> 13
    return (n * 2654435761 & 0xffffffff) / 2**32


def facade(m, side, a, b, bays):
    wall = m.wall(a, b)
    step = wall.length / bays
    middle = wall.length / 2
    clear = step - PIER
    light = clear / 4

    wall.panel(middle, -5, wall.length, BASE + 5, PANEL, 0)
    # A blended tone stands in for the glass and spandrels in the overview.
    wall.panel(middle, BASE, wall.length, LOUVRE - BASE, glass(GLASS if m.detail else '717a80'), 0)
    wall.panel(middle, LOUVRE, wall.length, TOP - LOUVRE, BRONZE, 0)
    for i in range(1, bays):
        s = i * step
        for u, w, near, far in ((s, PIER, PROUD, PROUD),
                                (s - PIER / 2, 0, 0, PROUD), (s + PIER / 2, 0, PROUD, 0)):
            p, q = wall.pt(u - w / 2, -5, near), wall.pt(u + w / 2, -5, far)
            m.quad(p, q, (*q[:2], TOP), (*p[:2], TOP), GRANITE)
        m.quad(wall.pt(s - PIER / 2, TOP, PROUD), wall.pt(s + PIER / 2, TOP, PROUD),
               wall.pt(s + PIER / 2, TOP), wall.pt(s - PIER / 2, TOP), GRANITE)

    for floor in range(OFFICES):
        busy = .12 + .2 * chance(side, floor, 5)
        for bay in range(bays):
            if chance(side, floor, bay) > busy:
                continue
            count = 1 + int(3.4 * chance(side, floor, bay, 7))
            first = int((5 - count) * chance(side, floor, bay, 11))
            paint = window if chance(side, floor, bay, 13) < .4 else warm
            wall.panel(bay * step + PIER / 2 + light * (first + count / 2), BASE + floor * STOREY + SILL + .06,
                       light * count - .2, HEAD - SILL - .12, paint(GLASS), .04)
    if not m.detail:
        return

    for floor in range(OFFICES + 1):
        z = BASE + floor * STOREY
        lo = z if floor == 0 else z - STOREY + HEAD
        hi = z if floor == OFFICES else z + SILL
        wall.panel(middle, lo, wall.length, hi - lo, SPANDREL, .05)
        wall.panel(middle, z - .13, wall.length, .26, BRONZE, .11)
    wall.panel(middle, (LOUVRE + TOP) / 2 - .13, wall.length, .26, '7d7973', .06)
    wall.panel(middle, TOP - .3, wall.length, .3, '7d7973', .06)
    for bay in range(bays):
        start = bay * step + PIER / 2
        for i in range(1, 4):
            wall.panel(start + i * light, BASE, .2, LOUVRE - BASE, BRONZE, .15)
            wall.panel(start + i * light, LOUVRE, .16, TOP - LOUVRE, '8a857e', .1)
        # Staggered dark slots in the granite base.
        for row in range(5):
            for i in range(3 + row % 2):
                wall.panel(start + clear * (i + (.5 if row % 2 else 1)) / 4, .5 + row * 1.8, .24, 1.75, '66686a', .05)


def tower(m):
    plan = ring(-X, SOUTH, X, NORTH)
    for side, (a, b) in enumerate(zip(plan, plan[1:] + plan[:1])):
        facade(m, side, a, b, 6 if side % 2 else 16)
    size = PIER + PROUD
    for x in (-1, 1):
        for y, s in ((SOUTH, 1), (NORTH, -1)):
            m.box(x * (X + PROUD - size / 2), y - s * (PROUD - size / 2), -5, size, size, TOP + 5, GRANITE, bottom=False)
    inner = ring(-X + .6, SOUTH + .6, X - .6, NORTH - .6)
    m.cap(plan, TOP, GRANITE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, PANEL)
    m.cap(inner, ROOF, ROOFING)


def penthouse(m):
    """A screened plant level. Cooling towers sit in an open well at each end."""
    plan = ring(-35.7, -7.6, 35.7, 14.5)
    west = [(-35.2, -7.1), (-16.3, -7.1), (-16.3, 2.6), (-22.2, 2.6), (-22.2, 14), (-35.2, 14)]
    east = ring(16, -7.1, 35.2, 14)
    m.sides(plan, ROOF, plan, SCREEN, 'b5b0a4')
    m.cap(plan, SCREEN, 'd0cec7', [west[::-1], east[::-1]])
    for well in (west, east):
        m.sides(well[::-1], ROOF, well[::-1], SCREEN, '9d9a91')
    for x in (-31, 31):
        m.box(x, 2.7, ROOF, 5.6, 13.6, 5.5, PLANT, bottom=False)
        for y in (-2, 2.8, 7.4):
            m.column(x, y, ROOF + 5.5, 1.75, 1.2, '8d9293', 12 if m.detail else 8, cap='474d50')
            if m.detail:
                m.column(x, y, ROOF + 6.7, .45, .16, PLANT, 8)
    m.box(22.4, 6, ROOF, 2, 13, 2.6, PLANT, bottom=False)
    for x, y, w, d, h in ((45.8, 8.4, 3.9, 4.5, 3.7), (49.9, -11.8, 2.4, 3.5, 2.8), (-47.7, -8.8, 5.7, 4, 2.5)):
        m.box(x, y, ROOF, w, d, h, PLANT, bottom=False)


def entrance(m):
    """The low glazed lobby on Golden Gate Avenue, under a thin flat canopy."""
    m.box(0, -23.85, 9.5, 31.2, 8.2, 1, 'a5a49e', top='c3c1ba')
    hall = [(-14, SOUTH), (-14, -26.4), (14, -26.4), (14, SOUTH)]
    for a, b in zip(hall, hall[1:]):
        wall = m.wall(a, b)
        wall.panel(wall.length / 2, -2, wall.length, 11.5, glass('43545f'), 0)
        bays = max(2, round(wall.length / 3.5))
        for i in range(bays):
            if bays > 2 and i in (2, 3, 5):
                wall.panel((i + .5) * wall.length / bays, .5, wall.length / bays - .3, 4.7, warm('43545f'), .04)
            if m.detail and i:
                wall.panel(i * wall.length / bays, -2, .2, 11.5, BRONZE, .1)
        if m.detail:
            wall.panel(wall.length / 2, 5.3, wall.length, .3, BRONZE, .12)
    for x in (-14.9, -5, 5, 14.9):
        m.box(x, -27.3, -2, .7, .7, 11.5, BRONZE, top=False, bottom=False)


def plaza(m):
    # Raised concrete terrace on the Polk Street side, sloping down to the east.
    plan = ring(-47, -50, -21, -33)
    top = [1.2, .3, .35, 1.6]
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*plan[i], -3), (*plan[j], -3), (*plan[j], top[j]), (*plan[i], top[i]), CONCRETE)
    m.quad(*[(*p, z) for p, z in zip(plan, top)], CONCRETE)
    for x, w, h in ((-42.5, 19, 3.1), (40, 24, 2.1)):
        m.prism(rectangle(x, -28.3, w, 1.7), -3, h, leaf('6f8f58'))
    # Flagpole beside the lobby, 14 m tall, with a plain two-tone flag.
    m.beam((-7.6, -35.8, -1), (-7.6, -35.8, 14), .11, 'dfe1de', 5)
    for z, c in ((11.9, 'b8584f'), (12.7, 'eeeae0')):
        for y0, y1 in ((-35.8, -38.6), (-38.6, -35.8)):
            m.quad((-7.6, y0, z), (-7.6, y1, z), (-7.6, y1, z + .8), (-7.6, y0, z + .8), c)


def build(m):
    tower(m)
    penthouse(m)
    entrance(m)
    plaza(m)
