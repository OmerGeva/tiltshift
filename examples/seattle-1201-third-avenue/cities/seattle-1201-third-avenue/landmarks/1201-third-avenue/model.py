"""1201 Third Avenue, Seattle. -Y faces Third, +X University, +Y Second, -X Seneca.

Z = 0 is the Second Avenue sidewalk, 27.1 m NAVD88. Third Avenue is really 10.5 m
higher, so the lowest order of the base is drawn down to the flat map.
"""
from math import sqrt
from art import ashlar, brick, glass, metal, pavers, rectangle, setts, washed, window

BLOCK = [(-33.6, -27.6), (41, -27.6), (41, 45.6), (-33.6, 45.6)]
PLACE = dict(name="1201 Third Avenue", at=[-122.336070514, 47.607194039], angle=121.7,
             group="attraction", view=[0, 4, 108, 16.95, 60, 165], detail=62,
             replace=[[(-33, -27), (40.4, -27), (40.4, 45), (30.4, 45), (30.4, 27),
                       (-33, 27)]],
             lot=dict(ground=BLOCK, surface="plaza"))

GRANITE = ashlar("c9b196")
BAND = ashlar("dcc8ae")
PLINTH = ashlar("a08a73")
BRICK = brick("9c5a45")
STONE = ashlar("b98f73")
GREEN = glass("3f7f88")
DEEP = glass("2c5f6c")
TRIM = washed("e6ebe7")
ROOM = window("4d7c84")        # dark by day, lit at night
ROOF = metal("b9c3c4")
RIB = metal("dce3e1")
GREY = metal("87949a")
DECK = "8d8a83"

HALF = 22.15               # shaft and crown arms
CORE = 13.1                # half width of an arm, and of the central roof
FOOT, BELT, BOWTOP, CORNER = 25.4, 159.1, 168.7, 179.2
ARMBAND, ARMTOP, SPRING, CROWN = 198.3, 208.9, 210.1, 215.5
FLOOR = (BELT-FOOT)/36
BOW = [-11.6, -9.75, -7.8, -5.8, -3.7, -2.2, 2.2, 3.7, 5.8, 7.8, 9.75, 11.6]


def reach(s):
    """Distance of the bowed bay from the middle of the tower."""
    return HALF if abs(s) > 11.5 else 4 + sqrt(21.5**2-s*s)


def turn(k, s, d):
    """A point on face k, s metres to the right seen from outside, d from the centre."""
    return ((s, -d), (d, s), (-s, d), (-d, -s))[k]


def side(m, k, d, a=-HALF, b=HALF):
    """A flat wall. Offsets along it are measured from the middle of the face."""
    return m.wall(turn(k, a, d), turn(k, b, d))


def occupied(k, i, f):
    n = (k*7919 + i*3571 + f*2741 + 97) * 40503 & 0xffff
    return (n ^ n >> 7) % 100 < 16


def lattice(m, face, s, z, w, h, out, cells=1, tint=TRIM):
    """White square frames with a star of thin bars, the building's repeated ornament."""
    if not m.detail:
        face.panel(s, z+h*.3, w, h*.4, tint, out)
        return
    for e in (z, z+h-.14):
        face.panel(s, e, w, .14, tint, out)
    for c in range(cells):
        l, r = s-w/2+w*c/cells, s-w/2+w*(c+1)/cells
        for p, q in ((z, z+h), (z+h, z)):
            m.wire(face.pt(l, p, out), face.pt(r, q, out), .07, tint)
        m.wire(face.pt((l+r)/2, z, out), face.pt((l+r)/2, z+h, out), .06, tint)


