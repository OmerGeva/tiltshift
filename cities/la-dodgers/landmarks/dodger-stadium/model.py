"""Dodger Stadium. A terraced mid-century ballpark set into the side of a ravine.

Every station walks counterclockwise from the left field end, behind home
plate, to the right field end. It holds the inner lip of the roof canopy, the
unit vector toward the field, the distance from the lip to the field wall, and
the terrain height just outside the rear wall.
Heights are metres above the playing surface. All were measured in USGS lidar.
"""
from math import atan2, cos, hypot, pi, sin
from art import (Paint, along, clay, convex_parts, display, edges, glass, lit, metal,
                 rectangle, seats, turf, window)
from architecture import stand

SURVEY = [
    (-76.8,95.3,0.707,-0.707,41.6,4.4), (-87.9,82.8,0.807,-0.591,41.3,7.4), (-95.8,66.1,0.938,-0.346,41.7,10.5),
    (-100,50,0.997,-0.073,43.6,14), (-99.7,25,0.999,0.036,50.1,19.8), (-98,-5,0.999,0.054,50.7,24),
    (-95.2,-38.7,0.995,0.098,49.6,24.9), (-90,-63.6,0.933,0.359,50.7,26.5), (-81.3,-79.2,0.83,0.558,51,29.2),
    (-72.2,-90.1,0.653,0.757,51.5,31.1), (-58.5,-100.1,0.461,0.887,51.5,32.2), (-41.4,-107.2,0.226,0.974,51.9,31),
    (-20,-109,-0.03,1,52.1,27.6), (0.2,-106,-0.305,0.952,52.6,25.4), (22.5,-93.4,-0.476,0.879,50.5,25.8),
    (48.7,-76.6,-0.508,0.861,51.5,23.8), (73.2,-60.8,-0.518,0.855,49.6,19.5), (88.5,-50.2,-0.616,0.788,47,14.9),
    (100.1,-38.7,-0.821,0.571,46.8,11), (108.9,-24.2,-0.948,0.319,45.9,8.7), (113.8,-9.9,-0.988,0.156,43.6,5.9),
    (115.5,-1.3,-0.996,0.085,42.5,5)]


def sections(stations, most=20):
    """Halve the long straight sections so that the aisles are evenly spaced."""
    out = stations[:1]
    for a, b in zip(stations, stations[1:]):
        if hypot(b[0]-a[0], b[1]-a[1]) > most:
            out.append(along(a, b, .5))
        out.append(b)
    return out


STATIONS = sections(SURVEY)
# The top deck rises only behind the infield, between these two stations.
HOME = tuple(next(i for i, s in enumerate(STATIONS) if s[0] == x) for x in (-95.2, 22.5))

FIELD = [(-32.5,-56.2), (-25,-57.2), (-17.5,-56.5), (-6.2,-52.5), (12.5,-38.8), (37.5,-22.5),
         (60,-13), (68.8,-7.5), (73.2,2.5), (73.2,12.5), (67.5,25), (56.2,42.5), (43.8,57.5),
         (33.8,67.5), (22.5,71.2), (-7.5,72.5), (-30,71.8), (-45,67.5), (-52.5,62.5),
         (-56.2,55), (-57,48.8), (-53.8,35), (-48.8,25), (-47.5,5), (-47,-25), (-45,-40),
         (-41.2,-48.8)]
GRASS = [(-30.5,-51.7), (-24.9,-52.4), (-18.6,-51.8), (-8.5,-48.2), (9.9,-34.7), (34.9,-18.5),
         (57.8,-8.7), (65,-4.2), (68.5,3.5), (68.5,11.4), (63.3,22.7), (52.4,39.7), (40.2,54.3),
         (31.2,63.3), (21.6,66.5), (-7.5,67.7), (-29.3,67), (-43,63.1), (-48.8,59.2),
         (-51.6,53.6), (-52.1,49), (-49.2,36.6), (-44,25.8), (-42.7,5.1), (-42.2,-24.6),
         (-40.3,-38.7), (-37.3,-45.8)]
HOMEPLATE, TURN = (-24.5,-40), .305


def ring_at(s, stations=STATIONS):
    return [(x+u*s, y+v*s) for x, y, u, v, *_ in stations]


