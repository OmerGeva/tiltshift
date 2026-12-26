"""Wakefield House, Ballard Estate, with the Britannia and Company cafe front.

The frame looks at Sprott Road on the negative Y side. +X runs south towards
the junction, where a round corner turns into Narottam Morarji Marg. Plan
extents follow one machine-inferred footprint. Heights are estimates from
floor counts.
"""
from math import cos, hypot, pi, radians, sin

from art import ashlar, glass, metal, warm

# The oblique frontage, the corner drum and the back of the wedge.
R = 5.5
CX, CY = 16.35, -7.5
A0, A1 = -90, 38.66
WEST, FRONT, BACK = -15.6, -13.0, 15.4
STEPS = 12


def outline(inset=0):
    """The convex plan, moved in (or out, if negative) by a distance."""
    ring = [(WEST, FRONT), (CX, FRONT)]
    for i in range(1, STEPS + 1):
        a = radians(A0 + (A1 - A0) * i / STEPS)
        ring.append((CX + R * cos(a), CY + R * sin(a)))
    ring += [(5.1, BACK), (-11.6, BACK), (WEST, 12.2)]
    if not inset:
        return ring
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        n = []
        for q, r in ((a, p), (p, b)):
            d = hypot(r[0] - q[0], r[1] - q[1])
            n.append((-(r[1] - q[1]) / d, (r[0] - q[0]) / d))
        k = inset / (1 + n[0][0] * n[1][0] + n[0][1] * n[1][1])
        out.append((p[0] + k * (n[0][0] + n[1][0]), p[1] + k * (n[0][1] + n[1][1])))
    return out


PLAN = outline()
CANOPY = (-15.9, -6.3, 2.45)      # west end, east end, projection

PLACE = dict(
    name="Britannia and Company, Wakefield House",
    at=[72.84044437, 18.93441644],
    angle=258,
    group="attraction",
    view=[3, -5, 9, 20.05, 62, 58],
    replace=[[list(p) for p in PLAN]],
    lot=dict(
        ground=[[-16.0, -15.9], [-5.8, -15.9], [-5.8, -14.0], [17.0, -14.0], [21.3, -12.2],
                [22.9, -8.0], [21.6, -3.6], [5.3, 15.6], [-11.7, 15.6], [-15.8, 12.3]],
        surface="plaza",
    ),
)

STONE = ashlar("a98d68")          # buff-brown Malad stone
BASE = ashlar("bda781")           # painted rusticated ground floor
DRUM = ashlar("d8c59f")           # paler dressed stone at the corner
TRIM = "d3c3a0"
LEDGE = "b5a484"
JOINT = "927b5a"
DECK = "8d887e"
IRON = metal("2c2d2e")
PANE = glass("34424a")
LAMP = warm("4a4b45")
SIGN = "a8483f"
POST = "e6e2da"

G, F1, F2, F3 = 0, 5.6, 10.0, 14.2
TOP, RAIL, ATTIC = 17.8, 18.7, 21.0
FLOORS = [(F1, 1.25, 2.95), (F2, 1.2, 2.55), (F3 + .15, 1.15, 2.0)]


def occupied(face, floor, bay):
    """The same rooms are lit at both detail levels."""
    return (face * 37 + floor * 53 + bay * 29 + bay * bay * 11 + floor * bay * 7) % 9 < 2


def band(m, z, h, out, tint, under=True):
    ring = outline(-out)
    m.sides(ring, z, ring, z + h, tint)
    m.cap(ring, z + h, tint, [PLAN[::-1]])
    if under:
        m.quad((WEST - out, FRONT, z), (CX, FRONT, z), (CX, FRONT - out, z),
               (WEST - out, FRONT - out, z), tint)
        for i in range(1, STEPS + 2):
            a, b, c, d = PLAN[i], PLAN[i + 1], ring[i + 1], ring[i]
            m.quad((*a, z), (*b, z), (*c, z), (*d, z), tint)


def sash(m, w, s, z, width, h, lit, hood=False):
    pane = LAMP if lit else PANE
    if not m.detail:
        w.panel(s, z, width, h, pane, .06)
        return
    w.panel(s, z - .08, width + .36, h + .26, TRIM, .04)
    w.panel(s, z, width, h, pane, .08)
    w.panel(s, z, .07, h, TRIM, .11)
    w.panel(s, z + h * .72, width, .08, TRIM, .11)
    w.box(s, z - .2, width + .5, .3, .13, LEDGE, .1)
    if hood:
        w.box(s, z + h + .16, width + .6, .4, .15, TRIM, .12)


