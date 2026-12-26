"""Olive 8, a blue glass hotel and condominium tower in downtown Seattle.

Local frame: Olive Way is on the negative Y side, 8th Avenue on the negative X side.
"""
from art import ashlar, glass, leaf, metal, warm, washed

HOTEL = [(-17.6, -21.65), (17.55, -21.65), (17.55, 21), (-5, 21), (-5, 19.65), (-17.6, 19.65)]
PODIUM = [(-17.8, -21.85), (17.55, -21.85), (17.55, 21), (17.1, 21), (17.1, 51), (-17.8, 51)]

PLACE = dict(name="Olive 8", at=[-122.334147, 47.6136677], angle=211.4,
             group="attraction", view=[-2, 8, 62, 17.35, 60, 212], detail=64,
             replace=[[(-17.6, -21.65), (17.55, -21.65), (17.1, 50.8), (-17.6, 50.8)]],
             lot=dict(ground=[-18.8, -22.9, 17.9, 51.9], surface="plaza"))

# Levels above the Olive Way sidewalk
SOFFIT, DECK, SKY, PENT, ROOF = 5.2, 19.2, 58.6, 127.3, 131.0
STOREYS, RISE = 21, (127.3-59.15)/21
ROOMS, ROOM = 13, (58.6-19.2)/13

VISION = glass("567f97")
DARK = glass("34566c")
PALE = glass("9dc0c6")
SHADE = glass("263f55")
SPANDREL = metal("8fafc2")
WHITE = metal("e3e9ea")
BLUE = glass("1d4bab")
CANOPY = glass("234f9f")
NAVY = glass("1c3a86")
STEEL = metal("7f9ccb")
FRIT = metal("8badbd")
HALO = metal("cfe0e6")
PANE = glass("38586e")
SCREEN = glass("809aa2")
JOINT = metal("a9bbbf")
CONCRETE = ashlar("a5abad")
LAMP = warm("98a5a3")

# Each side of the condominium: end points, glazed bays, then open balcony bays.
SIDES = [
    ((-17.6, -21.65), (17.55, -21.65), [(2.7, 14.7), (18.7, 30.7)], [(0, 2.7), (14.7, 18.7), (30.7, 35.15)]),
    ((17.55, -21.65), (17.55, 17.8), [(3.05, 15.45), (22.35, 39.45)], [(0, 3.05), (15.45, 22.35)]),
    ((17.55, 17.8), (-5, 17.8), [(0, 4.35), (7.65, 11.35), (18.75, 22.55)], [(4.35, 7.65), (11.35, 18.75)]),
    ((-5, 17.8), (-5, 14.9), [(0, 2.9)], []),
    ((-5, 14.9), (-17.6, 14.9), [(0, 10)], [(10, 12.6)]),
    ((-17.6, 14.9), (-17.6, -21.65), [(1.9, 12.5), (21.3, 35.1)], [(0, 1.9), (12.5, 21.3), (35.1, 36.55)]),
]
# Balcony floors as west, south, east, north limits
BALCONIES = [(-17.6, -21.65, -14.9, -20.2), (-2.9, -21.65, 1.1, -20), (13.1, -21.65, 17.55, -18.6),
             (15.9, -6.2, 17.55, .7), (9.9, 16.1, 13.2, 17.8), (-1.2, 16.1, 6.2, 17.8),
             (-17.6, 13, -15, 14.9), (-17.6, -6.4, -15.9, 2.4)]
TOWER = [(-14.9, -21.65), (-2.9, -21.65), (-2.9, -20), (1.1, -20), (1.1, -21.65), (13.1, -21.65),
         (13.1, -18.6), (17.55, -18.6), (17.55, -6.2), (15.9, -6.2), (15.9, .7), (17.55, .7),
         (17.55, 17.8), (13.2, 17.8), (13.2, 16.1), (9.9, 16.1), (9.9, 17.8), (6.2, 17.8),
         (6.2, 16.1), (-1.2, 16.1), (-1.2, 17.8), (-5, 17.8), (-5, 14.9), (-15, 14.9), (-15, 13),
         (-17.6, 13), (-17.6, 2.4), (-15.9, 2.4), (-15.9, -6.4), (-17.6, -6.4), (-17.6, -20.2),
         (-14.9, -20.2)]


