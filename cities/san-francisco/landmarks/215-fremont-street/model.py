"""215 Fremont Street. Local measurements in metres. See source.json.

+X runs northeast along Howard Street, +Y northwest from the rear alley to Howard.
Zero is the map's ground at the anchor, 4.76 m NAVD88.
"""
from math import hypot
from art import circle, edges, glass, lit, metal, turf, window

MAIN = [(-34, -29), (49.8, -29), (49.8, -.4), (21.4, -.4), (10.4, 10.4), (8.2, 10.4), (8.2, 41), (-34, 41)]
PLACE = dict(name='215 Fremont Street', at=[-122.3943496, 37.7891839], angle=45,
             group='building', order=99, view=[2, -4, 15, 18.0, 53, 352], detail=54,
             replace=[MAIN])

# Setback top floor, mechanical penthouse and the two openings in their roofs.
TOP = [(-34, -23.3), (-28, -23.3), (-28, -28.6), (33, -28.6), (33, -23), (39.4, -23), (39.4, -5.4),
       (21.4, -5.4), (21.4, -.4), (10.4, 10.4), (4, 10.4), (4, 29.2), (-32.2, 34.4), (-32.2, -2.5), (-34, -2.5)]
WELL = [(28.6, -14.6), (37.6, -14.6), (37.6, -7), (28.6, -7)]
PLANT = [(-20, -16.2), (-9, -16.2), (-9, -14.5), (5, -14.5), (5, -16.2), (9.4, -16.2), (9.4, -5.4),
         (8.3, -5.4), (8.3, 10), (-14.2, 10), (-14.2, -2.5), (-20, -2.5)]
COOLING = [(-4, -2.3), (4.5, -2.3), (4.5, 5), (-4, 5)]
DECK, ROOF, COPING, PLANT_TOP = 29.2, 33.7, 34.9, 37.85
SILLS = [6.5, 9.9, 13.4, 16.85, 20.25]       # floors 2 to 6, from survey ledges
BAYS = [-21.2, -8.75, 3.65, 16.1, 28.55]     # sloping glass over the alley

STUCCO, JOINT, WHITE = 'ddd6cb', 'c3bcb1', 'e9eae6'
SILVER, SHADE = metal('b9c1c3'), '777d7e'
ROOFING, PAVING = 'dfe2e1', 'b9ad9d'
TEAL, BLUE, BRACE = '38777d', '345b75', '78a89f'


def occupied(i, floor, seed):
    """A fixed scatter of about one room in five, shared by both detail levels."""
    n = (i*374761393 + floor*668265263 + seed*1274126177) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    return (n ^ n >> 16) % 100 < 21


def pane(color, i, floor, seed):
    return (window if occupied(i, floor, seed) else glass)(color)


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (x-a[0], y-a[1]), (b[0]-x, b[1]-y)
        p, q = hypot(*u), hypot(*v)
        n1, n2 = (-u[1]/p, u[0]/p), (-v[1]/q, v[0]/q)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+k*(n1[0]+n2[0]), y+k*(n1[1]+n2[1])))
    return out


def parapet(m, ring, base, roof, top, wall, holes=(), width=.35):
    """Outer wall, coping and roof, without buried faces."""
    inner = inset(ring, width)
    m.sides(ring, base, ring, top, wall)
    m.cap(ring, top, WHITE, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, wall)
    m.cap(inner, roof, ROOFING, holes)


def opening(m, w, s, z, width, h, i, floor, seed, color=BLUE, lites=2, transoms=(.58,)):
    """One punched window. Individual rooms stay lit at every distance."""
    w.panel(s, z, width, h, pane(color, i, floor, seed), .05)
    if not m.detail:
        return
    for k in range(lites+1):
        w.panel(s-width/2+k*width/lites, z, .11, h, SILVER, .1)
    for t in transoms:
        w.panel(s, z+h*t, width, .1, SILVER, .12)
    w.panel(s, z+h-.13, width+.1, .2, SHADE, .14)
    w.box(s, z-.13, width+.24, .3, .13, WHITE, .1)


