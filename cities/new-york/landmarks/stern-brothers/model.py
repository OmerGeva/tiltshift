"""Stern Brothers store, 32-46 West 23rd Street, through to West 22nd Street.

Local +Y faces 23rd Street and +X runs toward Fifth Avenue. On the north
front, s counts metres west from the east party wall.
"""
from math import cos, pi, sin
from art import brick, glass, lit, masonry, metal, rectangle, warm, window
from details import archway, roundel

PLACE = dict(name="Stern Brothers Building", at=[-73.9914213, 40.7418582],
             angle=-29.0, group="building", view=[0, 20, 16, 19.05, 47, 151],
             anchor=[0, 24, 35], detail=52, replace=[[0, 0, 24, 24]])

W, FRONT, REAR = 26.6, 30.1, -30.1
EAST, WEST = 18.72, 32.82          # edges of the center pavilion, along s
FLOORS = [(7.0, 11.75), (11.75, 17.25), (17.25, 22.0)]

IRON = "ece8dc"
SHADE = "d9d4c6"
CROWN = "f6f2e7"
SASH = "c9c5b8"
BRICK = brick("a9543f")
STONE = "cfae7f"
BLACK = metal("34373a")
COPPER = metal("5f8577")
ROOF = "b3aca0"
PALE = "c9c4b8"
PANES = ("3f5461", "4b626f", "384b57")
SKY = ("7f9cab", "6f8d9d", "8ba7b4")


def room(side, floor, bay, tints=PANES):
    """The same scattered rooms are occupied at both levels of detail."""
    k = (side*241 + floor*113 + bay*71 + floor*bay*17) % 997
    n = (k*k + 37*k) % 101
    if n < 13:
        return warm("6b7f88")
    if n < 21:
        return window("60757f")
    return glass(tints[k % 3])


def opening(w, a, b, z0, z1, s, width, sill, spring, rise, wall, pane,
            out=0., deep=.31, n=6, bars=True, frame=SASH):
    """A wall slab from a to b with one real, recessed opening through it."""
    m = w.model
    l, r = s-width/2, s+width/2
    if not m.detail:
        w.panel(s, sill, width, spring+rise*.8-sill, pane, out+.05)
        return
    count = n if rise else 1
    top = [(s-width/2*cos(pi*i/count), spring+rise*sin(pi*i/count))
           for i in range(count+1)]
    def face(u0, v0, u1, v1):
        if u1-u0 > .01 and v1-v0 > .01:
            m.quad(w.pt(u0, v0, out), w.pt(u1, v0, out),
                   w.pt(u1, v1, out), w.pt(u0, v1, out), wall)
    face(a, z0, l, z1)
    face(r, z0, b, z1)
    face(l, z0, r, sill)
    for (u, v), (p, q) in zip(top, top[1:]):
        m.quad(w.pt(u, v, out), w.pt(p, q, out), w.pt(p, z1, out), w.pt(u, z1, out), wall)
    hole = [(l, sill)] + top + [(r, sill)]
    for (u, v), (p, q) in zip(hole, hole[1:]+hole[:1]):
        m.quad(w.pt(u, v, out), w.pt(u, v, out-deep),
               w.pt(p, q, out-deep), w.pt(p, q, out), wall)
    w.panel(s, sill, width, spring+rise-sill, pane, out-deep+.01)
    if bars:
        w.panel(s, sill, .13, spring+rise-sill, frame, out-deep+.06)
        if rise:
            w.panel(s, spring-.06, width, .12, frame, out-deep+.07)
        w.panel(s, sill+(spring-sill)*.48, width, .08, frame, out-deep+.05)


def flat(w, a, b, z0, z1, paint, out=0.):
    w.panel((a+b)/2, z0, b-a, z1-z0, paint, out)


def ledge(w, a, b, z, h, proj, paint, back=.5):
    """A course from the hidden structural wall to its projecting nose."""
    w.box((a+b)/2, z, b-a, proj+back, h, paint, (proj-back)/2)


def slots(a, b, pier=.55):
    """Two, three and two openings between four strong piers."""
    step = (b-a-4*pier)/7
    piers, centers, at = [], [], a
    for group in (2, 3, 2):
        piers.append(at+pier/2)
        at += pier
        for _ in range(group):
            centers.append(at+step/2)
            at += step
    return piers+[at+pier/2], centers, step


