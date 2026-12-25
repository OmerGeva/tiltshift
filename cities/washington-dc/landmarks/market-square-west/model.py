"""Market Square West: a concave Doric front above the Navy Memorial plaza."""
from math import asin, atan2, pi, cos, sin, hypot, radians
from art import (rectangle, along, edges, ashlar, glass, window, warm,
                 metal, water, leaf, pavers)

PLACE = dict(
    name='Market Square West',
    at=[-77.0235015, 38.8944336],
    angle=0,
    group='attraction',
    order=81,
    detail=62,
    replace=[[0, 0, 6, 6]],
    view=[2, -4, 17, 18.35, 58, -46],
)

# Roof edge from the District footprint. One circle fits its curved front.
CENTRE, RADIUS, BAYS = (49.0, -36.1), 36.2, 9
A0, A1 = radians(185.4), radians(111.5)          # Pennsylvania Avenue to 8th Street


def curve(r, n=BAYS, start=A0, stop=A1):
    return [(CENTRE[0]+r*cos(start+(stop-start)*i/n), CENTRE[1]+r*sin(start+(stop-start)*i/n))
            for i in range(n+1)]


NORTH = [(34.95, 32.0), (-29.0, 32.0)]
SITE = [(-29.0, -37.28), (-5.9, -37.28), (-5.9, -39.53)] + curve(RADIUS) + NORTH
PORCH = range(2, 3+BAYS)                         # edges that carry the giant order
COURT = [(-12, -8.6), (.9, -8.6)] + curve(55.4, 3, radians(148), radians(133.8))[1:] + [(-12, 3.9)]

BASE, SPRING, ATTIC, TERRACE = 10.2, 24.9, 28.55, 30.0
LOGGIA, ROOF, TOP = 36.4, 39.83, 45.93

lime = ashlar("dccbb0")
tan = ashlar("c5ae90")
trim = "e2d3ba"
rose = "d8bfa8"
bronze = metal("35443f")
rail = metal("4e6b60")
gravel, tile = "aaa9a4", pavers("c9b8a0")
dark = [glass("40545f"), glass("4a5e68"), glass("384a54")]
rooms = [window("7c7565"), window("6d7476")]
shop = warm("635747")


def pane(i, j, k):
    """The same scattered rooms stay occupied at both levels of detail."""
    h = (i*7919+j*104729+k*1299709+17)*2654435761 & 0xffffffff
    h = ((h ^ h >> 15)*2246822519 & 0xffffffff) >> 13
    h %= 29
    return rooms[h % 2] if h < 5 else dark[h % 3]


def inset(ring, d):
    """Move each edge inwards. A list gives every edge its own distance."""
    n = len(ring)
    d = d if isinstance(d, list) else [d]*n
    lines = []
    for (a, b), e in zip(edges(ring), d):
        s = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/s, (b[0]-a[0])/s
        lines.append((nx, ny, nx*a[0]+ny*a[1]+e))
    out = []
    for i in range(n):
        (a, b, e), (c, f, g) = lines[i-1], lines[i]
        t = a*f-b*c
        out.append(((e*f-b*g)/t, (a*g-e*c)/t))
    return out


def setback(d, front):
    """Penthouse outline. Trim the arc against the straight sides, so that a deep
    setback cannot fold its short end segments. Ignore the shallow projection."""
    r = RADIUS+front
    south, north = -37.28+d, 32.0-d
    (ex, ey), (fx, fy) = curve(RADIUS)[-1], NORTH[0]
    s = hypot(fx-ex, fy-ey)
    nx, ny = -(fy-ey)/s, (fx-ex)/s
    lo, hi = A1-.3, A1+.3
    for _ in range(40):
        a = (lo+hi)/2
        x, y = CENTRE[0]+r*cos(a), CENTRE[1]+r*sin(a)
        if (x-ex)*nx+(y-ey)*ny < d:
            lo = a
        else:
            hi = a
    east = ex+nx*d+(north-ey-ny*d)*(fx-ex)/(fy-ey)
    return ([(-29.0+d, south)]+curve(r, start=pi-asin((south-CENTRE[1])/r), stop=lo)
            + [(east, north), (-29.0+d, north)])


