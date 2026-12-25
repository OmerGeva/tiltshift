"""The Fullerton Hotel, Singapore. Five Doric fronts on a five-sided block at the river mouth.

+X is east, +Y north. The long front faces Fullerton Road. Two shorter wings fold
back to a cut west corner, and a deep porch closes each narrow end.
"""
from math import hypot
from art import (ashlar, clay, clear_glass, edges, glass, leaf, metal, pavers, rectangle,
                 standing_seam, warm, washed, water)

BAY = 6.1            # 15 bays give the 300 ft postal counter on this side
EAST, END, CUT = 25.75, 59., 8.
# Corners run counterclockwise. Edges are east, north, river, west corner, square, south.
BLOCK = [(EAST, -END), (EAST, END), (-.25, END), (-EAST, CUT), (-EAST, -CUT), (-.25, -END)]
FRONTS = {0: 15, 2: 7, 4: 7}
PORCH = [(5.2, 20.6, END, END+5.6), (5.2, 20.6, -END-5.6, -END)]


def on(edge, s, out=0.):
    (ax, ay), (bx, by) = BLOCK[edge], BLOCK[(edge+1) % 6]
    n = hypot(bx-ax, by-ay)
    u, v = (bx-ax)/n, (by-ay)/n
    return ax+s*u+out*v, ay+s*v-out*u


def inset(ring, by):
    """Move every edge inward by its own distance and meet the neighbors again."""
    lines = []
    for ((ax, ay), (bx, by_)), d in zip(edges(ring), by):
        n = hypot(bx-ax, by_-ay)
        u, v = (bx-ax)/n, (by_-ay)/n
        lines.append((ax-d*v, ay+d*u, u, v))
    points = []
    for (x, y, u, v), (X, Y, U, V) in zip(lines[-1:]+lines[:-1], lines):
        t = ((X-x)*V-(Y-y)*U)/(u*V-v*U)
        points.append((x+t*u, y+t*v))
    return points


def strip(edge, s, t, near, far):
    """A quadrilateral along one front. Distances run inward from the wall."""
    return [on(edge, s, -near), on(edge, t, -near), on(edge, t, -far), on(edge, s, -far)]


DEPTH = 15.           # river terrace, with a strip of outdoor tables in front
TERRACE = strip(2, 3.2, 53.8, -DEPTH, 0)
TABLES = strip(2, 3.2, 45.5, -DEPTH-7, -DEPTH)
GRADE = [(EAST, -END), (EAST, END), (20.6, END), (20.6, END+5.6), (5.2, END+5.6), (5.2, END),
         (-.25, END), (-EAST, CUT), (-EAST, -CUT), (-.25, -END), (5.2, -END), (5.2, -END-5.6),
         (20.6, -END-5.6), (20.6, -END)]
LOT = [(EAST+1, -END-1), (EAST+1, END+1), (21.6, END+1), (21.6, END+6.6), (4.2, END+6.6),
       (4.2, END+1), (-.9, END+1), on(2, 2.2, 1), on(2, 2.2, DEPTH+8), on(2, 46.5, DEPTH+8), on(2, 46.5, DEPTH+1), on(2, 54.8, DEPTH+1), on(2, 54.8, 1),
       (-EAST-1, CUT+.24), (-EAST-1, -CUT-.24), (-.9, -END-1), (4.2, -END-1), (4.2, -END-6.6),
       (21.6, -END-6.6), (21.6, -END-1)]

PLACE = dict(name="The Fullerton Hotel Singapore", at=[103.8530556, 1.2861111], angle=0,
             group="attraction", view=[0, 0, 13, 18.45, 57, -62], detail=110,
             replace=[GRADE, TERRACE, TABLES], lot=dict(ground=LOT, surface="plaza"))