def relief(w, s, z, width, proj, h, paint, out=0.):
    """A block on the wall face, without the back and underside no one sees."""
    l, r, top = s-width/2, s+width/2, z+h
    quad, pt = w.model.quad, w.pt
    quad(pt(l, z, proj+out), pt(r, z, proj+out), pt(r, top, proj+out), pt(l, top, proj+out), paint)
    quad(pt(l, z, out), pt(l, z, proj+out), pt(l, top, proj+out), pt(l, top, out), paint)
    quad(pt(r, z, proj+out), pt(r, z, out), pt(r, top, out), pt(r, top, proj+out), paint)
    quad(pt(l, top, proj+out), pt(r, top, proj+out), pt(r, top, out), pt(l, top, out), paint)


def pier(w, s, z0, z1, width, proj=.17, out=0.):
    relief(w, s, z0, width, proj, z1-z0, IRON, out)
    if width > .4:
        relief(w, s, z0, width+.12, proj+.07, .55, SHADE, out)
    relief(w, s, z1-.5, width+.16, proj+.12, .42, CROWN, out)


def wing(m, w, a, b, side):
    piers, centers, step = slots(a, b)
    for f, (z0, z1) in enumerate(FLOORS):
        if not m.detail:
            flat(w, a, b, z0, z1, IRON)
        for i, s in enumerate(centers):
            rise = (.78, 0, .42)[f]
            spring = (10.15, 15.95, 20.55)[f]
            opening(w, s-step/2, s+step/2, z0, z1, s, 1.56, z0+(.55, .95, .5)[f],
                    spring, rise, IRON, room(side, f+1, i))
            if m.detail and i not in (1, 4, 6):
                pier(w, s+step/2, z0+.1, z1-.45, .32, .12)
            if m.detail and f == 1:
                w.panel(s, z0+.3, 1.5, .4, SHADE, .03)
            if m.detail and f != 1:
                relief(w, s, spring+rise-.05, .24, .14, .34, CROWN)
        for i, s in enumerate(piers):
            if m.detail:
                flat(w, s-.275, s+.275, z0, z1, IRON)
                pier(w, s, z0+.05, z1-.42, .53, .24)
            else:
                w.panel(s, z0, .5, z1-z0, CROWN, .06)
        ledge(w, a, b, z1-.42, .22, .27, IRON)
        ledge(w, a, b, z1-.2, .2, .42, CROWN)

    # Shop windows in three broad bays, under a full-width transom.
    if not m.detail:
        flat(w, a, b, -.3, 7, IRON)
    else:
        flat(w, a, b, 5.65, 6.6, IRON)
        flat(w, a, b, -.3, .55, SHADE)
        flat(w, a, b, .55, 5.65, SASH, -.32)
    for g in range(3):
        l, r = piers[g]+.4, piers[g+1]-.4
        mid = (l+r)/2
        # The east end is a service entrance and the west end has the canopy.
        entry = (side == 0 and g == 0) or (side == 1 and g == 2)
        for j, c in enumerate(((l+mid)/2, (mid+r)/2)):
            width = (r-l)/2-.16
            at = -.28 if m.detail else .05
            pane = glass("2f3b41") if entry else (warm("9fb0ae") if (g+j+side) % 3 else window("7f969b"))
            w.panel(c, .5, width, 3.55, pane, at)
            w.panel(c, 4.2, width, 1.45, glass("6d8583"), at)
            if m.detail:
                w.panel(c, .5, .09, 5.1, SASH, at+.04)
                w.panel(c, 4.03, width, .2, SASH, at+.05)
        if m.detail:
            m.column(*w.xy(mid, -.08), .5, .13, 5.2, IRON, 7)
    if m.detail:
        for s in piers:
            w.box(s, -.3, .78, .52, 6.9, IRON, 0)
            w.box(s, -.3, .9, .62, 1.1, SHADE, 0)
            w.box(s, 5.55, .92, .66, .5, CROWN, 0)
    ledge(w, a, b, 6.55, .22, .32, IRON)
    ledge(w, a, b, 6.77, .23, .55, CROWN)
    return piers, centers, step


