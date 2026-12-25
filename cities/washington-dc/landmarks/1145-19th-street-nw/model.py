"""1145 19th Street NW, a 1950s medical office block with a 2020 glass front."""
from math import hypot
from art import edges, glass, warm, window

PLACE = dict(name="1145 19th Street NW", at=[-77.0429631, 38.9050517], angle=0,
             group="building", detail=56,
             replace=[[0, 0, 5, 5]],
             view=[-14, 1, 13, 19, 52, 78])

# The surveyed roof outline, counterclockwise from the southwest corner.
PLAN = [(-28.36, -13.98), (30.98, -13.98), (30.98, 11.26), (1.38, 11.26),
        (1.38, 16.37), (-25.3, 16.37), (-25.3, 15.56), (-28.36, 15.56)]
ROOF, RIM = 28.02, 28.7
UPPER, FLOORS = 7.55, 6            # curtain wall above two street storeys
STOREY = (27.6-UPPER)/FLOORS

silver, pale = "b9bfc1", "c6c5be"
bronze, rail = "4b4541", "949da1"
white, shade = "d0d3d0", "b4b8b7"
plant = "bcc1bf"
VISION = [glass(c) for c in ("4f86b0", "47799f", "5a91b8")]
LOWER = [glass(c) for c in ("6f9fbd", "658fa9", "7aa8c2")]
SHOP = glass("49616c")
REAR = glass("4c6977")


