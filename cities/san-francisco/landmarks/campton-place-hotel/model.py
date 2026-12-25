"""Taj Campton Place, 340 Stockton Street. Local metres, see source.json.

A 1900s-style hotel tower on Stockton Street with a lower wing that wraps
the corner of the Campton Place alley. Local +X runs east along the alley.
"""
from zlib import crc32

from art import ashlar, along, glass, lit, metal, warm

PLACE = dict(
    name="Taj Campton Place", at=[-122.4065866, 37.7891422], angle=9.063,
    group="building", order=84, detail=54,
    view=[0, 0, 28, 18.55, 47, 41],
    replace=[[(-19.0, -9.9), (22.3, -9.9), (22.0, 8.0), (21.6, 8.1), (21.6, 5.0),
              (6.3, 5.0), (6.2, 12.3), (-18.0, 12.3), (-18.1, 4.8), (-19.0, 0.1)]])

ROOF, WING = 55.0, 28.2          # tower and wing roof decks
W, E, S, N = -18.6, 6.1, -0.6, 12.4   # tower walls
WEST = -18.5                     # wing wall on Stockton Street
PITCH = 3.1

STUCCO = "d5cbb9"
CREAM = ashlar("d6ccb8")
TRIM = "e6ddca"
DECK = "a99a87"
GRAVEL = "b7ada0"
FRAME = "eee7d8"
PANE = glass("3d4a54")
LAMPS = (warm("ffd08a"), warm("f3bd78"), warm("ffe0ab"))


def tenant(face, floor, bay):
    """The same guest rooms are occupied at both levels of detail."""
    k = crc32(f"{face}/{floor}/{bay}".encode()) % 100
    return LAMPS[k % 3] if k < 22 else PANE


def opening(m, w, s, z, wide, high, paint, frame=True, sill=True):
    w.panel(s, z, wide, high, paint, .12)
    if m.detail and frame:
        w.panel(s, z-.12, wide+.3, high+.24, FRAME, .06)
        w.panel(s, z, .13, high, FRAME, .19)
    if m.detail and sill:
        w.box(s, z-.3, wide+.55, .36, .18, TRIM, .12)