def slab(m, outer, inner, z, top, paint, cap=None):
    """A floor or cornice with an open middle, so the roof court stays clear."""
    m.sides(outer, z, outer, top, paint)
    m.cap(outer, z, paint, [inner])
    m.cap(outer, top, cap or paint, [inner])


def segmental(w, s, z, width, spring, rise, paint, out):
    n = 6 if w.model.detail else 3
    path = [(s-width/2+width*i/n, z+spring+rise*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (a, h), (b, k) in zip(path, path[1:]):
        w.model.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, k, out), w.pt(a, h, out), paint)


def balustrade(m, a, b, z, h=.95):
    w = m.wall(a, b)
    c = w.length/2
    if not m.detail:
        w.panel(c, z+h-.3, w.length, .3, trim, .1)
    else:
        w.box(c, z+h-.2, w.length, .34, .2, trim)
        w.panel(c, z, w.length, .17, trim, .1)
        n = max(2, round(w.length/1.02))
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z+.17, .36, h-.37, trim, 0)


def base(m, walls):
    """Two rusticated floors. Arches under the order, square shopfronts elsewhere."""
    for i, w in enumerate(walls):
        if w.length < 3:
            continue
        porch = i in PORCH
        n = 1 if i > 2 and porch else 3 if porch else round(w.length/5)
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            occupied = (i*5+j*3) % 7 < 3
            if porch:
                segmental(w, s, .1, 3.25, 5.0, .95, dark[1], .05)
                w.panel(s, .3, 2.75, 2.75, shop if occupied else dark[2], .09)
                w.panel(s, 7.4, 2.45, 1.75, pane(i, j, 9), .06)
                if m.detail:
                    w.panel(s, 3.25, 3.25, .36, trim, .13)
                    w.box(s, 5.75, .62, .3, 1.15, trim, .1)
                    for x in (-.62, .62):
                        w.panel(s+x, 3.6, .1, 2.2, bronze, .1)
                    w.panel(s, .3, .12, 2.75, bronze, .13)
            else:
                w.panel(s, .1, step-1.5, 5.65, dark[1], .05)
                w.panel(s, .3, step-1.9, 2.75, shop if occupied else dark[2], .09)
                w.panel(s, 7.35, 2.8, 1.75, pane(i, j, 9), .06)
                if m.detail:
                    w.panel(s, 3.25, step-1.5, .3, bronze, .12)
                    w.box(s-step/2+.55, 0, .7, .3, 6.0, trim, .12)
                    w.box(s+step/2-.55, 0, .7, .3, 6.0, trim, .12)
            if m.detail:
                w.panel(s, 7.35, .15, 1.8, trim, .1)
        w.box(w.length/2, 6.35, w.length+.2, .3, .5, trim, .1)
        w.box(w.length/2, BASE-.5, w.length+.3, .4, .5, trim, .13)
        if m.detail:
            for z in (1.1, 2.3, 3.5, 4.7):
                for j in range(n+1) if porch else ():
                    a, b = max(0, step*j-.95), min(w.length, step*j+.95)
                    w.panel((a+b)/2, z, b-a, .09, "b9a88e", .03)


def offices(m, walls):
    """Five floors of paired sashes, set between broad stone piers."""
    h = (SPRING-BASE)/5
    for i, w in enumerate(walls):
        if i in PORCH or w.length < 3:
            continue
        n = round(w.length/5)
        step = w.length/n
        for k in range(5):
            z = BASE+h*k
            for j in range(n):
                s = step*(j+.5)
                w.panel(s, z+.55, 2.75, 1.95, pane(i, j, k), .05)
                if m.detail:
                    w.panel(s, z+.55, .26, 1.95, trim, .1)
                    w.panel(s, z+1.5, 2.75, .08, trim, .08)
                    w.panel(s, z+.36, 3.05, .19, trim, .12)
        if m.detail:
            for j in range(n+1):
                a, b = max(0, step*j-.72), min(w.length, step*j+.72)
                w.box((a+b)/2, BASE, b-a, .2, SPRING-BASE, tan, .02, top=False)