def curtain_wall(m, w, start, end, bays, seed):
    """Teal glass over white floor bands, with the retrofit braces behind it."""
    step = (end-start)/bays
    rows = [(z-.05, 2.85) for z in SILLS] + [(23.55, 5.35)]
    rows.insert(0, (4.15, 1.7))
    for f, (z, h) in enumerate(rows):
        w.panel((start+end)/2, z, end-start, h, glass(TEAL), .06)
        for i in range(bays):
            s = start+(i+.5)*step
            if f and occupied(i, f, seed):
                w.panel(s, z, step-.12, h if f < 6 else 2.6, window(TEAL), .1)
        if m.detail and f:
            # A diagonal per pair of bays, reversing on each floor.
            for i in range(0, bays-1, 2):
                a, b = start+i*step+.2, start+(i+2)*step-.2
                lo, hi = (a, b) if (i//2+f) % 2 else (b, a)
                p = [w.pt(lo, z+.1, .13), w.pt(hi, z+h-.4, .13), w.pt(hi, z+h-.05, .13), w.pt(lo, z+.45, .13)]
                m.quad(*(p if hi > lo else p[::-1]), BRACE)
            w.panel((start+end)/2, z+h*(.6 if f < 6 else .34), end-start, .08, SILVER, .17)
            if f == 6:
                w.panel((start+end)/2, z+h*.67, end-start, .08, SILVER, .17)
    for z in [5.85] + [q+2.8 for q in SILLS] + [28.9]:
        h = .6 if z < 28 else .32
        w.box((start+end)/2, z, end-start, .3, h, WHITE, .1)
    if m.detail:
        for i in range(bays+1):
            s = min(end-.09, max(start+.09, start+i*step))
            w.box(s, 4.15, .14, .24, 24.8, SILVER, .18, False)
            if i < bays:
                w.panel(s+step/2, 4.15, .06, 24.75, SILVER, .16)


def joints(m, w, start, end):
    if m.detail:
        for z in [5.7] + [q-.42 for q in SILLS] + [23.2, 28.75]:
            w.panel((start+end)/2, z, end-start, .09, JOINT, .025)


def fremont(m):
    w = m.wall((-34, 41), (-34, -29))
    curtain_wall(m, w, .15, 43.3, 14, 3)
    joints(m, w, 43.5, 70)
    for i, s in enumerate((47.2, 53.7, 60.2)):
        for f, z in enumerate(SILLS):
            opening(m, w, s, z, 4.6, 2.7, i, f, 9, TEAL, 3)
        opening(m, w, s, 23.65, 4.6, 4.8, i, 5, 9, TEAL, 3, (.33, .65))
        opening(m, w, s, 30.35, 4.6, 2.75, i, 6, 9, TEAL, 3)
        w.panel(s, 1, 4.6, 4.1, glass('283f48'), .05)
        if m.detail:
            w.box(s, 33.2, 5, 1.1, .16, SILVER, .5)
            for k in (-1.5, 0, 1.5):
                w.panel(s+k, 1, .1, 4.1, SILVER, .1)
    # Projecting glass slot beside the alley corner.
    s = 66.2
    w.box(s, 5.6, 3.9, .5, 24.6, SILVER, .25)
    for f, z in enumerate(SILLS+[23.65]):
        h = 2.8 if f < 5 else 5.8
        w.panel(s, z, 3.2, h, pane(TEAL, 5, f, 4), .55)
        if m.detail:
            for a, b in ((-1.5, 1.5), (1.5, -1.5)):
                p = [w.pt(s+a, z+.1, .59), w.pt(s+b, z+h-.35, .59), w.pt(s+b, z+h-.1, .59), w.pt(s+a, z+.35, .59)]
                m.quad(*(p if b > a else p[::-1]), BRACE)
            w.panel(s, z, .1, h, SILVER, .62)
            w.panel(s, z+h*.55, 3.2, .09, SILVER, .64)
    # Shopfronts behind an arcade of square piers.
    for i in range(7):
        c = 3.25+i*6.2
        w.panel(c, 0, 5.2, 3.35, glass('263b43'), .04)
        if i in (1, 4, 6):
            w.panel(c-1.25, .85, 2.2, 2.3, lit('f2c58a'), .09)
        if m.detail:
            for k in (-1.3, 0, 1.3):
                w.panel(c+k, 0, .09, 3.35, SILVER, .13)
            w.panel(c, 2.6, 5.2, .1, SILVER, .15)
    for i in range(8):
        w.box(min(42.9, max(.55, .15+i*6.2)), -.5, 1, .55, 3.9, STUCCO, .27, False)
    w.box(21.7, 3.4, 43.2, .75, .75, metal('a7afb1'), .37)
    if m.detail:
        w.box(40.4, 3.1, 5, 2, .22, SILVER, 1.2)


def howard(m):
    w = m.wall((8.2, 41), (-34, 41))
    curtain_wall(m, w, 37, 42.05, 2, 6)
    joints(m, w, 0, 36.9)
    for i in range(5):
        s = 3.7+i*7.25
        for f, z in enumerate(SILLS):
            opening(m, w, s, z, 5, 2.7, i, f, 1)
        opening(m, w, s, 23.65, 5, 4.75, i, 5, 1, transoms=(.33, .65))
        w.panel(s, .1, 5, 4.7, glass('283f48'), .05)
        if i in (0, 3):
            w.panel(s+1.25, .7, 2.2, 2.5, lit('f2c58a'), .09)
        if m.detail:
            for k in (-2.45, 0, 2.45):
                w.panel(s+k, .1, .1, 4.7, SILVER, .12)
            w.panel(s, 3.3, 5, .12, SILVER, .14)
    w.panel(39.5, 0, 4, 3.4, glass('263b43'), .05)
    w.box(39.5, 3.4, 5, .5, .75, metal('a7afb1'), .25)


def rear(m):
    """Alley face with paired windows below five leaning glass bays."""
    w = m.wall((-34, -29), (49.8, -29))
    joints(m, w, 0, w.length)
    places = [c+k+34 for c in BAYS for k in (-2.75, 2.75)] + [71.2, 78.7]
    for i, s in enumerate(places):
        for f, z in enumerate(SILLS):
            opening(m, w, s, z, 3.8, 2.55, i, f, 7)
        if i >= 10:
            opening(m, w, s, 23.65, 3.8, 4.6, i, 5, 7, transoms=(.33, .65))
        if m.detail and i % 2:
            w.panel(s, .9, 3.4, 2.9, SHADE, .05)
    lo, hi = 23.4, 34.1
    for n, c in enumerate(BAYS):
        a, b = c-5.2, c+5.2

        def at(x, z, d=0):
            return (x, -29.2-1.15*(z-lo)/(hi-lo)-d, z)

        m.quad(at(a, lo), at(b, lo), at(b, hi), at(a, hi), SILVER)
        m.quad((a, -28.6, hi), at(a, hi), at(b, hi), (b, -28.6, hi), WHITE)
        m.quad((a, -28.95, lo), (b, -28.95, lo), at(b, lo), at(a, lo), SHADE)
        m.quad((a, -28.6, lo), at(a, lo), at(a, hi), (a, -28.6, hi), STUCCO)
        m.quad(at(b, lo), (b, -28.6, lo), (b, -28.6, hi), at(b, hi), STUCCO)
        for f in range(3):
            z0, z1 = lo+.35+f*3.42, lo+.35+f*3.42+3.2
            for i in range(4):
                x = a+.35+i*2.425
                m.quad(at(x, z0, .05), at(x+2.32, z0, .05), at(x+2.32, z1, .05), at(x, z1, .05),
                       pane(BLUE, i+4*n, f, 11))
            if m.detail:
                z = (z0+z1)/2
                m.quad(at(a+.35, z, .09), at(b-.35, z, .09), at(b-.35, z+.09, .09), at(a+.35, z+.09, .09), SILVER)


def beale(m):
    w = m.wall((49.8, -29), (49.8, -.4))
    joints(m, w, 0, w.length)
    for i in range(4):
        s = 3.6+i*7.13
        for f, z in enumerate(SILLS):
            opening(m, w, s, z, 4.7, 2.7, i, f, 5)
        opening(m, w, s, 23.65, 4.7, 4.75, i, 5, 5, transoms=(.33, .65))
        w.panel(s, .1, 4.7, 4.5, glass('283f48') if i != 1 else SHADE, .05)
        if m.detail:
            for k in (-2.3, 0, 2.3):
                w.panel(s+k, .1, .1, 4.5, SILVER, .1)


def top_floor(m):
    m.cap(MAIN, DECK, PAVING)
    parapet(m, TOP, DECK, ROOF, COPING, STUCCO, [WELL, PLANT])
    # Low walls around the three terraces.
    for a, b in (((8.2, 41), (-34, 41)), ((-34, 40.7), (-34, -2.5)), ((8.2, 10.4), (8.2, 40.7)),
                 ((-34, -23.3), (-34, -28.7)), ((-34, -29), (-28, -29)), ((33.8, -29), (49.8, -29)),
                 ((49.8, -28.7), (49.8, -.7)), ((49.8, -.4), (21.4, -.4))):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .3, 1, WHITE if a == (-34, 40.7) else STUCCO, -.15)
    # Glazed walls facing the terraces, room by room.
    for n, (a, b, count) in enumerate((((4, 29.2), (-32.2, 34.4), 12), ((-32.2, 34.4), (-32.2, -2.5), 12),
                                       ((4, 10.4), (4, 29.2), 6), ((39.4, -23), (39.4, -5.4), 6),
                                       ((-28, -23.3), (-28, -28.6), 2), ((-34, -23.3), (-28, -23.3), 2))):
        w = m.wall(a, b)
        step = (w.length-1)/count
        for i in range(count):
            w.panel(.5+(i+.5)*step, DECK+.25, step-.14, 3.1, pane(BLUE, i, n, 13), .05)
    # Thin roof sheltering the Fremont terrace, pierced above the Howard corner.
    slab = [(-35, 41.9), (-35, -2.5), (-32, -2.5), (-32, 34.9), (-28.5, 34.3), (-28.5, 41.9)]
    hole = circle(-31.7, 37.8, 1.05, 16 if m.detail else 8)
    m.sides(slab, 32.95, slab, 33.4, metal('a9b0af'))
    m.sides(hole[::-1], 32.95, hole[::-1], 33.4, SILVER)
    m.cap(slab, 33.4, ROOFING, [hole])
    m.cap(slab, 32.95, 'b8b8b1', [hole])
    for y in (40.3, 34.1, 27.9, 21.7, 15.5, 9.3, 3.1):
        m.column(-33.55, y, DECK, .2, 3.75, SILVER, 8 if m.detail else 4, cap=False)
    m.column(-29.4, 40.3, DECK, .2, 3.75, SILVER, 8 if m.detail else 4, cap=False)


