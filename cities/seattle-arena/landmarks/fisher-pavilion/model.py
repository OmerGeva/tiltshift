"""Fisher Pavilion, 2002: an exhibition hall set into a slope under a public plaza.

The glazed front faces the South Fountain Lawn, on the positive Y side. Zero is
the paved terrace at the foot of that glass. Heights and extents follow the 2021
federal lidar. The real ground climbs about 7 m to meet the plaza on the south.
The map is flat, so the buried sides show here as plain concrete retaining walls.
"""
from art import glass, leaf, metal, warm

PLACE = dict(
    name="Fisher Pavilion",
    at=[-122.35215992, 47.62114966],
    angle=-.28,
    group="attraction",
    view=[-1, 3, 5, 18.95, 62, 154],
    detail=60,
    replace=[[[-40, -15.2], [33, -15.2], [33, 2.5], [37, 2.5], [37, 18.5], [24, 18.5], [24, 15.4],
              [-27, 15.4], [-27, 18.5], [-37, 18.5], [-37, 8.5], [-40, 8.5]]],
)

CONCRETE, SMOOTH, SHADE, JOINT = "b0aea6", "bdbab1", "96948d", "8b8982"
TREAD, PAVE, SEAM = "c2beb4", "cfc6b5", "bdb4a3"    # flat ground materials would fade into the lawn
STEEL = metal("a4aaab")
BLACK = metal("2b2d2e")
MULLION = "cdcabf"
PANE, LAMP, SKY = glass("46545a"), warm("5d6260"), "e3e2cf"
YELLOW = "d6a531"
CLAD = metal("6d7477")
EARTH, ROCK = "71794f", "b7b1a4"

MID = -1.35                            # centre of the glazed front
DOORS = [MID + 7.315 * (i - 2.5) for i in range(6)]
FRONT, GLASS = 15.4, 12.65             # overlook edge and the recessed glass
WEST, EAST = -29.6, 26.75              # ends of the overlook
SOFFIT, DECK = 6.0, 6.95


def plaza(y):
    """The plaza drains south, falling about 0.6 m."""
    return 6.8 + (y + 15.2) * .6 / 24.6


def joints(m, a, b, z0, z1, step=2.44):
    """Formwork lines on a cast concrete wall."""
    if not m.detail:
        return
    w = m.wall(a, b)
    n = max(1, round(w.length / step))
    for i in range(1, n):
        w.panel(w.length * i / n, z0, .035, z1 - z0, JOINT, .025)
    k = max(1, round((z1 - z0) / 2.44))
    for i in range(1, k):
        w.panel(w.length / 2, z0 + (z1 - z0) * i / k, w.length, .035, JOINT, .028)


def flight(m, x0, x1, y0, y1, z0, z1, n):
    """Solid stairs along X. The first tread is at x0, the last meets x1."""
    n = n if m.detail else max(3, n // 3)
    d = (x1 - x0) / n
    for i in range(n):
        m.box(x0 + d * (i + .5), (y0 + y1) / 2, 0, abs(d), y1 - y0, z0 + (z1 - z0) * (i + 1) / n,
              SHADE, top=TREAD, bottom=False)


def guard(m, a, b, za, zb=None, step=2.44, height=1.07):
    """Galvanized guardrail with taut cables."""
    zb = za if zb is None else zb
    n = max(1, round(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5 / step))
    n = n if m.detail else max(1, n // 3)
    at = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, za + (zb - za) * i / n)
          for i in range(n + 1)]
    for x, y, z in at:
        m.beam((x, y, z), (x, y, z + height), .045, STEEL, 4 if m.detail else 3)
    m.beam((*a, za + height), (*b, zb + height), .045, STEEL, 5 if m.detail else 3)
    for h in (.2, .37, .54, .71, .88) if m.detail else ():
        m.wire((*a, za + h), (*b, zb + h), .006, "8f9698")


