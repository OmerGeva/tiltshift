"""Thompson Library, Ohio State University.

Local +x is the 1913 front on the Oval, -x the 2009 curved reading room.
Heights are metres above grade beside the stack tower.
"""
from math import cos, pi, sin
from art import (ashlar, brass, clay, glass, lit, metal, pavers, rectangle,
                 standing_seam, warm)
from details import hip

PLACE = dict(name="Thompson Library", at=[-83.01487578, 39.99924379], angle=8.5,
             group="attraction", view=[-2, 0, 15, 18.45, 56, -58], detail=60,
             anchor=[-3.7, .5, 45.5], replace=[])

STONE = ashlar("ddd2b8")
TOWER = ashlar("e3d6b6")
NEW = ashlar("d6cfbf")
TRIM = "eee5cf"
COPPER = standing_seam("6d9a90")
BRONZE = metal("5c4a40")
DECK = "bdb6a7"
TILE = clay("a9604a")
FRAME = metal("8f9b9d")
WHITE = metal("d5d9d7")
DARK = glass("37505f")
ROOM = warm("4c6472")
MID = .5                       # shared centre line of tower, wing and front


def occupied(*key):
    n = 17
    for k in key:
        n = (n*37+int(k)*53+11) % 211
    return n % 5 == 0


def opening(m, w, s, z, width, h, key, cols=3, rows=3, out=.07):
    """One dark or occupied sash. The same rooms stay lit in the overview."""
    w.panel(s, z, width, h, ROOM if occupied(*key) else DARK, out)
    if not m.detail:
        return
    w.box(s, z-.16, width+.4, .22, .16, TRIM, out)
    for i in range(1, cols):
        w.panel(s+width*(i/cols-.5), z, .075, h, FRAME, out+.05)
    for i in range(1, rows):
        w.panel(s, z+h*i/rows, width, .075, FRAME, out+.06)


def old_bays(m, w, spots, key):
    """Three rows used around the restored 1913 block."""
    for i, s in enumerate(spots):
        opening(m, w, s, 3.35, 1.55, 2.55, (key, i, 1), 3, 3)
        opening(m, w, s, 8.7, 1.7, 3.7, (key, i, 2), 3, 5)
        opening(m, w, s, 13.7, 1.7, 2.4, (key, i, 3), 3, 3)
        if m.detail:
            w.box(s, 12.72, 1.45, .12, .5, TRIM, .03)


def band(m, ring, z, h, paint):
    m.prism(ring, z, z+h, paint, bottom=True)