def rooftop(m):
    # Light well with a lower equipment enclosure.
    m.sides(WELL[::-1], DECK, WELL[::-1], ROOF, STUCCO)
    parapet(m, [(28.2, -15), (38, -15), (38, -6.6), (28.2, -6.6)], ROOF, ROOF+.02, 34.75, STUCCO,
            [WELL], .3)
    m.box(33.3, -11.7, DECK, 7.7, 4.4, 5.35, metal('aab3b5'))
    # Penthouse over the elevator core, with an open cooling court.
    m.sides(PLANT, ROOF, PLANT, PLANT_TOP, 'd8d5cd')
    m.cap(PLANT, PLANT_TOP, ROOFING, [COOLING])
    m.sides(COOLING[::-1], 34, COOLING[::-1], PLANT_TOP, 'c9c8c1')
    m.cap(COOLING, 34, '8c9393')
    m.box(2.4, 1.3, 34, 3.9, 6.9, 3.4, metal('a2acae'))
    # The louvred recess on its alley side.
    m.box(-2, -15.35, 37.35, 14, 1.7, .5, ROOFING)
    # Low screens and a duct rack toward Beale.
    m.box(16.7, -20.2, ROOF, 15.6, .3, 1.35, 'd2d3ce', bottom=False)
    m.box(8.9, -19.8, ROOF, .3, 4, 1.35, 'd2d3ce', bottom=False)
    m.box(21, -12.8, ROOF+1.1, 10, 2.2, .85, metal('b4bcbd'))
    if not m.detail:
        return
    for i in range(10):
        m.box(-8.4+i*1.42, -16, ROOF, .22, .22, 3.65, SILVER, top=False, bottom=False)
    for x in (15.2, 21.4, 27.6):
        for y in (-15.9, -9.7):
            m.beam((x, y, ROOF), (x, y, ROOF+2.4), .12, SILVER, 4)
        m.beam((x, -15.9, ROOF+2.4), (x, -9.7, ROOF+2.4), .12, SILVER, 4)
    for y in (-15.9, -9.7):
        m.beam((15.2, y, ROOF+2.4), (27.6, y, ROOF+2.4), .12, SILVER, 4)
    for x, y in ((1.3, -.4), (3.5, -.4), (2.4, 2.7)):
        m.column(x, y, 37.4, .85, .4, '596365', 10)
    for x, y, r in ((7, -8, 1.1), (7, -11.8, 1.1), (-18, -10, .9)):
        m.box(x, y, PLANT_TOP, r*2, r*2, .7, SILVER, bottom=False)
    for x, y in ((-23, 25.8), (-23, -8.4), (-15, -22.4), (4, -23.5), (26, -26)):
        m.box(x, y, ROOF, 1.5, 1.5, .6, SILVER, bottom=False)