def pick(*key):
    """A repeatable value from 0 to 99, shared by both levels of detail."""
    h = 17
    for k in key:
        h = (h*131+k*37+11) % 10007
    return h*h % 10007 % 100


def slab(m, x0, y0, x1, y1, z, h, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=bottom)


def base(m):
    # Glass lobby set back behind a round colonnade
    inner = [(-15.9, -19.9), (15.9, -19.9), (15.9, 50), (-15.9, 50)]
    m.prism(inner, 0, SOFFIT, SHADE, cap=False)
    m.prism(PODIUM, SOFFIT, DECK, SCREEN, cap=metal("b4bdb9"), bottom=True)
    for j, (a, b, n) in enumerate([((-15.9, -19.9), (15.9, -19.9), 9), ((-15.9, 50), (-15.9, -19.9), 20)]):
        w = m.wall(a, b)
        step = w.length/n
        for i in range(n):
            if pick(j, i, 5) < 46:
                w.panel((i+.5)*step, .35, step-.35, 4.2, LAMP, .04)
    streets = [(m.wall((-17.8, -21.85), (17.55, -21.85)), 6), (m.wall((-17.8, 51), (-17.8, -21.85)), 11)]
    for j, (w, n) in enumerate(streets):
        for i in range(n):
            s = 1.1+(w.length-2.2)*i/(n-1)
            m.column(*w.xy(s, -.95), 0, .62, SOFFIT, CONCRETE, 10 if m.detail else 5, cap=False)
            if i % 2 == 0:
                m.light(*w.xy(s, .5), 2.4, 4.6, "3f6dff")
        # A few rooms seen through the fritted screen
        cells = round(w.length/2.95)
        step = w.length/cells
        for f in range(3):
            for i in range(cells):
                k = pick(j, f, i, 9)
                if k < (24 if f < 2 else 4):
                    w.panel((i+.5)*step, 5.75+f*4.4, step-.2, 3.9, LAMP, .04)
                elif k > 80 and f < 2 and m.detail:
                    w.panel((i+.5)*step, 5.75+f*4.4, step-.2, 3.9, glass("68838d"), .04)
        if m.detail:
            for i in range(1, cells):
                w.panel(i*step, SOFFIT, .07, DECK-SOFFIT, JOINT, .06)
            for z in (9.88, 14.28):
                w.panel(w.length/2, z, w.length, .08, JOINT, .07)
        # Tall blue fins gather in uneven groups
        groups = 4 if j == 0 else 9
        for g in range(groups):
            mid = w.length*(g+.5)/groups
            count = 4 if (g+j) % 3 else 5
            for i in range(count):
                k = pick(j, g, i, 3)
                s, z, h = mid+(i-(count-1)/2)*1.02, 6.7+(k % 5)*.75, 4.3+(k % 4)*.95
                if m.detail:
                    w.box(s, z, .13, .72, h, NAVY, .4)
                else:
                    w.panel(s, z, .3, h, NAVY, .3)
        w.panel(w.length/2, DECK-.22, w.length, .42, HALO, .09)
    if m.detail:
        # Plain panel joints on the alley side
        w = m.wall((17.55, -21.85), (17.55, 21))
        for i in range(1, 14):
            w.panel(i*w.length/14, SOFFIT, .08, DECK-SOFFIT, JOINT, .03)
    # The glass awning steps with the slope of 8th Avenue
    awnings = [(streets[0][0], 6.8, 35.35, 4.43), (streets[0][0], 0, 6.8, 5.43),
               (streets[1][0], 0, 43, 6.65), (streets[1][0], 43, 74.85, 5.43)]
    for w, a, b, z in awnings:
        w.box((a+b)/2, z, b-a, 1.95, .16, NAVY, 1.02, top=glass("55709c"))
        if m.detail:
            n = round((b-a)/2.9)
            for i in range(n+1):
                w.box(a+(b-a)*i/n, z+.16, .12, 2.1, .17, STEEL, 1.05)