def historic(m):
    x0, x1, y0, y1 = -17, 43.25, -31, 33
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0, y0+6.3), (x1-6.7, y0+6.3), (x1-6.7, y1-6.5), (x0, y1-6.5)]
    m.prism(ring, -3, 18.35, STONE, cap=False)
    m.sides(ring, 18.35, inner, 21.7, COPPER)
    m.cap(inner, 21.7, DECK)
    grow = lambda e: [(x0, y0-e), (x1+e, y0-e), (x1+e, y1+e), (x0, y1+e)]
    band(m, grow(.22), 7.35, .42, TRIM)
    band(m, grow(.32), 16.65, .3, TRIM)
    band(m, grow(.72), 17.65, .7, TRIM)
    for (a, b), (c, d) in zip(ring[1:3], inner[1:3]):
        m.beam((a, b, 18.4), (c, d, 21.75), .16, metal("88aca2"), 4)
    # Dark metal cresting at the upper edge of the sloping copper roof.
    m.box(x1-6.7, (y0+y1)/2-.1, 21.6, .35, y1-y0-12.8, .5, BRONZE)
    for y in (inner[0][1], inner[2][1]):
        m.box((x0+x1-6.7)/2, y, 21.6, x1-6.7-x0, .35, .5, BRONZE)

    south, east, north, _ = m.walls(ring)
    old_bays(m, south, [3.2+i*4.89 for i in range(12)], 1)
    old_bays(m, north, [3.25+i*4.89 for i in range(12)], 2)
    c = MID-y0
    old_bays(m, east, [c+q*d for q in (-1, 1) for d in (20.1, 24.7, 29.2)], 3)
    # Raised colonnade: seven great windows between eight attached columns.
    east.box(c, -1, 34.6, .6, 8.7, STONE, .3, top=TRIM)
    east.box(c, 7.25, 34.9, .85, .5, TRIM, .42)
    east.box(c, 15.4, 34.6, .85, 2.25, STONE, .42)
    east.box(c, 17.6, 35.3, 1.75, .75, TRIM, .85)
    east.box(c, 18.3, 26, 1, 1.05, STONE, .4, top=TRIM)
    for i in range(7):
        s = c+(i-3)*4.6
        opening(m, east, s, 8.3, 3.05, 6.7, (4, i, 2), 5, 7, .1)
        if 2 <= i <= 4:
            east.arch(s, 1.75, 2.7, 4.9, TRIM, .67, 12 if m.detail else 6)
            east.arch(s, 1.75, 2.1, 4.55, metal("4a3a2c"), .75, 12 if m.detail else 6)
            east.arch(s, 4.75, 1.6, 1.3, warm("8a6b45"), .82, 8 if m.detail else 5)
            if m.detail:
                east.panel(s, 1.75, .09, 2.75, brass("a98645"), .82)
        else:
            opening(m, east, s, 3.0, .95, 2.9, (4, i, 1), 2, 3, .67)
    for i in range(8):
        x, y = east.xy(c+(i-3.5)*4.6, .3)
        n = 12 if m.detail else 6
        m.column(x, y, 7.7, .62, 7.7, TRIM, n, .53, cap=False)
        if m.detail:
            m.column(x, y, 7.7, .8, .3, TRIM, n)
            m.box(x, y, 14.95, 1.35, 1.6, .46, TRIM)
    # Balcony on the three doors.
    east.box(c, 7.5, 14.6, 1.2, .3, TRIM, 1)
    east.box(c, 8.45, 14.6, .24, .18, TRIM, 1.45)
    if m.detail:
        for i in range(37):
            east.box(c+(i-18)*.4, 7.8, .15, .15, .65, TRIM, 1.45)
        for i in range(58):
            east.box(c+(i-28.5)*.6, 17.28, .28, .3, .32, TRIM, 1)
        for z in (3, 4.2, 5.4, 6.5):
            for s in (7.1, 56.9):
                east.panel(s, z, 14.2, .06, "b9ad93", .02)
    # Three roof lights on each long slope, as in the roof photograph.
    for side in (-1, 1):
        for x in (12, 15.6, 19.2):
            y, z = (y0+2.1, 19.66) if side < 0 else (y1-2.2, 19.68)
            slope = 3.35/6.4
            a, b = (y-.9, y+.9) if side < 0 else (y+.9, y-.9)
            lo, hi = z-.9*slope-.1, z+.9*slope-.1
            v = [(x-.7, a, lo), (x+.7, a, lo), (x+.7, b, hi), (x-.7, b, hi)]
            m.quad(*(v if side < 0 else v[::-1]), glass("9fbac2"))


def atrium_roof(m, x, half, y0, y1, eave, peak, deck):
    """Ridged glass roof, metal end ducts and its terracotta service walk."""
    pane = glass("a9c9cb")
    c, d = (y0+y1)/2, y1-y0
    for sx in (-1, 1):
        m.box(x+sx*(half+1.05), c, deck, 1, d+7.4, .1, TILE, bottom=False)
    ring = rectangle(x, c, 2*half, d)
    m.sides(ring, deck, ring, eave, WHITE)
    a, b, q, r = ring
    p0, p1 = (x, y0, peak), (x, y1, peak)
    m.quad((*b, eave), (*q, eave), p1, p0, pane)
    m.quad((*r, eave), (*a, eave), p0, p1, pane)
    m.tri((*a, eave), (*b, eave), p0, WHITE)
    m.tri((*q, eave), (*r, eave), p1, WHITE)
    m.box(x, c, peak-.05, .22, d, .12, WHITE)
    if m.detail:
        for i in range(13):
            y = y0+.08+(d-.16)*i/12
            for sx in (-1, 1):
                m.beam((x+sx*half, y, eave+.05), (x, y, peak+.05), .055, WHITE, 3)
        for sx in (-1, 1):
            for t in (.33, .67):
                z = eave+(peak-eave)*t+.05
                m.beam((x+sx*half*(1-t), y0, z), (x+sx*half*(1-t), y1, z), .05, WHITE, 3)
    for y in (y0-1.2, y1+1.2):
        for sx in (-1, 1):
            m.beam((x+sx*.35, y, deck+1.15), (x+sx*(half-.3), y, deck+.95), 1,
                   metal("c3cacb"), 8 if m.detail else 5, .62)
        m.box(x, y, deck, 1.1, 1.2, 1.5, TILE)