def fifth(m, w, piers, centers, step, groups, side):
    """Paired small arches at the ends, broad openings in the middle."""
    for g in groups:
        ids = ([0, 1], [2, 3, 4], [5, 6])[g]
        l, r = piers[g]-.275, piers[g+1]+.275
        if not m.detail:
            flat(w, l, r, 22, 26.2, IRON)
        for i in ids:
            s = centers[i]
            a, b = s-step/2, s+step/2
            if g == 1:
                opening(w, a, b, 22, 25.1, s, 1.5, 22.45, 24.3, .36, IRON, room(side, 4, i))
            else:
                for j in (-1, 1):
                    u = s+j*.47
                    opening(w, a if j < 0 else s, s if j < 0 else b, 22, 25.1, u, .68,
                            22.45, 24.2, .34, IRON, room(side, 4, i*2+(j > 0)), n=4, bars=False)
            if m.detail and i not in (1, 4, 6):
                pier(w, s+step/2, 22.05, 25.1, .28, .12)
        if m.detail:
            flat(w, l, r, 25.1, 26.2, IRON)
            for s in (piers[g], piers[g+1]):
                flat(w, s-.275, s+.275, 22, 25.1, IRON)
                pier(w, s, 22.05, 25.25, .5, .24)
            for i in ids:
                swag(w, centers[i], 25.72, step*.62)


def swag(w, s, z, width, out=.06):
    pts = [w.pt(s+width*t, z-.36*(1-4*t*t), out) for t in (-.5, -.2, .2, .5)]
    w.model.rail(pts, .085, CROWN, 4)


def main_cornice(m, w, a, b, out=0.):
    ledge(w, a, b, 26.0, .2, .3+out, SHADE)
    ledge(w, a, b, 26.55, .2, .82+out, IRON)
    ledge(w, a, b, 26.75, .25, 1.0+out, CROWN)
    if not m.detail:
        flat(w, a, b, 26.2, 26.55, SHADE, .02)
        return
    n = round((b-a)/.74)
    for i in range(n):
        w.box(a+(b-a)*(i+.5)/n, 26.2, .3, .6+out, .35, IRON, .3+out/2)
    flat(w, a, b, 26.2, 26.55, SHADE, .02)
    for s in (a+.3, b-.3):
        w.box(s, 25.35, .42, .85+out, 1.2, CROWN, .42+out/2)


