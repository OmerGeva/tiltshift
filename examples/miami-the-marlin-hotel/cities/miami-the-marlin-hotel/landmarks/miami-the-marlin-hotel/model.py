"""The Marlin Hotel, 1200 Collins Avenue, Miami Beach. Front faces local -Y."""
from math import cos, sin, pi, hypot
from art import glass, metal, pavers, warm, window


def side(y):
    """The 12th Street wall is slightly out of square with the rest."""
    return -6.7 + (y+20.7)*.95/41.3


def arc(cx, cy, r, start, n=6):
    return [(cx+r*cos(start+pi/2*i/n), cy+r*sin(start+pi/2*i/n)) for i in range(n+1)]


FRONT, BACK, NORTH = -20.7, 20.6, 6.45
R = 2.05
SE = arc(side(-18.7)+R, FRONT+R, R, pi)
NE = arc(NORTH-R, FRONT+R, R, -pi/2)
NW = arc(NORTH-R, BACK-R, R, 0)
SW = arc(side(18.6)+R, BACK-R, R, pi/2)
OUTLINE = SE+NE+NW+SW

PLACE = dict(name="The Marlin Hotel", at=[-80.13149421, 25.78300472], angle=81.82,
             group="attraction", view=[0, -3, 6.5, 19.95, 58, -52], detail=42,
             replace=[[(-6.7, -20.7), (6.45, -20.7), (6.45, 20.6), (-5.75, 20.6)]],
             lot=dict(ground=[(-7.95, -23), (8, -23), (7.3, 20.62), (-6.4, 20.62)], surface="plaza"))

CREAM = "f3e8c4"
GOLD = "edc173"
BLUE = "9fbdd0"
SKY = "bcd5df"
PINK = "d9b3cc"
MINT = "cfdcbc"
TRIM = "c97f7e"
WHITE = "f5f3e9"
ROOF = "e6e5de"
STONE = "ddd2ba"
AWNING = "86b0cc"
RUST = "8a6a58"
UNIT = "b9bdbc"
PANE = glass("4c626d")
DARK = metal("484b4d")


def offset(path, d):
    """Move an open path to its right, which is outside the building."""
    out = []
    for i, (x, y) in enumerate(path):
        a, b = path[max(i-1, 0)], path[min(i+1, len(path)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        out.append((x+dy/n*d, y-dx/n*d))
    return out


def length(path):
    return sum(hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:]))


def at(path, s):
    for i, (a, b) in enumerate(zip(path, path[1:])):
        d = hypot(b[0]-a[0], b[1]-a[1])
        if s <= d or i == len(path)-2:
            t = s/d
            return a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
        s -= d