def pyramids(m):
    """Low slate caps on the main roof."""
    slate = "64686a"
    for x, y in ((14.3, 22), (14, -20.3), (25.6, 14.3), (26, -14), (-4.2, 23.4), (-3.8, -22.9)):
        a, b = rectangle(x, y, 4.1, 4.1), rectangle(x, y, .2, .2)
        m.prism(a, 21.7, 22.15, slate, cap=False)
        m.prism(a, 22.15, 24, slate, roof=b)


def tower(m):
    x0, x1, y0, y1 = -13.5, 6.1, MID-20.25, MID+20.25
    cx = (x0+x1)/2
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 21, 38.2, TOWER, cap=BRONZE)
    band(m, rectangle(cx, MID, x1-x0+.3, y1-y0+.3), 37.95, .3, TRIM)
    hip(m, cx, MID, 38.1, x1-x0-2.2, y1-y0-2.2, 6, COPPER, 20)
    m.box(cx, MID, 43.95, .3, 20, .35, BRONZE)
    n = 17
    for i in range(n):
        y = MID-10+20*i/(n-1)
        m.column(cx, y, 44.2, .24, .62, BRONZE, 4, .06)
    # Curved central bays front a shallow cross vault through the hip.
    half, spring, crown = 3.1, 41.1, 42.35
    seg = 10 if m.detail else 6
    arc = [(MID+half*cos(pi*i/seg), spring+(crown-spring)*sin(pi*i/seg)) for i in range(seg+1)]
    a, b = x0-.4, x1+.4
    for (p, z), (q, t) in zip(arc, arc[1:]):
        m.quad((b, p, z), (b, q, t), (a, q, t), (a, p, z), TRIM)
        m.tri((b, MID, spring), (b, p, z), (b, q, t), TOWER)
        m.tri((a, MID, spring), (a, q, t), (a, p, z), TOWER)
    m.box(cx, MID, 21.5, b-a, 2*half, spring-21.5, TOWER, top=False, bottom=False)
    for side, x in ((1, x1), (-1, x0)):
        lo, hi = MID-22*side, MID+22*side
        w = m.wall((x, lo), (x, hi))
        c = 22
        w.box(c, 40.85, 6.7, .4, .28, TRIM, .45)
        rows = ((23.1, 3.1), (27.6, 3.3), (32.1, 3.3), (36.35, 3.2))
        for j, (z, h) in enumerate(rows):
            opening(m, w, c, z, 3.1, h, (5, side+1, j, 9), 5, 4, .47)
            for q in (-1, 1):
                if j < 3:
                    opening(m, w, c+q*4.4, z, .9, h, (6, side+1, j, q+1), 2, 4)
                for k, off in enumerate((7, 12)):
                    s = c+q*off
                    if j == 3:
                        w.box(s, 36, 2.6, 4.4, 4, TOWER, -2.05, top=BRONZE)
                    opening(m, w, s, z, 1.9, h, (7+k, side+1, j, q+1), 3, 4, .2 if j == 3 else .07)
        for q in (-1, 1):
            w.box(c+q*4.4, 38.1, 2.6, 3.2, 1.65, BRONZE, -2.5)
            # Round-headed roof vents and plain terracotta discs.
            w.box(c+q*3.95, 38.2, 1.05, 2.4, 2.3, metal("44352e"), -1.7)
            for off in (4.4, 9.5, 14.3, 19):
                x2, y2, z2 = w.pt(c+q*off, 37.15, .09)
                k = 12 if m.detail else 6
                pts = [w.pt(c+q*off+.56*cos(2*pi*i/k), 37.15+.56*sin(2*pi*i/k), .09) for i in range(k)]
                for i in range(k):
                    m.tri((x2, y2, z2), pts[i], pts[(i+1) % k], TILE)
        if m.detail:
            for q in (-1, 1):
                for d in (2, 2.35, 2.7):
                    w.panel(c+q*d, 22.2, .12, 18.5, TRIM, .44)
    for side, y in ((-1, y0), (1, y1)):
        w = m.wall((x0, y), (x1, y)) if side < 0 else m.wall((x1, y), (x0, y))
        c = w.length/2
        w.box(c, 36, 5.6, 4.4, 4, TOWER, -2.05, top=BRONZE)
        for j, (z, h) in enumerate(((27.6, 3.3), (32.1, 3.3), (36.35, 3.2))):
            for k, off in enumerate((-1.35, 1.35)):
                opening(m, w, c+off, z, 1.9, h, (9, side+1, j, k), 3, 4, .2 if j == 2 else .07)


