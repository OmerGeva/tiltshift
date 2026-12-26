"""Brickell Flatiron, 1001 South Miami Avenue. Rippling balconies over a banded garage.

Outlines and levels were read from classified USGS laser returns. Everything between them
(glazing, party walls, screens, terraces) is an original simplification.
"""
from math import cos, hypot, sin, tau

from art import edges, glass, metal, scale, warm, water

# Garage outline, counterclockwise from the southwest corner. Two rounded lobes face south.
PODIUM = [(-20.8, -38.2), (-19.5, -40.7), (-17, -42), (-13.7, -41.6), (-10.6, -40), (-8.6, -38.4),
          (-7.9, -40.5), (-6.3, -42), (-1.4, -42), (3.5, -39.9), (6.2, -37.4), (8, -33.4), (14, -7),
          (20, 19.2), (22.8, 30), (23.2, 34.5), (21.7, 37.2), (19.5, 39), (16.7, 40.4), (14.5, 40.9),
          (-10.9, 40.8), (-14.4, 39.7), (-16, 39.5), (-18, 40.9), (-20.6, 41.2), (-22.4, 40), (-23.2, 38.5)]
# Balcony edge. The flag marks the points kept in the distant version.
TOWER = [(-20.7, -36.5, 1), (-19.4, -40.2, 1), (-16.9, -41.7, 1), (-14.2, -41.5, 0), (-11.2, -40, 1),
         (-8, -37.6, 0), (-5.2, -34.6, 0), (-3.6, -32.4, 1), (-.6, -33.2, 1), (1.9, -32, 0),
         (4, -29.5, 0), (5.3, -26.4, 1), (4.9, -22, 0), (4.7, -16, 1), (5.5, -11.5, 0), (6.9, -7, 1),
         (6.9, -3.5, 0), (6.4, .5, 0), (6.7, 4.8, 0), (8.8, 8.5, 1), (10, 12.5, 0), (10.3, 17, 0),
         (10, 23.5, 1), (11.5, 28.5, 0), (12.1, 34, 1), (11.8, 37.5, 0), (10, 39.7, 1), (7.5, 40.5, 0),
         (5.2, 40.4, 0), (3.4, 39.3, 0), (1, 40.4, 1), (-4, 40.8, 0), (-10.5, 40.8, 1), (-13.5, 40, 0),
         (-16, 38.4, 1), (-18.3, 40.8, 1), (-21.2, 40.8, 1), (-22.9, 39.3, 0), (-23.1, 36, 1),
         (-22.3, 14, 0), (-21.5, -10, 0)]
# Two storey penthouse and spa at the north end of the roof
TERRACE = [(-22.6, 11.5), (-20.9, 8.3), (-7.4, 2), (.7, 0), (4.6, .5), (6.4, 3.3), (8.7, 8.6), (10, 12.3),
           (10.2, 23.5), (11.2, 30), (11.6, 36), (9.8, 39.4), (6.6, 40.3), (3.4, 39.2), (1, 40.2),
           (-10.5, 40.6), (-13.5, 39.8), (-16, 38.2), (-18.4, 40.6), (-21.1, 40.6), (-22.8, 39.1), (-23, 36)]
ROOF = [(-22.2, 10.4), (-19.5, 7.7), (-14.3, 4.8), (-2.2, .4), (1.7, 0), (3.6, .5), (4.8, 2.1), (7.2, 9.4),
        (8, 16.9), (7.6, 20.2), (5.1, 26.7), (2.9, 28.5), (2.9, 32.5), (1.6, 36), (0, 37.6), (-3.5, 38.8),
        (-21, 38), (-21.6, 24)]
CROWN = [(-20.8, 11.4), (-18.7, 8.5), (-13, 6.2), (-3.4, 3.4), (-1, 2.8), (1.5, 3), (3.1, 4.5), (3.6, 7),
         (3.6, 13), (2.8, 28.5), (2.7, 32.4), (1.4, 35.8), (-.2, 37.4), (-3.5, 38.4), (-20.8, 37.7)]

DECK = 52.5
POOL = 197.2
LEVELS = ([55.85+3*i for i in range(31)] + [149.1+3.3*i for i in range(12)] + [189, 193])