def studs(m, face, places, z, size=.85):
    if m.detail:
        for s in places:
            c = face.pt(s, z+size/2, .34)
            q = [face.pt(s+u*size/2, z+size/2+v*size/2, .06) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for i in range(4):
                m.tri(q[i], q[(i+1) % 4], c, TRIM if i > 1 else GREY)


def bow_ring(extra=0):
    ring = []
    for k in range(4):
        ring.append(turn(k, -HALF-extra, HALF+extra))
        ring += [turn(k, s, reach(s)+extra) for s in BOW]
    return ring


def shaft(m):
    for k in range(4):
        # Granite corners with a pair of ribbon windows around a round white column.
        for i, c in enumerate((-16.9, 16.9)):
            wall = side(m, k, HALF, c-5.25 if c < 0 else c-5.3, c+5.3 if c < 0 else c+5.25)
            m.quad(wall.pt(0, FOOT), wall.pt(wall.length, FOOT), wall.pt(wall.length, BELT), wall.pt(0, BELT), GRANITE)
            mid = wall.length/2
            for f in range(36):
                z = FOOT+f*FLOOR+1.25
                on = [occupied(k, i*2+j, f) for j in (0, 1)]
                if m.detail:
                    for j, s in enumerate((-2.1, 2.1)):
                        wall.panel(mid+s, z, 3.1, 1.62, ROOM if on[j] else DEEP, .06)
                    wall.panel(mid, z, .62, 1.62, TRIM, .09)
                else:
                    wall.panel(mid, z, 7.3, 1.62, DEEP, .06)
                    for j, s in enumerate((-2.1, 2.1)):
                        if on[j]:
                            wall.panel(mid+s, z, 3.1, 1.62, ROOM, .12)
            # Two tall double-height tiers finish each corner.
            for z, top in ((BELT, BOWTOP), (BOWTOP, CORNER)):
                m.quad(wall.pt(0, z), wall.pt(wall.length, z), wall.pt(wall.length, top), wall.pt(0, top), GRANITE)
                tall(m, wall, mid, z+1.3, 7.3, top-z-2.2, k+i, z)
        # Convex curtain wall. Each facet owns its surface.
        for i, (a, b) in enumerate(zip(BOW, BOW[1:])):
            w = m.wall(turn(k, a, reach(a)), turn(k, b, reach(b)))
            stone = i in (4, 6)
            m.quad(w.pt(0, FOOT), w.pt(w.length, FOOT), w.pt(w.length, BELT), w.pt(0, BELT),
                   GRANITE if stone else GREEN)
            m.quad(w.pt(0, BELT), w.pt(w.length, BELT), w.pt(w.length, BOWTOP), w.pt(0, BOWTOP),
                   GRANITE if stone else DEEP)
            mid = w.length/2
            if stone:
                continue
            for f in range(1, 36):
                z = FOOT+f*FLOOR
                if i == 5:
                    lattice(m, w, mid, z-.55, 3.5, 1.25, .1, 2)
                if occupied(k, i+5, f):
                    w.panel(mid, z+.95, min(w.length-.3, 2.6), 2.1, ROOM, .06)
            if m.detail:
                for f in range(1, 36):
                    if i != 5:
                        w.panel(mid, FOOT+f*FLOOR, w.length, .17, TRIM, .08)
                w.panel(.1, FOOT, .16, BELT-FOOT, TRIM, .1)
                if i in (3, 5, 10):
                    w.panel(w.length-.1, FOOT, .16, BELT-FOOT, TRIM, .1)
            if i in (1, 2, 5, 8, 9):
                lattice(m, w, mid, BELT+2.9, w.length-.5, 3.6, .12)
        # Curved stone courses above the podium and around the bow head.
        for z, h in ((FOOT+3.6, .95), (BELT-.45, 1.1), (BOWTOP-1, 1.1))[0 if m.detail else 1:]:
            for a, b in zip(BOW, BOW[1:]):
                w = m.wall(turn(k, a, reach(a)+.22), turn(k, b, reach(b)+.22))
                m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, z+h), w.pt(0, z+h), BAND)
                if m.detail:
                    v = m.wall(turn(k, a, reach(a)), turn(k, b, reach(b)))
                    m.quad(w.pt(0, z+h), w.pt(w.length, z+h), v.pt(v.length, z+h), v.pt(0, z+h), BAND)
        face = side(m, k, HALF)
        for z in (BELT, BOWTOP):
            for s in (-16.9, 16.9):
                face.box(HALF+s, z-.45, 10.7, .5, 1.1, BAND, 0)
            studs(m, face, (.9, 9.8, 34.5, 43.4), z-.35)
    m.cap(bow_ring(), BOWTOP+.1, DECK)