# Behind the pavilions, walking from right field to left field.
OUTFIELD = [(103,6), (99,21), (89,45), (76,64), (63,79), (51.5,88), (28,97.5), (12,100),
            (-10,101), (-33,99), (-47,96), (-65,90)]
FOOTPRINT = ring_at(-14)+OUTFIELD

PLACE = dict(name="Dodger Stadium", at=[-118.23994583, 34.07377462], angle=0,
             group="stadium", order=1, detail=110, replace=[], cut=convex_parts(FOOTPRINT),
             view=[6, -4, 12, 17.45, 52, 58], anchor=[-20, -109, 44])

CONCRETE, PALE, SHADE = "cbc5b5", "e6e1d3", "8f8c84"
YELLOW, ORANGE, TURQUOISE, SKY = "e6c04f", "dd9750", "6fb3b9", "7fabd0"
BENCH, BLUE, DARK = "dfa652", "2f6399", "39444c"
ROOF, STEEL = metal("a9bac1"), metal("a9b2b5")


def at(x, y):
    c, s = cos(TURN), sin(TURN)
    return HOMEPLATE[0]+x*c-y*s, HOMEPLATE[1]+x*s+y*c


def field(m):
    m.cap(FIELD, .2, clay("a9674a"))
    m.cap(GRASS, .26, turf("5f9a4c"))
    if m.detail:
        # Mown bands run parallel to the line from home to second base.
        a = TURN+pi/4
        for k in range(-7, 8, 2):
            band = GRASS
            for sign, limit in ((1, k*7.4), (-1, (k+1)*7.4)):
                kept = []
                for p, q in edges(band):
                    u, v = (sign*((r[0]-HOMEPLATE[0])*-sin(a)+(r[1]-HOMEPLATE[1])*cos(a)-limit)
                            for r in (p, q))
                    if u >= 0:
                        kept.append(p)
                    if u*v < 0:
                        kept.append(along(p, q, u/(u-v)))
                band = kept
            if len(band) > 2:
                m.cap(band, .30, turf("6ca857"))
    mound = at(13.04, 13.04)
    n = 24 if m.detail else 10
    arc = [(mound[0]+29*cos(t), mound[1]+29*sin(t)) for t in
           (TURN-.41+2.39*i/n for i in range(n+1))]
    m.cap(arc+[at(-1.5,27.6), at(-1.5,-1.5), at(27.6,-1.5)], .35, clay("c58150"))
    m.cap(rectangle(*at(13.71,13.71), 24.2, 24.2, TURN), .40, turf("5f9a4c"))
    m.column(*at(0,0), .36, 4, .06, clay("c58150"), 16 if m.detail else 8)
    m.column(*mound, .41, 2.75, .26, clay("bd7a4c"), 16 if m.detail else 7, 2.0)
    for p in (at(100.2,0), at(0,100.2)):
        m.wire((*at(0,0), .47), (*p, .47), .1, "fffbea")
        m.column(*p, .3, .16, 29, Paint("f0c23c"), 5)
    if m.detail:
        for i, j in ((0,0), (1,0), (1,1), (0,1)):
            m.box(*at(i*27.43, j*27.43), .43, .6, .6, .14, "fffaf0", TURN)
    # Low padding along the stands and a taller fence across the outfield.
    for i, (a, b) in enumerate(edges(FIELD)):
        h = 2.4 if 8 <= i <= 18 else 1.15
        w = m.wall(b, a)
        w.box(w.length/2, .1, w.length+.2, .5, h, BLUE, -.28, top=PALE)