PLACE = dict(name="Brickell Flatiron", at=[-80.1929193, 25.7639632], angle=0, group="tower",
             view=[-3, 0, 103, 17.22, 60, 38], anchor=[-9, 20, 216], detail=30,
             replace=[PODIUM],
             lot=dict(ground=[(-21.8, -39), (-20.2, -41.8), (-17, -43.1), (-6.4, -43.1), (-1.2, -43.1), (4.1, -40.8),
                              (7.1, -38), (9, -33.8), (15, -7.2), (21, 19), (23.9, 29.9), (24.3, 34.8),
                              (22.6, 37.9), (20, 39.9), (17, 41.4), (14.6, 42), (1.2, 42), (-1.5, 45),
                              (-8, 47.2), (-16.3, 47.4), (-20.5, 46), (-23.3, 43), (-24.3, 38.6)],
                      surface="plaza"))

GLASS = glass("465663")
LOBBY = glass("4c5d68")
RAIL = glass("8796a0")
SLAB = "d9dad7"
SOFFIT = "8f9496"
FIN = metal("596269")
GARAGE = metal("4a5157")
LOUVER = metal("9ba2a5")
DECKING = "cfcac0"  # plain paint, since the live map fades paving materials
WHITE = "e6e6e1"
PLANT = metal("949c9f")
FAN = metal("454c50")
WATER = water("46b5cc")
GREEN = "5f8352"


def grow(ring, d):
    """Mitred offset with one output point per input point. Positive is outward."""
    n, out = len(ring), []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % n]
        a, b = hypot(x-ax, y-ay), hypot(bx-x, by-y)
        ux, uy, vx, vy = (y-ay)/a, (ax-x)/a, (by-y)/b, (x-bx)/b
        k = d/max(.45, 1+ux*vx+uy*vy)
        out.append((x+(ux+vx)*k, y+(uy+vy)*k))
    return out


def shelf(m, inner, outer, z, tint, up=True):
    for (a, b), (c, d) in zip(edges(inner), edges(outer)):
        q = [(*c, z), (*d, z), (*b, z), (*a, z)]
        m.quad(*(q if up else q[::-1]), tint)


def slab(m, ring, z, top, tint, cap):
    m.prism(ring, z, top, tint, cap=cap, bottom=m.detail)


def garage(m):
    # Tall glass shopfronts under fourteen woven metal bands.
    shop = grow(PODIUM, -1.1)
    m.sides(shop, -.5, shop, 6.6, LOBBY)
    m.prism(PODIUM, 6.6, DECK, GARAGE, cap=DECKING, bottom=True)
    face = grow(PODIUM, .28)
    coarse = [p for i, p in enumerate(face) if i not in (3, 8, 11, 12, 13, 17, 20)]
    m.sides(PODIUM, 6.4, face, 6.7, SLAB)
    for i in range(14):
        z = 6.9+i*3.27
        if m.detail:
            # A leaning profile gives the bands their rippled shade.
            m.sides(grow(PODIUM, .08), z, face, z+1.25, LOUVER)
            m.sides(face, z+1.25, grow(PODIUM, .08), z+2.05, LOUVER)
        else:
            m.sides(coarse, z, coarse, z+1.95, LOUVER)
    m.sides(face, DECK-.1, face, DECK+1.1, RAIL)
    inside = grow(PODIUM, -.1)
    m.sides(inside[::-1], DECK, inside[::-1], DECK+1.1, RAIL)
    shelf(m, inside, face, DECK+1.1, SLAB)
    for j, w in enumerate(m.walls(shop)):
        n = max(1, round(w.length/4.2))
        for i in range(n):
            s = w.length*(i+.5)/n
            if (i*5+j*3) % 7 < 3:
                w.panel(s, .7, w.length/n-.7, 3.5, warm("b59a72"), .07)
            if m.detail:
                w.box(s+w.length/n/2-.25, -.4, .5, .5, 7, SLAB, .3, False)
    if m.detail:
        for j, w in enumerate(m.walls(face)):
            if w.length > 9 or w.a[1] > 0:
                continue
            for f in range(14):
                n = max(1, round(w.length/4.2))
                for i in range(n):
                    s = w.length*(i+.25+.5*(f % 2))/n
                    w.panel(s, 7.05+f*3.27, .55, 1.6, GARAGE, .02)
    for ring in [[(10.1, 11.7), (13.7, 10.7), (18.4, 29.1), (14.3, 30)]]:
        m.cap(scale(ring, 1.05, 14.1, 20.4), DECK+.05, WHITE)
        m.cap(ring, DECK+.11, WATER)
    # The curved arrival canopy at Tenth Street
    canopy = [(0, 41), (-1.2, 43), (-3.4, 44.8), (-8, 46), (-16, 46.3), (-19.5, 45.2), (-22, 43), (-22.7, 40.8)]
    m.prism(canopy, 9.7, 10.4, SLAB, cap=WHITE, bottom=True)
    if m.detail:
        for x, y in [(-3.6, 43.7), (-9.5, 45), (-15.5, 45.3), (-20, 43.4)]:
            m.column(x, y, 0, .3, 9.7, SLAB, 8, cap=False)