def colonnade(m, walls, posts):
    h = (SPRING-BASE)/5
    for i, w in enumerate(walls):
        if i not in PORCH:
            continue
        n = 3 if i == 2 else 1
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            for k in range(5):
                z = BASE+h*k
                w.panel(s, z+.62, step-1.3, 2.05, pane(i+3, j, k), .05)
                if m.detail:
                    for x in (-1/6, 1/6):
                        w.panel(s+x*(step-1.3), z+.62, .1, 2.05, bronze, .1)
                    w.panel(s, z+1.42, step-1.3, .07, bronze, .1)
                    w.panel(s, z+.1, step-1.5, .3, rail, .06)
    for i, (x, y) in enumerate(posts):
        turn = atan2(y-CENTRE[1], x-CENTRE[0]) if i > 2 else 0
        n = 14 if m.detail else 7
        z, t = BASE, SPRING
        m.column(x, y, z+.3, .9, t-z-1.05, trim, n, .74, cap=False)
        m.box(x, y, t-.35, 1.95, 1.95, .35, trim, turn)
        if m.detail:
            m.box(x, y, z, 2.0, 2.0, .3, trim, turn)
            m.column(x, y, z+.3, 1.0, .26, trim, n, .93)
            m.column(x, y, t-.75, .76, .4, trim, n, .97, cap=False)
            m.column(x, y, t-1.1, .8, .1, trim, n)


def attic(m, walls, eaves):
    for i, w in enumerate(walls):
        if w.length < 3:
            continue
        porch = i in PORCH
        n = 2 if i > 2 and porch else 6 if porch else round(w.length/5)
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            w.panel(s, 26.25, 1.7 if porch else 2.75, 1.5, pane(i, j, 7), .05)
            if m.detail and not porch:
                w.panel(s, 26.25, .3, 1.5, trim, .1)
        w.box(w.length/2, 25.65, w.length+.15, .3, .32, trim, .08)
    if m.detail:
        for w in m.walls(eaves):
            n = max(1, round(w.length/2.2))
            for j in range(n if w.length > 2.5 else 0):
                w.box(w.length*(j+.5)/n, 28.62, .72, .72, .42, trim, .3)


def penthouse(m):
    porch, room = setback(4.5, 4.0), setback(6.8, 6.3)
    lip = inset(room, -.5)
    m.sides(room, TERRACE, room, ROOF-.5, rose)
    slab(m, porch, room, 35.55, LOGGIA, trim, tile)
    slab(m, inset(porch, .4), room, 32.85, 33.08, trim)
    m.sides(lip, ROOF-.62, lip, ROOF, trim)
    m.cap(lip, ROOF-.62, trim, [room])
    m.cap(lip, ROOF, gravel, [COURT])

    outer, inner = m.walls(porch), m.walls(room)
    for i, (w, v) in enumerate(zip(outer, inner)):
        count = max(1, round(w.length/5.1))
        step = w.length/count
        for j in range(count):
            a, b = w.xy(step*j), w.xy(step*(j+1))
            x, y = along(a, b, 0)
            if j == 0:
                x, y = w.a
            m.box(x, y, TERRACE, .72, .72, 5.55, rose, w.angle, top=False, bottom=False)
            balustrade(m, a, b, TERRACE)
            balustrade(m, a, b, LOGGIA, .85)
            if m.detail:
                m.box(x, y, LOGGIA, .66, .66, 1.0, rose, w.angle)
                m.box(x, y, TERRACE, .92, .92, 1.02, rose, w.angle)
                m.box(x, y, 35.25, .95, .95, .3, trim, w.angle)
                w.panel(step*(j+.5), 33.9, step-.8, .11, rail, -.42)
                w.panel(step*(j+.5), 33.45, step-.8, .09, rail, -.42)
        bay = v.length/count
        for j in range(count):
            s = bay*(j+.5)
            for k, z in enumerate((TERRACE+.15, 33.2, LOGGIA+.25)):
                v.panel(s, z, bay-1.0, 2.35, pane(i*3+5, j, k+2), .05)
                if m.detail:
                    for x in (-.25, .25):
                        v.panel(s+x*(bay-1), z, .11, 2.35, trim, .09)
    return room


