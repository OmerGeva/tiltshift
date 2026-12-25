"""The Setai tower on 20th Street, Miami Beach."""
from zlib import crc32
from art import ceramic, glass, metal, pavers, warm, water


BASE = [(-32.2, -9.7), (32.8, -10.05), (30, 9.8), (-32, 10)]
PLACE = dict(name="The Setai Miami Beach", at=[-80.12821362, 25.79549443],
             group="attraction", angle=-20.1, view=[0, 0, 57, 18.2, 60, -14],
             replace=[[list(p) for p in BASE]],
             lot=dict(ground=[[-33.1, -10.8], [33.9, -11.1], [30.9, 10.7], [-32.9, 10.9]],
                      surface="plaza"))

WHITE = "ece4db"
TRIM = "d8d0c7"
SLAB = "d5d3cd"
LINE = metal("98a5a9")
GLASS = glass("456371")
DEEP = glass("2f434e")
SCREEN = glass("7fa9b3")
RAIL = glass("b3c7c5")
ROOF = "bdb9b1"
DECK = pavers("cbbda6")
STEEL = metal("8d9496")
SHADE = metal("4b5458")
POOL = water("4aa3b5")
LAMPS = [warm("e0bd8a"), warm("d5a873"), warm("c9b79a")]

PODIUM = 29.9
# Slab tops. The upper two storeys are taller.
FLOORS = [36.15+2.945*i for i in range(23)] + [104.05, 107.4]
LEVELS = [PODIUM, 33.2] + FLOORS + [110.85, 114.4]


def screen_top(x):
    """The glass screen climbs steadily toward the ocean corner."""
    return 113.55 + .136*(x+2.3)


def chance(*key):
    return crc32(repr(key).encode()) % 100


def lamps(m, face, name, start, stop, odds, bay=3.1, out=.07):
    """Scattered occupied rooms, the same ones at both levels of detail."""
    n = max(1, round(face.length/bay))
    w = face.length/n
    for f, z in enumerate(LEVELS):
        if not start-.1 <= z <= stop-2.6:
            continue
        for i in range(n):
            if chance(name, f, i) < odds:
                face.panel((i+.5)*w, z+.3, w*.76, 2.05, LAMPS[chance(i, f, name) % 3], out)


def glazed(m, a, b, z, top, name, tint=GLASS, odds=9):
    face = m.wall(a, b)
    s = face.length/2
    face.panel(s, z, face.length, top-z, tint, 0)
    # Balconies already carry the floor lines on the south side from afar.
    hidden = not m.detail and (face.length < 3.1 or name in ("s1", "s2", "s3", "s4"))
    for f in LEVELS[1:]:
        if z+.5 < f <= top and not hidden:
            face.panel(s, f-.34, face.length, .42, LINE, .05)
    if m.detail:
        n = max(1, round(face.length/1.55))
        for i in range(n+1):
            face.panel(min(max(i*face.length/n, .07), face.length-.07), z, .12, top-z, LINE, .09)
    if face.length > 1.6:
        lamps(m, face, name, z, top, odds)


def plain(m, a, b, z, top, tint=WHITE):
    face = m.wall(a, b)
    face.panel(face.length/2, z, face.length, top-z, tint, 0)
    return face


def banded(m, a, b, z, top, name):
    """White spandrels alternate with long dark window strips."""
    face = plain(m, a, b, z, top)
    s = face.length/2
    for f in LEVELS:
        if z-.1 <= f <= top-2.5:
            face.panel(s, f+.72, face.length-.7, 1.62, DEEP, .05)
            if m.detail:
                for i in range(1, 4):
                    face.panel(.35+i*(face.length-.7)/4, f+.72, .13, 1.62, LINE, .09)
            for i in range(2):
                if chance(name, f, i) < 13:
                    face.panel(.35+(face.length-.7)*(.13+.5*i), f+.78, 1.35, 1.48, LAMPS[i], .11)


def punched(m, a, b, z, top, name, n, levels=LEVELS, w=1.05, h=1.55):
    face = plain(m, a, b, z, top)
    for f in levels:
        if z-.1 <= f <= top-2.5:
            for i in range(n):
                on = chance(name, f, i) < 9
                if m.detail or on:
                    face.panel(face.length*(i+.5)/n, f+.8, w, h, LAMPS[i % 3] if on else DEEP, .05)
            if not m.detail:
                face.panel(face.length/2, f+1.05, face.length*.9, .72, "a7a6a3", .03)


