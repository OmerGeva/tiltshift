"""Market Square North: canted glass bays held between stepped stone pylons."""
from art import glass, metal, pavers, rectangle, window

PLACE = dict(
    name="Market Square North",
    at=[-77.0236463, 38.8954577],
    angle=0,
    group="building",
    detail=80,
    replace=[[0, 0, 4, 4]],
    view=[0, -8, 15, 18.3, 58, 38],
)

STONE = "dabcaa"
PALE = "e6cebf"
DEEP = "b8958a"
CORNICE = "8f6961"
ROOF = "a5a6a3"
DECK = pavers("c6b9a4")
FRAME = "e6d9cf"
STEEL = metal("9aa1a2")
GOLD = metal("a48c60")
DARK = glass("48666d")
SKY = glass("7795a3")
ROOM = window("5b7174")
UPPER = window("7795a3")

# Outer limits of the surveyed roof line, rounded to a rectangle.
X, Y = 14.88, 61.5
FLOOR = 3.3
MEZZ, BELT, OVER, GLASS, EAVE = 6.6, 13.2, 16.5, 29.7, 36.2
WALL = 1.45     # the main wall stands back from the cornice edge
CORNER, PYLON, GAP = 3.4, 1.9, 1.2


def ring(inset):
    return rectangle(0, 0, 2*(X-inset), 2*(Y-inset))


def occupied(*key):
    n = 7
    for k in key:
        n = (n*7919+k*104729+13) & 0xffffffff
        n ^= n >> 11
    return n % 100 < 15


def glaze(w, a, b, z, h, n, key, tint=DARK, out=.06, rail=True):
    """One dark sheet, separate lit rooms, and close-view mullions."""
    width, step = b-a, (b-a)/n
    w.panel((a+b)/2, z, width, h, tint, out)
    for i in range(n):
        if occupied(*key, i):
            w.panel(a+(i+.5)*step, z+.06, step-.1, h-.12, UPPER if tint is SKY else ROOM, out+.05)
    if w.model.detail:
        for i in range(1, n):
            w.panel(a+i*step, z, .1, h, FRAME, out+.1)
        if rail:
            w.panel((a+b)/2, z+h*.25, width, .09, FRAME, out+.1)


def rhythm(length, groups):
    """Bay and pylon intervals. Paired pylons separate the groups."""
    count = sum(groups)
    stone = 2*CORNER+PYLON*(count+1)+(PYLON+GAP)*(len(groups)-1)
    size = (length-stone)/count
    s, bays, pylons = CORNER, [], []
    for g, group in enumerate(groups):
        if g:
            s += GAP
        pylons.append(s)
        s += PYLON
        for _ in range(group):
            bays.append((s, s+size))
            s += size
            pylons.append(s)
            s += PYLON
    return bays, pylons


def oriel(m, w, a, b, side, bay):
    lo, hi = a+1.75, b-1.75
    cant, out = .95, 1.05
    top = GLASS+.85
    plan = [w.xy(lo), w.xy(lo+cant, out), w.xy(hi-cant, out), w.xy(hi)]
    m.prism(plan, OVER+.1, top, STONE, PALE, bottom=True)
    for i, f in enumerate(m.walls(plan)[:3]):
        for k in range(4):
            z = OVER+.95+k*FLOOR
            n = 4 if i == 1 else 1
            glaze(f, .1, f.length-.1, z, 2.25, n, (side, bay, k, i))
        if m.detail:
            f.panel(f.length/2, OVER+.1, f.length, .22, PALE, .07)
            f.panel(f.length/2, top-.2, f.length, .2, PALE, .07)
    if m.detail:
        # A shadow reveal in the solid parapet.
        f = m.wall(plan[1], plan[2])
        f.panel(f.length/2, top-.58, f.length*.66, .12, DEEP, .06)
    for k in range(4):
        z = OVER+.95+k*FLOOR
        for e, (p, q) in enumerate([(a+.3, a+.72), (a+.98, lo-.02),
                                    (hi+.02, b-.98), (b-.72, b-.3)]):
            w.panel((p+q)/2, z, q-p, 2.25, DARK, .05)
            if m.detail:
                w.panel((p+q)/2, z+.56, q-p, .08, FRAME, .1)


def pylon(w, s, top=GLASS+1.25):
    """A broad shaft with two shallower, slightly lower ribs."""
    c, h = s+PYLON/2, top-BELT
    if w.model.detail:
        w.box(c, BELT, PYLON, .62, h-.55, STONE, .31)
        w.box(c, BELT, 1.16, .84, h-.2, PALE, .42)
        w.box(c, BELT, .5, 1.02, h, STONE, .51)
    else:
        w.box(c, BELT, PYLON, .84, h-.2, STONE, .42)