def pavilion(m, w):
    a, b, out = EAST, WEST, .26
    c = (a+b)/2
    sides = (a+2.25, b-2.25)
    edge = 2.95                       # half of the center opening bay
    mids = (c-edge-.35, c+edge+.35)
    if not m.detail:
        flat(w, a, b, -.3, 26, IRON, out)
    for s in (a, b):                  # returns beside the slightly lower wings
        w.box(s+(.05 if s == a else -.05), 7, .1, .5, 19, IRON, 0)

    # Two attached columns, doors, then the arch rising through the second floor.
    for s in sides:
        for z, h in ((.6, 3.4), (4.2, 1.35)):
            w.panel(s, z, 2.0, h, warm("8d9f9f") if z < 1 else glass("647c7e"), .3)
    w.panel(c, .1, 4.9, 3.7, window("6c8083"), .3)
    w.panel(c, 4.05, 4.9, 1.5, warm("8d9f9f"), .3)
    if m.detail:
        flat(w, a, b, -.3, 7, IRON, .26)
        for u in (-1.25, 0, 1.25):
            w.panel(c+u, .1, .13, 5.45, SASH, .35)
        w.panel(c, 3.8, 4.9, .25, SASH, .36)
        for s in (a+.45, a+3.95, b-3.95, b-.45):
            w.box(s, -.3, .72, .3, 6.2, IRON, .4)
            w.box(s, 5.4, .84, .42, .45, CROWN, .43)
    for s in (c-3.0, c+3.0):
        m.column(*w.xy(s, .72), -.3, .36, 6.0, IRON, 9 if m.detail else 6, .31)
        if m.detail:
            w.box(s, -.3, .95, .95, .75, SHADE, .72)
            w.box(s, 5.35, .84, .84, .35, CROWN, .72)
    w.box(c, 5.7, 7.0, 1.0, .95, IRON, .66)
    ledge(w, a, b, 6.65, .35, .62, CROWN)
    w.box(c, 6.65, 7.4, .8, .36, CROWN, .95)

    for j, s in enumerate(sides):
        l, r = (a, mids[0]) if j == 0 else (mids[1], b)
        opening(w, l, r, 7, 11.35, s, 1.7, 7.45, 10.15, 0, IRON, room(2, 1, j), out)
        opening(w, l, r, 11.75, 16.85, s, 1.7, 12.5, 16.0, 0, IRON, room(2, 2, j), out)
        opening(w, l, r, 17.25, 25.1, s, 1.75, 17.75, 23.6, .87, IRON, room(2, 3, j), out)
        w.box(s, 20.95, 1.75, .26, 1.05, SHADE, out-.12)
        if m.detail:
            w.panel(s, 21.15, 1.4, .6, CROWN, out+.02)
    opening(w, *mids, 7, 11.35, c, 5.3, 7.0, 7.25, 2.65, IRON, warm("78898c"), out, .4, 12, False)
    opening(w, *mids, 11.75, 16.85, c, 5.0, 12.5, 16.0, 0, IRON, room(2, 2, 5), out, bars=False)
    opening(w, *mids, 17.25, 25.1, c, 5.0, 17.75, 22.3, 2.4, IRON, room(2, 3, 9), out, .4, 10, False)
    w.box(c, 20.95, 5.0, .3, 1.15, SHADE, out-.1)
    if m.detail:
        archway(w, c, 7.25, 2.68, .42, .14, IRON, CROWN, out+.13, 12)
        archway(w, c, 22.3, 2.45, .22, .1, IRON, CROWN, out+.09, 10)
        for u in (-1.6, -.55, .55, 1.6):
            w.panel(c+u, 7.0, .13, (2.0 if abs(u) > 1 else 2.6), IRON, out-.33)
        w.panel(c, 8.75, 4.6, .13, IRON, out-.32)
        for u in (-1.95, 1.95):
            w.box(c+u*1.44, 10.15, .5, .06, .5, CROWN, out+.04)
        # Plain cartouche. The original monogram is left out.
        x, y = w.xy(c, out+.25)
        m.ellipsoid(x, y, 10.95, .48, .25, .62, CROWN, 8, 4)
        for u in (-1, 1):
            m.beam(w.pt(c+u*.4, 11.0, out+.12), w.pt(c+u*1.7, 11.3, out+.08), .2, CROWN, 5, .05)
        for z0, z1 in ((12.5, 16.0), (17.75, 20.95)):
            for u in (-.95, .95):
                m.column(*w.xy(c+u, out-.02), z0, .19, z1-z0, IRON, 7, .16)
                w.box(c+u, z1-.3, .48, .4, .3, CROWN, out-.02)
        for u in (-.85, .85):
            w.box(c+u, 22.1, .2, .2, 2.2, IRON, out-.25)
        for u in (0, -1.75, 1.75):
            for z0, z1 in ((12.5, 16.0), (17.75, 20.95)):
                w.panel(c+u, z0, .1, z1-z0, SASH, out-.25)
        for z in (14.3, 19.4):
            w.panel(c, z, 5.0, .1, SASH, out-.24)
        for z0, z1 in ((7.05, 11.2), (11.8, 16.8), (17.3, 25.1)):
            for s in (a+.36, a+4.0, b-4.0, b-.36):
                if z0 < 8 and s not in (a+.36, b-.36):
                    continue
                pier(w, s, z0, z1, .55, .2, out)
        for i in range(6):
            swag(w, a+(b-a)*(i+.5)/6, 25.75, 1.5, out+.06)
        flat(w, a, b, 25.1, 26, IRON, out)
        for z0, z1 in ((11.35, 11.75), (16.85, 17.25)):
            flat(w, a, b, z0, z1, IRON, out)
    for z in (11.35, 16.85):
        ledge(w, a, b, z, .2, .5, IRON)
        ledge(w, a, b, z+.2, .2, .72, CROWN)
    main_cornice(m, w, a, b, out)

    # A shallow sixth floor with round lights, below the long parapet.
    back = -.3
    if not m.detail:
        flat(w, a, b, 27, 31.4, IRON, back)
    bays = [(a, mids[0], sides[0], 1.45), (mids[0], c-1.15, c-1.95, .85),
            (c-1.15, c+1.15, c, 1.3), (c+1.15, mids[1], c+1.95, .85),
            (mids[1], b, sides[1], 1.45)]
    for i, (l, r, s, width) in enumerate(bays):
        opening(w, l, r, 27, 31.4, s, width, 27.55, 29.35, 0, IRON, room(2, 5, i), back, .17)
        if i != 2:
            roundel(w, s, 30.4, .47, glass("3d505b"), CROWN, back+.04, .13, 12 if m.detail else 8)
    if m.detail:
        archway(w, c, 29.75, .82, .2, .1, CROWN, CROWN, back+.1, 8)
        for s in (a+.33, a+4.0, b-4.0, b-.33):
            pier(w, s, 27, 31.4, .5, .16, back)
    ledge(w, a, b, 31.4, .3, .1, CROWN)
    w.box(c, 31.7, b-a, .5, 1.85, IRON, -.3)
    w.box(c, 33.55, b-a, .62, .18, CROWN, -.3)
    if m.detail:
        for i in range(9):
            w.panel(a+(b-a)*(i+.5)/9, 32.2, 1.15, .8, SHADE, -.03)