def balconies(m, outer, inner, first, last, front=RAIL):
    if not m.detail and len(outer) == 8:
        outer = outer[:2]+outer[3:4]+outer[5:]
        inner = inner[:1]
    ring = outer+inner
    lines = list(zip(outer, outer[1:]))
    for z in FLOORS:
        if not first-.1 < z < last+.1:
            continue
        for a, b in lines:
            if m.detail:
                m.quad((*a, z-.3), (*b, z-.3), (*b, z), (*a, z), SLAB)
                m.quad((*a, z), (*b, z), (*b, z+1.08), (*a, z+1.08), front)
            else:
                m.quad((*a, z-.3), (*b, z-.3), (*b, z+1.08), (*a, z+1.08), front)
        m.cap(ring, z, TRIM)
        if m.detail:
            m.cap(ring[::-1], z-.3, TRIM)
            for a, b in lines:
                face = m.wall(a, b)
                face.panel(face.length/2, z+1.02, face.length, .08, STEEL, .03)


def podium(m):
    faces = m.walls(BASE)
    m.prism(BASE, 0, PODIUM, WHITE, cap=DECK)
    rows = [10.4, 14, 17.6, 21.2, 24.8]
    for j, n in enumerate((22, 6, 20, 6)):
        face = faces[j]
        for r, z in enumerate(rows):
            for i in range(n):
                s = face.length*(i+.5)/n
                on = chance("podium", j, r, i) < 7
                if m.detail or on:
                    face.panel(s, z, .92, 1.05, LAMPS[i % 3] if on else DEEP, .05)
        if not m.detail:
            # From afar the small square windows merge into faint courses.
            for z in rows:
                face.panel(face.length/2, z+.33, face.length-1.8, .4, "a9a5a1", .03)
        else:
            for z in (8.6, 13, 20.2):
                face.panel(face.length/2, z, face.length, .09, TRIM, .04)
        # Glass guard around the terrace.
        face.panel(face.length/2, PODIUM, face.length, 1.1, RAIL, -.12)
    south = faces[0]
    # Street level. The arrangement of the openings is illustrative.
    for i in range(9):
        s = 5.4+i*6.75
        south.panel(s, .35, 5.2, 4.6, DEEP, .06)
        if i in (1, 4, 5):
            south.panel(s-1.2, .5, 2.1, 3.1, LAMPS[0], .12)
        if m.detail:
            for u in (-1.3, 0, 1.3):
                south.panel(s+u, .35, .1, 4.6, LINE, .1)
    south.box(32.4, 5.15, 15, .62, .28, TRIM, .31)
    if m.detail:
        for j in (1, 2, 3):
            face = faces[j]
            n = 9 if j == 2 else 3
            face.row(n, .5, 3.6, face.length/n*.66, DEEP, .8)
    m.light(*south.xy(32.4, .5), 4, 9, "ffcf92")