STONE = ashlar("d2cfc4")
PALE = ashlar("e0ddd2")
SHADE = ashlar("b7b4aa")
RUSTIC = ashlar("c6c3b8")
COLUMN = washed("dacfba")
WHITE = "e9e9e4"
RAILING = "e9e2d2"
TRIM = "f2f1ec"
TILE = clay("a34e38")
SEAM = standing_seam("a3adb4")
CAP = standing_seam("8794a1")
PANE = glass("3d4a53")
ROOM = warm("8c7a5e")
DECK = pavers("b3aa9c")
HEDGE = leaf("587544")
IRON = metal("59605f")


def pane(m, wall, s, z, w, h, out, key, bars=2, head=.3):
    """White joinery around separate panes. The same rooms stay lit at a distance."""
    light = ROOM if (key*37+key*key*11) % 29 < 5 else PANE
    if not m.detail:
        wall.panel(s, z, w, h, light, out+.09)
        return
    wall.panel(s, z-.12, w+.3, h+.24, TRIM, out+.06)
    step = w/bars
    for i in range(bars):
        x = s-w/2+(i+.5)*step
        if head:
            wall.panel(x, z, step-.12, h*(1-head)-.1, light, out+.12)
            wall.panel(x, z+h*(1-head), step-.12, h*head, PANE, out+.12)
        else:
            wall.panel(x, z, step-.12, h, light, out+.12)


def doric(m, x, y, z=7., h=11.):
    m.column(x, y, z, .95, h-.75, COLUMN, 12 if m.detail else 6, .77, cap=False)
    if m.detail:
        m.column(x, y, z+h-.75, .77, .4, COLUMN, 12, 1.1, cap=False)
        m.box(x, y, z+h-.35, 2.25, 2.25, .35, PALE, top=False)
        m.column(x, y, z, 1.08, .22, PALE, 12)
    else:
        m.box(x, y, z+h-.6, 2.1, 2.1, .6, PALE, top=False, bottom=False)


def body(m):
    m.prism(BLOCK, 0, 7, RUSTIC, cap=DECK)
    # The principal floors stand behind the three colonnades and the corner entrance.
    ring = []
    for e in range(6):
        ring.append(BLOCK[e])
        n = m.wall(BLOCK[e], BLOCK[(e+1) % 6]).length
        half, deep = ((FRONTS[e]*BAY/2+1.25, 3.4) if e in FRONTS else (4.7, 2.6) if e == 3 else (0, 0))
        if half:
            ring += [on(e, n/2-half), on(e, n/2-half, -deep), on(e, n/2+half, -deep), on(e, n/2+half)]
    m.prism(ring, 7, 18, STONE, cap=False)
    m.prism(BLOCK, 18, 20.5, PALE, cap=False, bottom=True)
    m.prism(inset(BLOCK, [-.95]*6), 20.5, 21.2, PALE, cap=SHADE, bottom=True)
    if m.detail:
        m.prism(inset(BLOCK, [-.28]*6), 6.55, 7.05, PALE, bottom=True)
        m.prism(inset(BLOCK, [-.2]*6), 18.75, 19.05, SHADE, bottom=True)
        for z in (1.5, 2.9, 4.3, 5.7):
            for w in m.walls(BLOCK):
                w.panel(w.length/2, z, w.length, .11, SHADE, .05)
    # Setbacks above the main cornice.
    m.prism(inset(BLOCK, [3, 3, 3, 2, 3, 3]), 21.2, 25.2, STONE, cap=SHADE)
    m.prism(inset(BLOCK, [7, 7, 7, 3.2, 7, 7]), 25.2, 28.8, STONE, cap=DECK)


