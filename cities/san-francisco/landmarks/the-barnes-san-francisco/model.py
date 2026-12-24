"""The Barnes San Francisco (former Hotel Manx and Villa Florence), 1908.

One hotel wraps the separate building at 207-217 Powell. Local metres,
+X toward Powell Street, -Y toward O'Farrell Street. See source.json.
"""
from art import ashlar, glass, metal, warm

OUTLINE = [(-22.22, -32.97), (20.65, -33.10), (21.10, -32.74), (21.29, -25.80),
           (-3.12, -25.15), (-2.80, -10.03), (20.19, -10.02), (20.33, 9.95),
           (-7.75, 10.02), (-21.46, 9.89), (-21.65, 7.23), (-20.87, 7.22),
           (-19.90, 5.41), (-20.00, -10.03), (-20.15, -31.07), (-21.88, -31.33),
           (-22.12, -31.80)]
PLACE = dict(name="The Barnes San Francisco", at=[-122.4084659, 37.7867699],
             angle=9.668, group="building", detail=52,
             view=[4, -11, 13, 18.45, 52, -52], replace=[OUTLINE])

# Clockwise, so their walls face the open air.
COURT = [(-10.4, -4.3), (-10.4, 1.2), (8.0, 1.2), (8.0, -4.3)]
WELL = [(-10.7, -24.4), (-10.7, -13.6), (-7.8, -13.6), (-7.8, -24.4)]
ROOF, PARAPET, CORNICE = 25.7, 27.3, 25.72
# Heights below use the Powell sidewalk (18.57 m survey elevation). The map
# rests the origin on the terrain there, 19.16 m, so the finished mesh drops.
DATUM = 18.57-19.16
BASE, SECOND, TOP = 6.0, 10.35, 21.75

CREAM = ashlar("e6dfcf")
PLAIN = "d8d1c2"
TAN = ashlar("cdb891")
TRIM = "c3ad8a"
STONE = "eee8da"
MEMBRANE = "d9dad6"
IRON = metal("30343a")
STEEL = metal("9ba0a1")
DARK = glass("34434d")
ROOM = (warm("e9bd7c"), warm("d9ae78"), warm("f0cb92"))

# (bottom of opening, height) for the third to the seventh storeys.
FLOORS = [(11.15+2.76*i, 1.85) for i in range(4)] + [(22.28, 1.72)]


def street_band(m, out, low, high, paint):
    """A moulding along both street fronts, mitred at the corner."""
    o = out
    m.prism([(-22.22, -32.97-o), (20.65+o*.45, -33.10-o), (21.10+o, -32.74-o*.45),
             (21.29+o, -25.80), (21.29, -25.80), (21.10, -32.74), (20.65, -33.10),
             (-22.22, -32.97)], low, high, paint, bottom=True)
    m.prism([(20.19, -10.02), (20.19+o, -10.02), (20.33+o, 9.95), (20.33, 9.95)],
            low, high, paint, bottom=True)


def parapet(m):
    t = .45
    for ring in ([(-22.22, -32.97), (20.65, -33.10), (21.10, -32.74), (21.29, -25.80),
                  (21.29-t, -25.80), (21.10-t, -32.58), (20.50, -33.10+t), (-22.22, -32.97+t)],
                 [(20.19-t, -10.02), (20.19, -10.02), (20.33, 9.95), (20.33-t, 9.95)]):
        m.prism(ring, ROOF, PARAPET, STONE)
    # Lower plain party-wall curbs.
    m.box(-14.0, 9.77, ROOF, 14.0, .3, .9, PLAIN, bottom=False)
    m.box(-21.7, -32.0, ROOF, .5, 1.1, 1.3, PLAIN, bottom=False)
    m.box(-20.0, -20.6, ROOF, .3, 20.6, .65, PLAIN, bottom=False)


def room(seed, floor, bay):
    """Stable occupancy, shared by both detail levels."""
    n = (seed*37 + floor*53 + bay*29 + floor*bay*17 + bay*bay*11) % 23
    return ROOM[n % 3] if n < 5 else DARK