def street_front(m, side, groups, ends):
    """One dressed face, using the same bays from pavement to cornice."""
    w = m.walls(ring(WALL))[side]
    base = m.walls(ring(.45))[side]
    shop = m.walls(ring(1.75))[side]
    d = WALL-.45
    bays, pylons = rhythm(w.length, groups)
    for s in pylons:
        pylon(w, s)
    for j, (a, b) in enumerate(bays):
        oriel(m, w, a, b, side, j)
        glaze(w, a+.65, b-.65, BELT+.7, 2.05, 6, (side, j, 40))
        for s in (a+.28, b-.28):
            w.panel(s, BELT+.7, .34, 2.05, DARK, .05)
        for k in range(2):
            glaze(w, a+.12, b-.12, GLASS+.3+k*FLOOR, 2.62, 6, (side, j, 50+k), SKY)
        # Three openings per bay below the string course.
        for k in range(2):
            z = MEZZ+.72+k*FLOOR
            c = (a+b)/2+d
            half = (b-a)*.23
            glaze(base, c-half, c+half, z, 2.05, 3, (side, j, 60+k))
            for sign in (-1, 1):
                p = c+sign*(b-a)*.41
                glaze(base, p-.62, p+.62, z, 2.05, 1, (side, j, 70+k, sign+1))
    # The top glazing continues behind the pylon heads.
    for j, s in enumerate(pylons):
        for k in range(2):
            z = GLASS+.3+k*FLOOR
            w.panel(s+PYLON/2, z, PYLON-.16, 2.62, SKY, .06)
            if m.detail:
                w.panel(s+PYLON/2, z, .1, 2.62, FRAME, .16)
                w.panel(s+PYLON/2, z+.65, PYLON-.16, .09, FRAME, .16)
    # Corner windows turn the angle; slim slots flank them.
    for at, sign in ends:
        for k in range(7):
            z = BELT+.7+k*FLOOR
            h = 2.05 if k == 0 else 2.3
            for p, size in ((.58, 1.1), (2.3, .55)):
                w.panel(at+sign*p, z, size, h, SKY if k > 4 else DARK, .06)
                if m.detail:
                    w.panel(at+sign*p, z+h*.25, size, .08, FRAME, .12)
        # The corner shopfront continues between its two piers.
        near = at+sign*.3-(.6 if at else 0)
        glaze(shop, *sorted((near, near+sign*2.7)), .35, 5.35, 2, (side, int(at), 95), rail=False)
        shop.panel(near+sign*1.35, 3.35, 2.7, .62, GOLD, .19)
        shop.panel(near+sign*1.35, -2, 2.7, 2.5, GOLD, .19)
        foot = at+(d*2 if at else 0)
        for k in range(2):
            glaze(base, *sorted((foot+sign*.12, foot+sign*2)), MEZZ+.72+k*FLOOR,
                  2.05, 1, (side, int(at), 80+k))
    # Tall piers line up with the pylons and frame the brass shopfront.
    e = 1.75-.45
    for j, (a, b) in enumerate(bays):
        c = (a+b)/2+WALL-1.75
        glaze(shop, c-(b-a)/2+.1, c+(b-a)/2-.1, .35, 5.35, 5, (side, j, 90), out=.06, rail=False)
        shop.panel(c, 3.35, b-a, .62, GOLD, .19)
        shop.panel(c, -2, b-a, 2.5, GOLD, .19)
        if m.detail:
            for k in range(6):
                shop.panel(c+(k/5-.5)*(b-a-.2), .1, .16, 5.7, GOLD, .22)
        base.box(c+e, -1.5, .95, .95, MEZZ-.6+1.5, STONE, -.475)
    for s in pylons:
        base.box(s+PYLON/2+d, -1.5, PYLON, 1.1, MEZZ-.6+1.5, STONE, -.55)
        if m.detail:
            base.panel(s+PYLON/2+d, 0, PYLON, .55, DEEP, .05)
    for z, h, out, tint in ((MEZZ-.1, .3, .12, PALE), (BELT-.5, .34, .22, DEEP),
                            (BELT-.16, .3, .36, PALE)):
        base.box(base.length/2, z, base.length, .5, h, tint, out-.25)


def east_wall(m):
    """Plain lot-line wall with estimated windows above the lower neighbours."""
    w = m.walls(ring(WALL))[1]
    south = WALL-Y
    for y in range(-28, 60, 4):
        for k in range(6):
            z = OVER+.95+k*FLOOR
            clear = 23.4 if y < -8 else OVER if y < 46 else 33
            if z < clear:
                continue
            tint = ROOM if occupied(9, y+40, k) else DARK
            w.panel(y-south, z, 2.1, 1.9, tint, .06)
            if m.detail:
                w.panel(y-south, z, .1, 1.9, FRAME, .12)
                w.panel(y-south, z-.16, 2.4, .16, PALE, .1)