def inset(ring, d):
    """Move each side of the outline inward by a constant distance."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(c-x, e-y)
        ux, uy, vx, vy = (x-a)/p, (y-b)/p, (c-x)/q, (e-y)/q
        k = d/(1+ux*vx+uy*vy)
        out.append((x-k*(uy+vy), y+k*(ux+vx)))
    return out


def rim(m, ring, z, top, width, side, cap):
    """Coping and the inner face of a parapet around a flat roof."""
    inner = inset(ring, width)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), cap)
        m.quad((*d, z), (*c, z), (*c, top), (*d, top), side)
    m.cap(inner, z, white)


def occupied(floor, bay, seed):
    return (floor*37+bay*23+floor*bay*11+seed) % 29 < 6


def street_front(m, w):
    """Five framed bays. The outer pair has five lights, the others four."""
    end, pier, lights = .72, .54, (5, 4, 4, 4, 5)
    unit = (w.length-2*end-4*pier)/sum(lights)
    runs, s = [], end
    for n in lights:
        runs.append((s, n))
        s += n*unit+pier

    for f in range(FLOORS):
        z = UPPER+f*STOREY
        split = z+STOREY*.43
        for b, (s, n) in enumerate(runs):
            mid, wide = s+n*unit/2, n*unit
            w.panel(mid, z, wide, STOREY*.43, LOWER[(f+2*b) % 3], .06)
            w.panel(mid, split, wide, STOREY*.57, VISION[(2*f+b) % 3], .06)
            for i in range(n):
                if occupied(f, 5*b+i, 3):
                    w.panel(s+unit*(i+.5), split+.1, unit-.12, STOREY*.57-.24,
                            (window if (f+i) % 3 == 0 else warm)("587f9b"), .09)
            if m.detail:
                w.panel(mid, split-.035, wide, .07, silver, .13)
                for i in range(1, n):
                    w.panel(s+i*unit, z, .075, STOREY, silver, .12)
        w.panel(w.length/2, z-.09, w.length, .18, silver, .17)

    # Full-height frame. These profiles stay in the overview.
    height = RIM-UPPER
    for s, n in runs[1:]:
        w.box(s-pier/2, UPPER, pier*.72, .46, height, silver, .23)
    for s in (end/2, w.length-end/2):
        w.box(s, 0, end, .5, RIM, silver, .25)
    w.box(w.length/2, UPPER-.42, w.length-2*end, .52, .42, silver, .26)
    w.box(w.length/2, 27.6, w.length-2*end, .42, RIM-27.6, silver, .21)

    # Street level: a ribbon of glass above shops, lobby and garage.
    w.panel(w.length/2, 4.25, w.length-2*end, UPPER-4.67, SHOP, .06)
    for b, (s, n) in enumerate(runs):
        wide = n*unit+(pier if 0 < b < 4 else pier/2)
        mid = s+n*unit/2+(pier/4 if b == 0 else -pier/4 if b == 4 else 0)
        if b in (0, 1, 3):
            w.box(mid, 3.45, wide, .34, .8, bronze, .17)
            w.panel(mid, .12, wide-.3, 3.33, SHOP, .06)
            for i in range(n):
                if (i+b) % 3 == 1:
                    w.panel(s+unit*(i+.5), .75, unit-.14, 2.45, warm("7b8b8b"), .09)
            if m.detail:
                w.box(mid, 0, wide, .24, .2, bronze, .12)
                for i in range(n+1):
                    w.panel(s+i*unit, .2, .09, 3.25, bronze, .12)
        elif b == 4:
            w.box(mid, 3.05, wide, .3, 1.2, "8d9191", .15)
            w.panel(mid, 0, wide, 3.05, "777c7d", .05)
            if m.detail:
                for i in range(1, 8):
                    w.panel(mid, i*.38, wide, .05, "5d6263", .08)
        if m.detail:
            for i in range(1, n):
                if b != 2 and i % 2 == 0:
                    w.panel(s+i*unit, 4.25, .08, UPPER-4.67, bronze, .11)
    for b in (0, 3):
        w.box(end+.16 if b == 0 else runs[3][0]+runs[3][1]*unit+pier/2,
              0, .34, .34, 3.45, bronze, .18)

    # A pale portal stands clear of the shopfronts around the glazed lobby.
    s = runs[2][0]+2*unit
    wide = 4*unit+.62
    for side in (-1, 1):
        w.box(s+side*(wide/2-.24), 0, .48, .9, 6.05, pale, .45)
    w.box(s, 5.62, wide-.96, .9, .43, pale, .45)
    w.panel(s, .08, wide-.96, 5.54, SHOP, .1)
    w.panel(s, .5, wide-1.9, 2.35, warm("a7a08d"), .14)
    w.box(s, 4.15, wide-1.35, 1.25, .13, glass("9fc0c3"), .75)
    if m.detail:
        for i in range(-2, 3):
            w.panel(s+i*.92, .1, .07, 3.1, rail, .18)
        w.panel(s, 3.2, wide-.96, .1, rail, .18)
    m.light(*w.xy(s, 1.6), 3.5, 4.2, "ffd49a")


def back(m, w, seed, bay=2.45, ground=True):
    """Long replacement windows in the plain rear walls."""
    count = max(1, round((w.length-1)/bay))
    step = (w.length-1)/count
    for f in range(8):
        if f == 0 and not ground:
            continue
        z = 4.75+(f-1)*3.36 if f else 1.1
        if f:
            w.panel(w.length/2, z, w.length-1, 1.78, REAR, .05)
        for i in range(count):
            if f and occupied(f, i, seed):
                w.panel(.5+step*(i+.5), z+.12, step-.16, 1.54, warm("5b7078"), .08)
        if m.detail and f:
            w.panel(w.length/2, z-.13, w.length-.8, .13, shade, .1)
            for i in range(count+1):
                w.panel(.5+i*step, z, .1, 1.78, rail, .1)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .3, "737c7e", 14 if m.detail else 8, cap="3d474b")
    if m.detail:
        for a, b in ((r*.82, .16), (.16, r*.82)):
            m.box(x, y, z+.32, 2*a, 2*b, .06, "c9cdca", bottom=False)


def cooling(m, x, y, w, d, h, fans):
    """Packaged tower on a raised steel frame."""
    z = ROOF+1
    m.box(x, y, z, w, d, h, "a5adad", top="8c9596")
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(x+sx*(w/2-.15), y+sy*(d/2-.15), ROOF, .2, .2, 1, "687276", top=False, bottom=False)
    for u, v, r in fans:
        fan(m, x+u, y+v, z+h, r)
    if m.detail:
        for i in range(1, 4):
            for sy in (-1, 1):
                m.box(x, y+sy*d/2, z+h*i/4, w, .06, .1, "727c7f")


def rooftop(m):
    # Tall lift housing, a lower stair and a broad plant room with an open well.
    m.box(-9.5, 2.5, ROOF, 11, 6.5, 6, pale, top=plant, bottom=False)
    m.box(-6.4, 8, ROOF, 5, 4.5, 4, pale, top=plant, bottom=False)
    x0, x1, y0, y1, top = -3.9, 17.5, -.7, 11.05, ROOF+4.6
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    well = [(.5, .8), (13.2, .8), (13.2, 8.8), (.5, 8.8)]
    m.sides(ring, ROOF, ring, top, pale)
    m.cap(ring, top, plant, holes=[well[::-1]])
    m.sides(well[::-1], top-1.8, well[::-1], top, shade)
    m.cap(well, top-1.8, "7d8586")
    m.box(8, 4.8, top-1.8, 5.2, 4.2, 1.7, "c2c9c7")
    m.box(3.7, 4.8, top-1.8, 3.4, 2.8, 1.35, "a9b6ba")
    if m.detail:
        # Open grating west and north of the well, and equipment seams.
        for i in range(9):
            m.box(-3.5+i*.43, 5.1, top, .17, 10.6, .07, "9aa1a1", bottom=False)
        for i in range(4):
            m.box(6.2+i*1.2, 4.8, top-.1, .07, 4.2, .05, "8d9796", bottom=False)
        m.box(-6.4, 5.95, ROOF+4, 3.6, .3, .7, "737d80")
        m.box(17.55, 2.5, ROOF, .06, 1.1, 2.1, "8a9293")
        # Drain and conduit runs across the white membrane.
        m.box(25.7, 5.2, ROOF, .2, 4.6, .35, shade)
        m.box(21.7, 3, ROOF, 8, .2, .35, shade)
        m.box(21.5, -3.4, ROOF, .25, 6.2, .5, shade)
        for x in (-12.5, -10.8, -9.2):
            m.column(x, -2.4, ROOF, .28, .9, "a5adad", 8)
        for y in (-4.2, -5):
            m.beam((4.9, y, ROOF+.6), (12.2, y, ROOF+.6), .1, "8b9597", 4)
    cooling(m, 2, -5, 5.6, 6.6, 2.3, [(0, 1.6, 1.3), (0, -1.6, 1.3)])
    cooling(m, 14, -6.6, 4.4, 2.6, 2, [(-1.05, 0, .82), (1.05, 0, .82)])
    m.box(-15.2, 11.6, ROOF, 2.4, 1.4, 1.2, "a9b1b0", top="69757a")
    m.box(-17.3, -6.3, ROOF, 2.4, 1.1, 1.1, "c5c9c5")


def build(m):
    m.sides(PLAN, -1.2, PLAN, RIM, pale)
    rim(m, PLAN, ROOF, RIM, .32, shade, white)
    sides = m.walls(PLAN)
    street_front(m, sides[7])
    back(m, sides[1], 8)
    back(m, sides[2], 14)
    back(m, sides[3], 21, bay=2)
    # Alley service doors.
    for s, wide in ((4.5, 4.6), (12.5, 2.2)):
        sides[1].panel(s, 0, wide, 3.1, "7b8385", .06)
        if m.detail:
            for i in range(1, 7):
                sides[1].panel(s, i*.44, wide, .05, "626b6e", .09)
    rooftop(m)