def front(m, e, bays):
    w = m.wall(BLOCK[e], BLOCK[(e+1) % 6])
    mid, half = w.length/2, bays*BAY/2
    for i in range(bays+1):
        doric(m, *w.xy(mid-half+i*BAY, -1.05))
    # The entablature steps forward over the columns and carries a white balustrade.
    w.box(mid, 18, 2*half+2.7, 1.5, 2.5, PALE, .1, top=False)
    w.box(mid, 20.5, 2*half+4.1, 2.6, .72, PALE, .5)
    w.box(mid, 21.2, 2*half+1.6, .5, 1.45, RAILING, .3)
    for s in (mid-half-1.4, mid+half+1.4):
        w.box(s, 21.2, 1.7, 1.7, 1.9, PALE, 0)
        if m.detail:
            w.box(s, 23.1, 1.1, 1.1, .75, SHADE, 0)
    for i in range(bays):
        s, k = mid-half+(i+.5)*BAY, e*41+i
        pane(m, w, s, 7.5, 2.5, 3.7, -3.4, k+3)
        pane(m, w, s, 13, 2.5, 3.2, -3.4, k*3+8)
        pane(m, w, s, 21.7, 1.8, 2.6, -3, k*5+1)
        # The ground floor is a row of tall openings between square piers.
        if e != 2:
            pane(m, w, s, .5, 3.6, 4.7, 0, k*7+5, 3, .28)
        if m.detail:
            w.panel(s, 11.45, 2.7, 1.1, SHADE, -3.32)
            w.box(s+BAY/2, 24.45, .55, 1.3, .7, PALE, -2.3)
            w.box(s, 21.2, .35, 1.7, 2.1, WHITE, -2.1)
            w.panel(s, 21.5, 4.6, .5, SHADE, .58)
        if i % 2 == 0:
            m.light(*w.xy(s, -1.7), 11, 7.5, "ffb866")
            m.light(*w.xy(s, -1.9), 24.6, 3.6, "ffc27d")
    tiled(m, w, e, bays, mid, half)
    # Solid end bays with an upper window, a pedimented door and three attic lights.
    outer = (w.length-2*half)/2
    for side in (-1, 1):
        s = mid+side*(half+outer/2+.4)
        if e:
            s += side*.2
        key = e*13+side*4+20
        pane(m, w, s, 8, 1.7, 3.3, 0, key+1)
        pane(m, w, s, 13.6, 2.3, 2.3, 0, key+4)
        pane(m, w, s, 1.1, 2.3, 3.4, 0, key+7)
        if m.detail:
            w.box(s, 11.65, 2.9, .9, .32, PALE, .2)
            a, b, c = w.pt(s-1.45, 11.97, .5), w.pt(s+1.45, 11.97, .5), w.pt(s, 12.6, .5)
            m.tri(a, b, c, PALE)
            back = w.pt(s, 12.6, -.1)
            m.tri(a, c, back, PALE)
            m.tri(c, b, back, PALE)
            w.panel(s, 16.7, 1.6, .55, PANE, .08)
            for t in (-1, 1):
                w.box(s+t*2.35, 7.05, .8, .36, 10.9, PALE, .1)
        if e == 0:
            w.box(s+side*-1.1, 21.2, 8.2, 5, 3.6, STONE, -3.6)
            if m.detail:
                w.box(s+side*-1.1, 24.8, 8.7, 5.4, .3, PALE, -3.6)
            for j in range(3):
                pane(m, w, s+side*-1.1+(j-1)*1.8, 22.5, 1.1, 1.3, -1.1, key+j*3, 1, 0)


def tiled(m, w, e, bays, mid, half):
    low, high = 6.4, w.length-6.4
    if e == 2:
        low = 3.4
    if e == 4:
        high = w.length-3.4
    a, b = w.pt(low, 25.25, -1.3), w.pt(high, 25.25, -1.3)
    c, d = w.pt(high, 28.85, -7.05), w.pt(low, 28.85, -7.05)
    m.quad(a, b, c, d, TILE)
    under = [w.pt(low, 25.2, -1.3), w.pt(low, 25.2, -7), w.pt(high, 25.2, -7), w.pt(high, 25.2, -1.3)]
    m.quad(*under, WHITE)
    m.tri(a, d, under[1], STONE)
    m.tri(b, under[2], c, STONE)
    w.box((low+high)/2, 24.95, high-low, .3, .34, WHITE, -1.3)
    w.box((low+high)/2, 28.8, high-low, .9, .55, HEDGE, -7.6)

    def slope(s, t, lift):
        return w.pt(s, 25.25+3.6*t+lift, -1.3-5.75*t)

    for i in range(bays):
        s = mid-half+(i+.5)*BAY
        m.quad(slope(s-1.35, .34, .06), slope(s+1.35, .34, .06),
               slope(s+1.35, .8, .06), slope(s-1.35, .8, .06), PANE)
        if m.detail:
            # Open wells cut into the tiles, each with a white window at the back.
            for t in (-1.35, 1.35):
                m.beam(slope(s+t, .32, .12), slope(s+t, .82, .12), .1, TRIM, 4)
            m.beam(slope(s-1.35, .8, .14), slope(s+1.35, .8, .14), .17, TRIM, 4)
            for t in (-.45, .45):
                m.beam(slope(s+t, .56, .1), slope(s+t, .8, .1), .07, TRIM, 3)