def attic(m, w, piers):
    """Fourteen round-headed lights behind the west wing's cornice."""
    a, b, back = WEST, 2*W, -.2
    if not m.detail:
        flat(w, a, b, 27, 29.75, IRON, back)
    k = 0
    for g, n in enumerate((4, 6, 4)):
        l, r = piers[g]+.275, piers[g+1]-.275
        p = (r-l)/n
        for i in range(n):
            s = l+p*(i+.5)
            opening(w, s-p/2, s+p/2, 27, 29.75, s, .82, 27.5, 28.7, .41, IRON,
                    room(3, 5, k), back, .24, 5, False)
            k += 1
    if m.detail:
        for s in piers:
            flat(w, s-.275, s+.275, 27, 29.75, IRON, back)
            w.box(s, 27, .5, .16, 2.75, IRON, back+.08)
    ledge(w, a, b, 29.7, .22, -.08, IRON, .55)
    ledge(w, a, b, 29.92, .16, .02, CROWN, .55)


def greenhouse(m, w, piers):
    """The two-storey glazed studio over the east wing."""
    p = piers
    parts = [(p[0]+.1, p[1]-.1, 22.25, 29.0, 4, 5), (p[1]+.35, p[2]-.2, 22.25, 29.0, 6, 5),
             (p[2]+.2, EAST-.15, 26.4, 29.0, 6, 2)]
    out = -.12
    for k, (l, r, z0, z1, nx, nz) in enumerate(parts):
        dx, dz = (r-l)/nx, (z1-z0)/nz
        for i in range(nx):
            for j in range(nz):
                n = (i*37+j*59+k*23+i*j*11) % 17
                w.panel(l+(i+.5)*dx, z0+j*dz, dx, dz,
                        window("7d99a6") if n < 2 else glass(SKY[n % 3]), out-.08)
        if m.detail:
            for i in range(1, nx):
                w.panel(l+i*dx, z0, .08, z1-z0, IRON, out)
            for j in range(1, nz):
                w.panel((l+r)/2, z0+j*dz, r-l, .08, IRON, out+.01)
    for l, r in ((0, p[0]+.1), (p[1]-.1, p[1]+.35), (p[2]-.2, p[2]+.2), (EAST-.15, EAST)):
        w.box((l+r)/2, 22, r-l, .48, 7.4, IRON, -.24)
    for l, r in ((p[0]+.1, p[1]-.1), (p[1]+.35, p[2]-.2)):
        ledge(w, l, r, 22, .26, -.02, IRON)
    ledge(w, p[2]+.2, EAST, 26.2, .22, .12, CROWN)
    ledge(w, 0, EAST, 29.0, .45, .02, CROWN)


def canopy(m, w, s):
    """Ribbed copper and glass half dome over the west entrance."""
    x, y = w.xy(s, .15)
    n = 16 if m.detail else 10
    tint = metal("5d6f6c")
    m.dome(x, y, 3.55, 2.05, 2.15, tint, n, 5 if m.detail else 3)
    m.column(x, y, 3.2, 2.1, .38, COPPER, n, cap=False)
    if m.detail:
        for i in range(9):
            t = pi*i/8
            m.rail([(x+2.08*cos(t)*cos(q), y+2.08*sin(t)*cos(q), 3.57+2.18*sin(q))
                    for q in (0, .4, .8, 1.2, 1.5)], .035, COPPER, 3)