def front(m, a, b, bays, seed, quoins):
    """bays holds (distance along front, opening width)."""
    w = m.wall(a, b)
    for i, (s, width) in enumerate(bays):
        pane = room(seed, 0, i)
        if m.detail:
            w.arch(s, 7.35, width, 2.25, pane, .05, 6)
        else:
            w.panel(s, 7.35, width, 2.1, pane, .06)
        for f, (z, h) in enumerate(FLOORS, 1):
            w.panel(s, z, width, h, room(seed, f, i), .06)
        if not m.detail:
            continue
        w.box(s, 9.55, .34, .18, .55, STONE, .06)
        w.box(s, 7.17, width+.3, .24, .17, STONE, .08)
        for x in (-1, 1):
            w.panel(s+x*(width/2+.09), 7.35, .18, 1.7, STONE, .07)
        w.box(s, 8.25, width, .08, .07, STONE, .09)
        for f, (z, h) in enumerate(FLOORS, 1):
            w.box(s, z-.15, width+.28, .26, .15, STONE, .09)
            w.box(s, z+h*.51, width, .07, .07, STONE, .09)
            for x in (-1, 1):
                w.panel(s+x*(width/2-.035), z, .07, h, STONE, .1)
            if f < 5:
                # Flat arch with a prominent centre keystone.
                w.panel(s, z+h, width+.34, .23, STONE, .08)
                w.box(s, z+h-.03, .27, .16, .47, STONE, .08)
            if (seed+f*5+i*7) % 6 == 0 and width > 1:
                w.box(s, z+.02, .62, .42, .4, STEEL, .2)
    if m.detail:
        for s in quoins:
            for j in range(18):
                w.box(s, 10.82+j*.602, .92 if j % 2 else .66, .1, .5, STONE, .05)
        # Joints of the rusticated second storey.
        for z in (7.2, 7.85, 8.5, 9.15, 9.8):
            edges = [0] + [v for s, d in bays for v in (s-d/2-.2, s+d/2+.2)] + [w.length]
            for lo, hi in zip(edges[::2], edges[1::2]):
                if hi-lo > .15:
                    w.panel((lo+hi)/2, z, hi-lo, .06, "aa9068", .03)


def shops(m, a, b, low, count, entrance=None):
    """Tall glazed openings between piers. low follows the sidewalk."""
    w = m.wall(a, b)
    pitch = w.length/count
    for i in range(count):
        s = (i+.5)*pitch
        ground = low[0]+(low[1]-low[0])*s/w.length
        sill, head = ground+.45, 5.45
        split = sill+(head-sill)*.6
        width = pitch-.85
        lamp = warm("f1cf98") if i % 3 != 1 else DARK
        if i == entrance:
            sill = ground+.08
            lamp = warm("ffd79b")
        w.panel(s, sill, width, split-sill, lamp, .07)
        w.panel(s, split+.22, width, head-split-.22, DARK, .07)
        if m.detail:
            w.box(s, split, width, .16, .22, IRON, .08)
            for j in range(4):
                w.box(s+(j/3-.5)*(width-.08), sill, .08, .12, head-sill, IRON, .1)
            if i != entrance:
                w.panel(s, ground, width, .45, "6e6860", .08)
    if m.detail:
        for i in range(count+1):
            s = min(max(i*pitch, .33), w.length-.33)
            w.box(s, -2.4, .62, .22, 7.75, TRIM, .07)
            w.box(s, 5.1, .76, .34, .28, STONE, .09)


