"""National Constitution Center, 525 Arch Street, Philadelphia.

Local axes follow the building, with Arch Street on the negative Y side. Zero
is the sidewalk on 6th Street and the podium is 1.1 m above it. Outlines and
heights follow the 2015 federal lidar. The stone carries no lettering.
"""
from math import hypot

from art import Wall, clear_glass, glass, metal, warm

ROOF = [(-45, -49.6), (40.3, -49.6), (32.3, -31.2), (32.3, 28.7), (33.7, 32), (34.5, 36), (34.5, 39.6),
        (33.8, 44), (32.3, 48.7), (32.3, 66.7), (-33.6, 66.7), (-22.4, 45.2), (-20.6, 45.2), (-21.1, 40),
        (-21, 35), (-19.9, 30), (-17.8, 25), (-14.4, 20), (-9.6, 15.6), (-23.8, -14.4), (-45, -14.4)]
TERRACE = [(-43.5, -98.4), (-35.1, -98.4), (-10.5, -49.8), (-10.5, -40.8), (-25.2, -40.8),
           (-28, -35.5), (-43.5, -35.5)]
PORTAL = [(-45, -109.3), (-40, -109.3), (-34.6, -98.4), (-45, -98.4)]

PLACE = dict(
    name="National Constitution Center",
    at=[-75.14904141, 39.95375508],
    angle=-9.5,
    group="attraction",
    view=[-3, -30, 7, 18.0, 64, 22],
    detail=60,
    replace=[ROOF, [(-45, -109.3), (-40, -109.3), (-10.5, -49.8), (-45, -49.8)]],
    lot=dict(ground=[[-46, -110.3], [-39.2, -110.3], [-10.4, -53], [25, -53], [25, -50.6], [41.3, -50.6],
                     [32.9, -31], [32.9, 28.5], [35.1, 36], [35.1, 40], [32.9, 49], [32.9, 67.7], [-35.2, 67.7],
                     [-23, 44.2], [-22.1, 40], [-22, 34.8], [-18.7, 24.5], [-11, 15.5], [-24.4, -13.4],
                     [-46, -13.4]], surface="plaza"),
)

STONE = "d9cdb8"
JOINT = "c3b7a1"
SMOOTH = "ddd2be"
PANEL = "e6dcc9"
BAND = "aab0b3"
GRANITE = "b4b7b7"
PAVING = "b9b7b0"
SOFFIT = "cdc8bd"
DECK = "dedbd2"
TERRAZZO = "c6c1b5"
FRAME = metal("4c5357")
STEEL = metal("9aa1a4")
PANE = glass("405660")
LAMP = warm("405660")               # the same glass by day, lit at night
CLEAR = clear_glass("a9c4c8")
GLOBE = warm("eee4cb")
UNIT = metal("b8bbb8")

FLOOR = 1.1                         # podium
TERR = 6.05                         # terrace and balconies
SOFF = 13.1
DECKZ = 15.1
TOP = 15.4
COURSE = 1.62                       # one limestone panel and its granite band


def under(m, ring, z, tint):
    """A ceiling, seen from below."""
    n = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[n:] = [(a, c, b, t) for a, b, c, t in m.faces[n:]]


def stone(m, a, b, z0, z1, tint=STONE):
    """A limestone wall with its horizontal granite bands."""
    w = Wall(m, a, b)
    w.panel(w.length / 2, z0, w.length, z1 - z0, tint, 0)
    z = FLOOR + COURSE
    while z < z1 - .3:
        if z > z0 + .05:
            w.panel(w.length / 2, z, w.length, .21, BAND, .035)
        z += COURSE
    if m.detail and z1 - z0 > 1:
        n = round(w.length / 2.05)
        for i in range(1, n):       # every second panel joint
            w.panel(w.length * i / n, z0, .06, z1 - z0, JOINT, .02)
    return w


def plinth(m, a, b, top=FLOOR):
    w = Wall(m, a, b)
    w.panel(w.length / 2, 0, w.length, top, GRANITE, .06)
    return w