def garden(m):
    """Planted decks, raised ballroom roof and plant on the lower wing."""
    slab(m, -17.4, 21, 16.9, 50.6, DECK, .12, leaf("71823f"))
    slab(m, -5.6, 35.8, 17.05, 48.3, DECK, 4.3, metal("c9cecb"), leaf("7d7946"))
    slab(m, 12.7, 24.7, 17.05, 35.8, DECK, 4.3, metal("c9cecb"), leaf("83834b"))
    slab(m, 6.2, 24.8, 10.2, 32.6, DECK, 4.2, metal("d3d6d3"), metal("bfc7c7"))
    slab(m, -12.4, 35.3, -8.9, 42.1, DECK, 2.9, metal("d6d9d6"))
    slab(m, -14.2, 44.6, -8.4, 47.2, DECK, 4.1, metal("ced3d1"))
    for y in (39.4, 41.9, 44.3):
        slab(m, -3.5, y, 8, y+1.5, 23.5, .28, metal("5d6d62"), leaf("647b3e"))
    if m.detail:
        for x0, y0, x1, y1, tint in [(-16.6, 24, -9.5, 33.5, "92984a"), (-7.6, 23, 4.6, 34.4, "86733f"),
                                     (-7.7, 36.6, -6.1, 50, "919a4d")]:
            slab(m, x0, y0, x1, y1, DECK, .32, leaf(tint))
        slab(m, -11.8, 36, -9.5, 41.4, 22.1, .35, metal("9eabad"))
        slab(m, 6.9, 25.5, 9.5, 31.8, 23.4, .3, metal("8fa0a5"))


def hotel(m):
    m.prism(HOTEL, DECK, SKY, FRIT, cap=metal("bcc3c3"))
    for j, (w, n) in enumerate(zip(m.walls(HOTEL), (11, 13, 7, 0, 4, 13))):
        if not n:
            continue
        step = w.length/n
        # Pale ceramic dots thicken along every slab and room partition.
        for f in range(ROOMS+1):
            z = DECK+f*ROOM
            w.panel(w.length/2, max(DECK, z-.24), w.length, .24 if f in (0, ROOMS) else .48, HALO, .03)
        if not m.detail:
            # Continuous dark rows, divided by the same piers as the single windows
            for f in range(ROOMS):
                w.panel(w.length/2, DECK+f*ROOM+.55, w.length, 1.95, PANE, .02)
            for i in range(n+1):
                a, b = max(0, i*step-(step-1.75)/2), min(w.length, i*step+(step-1.75)/2)
                w.panel((a+b)/2, DECK, b-a, SKY-DECK, metal("a3bfcb"), .04)
        for i in range(n+1) if m.detail else ():
            w.panel(min(max(i*step, .16), w.length-.16), DECK, .32, SKY-DECK, HALO, .025)
        for f in range(ROOMS):
            for i in range(n):
                s, z = (i+.5)*step, DECK+f*ROOM+.55
                k = pick(j, f, i)
                if m.detail or k < 11:
                    w.panel(s, z, 1.75, 1.95, LAMP if k < 11 else PANE, .055)
                if m.detail:
                    side = -1 if (i+j) % 2 else 1
                    w.panel(s+side*.55, z, .62, 1.95, glass("6f8f9b"), .075) if k > 10 else None
                    a = s+side*1.02
                    p, q = w.pt(a, z-.1, .04), w.pt(a, z-.1, .62)
                    r, t = w.pt(a, z+2.05, .62), w.pt(a, z+2.05, .04)
                    m.quad(p, q, r, t, NAVY)
                    m.quad(q, p, t, r, NAVY)
    # Terrace left where the condominium steps back from the hotel
    for a, b in [((17.55, 17.8), (17.55, 21)), ((17.55, 21), (-5, 21)), ((-5, 21), (-5, 19.65)),
                 ((-5, 19.65), (-17.6, 19.65)), ((-17.6, 19.65), (-17.6, 14.9))]:
        w = m.wall(a, b)
        w.box(w.length/2, SKY, w.length, .1, 1.15, BLUE, -.06)