def parapet(m, path, z, h, paint, t=.45):
    """Wall top behind each edge. Sides sit inside the facade planes."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, t, h, paint, -t/2)


def tower(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    m.sides(ring, -3.5, ring, ROOF, STUCCO)
    m.cap(ring, ROOF, GRAVEL)
    parapet(m, [(-1.4, S), (W, S)][::-1], ROOF, .35, STUCCO)
    parapet(m, [(-6, N), (W, N)], ROOF, .35, STUCCO)
    front = m.wall((W, N), (W, S))
    front.box(6.5, ROOF, 13.0, .5, 1.1, STUCCO, -.25)
    front.box(6.5, ROOF+.72, 13.1, .3, .28, TRIM, .15)

    # Three pairs of casements on every floor of the narrow Stockton front.
    bays = (3.1, 6.5, 9.9)
    for f in range(11):
        for i, s in enumerate(bays):
            opening(m, front, s, 37.7-PITCH*f, 1.95, 1.9, tenant(1, f, i))
    # The crown gathers three floors into tall, ornamented bays.
    for i, s in enumerate(bays):
        front.panel(s, 42.0, 2.45, 9.0, "b3a793", .06)
        for f in range(3):
            z = 42.4+PITCH*f
            front.panel(s, z, 1.85, 1.9, tenant(2, f, i), .12)
            if m.detail:
                front.panel(s, z, .13, 1.9, FRAME, .19)
                front.box(s, z-.24, 2.1, .3, .16, TRIM, .1)
        opening(m, front, s, 52.1, 1.6, 1.45, tenant(2, 4, i))
        if m.detail:
            for u in (-1.33, 1.33):
                front.box(s+u, 41.9, .22, .28, 9.2, TRIM, .1)
            front.box(s, 51.0, 2.9, .4, .34, TRIM, .14)
            front.box(s, 50.55, .55, .45, .95, TRIM, .2)
    if m.detail:
        # Small dark diamonds set in a diaper pattern on the crown piers.
        ink = "4a443d"
        for edge in (0, 13):
            for r in range(13):
                for c in ((.45, 1.25) if r % 2 else (.85,)):
                    s, z = abs(edge-c), 42.6+r*.72
                    front.model.quad(front.pt(s, z-.13, .07), front.pt(s+.13, z, .07),
                                     front.pt(s, z+.13, .07), front.pt(s-.13, z, .07), ink)
        for s in (4.8, 8.2):
            for r in range(7):
                z = 42.8+r*1.3
                front.model.quad(front.pt(s, z-.13, .07), front.pt(s+.13, z, .07),
                                 front.pt(s, z+.13, .07), front.pt(s-.13, z, .07), ink)

    # Projecting balcony belt with round corner bartizans.
    front.box(6.5, 40.1, 12.2, .8, .6, TRIM, .3)
    front.box(6.5, 40.7, 12.2, 1.0, 1.1, TRIM, .4)
    for y in (S+.75, N-.75):
        n = 14 if m.detail else 8
        m.column(W-.3, y, 39.9, 1.0, 1.95, TRIM, n)
        m.column(W-.2, y, 37.4, .12, 2.5, TRIM, n, upper=.92, cap=False)
        if m.detail:
            m.column(W-.3, y, 41.7, 1.12, .22, TRIM, n)
            m.column(W-.3, y, 39.9, 1.12, .25, TRIM, n)
    if m.detail:
        for i in range(17):
            front.box(1.7+i*.6, 39.85, .24, .6, .25, TRIM, .3)
        for s in (4.8, 8.2):
            front.box(s, 40.75, .75, .2, 1.1, TRIM, .95)
        for s in (3.1, 6.5, 9.9):
            front.panel(s, 41.0, 2.1, .45, "a99d89", .95)

    # Rooms look south across the lower roof. The Sutter side is a blank wall.
    side = m.wall((W, S), (E, S))
    for f in range(8):
        for i in range(6):
            s = 2.5+i*3.9
            z = 31.5+PITCH*f - (.0 if f < 4 else .1)
            if f == 0 and 9 < s < 21:
                continue             # behind the tent
            if z+1.7 < ROOF-.4:
                opening(m, side, s, z, 1.45, 1.7, tenant(3, f, i))
    back = m.wall((E, S), (E, N))
    for f in range(8):
        for i, s in enumerate((7.2, 10.4)):
            if f < 1 and i:
                continue
            opening(m, back, s, 28.4+PITCH*f, 1.2, 1.6, tenant(4, f, i))
    if m.detail:
        # Construction joints relieve the large north party wall.
        party = m.wall((E, N), (W, N))
        for z in (39.5, 43.9, 48.3, 52.7):
            party.panel(party.length/2, z, party.length, .13, "b5aa97", .05)

    # Lift and stair shaft at the inner corner.
    m.box(7.6, 1.5, WING, 3.3, 6.4, 53.7-WING, STUCCO, top=GRAVEL)


def crown(m):
    """Stepped roof storeys, flush with the north and east walls."""
    pent = [(-1.4, S), (E, S), (E, N), (-6, N), (-6, 5.6), (-1.4, 5.6)]
    m.prism(pent, ROOF, 59.65, STUCCO, cap=GRAVEL)
    m.box(-8.35, 10.55, ROOF, 4.7, 3.7, 2.9, STUCCO, top=GRAVEL)
    m.box(-11.5, 1.25, ROOF, 4.9, 3.7, 4.4, STUCCO, top=GRAVEL)
    grey = metal("a3a6a2")
    m.box(3.3, 10.6, 59.65, 1.1, 2.3, 2.75, grey)
    m.box(-4.5, 7.2, 59.65, 1.5, 1.3, 1.6, grey)
    m.box(-1.8, 7.2, 59.65, 1.5, 1.1, 1.5, grey)
    if m.detail:
        for x, y in ((.6, 6.6), (3.1, 4.3), (4.9, 5.1), (3.0, 2.2), (-.2, 1.0)):
            m.box(x, y, 59.65, .9, .8, .7, grey)
        glassy = m.wall((-1.4, 5.6), (-1.4, S))
        for i in range(3):
            glassy.panel(1.2+i*1.9, 56.0, 1.2, 1.5, PANE, .08)
        m.wall((-6, N), (-6, 5.6)).panel(5.2, 55.1, 1.0, 2.1, "6b675f", .08)
        for y in (3.6, 5.2, 6.8):
            m.box(-15.3, y, ROOF, 1.0, .9, .6, grey)


def wing(m):
    plan = [(WEST, S), (WEST, -10), (22.3, -10), (22.3, -7.5), (21.6, -7.5), (21.6, 5), (E, 5)]
    for a, b in zip(plan, plan[1:]):
        m.quad((*a, -5), (*b, -5), (*b, WING), (*a, WING), CREAM)
    m.cap(plan+[(E, S)], WING, DECK)
    parapet(m, plan[:4], WING, 1.1, CREAM)
    west, south = m.wall(plan[0], plan[1]), m.wall(plan[1], plan[2])
    east = m.wall(plan[4], plan[5])
    for w, extra in ((west, 1.0), (south, 1.0)):
        shift = .5 if w is west else -.25
        w.box(w.length/2+shift*.9, 27.55, w.length+extra*.9, 1.0, .55, TRIM, .5)
        w.box(w.length/2, 26.9, w.length+.3, .45, .65, TRIM, .2)
        w.box(w.length/2, 23.35, w.length+.3, .4, .35, TRIM, .18)
        w.box(w.length/2, 4.95, w.length+.3, .5, .45, TRIM, .22)
        if m.detail:
            n = round(w.length/1.05)
            for i in range(n):
                w.box((i+.5)*w.length/n, 27.2, .34, .75, .35, TRIM, .45)
    for face, w, count in ((5, west, 3), (6, south, 12)):
        step = w.length/count
        for f in range(7):
            z = 24.5-PITCH*f
            for i in range(count):
                s = (i+.5)*step
                opening(m, w, s, z, 1.6, 1.75, tenant(face, f, i))
                if m.detail and f in (1, 2):
                    w.box(s, z+1.8, .32, .25, .45, TRIM, .12)
        # Street level: shop windows between solid piers.
        for i in range(count):
            s = (i+.5)*step
            door = face == 6 and i in (8, 11)
            w.panel(s, .5, step-1.05, 3.5, "57524b" if door else PANE, .1)
            if not door:
                w.panel(s, 3.05, step-1.35, .7, LAMPS[i % 3], .16)
            if m.detail:
                w.panel(s, .5, .12, 3.5, metal("6f6250"), .22)
    for f in range(5):
        for i, s in enumerate((3.2, 8.2)):
            opening(m, east, s, 13.0+PITCH*f, 1.1, 1.5, tenant(7, f, i))

    # Tower ground floor and the hotel entrance, with a slim canopy.
    front = m.wall((W, N), (W, S))
    front.box(6.5, 4.95, 13.0, .4, .45, TRIM, .18)
    for i, s in enumerate((2.5, 6.5, 10.5)):
        front.panel(s, .9, 2.7, 3.2, PANE, .1)
        front.panel(s, 3.2, 2.3, .7, LAMPS[i], .16)
    front.box(6.5, 4.15, 4.2, 2.2, .3, metal("5c2f33"), 1.1)
    m.light(W-1.3, 5.9, 3.7, 6, "ffc88a")

    # Light court beside the Sutter Street neighbours.
    m.box(13.9, 6.55, -3.5, 15.3, 3.1, 7.5, "8f877b")


def terrace(m):
    """Raised east roof, plant and the peaked white event tent."""
    m.box(15.4, 1.55, WING, 12.2, 6.7, 3.0, CREAM, top=GRAVEL)
    m.box(19.9, -3.9, WING, 3.2, 4.2, 3.45, CREAM, top=GRAVEL)
    m.box(3.5, -3.7, WING, 3.2, 5.6, 2.35, CREAM, top=GRAVEL)
    grey = metal("a9aca8")
    m.box(11.6, -3.3, WING, 2.7, 2.2, 1.75, grey)
    m.box(15.0, -3.3, WING, 2.9, 2.2, 1.75, grey)
    m.column(7.8, -3.4, WING, 1.0, 2.6, metal("d2d2ca"), 14 if m.detail else 8)

    x0, x1, y0, y1 = -8.9, 1.6, -9.35, -.95
    eave, peak = 31.3, (-3.65, -5.15, 33.7)
    cloth = "f3f1ea"
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        # A slight sag makes the fabric read as a tent.
        c, d = (tuple((p+q*1.0)/2 for p, q in zip((*v, eave), peak)) for v in (a, b))
        c, d = (*c[:2], 32.35), (*d[:2], 32.35)
        m.quad((*a, eave), (*b, eave), d, c, cloth)
        m.tri(c, d, peak, cloth)
        w = m.wall(a, b)
        w.panel(w.length/2, eave-.45, w.length, .45, cloth, 0)
        w.panel(w.length/2, WING, w.length, 1.0, cloth, -.12)
        w.panel(w.length/2, WING+1.0, w.length, 1.7, glass("77858c"), -.2)
    for x in (x0+.1, (x0+x1)/2, x1-.1):
        for y in (y0+.1, y1-.1):
            m.box(x, y, WING, .2, .2, eave-WING, "f3f1ea", top=False, bottom=False)
    if m.detail:
        for i in range(4):
            a = along((x0, y0), (x1, y0), (i+.5)/4)
            m.box(a[0], y0-.02, 30.35, .28, .16, .28, lit("ffd9a0"))
        for x in (-16.5, -13.8, -11.1):
            m.box(x, -8.4, WING, 1.5, .7, .55, "8b7a63", top="5f7a4c")
            m.column(x, -5.2, WING, .5, .7, "d9d3c6", 8)
        for x in (12.2, 14.6, 17.0, 19.4):
            m.box(x, 1.7, 31.2, 1.1, 1.1, .5, grey)


def build(m):
    tower(m)
    crown(m)
    wing(m)
    terrace(m)
