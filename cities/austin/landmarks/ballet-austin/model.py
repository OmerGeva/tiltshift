"""Ballet Austin's Butler Dance Education Center · Austin, Texas."""
from art import ashlar, edges, glass, glow, metal, rectangle, standing_seam, washed, window

PLACE = {'name': 'Ballet Austin',
 'at': [-97.7490471, 30.2664536],
 'angle': -17.9,
 'group': 'building',
 'view': [21, 9, 4, 20.5, 66, 236],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'clear': [[-11, 18.6, 5, 3.6]],  # a mapped tree inside the canopy
 'anchor': [18, 8, 12]}

X, Y = 30.64, 16.55       # half the measured municipal rectangle
EAVE, RIDGE = 7.75, 10.55  # lidar planes above the Third Street sidewalk
CUT = 5.6                 # entry corner set back behind the steel frame
BASE = -1.6               # carry the walls into the sloping street
FLOOR = 3.7
FASCIA = 1.1
WELL = (-6.2, 5.9, -.8)    # plant slot, open through the south eave

BLOCK = ashlar("cdc3b1")
PLINTH = "9d9789"
PANEL = "d9d3c5"
STEEL = metal("596068")
FRAME = metal("30353a")
BROWN = metal("7d6f63")
SEAM = metal("63574e")
ROOF = standing_seam("c3c5c0")
DARK = glass("39474e")
LIT = window("b4a581")


def cross(m, w, s, width, z, top, out):
    """One X of structural bracing between two posts."""
    for a, b in ((z, top), (top, z)):
        m.beam(w.pt(s-width/2, a, out), w.pt(s+width/2, b, out), .13, STEEL, 4)


def glazing(m, w, s, z, width, h, cols, rows, lights, out=.05):
    """Dark curtain wall with a few separately lit panes, at both scales."""
    w.panel(s, z, width, h, DARK, out)
    for i, j in lights:
        w.panel(s-width/2+(i+.5)*width/cols, z+j*h/rows, width/cols, h/rows, LIT, out+.03)
    if m.detail:
        for i in range(cols+1):
            w.panel(s-width/2+i*width/cols, z, .1, h, FRAME, out+.07)
        for j in range(rows+1):
            w.panel(s, z+j*h/rows-.045, width, .09, FRAME, out+.075)


def opening(m, w, s, z, width, h, on=False):
    w.panel(s, z, width, h, LIT if on else DARK, .06)
    if m.detail:
        w.panel(s, z+h, width+.24, .16, PLINTH, .09)
        w.panel(s, z-.12, width+.24, .12, PLINTH, .09)


def roof(m):
    """A hip at each end, cut by a sunken plant slot on the alley side."""
    x, y = X+.3, Y+.3
    apex = x-y
    k = (RIDGE-EAVE)/y
    xa, xb, yb = WELL
    def at(u, v): return (u, v, RIDGE-k*abs(v))
    m.quad(at(x, y), at(-x, y), at(-apex, 0), at(apex, 0), ROOF)
    m.tri(at(x, -y), at(x, y), at(apex, 0), ROOF)
    m.tri(at(-x, y), at(-x, -y), at(-apex, 0), ROOF)
    m.quad(at(-x, -y), at(xa, -y), at(xa, 0), at(-apex, 0), ROOF)
    m.quad(at(xb, -y), at(x, -y), at(apex, 0), at(xb, 0), ROOF)
    m.quad(at(xa, yb), at(xb, yb), at(xb, 0), at(xa, 0), ROOF)
    # The slot floor drains toward the eave.
    low, high = EAVE-.2, EAVE+.4
    m.quad((xa, -y, low), (xb, -y, low), (xb, yb, high), (xa, yb, high), "b4b5af")
    m.quad((xa, yb, high), (xb, yb, high), at(xb, yb), at(xa, yb), "92938f")
    m.quad((xa, -y, low), (xa, yb, high), at(xa, yb), at(xa, -y), "92938f")
    m.quad((xb, yb, high), (xb, -y, low), at(xb, -y), at(xb, yb), "92938f")
    # Plant positions and heights follow the 2017 returns, simplified.
    steel = metal("b7bfbd")
    m.box(-1.2, -7.6, low+.2, 7.6, 2.9, 1.8, steel, bottom=False)
    for u, v, w, d, h in ((3.8, -6.7, 1.9, 3, 1.4), (3.3, -2.8, 2.4, 1.5, 1.2),
                          (-4.2, -2, 1.4, 1.5, 1.2)):
        m.box(u, v, low+.3, w, d, h, steel, bottom=False)
    if m.detail:
        for u in (-3.6, -1.2, 1.2):
            m.column(u, -7.6, low+2, .8, .14, "4d5759", 10)
        for a, b in ((-apex, 0), (x, y), (x, -y), (-x, y), (-x, -y)):
            e = apex if a > 0 or not b else -apex
            q = at(a, b)
            m.beam((*q[:2], q[2]+.03), (e, 0, RIDGE+.03), .09, "aeb1ad", 4)