def corner(m):
    """The cut west corner. Two columns mark the entrance below two stone storeys."""
    w = m.wall(BLOCK[3], BLOCK[4])
    n = m.wall(BLOCK[2], BLOCK[3]).length
    for t in (-3.1, 3.1):
        doric(m, *w.xy(CUT+t, -.95))
    w.box(CUT, 18, 11.6, .5, 2.5, PALE, .12, top=False)
    pane(m, w, CUT, 7.5, 2.8, 3.9, -2.6, 2)
    pane(m, w, CUT, 13, 2.8, 3.2, -2.6, 9)
    pane(m, w, CUT, .4, 5, 5, 0, 5, 4)
    for low, high, d, paint in [(21.2, 25.1, 1.2, STONE), (25.1, 29.4, 2.5, STONE)]:
        ring = [on(2, n-6.6, -d), *inset(BLOCK, [d]*6)[3:5], on(4, 6.6, -d), on(4, 6.6, -9), on(2, n-6.6, -9)]
        m.prism(ring, low, high, paint, cap=DECK)
        if m.detail:
            for a, b in list(edges(ring))[:3]:
                m.wall(a, b).box(hypot(b[0]-a[0], b[1]-a[1])/2, high-.35, hypot(b[0]-a[0], b[1]-a[1])+.3,
                                 .5, .4, PALE, .1)
                m.wire((*a, high+.95), (*b, high+.95), .05, IRON)
        for j, (a, b) in enumerate(list(edges(ring))[:3]):
            q = m.wall(a, b)
            count = 3 if j == 1 else 2
            for i in range(count):
                s = q.length/2+(i-(count-1)/2)*(3.7 if j == 1 else 2.2)
                pane(m, q, s, low+(1 if low < 22 else 1.2), 1.3, 1.5 if low < 22 else 2, 0, j*5+i*7+int(low), 2, 0)
    for t in (-3.5, 3.5):
        w.box(CUT+t, 21.2, 1.6, 1.5, 1.7, PALE, 0)
    if m.detail:
        for t in (-6.8, -5.3, 5.3, 6.8):
            w.box(CUT+t, 7.05, .85, .36, 10.9, PALE, .1)
    m.light(*w.xy(CUT, -.6), 11, 6, "ffc27d")