def condominium(m):
    m.prism(TOWER, SKY, PENT, VISION, cap=metal("c7cdcc"))
    for j, (a, b, glazed, opened) in enumerate(SIDES):
        w = m.wall(a, b)
        for i, (s0, s1) in enumerate(glazed):
            mid, width = (s0+s1)/2, s1-s0
            bays = max(1, round(width/2.05))
            bay = width/bays
            for f in range(STOREYS):
                z = SKY+.55+f*RISE
                w.panel(mid, z-.42, width, .78, SPANDREL, .035)
                for c in range(bays):
                    k = pick(j, i, f, c, 7)
                    if k < 7:
                        w.panel(s0+(c+.5)*bay, z+.42, bay-.14, 2.34, LAMP, .05)
                    elif m.detail and k > 40:
                        w.panel(s0+(c+.5)*bay, z+.42, bay-.14, 2.34, PALE if k > 82 else DARK, .045)
            if m.detail:
                for c in range(bays+1):
                    w.panel(min(max(s0+c*bay, s0+.06), s1-.06), SKY, .1, PENT-SKY, HALO, .06)
            w.panel(mid, PENT-.32, width, .4, WHITE, .07)
            w.box(mid, PENT, width, .07, 1.05, glass("8db3bd"), -.05)
        for s0, s1 in opened:
            for f in range(STOREYS):
                w.panel((s0+s1)/2, SKY+.55+f*RISE-.18, s1-s0, 1.32, BLUE, .02)
            w.panel((s0+s1)/2, PENT-.3, s1-s0, 1.35, glass("8db3bd"), .02)
    for x0, y0, x1, y1 in BALCONIES:
        if m.detail:
            for f in range(STOREYS):
                slab(m, x0, y0, x1, y1, SKY+.37+f*RISE, .2, metal("c3cccf"), bottom=True)
        slab(m, x0, y0, x1, y1, PENT-.3, .3, metal("c7cdcc"), bottom=True)
    for x, y in [(-17.1, -21.1), (-.9, -21.2), (17.05, -21.1), (17.1, -2.7), (2.5, 17.3), (-17.1, 14.4), (-17.1, -2)]:
        m.column(x, y, SKY, .33, PENT-SKY, WHITE, 8 if m.detail else 4, cap=False)