def terraces(m):
    # Lawn and shrubs over Howard Street.
    m.prism([(-9, 32.4), (5.6, 30.6), (5.6, 39.7), (-9, 39.7)], DECK, DECK+.75, 'c9c2b5', turf('64813f'))
    for x in (-25.2, -21.9, -18.9, -15.7):
        m.column(x, 38.1, DECK, .85, .65, 'a59d8f', 10 if m.detail else 5)
        m.ellipsoid(x, 38.1, DECK+.6, 1.15, 1.15, 1.35, '5f7743', 8 if m.detail else 5, 4 if m.detail else 3)
    # Square planter at the alley corner.
    m.box(-30.9, -25.9, DECK, 2.8, 2.8, .7, 'b3a897', bottom=False)
    m.ellipsoid(-30.9, -25.9, DECK+.6, 1.2, 1.2, 1.7, '5f7743', 8 if m.detail else 5, 4 if m.detail else 3)
    # Raised enclosure and shade frame on the Beale terrace.
    m.box(36.6, -26, DECK, 6.4, 5, 2.4, STUCCO, top=ROOFING, bottom=False)
    m.box(44, -7.8, DECK+2.45, 6, 4.4, .16, metal('929fa7'))
    if not m.detail:
        return
    for x in (41.4, 46.6):
        for y in (-9.6, -6):
            m.box(x, y, DECK, .16, .16, 2.45, SILVER, top=False, bottom=False)
    for i in range(5):
        m.box(48.3, -26+i*4.7, DECK, 1.4, 3, .6, 'a08a72', top='68804c', bottom=False)
    for i, y in enumerate((-25.5, -21, -16.5, -12.5)):
        m.box(43.6, y, DECK+.4, 2.1, .85, .1, '8d6b4f')
        m.box(43.6, y, DECK, .25, .25, .4, SHADE, top=False, bottom=False)


def build(m):
    m.sides(MAIN, -.6, MAIN, DECK, STUCCO)
    fremont(m)
    howard(m)
    rear(m)
    beale(m)
    top_floor(m)
    rooftop(m)
    terraces(m)