def south(m):
    """Red brick over a black cast-iron ground floor: eight paired bays."""
    w = m.wall((-W, REAR), (W, REAR))
    bay = 2*W/8
    if m.detail:
        flat(w, 0, 2*W, 5.95, 7, BLACK)
        flat(w, 0, 2*W, -.3, .5, BLACK)
        flat(w, 0, 2*W, .5, 5.95, BLACK, -.3)
    else:
        flat(w, 0, 2*W, -.3, 7, BLACK)
        flat(w, 0, 2*W, 7, 25, BRICK)
    if m.detail:
        flat(w, 2*W-.99, 2*W-.01, 23.88, 24.14, STONE, .03)
    for i in range(8):
        for j in range(3):
            s = i*bay+.45+(bay-.9)*(j+.5)/3
            n = (i*5+j*3+i*j) % 11
            at = -.26 if m.detail else .05
            # Shutters fill the east bays, loading doors and louvers the west.
            low = metal("4d5254") if n in (0, 4, 7) else glass("52636a")
            w.panel(s, .45, 1.62, 3.5, warm("7e8b89") if n in (2, 9) else low, at)
            w.panel(s, 4.2, 1.62, 1.75, window("6e7f82") if n == 5 else glass("414e54"), at)
            if m.detail:
                w.panel(s, 3.9, 1.9, .32, BLACK, at+.05)
                if j:
                    relief(w, s-(bay-.9)/6, -.3, .24, .33, 6.3, BLACK, -.26)
        for f, z in enumerate((7.0, 12.1, 17.1)):
            z1 = (12.1, 17.1, 21.9)[f]
            for j in (0, 1):
                s = (i+.25+.5*j)*bay
                top = z1-1.45
                opening(w, s-bay/4, s+bay/4, z, z1, s, 1.72, z+.42, top, .42,
                        BRICK, room(4, f+1, i*2+j), 0, .27, 4, True, BLACK)
                if m.detail:
                    hood(w, s, bay/4, 1.72, top, .42)
        for j in range(4):
            s = (i+.5)*bay+(-1.92, -.72, .72, 1.92)[j]
            l = (i*bay, (i+.5)*bay-1.32, (i+.5)*bay, (i+.5)*bay+1.32)[j]
            r = ((i+.5)*bay-1.32, (i+.5)*bay, (i+.5)*bay+1.32, (i+1)*bay)[j]
            opening(w, l, r, 21.9, 25, s, .82, 22.55, 24.0, .4, BRICK,
                    room(4, 4, i*4+j), 0, .27, 4, False)
        if m.detail:
            flat(w, max(.01, i*bay-.99), i*bay+.99, 23.88, 24.14, STONE, .03)
    if m.detail:
        for i in range(9):
            s = min(max(i*bay, .3), 2*W-.3)
            w.box(s, -.3, .62, .56, 6.3, BLACK, 0)
            w.box(s, 24.75, .34, 1.25, 1.55, COPPER, .6)
            w.box(s, 26.8, .42, .4, .55, COPPER, 1.15)
    ledge(w, 0, 2*W, 6.45, .28, .35, BLACK)
    ledge(w, 0, 2*W, 6.73, .27, .62, BLACK)
    for z in (12.1, 17.1):
        w.box(W, z+.22, 2*W, .14, .2, STONE, .04)
    w.box(W, 21.75, 2*W, .3, .35, brick("8f4635"), .1)
    ledge(w, 0, 2*W, 24.75, .4, .25, COPPER)
    ledge(w, 0, 2*W, 26.2, .3, 1.25, COPPER)
    ledge(w, 0, 2*W, 26.5, .3, 1.45, COPPER)
    flat(w, 0, 2*W, 25.1, 26.2, COPPER, .1)
    if m.detail:
        for i in range(40):
            if i % 5:
                relief(w, 2*W*i/40, 25.55, .22, .85, .65, COPPER)