def roof_court(m):
    """Private apartments also face an open court within the penthouse floors."""
    ring = COURT[::-1]
    m.sides(ring, TERRACE, ring, ROOF, rose)
    m.cap(COURT, TERRACE, tile)
    for i, w in enumerate(m.walls(ring)):
        n = max(1, round(w.length/4.2))
        for j in range(n):
            for k in range(3):
                w.panel(w.length*(j+.5)/n, TERRACE+.4+3.2*k, w.length/n-1.3, 2.1,
                        pane(i+8, j, k), .05)
        w.box(w.length/2, ROOF, w.length, .3, .55, trim, -.17)
    if m.detail:
        for x, y in ((-7, 0), (-4, -5), (1, -1)):
            m.box(x, y, TERRACE, 1.6, .8, .7, "79604f", top=leaf("66804d"))


def rooftop(m, room):
    r = ROOF
    for a, b in edges(inset(room, -.2)):
        m.wall(a, b).box(hypot(b[0]-a[0], b[1]-a[1])/2, r, hypot(b[0]-a[0], b[1]-a[1]),
                         .5, .3, trim)
    # Cooling-tower enclosure. The survey maximum sets its rim.
    x, y, w, d = .7, 9.7, 25.2, 10.4
    outer, inner = rectangle(x, y, w, d), rectangle(x, y, w-.8, d-.8)
    m.sides(outer, r, outer, TOP, rose)
    m.cap(outer, TOP, trim, [inner])
    m.sides(inner[::-1], 41.2, inner[::-1], TOP, "8d8175")
    m.cap(inner, 41.2, "686b69")
    m.box(-5.2, y, 41.2, 8.2, 7.3, 3.2, metal("8c9797"))
    for u in (-7.25, -3.15):
        m.column(u, y, 44.4, 1.75, .45, metal("a7afae"), 16 if m.detail else 8, cap="39464a")
        if m.detail:
            for a in (0, 1.05, 2.09):
                m.box(u, y, 44.88, 3.0, .32, .07, metal("c3c9c6"), a)
    m.box(4.1, y, 41.2, 6.0, d-.8, 1.7, rose, top=gravel)
    m.box(9.4, y-.7, 41.2, 4.0, 7.2, 3.8, trim, top="e9e6dd")
    # Stair, lift and court-side housings.
    m.box(15.1, 16.1, r, 6.8, 5.9, 3.6, rose, top="ebe8df")
    m.box(-13.5, 1.6, r, 2.8, 4.0, 2.2, rose, top="ebe8df")
    m.box(-13.5, -4.0, r, 2.8, 4.0, 2.2, rose, top="ebe8df")
    m.box(15.4, 8.2, r, 3.6, 6.6, .6, trim, top=leaf("77794f"))
    # Pool terrace, pergola and the curved planted walk.
    m.box(-7.7, -13.4, r, 13.4, 8.2, .22, trim, top="ebe6da")
    m.box(-7.0, -13.6, r+.22, 8.0, 5.3, .08, water("3c8f98"))
    m.box(-18.3, -19.8, r, 7.0, 17.4, .1, tile)
    m.box(-3.5, -26.6, r, 22, 4.6, .1, tile)
    m.box(-8.8, -21.2, r, 7.4, 5.2, .55, trim, top=leaf("73784d"))
    lo, hi = radians(165), radians(136)
    for a, b, z, paint in ((52.9, 54.9, .45, leaf("7a6f4d")), (50.3, 52.6, .16, "ece7db")):
        ring = curve(b, 6, hi, lo)+curve(a, 6, lo, hi)
        ring = ring[::-1] if sum(p[0]*q[1]-q[0]*p[1] for p, q in edges(ring)) < 0 else ring
        m.prism(ring, r, r+z, trim, paint)
    for j in range(7):
        a, b = hi+(lo-hi)*(j+.04)/7, hi+(lo-hi)*(j+.96)/7
        ring = curve(45.6, 1, a, b)+curve(50.1, 1, b, a)
        ring = ring[::-1] if sum(p[0]*q[1]-q[0]*p[1] for p, q in edges(ring)) < 0 else ring
        planted = j % 2 == 0
        m.prism(ring, r, r+(.5 if planted else .14), trim,
                leaf("6e7c4c") if planted else "8f8a82")
    if m.detail:
        for u in (-20.4, -16.2):
            for v in (-15.8, -12.9, -10.0):
                m.box(u, v, r, .2, .2, 2.6, trim)
        for v in (-15.8, -12.9, -10.0):
            m.box(-18.3, v, r+2.6, 5.0, .2, .22, trim)
        for u in range(6):
            m.box(-20.4+.84*u, -12.9, r+2.82, .14, 6.8, .14, trim)
        for u, v in ((-17.5, 20.5), (-15.4, 23.2), (-18, 13), (-16.8, 7), (-18.4, 1.5),
                     (-7, 20.4), (4.5, 20.3), (23.5, 21.5), (24, 17), (22.5, 10.5),
                     (26, 6.8)):
            m.box(u, v, r, .9, .8, .95, metal("c7cbc7"))
        for u, v in ((-15.6, 21.4), (-2, 23.5), (25.6, 9.2), (21.4, 13.6)):
            m.column(u, v, r, .42, 1.1, metal("d6d9d4"), 8, .5)