def plaza_deck(m):
    """The roof of the hall, open to the public."""
    for x0, y0, x1, y1 in ((-34, -15.2, 31, -5.3), (-29, -5.3, 31, 2.5), (-29, 2.5, EAST, 9.4)):
        a, b = plaza(y0), plaza(y1)
        m.quad((x0, y0, a), (x1, y0, a), (x1, y1, b), (x0, y1, b), PAVE)
    if m.detail:
        # Wide paving joints, laid just above the slope.
        for i in range(1, 12):
            x = -29 + 60 * i / 12
            y = 9.4 if x < EAST else 2.5
            m.quad((x - .04, -14.9, plaza(-14.9) + .015), (x + .04, -14.9, plaza(-14.9) + .015),
                   (x + .04, y, plaza(y) + .015), (x - .04, y, plaza(y) + .015), SEAM)
        for y in (-10, -5, 0, 5):
            a, b = (-34 if y < -5.3 else -29), (31 if y < 2.5 else EAST)
            m.quad((a, y - .04, plaza(y) + .02), (b, y - .04, plaza(y) + .02),
                   (b, y + .04, plaza(y) + .02), (a, y + .04, plaza(y) + .02), SEAM)
    outline = [(-29, 9.4), (-29, -5.3), (-34, -5.3), (-34, -15.2), (31, -15.2), (31, 2.5), (EAST, 2.5), (EAST, 9.4)]
    for a, b in zip(outline, outline[1:]):
        m.quad((*a, 0), (*b, 0), (*b, plaza(b[1])), (*a, plaza(a[1])), CONCRETE)
    joints(m, (-34, -15.2), (31, -15.2), 0, 6.7)
    joints(m, (31, -15.2), (31, -6), 0, 6.7)
    # A low curb closes the south edge.
    m.box(-1.5, -15.05, 6.8, 65, .3, .3, SMOOTH, bottom=False)
    # Riser down to the overlook, with four short stairs and a ramp at each end.
    top = plaza(9.4)
    m.quad((EAST, 9.4, DECK), (-29, 9.4, DECK), (-29, 9.4, top), (EAST, 9.4, top), SHADE)
    gaps = [-12.4, -5.0, 2.2, 9.45]
    edges = [-24.2] + [g + s for g in gaps for s in (-1.1, 1.1)] + [17.2]
    for a, b in zip(edges[::2], edges[1::2]):
        m.box((a + b) / 2, 9.9, DECK, b - a, 1.0, top - DECK, SHADE, top=PAVE, bottom=False)
    for g in gaps if m.detail else ():
        for i in range(2):
            m.box(g, 9.4 + .33 * (2 - i) / 2, DECK + .16 * i, 2.2, .33 * (2 - i), .16, TREAD, bottom=False)
    for x0, x1 in ((-28.4, -24.2), (24.6, 17.2)):
        lo, hi = (x0, x1) if x0 < x1 else (x1, x0)
        zl, zh = (DECK, top) if x0 < x1 else (top, DECK)
        m.quad((lo, 9.4, zl + .01), (hi, 9.4, zh + .01), (hi, 10.4, zh + .01), (lo, 10.4, zl + .01), TREAD)
        m.quad((hi, 10.4, DECK), (lo, 10.4, DECK), (lo, 10.4, zl + .01), (hi, 10.4, zh + .01), SHADE)


def overlook(m):
    """The concrete deck that shelters the entrances."""
    m.box((WEST + EAST) / 2, (9.4 + FRONT) / 2, SOFFIT, EAST - WEST, FRONT - 9.4, DECK - SOFFIT, SMOOTH, top=PAVE)
    m.box((WEST + EAST) / 2, FRONT + .03, DECK - .38, EAST - WEST + .06, .1, .5, SMOOTH)
    guard(m, (WEST + .1, FRONT - .05), (EAST - .1, FRONT - .05), DECK + .1)
    guard(m, (WEST + .08, 9.6), (WEST + .08, FRONT - .05), DECK)
    guard(m, (EAST - .08, 9.6), (EAST - .08, FRONT - .05), DECK)
    if m.detail:
        for i in range(1, 8):
            m.box(MID + 7.315 * (i - 4), FRONT + .05, SOFFIT, .03, .1, DECK - SOFFIT + .12, JOINT)
    # Slender columns stand in pairs, one pair beside each entrance.
    for x in [MID + 7.315 * (i - 3.5) for i in range(8)]:
        for s in (-1.22, 1.22):
            m.column(x + s, 14.95, 0, .17, SOFFIT, SMOOTH, 10 if m.detail else 5, cap=False)
            if m.detail:
                m.beam((x + s, 15.5, 0), (x + s, 15.5, 6.35), .06, STEEL, 5)
                m.beam((x + s, 15.38, 6.4), (x + s, 15.68, 6.4), .13, STEEL, 6)