def ends(m):
    for north, (west, east, low, high) in zip((1, -1), PORCH):
        x, y = (west+east)/2, north*END
        outer = y+north*5.6
        w = m.wall((EAST, y), (-.25, y)) if north > 0 else m.wall((-.25, y), (EAST, y))
        s0 = EAST-x if north > 0 else x+.25
        # Open passage at street level, then paired columns under a flat terrace.
        for t in (-6.6, 6.6):
            m.box(x+t, y+north*4, 0, 2.2, 3.2, 6.4, RUSTIC, bottom=False)
        m.box(x, y+north*2.8, 6.2, 15.4, 5.6, .8, PALE)
        for t in (-6.5, -4.1, 4.1, 6.5):
            doric(m, x+t, y+north*4.5)
        m.box(x, y+north*2.8, 18, 15.4, 5.6, 2.5, PALE, top=False)
        m.box(x, y+north*3.05, 20.5, 17, 6.9, .72, PALE, top=DECK)
        m.box(x, outer-north*.3, 21.2, 14, .5, 1.25, PALE)
        for t in (-7, 7):
            m.box(x+t, outer-north*.5, 21.2, 1.4, 1.4, 1.8, PALE)
            m.box(x+t, y+north*2, 21.2, .5, 3.4, 1.25, PALE)
        for i, t in enumerate((-4.4, 0, 4.4)):
            pane(m, w, s0+t, 7.4, 2, 3.7, 0, 31+i*3+north)
            pane(m, w, s0+t, 13, 2, 3.1, 0, 41+i*5+north)
            pane(m, w, s0+t, 22, 1.8, 2.4, -3, 13+i*4+north, 2, 0)
        pane(m, w, s0, .4, 4.4, 4.6, 0, 17+north, 3)
        m.light(x, y+north*2.6, 13, 6.2, "ffc27d")
        # Tiles between the corner towers.
        a, b, c, d = (s0-6, 25.25, -1.3), (s0+6, 25.25, -1.3), (s0+6, 28.85, -7.05), (s0-6, 28.85, -7.05)
        m.quad(*[w.pt(*p) for p in (a, b, c, d)], TILE)
        m.quad(*[w.pt(s, 25.2, o) for s, o in ((s0-6, -1.3), (s0-6, -7), (s0+6, -7), (s0+6, -1.3))], WHITE)
        for tx in (EAST-3.5, 3.35):
            tower(m, tx, y-north*3.5)


def tower(m, x, y):
    m.box(x, y, 21.2, 6.8, 6.8, 7.7, STONE, top=False, bottom=False)
    m.box(x, y, 28.9, 8, 8, .65, PALE)
    m.box(x, y, 29.55, 5.7, 5.7, 2.7, STONE, top=False, bottom=False)
    m.box(x, y, 32.25, 7.5, 7.5, .3, PALE, top=False)
    m.prism(rectangle(x, y, 7.6, 7.6), 32.55, 33.75, CAP, roof=rectangle(x, y, 1.2, 1.2))
    for j, f in enumerate(m.walls(rectangle(x, y, 6.8, 6.8))):
        pane(m, f, 3.4, 23.7, 1.7, 3.6, 0, int(x)+j*3+(y > 0)*5, 2)
        if m.detail:
            f.box(3.4, 21.9, 2.9, .9, 1.35, PALE, .3)
            for t in (-1.25, 1.25):
                m.beam(f.pt(3.4-t, 22.05, .82), f.pt(3.4+t, 23.1, .82), .07, SHADE, 3)
            for t in (-2.75, 2.75):
                f.box(3.4+t, 21.2, .7, .3, 7.7, PALE, .1)
    if m.detail:
        # A row of crossed grilles below each eave.
        for f in m.walls(rectangle(x, y, 5.7, 5.7)):
            for t in (-1.55, 0, 1.55):
                f.panel(2.85+t, 30.35, 1.25, 1.15, SHADE, .06)
                for q in (-.5, .5):
                    m.beam(f.pt(2.85+t-q, 30.45, .1), f.pt(2.85+t+q, 31.4, .1), .06, TRIM, 3)