def bay(inset, n):
    """The bowed west front. The arc is fitted to the lidar roof edge."""
    half = 25.6-inset
    west = []
    for i in range(n+1):
        v = half*(1-2*i/n)
        west.append((-48.3+inset+5.9*(v/25.6)**2, MID+v))
    return west+[(-35.4, MID-half), (-33.7, MID-16.5), (-33.7, MID+16.5), (-35.4, MID+half)]


def reading_room(m):
    n = 18
    low, neck, body = bay(.75, n), bay(1.6, n), bay(0, n)
    m.prism(low, -3, 4.8, NEW, TRIM)
    m.prism(neck, 4.8, 6.2, glass("3b5560"), cap=False)
    m.prism(body, 6.1, 6.95, WHITE, cap=False, bottom=True)
    m.prism(body, 6.95, 15.6, glass("5d8797"), cap=False)
    m.prism(body, 15.6, 16.85, WHITE, cap="a39f91")
    # Planted panels on the terrace roof.
    for v in (-17.3, -10, 0, 10, 17.3):
        w = 9.4 if v == 0 else 5
        u = -48.3+5.9*(v/25.6)**2+5.6
        m.box(u, MID+v, 16.85, 6, w, .1, "8fa8a3", .2*v/17, bottom=False)
    walls = [m.wall(p, q) for p, q in zip(body[:n], body[1:n+1])]
    for i, w in enumerate(walls):
        # Slender pendant lamps visible at every scale.
        for k in range(2 if i % 3 else 1):
            s = w.length*(.3+.42*k)
            w.panel(s, 9.5+((i*5+k*7) % 6)*.42, .13, 1.05, lit("ffd9a0"), .09)
        # A few separated bays glow, matching the pane grid at both scales.
        for j in range(3):
            if (i*7+j*5) % 11 in (1, 6):
                w.panel(w.length/2, 7.05+j*2.883, w.length-.3, 2.7, warm("5d8797"), .04)
        if m.detail:
            w.panel(.05, 6.95, .1, 8.65, WHITE, .06)
            for j in range(1, 9):
                w.panel(w.length/2, 6.95+j*.961, w.length, .055, WHITE, .05)
            w.box(w.length/2, 17.75, w.length, .06, .07, WHITE, -.3)
            w.box(.05, 16.85, .06, .06, .9, WHITE, -.3)
    base = [m.wall(p, q) for p, q in zip(low[:n], low[1:n+1])]
    for i in (1, 3, 5, 7, 10, 12, 14, 16):
        w = base[i]
        narrow = i in (7, 10)
        opening(m, w, w.length/2, 1.75, 1 if narrow else 2, 2.1, (11, i, 1), 2 if narrow else 4, 4)
        opening(m, w, w.length/2, -.6, 1 if narrow else 2, 1.85, (11, i, 2), 2, 2)
    for i in range(1, n, 2):
        x, y = low[i]
        m.column(x+.35, y, 4.8, .3, 1.4, NEW, 8 if m.detail else 5, cap=False)
    # Two-storey glass entrance on the brick axis.
    x = -47.55
    m.box(x, MID, -1.5, .5, 7.2, 7.6, glass("52707b"), top=False)
    for y in (-3.6, 3.6):
        m.column(x-.25, MID+y, -1.5, .42, 7.6, NEW, 12 if m.detail else 6, cap=False)
    m.box(x-1.6, MID, 2.55, 3.4, 6, .22, WHITE)
    door = m.wall((x-.25, MID+3), (x-.25, MID-3))
    door.panel(3, -.7, 3.2, 2.7, warm("7d8d88"), .07)
    if m.detail:
        for i in range(5):
            door.panel(1.4+i*.8, -.7, .09, 2.7, FRAME, .13)
        door.panel(3, 4.3, 6, .1, FRAME, .1)
    m.light(x-2.2, MID, 2.2, 3.6, "ffd29a")
    # Set-back clerestory above the reading room.
    top = [(-37.8+2.6*(v/15)**2, MID+v) for v in (15, 10, 5, 0, -5, -10, -15)]
    top += [(-33.6, MID-15), (-33.6, MID+15)]
    m.prism(top, 16.85, 20.2, glass("66858d"), cap=False)
    m.prism(top, 20.2, 21.4, WHITE, cap=DECK)
    if m.detail:
        for p, q in zip(top[:6], top[1:7]):
            w = m.wall(p, q)
            w.panel(w.length/2, 18.5, w.length, .08, WHITE, .05)
            for k in range(3):
                w.panel(w.length*k/3+.05, 16.9, .1, 3.3, WHITE, .06)