def tiers(m):
    """Seating decks. Each is drawn from right field round to left field."""
    def deck(front, back, z, top, rows, color, base, a=0, b=len(STATIONS)-1):
        span = STATIONS[a:b+1][::-1]
        if isinstance(front, (int, float)):
            near = ring_at(front, span)
        else:
            near = [(x+u*front(e), y+v*front(e)) for x, y, u, v, e, _ in span]
        stand(m, near, ring_at(back, span), z, top, rows, color, CONCRETE, base=base, aisle=1.1)
    lip = lambda e: min(40, e-2)
    deck(lip, 26.2, 1.1, 4, 9, YELLOW, -.3)
    deck(26, 19, 7.2, 9.3, 5, ORANGE, 3.6)
    a, b = HOME
    for lo, hi in ((0, a), (b, len(STATIONS)-1)):
        deck(20, 0, 17.8, 28.4, 18, TURQUOISE, 15.9, lo, hi)
    deck(20, 9, 17.8, 23.6, 10, TURQUOISE, 15.9, a, b)
    deck(10, 0, 29.8, 35.8, 9, SKY, 27.6, a, b)
    span = STATIONS[::-1]
    for i, ((x, y, u, v, e, _), (p, q, r, s, f, _)) in enumerate(zip(span, span[1:])):
        def quad(s0, z0, s1, z1, tint):
            """A band whose face looks at the field when it rises outward."""
            m.quad((x+u*s0, y+v*s0, z0), (p+r*s0, q+s*s0, z0),
                   (p+r*s1, q+s*s1, z1), (x+u*s1, y+v*s1, z1), tint)
        # The club level sits behind glass under the reserve deck.
        quad(19, 9.3, 18.6, 13.6, glass("46606c"))
        quad(20.4, 13.6, 20.4, 14.7, PALE)
        quad(20.4, 14.7, 18, 14.7, "a8b6ba")
        quad(18, 14.7, 18, 15.9, DARK)
        quad(20.06, 16.5, 20.06, 17.5, "8fc4cb")
        quad(26.06, 5.6, 26.06, 6.7, "e9b27c")
        # Field boxes between the walkway and the wall.
        j = len(STATIONS)-1-i
        if min(e, f) > 44:
            d, g = e-1, f-1
            club = HOME[0] < j <= HOME[1]
            tint = seats("8b9194" if club else "5d93bd")
            rows = 4 if m.detail else 1
            for k in range(rows):
                near, far = k/rows, (k+(.82 if m.detail else 1))/rows
                z = .75+.09*k
                m.quad((x+u*(d+(40-d)*near), y+v*(d+(40-d)*near), z),
                       (p+r*(g+(40-g)*near), q+s*(g+(40-g)*near), z),
                       (p+r*(g+(40-g)*far), q+s*(g+(40-g)*far), z),
                       (x+u*(d+(40-d)*far), y+v*(d+(40-d)*far), z), tint)
        if j in range(HOME[0]+1, HOME[1]+1):
            quad(10.06, 28.3, 10.06, 29.4, "a6cbe4")
    # Dugouts face each other across the infield.
    for x, y, angle in ((-49.4,-21,pi/2), (3.6,-50,.61)):
        m.box(x, y, .3, 22, 3.6, 1.25, DARK, angle, top=BLUE)