def west_wing(m):
    z, cut, top = PODIUM, 100.9, 105.3
    glazed(m, (-31.6, 5.4), (-31.75, 0), z, top, "w1", odds=11)
    glazed(m, (-31.75, 0), (-31.2, -5.5), z, cut, "w2", odds=11)
    glazed(m, (-31.2, -5.5), (-30.6, -9.5), z, cut, "w3")
    banded(m, (-30.6, -9.5), (-27.1, -9.5), z, cut, "sw0")
    glazed(m, (-27.1, -9.5), (-20.9, -9.45), z, top, "sw1", DEEP, 12)
    punched(m, (-20.9, -9.45), (-10.4, -9.3), z, top, "s2", 4)
    glazed(m, (-10.4, -9.3), (-5, -9.25), z, cut, "s3", DEEP, 12)
    glazed(m, (-5, -9.25), (-3.9, -3), z, cut, "s4", DEEP, 4)
    # The southwest corner is clipped at the top.
    glazed(m, (-31.75, 0), (-27.1, -9.5), cut, top, "w4", odds=0)
    m.cap([(-31.75, 0), (-31.2, -5.5), (-30.6, -9.5), (-27.1, -9.5)], cut, DECK)
    plain(m, (-10.4, -9.3), (-10.4, -3), cut, top)
    m.cap([(-10.4, -9.3), (-5, -9.25), (-3.9, -3), (-10.4, -3)], cut, DECK)
    for a, b in (((-31.2, -5.5), (-30.6, -9.5)), ((-30.6, -9.5), (-27.1, -9.5)),
                 ((-10.4, -9.3), (-5, -9.25)), ((-5, -9.25), (-3.9, -3))):
        plain(m, a, b, cut, cut+.95, RAIL)
    # North side of the wing.
    banded(m, (-12.6, 8.6), (-19.7, 8.4), z, top, "n5")
    glazed(m, (-19.7, 9.2), (-23.2, 9.2), z, top, "n6", DEEP)
    plain(m, (-19.7, 8.4), (-19.7, 9.2), z, top)
    glazed(m, (-23.2, 8.6), (-30.2, 8.4), z, top, "n7", DEEP, 14)
    plain(m, (-23.2, 9.2), (-23.2, 8.6), z, top)
    glazed(m, (-30.2, 8.4), (-30.2, 5.4), z, top, "n8", DEEP)
    plain(m, (-30.2, 5.4), (-31.6, 5.4), z, top)
    m.cap([(-31.75, 0), (-27.1, -9.5), (-20.9, -9.45), (-10.4, -9.3), (-10.4, -3),
           (-12.6, -3), (-12.6, 8.6), (-19.7, 8.4), (-19.7, 9.2), (-23.2, 9.2),
           (-23.2, 8.6), (-30.2, 8.4), (-30.2, 5.4), (-31.6, 5.4)], top, DECK)
    for a, b in (((-31.6, 5.4), (-31.75, 0)), ((-31.75, 0), (-27.1, -9.5)),
                 ((-12.6, 8.6), (-19.7, 8.4)), ((-23.2, 8.6), (-30.2, 8.4)),
                 ((-30.2, 8.4), (-30.2, 5.4)), ((-30.2, 5.4), (-31.6, 5.4))):
        guard(m, a, b, top, 107.15, 107.15)
    guard(m, (-27.1, -9.5), (-20.9, -9.45), top, 106.4, 106.4)
    # Open white frame above the punched wall, returning across the terrace.
    for i in range(5):
        x = -20.6+i*2.48
        m.box(x, -9.12, top, .72, .62, 3.55, WHITE, bottom=False)
    m.box(-15.64, -9.12, 108.85, 10.64, .62, .75, WHITE)
    for x in (-20.6, -10.75):
        m.box(x, -6.4, 108.85, .66, 4.85, .7, WHITE)
        m.box(x, -4.2, top, .66, .5, 3.55, WHITE, bottom=False)
    m.box(-15.64, -4.2, 108.85, 9.2, .5, .7, WHITE)
    if m.detail:
        for i in range(1, 6):
            m.box(-20.6+i*1.64, -6.6, 108.95, .2, 4.4, .3, TRIM)
    m.box(-18, -6.6, top, 4.1, 2.7, .12, POOL, bottom=False)
    m.box(-12.8, -7, top, 2.2, 2.6, .12, POOL, bottom=False)
    m.box(-23.4, 2.6, top, 3.6, 4.3, .9, WHITE, bottom=False)
    m.box(-17, 2.15, top, 8.8, 3.7, 6.8, WHITE, top=ROOF, bottom=False)


def guard(m, a, b, z, one, two):
    """A free-standing parapet of glass, visible from either side."""
    m.quad((*a, z), (*b, z), (*b, two), (*a, one), SCREEN)
    m.quad((*b, z), (*a, z), (*a, one), (*b, two), SCREEN)
    m.wire((*a, one), (*b, two), .09, STEEL)
    if m.detail:
        n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/1.55))
        for i in range(n+1):
            t = i/n
            p = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.wire((*p, z), (*p, one+(two-one)*t), .05, STEEL)


SOUTH = [(2.3, -3), (4.3, -9.5), (14, -9.1), (20, -9.3), (27, -9.15), (32.7, -9.1)]
EAST = [(32.7, -9.1), (31.5, -6), (30.6, -3.4), (31, 0), (30.6, 2.2), (29.8, 4.6), (30.2, 9.9)]
NORTH = [(30.2, 9.9), (24, 9.5), (17, 9.7), (14, 9.3), (11, 8.95), (7, 9.2), (2, 9.8), (-2.3, 9.9), (-5.4, 8.8)]