def tall(m, wall, s, z, w, h, seed, level=0):
    """A multi-storey window with white bars and occasional occupied rooms."""
    wall.panel(s, z, w, h, DEEP, .06)
    rows = max(2, round(h/FLOOR))
    for r in range(rows):
        if (seed*5+r*3+int(level)) % 7 == 0:
            wall.panel(s+(w/4 if r % 2 else -w/4), z+r*h/rows+.35, w/2-.7, h/rows-.7, ROOM, .12)
    if m.detail:
        n = max(2, round(w/1.9))
        for i in range(1, n):
            wall.panel(s-w/2+w*i/n, z, .5 if n % 2 == 0 and i == n//2 else .13, h, TRIM, .17)
        for r in range(1, rows*2):
            wall.panel(s, z+r*h/rows/2, w, .13, TRIM, .15)


def crown(m):
    # Corner terraces.
    for k in range(4):
        x, y = turn(k, 17.6, 17.6)
        m.box(x, y, CORNER-.5, 9.05, 9.05, .5, BAND, top=DECK, bottom=False)
        for a, b, p, q in ((HALF-.25, CORE, .5, 0), ):
            for wx, wy, w, d in ((a, (HALF+CORE)/2, .5, 9.05), ((HALF+CORE)/2, a, 9.05, .5)):
                px, py = turn(k, wx, wy)
                if k % 2:
                    w, d = d, w
                m.box(px, py, CORNER, w, d, .9, BAND, bottom=False)
    for k in range(4):
        front = side(m, k, HALF, -CORE, CORE)
        n = front.length/2
        m.quad(front.pt(0, BOWTOP), front.pt(2*n, BOWTOP), front.pt(2*n, SPRING), front.pt(0, SPRING), GRANITE)
        for z, h in ((BOWTOP+1, ARMBAND-BOWTOP-1.8), (ARMBAND+1, ARMTOP-ARMBAND-1.9)):
            for s in (-7.65, 7.65):
                tall(m, front, n+s, z, 7.7, h, k*3+(s > 0), z)
            front.panel(n, z, 4.2, h, DEEP, .06)
            if h > 15:
                for r in range(7):
                    lattice(m, front, n, z+1.1+r*FLOOR, 3.5, 1.35, .13, 2)
            elif m.detail:
                for r in (1, 2, 3):
                    front.panel(n, z+r*h/4, 4.2, .13, TRIM, .13)
                for r in (-1, 1):
                    front.panel(n+r*.7, z, .13, h, TRIM, .15)
        for z in (ARMBAND, ARMTOP):
            front.box(n, z-.4, 2*CORE+.3, .5, 1.1, BAND)
            studs(m, front, (.8, n-3, n+3, 2*n-.8), z-.3)
        # Returns of each arm beside the terraces.
        for a, b in ((turn(k, CORE, HALF), turn(k, CORE, CORE)), (turn(k, -CORE, CORE), turn(k, -CORE, HALF))):
            w = m.wall(a, b)
            m.quad(w.pt(0, CORNER), w.pt(w.length, CORNER), w.pt(w.length, SPRING), w.pt(0, SPRING), GRANITE)
            for z, h in ((CORNER+1.6, ARMBAND-CORNER-2.5), (ARMBAND+1, ARMTOP-ARMBAND-1.9)):
                tall(m, w, w.length/2, z, 6.6, h, k*2+5, z)
            w.box(w.length/2, ARMBAND-.4, w.length, .4, 1.1, BAND)
        # Segmental gable: grey tympanum, pale rim, solid thickness and open deck behind.
        N = 12 if m.detail else 6
        R = (CORE**2+(CROWN-SPRING)**2)/2/(CROWN-SPRING)
        pts = [(CORE*(2*i/N-1), CROWN-R+sqrt(max(0, R*R-(CORE*(2*i/N-1))**2))) for i in range(N+1)]
        def at(s, z, d):
            return (*turn(k, s, d), z)
        for (s, z), (t, y) in zip(pts, pts[1:]):
            m.quad(at(s, SPRING, HALF-.35), at(t, SPRING, HALF-.35), at(t, y, HALF-.35), at(s, z, HALF-.35), GREY)
            if m.detail:
                m.quad(at(t, ARMTOP, HALF-2.2), at(s, ARMTOP, HALF-2.2), at(s, z, HALF-2.2), at(t, y, HALF-2.2), GREY)
            m.quad(at(s, z, HALF+.3), at(t, y, HALF+.3), at(t, y, HALF-2.2), at(s, z, HALF-2.2), ROOF)
            m.quad(at(s, max(SPRING, z-.85), HALF+.3), at(t, max(SPRING, y-.85), HALF+.3), at(t, y, HALF+.3), at(s, z, HALF+.3), RIB)
        front.box(n, ARMTOP+.6, 3.5, 1, 4.4, GRANITE, -.1)
        front.panel(n, ARMTOP+1.2, 2.7, 2.9, GREEN, .45)
        lattice(m, front, n, ARMTOP+1.2, 2.7, 2.9, .52)
        # Roof deck, parapets and the pale frames of the window-cleaning gear.
        m.cap([turn(k, s, d) for s, d in ((-CORE, HALF-2.2), (CORE, HALF-2.2), (CORE, CORE), (-CORE, CORE))], ARMTOP, DECK)
        for s in (-CORE+.25, CORE-.25):
            x, y = turn(k, s, (HALF-2.2+CORE)/2)
            size = (.5, HALF-2.2-CORE)
            m.box(x, y, ARMTOP, *(size[::-1] if k % 2 else size), 1.2, BAND, bottom=False)
        for s in (-3.1, 3.1):
            m.beam(at(s, ARMTOP+2.1, CORE), at(s, ARMTOP+2.1, HALF-2.2), .3, ROOF, 4)
        if m.detail:
            m.beam(at(-3.1, ARMTOP+2.1, 16.4), at(3.1, ARMTOP+2.1, 16.4), .22, ROOF, 4)
    # The square attic and ribbed pyramid.
    m.box(0, 0, ARMTOP, 2*CORE, 2*CORE, 7.4, GRANITE, top=BAND, bottom=False)
    m.box(0, 0, ARMTOP+7.4, 2*CORE+.5, 2*CORE+.5, .7, BAND, bottom=False)
    low, high, top = 217.0, 229.4, 235.3
    if m.detail:
        steps = 11
        for i in range(steps):
            r, q = 12.7-10.1*i/steps, 12.7-10.1*(i+1)/steps
            z, y = low+(high-low)*i/steps, low+(high-low)*(i+1)/steps
            m.prism(rectangle(0, 0, 2*r, 2*r), z, z+.42, RIB, cap=False)
            m.prism(rectangle(0, 0, 2*r, 2*r), z+.42, y, ROOF, cap=False, roof=rectangle(0, 0, 2*q, 2*q))
    else:
        m.prism(rectangle(0, 0, 25.4, 25.4), low, high, ROOF, roof=rectangle(0, 0, 5.2, 5.2))
    m.box(0, 0, high-.2, 4.8, 4.8, top-high+.2, RIB, bottom=False)
    for w in m.walls(rectangle(0, 0, 4.8, 4.8)):
        w.panel(2.4, high+1, 3.3, 3.6, washed("cfe6df"), .06)
        lattice(m, w, 2.4, high+1, 3.3, 3.6, .13)
    m.light(0, 0, high+2, 15, "dff3e6")
    for k in range(4):
        m.light(*turn(k, 0, HALF+2), SPRING, 11, "ffdca8")


def bay(m, face, s, w, z, h, lit=False, screen=False):
    """One recessed base opening. Its upper transom stays glazed."""
    if m.detail:
        face.panel(s, z, w, h, TRIM, .05)
    split = h*.68
    face.panel(s, z+.2, w-.5, split-.35, washed("cdd2cd") if screen else ROOM if lit else GREEN, .1)
    face.panel(s, z+split, w-.5, h-split-.25, DEEP, .1)
    if m.detail:
        for t in (-w/4, 0, w/4) if w > 5 else (-w/5, w/5):
            face.panel(s+t, z, .15, h, TRIM, .16)
        face.panel(s, z+split*.5, w, .13, TRIM, .15)


def base(m):
    P = 26.95
    m.box(0, 0, 0, 2*P, 2*P, FOOT, GRANITE, top=DECK, bottom=False)
    for k in range(4):
        face = side(m, k, P, -P, P)
        for z, h, out in ((22.7, .5, .15), (FOOT-.3, 1.3, .2))[0 if m.detail else 1:]:
            face.box(P, z, 2*P+.4, .6, h, BAND, out-.2)
        studs(m, face, [P+t for t in (-24.4, -14.2, -4.8, 4.8, 14.2, 24.4)], 23.6, 1.05)
        for i, (s, w) in enumerate(((-19.3, 6.4), (-9.5, 5.6), (0, 7.4), (9.5, 5.6), (19.3, 6.4))):
            wing = k in (1, 3)
            z, h = (18.1, 4.1) if wing and not (k == 1 and s > 12.7) and not (k == 3 and s < -8.5) else (12.4, 9.5)
            if h > 5:
                bay(m, face, P+s, w, z, h, screen=i != 2)
            else:
                face.panel(P+s, z, w, h, DEEP, .06)
        if k in (0, 2):
            # Tall entrances face Third and, across the terrace, Second.
            for i, (s, w) in enumerate(((-19.3, 6.4), (-9.5, 5.6), (0, 7.4), (9.5, 5.6), (19.3, 6.4))):
                floor = 5.8 if k == 2 else 0
                bay(m, face, P+s, w, floor+.3, 11-floor, lit=i in (0, 2, 3))
            face.box(P, 5.1 if k == 0 else 9.2, 9, 2, .4, TRIM, .9)
            face.box(P, 11.4, 2*P, .45, .55, BAND, 0)
            for s in (-9.5, 9.5):
                m.light(*face.xy(P+s, 2.2), 6 if k == 0 else 9, 9, "ffcf8a")
    m.light(0, -P-2, 4, 12, "ffd59a")


def wings(m):
    # University Street, Seneca Street and the glazed lobby link behind the older corner block.
    for x, y, w, d, h in ((33.5, -7.1, 13.05, 39.6, 17.4), (-29.95, -9.2, 6.05, 35.5, 17.4)):
        m.box(x, y, 0, w, d, h, GRANITE, top=DECK, bottom=False)
        for sx, sy, sw, sd in ((x-w/2+.25, y, .5, d), (x+w/2-.25, y, .5, d), (x, y-d/2+.25, w-1, .5), (x, y+d/2-.25, w-1, .5)):
            m.box(sx, sy, h, sw, sd, .7, BAND, bottom=False)
    m.box(28.6, 19.7, 0, 3.4, 14, 14.5, GREEN, top=GREY, bottom=False)
    for a, b, n in (((40.025, -26.9), (40.025, 12.7), 6), ((-32.975, 8.55), (-32.975, -26.95), 5)):
        f = m.wall(a, b)
        for i in range(n):
            s = f.length*(i+.5)/n
            bay(m, f, s, 4.5, .4, 8, lit=(i*3+n) % 4 == 1)
            f.panel(s, 10.4, 4.5, 4.4, DEEP, .06)
            if (i+n) % 5 == 1:
                f.panel(s-1.1, 10.7, 1.9, 3.8, ROOM, .12)
            if m.detail:
                f.panel(s, 10.4, .15, 4.4, TRIM, .16)
                f.panel(s, 12.6, 4.5, .13, TRIM, .15)
        if m.detail:
            f.box(f.length/2, 9.1, f.length, .4, .5, BAND)
        f.box(f.length/2, 16, f.length, .45, .5, BAND)
    f = m.wall((26.95, -26.9), (40.025, -26.9))
    bay(m, f, 6.5, 7.4, .4, 8, lit=True)
    f.panel(6.5, 10.4, 7.4, 4.4, DEEP, .06)


def corner(m):
    """The retained 1890 block at Second and University, now part of the complex."""
    x, y, w, d, h = 35.4, 28.9, 10, 32.2, 18.2
    m.box(x, y, 0, w, d, h, BRICK, top=DECK, bottom=False)
    for sx, sy, sw, sd in ((x-w/2+.2, y, .4, d), (x+w/2-.2, y, .4, d), (x, y-d/2+.2, w-.8, .4), (x, y+d/2-.2, w-.8, .4)):
        m.box(sx, sy, h, sw, sd, .7, STONE, bottom=False)
    r = [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]
    for j, n in ((1, 8), (2, 3)):
        f = m.wall(r[j], r[(j+1) % 4])
        step = f.length/n
        for z, t in ((4.5, .5), (13.3, .35), (17.3, .8)):
            f.box(f.length/2, z, f.length+.3, .4, t, STONE)
        for i in range(n):
            s = step*(i+.5)
            f.panel(s, .5, 2.7, 3.6, ROOM if (i+j) % 3 == 0 else DEEP, .06)
            for q, z in enumerate((5.7, 9.6)):
                f.panel(s, z, 2.1, 2.6, ROOM if (i*5+q*3+j) % 7 == 0 else DEEP, .06)
            if m.detail:
                f.arch(s, 13.8, 2.5, 3.2, STONE, .06, 8)
                f.arch(s, 14, 2, 2.75, DEEP, .11, 8)
                for q in (5.45, 9.35):
                    f.panel(s, q, 2.5, .25, STONE, .1)
                f.box(step*i+.25, 0, .5, .4, 17.3, STONE)
            else:
                f.panel(s, 14, 2, 2.6, DEEP, .06)


def terrace(m):
    """The public terrace wraps a court at the level of Second Avenue."""
    H = 5.8
    paving = pavers("b9ad9c")
    for x, y, w, d in ((25.1, 38.2, 10.2, 12.4), (-26.5, 38.2, 13, 12.4), (-.05, 29.5, 60.5, 5.0), (-29.95, 17.8, 6.05, 18.4)):
        m.box(x, y, 0, w, d, H, GRANITE, top=paving, bottom=False)
    m.box(-.05, 38.2, 0, 40, 12.4, .12, setts("a99e90"), bottom=False)
    # Shopfronts below the terrace on Second, on each side of the court.
    for a, b, n in (((30.2, 44.4), (20, 44.4), 2), ((-20, 44.4), (-33, 44.4), 3)):
        f = m.wall(a, b)
        for i in range(n):
            f.panel(f.length*(i+.5)/n, .3, 3.3, 3.7, ROOM if i == 1 else DEEP, .06)
        f.box(f.length/2, 4.6, f.length, .4, .4, BAND)
    # A broad stair climbs to the lobby doors.
    n = 12 if m.detail else 2
    for i in range(n):
        d = 6*(1-i/n)
        m.box(0, 32+d/2, .12+(H-.12)*i/n, 13, d, (H-.12)/n, BAND, bottom=False)
    for x, y, w, d in ((25.1, 38, 6, 3), (-26.5, 41.5, 7, 2.4), (-29.9, 17, 2.4, 11), (-13.5, 37.8, 6, 7), (13.5, 37.8, 6, 7)):
        z = .12 if abs(x) < 15 else H
        m.box(x, y, z, w, d, .65, PLINTH, top="596c45", bottom=False)
    for x, y, h in ((-13.5, 39, 10.5), (-14.5, 35.5, 8.5), (12.5, 39, 11), (14.5, 35.6, 9)):
        m.tree(x, y, .7, h)
    for x, y in ((-29.9, 13.5), (-29.9, 20.5), (25.1, 38)):
        m.tree(x, y, H+.6, 5)
    if m.detail:
        for a, b in (((-20, 32), (-6.6, 32)), ((6.6, 32), (20, 32)), ((-20, 44.3), (-20, 32)), ((20, 32), (20, 44.3)), ((-33, 44.3), (-20, 44.3)), ((20, 44.3), (30.1, 44.3))):
            m.wire((*a, H+1.05), (*b, H+1.05), .05, TRIM)
    m.light(0, 38, 3, 10, "ffd092", True)


def build(m):
    base(m)
    wings(m)
    corner(m)
    terrace(m)
    shaft(m)
    crown(m)