def shell(m):
    """Concourses, rear walls and the thin folded roof over the last rows."""
    span = STATIONS[::-1]
    last = len(STATIONS)-1
    for i, (one, two) in enumerate(zip(span, span[1:])):
        j = last-1-i
        home = HOME[0] <= j < HOME[1]
        floor, top = (38.2, 40.5) if home else (27.5, 34.9)
        def p(k, s, z):
            x, y, u, v, *_ = one if k == 0 else two
            return x+u*s, y+v*s, z
        def mid(t, s, z):
            return along(p(0, s, z), p(1, s, z), t)
        m.quad(p(0,0,floor), p(1,0,floor), p(1,-15,floor), p(0,-15,floor), CONCRETE)
        if home:
            m.quad(p(0,0,35.8), p(1,0,35.8), p(1,0,38.2), p(0,0,38.2), PALE)
        # Outer wall, facing away from the field. Lower storeys meet the slope.
        w = m.wall(p(1,-15,0)[:2], p(0,-15,0)[:2])
        foot = min(one[5], two[5])-5
        w.panel(w.length/2, foot, w.length, floor+1.1-foot, CONCRETE, 0)
        q = m.wall(p(0,-15,0)[:2], p(1,-15,0)[:2])
        q.panel(q.length/2, floor, q.length, 1.1, PALE, 0)
        levels = [(z, h) for z, h in [(3.6,3.7), (10.2,4.2), (18.4,6.2)]+([(28.8,6.4)] if home else [])
                  if z+h > foot+5]
        for z, h in levels:
            w.panel(w.length/2, z, w.length, h, glass("4d5a5f"), .06)
            if m.detail:
                w.panel(w.length/2, z+h, w.length, .7, PALE, .18)
        n = max(1, round(w.length/8.4))
        for k in range(n):
            s = w.length*(k+.5)/n
            if m.detail:
                w.box(w.length*k/n, foot, .8, .9, floor+1.8-foot, PALE, .3, top=PALE)
            if levels and (j*3+k) % 5 == 1:
                z, h = levels[(j+k) % len(levels)]
                w.panel(s, z+.5, 2.6, h*.55, window("ffc57f"), .1)
        # Canopy. Its folds are shallow, about 9 metres apart, and drain inward.
        folds = 2*max(1, round(w.length/9)) if m.detail else 1
        lip = top+1.85
        for k in range(folds):
            s, t = k/folds, (k+1)/folds
            u, v = ((.17,-.17) if k % 2 == 0 else (-.17,.17)) if m.detail else (0,0)
            A, B = mid(s,0,lip+u), mid(t,0,lip+v)
            C, D = mid(t,-10,top+v), mid(s,-10,top+u)
            m.quad(A, B, C, D, ROOF)
            low = [(x, y, z-.45) for x, y, z in (A, B, C, D)]
            m.quad(low[0], low[1], B, A, "a9cfdf")
            if m.detail:
                m.quad(low[3], low[2], low[1], low[0], "b9c6c8")
                m.quad(low[2], low[3], D, C, PALE)
        for k in range(n if m.detail else 1):
            t = (k+.5)/n if m.detail else .5
            x, y, z = mid(t, -7, floor)
            m.column(x, y, z, .28, top+.1-z, PALE, 5, cap=False)
    for k in HOME:
        x, y, u, v, *_ = STATIONS[k]
        section = [(-15,27.5,39.3), (0,28.4,38.2), (0,28.4,35.8), (10,23,29.8)]
        for (s, lo, hi), (t, lo2, hi2) in zip(section, section[1:]):
            if s != t:
                f = [(x+u*s,y+v*s,lo), (x+u*t,y+v*t,lo2), (x+u*t,y+v*t,hi2), (x+u*s,y+v*s,hi)]
                m.quad(*(f if k == HOME[1] else f[::-1]), PALE)
    # The stepped section is exposed at both ends of the horseshoe.
    for k in (0, last):
        x, y, u, v, e, _ = STATIONS[k]
        x, y = (x+v*.15, y-u*.15) if k else (x-v*.15, y+u*.15)
        for s, t, hi, hi2 in ((-15,0,28.6,28.6), (0,20,28.6,18), (20,26,9.4,7.4), (26,e-2,4.2,1.3)):
            f = [(x+u*s,y+v*s,-1), (x+u*t,y+v*t,-1), (x+u*t,y+v*t,hi2), (x+u*s,y+v*s,hi)]
            m.quad(*(f if k else f[::-1]), PALE)
    # Stair and lift towers at each end, with their upper links.
    for x, y, w, d, a, link in ((-90.1,109.3,7.5,10.6,.66,(-85.2,105.6)),
                                (134.9,-3.5,9.3,9.6,.1,(130,-2.6))):
        m.box(x, y, -1, w, d, 34, PALE, a, top=CONCRETE)
        m.box(*link, 26.5, 5, 5, 6.5, "8fc4cb", a)
        if m.detail:
            for z in (6, 13, 20, 27):
                m.box(x, y, z, w+.3, d+.3, .7, "8fc4cb", a, top=False, bottom=False)
    m.box(-59.1, -108.9, 38, 7.9, 7.9, 8.6, PALE, .49, top=SHADE)
    # Terrace entrance pavilions. Each serves the seating tier at its own grade.
    for x, y, w, d, z, a in ((-122,18.7,15,24,31.4,0), (-122,-40,20,23,32.6,.04),
                             (80.5,-85.5,20,15,31.4,.53)):
        m.box(x, y, 14, w, d, z-14, PALE, a, top="d3d2ca")
        m.box(x, y, z-3.1, w+3, d+3, .5, "7dbbd3", a)
        if m.detail:
            m.box(x, y, z, w*.4, d*.35, 1.1, SHADE, a)