def crown(m):
    """Recessed penthouse, roof plant and a tilted blue glass halo."""
    pent = [(-14.8, -18.7), (14.6, -18.7), (14.6, 15), (-4, 15), (-4, 12.2), (-14.8, 12.2)]
    roof = [(-17, -20.5), (16.4, -20.5), (16.4, 15.8), (-5, 15.8), (-5, 14.1), (-17, 14.1)]
    m.prism(pent, PENT, 130.45, DARK, cap=False)
    for j, w in enumerate(m.walls(pent)):
        n = max(1, round(w.length/2.9))
        for i in range(n):
            k = pick(j, i, 21)
            if k < 16:
                w.panel((i+.5)*w.length/n, PENT+.2, w.length/n-.25, 2.8, LAMP, .05)
            elif m.detail and k > 55:
                w.panel((i+.5)*w.length/n, PENT+.2, w.length/n-.25, 2.8, PALE, .05)
    m.prism(roof, 130.45, ROOF, WHITE, cap=metal("dde1df"), bottom=True)
    for w in m.walls(roof):
        n = max(1, round(w.length/6))
        if w.length > 5:
            for i in range(n+1):
                s = .7+(w.length-1.4)*i/n
                m.column(*w.xy(s, -.5), PENT, .27, 130.45-PENT, WHITE, 8 if m.detail else 4, cap=False)
    # Inner edge, lower. Outer edge, higher. It breaks where the south wall steps.
    inside = [(-15.8, -20.1), (16.2, -20.1), (16.2, 14.9), (-5, 14.9), (-5, 13.7), (-15.8, 13.7)]
    outside = [(-19.7, -23.45), (19.95, -23.45), (19.95, 18.75), (-5, 18.75), (-5, 18.05), (-19.7, 18.05)]
    lo, hi = 133.5, 134.65
    for j in range(6):
        a, b, c, d = inside[j], inside[(j+1) % 6], outside[(j+1) % 6], outside[j]
        if j == 3:
            continue
        length = max(abs(c[0]-d[0]), abs(c[1]-d[1]))
        n = round(length/1.32) if m.detail else round(length/2.64)
        gap = .13 if m.detail else .055

        def at(t, r):
            p = [u+(v-u)*t for u, v in zip(a, b)]
            q = [u+(v-u)*t for u, v in zip(d, c)]
            return (p[0]+(q[0]-p[0])*r, p[1]+(q[1]-p[1])*r, lo+(hi-lo)*r)

        for i in range(n):
            t0, t1 = (i+gap)/n, (i+1-gap)/n
            p, q, r, s = at(t0, .02), at(t1, .02), at(t1, .98), at(t0, .98)
            m.quad(s, r, q, p, CANOPY)
            m.quad(p, q, r, s, CANOPY)
        for r in (0, .5, 1) if m.detail else (0, 1):
            m.beam(at(0, r), at(1, r), .11, STEEL if r < 1 else metal("a9bfe0"), 4)
        for i in range(n+1):
            if m.detail:
                m.wire(at(i/n, 0), at(i/n, 1), .055, STEEL)
            if i % (3 if m.detail else 4) == 0:
                x, y, z = at(i/n, 0)
                m.beam((x, y, ROOF), (x, y, z), .075, WHITE, 4 if m.detail else 3)
    # White plant enclosure, open to the sky on the 8th Avenue side
    ring = [(-12.2, -16.1), (11.2, -16.1), (11.2, 8.65), (-12.2, 8.65)]
    well = [(-11.95, -15.85), (10.95, -15.85), (10.95, 8.4), (-11.95, 8.4)]
    m.prism(ring, ROOF, 135.1, metal("d5dcde"), cap=False)
    m.sides(well[::-1], ROOF, well[::-1], 135.1, metal("bfc9cc"))
    m.cap(ring, 135.1, WHITE, holes=[well])
    slab(m, 4.5, -10, 10.95, 8.4, ROOF, 4.05, metal("bcc5c7"), metal("c5cccd"))
    slab(m, -5.7, -9.4, 4.5, 3, ROOF, 8, metal("cfd6d7"), metal("e0e3e1"))
    slab(m, 5.2, -14.4, 10.3, -11, ROOF, 5.5, metal("a9b4b7"))
    slab(m, 4.7, -5, 7, 3.4, 135.05, 1.35, metal("9faaae"))
    slab(m, -11.3, -11.5, -8.3, 5.5, ROOF, 3.9, metal("b3bec1"))
    # Dishes stand on the highest plant room.
    for x, y in [(-3.7, -7.6), (-2.7, -7.6), (.8, -8.2), (2.1, -8.1), (3, -1.3)]:
        m.column(x, y, 139, .09, .55, STEEL, 4, cap=False)
        m.column(x, y, 139.5, .14, .32, WHITE, 8 if m.detail else 4, upper=.5)
    m.column(-3.7, -7.4, 139, .07, 2.1, STEEL, 4)
    if m.detail:
        for y in (-9.6, -6.2, -2.8, .6, 3.8):
            m.column(-9.8, y, 134.9, 1, .22, metal("66747b"), 10)
        for x in (6.5, 9):
            m.column(x, -12.7, 136.5, .95, .2, metal("66747b"), 10)


def build(m):
    base(m)
    garden(m)
    hotel(m)
    condominium(m)
    crown(m)
