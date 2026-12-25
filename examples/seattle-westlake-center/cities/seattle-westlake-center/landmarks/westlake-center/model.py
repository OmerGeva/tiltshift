"""Westlake Center, Seattle. A four-level mall and the office tower that rises from it."""
from math import cos, hypot, sin
from art import (clear_glass, edges, glass, metal, pavers, standing_seam,
                 warm, window)

# The plaza front faces negative Y. Roof lines and levels follow the lidar survey.
SHOP = [(-20.2, -30), (43.2, -30), (44.9, -26.3), (52.2, -21.7), (50, -20.2), (43, -24), (-20.2, -24)]
MALL = [(-29.4, -27.4), (-25.9, -24.8), (43.7, -24.8), (50.3, -21.1), (24.9, 30.8), (20.6, 30.8),
        (10, 40), (-10, 55), (-18.5, 54.2), (-26.3, 50.3), (-21.6, 35.9), (-17.3, 21.5),
        (-8.5, 3.6), (-37.7, -11.6)]
OCT = [(-4.5, 9.15), (7, 9.15), (20.7, 18.8), (20.7, 37.8),
       (6.7, 65.45), (-4.8, 65.45), (-18.5, 55.8), (-18.5, 36.8)]
# The same tower one storey higher, after its long sides step in.
STEP = [(-4.5, 9.15), (7, 9.15), (16, 15.49), (16, 47.12),
        (6.7, 65.45), (-4.8, 65.45), (-13.8, 59.11), (-13.8, 27.48)]

PLACE = dict(name="Westlake Center", at=[-122.3374, 47.6119], angle=4.7,
             group="attraction", view=[3, 12, 42, 17.8, 60, 24], detail=70,
             replace=[[(-37.7, -11.6), (-29.4, -27.4), (-26.9, -30.6), (43.6, -30.6), (52.2, -21.7),
                       (24.9, 30.8), (20.7, 37.8), (6.7, 65.45), (-4.8, 65.45), (-18.5, 55.8),
                       (-26.3, 50.3), (-21.6, 35.9), (-17.3, 21.5), (-8.5, 3.6)]],
             lot=dict(surface="plaza",
                      ground=[(-38.8, -11.9), (-30.3, -28), (-27.6, -31.7), (44, -31.7), (53.7, -22),
                              (25.8, 31.4), (21.8, 38.2), (7.2, 66.5), (-5.1, 66.5), (-18.9, 56.8),
                              (-26.8, 50.6), (-21.9, 35.8), (-17.6, 21.4), (-8.8, 3.9)]))

CONCRETE, PIER, LEDGE = "ddd4c2", "e6decd", "cfc5b2"
BLUE, DARK, SHOPGLASS = glass("4c7793"), glass("2b3943"), glass("5d7f7d")
LOUVRE = "363e44"
STONE, BAND, WHITE = "b9b0a2", "8f9489", "e9e8e3"
STEEL, FASCIA = metal("8e9698"), metal("b9bec0")
ROOF, ROOFWALL = "dfdfda", "c9c8c2"
SEAM = standing_seam("9db4c2")
FLOOR, TOP, UPPER = 3.68, 87.8, 91.48
RIDGE, EAVE, PEAK = 1.1, 98.2, 101.3