def crown(m):
    """The white storey set back on the roof, its sunken court and the old beacon room."""
    ring = inset(BLOCK, [8.5, 12, 8.5, 5.4, 8.5, 12])
    court = [(8, -28), (8, 28), (0, 28), (-12, 6), (-12, -6), (0, -28)]
    m.prism(ring, 28.8, 36.1, WHITE, cap=False)
    rim = inset(ring, [-.3]*6)
    m.prism(rim, 36.1, 36.6, WHITE, cap=False)
    m.cap(rim, 36.6, SEAM, [court[::-1]])
    m.sides(court[::-1], 33.8, court[::-1], 36.6, SHADE)
    m.cap(court, 33.8, metal("7d8078"))
    # A low glazed ridge lights the atrium.
    glazed = [(5.8, -24), (5.8, 24), (1, 24), (-9.2, 5.2), (-9.2, -5.2), (1, -24)]
    cx = sum(p[0] for p in glazed)/6
    ridge = [(cx+(x-cx)*.25, y*.8) for x, y in glazed]
    m.prism(glazed, 33.8, 35.9, glass("71858d"), roof=ridge, cap=SEAM)
    for e, w in enumerate(m.walls(ring)):
        count = {0: 15, 1: 3, 2: 7, 3: 3, 4: 7, 5: 3}[e]
        step = min(BAY, (w.length-1.5)/count)
        for i in range(count):
            s = w.length/2+(i-(count-1)/2)*step
            pane(m, w, s, 29.7, step*.56, 2.3, 0, e*17+i*5+2, 3)
            if m.detail:
                w.box(s-step/2, 28.8, .7, .3, 4.3, TRIM, .1)
                if e == 0:
                    for t in (-.8, 0, .8):
                        w.panel(s+t, 35.05, .55, .5, PANE, .05)
        if m.detail:
            w.box(w.length/2, 33.15, w.length+.3, .5, .3, TRIM, .15)
            w.box(w.length/2, 34.6, w.length, .24, .16, TRIM, .08)
    if m.detail:
        for x, y, a, d in ((12.6, 25, 4.5, 3), (12.6, -27, 5, 2.6), (-7.5, 19, 2.6, 4)):
            m.box(x, y, 36.6, a, d, .9, metal("9ba19f"))
        # Planting and tables on the two end terraces.
        for n in (-1, 1):
            m.box(13, n*49.8, 28.8, 9, 1, .7, HEDGE)
    # Restaurant in the former lighthouse position above the middle of the long front.
    m.box(12.6, 0, 36.6, 7.8, 13, 3.7, glass("52666f"), top=False, bottom=False)
    m.prism([(16.4, -3.3), (18.3, -1.7), (18.3, 1.7), (16.4, 3.3)], 36.6, 40.3, glass("5c727b"), cap=False)
    m.box(12.6, 0, 40.2, 9, 14, .45, WHITE)
    m.prism([(16.4, -4), (19, -2.1), (19, 2.1), (16.4, 4)], 40.2, 40.65, WHITE, bottom=True)
    if m.detail:
        for f in m.walls(rectangle(12.6, 0, 7.8, 13)):
            for i in range(5):
                f.box(f.length*i/4, 36.6, .28, .3, 3.6, TRIM, .05)
            f.box(f.length/2, 38.95, f.length, .2, .16, TRIM, .08)
        for a, b in edges(rectangle(12.6, 0, 8.7, 13.6)):
            m.wire((*a, 41.7), (*b, 41.7), .05, TRIM)
            m.wire((*a, 41.2), (*b, 41.2), .035, TRIM)
    f = m.wall((16.5, -6.5), (16.5, 6.5))
    for t in (2, 11):
        f.panel(t, 37.2, 1.8, 2.2, ROOM, .1)
    for x, y, a, h in ((11.5, 0, 6.2, 1.6), (14.6, -4.8, 3.2, 1.5), (14.6, 4.8, 3.2, 1.5)):
        m.prism(rectangle(x, y, a, a), 42.6, 42.6+h, TRIM, roof=rectangle(x, y, .15, .15), bottom=True)
        for u in (-a/2+.1, a/2-.1):
            for v in (-a/2+.1, a/2-.1):
                m.wire((x+u, y+v, 40.6), (x+u, y+v, 42.65), .07, TRIM)
    # State flag over the west corner, kept as two plain bands.
    m.beam((-17.6, 0, 36.6), (-17.6, 0, 46), .13, TRIM, 6, .07)
    for z, paint in ((43.6, TRIM), (44.7, "c8313b")):
        for a, b in (((-17.5, 0), (-15.9, .35)), ((-15.9, .35), (-14.2, 0))):
            m.quad((*a, z), (*b, z), (*b, z+1.1), (*a, z+1.1), paint)
            m.quad((*b, z), (*a, z), (*a, z+1.1), (*b, z+1.1), paint)