def arch(m, w, s, lit, width=2.4, h=4.35):
    n = 10 if m.detail else 5
    w.arch(s, .1, width + .56, h + .2, TRIM, .05, n)
    w.arch(s, .1, width, h, LAMP if lit else PANE, .09, n)
    if m.detail:
        spring = .1 + h - width / 2
        w.panel(s, spring - .1, width, .16, IRON, .13)
        for k in (-1, 1):
            w.box(s + k * (width / 2 + .3), spring - .16, .62, .28, .2, LEDGE, .06)
        # Plain radiating bars stand in for the wrought fanlight.
        for a in (pi / 4, pi / 2, 3 * pi / 4):
            c, d, r = cos(a), sin(a), width / 2
            m.quad(w.pt(s + .03 * d, spring - .03 * c, .13),
                   w.pt(s + r * c + .03 * d, spring + r * d - .03 * c, .13),
                   w.pt(s + r * c - .03 * d, spring + r * d + .03 * c, .13),
                   w.pt(s - .03 * d, spring + .03 * c, .13), IRON)
        w.panel(s - width / 6, .1, .06, spring - .1, IRON, .13)
        w.panel(s + width / 6, .1, .06, spring - .1, IRON, .13)
        w.box(s, h + .22, .34, .3, .5, TRIM, .08)


def balcony(m, w, s, z, length, depth=.95):
    w.box(s, z - .22, length, depth, .24, LEDGE, depth / 2)
    if not m.detail:
        w.panel(s, z + .86, length, .09, IRON, depth - .06)
        return
    n = max(2, round(length / 1.8))
    for i in range(n + 1):
        t = s - length / 2 + .25 + (length - .5) * i / n
        w.box(t, z - .66, .26, depth * .72, .44, LEDGE, depth * .36)
    edge = depth - .07
    a, b = s - length / 2 + .05, s + length / 2 - .05
    for h in (.12, .92):
        m.beam(w.pt(a, z + h, edge), w.pt(b, z + h, edge), .032, IRON, 3)
        for t in (a, b):
            m.beam(w.pt(t, z + h, 0), w.pt(t, z + h, edge), .032, IRON, 3)
    count = round(length / .34)
    for i in range(count + 1):
        w.panel(a + (b - a) * i / count, z + .1, .035, .82, IRON, edge)


def drum_wall(m, degrees):
    """A flat tangent for one window on the round corner."""
    a = radians(degrees)
    x, y, tx, ty = CX + R * cos(a), CY + R * sin(a), -sin(a), cos(a)
    return m.wall((x - tx, y - ty), (x + tx, y + ty))


def drum(m):
    middle = (A0 + A1) / 2
    for floor, (z, width, h) in enumerate(FLOORS):
        for i, d in enumerate((-46, 0, 46)):
            tall = i == 1 and floor < 2
            sash(m, drum_wall(m, middle + d), 1, z + (.12 if tall else .75),
                 1.25, h + .2 if tall else h - .45, occupied(5, floor, i), floor < 2)
    for i, d in enumerate((-44, 44)):
        sash(m, drum_wall(m, middle + d), 1, 1.35, 1.25, 2.6, i == 1)
    arch(m, drum_wall(m, middle), 1, True, 1.9, 4.0)
    # Two curved balconies, stacked over the corner door.
    for z in (F1, F2):
        n = 8 if m.detail else 5
        def at(i, r):
            a = radians(middle - 34 + 68 * i / n)
            return CX + r * cos(a), CY + r * sin(a)
        outer = [at(i, R + 1.05) for i in range(n + 1)]
        inner = [at(i, R - .1) for i in range(n, -1, -1)]
        m.prism(outer + inner, z - .22, z + .03, LEDGE, bottom=True)
        for i in range(n):
            p, q = at(i, R + .98), at(i + 1, R + .98)
            if m.detail:
                for h in (.12, .92):
                    m.beam((*p, z + h), (*q, z + h), .032, IRON, 3)
                w = m.wall(p, q)
                for k in range(3):
                    w.panel(w.length * k / 3, z + .1, .035, .82, IRON, 0)
            else:
                m.wall(p, q).panel(hypot(q[0] - p[0], q[1] - p[1]) / 2, z + .86,
                                   hypot(q[0] - p[0], q[1] - p[1]), .09, IRON, 0)
        for i in (0, n):
            p, q = at(i, R), at(i, R + .98)
            m.beam((*p, z + .92), (*q, z + .92), .032, IRON, 3)


def street(m, w, face, bays, pavilions):
    """Arcade below, tall balcony windows above, a plainer upper floor."""
    pitch = w.length / bays
    for i in range(bays):
        s = pitch * (i + .5)
        arch(m, w, s, i < 2 if face == 0 else i in (1, 4))
        for floor, (z, width, h) in enumerate(FLOORS):
            door = floor < 2 and any(a <= i <= b for a, b in pavilions)
            sash(m, w, s, z + (.1 if door else .8), width, h if door else h - .6,
                 occupied(face, floor, i), floor < 2)
    for a, b in pavilions:
        middle = pitch * (a + b + 1) / 2
        balcony(m, w, middle, F1 + .22, pitch * (b - a + 1) - .3)
        balcony(m, w, middle, F2 + .1, pitch * (b - a + 1) - 1.3)
    if m.detail:
        # Coursing on the piers between the arches.
        for i in range(bays + 1):
            for k in range(6):
                near = .6 if 0 < i < bays else .3
                s = min(max(pitch * i, .3), w.length - .3)
                w.panel(s, .8 + k * .42, near - .04, .045, JOINT, .025)
        # Rain pipes mark the pavilion joints, as they do on the street.
        for i in (pavilions[0][1] + 1, pavilions[-1][0]):
            w.box(pitch * i, .3, .13, .13, F3 - .5, "5c5448", .1)