def crown(m):
    inner, outer, lip = ring(WALL), ring(.12), ring(0)
    m.sides(inner, EAVE-.12, outer, EAVE+.3, CORNICE)
    m.sides(outer, EAVE+.3, lip, EAVE+.42, CORNICE)
    m.sides(lip, EAVE+.42, lip, EAVE+.85, CORNICE)
    hole = ring(1.1)
    m.cap(lip, EAVE+.85, PALE, [hole])
    m.sides(hole[::-1], EAVE, hole[::-1], EAVE+.85, DEEP)
    m.cap(hole, EAVE, ROOF)


def penthouse(m):
    top = 40.6
    plan = rectangle(0, 0, 17.8, 110)
    north = rectangle(0, 46.1, 16.6, 16.6)
    south = rectangle(0, -51.9, 16.6, 5)
    m.prism(plan, EAVE, top, STONE, cap=False)
    m.cap(plan, top, ROOF, [north, south])
    for well, floor in ((north, 37.2), (south, 38.2)):
        m.sides(well[::-1], floor, well[::-1], top, DEEP)
        m.cap(well, floor, "61666a")
        for w in m.walls(well):
            w.box(w.length/2, top, w.length+.55, .55, .32, PALE, .27)
    for w in m.walls(plan):
        w.box(w.length/2, top-.12, w.length+.1, .4, .42, PALE, -.12)
        if m.detail:
            w.panel(w.length/2, top-1.15, w.length, .16, DEEP, .05)
            n = round(w.length/5.5)
            for j in range(1, n):
                w.panel(j*w.length/n, EAVE, .22, top-EAVE-1.15, PALE, .05)
    # Open cooling plant: three fans to the east, louvred unit to the west.
    m.box(4, 45.7, 37.2, 6, 11.4, 2.5, STEEL, bottom=False)
    m.box(-4.7, 45.2, 37.2, 3.8, 10.6, 2.7, "cbc3a5", bottom=False)
    n = 14 if m.detail else 8
    for y in (42, 45.7, 49.4):
        m.column(4, y, 39.7, 1.55, .45, "b9c0c0", n, cap="394247")
        if m.detail:
            m.box(4, y, 40.16, 2.7, .26, .05, "b9c0c0", .6, bottom=False)
            m.box(4, y, 40.22, 2.7, .26, .05, "b9c0c0", 2.17, bottom=False)
            m.column(4, y, 40.28, .36, .12, "879092", 8)
    if m.detail:
        for j in range(7):
            m.box(-4.7, 40.7+j*1.5, 39.9, 3.9, .18, .16, "e3dcc3", bottom=False)
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.beam((sx*8.3, 46.1+sy*5.6, top+.1), (sx*5.4, 46.1+sy*8.3, top+.1), .19, PALE, 4)
    # Slatted screen across the south enclosure.
    for j in range(12 if m.detail else 6):
        step = 5/(12 if m.detail else 6)
        m.box(0, -54.4+(j+.5)*step, top-.05, 16.6, step*.42, .16, PALE, bottom=False)
    m.box(0, -51.9, top+.12, .4, 5, .2, PALE, bottom=False)
    # Dark hatch glazing, vents and communications equipment.
    for y in (-20, 18.5):
        m.box(1.7, y, top, 4.6, 3.1, .4, PALE, bottom=False)
        m.box(1.7, y, top+.4, 4, 2.5, .08, glass("35454b"), bottom=False)
    for x, y in ((-2.7, 32), (3.9, 14), (2, -15.5), (-2.8, -36)):
        m.box(x, y, top, 1.1, 1.1, .7, "d8d5cb", bottom=False)
    for x, y, r in ((-2.1, 28.5, 1.75), (2.1, 27.8, 1.25)):
        m.column(x, y, top, .16, .9, STEEL, 6)
        m.lathe(x, y, [(.12, top+.9), (r*.65, top+1.05), (r, top+1.45)], "e1e2dd", 14 if m.detail else 7)
        m.column(x, y, top+1.12, r*.62, .02, "d2d5d2", 14 if m.detail else 7)
    m.dome(-6, -47, top, .95, 1.6, "e6e5df", 12 if m.detail else 6, 4 if m.detail else 2)
    m.box(-4, 17.5, top, 1.1, 5, 1.1, "c9cdca", bottom=False)
    if m.detail:
        # Low pipe curbs cross the gravel and end near the antenna frames.
        for a, b in (((-4.6, -37), (-4.6, 13)), ((-4.6, 13), (4, 16.4)),
                     ((4, 16.4), (4.2, 31)), ((4.2, 31), (6.7, 37))):
            m.beam((*a, top+.13), (*b, top+.13), .14, DEEP, 4)
    for x, y in ((-3.5, -43.5), (5.7, -45), (-6, -34.5), (-1, 33.5)):
        for dx in (-.9, .9):
            m.beam((x+dx, y, top), (x+dx, y, 43.2), .05, STEEL, 4)
        m.beam((x-1.2, y, 42.1), (x+1.2, y, 42.1), .05, STEEL, 4)
        m.box(x, y, top, 2.5, 1.5, .28, "8b9192", bottom=False)
    face = m.walls(plan)[0]
    for s in (4.8, 13):
        face.panel(s, EAVE+.1, 4.6, 2.7, DARK, .08)
        if m.detail:
            for k in range(4):
                face.panel(s+(k/3-.5)*4.6, EAVE+.1, .1, 2.7, FRAME, .13)