def bay(m, w, s, width, lit, cols=8):
    """One glass roll-up door below a fixed sash of the same grid."""
    pane = LAMP if lit else PANE
    w.panel(s, 0, width, SOFFIT, pane, 0)
    w.panel(s, 2.92, width, .2, BLACK, .05)
    for z in (.02, 2.8, 3.12, SOFFIT - .1):
        w.panel(s, z, width, .1, MULLION, .045)
    if not m.detail:
        for z in (1.45, 4.55):
            w.panel(s, z, width, .06, MULLION, .035)
        for i in (1, 2, 3):
            w.panel(s - width / 2 + width * i / 4, 0, .07, SOFFIT, MULLION, .03)
        return
    for i in range(cols + 1):
        w.panel(s - width / 2 + .03 + (width - .06) * i / cols, 0, .055, SOFFIT, MULLION, .035)
    for lo, hi in ((.1, 2.8), (3.2, SOFFIT - .1)):
        for i in range(1, 4):
            w.panel(s, lo + (hi - lo) * i / 4, width, .05, MULLION, .04)
    for side in (-1, 1):
        m.wire(w.pt(s, 3.2, .12), w.pt(s + side * width / 2, SOFFIT - .1, .12), .015, "303233")


def front(m):
    hall = (-28.4, 25.7)
    for x, a, b in ((hall[0], GLASS, 9.4), (hall[1], 9.4, GLASS)):
        m.quad((x, a, 0), (x, b, 0), (x, b, SOFFIT), (x, a, SOFFIT), CONCRETE)
    m.quad((hall[1], GLASS, 0), (hall[0], GLASS, 0), (hall[0], GLASS, SOFFIT), (hall[1], GLASS, SOFFIT), CONCRETE)
    w = m.wall((hall[1], GLASS + .05), (hall[0], GLASS + .05))
    at = lambda x: hall[1] - x
    # One tall room lies behind the glass. Some bays keep their blackout curtain drawn.
    lamps = (True, False, True, True, False, True, False)
    for i, lit in enumerate(lamps):
        bay(m, w, at(MID + 7.315 * (i - 3)), 4.88, lit)
    for i, x in enumerate(DOORS):
        s = at(x)
        w.panel(s, 0, 2.44, SOFFIT, BLACK, .03)
        for z, h in ((2.75, 1.35), (4.25, 1.6)):
            w.panel(s, z, 2.0, h, LAMP if i in (1, 2, 4) else PANE, .07)
        for side in (-1, 1):
            w.panel(s + side * .5, .3, .84, 2.1, LAMP if i in (1, 4) else PANE, .07)
            w.box(s + side * 1.2, 0, .12, .3, SOFFIT, BLACK, out=.1)
            if m.detail:
                w.panel(s + side * .5, 1.05, .84, .07, STEEL, .1)
    for x in (DOORS[1], DOORS[2], DOORS[4]):
        m.light(x, 14, 3.1, 4.5, "ffc27a")