def grow(ring, d):
    """Move every side of a counterclockwise convex outline outwards."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % n]
        u, v = x-a, y-b
        s, t = c-x, e-y
        p, q = hypot(u, v), hypot(s, t)
        ax, ay, bx, by = v/p, -u/p, t/q, -s/q
        k = d/(1+ax*bx+ay*by)
        out.append((x+(ax+bx)*k, y+(ay+by)*k))
    return out


def turn(p):
    """The tower repeats after half a turn."""
    return (2*RIDGE-p[0], 74.6-p[1], *p[2:])


def band(m, ring, z, h, tint, d):
    outer = grow(ring, d)
    m.sides(outer, z, outer, z+h, tint)
    if m.detail:
        for (a, b), (c, e) in zip(edges(ring), edges(outer)):
            m.quad((*a, z+h), (*c, z+h), (*e, z+h), (*b, z+h), LEDGE)
            m.quad((*b, z), (*e, z), (*c, z), (*a, z), LEDGE)


def fin(m, wall, s, z, top, w, d=.44):
    """A pier with only its visible sides."""
    a, b = wall.xy(s-w/2, d), wall.xy(s+w/2, d)
    c, e = wall.xy(s-w/2), wall.xy(s+w/2)
    for p, q in ((c, a), (a, b), (b, e)):
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), PIER)


def tower(m):
    m.prism(OCT, 0, TOP, BLUE, cap="bcb8ae")
    m.prism(STEP, TOP, UPPER, BLUE, cap="bcb8ae")
    levels = [TOP-FLOOR*i for i in range(23, -1, -1)]
    for z in levels:
        band(m, OCT, z-.75, 1.5, CONCRETE, .3)
    band(m, STEP, UPPER-.75, 1.5, CONCRETE, .3)
    band(m, OCT, 0, .7, STONE, .3)

    # Both halves of each long side reach a different height.
    sides = [(OCT[0], OCT[1], EAVE, (0, .25, .75, 1)), (OCT[1], STEP[2], UPPER, (0, .5, 1)),
             (STEP[2], OCT[2], TOP, (0, 1)), (OCT[2], OCT[3], TOP, (0, .25, .5, .75, 1)),
             (OCT[3], STEP[3], TOP, (0, .5, 1)), (STEP[3], OCT[4], UPPER, (0, .25, .5, .75, 1))]
    sides += [(turn(a), turn(b), top, cuts) for a, b, top, cuts in sides]
    for j, (a, b, top, cuts) in enumerate(sides):
        face = m.wall(a, b)
        # The ground side is open on Fifth and Olive, hidden by the mall elsewhere.
        base = 0 if j in (4, 5, 6, 7, 8) else 14
        for i, t in enumerate(cuts):
            wide = 1.5 if i in (0, len(cuts)-1) else .82
            s = min(max(t*face.length, wide/2-.18), face.length-wide/2+.18)
            fin(m, face, s, base, top+(.75 if top != EAVE else 0), wide)
        for i, (u, v) in enumerate(zip(cuts, cuts[1:])):
            s, w = (u+v)*face.length/2, (v-u)*face.length
            parts = 3 if w > 5.6 else 2
            if m.detail:
                for k in range(1, parts):
                    face.panel(s-w/2+w*k/parts, base+.7, .11, min(top, UPPER)-base-.7, metal("7c878c"), .06)
            for f, z in enumerate(levels):
                room = (j*37+i*17+f*29+(f*i*7) % 13+(j*f) % 11) % 41
                if room < 5 and z > base and z+FLOOR < top+.1:
                    k = room % parts
                    face.panel(s-w/2+w*(k+.5)/parts, z+.78, w/parts-.55, 2.08,
                               window(("d9c79f", "c8c0a4", "dfcfae")[f % 3]), .09)
            # Open terraces are cut below the stepped corners.
            if j in (2, 8) or j in (1, 7) and i == 1:
                for drop in (1, 2) if j in (2, 8) else (1,):
                    z = top-FLOOR*drop+.75
                    face.panel(s, z, w-.8, 2.18, LOUVRE, .12)
                    if m.detail:
                        face.panel(s, z+.75, w-.8, .09, WHITE, .2)
    crown(m)


def height(x):
    return PEAK-.539*abs(x-RIDGE)


def crown(m):
    # One hatch sits across the ridge.
    for u, v in ((-1.2, .8), (1.4, 3.6)):
        m.quad((u, 43.7, height(u)+.08), (v, 43.7, height(v)+.08), (v, 45.3, height(v)+.08),
               (u, 45.3, height(u)+.08), "6b7d88")
    # A gabled spine runs the full length. Offset wings widen its middle.
    for flip in (lambda p: p, turn):
        def quad(*points, tint):
            m.quad(*[flip(p) for p in points], tint)
        w, e, s, n = -4.5, 7, 9.15, 65.45
        z = height(e)
        quad((RIDGE, s, PEAK), (e, s, z), (e, n, z), (RIDGE, n, PEAK), tint=SEAM)
        for a, b in ((s, 15.6), (47.12, n)):
            quad((e, a, UPPER), (e, b, UPPER), (e, b, z), (e, a, z), tint=BLUE)
            if m.detail:
                for q in range(1, 4 if b == n else 2):
                    y = a+(b-a)*q/(4 if b == n else 2)
                    quad((e+.05, y-.1, UPPER), (e+.05, y+.1, UPPER), (e+.05, y+.1, z), (e+.05, y-.1, z), tint=WHITE)
        x, low = 15.1, height(15.1)
        quad((e, 15.6, z), (x, 15.6, low), (x, 47.12, low), (e, 47.12, z), tint=SEAM)
        quad((e, 15.6, UPPER), (x+.8, 15.6, UPPER), (x, 15.6, low), (e, 15.6, z), tint=CONCRETE)
        quad((x+.8, 47.12, UPPER), (e, 47.12, UPPER), (e, 47.12, z), (x, 47.12, low), tint=CONCRETE)
        # Sloped glazing drops from the wing to the lower roof terrace.
        quad((17.2, 15.9, TOP), (17.2, 46.9, TOP), (x, 47.12, low), (x, 15.6, low), tint=glass("356078"))
        if m.detail:
            for i in range(1, 12):
                y = 15.6+31.5*i/12
                m.wire(flip((17.26, y, TOP)), flip((x+.06, y, low)), .07, WHITE)
            m.beam(flip((x, 15.6, low)), flip((x, 47.12, low)), .16, WHITE, 4)
        # Solid gable above an open top storey.
        y = s-.3
        a, b = w-.12, e+.12
        points = [(a, y, UPPER+.7), (b, y, UPPER+.7), (b, y, EAVE), (RIDGE+.15, y, PEAK+.15), (a, y, EAVE)]
        for i in range(1, 4):
            m.tri(flip(points[0]), flip(points[i]), flip(points[i+1]), CONCRETE)
        quad((a, y, EAVE), (RIDGE+.15, y, PEAK+.15), (RIDGE+.15, y+.7, PEAK+.15), (a, y+.7, EAVE), tint=PIER)
        quad((RIDGE+.15, y, PEAK+.15), (b, y, EAVE), (b, y+.7, EAVE), (RIDGE+.15, y+.7, PEAK+.15), tint=PIER)
        for c, d in ((-2.75, 2.35), (1.25, 4.9), (5.25, 2.35)):
            quad((c-d/2, y-.05, UPPER+1), (c+d/2, y-.05, UPPER+1), (c+d/2, y-.05, UPPER+4.1),
                 (c-d/2, y-.05, UPPER+4.1), tint=LOUVRE)


def skylight(m):
    # A stepped glass ridge over the atrium runs back into the tower.
    s, n, mid = -13.7, 17, 13.4
    glassy = glass("5d8ea6")
    profile = [(5.6, 14.9), (5.6, 18.3), (10, 19.3), (10, 20.5), (mid, 21.7),
               (16.9, 20.5), (16.9, 19.3), (21.2, 18.3), (21.2, 14.9)]
    for i, ((a, u), (b, v)) in enumerate(zip(profile, profile[1:])):
        tint = glassy if 0 < i < 7 else ROOFWALL
        m.quad((a, s, u), (b, s, v), (b, n, v), (a, n, u), tint)
        if m.detail and i in (1, 3, 4, 6):
            for k in range(11):
                y = s+.1+2.35*k
                m.wire((a, y, u+.09), (b, y, v+.09), .085, WHITE)
    m.quad((5.6, s, 14.9), (21.2, s, 14.9), (21.2, s, 18.3), (5.6, s, 18.3), ROOFWALL)
    m.quad((5.6, s, 18.3), (21.2, s, 18.3), (16.9, s, 19.3), (10, s, 19.3), DARK)
    m.quad((10, s, 19.3), (16.9, s, 19.3), (16.9, s, 20.5), (10, s, 20.5), DARK)
    m.tri((10, s, 20.5), (16.9, s, 20.5), (mid, s, 21.7), DARK)
    for x in (5.9, 20.9):
        m.box(x, -19.2, 14.9, .6, 10.9, 2.5, ROOFWALL, bottom=False)


def rooftop(m):
    # Survey positions, lengths and top heights. Casings are simplified.
    units = [(-17.0, -17.6, 12.4, 2.8, -1.09, 3.5), (-12.5, -15.9, 10, 3, -1.09, 3),
             (-7.8, -12.9, 12.4, 2.8, -1.09, 3.5), (-3.1, -11, 11, 3.2, -1.09, 3.1),
             (-21.2, -7.9, 6.4, 6.4, .39, 2.9), (-24, -17.4, 4, 4, .39, 3.1),
             (-4, 4.9, 6.2, 4, .39, 3.8), (-14.8, 26, 6.5, 4.4, -1.09, 2.6),
             (-9, 11.7, 6.4, 3.6, -1.09, 2.6), (27.6, -2.6, 12.2, 2.5, -1.09, 3.7),
             (28.7, -12.6, 10.4, 3.8, .39, 2.9), (30.4, -17.7, 11.8, 2.5, .39, 3.7)]
    for i, (x, y, w, d, a, h) in enumerate(units):
        m.box(x, y, 14.9, w, d, h, "b7bab8" if i % 3 else "cbcac3", a, "d6d6d1", False)
        if m.detail and w > 9:
            for k in (-.33, 0, .33):
                m.column(x+w*k*cos(a), y+w*k*sin(a), 14.9+h, d*.31, .22, "6d7475", 8)
    m.column(.3, .6, 14.9, 1.4, 3, "b7bab8", 10 if m.detail else 6)


def station(m):
    """The monorail level is an open gallery in the Fifth Avenue wall."""
    edge = m.wall(MALL[3], MALL[4])
    first, last = 18, edge.length
    middle, span = (first+last)/2, last-first
    out, back = [edge.xy(first), edge.xy(last)], [edge.xy(last, -6), edge.xy(first, -6)]
    ring = out+back
    m.cap(ring, 8, pavers("a9a59b"))
    m.prism(ring, 14.5, 16, WHITE, cap=ROOF, bottom=True)
    m.quad((*back[1], 8), (*back[0], 8), (*back[0], 14.5), (*back[1], 14.5), DARK)
    for i in range(6):
        t = first+span*(i+.5)/6
        if i in (1, 2, 4):
            edge.panel(t, 8.8, 3.2, 2.9, warm("cfc09a"), -5.9)
        m.light(*edge.xy(t, -2.5), 12.8, 5.5, "ffd9a0")
    # Trusses and slender posts carry the roof over the platform.
    n = 10
    for i in range(n+1):
        t = first+.3+(span-.6)*i/n
        if i % 2 == 0:
            m.beam(edge.pt(t, 8, -.35), edge.pt(t, 14.5, -.35), .2, WHITE, 5 if m.detail else 3)
        if m.detail and i < n:
            u = first+.3+(span-.6)*(i+1)/n
            low, high = edge.pt(t, 12.3, -.35), edge.pt(u, 14.4, -.35)
            if i % 2:
                low, high = edge.pt(t, 14.4, -.35), edge.pt(u, 12.3, -.35)
            m.beam(low, high, .11, WHITE, 4)
    edge.box(middle, 12.1, span, .28, .28, WHITE, -.35)
    if m.detail:
        edge.panel(middle, 8, span, 1.1, clear_glass("a9c3c8"), -.1)
        m.beam(edge.pt(first, 9.15, -.1), edge.pt(last, 9.15, -.1), .05, STEEL, 4)
    # The end near Pine Street closes in blue glass.
    edge.panel(9.2, 9.2, 16.4, 6.6, glass("41718e"), .08)
    if m.detail:
        for i in range(8):
            edge.panel(1+16.4*i/7, 9.2, .13, 6.6, metal("a9b6ba"), .13)
        for z in (11.4, 13.6):
            edge.panel(9.2, z, 16.4, .13, metal("a9b6ba"), .13)


def street_wall(m, a, b, bays, seed):
    """Two stone-faced shopping floors. Shops vary after dark."""
    face = m.wall(a, b)
    step = face.length/bays
    for i in range(bays):
        s = (i+.5)*step
        face.panel(s, .7, step-1.7, 3.1, SHOPGLASS if (i+seed) % 3 else DARK, .06)
        face.panel(s, 4.7, step-2, 2.7, DARK, .06)
        if (i*5+seed) % 7 < 3:
            face.panel(s-step*.17, .9, step*.28, 2.6, warm("d6bd8d"), .1)
        if (i*3+seed) % 8 == 1:
            face.panel(s+step*.15, 4.9, step*.23, 2.3, warm("cbbd98"), .1)
        if m.detail:
            for u in (-.17, .17):
                face.panel(s+u*step, .7, .1, 3.1, STEEL, .13)
                face.panel(s+u*step, 4.7, .1, 2.7, STEEL, .13)
            face.box(s-step/2+.45, 0, .8, .4, 7.9, "c6bdaf", .1)
    face.panel(face.length/2, 7.55, face.length, .5, "cfc7ba", .14)
    return face


def mall(m):
    ledge = m.wall(MALL[3], MALL[4])
    # Recess the upper wall behind the station, so its platform is truly open.
    cut = [ledge.xy(18), ledge.xy(18, -6), ledge.xy(ledge.length, -6)]
    m.prism(MALL, 0, 8, STONE, cap=False)
    upper = MALL[:4]+cut+MALL[5:]
    m.prism(upper, 8, 14.9, STONE, cap=ROOF)
    for i in (0, 1, 2, 3, 12, 13):
        face = m.wall(MALL[i], MALL[(i+1) % len(MALL)])
        face.box(face.length/2, 14.9, face.length, .5, 2.5, FASCIA if i in (1, 2, 3) else ROOFWALL, -.25)

    fifth = street_wall(m, MALL[3], MALL[4], 9, 2)
    street_wall(m, MALL[13], MALL[0], 3, 4)
    fourth = m.wall(MALL[13], MALL[0])
    fourth.panel(fourth.length/2, 9.2, fourth.length-2.2, 4.4, glass("41718e"), .07)
    olive = m.wall(MALL[8], MALL[9])
    olive.panel(olive.length/2, .2, 5.2, 4.3, "6f7472", .08)
    olive.panel(olive.length/2, 9, 5.6, 2.6, DARK, .08)
    if m.detail:
        for i in range(1, 5):
            fourth.panel(fourth.length*i/5, 9.2, .14, 4.4, STEEL, .13)
        # A thin glass awning follows the Fifth Avenue shops.
        s = fifth.length*.56
        fifth.box(s, 4.2, fifth.length*.7, 1.3, .13, clear_glass("a9bfc0"), .72)
        fifth.box(s, 4.12, fifth.length*.7, .14, .26, STEEL, 1.35)
    station(m)
    plaza_front(m)
    skylight(m)
    rooftop(m)


def plaza_front(m):
    m.prism(SHOP, 0, 9.2, BAND, cap=pavers("aaa59b"))
    front = m.wall((-27, -30), (43.6, -30))
    columns = [-25.6, -20, -11, -.6, 9.6, 17.2, 25.8, 34.4, 42.7]
    for x in columns:
        m.box(x, -30.1, 0, .85, .9, 9.2, "a9a79f", bottom=False)
        m.box(x, -30, 9.2, .42, .42, 4.8, WHITE, bottom=False)
    for i, (a, b) in enumerate(zip(columns[1:], columns[2:])):
        if i == 3:
            continue
        s, w = (a+b)/2+27, b-a-.9
        front.panel(s, .25, w, 4, SHOPGLASS, .07)
        front.panel(s, 5.1, w, 3.05, SHOPGLASS, .07)
        # A few shop displays keep the same places at every zoom.
        for k in range(4):
            u = s-w/2+w*(k+.5)/4
            if (i*3+k*5) % 7 < 3:
                front.panel(u, .4, w/4-.25, 3.4, warm("dcc08d"), .11)
            if (i*5+k*3) % 11 < 2:
                front.panel(u, 5.25, w/4-.25, 2.7, warm("cdbf9a"), .11)
            if m.detail:
                front.panel(u+w/8, .25, .1, 7.9, STEEL, .15)
        if m.detail:
            front.panel(s, 2.9, w, .13, STEEL, .16)
    # Pale stone entry with a blank dark sign field.
    front.box(40.4, 0, 7, 1.5, 10.1, "d8d6d0", .1)
    front.panel(40.4, 4.7, 5, 4.6, "24282b", .9)
    front.panel(40.4, .1, 5, 3.9, DARK, .89)
    front.panel(39.4, .2, 1.5, 3.2, warm("e2c793"), .93)
    if m.detail:
        for x in (38.9, 40.4, 41.9):
            front.panel(x, .1, .1, 3.9, STEEL, .96)
        front.box(40.4, 3.95, 5.5, .8, .2, STEEL, 1.1)
    # Dining terrace and its recessed wall.
    rear = m.wall((-25.9, -24.8), (43.7, -24.8))
    for i in range(14):
        s = 3+rear.length*i/14
        if abs(s-39.3) < 2:
            continue
        rear.panel(s, 9.5, 3.7, 3.1, DARK, .07)
        if i in (1, 4, 5, 9, 12):
            rear.panel(s-.8, 9.7, 1.7, 2.6, warm("d2be93"), .11)
        if m.detail:
            rear.panel(s, 9.5, .1, 3.1, STEEL, .14)
    corner = m.wall(SHOP[2], SHOP[3])
    corner.panel(corner.length/2, .3, corner.length-.6, 7.9, SHOPGLASS, .07)
    corner.panel(corner.length*.7, .5, 1.7, 3, warm("dcc08d"), .12)
    m.wall(SHOP[1], SHOP[2]).panel(2, .3, 3.3, 7.9, SHOPGLASS, .07)
    turned = m.wall(MALL[2], MALL[3])
    turned.panel(turned.length/2, 9.4, turned.length-.7, 4.7, glass("41718e"), .07)
    if m.detail:
        for i in range(1, 5):
            corner.panel(corner.length*i/5, .3, .12, 7.9, STEEL, .15)
            turned.panel(turned.length*i/5, 9.4, .12, 4.7, STEEL, .15)
        corner.panel(corner.length/2, 4.2, corner.length-.6, .6, BAND, .12)
        front.panel(39, 9.2, 62.4, 1, clear_glass("b4c9c9"), .1)
        m.beam((-20, -30.1, 10.25), (43.2, -30.1, 10.25), .05, STEEL, 4)
        # Exterior stairs climb through the open west bay.
        for i in range(12):
            m.box(-24.8+i*.4, -27.6, 0, .4, 2.4, .7*(i+1), "a39f95", bottom=False)
    else:
        m.sides([(-25, -28.8), (-20.2, -28.8), (-20.2, -26.4), (-25, -26.4)], 0,
                [(-20.6, -28.8), (-20.2, -28.8), (-20.2, -26.4), (-20.6, -26.4)], 8.4, "a39f95")
    m.quad((-25.9, -30, 9.2), (-20.2, -30, 9.2), (-20.2, -28.9, 9.2), (-25.9, -28.9, 9.2), "aaa59b")
    canopy(m)


def canopy(m):
    # Deep shallow wedge, thin at the lip, ending in a point at the west corner.
    low = [(-26.6, -30.35), (43.2, -30.35), (43.7, -24.8), (-25.9, -24.8)]
    high = [(-27, -30.75), (43.7, -30.75), (43.7, -24.8), (-25.9, -24.8)]
    m.quad(*[(*p, 13.75) for p in low[::-1]], "6d7376")
    m.sides(low, 13.75, high, 14.6, FASCIA)
    m.quad(*[(*p, 14.6) for p in high], "cfd1ce")
    if m.detail:
        for i in range(24):
            x = -25+68*i/23
            m.box(x, -27.6, 13.42, .14, 5, .33, "4f565a")
        for y in (-29.6, -27.6, -25.6):
            m.box(8.6, y, 13.4, 68.5, .14, .33, "4f565a")
    for x in (-15, 5, 21, 38):
        m.light(x, -28.4, 11.2, 3.3, "ffd7a0")


def build(m):
    mall(m)
    tower(m)