def pavilion(m, back, front, edge, phase):
    """Outfield bleachers under a zigzag roof that rises toward the field.

    All three paths run left to right as seen from home plate, reversed so
    each deck faces the infield.
    """
    walk = [along(a, b, .52) for a, b in zip(edge, front)]
    rear = [along(a, b, .12) for a, b in zip(back, front)]
    stand(m, edge, walk, 2.7, 5.5, 7, BENCH, CONCRETE, base=-.3, aisle=1.1)
    for (a, b), (c, d) in zip(zip(walk, walk[1:]), zip(front, front[1:])):
        m.quad((*a,5.5), (*b,5.5), (*d,5.5), (*c,5.5), "c8a56c")
    stand(m, front, rear, 5.7, 8.4, 5, BENCH, CONCRETE, base=5.4, aisle=1.1)
    for (a, b), (c, d) in zip(zip(rear, rear[1:]), zip(front, front[1:])):
        w = m.wall(b, a)
        w.panel(w.length/2, -1, w.length, 10.6, CONCRETE, .05)
        w.panel(w.length/2, 2.9, w.length, 3, glass("52646b"), .12)
    # Fold lines alternate every 3.8 m, as measured along the roof.
    k = phase
    for (a, b), (c, d) in zip(zip(back, back[1:]), zip(front, front[1:])):
        n = 2*max(1, round(hypot(d[0]-c[0], d[1]-c[1])/7.6))
        for i in range(n):
            s, t = i/n, (i+1)/n
            u, v = (.48,-.48) if k % 2 == 0 else (-.48,.48)
            k += 1
            A, B = (*along(c,d,s), 12.1+u), (*along(c,d,t), 12.1+v)
            C, D = (*along(a,b,t), 11.1+v), (*along(a,b,s), 11.1+u)
            m.quad(A, B, C, D, metal("eceeea"))
            low = [(x, y, z-.35) for x, y, z in (A, B, C, D)]
            m.quad(low[0], low[1], B, A, "f3f1e8")
            if m.detail:
                m.quad(low[3], low[2], low[1], low[0], "c4cbca")
                m.quad(low[2], low[3], D, C, "f3f1e8")
            if u > 0 and (m.detail or i == 0):
                p = along(along(c,d,s), along(a,b,s), .3)
                m.column(*p, 5.5, .2, 6.6, PALE, 5, cap=False)


def lights(m, x, y, z, width, inward, low):
    """A long bank of field lamps, standing on slim posts."""
    ux, uy = inward
    a = atan2(ux, -uy)
    dx, dy = width/2*cos(a), width/2*sin(a)
    w = m.wall((x-dx, y-dy), (x+dx, y+dy))
    for k in range(4 if m.detail else 2):
        s = width*(k+.5)/(4 if m.detail else 2)
        w.box(s, low, .5, .5, z-low, STEEL, -.3)
    w.box(width/2, z, width, .7, 7, metal("717c81"), -.2)
    for j in range(4):
        w.panel(width/2, z+.45+1.65*j, width-.7, 1.05, lit("fff3d2"), .2)
    if m.detail:
        n = round(width/1.9)
        for k in range(1, n):
            w.panel(width*k/n, z+.2, .5, 6.6, metal("717c81"), .27)
    m.light(*w.xy(width/2, 2), z+3, 16, "ffefcb")


def scoreboard(m, x, y, inward):
    """A blank elongated hexagon, the shape of the original boards."""
    ux, uy = inward
    a = atan2(ux, -uy)
    c, s = cos(a), sin(a)
    def face(grow, out):
        return [(x+u*c+out*ux, y+u*s+out*uy, z) for u, z in
                ((-9.6-grow,14.2-grow), (9.6+grow,14.2-grow), (13.4+grow*1.4,23.8),
                 (9.6+grow,33.3+grow), (-9.6-grow,33.3+grow), (-13.4-grow*1.4,23.8))]
    front, rear = face(0, 1.8), face(0, -2.2)
    for ring, tint in ((front, metal("4f6472")), (rear[::-1], "77858b")):
        for i in range(1, 5):
            m.tri(ring[0], ring[i], ring[i+1], tint)
    for (p, q), (r, t) in zip(edges(front), edges(rear)):
        m.quad(p, r, t, q, "9cc7d6")
    screen = face(-1.1, 1.95)
    for i in range(1, 5):
        m.tri(screen[0], screen[i], screen[i+1], display("2a5f8f"))
    for u in (-6.5, 6.5):
        m.box(x+u*c, y+u*s, -1, 1.3, 1.6, 16.5, STEEL, a)