def ocean_wing(m):
    z, deck, high = PODIUM, 110.85, 114.4
    glazed(m, (-3.9, -3), (2.3, -3), z, deck, "recess", DEEP, 5)
    for name, line in (("s", SOUTH), ("e", EAST), ("n", NORTH)):
        for i, (a, b) in enumerate(zip(line, line[1:])):
            roof = high if min(a[0], b[0]) >= 14 else deck
            glazed(m, a, b, z, roof, name+str(i), DEEP if name == "s" else GLASS, 13 if name == "s" else 10)
            guard(m, a, b, roof, screen_top(a[0]), screen_top(b[0]))
    plain(m, (-5.4, 8.8), (-5.4, 9.8), z, 112.3)
    face = plain(m, (-5.4, 9.8), (-12.6, 9.9), z, 112.3)
    for f in LEVELS[1:]:
        if f < 107:
            face.panel(3.1, f+.1, 4.6, 2.2, DEEP, .05)
            if chance("core", f) < 16:
                face.panel(2.2, f+.25, 2, 1.9, LAMPS[1], .1)
    plain(m, (-12.6, 9.9), (-12.6, -3), z, 112.3)
    plain(m, (-12.6, -3), (-3.9, -3), 100.9, 112.3)
    m.cap([(-12.6, -3), (2.3, -3)]+SOUTH[1:3]+NORTH[3:]+[(-5.4, 9.8), (-12.6, 9.9)],
          deck, ROOF)
    # The upper terrace fills the ocean end behind the screen.
    m.cap(SOUTH[2:]+EAST[1:]+NORTH[1:4], high, DECK)
    m.quad((14, 9.3, deck), (14, -9.1, deck), (14, -9.1, high), (14, 9.3, high), WHITE)
    m.box(18.6, -6.25, high, 6.8, 2.4, .13, POOL, bottom=False)
    # Solid lift and plant blocks set the skyline above the deck.
    m.box(-2.25, .9, deck, 12.5, 7.8, 5.45, WHITE, top=ROOF, bottom=False)
    m.box(9, .9, deck, 10, 7.8, 6.85, WHITE, top=ROOF, bottom=False)
    for x in (6.7, 11.1):
        m.column(x, .9, 117.7, 1.75, .28, STEEL, 16 if m.detail else 8, cap=SHADE)
        if m.detail:
            m.column(x, .9, 117.98, .38, .1, STEEL, 8)
    if m.detail:
        for z in range(5):
            m.wall((4, -3), (14, -3)).panel(5, 112.2+z*.9, 8.6, .4, SHADE, .06)
    # Slatted shade roofs on the ocean terrace.
    for x, y, w, d in ((21.9, 1, 15.6, 3.9), (25, 6.6, 3.9, 4.5)):
        for u in (-1, 1):
            m.box(x, y+u*(d/2-.14), 117.2, w, .28, .33, WHITE)
        if m.detail:
            n = round(w/.95)
            for i in range(n+1):
                m.box(x-w/2+.14+(w-.28)*i/n, y, 117.25, .42, d-.56, .24, WHITE, bottom=False)
            for u in (-1, 1):
                for v in (-1, 1):
                    m.box(x+u*(w/2-.2), y+v*(d/2-.2), high, .3, .3, 2.8, WHITE, top=False, bottom=False)
        else:
            m.box(x, y, 117.25, w, d-.56, .24, TRIM)
    m.wire((3.5, 2.9, 117), (3.5, 2.9, 120.76), .07, STEEL)


def projecting(m):
    south = [(6.6, -9.2), (6.6, -10.3), (13, -10.55), (20, -10.7), (28, -10.45), (34.7, -10.1), (34.3, -4.4), (31, -4.4)]
    corner = [(30, 6.4), (32.3, 6.6), (31.9, 12), (17.8, 12.05), (17.8, 9.6)]
    pale = ceramic("e6dfd7")
    balconies(m, south, [(31.6, -8.9), (20, -9.1), (12, -8.9)], 36.15, 107.4)
    balconies(m, corner, [(30, 9.6)], 36.15, 107.4)
    balconies(m, [(8.4, 8.9), (8.4, 12), (1.8, 12.05), (1.8, 9.5)], [], 36.15, 107.4)
    balconies(m, [(-5.4, 9.5), (-5.4, 12), (-11.4, 12.2), (-11.4, 9.7)], [], 36.15, 98, pale)
    balconies(m, [(-23.2, 8.6), (-23.2, 11.95), (-31.15, 12.15), (-31.4, 5.5), (-30.2, 5.5)],
              [(-30.2, 8.4)], 36.15, 98, pale)
    balconies(m, [(-27, -9.4), (-27, -10.35), (-21, -10.35), (-21, -9.4)], [], 36.15, 98)
    balconies(m, [(-10.3, -9.2), (-10.3, -9.95), (-5, -9.95), (-4.7, -7.5)], [(-5, -9.1)], 36.15, 98)
    # Slender supports below the lowest ocean balcony.
    for x, y in ((31.6, -9.55), (22, -9.85), (13, -9.8), (30, 9.35)):
        m.column(x, y, PODIUM, .42, 5.95, WHITE, 10 if m.detail else 5, cap=False)


def build(m):
    ground = [tuple(p) for p in PLACE["lot"]["ground"]]
    m.cap(ground, .05, pavers("bdb3a5"))
    podium(m)
    west_wing(m)
    ocean_wing(m)
    projecting(m)