def side_stairs(m):
    """Broad outdoor stairs at both ends, down from the upper grade."""
    # West: terrace, landing, then a short flight to the grade by the loading dock.
    flight(m, -21.7, -27, GLASS + .1, 18.5, 0, 3.15, 18)
    m.box(-30, 13.75, 0, 6, 9.5, 3.15, CONCRETE, top=TREAD, bottom=False)
    flight(m, -33, -36, 9, 18.5, 3.15, 4.35, 7)
    m.box(-36.5, 13.75, 0, 1, 9.5, 4.35, CONCRETE, top=TREAD, bottom=False)
    # East: the same, to a higher grade beside the elevator tower.
    flight(m, 18.9, 24.2, GLASS + .1, 18.5, 0, 3.15, 18)
    m.box(27.1, 13.1, 0, 5.8, 10.8, 3.15, CONCRETE, top=TREAD, bottom=False)
    flight(m, 30, 34, 7.7, 18.5, 3.15, 5.6, 14)
    m.box(35.5, 13.1, 0, 3, 10.8, 5.6, CONCRETE, top=TREAD, bottom=False)
    # Stepped cheek walls hold the planted banks.
    for x0, x1, z0, z1 in ((-21.5, -27, .45, 3.75), (18.7, 24.2, .45, 3.75), (30, 34, 3.75, 6.2), (-33, -36, 3.75, 4.95)):
        a, b = (x0, x1) if x0 < x1 else (x1, x0)
        za, zb = (z0, z1) if x0 < x1 else (z1, z0)
        for y, flip in ((18.8, False), (18.5, True)):
            p = [(b, y, 0), (a, y, 0), (a, y, za), (b, y, zb)]
            m.quad(*(p[::-1] if flip else p), SMOOTH)
        m.quad((a, 18.5, za), (b, 18.5, zb), (b, 18.8, zb), (a, 18.8, za), SMOOTH)
        x, z = (x0, z0)
        p = [(x, 18.5, 0), (x, 18.8, 0), (x, 18.8, z), (x, 18.5, z)]
        m.quad(*(p if x0 > x1 else p[::-1]), SMOOTH)
    m.box(-30, 18.65, 0, 6, .3, 3.75, SMOOTH, bottom=False)
    m.box(27.1, 18.65, 0, 5.8, .3, 3.75, SMOOTH, bottom=False)
    m.box(-36.5, 18.65, 0, 1, .3, 4.95, SMOOTH, bottom=False)
    m.box(35.5, 18.65, 0, 3, .3, 6.2, SMOOTH, bottom=False)
    for x0, x1, y, z0, z1 in ((-21.9, -27, 15.75, .15, 3.15), (19.1, 24.2, 15.75, .15, 3.15),
                              (30.2, 34, 13, 3.3, 5.6), (-33.2, -36, 13.7, 3.3, 4.35)):
        m.beam((x0, y, z0 + .9), (x1, y, z1 + .9), .04, STEEL, 4)
        for i in range(4 if m.detail else 2):
            t = i / (3 if m.detail else 1)
            x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
            m.beam((x, y, z - .1), (x, y, z + .9), .035, STEEL, 4)
    guard(m, (-36.9, 9), (-36.9, 18.5), 4.35)
    guard(m, (36.9, 7.8), (36.9, 18.5), 5.6)


def tower(m, x0, x1, y0, y1, top, core, base):
    """Two tall concrete planes with an elevator lobby set between them."""
    cx, cy, w = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0
    for y in (y0 + .25, y1 - .25):
        m.box(cx, y, 0, w, .5, top, CONCRETE, top=SMOOTH, bottom=False)
    m.box(cx, cy, 0, w - 1.4, y1 - y0 - 1, 12.0, CLAD, top="a7a59d", bottom=False)
    a, b, c, d = core
    m.box((a + b) / 2, (c + d) / 2, 12.0, b - a, d - c, top + .1 - 12.0, CLAD, top="9da1a1", bottom=False)
    for a, b, lo in (((x0, y0), (x1, y0), base[0]), ((x1, y1), (x0, y1), base[1])):
        joints(m, a, b, lo, top)
    return cx, cy


def canopy(m, x0, x1, y0, y1, z0, z1, posts, foot):
    """A tilted glass sheet on yellow steel, low at y0 beside the tower."""
    d = -1 if y1 < y0 else 1
    m.quad(*[(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)][::d], SKY)
    n = 7 if m.detail else 4
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        m.beam((x, y0, z0 - .1), (x, y1, z1 - .1), .065, YELLOW, 4)
    for t in (0, .25, .5, .75, 1) if m.detail else (0, 1):
        y, z = y0 + (y1 - y0) * t, z0 + (z1 - z0) * t
        m.beam((x0, y, z - .22), (x1, y, z - .22), .06, YELLOW, 4)
    y, z = y1 - d * .7, z1 - (z1 - z0) * .13 - .2
    for x in posts:
        m.beam((x, y, foot), (x, y, z), .11, YELLOW, 6 if m.detail else 4)
    m.light((x0 + x1) / 2, (y0 + y1) / 2, z0 - .6, 6, "ffd08c")