def plain(m, w, face, bays):
    pitch = w.length / bays
    for i in range(bays):
        for floor, (z, width, h) in enumerate([(1.2, 1.2, 2.4)] + FLOORS):
            sash(m, w, pitch * (i + .5), z + .8 * (floor > 0), 1.15, min(h - .6, 2.1),
                 occupied(face, floor, i))


def cafe(m):
    """Corrugated street canopy with a blank painted fascia."""
    a, b, d = CANOPY
    y = FRONT - d
    m.box((a + b) / 2, y, 3.55, b - a, .1, 1.3, SIGN)
    for x in (a, b):
        m.box(x, FRONT - d / 2, 3.55, .1, d - .1, 1.3, SIGN)
    m.quad((a - .15, y - .2, 4.88), (b + .15, y - .2, 4.88),
           (b + .15, FRONT, 5.2), (a - .15, FRONT, 5.2), "75594b")
    m.quad((a, FRONT, 4.8), (b, FRONT, 4.8), (b, y, 4.8), (a, y, 4.8), "6d655a")
    for x in (a + .1, (a + b) / 2, b - .1):
        m.box(x, y + .1, 0, .16, .16, 3.55, POST)
    m.light((a + b) / 2, FRONT - 1.2, 3.2, 4.5, "ffc27d")
    if m.detail:
        for i in range(25):
            x = a + (b - a) * i / 24
            m.quad((x - .06, y - .2, 4.92), (x + .06, y - .2, 4.92),
                   (x + .06, FRONT, 5.24), (x - .06, FRONT, 5.24), "8d6e5d")
        for x in (-14.9, -11.4, -7.8):
            m.box(x, FRONT - .1, 1.1, .85, .06, 1.15, "ddd3c0")


def roof(m):
    inner = outline(.38)
    m.cap(inner, TOP, DECK)
    m.sides(inner[::-1], TOP, inner[::-1], RAIL, LEDGE)
    m.cap(PLAN, RAIL, TRIM, [inner[::-1]])
    # The top floor stands back behind the parapet.
    upper = outline(3.3)
    m.prism(upper, TOP, ATTIC, STONE, cap=DECK)
    walls = m.walls(upper)
    for face, k, bays in ((0, 0, 8), (1, STEPS + 1, 6)):
        w = walls[k]
        for i in range(bays):
            w.panel(w.length * (i + .5) / bays, TOP + .75, 1.1, 1.55,
                    LAMP if occupied(face + 7, 4, i) else PANE, .06)
    # Generic stair head and water tanks. Their positions are estimates.
    m.box(-7.5, 6.2, ATTIC, 4.6, 3.6, 2.2, STONE, top=DECK)
    m.box(1.6, 5.4, ATTIC, 3.0, 2.4, 1.5, "b9b4a8")
    if m.detail:
        ring = outline(3.1)
        m.prism(ring, ATTIC - .18, ATTIC + .03, LEDGE, cap=DECK)
        m.box(-7.5, 4.36, ATTIC, .95, .06, 1.9, "4b463e")
        for x, y in ((-11.4, -7.5), (-3.2, -7.8), (5.2, -7.4), (9.5, -4.6)):
            m.box(x, y, ATTIC + .03, 1.1, .7, .8, "c9c9c4")


def build(m):
    ring = PLAN
    # Ground floor and upper shaft. The drum is dressed in paler stone.
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        round_part = 1 <= i <= STEPS
        m.quad((*a, 0), (*b, 0), (*b, F1), (*a, F1), BASE)
        m.quad((*a, F1), (*b, F1), (*b, RAIL), (*a, RAIL), DRUM if round_part else STONE)
    band(m, F1 - .3, .38, .32, LEDGE)
    band(m, F3 - .32, .42, .62, TRIM)
    band(m, RAIL - .95, .22, .28, TRIM, m.detail)
    if m.detail:
        band(m, 0, .62, .1, LEDGE, False)
        band(m, F2 - .2, .16, .12, LEDGE, False)
    walls = m.walls(ring)
    front, side, north = walls[0], walls[STEPS + 1], walls[-1]
    if m.detail:
        for w in (front, side):
            n = round(w.length / .9)
            for i in range(n):
                w.box(w.length * (i + .5) / n, F3 - .62, .24, .44, .3, TRIM, .2)
    street(m, front, 0, 9, [(0, 2), (6, 8)])
    street(m, side, 1, 7, [(2, 4)])
    drum(m)
    plain(m, north, 2, 6)
    plain(m, walls[STEPS + 2], 3, 4)
    cafe(m)
    roof(m)