def outfield(m):
    left = ([(22.7,94), (12.5,96.4), (-10,97), (-32.5,95), (-47,92.3)],
            [(25,88.2), (10,90), (-10,90.8), (-30,89), (-45.5,86)],
            [(22.6,74.5), (10,76.2), (-8,76.8), (-28,76), (-43.5,73.6)])
    right = ([(95.5,20.8), (92,30.5), (86.2,44), (75,61.2), (62.5,75), (52.5,82.5)],
             [(87.5,18.3), (86.2,25), (80,40), (70,56.2), (58.7,68.8), (47.5,77.5)],
             [(75.7,17.2), (70.5,31), (61.2,46), (51,59), (44.5,64.8), (40.2,67.5)])
    pavilion(m, *left, 0)
    pavilion(m, *right, 1)
    # Bullpens on both sides, and the lawn that serves as the batter's eye.
    for ring in ([(-55.5,85), (-49,86.5), (-45,72.5), (-50.5,71)],
                 [(77,6.3), (96,8), (95.4,17.6), (76.6,14)],
                 [(25,73.4), (34.5,70), (47,79.5), (29,88)]):
        m.cap(ring, .22, turf("578f49"))
    # An elevated promenade joins the two pavilions and both ends of the bowl.
    path = [(-67,91), (-48,94.6), (-33,97.7), (-10,99.7), (12.5,99), (29,95.8), (51,84.5),
            (64.5,77), (77.5,63), (88.5,45), (96.5,28), (102.5,13), (108.5,2.4)]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        half = w.length/2
        w.box(half, 7.9, w.length+.6, 3.8, .7, CONCRETE, top="d5d1c5")
        w.panel(half, 8.6, w.length, 1.05, "8fc4cb", -1.85)
        r = m.wall(b, a)
        r.panel(half, 8.6, w.length, 1.05, "8fc4cb", -1.85)
        r.panel(half, 8.6, w.length, 1.05, "8fc4cb", 1.9)
        w.panel(half, 8.6, w.length, 1.05, "8fc4cb", 1.9)
        # Retaining wall down to the sunken field, with gates between pavilions.
        w.box(half, -1, w.length, .5, 5.4, "bdb6a6", -1.5)
        if m.detail or i % 2:
            w.box(.4, -1, .8, .8, 8.9, PALE, 0, top=False)
        if i in (0, 5, 11):
            for s in (.3, .7):
                w.box(w.length*s, 3.4, 4.6, .7, 3.5, DARK, -1.6)
                w.box(w.length*s, 6.9, 5.4, 1.6, .5, "7dbbd3", -1.7)
    # The center field service building, with a blue canopy toward the entry.
    hall = rectangle(41.6, 95.4, 18.8, 9.5, -.45)
    m.prism(hall, -1, 12.2, PALE, SHADE)
    entry = m.wall(hall[2], hall[3])
    entry.panel(9.4, 1.4, 17, 4.2, glass("46606c"), .08)
    entry.box(9.4, 6, 19.4, 2.4, .5, "7dbbd3", 1.2)
    entry.panel(9.4, 8.2, 17, 2.4, glass("46606c"), .08)
    for x, y, inward in ((-11,99.9,(-.04,-1)), (80,55.2,(-.83,-.56))):
        scoreboard(m, x, y, inward)
        lights(m, x-inward[0], y-inward[1], 46, 26.7, inward, 33)


def build(m):
    m.cap(FOOTPRINT, -.3, CONCRETE)
    field(m)
    tiers(m)
    shell(m)
    outfield(m)
    # Lamp banks over the canopy, at their surveyed centres.
    for x, y, width, inward, low in (
            (-102,66.8,26.7,(.951,-.309),35), (-103.6,-7.7,24.2,(.998,.07),35),
            (-97.8,-60.5,20.1,(.951,.309),40.6), (2.6,-111,19.9,(-.309,.951),40.6),
            (48.4,-83.9,24.1,(-.545,.839),35), (107.2,-38.4,26.5,(-.819,.574),35)):
        lights(m, x, y, 46, width, inward, low)