def terrace(m):
    z = EAVE+.05
    m.box(0, -57.6, EAVE, 27.2, 5.1, .07, DECK, bottom=False)
    for sign in (-1, 1):
        m.box(sign*11.3, -46.1, EAVE, 4.6, 17.9, .07, DECK, bottom=False)
        m.box(sign*11.2, 6, EAVE, 1.1, 86, .05, "b9ad98", bottom=False)
    if not m.detail:
        return
    for x in (-6.2, .7, 7.6):
        m.column(x, -58, z, .05, 2.3, STEEL, 5, cap=False)
        m.column(x, -58, z+2, 1.35, .65, "e0b354", 8, .06)
        m.column(x, -58, z+.72, .55, .06, "77716a", 8)
    for sign in (-1, 1):
        for y in (-53, -49, -45):
            m.column(sign*11.4, y, z, .06, .72, STEEL, 5)
            m.column(sign*11.4, y, z+.72, .6, .06, "77716a", 8)
            for q in (-1, 1):
                m.box(sign*11.4, y+q*1.05, z, .5, .5, .5, "5f625e", bottom=False)
        for y in (-59.6, -41):
            m.box(sign*12.7, y, z, 1, 1.8, .65, "77716a", top="5f7c4c", bottom=False)


def entrance(m):
    """Glass canopies and three plain-coloured flags mark Ninth Street."""
    w = m.wall((-X+.45, 20), (-X+.45, -20))
    for s in (13.6, 20, 26.4):
        size = 6 if s == 20 else 4.6
        w.box(s, 4.7, size, 2.9, .16, GOLD, 1.45, top=glass("61797e"))
        m.light(*w.xy(s, 1.2), 4.4, 4.5, "ffc986")
        if m.detail:
            for k in range(1, 5):
                w.box(s+(k/5-.5)*size, 4.87, .08, 2.8, .07, GOLD, 1.45)
            for dx in (-.44, .44):
                m.beam(w.pt(s+dx*size, 4.86, 2.75), w.pt(s+dx*size, 6.35, .05), .05, GOLD, 4)
    if m.detail:
        for s, tint in ((16.8, "546783"), (20, "a8564e"), (23.2, "546783")):
            a, b = w.pt(s, 7.1, 0), w.pt(s, 9.7, 2.7)
            m.beam(a, b, .06, STEEL, 5)
            p, q = w.pt(s, 8.05, 1), w.pt(s, 9.6, 2.6)
            r, t = (*q[:2], q[2]-1.5), (*p[:2], p[2]-1.2)
            m.quad(p, q, r, t, tint)
            m.quad(t, r, q, p, tint)
    # Small dark awning on D Street.
    d = m.wall((-X+.45, -Y+.45), (X-.45, -Y+.45))
    d.box(8.2, 3.5, 3.4, 2.2, .5, "34383a", 1.1, top="414547")
    m.light(*d.xy(8.2, 1), 3.3, 3.5, "ffc986")


def build(m):
    # Recessed street level, projecting lower office floors and main wall.
    m.prism(ring(1.75), -3, MEZZ, "72675d", cap=False)
    m.prism(ring(.45), MEZZ-.6, BELT, STONE, PALE, bottom=True)
    m.prism(ring(WALL), BELT, EAVE, STONE, cap=False)
    # The lot-line side stays solid down to the pavement.
    m.box(X-1.1, 0, -3, 1.3, 2*Y-.9, MEZZ+2.4, STONE, top=False, bottom=False)
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*(X-1.35), y*(Y-1.35), -3, 1.8, 1.8, MEZZ+2.4, STONE, top=False, bottom=False)
    long, short = 2*(Y-WALL), 2*(X-WALL)
    street_front(m, 3, (2, 5, 2), ((0, 1), (long, -1)))
    street_front(m, 0, (2,), ((0, 1), (short, -1)))
    street_front(m, 2, (2,), ((0, 1), (short, -1)))
    east_wall(m)
    crown(m)
    penthouse(m)
    terrace(m)
    entrance(m)