def glazing(m, w, s0, s1, z0, z1, n, lights=(), rails=(), out=.05):
    """A sheet of glass with lit rooms. Mullions only appear up close."""
    step = (s1 - s0) / n
    w.panel((s0 + s1) / 2, z0, s1 - s0, z1 - z0, PANE, out)
    for i in lights:
        w.panel(s0 + step * (i + .5), z0 + .25, step * .84, (z1 - z0) * .62, LAMP, out + .03)
    if m.detail:
        for i in range(n + 1):
            w.panel(s0 + step * i, z0, .11, z1 - z0, FRAME, out + .07)
        for z in rails:
            w.panel((s0 + s1) / 2, z, s1 - s0, .1, FRAME, out + .06)


def parapet(m, ring, inner, deck, top, holes=()):
    m.cap(inner, deck, DECK, holes)
    m.cap(ring, top, SMOOTH, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, SMOOTH)


def inset(ring, d):
    """Move each edge of a counterclockwise ring inward."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        l1, l2 = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        a, b = ((p[1]-q[1])/l1, (q[0]-p[0])/l1), ((q[1]-r[1])/l2, (r[0]-q[0])/l2)
        k = d / (1 + a[0]*b[0] + a[1]*b[1])
        out.append((q[0] + k*(a[0]+b[0]), q[1] + k*(a[1]+b[1])))
    return out


def rail(m, path, z):
    """Glass guard with a steel top rail."""
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        w = Wall(m, a, b)
        w.panel(w.length / 2, z, w.length, .98, CLEAR, 0)
        m.beam((*a, z + 1.02), (*b, z + 1.02), .045, STEEL, 4)


def roof(m):
    court = [(-31.7, 65.9), (-21.9, 46.9), (-21, 46.9), (-21, 65.9)]
    well = [(23.9, -48.6), (30.1, -48.6), (27.4, -43.1)]
    m.sides(ROOF, SOFF, ROOF, TOP, STONE)
    for a, b in zip(ROOF, ROOF[1:] + ROOF[:1]):
        w = Wall(m, a, b)
        w.panel(w.length / 2, SOFF, w.length, .21, BAND, .035)
    parapet(m, ROOF, inset(ROOF, .45), DECKZ, TOP, [court[::-1], well[::-1]])

    # Soffits of the porch, the passage and the west balcony.
    under(m, [(-45, -49.6), (23.6, -49.6), (32.3, -31.2), (32.3, -18.7), (21.7, -40.8), (-25.2, -40.8),
              (-28, -35.5), (-41.5, -35.5), (-45, -41)], SOFF, SOFFIT)
    under(m, [(-9.6, 15.6), (-23.8, -14.4), (-19.4, -15.6), (-5.1, 13)], SOFF, SOFFIT)

    # Triangular light well above the southeast wall.
    m.sides(well[::-1], 13.4, well[::-1], DECKZ, SMOOTH)
    m.cap(well, 13.4, PANE)

    # Open plant court behind the northwest wall.
    m.sides(court[::-1], 10.7, court[::-1], DECKZ, SMOOTH)
    m.cap(court, 10.7, "8d8f8c")
    m.box(-24.6, 63.3, 10.7, 4.2, 2.4, 2.5, UNIT, bottom=False)
    m.box(-22.4, 62.5, 10.7, 1.3, 4.8, 1.5, UNIT, bottom=False)
    for i in range(6 if m.detail else 3):
        y = 55.3 + i * (4.6 / (5 if m.detail else 2))
        x = -31.7 + (65.9 - y) * 9.8 / 19
        m.box((x - 21) / 2, y, 14.75, -21 - x, .26, .3, STEEL)
    if m.detail:
        for x in (-25, -23):
            m.box(x, 57.6, 14.7, .22, 5, .28, STEEL)

    for x, y, w, d, h in ((-34, -37.5, 2.9, 2.3, 1.2), (-26.5, -30.2, 2, 2.6, 1.3), (-22.3, -40.7, 1.2, 1.7, .9),
                          (26.2, 13.7, 2.4, 3, 1.3)):
        m.box(x, y, DECKZ, w, d, h, UNIT, bottom=False)
        if m.detail:
            m.box(x, y, DECKZ + h, w * .6, d * .6, .18, STEEL, bottom=False)


def lantern(m):
    """The raised roof of the hall, with four triangular skylights."""
    ring = [(-6.5, -40.9), (19.5, -40.9), (7.25, -14.6), (19.4, 11), (-6.1, 11.2), (-19.4, -15.6)]
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        w = Wall(m, a, b)
        w.panel(w.length / 2, DECKZ, w.length, 5.2, STONE, 0)
        for z in (15.85, 19.6) if i == 0 else (15.85, 17.4, 19.6):
            w.panel(w.length / 2, z, w.length, .21, BAND, .035)
        if i == 0:                  # blank sign panel
            w.panel(w.length / 2 + .3, 16.7, 21.4, 2.1, PANEL, .06)
    parapet(m, ring, inset(ring, .4), 20, 20.3)
    for x, y, s in ((6.5, 1.95, 1), (-6.3, -5.85, -1), (-6.3, -23.85, 1), (6.6, -31.45, -1)):
        base = [(x - 5.6*s, y - 4.15*s), (x + 5.6*s, y - 4.15*s), (x, y + 8.15*s)]
        curb = [(x + (a-x)*1.05, y + (b-y)*1.05) for a, b in base]
        m.prism(curb, 20, 20.3, SMOOTH)
        tip = (x, y, 22.52)
        for j, (a, b) in enumerate(zip(base, base[1:] + base[:1])):
            m.tri((*a, 20.32), (*b, 20.32), tip, PANE)

            def at(u, v, lift=.05):
                p = [a[k] + (b[k]-a[k])*u for k in (0, 1)]
                return (p[0] + (x-p[0])*v, p[1] + (y-p[1])*v, 20.32 + 2.2*v + lift)
            for u, v in ((.2, 0), (.4, .25)) if (j + (s > 0)) % 2 else ((.6, 0),):
                m.quad(at(u, v), at(u + .2, v), at(u + .2, v + .25), at(u, v + .25), LAMP)
            m.beam((*a, 20.36), tip, .1, STEEL, 4)
            if m.detail:
                for v in (.25, .5, .75):
                    m.beam(at(0, v), at(1, v), .04, STEEL, 3)
                for u in (.2, .4, .6, .8):
                    m.beam(at(u, 0), at(u, 1), .035, STEEL, 3)


def south(m):
    """The glazed hall front below the deep porch, and its balcony."""
    y = -40.8
    podium = [(-10.5, -49.8), (23.6, -49.6), (32.3, -31.2), (32.3, -18.7), (21.7, y), (-10.5, y)]
    m.prism(podium, 0, FLOOR, GRANITE, PAVING)
    for i in range(3):
        m.box(6.8, -50.2 - i, 0, 34.2, 1, FLOOR - .28 * (i + 1), GRANITE, bottom=False, top=PAVING)

    w = stone(m, (-10.5, y), (-6.5, y), TERR, SOFF)
    stone(m, (-12.5, y), (-10.5, y), TERR, SOFF)
    w = Wall(m, (-6.5, y), (21.7, y))
    glazing(m, w, 0, w.length, TERR + .1, SOFF, 11, (1, 2, 4, 7, 8), (7.2,))
    low = Wall(m, (-10.5, y), (21.7, y))
    low.panel(low.length / 2, FLOOR, low.length, TERR - FLOOR, STONE, 0)
    for u0, u1, n, on in ((-3.75, 2.2, 3, (1,)), (3.65, 11.7, 4, (1, 2)), (13, 18.9, 3, (0,))):
        glazing(m, low, u0 + 10.5, u1 + 10.5, FLOOR, 4.6, n, on, (3.5,))
        m.light((u0 + u1) / 2, y - 2.4, FLOOR + .1, 5.5, "ffd9a0")
    for u, d in ((-5.1, 2.7), (2.92, 1.45), (12.35, 1.3), (20.1, 2.4)):
        m.box(u, y - .9, FLOOR, d, 1.8, 3.5, STONE, bottom=False, top=False)
    slab = [(-10.5, y - 1.8), (21, y - 1.8), (21.7, y), (-10.5, y)]
    m.prism(slab, 4.6, TERR, STONE, TERRAZZO, bottom=True)
    if m.detail:
        for u in (-.8, 7.7, 16):    # benches along the lawn
            m.box(u, -47.6, FLOOR, 6, .7, .45, GRANITE, bottom=False)
    rail(m, [(-10.5, y - 1.7), (21, y - 1.7)], TERR)

    # The angled hall wall that leads through to 5th Street.
    w = stone(m, (21.7, y), (32.3, -18.7), FLOOR, SOFF)
    for s in (13.2, 15.6, 18, 20.4):
        w.panel(s, FLOOR, 1.1, 2.7, PANE, .06)
    m.light(27.5, -33.5, FLOOR + .1, 5, "ffd9a0")

    # The tall blank wall that carries the southeast corner.
    ring = [(23.6, -49.6), (40.3, -49.6), (32.3, -31.2)]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        plinth(m, a, b)
        stone(m, a, b, FLOOR, SOFF)

    # Offices recessed behind the terrace.
    stone(m, (-45, -41), (-41.5, -35.5), TERR, SOFF)
    w = Wall(m, (-41.5, -35.5), (-28, -35.5))
    glazing(m, w, 0, w.length, TERR, 12.6, 8, (1, 2, 6), (9.2,))
    w.panel(w.length / 2, 12.6, w.length, .5, SMOOTH, .05)
    stone(m, (-28, -35.5), (-25.2, y), TERR, SOFF)
    w = stone(m, (-25.2, y), (-12.5, y), TERR, SOFF)
    glazing(m, w, .5, 12.2, 9.5, 12.7, 6, (0, 3))
    glazing(m, w, 1.6, 12.2, TERR, 8.3, 5, (2,))


def shell(m):
    """The remaining walls, counterclockwise from the east passage."""
    path = [(32.3, -18.7)] + ROOF[3:9]
    for a, b in zip(path, path[1:]):
        plinth(m, a, b)
        stone(m, a, b, FLOOR, SOFF)

    # East loggia and the ribbon window on Race Street.
    def recess(a, b, s0, s1, z0, z1, depth, n, on):
        plinth(m, a, b)
        w = Wall(m, a, b)
        for lo, hi, p, q in ((0, w.length, FLOOR, z0), (0, w.length, z1, SOFF),
                             (0, s0, z0, z1), (s1, w.length, z0, z1)):
            if hi - lo > .05:
                stone(m, w.xy(lo), w.xy(hi), p, q)
        glazing(m, w, s0, s1, z0, z1, n, on, out=-depth)
        for z in (z0, z1):
            m.quad(w.pt(s0, z), w.pt(s1, z), w.pt(s1, z, -depth), w.pt(s0, z, -depth), SOFFIT)
        for s in (s0, s1):
            m.quad(w.pt(s, z0), w.pt(s, z0, -depth), w.pt(s, z1, -depth), w.pt(s, z1), SMOOTH)
        return w
    recess((32.3, 48.7), (32.3, 66.7), .6, 11.8, 6, 11.4, 1.95, 6, (1, 4))
    recess((32.3, 66.7), (-33.6, 66.7), 1.2, 38.3, 6, 8.6, .8, 18, (2, 3, 7, 12, 15))

    path = ROOF[10:19]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        plinth(m, a, b)
        stone(m, a, b, FLOOR, SOFF)
    m.prism([(-22.4, 45.2), (-24.4, 44.9), (-21.6, 39.5), (-21.1, 40), (-20.6, 45.2)], 0, 6.1, STONE, DECK)

    # The hall's west side, behind its own balcony.
    a, b = (-5.1, 13), (-19.4, -15.6)
    stone(m, (-9.6, 15.6), a, FLOOR, SOFF)
    w = Wall(m, a, b)
    glazing(m, w, 0, w.length, TERR + .15, SOFF, 12, (1, 4, 5, 9), (7.3,))
    glazing(m, w, 0, w.length, FLOOR, 4.8, 12, (2, 7, 8), (3.6,))
    m.prism([(-9.6, 15.6), (-23.8, -14.4), b, a], 0, FLOOR, GRANITE, PAVING)
    m.prism([(-8.4, 14.6), (-22.7, -14.2), b, a], 4.8, TERR + .1, STONE, TERRAZZO, bottom=True)
    rail(m, [(-8.5, 14.4), (-22.6, -14.1)], TERR + .1)
    stone(m, b, (-23.8, -14.4), FLOOR, SOFF)
    plinth(m, (-23.8, -14.4), (-45, -14.4))
    stone(m, (-23.8, -14.4), (-45, -14.4), FLOOR, SOFF)

    # 6th Street, with tall slots above square windows.
    a, b = (-45, -14.4), (-45, -41)
    plinth(m, a, b)
    w = stone(m, a, b, FLOOR, SOFF)
    for i in range(7):
        s = 4 + 3.2 * i
        w.panel(s, 6.35, .95, 6.1, PANE, .06)
        if i in (1, 4, 5):
            w.panel(s, 6.5, .75, 2.5, LAMP, .1)
        if m.detail:
            w.panel(s, 9.2, .95, .16, FRAME, .11)
    for i in range(6):
        s = 4 + 3.7 * i
        w.panel(s, 1.75, 2.05, 2.75, PANE, .06)
        if i in (2, 3):
            w.panel(s - .5, 1.9, .9, 2.4, LAMP, .1)
        if m.detail:
            w.panel(s, 1.75, .09, 2.75, FRAME, .11)


def terrace(m):
    """The low cafe wing, whose sawtooth edge shelters a public walk."""
    dx, dy = -4.35, -8.55
    holes = [[(-20.7 + dx*k, -57.9 + dy*k), (-18.7 + dx*k, -62.1 + dy*k), (-17.0 + dx*k, -57.9 + dy*k)]
             for k in range(-1, 5)]
    # The first opening tucks under the main roof.
    holes[0] = [(-16.4, -49.9), (-14.6, -53.6), (-12.7, -49.9)]
    stairs = [(-42.2, -98), (-40.1, -98), (-40.1, -92.6), (-42.2, -92.6)]
    m.cap(TERRACE, TERR, TERRAZZO, holes + [stairs[::-1]])
    for h in holes:
        m.sides(h, 4.7, h, TERR, SMOOTH)
    m.sides(stairs[::-1], 2, stairs[::-1], TERR, SMOOTH)
    n = 12 if m.detail else 3
    for i in range(n):
        m.box(-41.15, -98 + 5.4 * (i + .5) / n, 2, 2.1, 5.4 / n, 3.7 * (1 - (i + .5) / n), GRANITE, bottom=False)

    # Outer beam, its piers and the raised walk.
    a, b = (-35.1, -98.4), (-10.5, -49.8)
    beam = Wall(m, a, b)
    beam.panel(beam.length / 2, 4.7, beam.length, TERR - 4.7, STONE, 0)
    beam.panel(beam.length / 2, 4.7, beam.length, .2, BAND, .035)
    m.prism([(-43.5, -98.4), (-35.1, -98.4), (-10.5, -49.8), (-10.5, -41), (-43.5, -41)], 0, FLOOR, GRANITE, PAVING)
    under_strip = [(-35.1, -98.4), (-10.5, -49.8), (-12.7, -49.9)]
    for h in holes[1:]:
        under_strip += [h[2], h[1]]
    under_strip += [(-37.4, -98.4)]
    under(m, under_strip, 4.7, SOFFIT)
    for k in range(6):
        s = beam.length - 1.4 - 9.59 * k
        m.box(*beam.xy(s, -.75), FLOOR, 2, 1.25, 3.6, STONE, beam.angle, top=False, bottom=False)
        if m.detail:
            m.box(*beam.xy(s, -.75), 2.75, 2.07, 1.32, .2, BAND, beam.angle, bottom=False)

    # Where the walk meets the porch.
    w = Wall(m, (-10.5, -49.8), (-10.5, -42.6))
    w.panel(w.length / 2, 4.7, w.length, TERR - 4.7, STONE, 0)
    w.panel(w.length / 2, 4.7, w.length, .2, BAND, .035)
    under(m, [(-18.6, -49.8), (-10.5, -49.8), (-10.5, -42.6)], 4.7, SOFFIT)
    stone(m, (-18.6, -49.8), (-10.5, -42.6), FLOOR, 4.7)
    stone(m, (-10.5, -42.6), (-10.5, -40.8), FLOOR, TERR)
    stone(m, (-45, -41), (-43.5, -41), FLOOR, TERR)

    # Glazed sawtooth wall under the edge of the terrace.
    saw = []
    for k in range(5):
        saw += [(-15.9 + dx*k, -56.1 + dy*k), (-22.6 + dx*k, -57 + dy*k)]
    line = [(-18.6, -49.8)] + saw + [(-39.2, -98.4)]
    for i, (a, b) in enumerate(zip(line, line[1:])):
        w = Wall(m, b, a)
        if w.length > 1:
            if i == len(line) - 2:
                stone(m, b, a, FLOOR, TERR)
            else:
                glazing(m, w, 0, w.length, FLOOR, TERR - .15, 4 if i % 2 else 5, (1,) if i % 3 == 0 else ())
    # The wall and guard follow the teeth, with a lamp at every inner corner.
    rail(m, [(-18.6, -49.8)] + saw, TERR)
    rail(m, [(-42.6, -49.8), (-42.6, -91.2), (-40, -91.2)], TERR)
    for x, y in saw[1::2]:
        m.beam((x, y, TERR), (x, y, 10.8), .09, STEEL, 5 if m.detail else 3)
        m.column(x, y, 10.8, .5, .28, STEEL, 8 if m.detail else 5, upper=.12)
        m.light(x, y, 10.7, 5, "ffdca8", True)

    if m.detail:                    # cafe tables
        for i in range(11):
            x, y = -40.6 + 3.3 * (i % 3), -55 - 7.6 * (i // 3) - 1.3 * (i % 2)
            m.column(x, y, TERR + .7, .55, .06, STEEL, 8)
            m.column(x, y, TERR, .06, .7, STEEL, 4, cap=False)

    # 6th Street front.
    m.box(-44.25, -69.7, 0, 1.5, 57.4, FLOOR, GRANITE, bottom=False)
    w = stone(m, (-43.5, -41), (-43.5, -98.4), FLOOR, TERR)
    glazing(m, w, 11.5, 48, FLOOR + .35, 4.4, 22, (1, 2, 5, 9, 10, 14, 18), (3.55,))
    glazing(m, w, 2.5, 7.5, FLOOR, 4.2, 3)


def portal(m):
    """The open corner gateway at 6th and Arch."""
    hole = [(-42.5, -100.7), (-40.1, -104.6), (-36.9, -100.7)]
    m.cap(PORTAL, 10.8, SMOOTH, [hole])
    under(m, PORTAL[:1] + [(-40, -109.3), (-34.6, -98.4), (-36.9, -100.7), (-40.1, -104.6), (-42.5, -100.7)], 8.9, SOFFIT)
    under(m, [(-45, -109.3), (-42.5, -100.7), (-36.9, -100.7), (-34.6, -98.4), (-45, -98.4)], 8.9, SOFFIT)
    m.sides(PORTAL, 8.9, PORTAL, 10.8, STONE)
    for w in m.walls(PORTAL):
        w.panel(w.length / 2, 8.9, w.length, .21, BAND, .035)
    m.sides(hole, 8.9, hole, 10.8, SMOOTH)
    for ring in ([(-45, -101.6), (-40.7, -101.6), (-39.2, -98.4), (-45, -98.4)],
                 [(-41.6, -109.3), (-40, -109.3), (-38.8, -106.9), (-40.4, -106.9)]):
        for a, b in zip(ring, ring[1:] + ring[:1]):
            plinth(m, a, b)
            stone(m, a, b, FLOOR, 8.9)
    for i in range(6):
        y0 = -103.2 + .45 * i
        x1 = -35.2 + (y0 + 98.4) * .495
        m.prism([(-40.7, y0), (x1, y0), (-35.2, -98.4), (-39.2, -98.4), (-40.7, -101.6 if y0 < -101.6 else y0)]
                if y0 < -101.7 else [(-40.6, y0), (x1, y0), (-35.2, -98.4), (-39.2, -98.4)],
                0, FLOOR * (i + 1) / 6, GRANITE, PAVING)
    m.light(-38.5, -102.5, 1.2, 4, "ffd9a0")


def build(m):
    roof(m)
    lantern(m)
    south(m)
    shell(m)
    terrace(m)
    portal(m)