def band(m, path, z, top, out, tint):
    ring = offset(path, out)
    for a, b in zip(ring, ring[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def brow(m, path, top, depth, thick=.23):
    """A projecting ledge with rounded ends."""
    n = length(path)
    steps = [(0, .08), (.14, .58), (.38, .88), (.75, 1)] if m.detail else [(0, .3), (.5, 1)]
    # Keep every wall vertex between the two tapered ends.
    s, middle = 0, []
    for a, b in zip(path, path[1:]):
        s += hypot(b[0]-a[0], b[1]-a[1])
        if .8 < s < n-.8:
            middle.append(b)
    line = [at(path, d) for d, _ in steps]+middle+[at(path, n-d) for d, _ in steps[::-1]]
    far = offset(line, depth)
    grow = [k for _, k in steps]+[1]*len(middle)+[k for _, k in steps[::-1]]
    edge = [(a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k) for a, b, k in zip(line, far, grow)]
    low = top-thick
    for a, b, c, d in zip(line, line[1:], edge[1:], edge):
        m.quad((*d, top), (*c, top), (*b, top), (*a, top), BLUE)
        m.quad((*a, low), (*b, low), (*c, low), (*d, low), SKY)
        m.quad((*d, low), (*c, low), (*c, top), (*d, top), BLUE)


def leaf(m, path, s, w, z, h, seed):
    """One casement. The same rooms are occupied at both detail levels."""
    a, b = at(path, s-w/2), at(path, s+w/2)
    wall = m.wall(a, b)
    mid = wall.length/2
    room = (seed*37+seed//3*11) % 17
    tint = warm("f0c98e") if room in (2, 9) else window("8f7a5d") if room == 5 else PANE
    if m.detail:
        wall.panel(mid, z, w, h, WHITE, .07)
    wall.panel(mid, z+.07, w-.14, h-.14, tint, .1)
    if m.detail:
        wall.panel(mid, z+.07, .045, h-.14, WHITE, .125)
        for i in (1, 2, 3):
            wall.panel(mid, z+h*i/4-.02, w-.14, .04, WHITE, .125)


def shell(m):
    ring = OUTLINE if m.detail else [p for c in (SE, NE, NW, SW) for p in c[::2]]
    m.prism(ring, 0, 12.9, CREAM, cap=False)
    loop = ring+ring[:1]
    n = len(ring)
    inner = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % n]
        dx, dy = b[0]-a[0], b[1]-a[1]
        d = hypot(dx, dy)
        inner.append((x-dy/d*.3, y+dx/d*.3))
    m.cap(inner, 11.78, ROOF)
    for a, b, c, d in zip(loop, loop[1:], inner[1:]+inner[:1], inner):
        m.quad((*a, 12.9), (*b, 12.9), (*c, 12.9), (*d, 12.9), TRIM)
        m.quad((*c, 11.78), (*d, 11.78), (*d, 12.9), (*c, 12.9), WHITE)


def ledges_and_rooms(m):
    pick = (lambda c: c) if m.detail else (lambda c: c[::2])
    # Wall runs, heights of the ledges, ledge depth, window span and count.
    runs = [
        ([(side(-15.9), -15.9)]+pick(SE)+[(-2.98, FRONT)], (4.25, 7.45, 10.6), .72, 1.35, .85, 5),
        ([(2.98, FRONT)]+pick(NE)+[(NORTH, -17)], (4.25, 7.45, 10.6), .72, .85, .55, 5),
        ([(NORTH, 17.2)]+pick(NW)+[(4.3, BACK)], (4.35, 7.15, 10.15), .5, .4, .3, 4),
        ([(-3.9, BACK)]+pick(SW)+[(side(17.2), 17.2)], (4.35, 7.15, 10.15), .5, .3, .4, 4),
    ]
    for k, (path, tops, depth, start, end, count) in enumerate(runs):
        n = length(path)
        for f, top in enumerate(tops):
            brow(m, path, top, depth)
            if f == 0:
                # A casement pair on the straight side wall below the ledge.
                for j in (0, 1):
                    d = .65+j*.92
                    leaf(m, path, d if k in (0, 2) else n-d, .9, 2.0, 1.75, 100*k+3)
                continue
            z = top-.23-1.62
            band(m, path, z, top-.23, .025, GOLD)
            w = (n-start-end)/count
            for i in range(count):
                leaf(m, path, start+w*(i+.5), w-.05, z, 1.6, 100*k+11*f+i)
        if k < 2:
            band(m, path, 12.12, 12.56, .03, BLUE)

    middles = [([(side(14.8), 14.8), (side(-12.6), -12.6)], .55),
               ([(NORTH, -12.4), (NORTH, 11.5)], .5)]
    for k, (path, depth) in enumerate(middles):
        n = length(path)
        for f, top in enumerate((4.4, 7.45, 10.55)):
            brow(m, path, top, depth)
            z = top-.23-(1.62 if f else 2.1)
            h = 1.6 if f else 1.75
            if f:
                band(m, path, z, top-.23, .025, GOLD)
            for i in range(8):
                if not k and not f and i == 6:
                    continue  # the small side entrance
                s = n*(i+.5)/8
                for j in (-1, 1):
                    leaf(m, path, s+j*.46, .9, z, h, 311+k*97+f*29+i*5)

    back = m.wall((NORTH-R, BACK), (side(18.6)+R, BACK))
    for z in (2.2, 5.4, 8.5):
        back.panel(3.0, z, .85, 1.5, PANE, .06)
    back.panel(3.0, 0, 1.2, 2.05, DARK, .06)


def crown(m):
    def fin(x, w, face, top, tint, z=4.05):
        m.box(x, (face-19.8)/2, z, w, -19.8-face, top-z, tint, top=TRIM if w > .4 else tint, bottom=False)

    fin(0, 4.6, -20.83, 13.5, GOLD)
    for s in (-1, 1):
        fin(s*2.62, .72, -20.96, 13.38, BLUE)
        fin(s*2.12, .3, -21.08, 13.67, SKY)
        fin(s*.77, .28, -21.08, 13.98, SKY)
        fin(s*.56, .16, -21.16, 14.32, PINK)
    fin(0, .98, -20.94, 14.58, BLUE)

    front = m.wall((-3, -20.83), (3, -20.83))
    for j, x in enumerate((-1.44, 0, 1.44)):
        out = .16 if not x else .05
        w = .88 if not x else .98
        for f, z in enumerate((5.6, 8.72)):
            tint = warm("f0c98e") if (j, f) == (2, 0) else PANE
            if m.detail:
                front.panel(3+x, z, w, 1.6, WHITE, out)
            front.panel(3+x, z+.06, w-.1, 1.48, tint, out+.03)
            if m.detail:
                front.panel(3+x, z+.06, .04, 1.48, WHITE, out+.055)
                for i in (1, 2, 3):
                    front.panel(3+x, z+i*.4, w-.1, .04, WHITE, out+.055)
        # Plain fields where the hotel has cast ornament.
        front.panel(3+x, 7.42, .58, 1.02, MINT, out)
        front.panel(3+x, 10.68, .58, 3.3 if not x else 2.5, MINT, out)

    # Blank sign panel in its frame over the entrance.
    m.box(0, -21.3, 4.3, 3.5, .16, .82, WHITE)
    if m.detail:
        front.panel(3, 4.38, 3.34, .66, BLUE, .58)
        for x in (-1.3, 1.3):
            m.box(x, -21.15, 4.5, .08, .3, .08, DARK)

    # Mast and an unmarked flag, streaming seaward as surveyed.
    m.column(0, -20.5, 14.58, .42, .22, SKY, 8, upper=.1)
    m.column(0, -20.5, 14.75, .055, 2.65, WHITE, 6 if m.detail else 4)
    m.box(0, -20.5, 17.4, .16, .16, .16, GOLD)
    a, b = (0, -20.56), (-.42, -21.45)
    for p, q in ((a, b), (b, a)):
        m.quad((*p, 16.45), (*q, 16.45), (*q, 17.15), (*p, 17.15), "d98f86")


def street(m):
    """Private terrace and entrances only. The live map supplies the pavement."""
    front = m.wall((-4.65, FRONT), (4.4, FRONT))
    mid = 4.65
    front.panel(mid, 0, 2.9, 3.6, STONE, .08)
    front.panel(mid, .12, 1.7, 2.45, warm("d8b586"), .12)
    front.panel(mid, 2.72, 1.7, .6, PANE, .12)
    for s in (-1, 1):
        front.panel(mid+s*2.85, .75, 2.4, 2.45, PANE, .08)
        m.box(s*1.25, -20.85, 0, .42, .34, 3.6, STONE, bottom=False)
        if m.detail:
            for i in range(4):
                front.panel(mid+s*2.85-1.17+i*.78, .75, .07, 2.45, WHITE, .11)
            front.panel(mid+s*2.85, 2.35, 2.4, .07, WHITE, .11)
            m.box(s*.43, -20.85, 1.0, .05, .06, .6, metal("c4b999"))
    if m.detail:
        front.panel(mid, .12, .07, 2.45, WHITE, .15)
        for s in (-1, 1):
            front.panel(mid+s*.83, .12, .07, 2.45, WHITE, .15)

    # Broad blue awning, about 2 m deep, with a short valance.
    w, e, y0, y1 = -7.25, 7.75, -20.72, -22.6
    m.quad((w, y1, 3.45), (e, y1, 3.45), (e, y0, 3.8), (w, y0, 3.8), AWNING)
    m.quad((w, y0, 3.75), (e, y0, 3.75), (e, y1, 3.4), (w, y1, 3.4), AWNING)
    m.box(0+(w+e)/2, y1, 3.18, e-w, .05, .3, AWNING)
    for x in (w, e):
        m.box(x, (y0+y1)/2, 3.2, .05, y0-y1, .26, AWNING)
    if m.detail:
        for x in (-7.15, -3.7, -1.35, 1.35, 4.2, 7.65):
            m.box(x, y1+.08, .08, .07, .07, 3.2, DARK)
        for x0, x1 in ((-7.15, -1.35), (1.35, 7.65)):
            for z in (.5, .98):
                m.box((x0+x1)/2, y1+.08, z, x1-x0, .045, .045, DARK)
            for i in range(1, 12):
                m.box(x0+(x1-x0)*i/12, y1+.08, .08, .03, .03, .92, DARK, top=False, bottom=False)
            for i in range(2):
                x = x0+(x1-x0)*(i+.5)/2
                m.column(x, -21.75, .74, .38, .05, WHITE, 8)
                m.column(x, -21.75, .08, .04, .66, DARK, 5)
                for s in (-1, 1):
                    m.box(x+s*.68, -21.75, .08, .4, .42, .42, BLUE)
                    m.box(x+s*.87, -21.75, .5, .05, .42, .42, BLUE)
    m.box((w+e)/2, -21.7, .03, e-w, 1.95, .05, pavers("cbb9a4"), bottom=False)

    # Side entrance on 12th Street.
    y = -7.1
    wall = m.wall((side(-6), -6), (side(-8.2), -8.2))
    wall.panel(1.1, 0, 1.25, 2.4, DARK, .06)
    m.box(side(y)-.45, y, 2.72, .9, 1.75, .16, AWNING)
    m.light(0, -21.8, 2.9, 4.5, "ffc98a")
    m.light(-5, -21.8, 2.9, 3.5, "ffc98a")
    m.light(5, -21.8, 2.9, 3.5, "ffc98a")


def rooftop(m):
    top = 11.78
    # Rear lift and stair house rises flush with the alley wall.
    # Below the parapet the main wall already owns the rear face.
    house = [(-2.3, 15.8), (5, 15.8), (5, 20.51), (4.4, 20.6), (-2.3, 20.6)]
    for i, (a, b) in enumerate(zip(house, house[1:]+house[:1])):
        z = 12.9 if i in (2, 3) else top
        m.quad((*a, z), (*b, z), (*b, 14.48), (*a, 14.48), CREAM)
    m.cap(house, 14.48, ROOF)
    m.box(1.93, -10.8, top, 2.85, 4, 15-top, CREAM, top=ROOF, bottom=False)
    m.box((side(10.7)+NORTH)/2, 10.7, top, NORTH-side(10.7)-.6, .34, 1.17, WHITE, bottom=False)

    def cooler(x, y, h):
        m.box(x, y, top+.1, .84, .84, h, UNIT, top="d0d3d0", bottom=False)
        if m.detail:
            m.cap([(x+.32*cos(i*pi/4), y+.32*sin(i*pi/4)) for i in range(8)], top+.13+h, "555c5e")

    for i in range(10):
        cooler(5.55, -6.6+i*1.72, 1.02 if i % 3 else 1.35)
    for i in range(7):
        cooler(4.4, -4.1+i*1.72, 1.0)
    for i in range(4):
        for j in range(4):
            cooler(-4.75+i*1.04, -9.8+j*1.5, .98)
    for y in (-13.8, -12.0):
        m.box(-2.85, y, top, 6.1, .16, .2, RUST, bottom=False)
    for x in (3.9, .95, -2.2):
        m.box(x, -17.2, top, .16, 5.7, .2, RUST, bottom=False)
    if m.detail:
        for x, y in ((3.4, 9), (1.2, -4.6), (-1.5, 12.2), (4.9, 14.2)):
            m.column(x, y, top, .22, .5, DARK, 7)
        m.box(1.93, -8.77, top, .95, .06, 2.05, DARK, bottom=False)


def build(m):
    shell(m)
    ledges_and_rooms(m)
    crown(m)
    street(m)
    rooftop(m)