def hood(w, s, half, width, spring, rise, n=4):
    """Stone band stepping over each segmental window head."""
    m, out = w.model, .035
    pts = [(-cos(pi*i/n), sin(pi*i/n)) for i in range(n+1)]
    inner = [w.pt(s+width/2*u, spring+rise*v, out) for u, v in pts]
    outer = [w.pt(s+(width/2+.24)*u, spring+.22+(rise+.12)*v, out) for u, v in pts]
    for i in range(n):
        m.quad(inner[i], inner[i+1], outer[i+1], outer[i], STONE)
    for l, r in ((s-half, s-width/2), (s+width/2, s+half)):
        flat(w, l, r, spring-.08, spring+.24, STONE, out)


def skylight(m, x, y, w, d, z, curb, peak, ridge=.3):
    """Hipped glass roof. The four slopes have distinct sky tones."""
    m.box(x, y, z, w, d, curb-z, PALE, top=False, bottom=False)
    low = rectangle(x, y, w-.3, d-.3)
    high = rectangle(x, y, w*ridge*.4, d*ridge*.4)
    m.cap(high, peak, PALE)
    for i in range(4):
        a, b, c, e = low[i], low[(i+1) % 4], high[(i+1) % 4], high[i]
        m.quad((*a, curb), (*b, curb), (*c, peak), (*e, peak), glass(("50707c", "5f828e")[i % 2]))
        if m.detail:
            m.beam((*a, curb+.03), (*e, peak+.03), .07, PALE, 4)
            for t in (.25, .5, .75):
                p = [a[k]+(b[k]-a[k])*t for k in (0, 1)]
                q = [e[k]+(c[k]-e[k])*t for k in (0, 1)]
                m.beam((*p, curb+.03), (*q, peak+.03), .035, PALE, 3)
    m.cap(rectangle(x, y, w, d), curb-.02, PALE)