def towers(m):
    # Freight tower on the west, above the loading dock.
    m.box(-34.5, 4.35, 0, 11, 8.3, 4.75, CONCRETE, top="a5a39b", bottom=False)
    m.box(-34, 8.65, 0, 8.6, .35, 6.9, CONCRETE, top=SMOOTH, bottom=False)
    joints(m, (-40, 8.5), (-40, .2), 0, 4.7)
    tower(m, -40, -28, -5.3, .2, 14.7, (-38, -30.2, -4.2, -1.8), (5.3, 4.75))
    north, south = m.wall((-28, .2), (-40, .2)), m.wall((-40, -5.3), (-28, -5.3))
    north.panel(7.2, 4.75, 5.6, 3.1, BLACK, .04)
    south.panel(9.9, 7.05, 2.5, 2.6, CLAD, .04)
    if m.detail:
        for i in range(1, 7):
            north.panel(7.2, 4.75 + i * .44, 5.6, .04, "515658", .06)
        south.panel(9.9, 7.05, .05, 2.6, BLACK, .06)
    canopy(m, -38.3, -32, -5.4, -10.9, 12.55, 13.25, (-37.4, -33), 6)
    # Passenger tower on the east, with a lobby at each end.
    tower(m, 24.9, 36.9, 2.5, 7.7, 14.55, (27.4, 35.1, 3.3, 5.1), (7.2, 5.6))
    for a, b, z in (((25.6, 7.2), (25.6, 3.0), 7.25), ((36.2, 3.0), (36.2, 7.2), 5.7)):
        w = m.wall(a, b)
        w.panel(2.1, z, 3.7, 3.0, PANE, .04)
        w.panel(1.35, z + .1, 1.0, 2.2, LAMP, .07)
        for s in (.3, 1.95, 3.9) if m.detail else (1.95,):
            w.panel(s, z, .09, 3.0, BLACK, .09)
        w.panel(2.1, z + 2.4, 3.7, .1, BLACK, .1)
    canopy(m, 27.1, 35.1, 7.8, 13.6, 12.6, 13.4, (28.1, 34.1), 3.15)


def plaza_steps(m):
    """Shallow stairs from the sidewalks up to the plaza corners."""
    n = 10 if m.detail else 4
    for i in range(n):
        z = 5.25 + 1.6 * (i + .5) / n
        m.box(-37.6 + 3.6 * (i + .5) / n, -10.25, 0, 3.6 / n, 9.9, z, CONCRETE, top=TREAD, bottom=False)
    for i in range(4 if m.detail else 2):
        k = 4 if m.detail else 2
        m.box(33 - 2 * (i + .5) / k, -1.75, 0, 2 / k, 8.5, 6.2 + .8 * (i + .5) / k, CONCRETE, top=TREAD, bottom=False)
    guard(m, (-28.9, .4), (-28.9, 9.2), plaza(1), plaza(9))


def banks(m):
    """Planted slopes with boulders, outside the two stairs."""
    for side, inner, far, high in ((-1, -22, -37, 2.9), (1, 19, 37, 3.4)):
        lift = [(inner, .1), (inner + side * 5, high * .8), (far, high)]
        for (a, za), (b, zb) in zip(lift, lift[1:]):
            p = [(a, 18.8, za), (b, 18.8, zb), (b - side * (1.6 if b == far else 0), 24.2, .06),
                 (a + side * (1.6 if a == inner else 0), 24.2, .06)]
            m.quad(*(p[::-1] if side > 0 else p), EARTH)
        p = [(far, 18.8, 0), (far, 18.8, high), (far - side * 1.6, 24.2, .06)]
        m.tri(*(p if side < 0 else p[::-1]), EARTH)
        for i in range(26 if m.detail else 8):
            u = (i * .618 + .13) % 1
            v = (i * .414 + .2) % 1
            x, y = inner + side * (2.6 + 10.8 * u), 19.4 + 3.6 * v
            t = min(1, abs(x - inner) / 5) * (.8 if abs(x - inner) < 5 else .95)
            z = high * t * (1 - (y - 18.8) / 5.4)
            if i % 3:
                m.ellipsoid(x, y, z + .15, .75 + .3 * v, .7, .5 + .3 * u, leaf(("5f7a48", "71854c", "4f6b45")[i % 3]),
                            7 if m.detail else 5, 4 if m.detail else 3)
            else:
                m.ellipsoid(x, y, z + .1, .8 + .3 * u, .6, .45, ROCK, 5, 3, i)


def build(m):
    plaza_deck(m)
    overlook(m)
    front(m)
    side_stairs(m)
    towers(m)
    plaza_steps(m)
    banks(m)