def west_wing(m):
    x0, x1, y0, y1 = -33.75, -17, -32.75, 33.75
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -3, 22.1, NEW, cap=DECK)
    # Raised stone edge leaves the terraces and roof lights visible.
    for x, y, w, d in ((x0+.2, .5, .4, 66.5), (x1-.2, y0+4, .4, 8), (x1-.2, y1-4, .4, 8),
                       ((x0+x1)/2, y0+.2, 16.75, .4), ((x0+x1)/2, y1-.2, 16.75, .4)):
        m.box(x, y, 22, w, d, .55, TRIM, bottom=False)
    band(m, [(x0-.14, y0-.14), (x1, y0-.14), (x1, y1+.14), (x0-.14, y1+.14)], 4.75, .32, TRIM)
    louver = metal("5f6361")
    for a, b in ((-30.9, -17.4), (17.8, 32)):
        r = rectangle(-24.9, (a+b)/2, 12.6, b-a)
        m.prism(r, 22, 25.15, louver, DECK)
        if m.detail:
            for w in m.walls(r):
                for j in range(1, 7):
                    w.panel(w.length/2, 22+j*.43, w.length, .13, metal("858985"), .07)
        m.edge(r, 25.15, .1, TILE, 3)
    south, _, north, west = m.walls(ring)
    for key, w, spots in ((12, south, (3.2, 8.4, 13.6)), (13, north, (3.2, 8.4, 13.6)),
                          (14, west, (3.4, 63.1))):
        for i, s in enumerate(spots):
            for j, (z, h) in enumerate(((-.5, 1.4), (1.8, 2.1), (6, 4.1), (11, 4.1), (17, 3))):
                opening(m, w, s, z, 1.9, h, (key, i, j), 3, 4)


def terrace(m):
    """Low paved forecourt attached to the Oval entrance."""
    m.box(53.3, MID-1, -.5, 17, 21, 2.3, pavers("cfc5b1"), bottom=False)
    for y in (-10.7, 8.7):
        m.box(54, MID+y, -.5, 15.6, .7, 2.65, TRIM, bottom=False)
    for i in range(3):
        m.light(46.3, MID+(i-1)*4.6, 3.8, 3.2, "ffc782")


def build(m):
    historic(m)
    west_wing(m)
    reading_room(m)
    atrium_roof(m, 14.6, 6.4, -11.8, 14.6, 23.1, 24.65, 21.7)
    atrium_roof(m, -23.3, 7.2, -12.6, 14, 22.95, 24.65, 22.1)
    pyramids(m)
    tower(m)
    terrace(m)
