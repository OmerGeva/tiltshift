"""Brabourne Stadium, home of the Cricket Club of India, Churchgate, Mumbai."""
from math import atan2, cos, hypot, pi, sin

from art import clay, glass, lit, metal, pavers, seats, standing_seam, turf, warm


def smooth(points, steps):
    """Catmull-Rom through the hand-placed control points."""
    p = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(steps):
            t = i/steps
            out.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t
                                 + (3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    return out+[points[-1]]


def offset(path, r):
    """Shift a path to its right, toward the field."""
    out = []
    for i, (x, y) in enumerate(path):
        a, b = path[max(i-1, 0)], path[min(i+1, len(path)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        out.append((x+r*dy/n, y-r*dx/n))
    return out


# Centre lines of the two roofed stands. Both run with the field on the right.
SWEEP = smooth([(-82, -61), (-91, -34), (-95.5, -4), (-96, 25), (-91, 51), (-78, 73),
                (-57, 86), (-30, 92), (0, 94), (28, 94), (55, 92)], 4)
EAST = [(84, 76.7-127.6*i/16) for i in range(17)]
FRONT, BACK, EAVE = 12.5, -11.3, 10


def band(path):
    return [[round(x, 2), round(y, 2)] for x, y in offset(path, FRONT)[::-1]+offset(path, BACK)]


def simple(path):
    return path[::4]+([path[-1]] if (len(path)-1) % 4 else [])


OUTER = [[round(x, 2), round(y, 2)] for x, y in offset(simple(SWEEP), BACK-1.4)]
CLUB = [[-34.1, -73.6], [-34.1, -87.2], [-30.8, -87.2], [-30.8, -98.1], [-13.8, -98.1], [-13.8, -106.3],
        [9.6, -106.3], [9.6, -102.5], [34, -102.5], [34, -73.6]]
PLACE = dict(name="Brabourne Stadium", at=[72.824852, 18.932168], group="stadium",
             angle=-22.5, view=[-4, -4, 4, 17.7, 54, 214], detail=150,
             replace=[band(simple(SWEEP)), band(EAST[::8]), CLUB],
             lot=dict(ground=[*OUTER, [72, 108], [78, 96], [97, 79], [97, -53], [70, -55], [66.5, -66], [66, -79],
                              [59, -86], [36, -89], [35.5, -103.7], [10.5, -107.5], [-14.8, -107.5],
                              [-32.3, -99.3], [-35.3, -88.5], [-66, -83.5], [-70, -76], [-88, -74], [-94, -71]],
                      surface="plaza"))

WHITE = "e9ebe4"
TRIM = "f6f6f0"
SHADE = "b9beb7"
CREAM = "ddd6c4"
CONCRETE = pavers("a9aca6")
SEAT = seats("6f7f7c")
SEAT_LOW = seats("8b9692")
ROOF = standing_seam("b4b4ac")
DARK_ROOF = standing_seam("5f656a")
SOFFIT = metal("50565a")
STEEL = metal("d9dcd8")
GLASS = glass("3c4a52")
VOID = glass("353b3c")
POLE = metal("c9ced0")


def strip(m, a, az, b, bz, tint):
    """A ribbon between two offset paths, seen from above or from the field."""
    for i in range(len(a)-1):
        m.quad((*a[i], az), (*a[i+1], az), (*b[i+1], bz), (*b[i], bz), tint)


def stand(m, full, roof):
    path = full if m.detail else full[::2]
    at = {r: offset(path, r) for r in (FRONT, 5.2, 4, BACK, EAVE, 8.4, -8.6)}
    front, aisle, tier, back, eave = (at[r] for r in (FRONT, 5.2, 4, BACK, EAVE))
    strip(m, front, .05, front, 1.3, WHITE)
    strip(m, front, 1.3, aisle, 3.5, SEAT_LOW)
    strip(m, aisle, 3.5, tier, 3.5, CONCRETE)
    strip(m, tier, 3.5, tier, 4.6, WHITE)
    strip(m, tier, 4.6, back, 8.9, SEAT)
    # Street wall, then an open gap below the roof that lets daylight through.
    strip(m, back[::-1], 0, back[::-1], 8.9, CREAM)
    strip(m, back, 8.9, back, 9.7, TRIM)
    strip(m, back[::-1], 8.9, back[::-1], 9.7, TRIM)
    strip(m, eave, 13, back, 10.9, roof)
    strip(m, eave[::-1], 12.1, back[::-1], 10.7, SOFFIT)
    strip(m, eave, 12.1, eave, 13, TRIM)
    strip(m, back[::-1], 10.7, back[::-1], 10.9, TRIM)
    for i, flip in ((0, False), (-1, True)):
        ends = [[(*front[i], 0), (*front[i], 1.3), (*aisle[i], 3.5), (*tier[i], 4.6), (*back[i], 9.7), (*back[i], 0)],
                [(*eave[i], 12.1), (*eave[i], 13), (*back[i], 10.9), (*back[i], 10.7)]]
        for ring in ends:
            if flip:
                ring = ring[::-1]
            for p, q in zip(ring[1:], ring[2:]):
                m.tri(ring[0], q, p, WHITE)
    for i in range(0, len(path), 1 if m.detail else 2):
        x, y = at[8.4][i]
        m.column(x, y, 2.4, .2, 9.8, STEEL, 6 if m.detail else 3, cap=False)
        if m.detail:
            x, y = at[-8.6][i]
            m.column(x, y, 7.6, .17, 3.4, STEEL, 5, cap=False)
    # Street bays. The same few offices stay occupied at both scales.
    wall = offset(full, BACK)
    for i in range(len(wall)-1):
        w = m.wall(wall[i+1], wall[i])
        for f, (z, h) in enumerate(((.6, 2.5), (4.7, 1.9))):
            on = (i*7+f*4) % 15 < 2
            if m.detail or on:
                w.panel(w.length/2, z, w.length*.62, h, warm("a08a66") if on else GLASS, .1)
        if m.detail:
            w.box(0, 0, .5, .5, 8.9, WHITE, .12)
            w.box(w.length/2, 3.75, w.length, .7, .22, TRIM, .3)
    if m.detail:
        for i in range(3, len(path)-2, 5):
            # White entry hoods in the upper terrace.
            x, y = (path[i][0]+path[i+1][0])/2, (path[i][1]+path[i+1][1])/2
            a = atan2(path[i+1][1]-path[i][1], path[i+1][0]-path[i][0])
            m.box(x, y, 4.9, 3, 3.2, 2.7, WHITE, a)
            m.wall(path[i], path[i+1]).panel(hypot(path[i+1][0]-path[i][0], path[i+1][1]-path[i][1])/2,
                                            5.3, 2, 1.7, VOID, 1.7)
        for i in range(1, len(path)-1):
            # Pale stair aisles divide the terraces.
            dx, dy = path[i+1][0]-path[i-1][0], path[i+1][1]-path[i-1][1]
            n = 2*hypot(dx, dy)
            dx, dy = dx/n, dy/n
            for (p, z), (q, h) in (((front[i], 1.36), (aisle[i], 3.56)), ((tier[i], 4.66), (back[i], 8.96))):
                m.quad((p[0]-dx, p[1]-dy, z), (p[0]+dx, p[1]+dy, z), (q[0]+dx, q[1]+dy, h), (q[0]-dx, q[1]-dy, h), SHADE)
        for i in range(len(path)-1):
            w = m.wall(front[i], front[i+1])
            for z in (1.85, 2.4):
                m.wire(w.pt(0, z), w.pt(w.length, z), .05, STEEL)
            m.wire(w.pt(0, 1.3), w.pt(0, 2.4), .05, STEEL)
            # Structural ribs under and over the sheet roof.
            m.beam((*eave[i], 12.95), (*back[i], 10.95), .16, STEEL if roof is ROOF else SOFFIT, 3)
    for i in range(2, len(path)-1, 4) if m.detail else range(1, len(path)-1, 2):
        w = m.wall(eave[i], eave[i+1])
        w.box(.5, 11.7, .9, .35, .36, lit("fff0cf"), -.4)
        m.light(*w.xy(.5, 1), 6, 13, "ffe9c4")


def press_box(m):
    """White commentary gallery hung under the North Stand eave. Sign left blank."""
    w = m.wall((-20, 83.3), (25, 83.3))
    s = w.length/2
    w.box(s, 9.2, 45, 3.2, 2.9, WHITE, -.4)
    w.panel(s, 11.35, 26, .62, TRIM, 1.28)
    n = 15
    for i in range(n):
        t = w.length*(i+.5)/n
        on = i in (4, 9, 10)
        if m.detail or on:
            w.panel(t, 9.85, 2.35, 1.15, warm("b49a70") if on else GLASS, 1.26)
    if not m.detail:
        return
    w.box(s, 0, 15, 4, 4.4, WHITE, 1.2)
    for t in (-5, 0, 5):
        w.panel(s+t, .3, 3.6, 2.7, VOID, 3.26)
    for t in (1, 11, 22.5, 34, 44):
        w.box(t, .6, .32, .32, 8.6, STEEL, 1.1)


def rounded(x, y, w, d, r, n=4):
    out = []
    for cx, cy, a in ((w/2-r, d/2-r, 0), (r-w/2, d/2-r, pi/2), (r-w/2, r-d/2, pi), (w/2-r, r-d/2, 1.5*pi)):
        out += [(x+cx+r*cos(a+pi/2*i/n), y+cy+r*sin(a+pi/2*i/n)) for i in range(n+1)]
    return out


def flag(m, x, y, z, h, tint):
    m.column(x, y, z, .13, h, POLE, 5 if m.detail else 3, .07)
    a, b, c, d = (x, y, z+h-.2), (x+2.7, y+.5, z+h-.5), (x+2.7, y+.5, z+h-1.8), (x, y, z+h-1.9)
    m.quad(a, b, c, d, tint)
    m.quad(d, c, b, a, tint)


def balcony(m, x0, x1, y, z, depth):
    """Projecting white slab with a solid parapet, the long ship-deck lines."""
    w = x1-x0
    m.box((x0+x1)/2, y-depth/2, z-.32, w, depth, .32, TRIM)
    m.box((x0+x1)/2, y-.12, z, w, .24, .8, WHITE, bottom=False)
    if m.detail:
        m.wire((x0, y-.1, z+1.12), (x1, y-.1, z+1.12), .045, STEEL)


def facade(m, x0, x1, y, z, h, n, floor):
    """Recessed rooms behind a balcony. Matching occupied bays at both scales."""
    w = m.wall((x1, y), (x0, y))
    w.panel(w.length/2, z, w.length, h, GLASS, .04)
    for i in range(n):
        if (i*5+floor*7) % 11 < 2:
            w.panel(w.length*(i+.5)/n, z+.3, w.length/n*.62, h-.9, warm("c39a62"), .12)
        if m.detail:
            w.box(w.length*i/n, z, .42, .3, h, WHITE, .1)


def clubhouse(m):
    ground, terrace = 3.9, 4.35
    # Ground arcade and the terrace that bends around the end of the field.
    edge = [(-65, -66.5), (-50, -70.2), (-35, -72.6), (-18, -73.4), (0, -73.6),
            (18, -73.4), (35, -72.6), (50, -70.2), (65, -66.5)]
    rear = [(65, -82), (34, -86), (-34, -86), (-65, -82)]
    m.prism(edge[::-1]+rear[::-1], ground-.35, terrace, TRIM, CONCRETE, bottom=True)
    wall = [(x, y-4.6) for x, y in edge]
    for a, b, c, d in zip(edge, edge[1:], wall, wall[1:]):
        m.wall(d, c).panel(hypot(d[0]-c[0], d[1]-c[1])/2, 0, hypot(d[0]-c[0], d[1]-c[1]), ground, CREAM, 0)
        w = m.wall(b, a)
        w.box(w.length/2, terrace, w.length, .22, .7, WHITE, -.2)
        n = 4 if m.detail else 2
        for i in range(n):
            w.box(w.length*(i+.5)/n, 0, .42, .42, ground-.3, WHITE, -.8)
        if m.detail:
            m.wire(w.pt(0, terrace+1.05, -.2), w.pt(w.length, terrace+1.05, -.2), .05, STEEL)
            for i in range(4):
                m.wall(d, c).panel(w.length*(i+.5)/4, .2, 2.2, 2.5, VOID, .06)
    for x in (-52, -26, 0, 26, 52):
        m.light(x, -72, 2.6, 8, "ffd49a")
    for side in (-1, 1):
        a, b = sorted((side*34, side*64))
        m.box((a+b)/2, -80.5, 0, b-a, 4, 6.9, WHITE, top=CONCRETE)
    # Main block. Set back floors, then a taller bridge-like centre.
    m.box(0, -88, 0, 66, 14, 12.1, WHITE, top=CONCRETE, bottom=False)
    m.box(-2.1, -100, 0, 23.4, 12.6, 9.2, WHITE, top=CONCRETE, bottom=False)
    m.box(18.6, -98.5, 0, 17.8, 8, 9.2, SHADE, top=CONCRETE, bottom=False)
    for side in (-1, 1):
        x0, x1 = sorted((side*11.5, side*31.5))
        for f, z in enumerate((terrace, 8.25)):
            facade(m, x0, x1, -81, z, 3.4, 7, f+(side > 0)*3)
        balcony(m, x0, x1, -76.4, 8.25, 4.6)
        balcony(m, x0, x1, -76.9, 12.1, 4.1)
        # Stepped white seating on the roof deck.
        steps = 5 if m.detail else 1
        for i in range(steps):
            k = (i+1)/steps
            m.box((x0+x1)/2, -79-9.5*(i+.5)/steps, 12.1, 18.4, 9.5/steps, 2.2*k if m.detail else 1.3,
                  WHITE, bottom=False)
        if m.detail:
            for z in (terrace, 8.25):
                for x in (x0+2, (x0+x1)/2, x1-2):
                    m.column(x, -77, z, .2, 3.55, WHITE, 6, cap=False)
    m.box(0, -83.5, terrace, 23, 15.6, 12.1, WHITE, top=CONCRETE, bottom=False)
    front = m.wall((11.5, -75.7), (-11.5, -75.7))
    for f, z in enumerate((5.2, 8.9, 12.9)):
        for i in range(7):
            on = (i*5+f*4) % 11 < 2
            if m.detail or on:
                front.panel(23*(i+.5)/7, z, 2.75, 2.3, warm("c39a62") if on else GLASS, .08)
        if not m.detail:
            front.panel(11.5, z, 21.8, 2.3, GLASS, .04)
    balcony(m, -11.5, 11.5, -73.9, 12.1, 1.8)
    m.prism(rounded(0, -82.8, 26.5, 18.6, 2, 3), 16.45, 17, TRIM, CONCRETE, bottom=True)
    m.box(1, -87, 17, 12, 6, 1.7, WHITE, top=CONCRETE, bottom=False)
    if m.detail:
        # Blank clock panel over the central balcony.
        front.box(11.5, 12, 3, .3, 1.5, TRIM, 2)
        for x, y, w, d, h in ((-19, -92, 3, 2.4, 1.9), (22, -92, 4, 2.2, 1.6), (-6, -101, 4, 3, 1.5), (18, -98, 3, 3, 1.8)):
            m.box(x, y, 12.1 if y > -95 else 9.2, w, d, h, SHADE, bottom=False)
    # Round end towers with flat caps and flagstaffs.
    for x in (-32.6, 32.6):
        n = 20 if m.detail else 10
        m.column(x, -76.8, 0, 2.6, 16.1, WHITE, n, cap=False)
        m.column(x, -76.8, 16.1, 3.35, .45, TRIM, n)
        m.cap([(x+3.35*cos(-2*pi*i/n), -76.8+3.35*sin(-2*pi*i/n)) for i in range(n)], 16.1, SHADE)
        m.column(x, -76.8, 16.55, .8, 1.2, WHITE, 8 if m.detail else 5, .15)
        flag(m, x, -76.8, 17.6, 5.4, metal("e8e4d2"))
        if m.detail:
            w = m.wall((x+.7, -74.15), (x-.7, -74.15))
            for z in (5.6, 8.9, 12.6):
                w.panel(.7, z, 1.1, 1.5, GLASS, .1)
    flag(m, 0, -80, 17, 7, metal("d8a83c"))
    # South street front and the entrance canopy.
    rear = m.wall((-33, -95), (33, -95))
    for f, z in enumerate((1, 5, 9.4)):
        for i in range(14):
            on = (i*5+f*3) % 13 < 2
            if (m.detail or on) and not (5 <= i <= 12 and f < 2):
                rear.panel(66*(i+.5)/14, z, 2.6, 1.6, warm("b4935f") if on else GLASS, .06)
    wing = m.wall((-13.8, -106.3), (9.6, -106.3))
    for z in (1, 5.2):
        for i in range(6):
            on = (i+int(z)) % 6 == 2
            if m.detail or on:
                wing.panel(.6+22.2*(i+.5)/6, z, 2.5, 2, warm("b4935f") if on else GLASS, .06)
    if m.detail:
        # Plain windows on the flanks, the east wing and the low terrace rooms.
        for p, q, n in (((33, -95), (33, -82), 3), ((-33, -82), (-33, -95), 3)):
            for z in (1, 5, 9.4):
                m.wall(p, q).row(n, z, 1.6, 2.4, GLASS, .5, .06)
        for z in (1, 5.2):
            m.wall((9.7, -102.5), (27.5, -102.5)).row(5, z, 1.8, 2.2, GLASS, .5, .06)
        for x in (-49, 49):
            for z in (.9, 4.75):
                m.wall((x-15, -82.5), (x+15, -82.5)).row(8, z, 1.5, 2.1, GLASS, .5, .06)
        m.wall((7, -84), (-5, -84)).row(4, 17.3, 1, 2, GLASS, .4, .06)
        wing.box(11.7, 3.7, 25, 1.8, .4, TRIM, .5)


def side_pavilion(m, x):
    """Governor's and Patiala pavilions, each a floating canopy with soft corners."""
    y, a = -76.2, .16 if x > 0 else -.16
    n = 4 if m.detail else 2
    ring = [((px*cos(a)-py*sin(a))+x, (px*sin(a)+py*cos(a))+y) for px, py in rounded(0, 0, 16.5, 10, 3.6, n)]
    m.prism(ring, 8.3, 8.85, TRIM, CONCRETE, bottom=True)
    m.box(x, y-2.7, 4.35, 13, 4, 3.95, CREAM, a, top=False, bottom=False)
    w = m.wall((x+6.4*cos(a)-(-.6)*sin(a), y+6.4*sin(a)-.6), (x-6.4*cos(a), y-6.4*sin(a)-.6))
    for i in range(5):
        on = i == (1 if x > 0 else 3)
        if m.detail or on:
            w.panel(w.length*(i+.5)/5, 4.6, 1.7, 2.5, warm("c39a62") if on else GLASS, .12)
    for px in (-6, 0, 6) if m.detail else (-6, 6):
        m.column(x+px*cos(a)-3.4*sin(a), y+px*sin(a)+3.4*cos(a), 4.35, .28, 3.95, WHITE, 8 if m.detail else 4, cap=False)
    flag(m, x, y, 8.85, 5.6, metal("d8a83c"))


def floodlight(m, x, y):
    """Steel mast with a raked lamp rack aimed at the middle of the field."""
    top = 45
    m.column(x, y, 0, .85, top-7, POLE, 8 if m.detail else 4, .45, cap=False)
    n = hypot(x, y)
    ux, uy = -x/n, -y/n
    def rack(s, z, out=0):
        lean = .22*(top-z)
        return (x-uy*s-ux*(lean-out), y+ux*s-uy*(lean-out), z)
    # The rack faces the field. Its right-hand edge is negative s.
    m.quad(rack(4, top-8), rack(-4, top-8), rack(-4, top), rack(4, top), SOFFIT)
    m.quad(rack(-4, top-8), rack(4, top-8), rack(4, top), rack(-4, top), SOFFIT)
    rows, cols = (6, 7) if m.detail else (3, 1)
    for i in range(rows):
        z = top-8+8*(i+.22)/rows
        for j in range(cols):
            s, r = 4-8*(j+.5)/cols, (.4 if m.detail else 3.6)
            m.quad(rack(s+r, z, .25), rack(s-r, z, .25), rack(s-r, z+8/rows*.55, .25), rack(s+r, z+8/rows*.55, .25),
                   lit("fff6df"))


def field(m):
    ring = offset(SWEEP, FRONT)+[(66, 78)]+offset(EAST[::4], FRONT)+[(69.5, -58), (65, -66.5), (50, -70.2), (35, -72.6),
        (0, -73.6), (-35, -72.6), (-50, -70.2), (-65, -66.5)]
    m.cap(ring[::-1], .2, turf("5f9143"))
    m.box(-10, 4, .2, 28, 24, .07, turf("83a052"), bottom=False)
    for x in (-19, -13.4, -7.8, -2.2) if m.detail else (-13.4, -7.8):
        m.box(x, 4, .27, 3.05, 20.1, .07, clay("c2a674"), bottom=False)
    if m.detail:
        # Boundary rope and the wheeled sight screen.
        rope = [(-10+61*cos(2*pi*i/40), 4+68*sin(2*pi*i/40)) for i in range(40)]
        for a, b in zip(rope, rope[1:]+rope[:1]):
            m.wire((*a, .34), (*b, .34), .09, TRIM)
    m.box(12, -68.5, .8, 9, .35, 4.4, TRIM)


def scoreboard(m):
    """Dark blank board on a white plinth in the northeast gap."""
    a = -.62
    m.box(68, 87, 0, 9.5, 3.4, 3, WHITE, a, top=CONCRETE, bottom=False)
    m.box(68, 87, 3.9, 11, 1.1, 5.6, SOFFIT, a, top=TRIM)
    for s in (-4, 4):
        m.box(68+s*cos(a), 87+s*sin(a), 3, .5, .7, .9, WHITE, a, top=False, bottom=False)


def build(m):
    field(m)
    stand(m, SWEEP, ROOF)
    stand(m, EAST, DARK_ROOF)
    press_box(m)
    clubhouse(m)
    for x in (-51, 51):
        side_pavilion(m, x)
    scoreboard(m)
    for x, y in ((57, -84.3), (-90, -69), (-90, 88), (68, 102)):
        floodlight(m, x, y)