def build(m):
    n = len(SITE)
    shell = inset(SITE, 1.0)
    glazed = inset(SITE, [2.9 if i in PORCH else 1.0 for i in range(n)])
    axis = inset(SITE, 1.95)
    walls = m.walls(shell)

    m.prism(shell, -3, BASE, lime, trim)
    base(m, walls)
    m.sides(glazed, BASE, glazed, SPRING, tan)
    for i, w in enumerate(m.walls(glazed)):
        if i in PORCH:
            w.panel(w.length/2, BASE, w.length, SPRING-BASE, bronze, .02)
    offices(m, m.walls(glazed))
    # Four columns meet Pennsylvania Avenue and ten follow the curve, sharing a corner.
    posts = [along(axis[2], axis[3], t/3) for t in range(3)]+axis[3:4+BAYS]
    colonnade(m, m.walls(glazed), posts)

    m.prism(shell, SPRING, ATTIC, lime, cap=False, bottom=True)
    attic(m, walls, shell)
    m.prism(inset(SITE, .62), ATTIC, 29.05, trim, cap=False, bottom=True)
    m.prism(inset(SITE, .02), 29.05, TERRACE, trim, tile, bottom=True)
    # Low parapet and planters around the first setback.
    for w in m.walls(inset(SITE, .75)):
        w.box(w.length/2, TERRACE, w.length, .3, .5, trim)
    if m.detail:
        for i, w in enumerate(m.walls(inset(SITE, 1.6))):
            for j in range(round(w.length/5.1) if w.length > 4 else 0):
                s = w.length*(j+.5)/round(w.length/5.1)
                w.box(s, TERRACE, 1.5, .7, .6, "8b7965", top=leaf("5f7c4a"))
                if (i+j) % 3 == 0:
                    w.box(s, TERRACE+.6, 1.1, .55, .55, leaf("5b7845"))

    room = penthouse(m)
    roof_court(m)
    rooftop(m, room)

    for i in (2, 4, 6, 8, 10):
        w = walls[i]
        m.light(*w.xy(w.length/2, 1.4), 3.1, 5.5, "ffc27a")
    for i, s in ((0, 7), (0, 16), (12, 9), (12, 24), (13, 12), (13, 32), (13, 52),
                 (14, 14), (14, 34), (14, 56)):
        m.light(*walls[i].xy(s, 1.3), 3.0, 4.5, "ffc27a")