def shaft(m):
    outer = [p[:2] for p in TOWER if m.detail or p[2]]
    inner = grow(outer, -1.65)
    m.sides(inner, DECK, inner, POOL, GLASS)
    for i, z in enumerate(LEVELS):
        if m.detail:
            m.sides(outer, z-.36, outer, z, SLAB)
            shelf(m, inner, outer, z, SOFFIT)
            shelf(m, inner, outer, z-.36, SOFFIT, False)
            guard = grow(outer, -.12)
            m.sides(guard, z, guard, z+1.05, RAIL)
        else:
            m.sides(outer, z-.4, outer, z+.55, "b3b8ba")
    # Lit rooms sit on the same full-detail wall lines at both scales.
    room = grow([p[:2] for p in TOWER], -1.65)
    for j, w in enumerate(m.walls(room)):
        n = max(1, round(w.length/3.6))
        for i in range(n):
            s = w.length*(i+.5)/n
            for f, z in enumerate([DECK]+LEVELS):
                if (j*37+i*23+f*29+(j+i)*f*7+f*f*3) % 101 < 5:
                    w.panel(s, z+.35, min(2.1, w.length/n*.72), 2.05, warm("8d7a5f"), .2)
            if m.detail:
                w.panel(s+w.length/n/2, DECK, .16, POOL-DECK, FIN, .06)
        if m.detail and w.length > 12:
            # Balcony party walls on the straight Miami Avenue front
            for i in range(1, round(w.length/8)):
                s = w.length*i/round(w.length/8)
                w.box(s, DECK, .16, .9, POOL-DECK, FIN, .45, False)


def terrace(m):
    outer = [p[:2] for p in TOWER if m.detail or p[2]]
    slab(m, outer, POOL-.45, POOL, SLAB, DECKING)
    guard = grow(outer, -.15)
    m.sides(guard, POOL, guard, POOL+1.1, RAIL)
    m.sides(guard[::-1], POOL, guard[::-1], POOL+1.1, RAIL)
    pool = [(-15.8, 3.6), (-15.1, -10.6), (-11, -12.2), (-10.1, -11.4), (-9.9, -7.4), (-7.8, -5.7),
            (-4.3, -6.6), (-4.1, -.9), (-7.8, 1.5), (-14.5, 4.4)]
    m.cap(pool, POOL+.07, WATER)
    ovals = [(-1.9, -26.6, 2.6, 1.5, .55), (-13, -33, 2.8, 1.5, .5)]
    for x, y, a, b, t in ovals:
        for k, z, tint in ((1.28, .05, WHITE), (1, .12, WATER)):
            ring = [(x+a*k*cos(q)*cos(t)-b*k*sin(q)*sin(t), y+a*k*cos(q)*sin(t)+b*k*sin(q)*cos(t))
                    for q in (tau*i/14 for i in range(14))]
            m.cap(ring, POOL+z, tint)
    m.box(1, -3, POOL, 1.5, 4.6, .12, WATER)
    # White rimmed stair and lift enclosures south of the pool
    west = [(-19.5, -30), (-17.6, -31), (-15.2, -30.8), (-9.8, -27.8), (-6.7, -26.4), (-6.3, -18.2),
            (-8.6, -16.8), (-18.4, -12.7), (-20.1, -13), (-20.1, -23)]
    east = [(-4.8, -30), (-3.8, -21.4), (-1, -22.6), (1.4, -22.2), (2.8, -20.8), (4.6, -10.2),
            (3.4, -9), (-3.4, -8), (-4.4, -9), (-5, -14)][1:]
    for ring in (west, east):
        well = grow(ring, -.9)
        m.prism(ring, POOL, 202.5, WHITE, cap=False)
        shelf(m, well, ring, 202.5, WHITE)
        m.sides(well[::-1], 200.7, well[::-1], 202.5, WHITE)
        m.cap(well, 200.7, "bfc1bd")
    m.box(-14.4, -21.5, 200.7, 4.2, 4.6, 1.3, PLANT)
    if m.detail:
        for x, y, r in [(-5.4, -13.2, 1), (-5.9, -15.4, .9), (-5.4, -10.8, .9)]:
            m.ellipsoid(x, y, POOL+1.1, r, r, 1.2, GREEN, 7, 4)
        for i in range(7):
            m.box(-18.6, -9+1.9*i, POOL, 1.9, .7, .4, WHITE, bottom=False)
        for i in range(6):
            m.box(3.7, -7.4+1.9*i, POOL, 1.6, .7, .4, WHITE, bottom=False)
        for i in range(6):
            y = 11.4+2.15*i
            x = 16+.24*(y-11.4)
            m.box(x, y, DECK, 1.7, .7, .4, WHITE, .24, bottom=False)