def build(m):
    plan = [(-X, -Y), (X, -Y), (X, Y-CUT), (X-CUT, Y), (-X, Y)]
    under = EAVE-FASCIA
    m.prism(plan, BASE, under, BLOCK, cap=False)
    south, east, entry, north, west = m.walls(plan)

    # Ribbed metal eave, with an exposed triangular soffit over the entry.
    band = rectangle(0, 0, 2*X+.6, 2*Y+.6)
    m.prism(band, under, EAVE, BROWN, cap=False)
    m.cap(band[::-1], under, washed("aaa196"))
    for w in m.walls(band):
        w.panel(w.length/2, EAVE-.2, w.length, .2, STEEL, .05)
        if m.detail:
            n = round(w.length/.8)
            for i in range(1, n):
                w.panel(w.length*i/n, under, .09, FASCIA-.2, SEAM, .035)
    roof(m)

    # San Antonio Street: slot windows below, clerestory above.
    n = east.length
    glazing(m, east, n-2.45, .1, 4.7, FLOOR-.1, 3, 3, [(0, 1), (1, 1), (1, 2), (2, 2)])
    glazing(m, east, n-2.45, FLOOR+.75, 4.7, under-FLOOR-.75, 3, 2, [(1, 1), (2, 1)])
    for i in range(7):
        opening(m, east, 8.9+i*1.98, .8, .68, 2.1, i in (2, 5))
    for i in range(3):
        opening(m, east, 1.5+i*2.4, .8, .85, 1.8, i == 1)
    glazing(m, east, 15.2, under-.95, 13.8, .95, 9, 1, [(1, 0), (5, 0), (6, 0)])
    glazing(m, east, 3.9, FLOOR+.65, 7, under-FLOOR-.65, 5, 2, [(3, 1)])
    # Third Street: block bays, then the tall studio windows and a plain west end.
    glazing(m, north, 2.45, .1, 4.7, FLOOR-.1, 3, 3, [(0, 1), (0, 2), (1, 2)])
    glazing(m, north, 2.45, FLOOR+.75, 4.7, under-FLOOR-.75, 3, 2, [(0, 1), (1, 1)])
    for i, s in enumerate((8.5, 13.8)):
        opening(m, north, s, .75, 1.45, 2.15, i == 1)
        opening(m, north, s, FLOOR+.95, 1.45, 1.5, i == 0)
    for i in range(3):
        s = 19.9+5.65*i
        glazing(m, north, s, .3, 5.3, 2.95, 4, 2,
                [[(0, 0), (1, 0), (1, 1)], [(0, 1), (1, 1), (2, 1), (2, 0)], [(3, 1)]][i])
        glazing(m, north, s, FLOOR+.35, 5.3, under-FLOOR-.35, 4, 3,
                [[(1, 1), (2, 1)], [(0, 1), (1, 1), (0, 0), (1, 0)], [(2, 2), (3, 2)]][i])
    s = (34.2+north.length)/2
    width = north.length-34.2
    north.panel(s, 0, width, under, PANEL, .06)
    if m.detail:
        for i in range(1, 7):
            north.panel(34.2+i*width/7, 0, .12, under, "aaa598", .13)
        opening(m, north, 51, FLOOR+.95, 1.5, 1.4)
    # The lidar canopy grows deeper toward the west. Leave its edge blank.
    canopy = [north.xy(*p) for p in ((37.2, 0), (37.2, 2.7), (17.2, .95), (17.2, 0))]
    m.prism(canopy, 3.45, 3.8, FRAME, bottom=True)
    edge = m.wall(canopy[2], canopy[1])
    edge.panel(edge.length/2, 3.52, edge.length, .16, glow("416dff"), .04)
    # Entry glazing set back behind the frame.
    c = entry.length/2
    glazing(m, entry, c, .1, 7.7, FLOOR-.1, 5, 3, [(0, 1), (1, 1), (3, 1), (4, 2), (0, 2)])
    glazing(m, entry, c, FLOOR+.75, 7.7, under-FLOOR-.75, 5, 2, [(1, 1), (2, 1), (3, 1), (4, 0)])
    entry.box(c, 0, 3, 1.1, 2.75, FRAME, .55)
    entry.panel(c, .05, 2.7, 2.5, DARK, 1.14)
    if m.detail:
        for q in (-.68, 0, .68):
            entry.panel(c+q, .05, .08, 2.5, STEEL, 1.18)

    # Steel posts, braces and the grey band at the second floor.
    corner = (X, Y)
    side = m.wall((X, Y-CUT), corner)
    front = m.wall(corner, (X-CUT, Y))
    for p in (corner, (X, Y-CUT), (X-CUT, Y), (X, Y-CUT-4.9), (X-CUT-4.9, Y)):
        m.box(*p, BASE, .36, .36, under-BASE, STEEL, bottom=False)
    side.box(CUT/2, FLOOR, CUT+.3, .3, .72, STEEL)
    front.box(CUT/2, FLOOR, CUT+.3, .3, .72, STEEL)
    m.cap([(X-CUT, Y), (X, Y-CUT), corner][::-1], FLOOR+.1, "b7b1a5")
    m.cap([(X-CUT, Y), (X, Y-CUT), corner], FLOOR+.6, "8f8d87")
    east.box((8+n)/2, FLOOR, n-8, .24, .72, STEEL, .1)
    north.box(8.5, FLOOR, 17, .24, .72, STEEL, .1)
    for w in (side, front):
        cross(m, w, CUT/2, CUT, FLOOR+.75, under, 0)
    for w, s in ((east, n-2.45), (north, 2.45)):
        cross(m, w, s, 4.7, FLOOR+.75, under, .22)
        cross(m, w, s, 4.7, 0, FLOOR, .22)

    # Two measured dock canopies. The other alley openings are estimates.
    for x, w, d in ((-9.1, 4.5, 4.2), (2.2, 5.25, 5.1)):
        m.box(x, -Y-d/2, 3.95, w, d, .3, FRAME, top="b9bab4")
        for q in (-1, 1):
            m.box(x+q*(w/2-.2), -Y-d+.2, BASE, .24, .24, 3.95-BASE, STEEL, bottom=False)
        south.panel(X+x, -.4, 3.3, 3.2, "77777a", .07)
    for i in range(4):
        opening(m, west, 5+i*7.7, FLOOR+.95, 1.5, 1.4, i == 2)
    for i in range(8):
        if m.detail or i in (2, 5):
            opening(m, south, 4.6+i*7.4, FLOOR+.95, 1.5, 1.4, i in (2, 5))
    if m.detail:
        for w, a, b in ((east, 0, n-4.9), (north, 4.9, 17)):
            w.panel((a+b)/2, BASE, b-a, .6-BASE, PLINTH, .045)
        for q in (9.9, 13.85, 17.8, 21.8):
            m.light(*east.xy(q, .3), 3.3, 1.8, "ffb36a", True)
        for q in (6.6, 11.1, 16):
            m.light(*north.xy(q, .3), 3.3, 1.8, "ffb36a", True)
    m.light(X-1.7, Y-1.7, 3.4, 5, "ffd29a")