def river(m):
    """One-storey block below the river front, with the pool on its roof."""
    m.prism(TERRACE, 0, 6.3, RUSTIC, cap=DECK)
    w = m.wall(on(2, 3.2, DEPTH), on(2, 53.8, DEPTH))
    mid = w.length/2
    w.box(mid, 5.85, w.length+.5, .6, .45, PALE, .1)
    w.box(mid, 6.3, w.length, .4, 1, PALE, -.25)
    for s in (0, w.length):
        q = m.wall(w.pt(s, 0)[:2], w.pt(s, 0, -DEPTH)[:2])
        q.box(DEPTH/2, 6.3, DEPTH, .4, 1, PALE, .2 if s else -.2)
    pool = strip(2, 16, 41, -12.4, -5.4)
    m.prism(pool, 6.3, 6.75, TRIM, cap=water("4aa3b5"))
    for i in range(6):
        pane(m, w, mid+(i-2.5)*5.6, .4, 4, 3.7, 0, 60+i*5, 4, .25)
    for t in (-20.6, 20.6):
        w.box(mid+t, 0, 6.6, .7, 7.6, PALE, .15)
        pane(m, w, mid+t, .4, 2.2, 3.5, .5, int(70+t), 2)
        if m.detail:
            w.box(mid+t, 4.6, 3.6, .7, .35, STONE, .7)
    # White timber screen over the riverside tables.
    for z in (3.8, 4.9):
        w.box(mid, z, 33, .16, .14, TRIM, 3.6)
    for i in range(7):
        w.box(mid+(i-3)*5.45, 0, .28, .28, 5, TRIM, 3.6)
        if m.detail and i < 6:
            for j in range(5):
                a = mid+(i-3)*5.45+j*1.09
                m.wire(w.pt(a, 3.9, 3.6), w.pt(a+1.09, 4.9, 3.6), .05, TRIM)
                m.wire(w.pt(a+1.09, 3.9, 3.6), w.pt(a, 4.9, 3.6), .05, TRIM)
    for i in range(7):
        s = mid+(i-3)*5.45
        m.wire(w.pt(s, 5, 0), w.pt(s, 4.97, 3.6), .08, TRIM)
    if m.detail:
        for i in range(6):
            x, y = w.xy(6+i*7.7, -1.8)
            m.beam((x, y, 6.3), (x, y, 8.4), .05, IRON, 4)
            m.column(x, y, 8.3, 1.35, .6, "d9cfb9", 8, .05)


def canopy(m):
    """Glass and steel cover at the arrival side on Fullerton Square."""
    w = m.wall(BLOCK[4], BLOCK[5])
    a, b, z = 1.5, 43, 6.1
    m.quad(w.pt(a, z+.7, 5), w.pt(b, z+.7, 5), w.pt(b, z, .1), w.pt(a, z, .1), clear_glass("b9cdd0"))
    m.beam(w.pt(a, z+.7, 5), w.pt(b, z+.7, 5), .16, TRIM, 4)
    count = 14 if m.detail else 7
    for i in range(count+1):
        s = a+(b-a)*i/count
        m.beam(w.pt(s, z-.1, .1), w.pt(s, z+.6, 5), .11, TRIM, 4 if m.detail else 3)
    if m.detail:
        for o in (1.7, 3.4):
            m.beam(w.pt(a, z-.05+o*.14, o), w.pt(b, z-.05+o*.14, o), .06, TRIM, 3)
    for s in (9, 22, 35):
        m.light(*w.xy(s, 2.4), 4.6, 5, "ffcf94")


def build(m):
    body(m)
    for edge, bays in FRONTS.items():
        front(m, edge, bays)
    corner(m)
    ends(m)
    crown(m)
    river(m)
    canopy(m)