def roofs(m):
    # Low rear roof, with the long ridge the survey shows at x=1.
    stations = [(-29.7, 25.9), (-20, 25.45), (-5.9, 26.05)]
    for (y0, z0), (y1, z1) in zip(stations, stations[1:]):
        xs = [(-W, z0-.1, z1-.1), (-7, z0+.1, z1+.1), (1, 26.4, 26.4), (7.9, z0, z1), (W, z0, z1)]
        for (xa, a0, a1), (xb, b0, b1) in zip(xs, xs[1:]):
            m.quad((xa, y0, a0), (xb, y0, b0), (xb, y1, b1), (xa, y1, a1), ROOF)
    m.quad((7.9, -5.9, 26.05), (W, -5.9, 26.05), (W, 17.4, 27.2), (7.9, 17.4, 27.2), "aea38f")

    left, right = W-WEST, W-EAST      # pavilion x limits
    m.prism([(-W, -5.9), (left, -5.9), (left, 29.6), (-W, 29.6)], 25.2, 30.0, PALE, ROOF)
    m.prism([(left, 5.3), (right, 5.3), (right, 29.6), (left, 29.6)], 25.2, 33.2,
            brick("a06a55"), "bdb6a8")
    m.prism([(right, 17.4), (W, 17.4), (W, 29.6), (right, 29.6)], 25.2, 29.3, PALE, "a99b87")
    m.box((left+right)/2, -.3, 25.2, right-left, 11.2, 5.1, PALE, bottom=False)
    skylight(m, .85, -.15, 13.3, 10.4, 30.3, 30.7, 33.5, .45)
    m.box(4.1, 7.5, 33.2, 7.4, 4.2, 3.2, PALE, top="c5bfb2", bottom=False)
    skylight(m, 17.1, 13.0, 7.0, 7.4, 26.8, 27.9, 29.8)
    skylight(m, 17.2, -14.6, 6.4, 7.2, 25.4, 26.4, 28.3)
    # Bulkheads beside the west party wall, and the wall behind the attic.
    for x0, x1, y0, y1, z0, z1 in [
            (-W, -20.7, 9.2, 17.2, 30, 33.9), (-W, -22.4, -5.9, 9.2, 30, 33.4),
            (-W, -22.3, 17.2, 23.4, 30, 32.5), (-22.3, left, 21.8, 23.2, 30, 33.0),
            (-W, -23.8, -12.6, -5.9, 25, 28.4), (-W, -23.6, -29.5, -24.4, 25, 27.8),
            (23.6, W, -13.2, -3.7, 25, 28.5), (22.4, W, 17.4, 22.8, 29, 30.7),
            (right, 22.4, 17.4, 19.1, 29, 30.2), (right, 11.2, -.8, 1.3, 25.9, 28.4),
            (23.2, W, -29.5, -27.3, 25, 28.3)]:
        if not m.detail and (x1-x0)*(y1-y0) < 20:
            continue
        m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, SHADE, top="aaa497", bottom=False)
    if not m.detail:
        return
    skylight(m, -24.4, 21.0, 3.6, 4.2, 32.5, 32.7, 33.4)
    # Parapets.
    for x, y, w, d, z, h in [
            (0, -5.9, 2*W, .35, 25.8, .7), ((left-W)/2, -5.85, left+W, .3, 30, .65),
            (left+.15, 17.4, .3, 24.2, 33.2, .5), (right-.15, 17.4, .3, 24.2, 33.2, .5),
            ((left+right)/2, 5.45, right-left-.6, .3, 33.2, .5),
            (W-.15, 5.8, .3, 23, 25.8, 1.55), (-W+.15, -17, .3, 24, 25.3, 1.1),
            (W-.15, -19, .3, 24, 25.3, 1.1)]:
        m.box(x, y, z, w, d, h, CROWN, bottom=False)
    # Open steel stand on the west roof.
    steel = "77736b"
    frame = rectangle(-16.8, -.6, 7.4, 5.0)
    inner = rectangle(-16.8, -.6, 4.2, 3.0)
    for ring in (frame, inner):
        m.edge(ring, 31.35, .11, steel, 4)
        for x, y in ring:
            m.box(x, y, 30, .18, .18, 1.35, steel, bottom=False)
    for p, q in zip(frame, inner):
        m.beam((*p, 31.35), (*q, 31.35), .08, steel, 4)
    # White insulated pipe run down to the 22nd Street side and its plant.
    pipe = "e9e7e0"
    for off in (0, .5):
        m.rail([(-23.0-off, 2.0, 33.75), (-19.4-off, -2.4, 30.65), (-19.4-off, -6.3, 30.65)], .15, pipe, 5)
        m.rail([(-19.4-off, -6.35, 26.4), (-19.4-off, -23.9-off, 26.4), (14.2, -23.9-off, 26.75),
                (18.7, -20.9-off, 26.6), (25.4, -20.9-off, 26.6)], .15, pipe, 5)
    m.beam((-25.8, -19.5, 26.4), (-19.4, -19.5, 26.4), .15, pipe, 5)
    for x, y, w, d, h in [(20.8, -25.4, 2.2, 2.6, 2.5), (24.2, -24.0, 2.3, 3.4, 1.2),
                          (17.2, -25.7, 1.6, 1.4, 2.6)]:
        m.box(x, y, 25.9, w, d, h, metal("979b98"), bottom=False)
    for x, y, s in [(-3.2, 18.4, 2.6), (3.1, 16.8, 1.5)]:
        m.box(x, y, 33.2, s, s, .35, PALE, bottom=False)
        m.box(x, y, 33.55, s*.45, s*.45, .55, metal("a3a5a0"), bottom=False)


def build(m):
    m.sides([(-W, -29.6), (W, -29.6), (W, 29.6), (-W, 29.6)], -.3,
            [(-W, -29.6), (W, -29.6), (W, 29.6), (-W, 29.6)], 25.8, masonry("a98f7d"))
    roofs(m)
    w = m.wall((W, FRONT), (-W, FRONT))
    p, c, step = wing(m, w, 0, EAST, 0)
    fifth(m, w, p, c, step, [2], 0)
    greenhouse(m, w, p)
    p, c, step = wing(m, w, WEST, 2*W, 1)
    fifth(m, w, p, c, step, [0, 1, 2], 1)
    main_cornice(m, w, WEST, 2*W)
    attic(m, w, p)
    canopy(m, w, (p[2]+p[3])/2)
    # Close the relief at both party walls.
    w.box(.06, -.3, .12, .5, 22.3, IRON, -.25)
    w.box(2*W-.06, -.3, .12, .5, 27.3, IRON, -.25)
    pavilion(m, w)
    south(m)
    if m.detail:
        for s in (4, 12, 22, 30, 38, 45):
            m.light(*w.xy(s, 1.6), 3.4, 7, "ffc889")