def fire_escape(m, w, low, high):
    """Six open iron landings and an offset ladder on Powell Street."""
    mid, width, deep = (low+high)/2, high-low, 1.05
    levels = [6.95] + [z-.28 for z, _ in FLOORS]
    for n, z in enumerate(levels):
        w.box(mid, z, width, deep, .12, IRON, deep/2+.08)
        if not m.detail:
            w.panel(mid, z+.88, width, .07, IRON, deep+.08)
            continue
        for h in (.5, .92):
            m.rail([w.pt(low, z+h, .1), w.pt(low, z+h, deep), w.pt(high, z+h, deep),
                    w.pt(high, z+h, .1)], .025, IRON, 3)
        for i in range(13):
            s = low+width*i/12
            m.beam(w.pt(s, z+.1, deep), w.pt(s, z+.92, deep), .016, IRON, 3)
        for s in (low+.25, high-.25):
            m.beam(w.pt(s, z-.65, .08), w.pt(s, z, deep-.1), .035, IRON, 3)
        if n < 5:
            s, up = low+1.05, levels[n+1]
            for x in (0, .48):
                m.beam(w.pt(s+x, z+.1, .75), w.pt(s+x+.45, up, .75), .026, IRON, 3)
            for i in range(1, 8):
                t = i/8
                m.beam(w.pt(s+.45*t, z+(up-z)*t, .75), w.pt(s+.48+.45*t, z+(up-z)*t, .75), .016, IRON, 3)


def blade(m, x, y, z, height, angle=0):
    """A blank projecting sign, deliberately without words or a logo."""
    m.box(x, y, z, 1.0, .3, height, metal("553c30"), angle)
    m.box(x, y, z+height, 1.24, .48, .18, metal("b08b57"), angle)
    m.box(x, y, z-.14, 1.12, .4, .14, metal("b08b57"), angle)


def roofs(m):
    m.cap(OUTLINE, ROOF, MEMBRANE, [COURT, WELL])
    for hole, floor in ((COURT, 6.0), (WELL, 5.5)):
        m.sides(hole, floor, hole, ROOF, PLAIN)
        m.cap(hole[::-1], floor, "a7a39a")
    # Upper storey, stopping at the surveyed line of the neighbour.
    upper = [(-16, -15.4), (-10.9, -15.4), (-10.9, -12.6), (-3.0, -12.6), (-3.0, -10.05),
             (10.6, -10.05), (10.6, -7.0), (8.4, -5.7), (-16, -5.7)]
    m.prism(upper, ROOF, 28.05, PLAIN, MEMBRANE)
    m.box(-13.8, -1.3, ROOF, 3.7, 5.2, 2.95, STONE, top=MEMBRANE, bottom=False)
    m.box(-14.9, -1.9, 28.65, 1.2, 2.8, 1.55, PLAIN, top=STEEL, bottom=False)
    m.box(-.1, -26.75, ROOF, 5.4, 2.4, 2.45, PLAIN, top=MEMBRANE, bottom=False)
    m.box(-8.4, -26.2, ROOF, 3.0, 2.2, 1.35, PLAIN, top=STEEL, bottom=False)
    m.box(14.4, 7.8, ROOF, 2.7, 1.5, 1.75, STEEL, bottom=False)
    m.column(-1.8, 7.5, ROOF, .95, 1.6, STEEL, 10)
    if not m.detail:
        return
    m.column(-1.8, 7.5, 27.3, .7, .08, IRON, 10)
    m.box(14.4, 7.8, 27.45, 1.8, .9, .08, IRON)
    for x, y, a, b, h in ((-17.7, 7.3, 1.2, 1, .9), (-10.8, 7.0, .8, .8, .7), (0, 5.4, 1.4, .8, 1.1),
                          (12.8, -7.8, .8, .8, .7), (-18.2, -16.4, 1.3, 1.8, .9),
                          (-18.2, -22.4, 1.4, 2.2, 1.1), (-14.0, -22.7, 1.5, 1.2, .9),
                          (-17.8, -27.6, 1.4, 2.4, 1.0), (5.2, -27.0, 3.0, 1.2, .8),
                          (11.8, -29.0, .8, .8, .7), (16.5, -28.2, .8, .8, .7)):
        m.box(x, y, ROOF, a, b, h, STEEL, bottom=False)
        m.box(x, y, ROOF+h, a*.65, b*.65, .07, IRON, bottom=False)
    for x, y in ((-13.5, -9), (-6, -8.4), (2.5, -8), (7.4, -8.6)):
        m.column(x, y, 28.05, .22, .8, STEEL, 7)
    for ring in (COURT, WELL):
        for a, b in zip(ring, ring[1:]+ring[:1]):
            x, y, dx, dy = (a[0]+b[0])/2, (a[1]+b[1])/2, abs(a[0]-b[0]), abs(a[1]-b[1])
            m.box(x, y, ROOF, dx+.25, dy+.25, .4, STONE, bottom=False)