def penthouse(m):
    for ring, low, high, top, back in ((TERRACE, POOL, 200.95, 201.4, 2.3), (ROOF, 201.4, 206.4, 207.05, 1.6)):
        wall = grow(ring, -back)
        m.sides(wall, low, wall, high, GLASS)
        slab(m, ring, high, top, SLAB, WHITE)
        for j, w in enumerate(m.walls(wall)):
            n = max(1, round(w.length/2.6))
            for i in range(n):
                s = w.length*(i+.5)/n
                if (j*3+i*5+int(low)) % 9 < 2:
                    w.panel(s, low+.4, w.length/n*.76, high-low-.9, warm("8d7a5f"), .08)
                if m.detail:
                    w.panel(s+w.length/n/2, low, .14, high-low, FIN, .06)
    guard = grow(TERRACE, -.15)
    m.sides(guard, 201.4, guard, 202.45, RAIL)
    # The metal crown climbs from the pool side to the north end.
    def lip(p):
        return 210.05+(p[1]-2.8)*.065

    back = grow(CROWN, -.35)
    for (a, b), (c, d) in zip(edges(CROWN), edges(back)):
        m.quad((*a, 207.05), (*b, 207.05), (*b, lip(b)), (*a, lip(a)), LOUVER)
        m.quad((*d, 207.05), (*c, 207.05), (*c, lip(c)), (*d, lip(d)), PLANT)
        m.quad((*a, lip(a)), (*b, lip(b)), (*d, lip(d)), (*c, lip(c)), SLAB)
    if m.detail:
        for w in m.walls(CROWN):
            n = max(1, round(w.length/1.5))
            for i in range(n):
                u, v = w.length*i/n, w.length*(i+1)/n
                h = min(lip(w.a), lip(w.b))-207.5
                for k in range(2):
                    lo = 207.35+k*h/2
                    p = [w.pt(u+.16, lo+.12, .04), w.pt(v-.16, lo+.12, .04),
                         w.pt(v-.16, lo+h/2-.12, .04), w.pt(u+.16, lo+h/2-.12, .04)]
                    skew = p[1:]+p[:1] if (i+k) % 2 else p
                    m.tri(*skew[:3], FIN)
    # Four cooling fans and the long air handlers inside the screen
    m.box(-14.4, 29.1, 207.05, 7, 11, 2.2, PLANT)
    for x in (-16.1, -12.7):
        for y in (26.5, 31.7):
            m.column(x, y, 209.25, 1.5, .25, FAN, 10 if m.detail else 8)
    for x, y, w, d, top in [(-6.6, 12.3, 2.2, 12.5, 210.3), (-1.8, 12.4, 2.4, 12.5, 210.2),
                            (-6.6, 23.4, 4.6, 4.4, 211.7), (-12.6, 14, 3, 4, 208.6)]:
        m.box(x, y, 207.05, w, d, top-207.05, PLANT, bottom=False)


def build(m):
    garage(m)
    shaft(m)
    terrace(m)
    penthouse(m)