def wells(m):
    """Guest-room windows around the court and the western light well."""
    for ring, seed in ((COURT, 5), (WELL, 11)):
        for k, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
            w = m.wall(a, b)
            count = max(1, int(w.length/3.0))
            for i in range(count):
                for f, (z, h) in enumerate(FLOORS):
                    if m.detail or f > 2:
                        w.panel((i+.5)*w.length/count, z, 1.05, h, room(seed+k, f, i), .05)


def build(m):
    streets = {0, 1, 2, 6}
    for i, (a, b) in enumerate(zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1])):
        if i in streets:
            for low, high, paint in ((-3, BASE, TRIM), (BASE, SECOND, TAN),
                                     (SECOND, ROOF, CREAM)):
                m.quad((*a, low), (*b, low), (*b, high), (*a, high), paint)
        else:
            m.quad((*a, -3), (*b, -3), (*b, ROOF), (*a, ROOF), PLAIN)
    roofs(m)
    parapet(m)
    wells(m)

    street_band(m, .42, 5.95, 6.55, TRIM)
    street_band(m, .3, SECOND, SECOND+.4, TRIM)
    street_band(m, .26, TOP-.28, TOP+.06, TRIM)
    street_band(m, 1.08, CORNICE-.5, CORNICE, TRIM)
    street_band(m, .5, CORNICE-1.0, CORNICE-.5, TRIM)

    powell = OUTLINE[6], OUTLINE[7]
    corner = OUTLINE[2], OUTLINE[3]
    ofarrell = OUTLINE[0], OUTLINE[1]
    front(m, *powell, [(2.2, 1.12), (4.85, .82), (6.75, .82), (8.75, 1.15), (10.85, .82),
                      (13.25, 1.12), (17.35, 1.12)], 3, (.55, 15.25, 19.4))
    front(m, *corner, [(2.05, 1.12), (4.75, 1.12)], 8, (.5, 6.4))
    front(m, *ofarrell, [(2.35+3.18*i, 1.12) for i in range(13)], 14, (.55, 13.48, 42.3))
    shops(m, *powell, (-.55, .35), 5, 2)
    shops(m, *corner, (-1.65, -1.25), 2)
    shops(m, *ofarrell, (-.35, -1.65), 9)
    if m.detail:
        for a, b in (powell, corner, ofarrell):
            w = m.wall(a, b)
            n = round(w.length/.85)
            for i in range(n):
                w.box((i+.5)*w.length/n, CORNICE-.8, .28, .5, .3, STONE, .72)

    w = m.wall(*powell)
    fire_escape(m, w, 4.0, 11.75)
    # Entrance canopy with a restrained luminous front edge.
    w.box(9.98, 4.35, 4.6, 2.3, .28, IRON, 1.2)
    w.box(9.98, 4.42, 4.4, .06, .1, warm("ffd08a"), 2.39)
    blade(m, 21.0, 8.7, 8.9, 8.2)
    blade(m, 21.45, -33.55, 11.3, 9.0, -.785)
    if m.detail:
        for x, y, z in ((23.0, 0, 3.9), (22.6, -29.2, 3.2), (12, -34.3, 3.1), (-8, -34.3, 3.5)):
            m.light(x, y, z+DATUM, 4.6, "ffc27d")
    m.faces[:] = [(*((x, y, z+DATUM) for x, y, z in face[:3]), face[3]) for face in m.faces]
