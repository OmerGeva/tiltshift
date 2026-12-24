"""Rice-Eccles Stadium, University of Utah.

Origin is the middle of the football field, midway between the surveyed goal
posts. The west, north and east stands, the west tower, its brick shafts and
all six light banks follow 2013 lidar returns. The south end opened in 2021,
after that survey, so its plan and levels are estimates. See source.json.
"""
from math import atan2, cos, hypot, pi, sin
from art import (along, brick, curtain, display, glass, lit, metal, rectangle, seats, turf)

PLACE = dict(
    name="Rice-Eccles Stadium",
    at=[-111.84882979, 40.75997432],
    angle=0,
    group="stadium",
    order=1,
    detail=62,
    view=[-6, -14, 14, 17.05, 50, 222],
    anchor=[0, 0, 58],
    replace=[],
)

BENCH = seats("b4b8bc")
RED = seats("b8323c")
CONCRETE = "c4c1ba"
SHADE = "85868a"
WHITE = metal("e4e6e6")
STEEL = metal("d6d9da")
PANEL = metal("aeb3b7")
CRIMSON = "a3242f"
BRICK = brick("9c4f3e")
RIBBON = display("c4303a")
LAMP = lit("fff6e2")

# Height above the field against distance back from the front row.
SIDE = [(0, 2.0), (6, 4.0), (10, 5.4), (18, 8.8), (26, 12.4), (34, 16.5), (44, 22.0), (56, 27.4)]
END = [(0, 1.5), (6, 2.9), (14, 5.9), (22, 9.4), (30, 12.9), (35.2, 14.2)]


def level(profile, d):
    for (a, p), (b, q) in zip(profile, profile[1:]):
        if d <= b:
            return p+(q-p)*max(0, d-a)/(b-a)
    return profile[-1][1]


# The map's 32 m terrain grid cannot follow the sunken field and rises 3.9 m
# above it at the north-east corner. Lift the turf clear and shorten the lowest
# rows to suit. Everything 12 m or more above the field keeps its real height.
LIFT, KEEP = 3.6, 12.0


def raised(m, draw):
    start, wires = len(m.faces), len(m.wires)
    draw(m)
    up = lambda p: (*p[:2], LIFT+p[2]*(KEEP-LIFT)/KEEP) if 0 <= p[2] < KEEP else p
    m.faces[start:] = [(up(a), up(b), up(c), paint) for a, b, c, paint in m.faces[start:]]
    m.wires[wires:] = [(up(a), up(b), w, paint) for a, b, w, paint in m.wires[wires:]]


def station(front, rear, profile, top):
    """A radial line of seating: where it starts, ends, and its height between."""
    depth = hypot(rear[0]-front[0], rear[1]-front[1])
    miss = top-level(profile, depth)
    return lambda t: (*along(front, rear, t), level(profile, t*depth)+t*miss)


def deck(m, a, b, paint, *, rows=18, coarse=4, grade=-3, wall=.45, aisles=1, portal=None):
    """Seating between two stations, clockwise round the bowl, over open framing."""
    n = rows if m.detail else coarse
    for i in range(n):
        p, q, r, s = a(i/n), b(i/n), b((i+1)/n), a((i+1)/n)
        if m.detail:
            up, vp = r[2], s[2]
            m.quad(p, q, (*q[:2], up), (*p[:2], vp), CONCRETE)
            m.quad((*p[:2], vp), (*q[:2], up), r, s, paint)
        else:
            m.quad(p, q, r, s, paint)
    p, q, r, s = a(0), b(0), b(1), a(1)
    m.quad((*p[:2], grade), (*q[:2], grade), q, p, CONCRETE)
    lip = 1.5
    low = lambda v, k: (v[0], v[1], v[2]-k)
    m.quad(low(r, lip), low(s, lip), s, r, WHITE)
    u, v = a(wall), b(wall)
    m.quad(low(u, 1.3), low(s, lip), low(r, lip), low(v, 1.3), SHADE)
    m.quad((*v[:2], grade), (*u[:2], grade), low(u, 1.3), low(v, 1.3), PANEL)
    if not m.detail:
        return
    m.rail([(*s[:2], s[2]+1.2), (*r[:2], r[2]+1.2)], .07, WHITE, 3)
    width = hypot(s[0]-p[0], s[1]-p[1])
    for k in range(aisles):
        c = k/aisles
        for i in range(0, n, 3):
            j = min(n, i+3)
            def mark(t, off):
                e, f = a(t), b(t)
                w = max(.01, hypot(e[0]-f[0], e[1]-f[1]))
                x, y, z = along(e, f, min(1, c+off/w))
                return x, y, z+width/n*.52+.12
            m.quad(mark(i/n, 0), mark(i/n, .62), mark(j/n, .62), mark(j/n, 0), "d2d1cc")
    if portal:
        for k in range(aisles):
            e, f = along(a(portal), b(portal), (k+.5)/aisles), along(a(portal+.07), b(portal+.07), (k+.5)/aisles)
            ang = pi/2+atan2(f[1]-e[1], f[0]-e[0])
            m.box(*along(e, f, .5)[:2], e[2]-.4, 2.5, 3.0, 2.3, "d3d2cc", ang, bottom=False)
            m.box(*along(e, f, -.02)[:2], e[2]+.3, 1.9, .3, 1.5, "33363b", ang, bottom=False)


def endwall(m, s, t0, t1, grade, flip):
    """The cut end of a stand, down to the ground."""
    for i in range(4):
        p, q = s(t0+(t1-t0)*i/4), s(t0+(t1-t0)*(i+1)/4)
        f = [(*p[:2], grade), (*q[:2], grade), q, p]
        m.quad(*(f[::-1] if flip else f), CONCRETE)


def football(m):
    """Regulation gridiron. Posts are 110 m apart in the survey."""
    z = .32
    m.box(0, .8, -1.2, 70.8, 123, z+1.12, "3f7b45", top=turf("3f7b45"), bottom=False)
    for i in range(10):
        m.cap(rectangle(0, (i-4.5)*9.144, 48.77, 9.144), z, turf("4a8a4d" if i % 2 else "43814a"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.29, 48.77, 9.14), z, turf("b93038"))
        m.cap(rectangle(s*25.3, 0, 1.8, 113.3), z+.02, "f3f1ea")
        m.cap(rectangle(0, s*55.75, 48.8, 1.8), z+.02, "f3f1ea")
        m.column(0, s*56.5, z, .2, 3, "f0cf50", 6)
        m.beam((0, s*56.5, z+2.9), (0, s*54.9, z+3.1), .14, "f0cf50", 4)
        m.beam((-2.82, s*54.9, z+3.1), (2.82, s*54.9, z+3.1), .12, "f0cf50", 4)
        for x in (-2.82, 2.82):
            m.wire((x, s*54.9, z+3.1), (x, s*54.9, z+12.2), .09, "f0cf50")
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            m.cap(rectangle(0, j*4.572, 48.77, .3), z+.05, "f3f1ea")
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .6, .16), z+.05, "f3f1ea")


# Rear wall of the west tower, a shallow arc in the lidar.
def bow(y):
    return -105.3+.0025*y*y


def bowl(m):
    w = SIDE
    # Clockwise: south-west cut, west side, north end, east side, south-east cut.
    def side(s):
        return [((s*38.5, -65), (s*81, -92)), ((s*35.8, -58), (s*87.3, -78)),
                ((s*35.4, -48), (s*91.4, -57)), ((s*35.4, -27 if s > 0 else -36), (s*91.4, -29 if s > 0 else -39)),
                ((s*35.4, 0), (s*91.4, 0)), ((s*35.4, 36), (s*91.4, 39)),
                ((s*35.4, 49), (s*91.4, 57)), ((s*35, 53.5), (s*87.2, 78)),
                ((s*34.2, 56), (s*80.7, 91.2))]
    def red(i):
        return i in (3, 4)
    west = [station(f, r, w, 27.4) for f, r in side(-1)]
    east = [station(f, r, w, 27.4) for f, r in side(1)]
    for i, (a, b) in enumerate(zip(west, west[1:])):
        deck(m, a, b, RED if red(i) else BENCH, aisles=(2, 3, 1, 3, 3, 1, 3, 2)[i], portal=.43)
    for i, (a, b) in enumerate(zip(east, east[1:])):
        deck(m, b, a, RED if red(i) else BENCH, grade=-1, aisles=(2, 3, 2, 3, 3, 1, 3, 2)[i], portal=.43)
    # The rear line folds twice at each north corner before the low north stand.
    def corner(s):
        return [station((s*34.2, 56), (s*80.7, 91.2), w, 27.4),
                station((s*33.4, 58), (s*67.6, 83.4), w, 20.9),
                station((s*32, 60), (s*53, 97.4), w, 20.6),
                station((s*30, 61.4), (s*47.2, 91.4), END, 14.4),
                station((s*26, 62.3), (s*39, 95.7), END, 14.2),
                station((s*17, 62.6), (s*24, 97.5), END, 14.2)]
    nw, ne = corner(-1), corner(1)
    ring = nw+[station((0, 62.6), (0, 97.8), END, 14.2)]+ne[::-1]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        north = 3 <= i <= 8
        deck(m, a, b, BENCH, rows=15, grade=-1, wall=.8 if north else .55, aisles=1 if i in (2, 9) else 2,
             portal=.5 if north else None)
        if north:
            p, q = a(1), b(1)      # tall screen behind the last row
            m.quad((*p[:2], 14), (*q[:2], 14), (*q[:2], 17.7), (*p[:2], 17.7), PANEL)
            m.quad((*q[:2], 14), (*p[:2], 14), (*p[:2], 17.7), (*q[:2], 17.7), PANEL)
    # The tall ends of the side stands show above the north corner blocks.
    for s in (-1, 1):
        endwall(m, west[0] if s < 0 else east[0], 0, .4, -2, s > 0)
        c = -s*pi*.265
        x, y = s*58.5, 89.0
        m.box(x, y, 19.4, 12.4, 1.1, 7.3, PANEL, c)
        for k in (-4, 4):
            m.column(x+k*cos(c), y+k*sin(c), 12, .3, 8, STEEL, 6, cap=False)
    return west, east, ring


def frame(m, west, east, ring):
    """White steel columns and raking braces below the outside edge."""
    for line, s, ground in ((west, -1, 0), (east, 1, 6)):
        for i, (a, b) in enumerate(zip(line, line[1:])):
            if s < 0 and 2 <= i <= 5:
                continue
            n = 3 if i in (1, 6) else 2 if i in (0, 7) else 3 if s > 0 and i in (3, 4) else 1
            for k in range(n):
                t = (k+.5)/n
                p, q = along(a(.95), b(.95), t), along(a(.62), b(.62), t)
                m.column(p[0], p[1], ground, .42, p[2]-1.6-ground, STEEL, 6 if m.detail else 4, cap=False)
                if m.detail:
                    m.beam((p[0], p[1], ground+3), (q[0], q[1], q[2]-1.6), .27, STEEL, 4)
    if m.detail:
        for a, b in zip(ring[3:9], ring[4:10]):
            for t in (.25, .75):
                p = along(a(.97), b(.97), t)
                m.column(p[0], p[1], 3, .32, p[2]-4.4, STEEL, 6, cap=False)


def tower(m):
    ys = [57.2, 42, 21, 0, -21, -42, -57.2]
    plan = [(bow(y), y) for y in ys]+[(-88.2, -57.2), (-88.2, -42), (-82.6, -42), (-82.6, 42), (-88.2, 42), (-88.2, 57.2)]
    base, top = 31.6, 46.3
    m.prism(plan, base, top, metal("d9dcdc"), "d3d5d3", bottom=True)
    pane = curtain("354a5a")
    walls = m.walls(plan)
    # West: a long bowed window wall with thin pale floor lines.
    for w in walls[1:5]:
        w.panel(w.length/2, 32.9, w.length, 12.0, pane, .08)
        for z in ((34.6, 36.2, 38.9, 40.7, 43.1) if m.detail else (36.2, 40.7)):
            w.panel(w.length/2, z, w.length, .34, WHITE, .2)
        if m.detail:
            for k in range(10):
                w.panel(w.length*(k+.5)/10, 32.9, .16, 12, WHITE, .16)
        w.box(w.length/2, 45.3, w.length, .9, 1.0, WHITE, .45)
        w.box(w.length/2, 31.6, w.length, .7, 1.2, WHITE, .35)
    # East: press and suite windows overlooking the field, below the light banks.
    e = walls[9]
    for z, h in ((32.7, 2.7), (37.0, 2.2), (41.0, 2.6)):
        e.panel(e.length/2, z, e.length-2, h, pane, .08)
        if m.detail:
            for k in range(1, 24):
                e.panel(e.length*k/24, z, .2, h, WHITE, .14)
    e.panel(e.length*.30, 40.6, 22, 3.6, WHITE, .2)       # unlettered pale panels
    e.panel(e.length*.72, 36.6, 26, 3.2, WHITE, .2)
    e.box(e.length/2, 45.5, e.length, 1.2, .8, WHITE, .6)
    for i in (7, 11):
        w = walls[i]
        for z in (33.2, 37.2, 41.2):
            w.panel(w.length*(.72 if i == 7 else .28), z, 5.8, 1.7, glass("3a4a57"), .08)
    # Open club seats tucked under the windows.
    m.box(-84.9, 0, 28.3, 4.4, 84, .6, WHITE)
    m.quad((-82.8, -41.5, 29.0), (-82.8, 41.5, 29.0), (-86.8, 41.5, 31.1), (-86.8, -41.5, 31.1), RED)
    m.box(-88.0, 0, 27, 2.2, 84, 4.6, glass("3a4650"))
    # Two brick shafts bracket the glass and rise ten metres above its roof.
    for s in (-1, 1):
        v = [(-93.1, s*44.8), (-100.9, s*44.8), (-97.4, s*59.7), (-93.1, s*59.7)]
        m.prism(v if s < 0 else v[::-1], -1, 56.8, BRICK, "a5988f")
    # Braced frame carrying the tower over the west concourse.
    posts = [-42, -33.6, -25.2, -16.8, -8.4, 0, 8.4, 16.8, 25.2, 33.6, 42]
    for y in posts:
        x = bow(y)+1.0
        m.column(x, y, 1, .5, 30.6, WHITE, 6 if m.detail else 4, cap=False)
        m.beam((x, y, 24), (-88, y, 31), .3, WHITE, 4)
    for i, (a, b) in enumerate(zip(posts, posts[1:])):
        A, B = bow(a)+1.0, bow(b)+1.0
        if i % 2:
            a, b, A, B = b, a, B, A
        m.beam((A, a, 13), (B, b, 28), .3, WHITE, 4)
        if m.detail:
            m.beam((A, a, 13), (B, b, 3), .26, WHITE, 4)
        m.beam((A, a, 28.4), (B, b, 28.4), .28, WHITE, 4)
        m.beam((A, a, 13), (B, b, 13), .28, WHITE, 4)
    m.box(-94, 0, 1, 7, 84, 9, PANEL, bottom=False)       # concourse rooms behind the frame


def bank(m, x, y, foot, low, top, back, s):
    """Long floodlight rack on a braced frame. s points away from the field."""
    face = (top-low)/3
    m.box(x, y, low, .5, 12.6, top-low, metal("7d868d"))
    n = 10 if m.detail else 2
    front = m.wall((x-s*.25, y+s*6.1), (x-s*.25, y-s*6.1))
    for i in range(3):
        front.row(n, low+face*i+.25, face*.62, 12.2/n*(.72 if m.detail else .95), LAMP, out=.12)
    for k in (-3.9, 3.9):
        m.beam((x+s*.4, y+k, foot), (x+s*.3, y+k, low+.6), .24, STEEL, 5)
        m.beam((back, y+k, foot), (x+s*.3, y+k, low+1.4), .24, STEEL, 5)
        m.beam((x+s*.4, y+k, foot+.3), (back, y+k, foot+.3), .2, STEEL, 4)
    m.beam((back, y-3.9, foot+.3), (back, y+3.9, foot+.3), .2, STEEL, 4)
    m.light(x-s*1.5, y, (low+top)/2, 24, "fff1d4", True)


def mast(m, x, y, z, h):
    m.column(x, y, z, .24, h, STEEL, 6 if m.detail else 4, .15)
    m.box(x, y, z+h-.9, 1.3, 1.3, 1.0, "4a4f55")


def lights(m):
    for y in (37.7, -.4, -38.7):
        bank(m, -82.0, y, 46.3, 50.1, 54.3, -87.7, -1)
        bank(m, 81.5, y, 24.0, 32.0, 36.3, 88.8, 1)
        m.light(-45, y, 12, 40, "fff0d2")
        m.light(45, y, 12, 40, "fff0d2")
    # Speaker poles round the rim. The count is published, spacing is estimated.
    for s in (-1, 1):
        for x, y, z in ((89.6, -66, 27), (84.6, -84, 27), (73, -101, 26.6), (45, -101, 15), (85.6, 81, 27), (53, 96.6, 20), (30, 97, 14)):
            mast(m, s*x, y, z, 11.5)
    for y in (57, -57):
        mast(m, 91.2, y, 27, 11.5)
    mast(m, 0, 97.9, 14, 11.5)


ARC = [(-54.6, -75.3), (-49, -78.8), (-41, -82.2), (-33, -84.6), (-22, -86.5), (-11, -87.6)]
ARC = ARC+[(0, -88)]+[(-x, y) for x, y in ARC[::-1]]


def south(m):
    """The 2021 closed end: stepped corner decks, premium tiers, clubs and board."""
    rise = [(0, 9.6), (40, 31.6)]
    def pair(s, f, g, r, q, top, end=None):
        a, b = station((s*f[0], f[1]), (s*r[0], r[1]), rise, top), station((s*g[0], g[1]), (s*q[0], q[1]), rise, end or top)
        return (b, a) if s < 0 else (a, b)
    f = ARC[::-1][:7]
    blocks = [(f[0], f[1], (81, -92), (72.5, -102.5), 27.4, BENCH, 2),
              (f[1], f[2], (68.6, -99.6), (56.8, -107), 23.0, BENCH, 2),
              (f[2], f[3], (52.6, -99.4), (39.8, -100.2), 18.6, RED, 1),
              (f[3], f[4], (37.4, -95.4), (24.8, -97.9), 15.5, RED, 1),
              (f[4], f[5], (24.8, -97.9), (12.4, -99.1), 15.5, RED, 1),
              (f[5], f[6], (12.4, -99.1), (0, -99.5), 15.5, RED, 1)]
    for s in (-1, 1):
        for i, (a, b, r, q, top, paint, n) in enumerate(blocks):
            u, v = pair(s, a, b, r, q, top)
            deck(m, u, v, paint, rows=11 if i < 3 else 7, coarse=1, grade=8.2, wall=.5, aisles=n,
                 portal=.62 if i < 2 else None)
            if i < 3:       # exposed step down to the next block
                w = v if s > 0 else u
                p, q = w(.45), w(1)
                g = [(*p[:2], 8), (*q[:2], 8), q, p]
                m.quad(*g, PANEL)
                m.quad(*g[::-1], PANEL)
            if i < 2:
                for t in (.1, .9):
                    x, y, z = along(u(.93), v(.93), t)
                    m.column(x, y, -1, .42, z-.5, STEEL, 6 if m.detail else 4, cap=False)
                    if m.detail:
                        k = along(u(.6), v(.6), t)
                        m.beam((x, y, 5), (k[0], k[1], k[2]-1.5), .27, STEEL, 4)
    # Ribbon display, recessed suites and loges follow one curve across the end.
    shift = lambda d: [(x*(1+d*.003), y-d) for x, y in ARC]
    back, loge, foot = shift(3), shift(-1.2), shift(-6.8)
    for i in range(len(ARC)-1):
        a, b = ARC[i+1], ARC[i]           # west is to the right, facing the field
        c, d = back[i+1], back[i]
        def face(p, q, z, h, paint):
            m.quad((*p, z), (*q, z), (*q, h), (*p, h), paint)
        a1, b1 = (a[0], a[1]+.12), (b[0], b[1]+.12)
        face(a1, b1, 8.4, 9.7, RIBBON)
        m.quad((*b, 8.4), (*a, 8.4), (*c, 8.4), (*d, 8.4), SHADE)
        face(c, d, 5.8, 8.4, curtain("4a5a66"))
        e, g = loge[i+1], loge[i]
        h, k = foot[i+1], foot[i]
        m.quad((*c, 5.8), (*d, 5.8), (*g, 5.8), (*e, 5.8), CONCRETE)
        if abs(a[0]+b[0])/2 < 28:
            continue
        m.quad((*k, 3.6), (*h, 3.6), (*e, 5.8), (*g, 5.8), RED)
        face(h, k, 0, 3.6, glass("3b444d"))
        face((h[0], h[1]+.1), (k[0], k[1]+.1), 2.9, 3.9, WHITE)
    # Service apron below the raised tiers, level with the field.
    m.box(0, -76, -1.2, 88, 31, 1.45, "8d9294", bottom=False)
    # Aluminium benches reach the field either side of the team tunnel.
    def benches(x0, x1, y0, y1, z0, z1, n):
        n = n if m.detail else 1
        for i in range(n):
            y, v = y0+(y1-y0)*i/n, y0+(y1-y0)*(i+1)/n
            z, h = z0+(z1-z0)*i/n, z0+(z1-z0)*(i+1)/n
            if m.detail:
                m.quad((x1, y, z), (x0, y, z), (x0, y, h), (x1, y, h), CONCRETE)
                z = h
            m.quad((x1, y, z), (x0, y, z), (x0, v, h), (x1, v, h), BENCH)
        m.quad((x1, y0, -1), (x0, y0, -1), (x0, y0, z0), (x1, y0, z0), CRIMSON)
        for x, flip in ((x0, True), (x1, False)):
            g = [(x, y1, -1), (x, y0, -1), (x, y0, z0), (x, y1, z1)]
            m.quad(*(g[::-1] if not flip else g), CONCRETE)
            m.quad(*(g if not flip else g[::-1]), CONCRETE)
    benches(-28, -4.6, -62.2, -80, 1.2, 5.8, 14)
    benches(4.6, 28, -62.2, -80, 1.2, 5.8, 14)
    benches(-4.6, 4.6, -69, -80, 4.4, 5.8, 5)
    m.cap([(-28, -86.5), (28, -86.5), (28, -80), (-28, -80)], 5.78, CONCRETE)
    m.box(0, -69.2, -.6, 9.2, .3, 3.9, "2d3035", bottom=False)
    m.box(0, -67.6, 3.4, 9.6, 3.4, 1.1, CRIMSON)
    # Two offset, gently curved club floors form the south front.
    def mirror(points):
        return points+[(-x, y) for x, y in points[::-1] if x]
    lower = mirror([(0, -125.6), (20, -123.8), (36, -118.5), (48, -111), (56, -100), (42, -89), (22, -92), (0, -93)])
    upper = mirror([(0, -120.6), (18, -119), (33, -114), (44, -106.5), (41, -101), (25, -99.4), (0, -101)])
    lower, upper = [turn(p) for p in (lower, upper)]
    outer = lambda ring: [w for w in m.walls(ring) if (w.a[1]+w.b[1])/2 < -104 and w.b[0] > w.a[0]]
    m.prism(lower, -1, 9.4, PANEL, "c9c8c3")
    m.prism(upper, 9.4, 18.9, PANEL, cap=False)
    for w in outer(lower):
        w.panel(w.length/2, 3.4, w.length, 2.3, glass("3b4751"), .06)
        w.box(w.length/2, 8.5, w.length, .5, .9, "d8dadb", .25)
        if m.detail:
            m.rail([w.pt(0, 10.5, 0), w.pt(w.length, 10.5, 0)], .07, WHITE, 3)
            for k in range(6):
                w.panel(w.length*k/6, 3.4, .3, 2.3, PANEL, .12)
                m.wire(w.pt(w.length*k/6, 9.4), w.pt(w.length*k/6, 10.5), .05, WHITE)
    for w in outer(upper):
        w.panel(w.length/2, 12.6, w.length, 3.6, curtain("50636f"), .06)
        if m.detail:
            for k in range(6):
                w.panel(w.length*k/6, 12.6, .22, 3.6, WHITE, .12)
    # Terrace rooms look north beneath a thin overhanging roof.
    for a, b in (((41, -101), (25, -99.4)), ((25, -99.4), (0, -101)), ((0, -101), (-25, -99.4)), ((-25, -99.4), (-41, -101))):
        w = m.wall(a, b)
        w.panel(w.length/2, 15.7, w.length, 2.9, curtain("485a66"), .08)
    roof = turn(mirror([(0, -121.8), (18.6, -120.2), (34, -115), (46, -107), (42.6, -98.2), (25, -96.4), (0, -97.2)]))
    m.prism(roof, 18.9, 20.1, metal("8c9297"), "d2d3d0", bottom=True)
    # Published board size: 36 m wide and 27.1 m high. No lettering or marks.
    y, z = -103, 17
    m.box(0, y, z, 36, 2.6, 27.1, metal("c3c7ca"))
    m.box(0, y, 40.9, 36.3, 2.9, 3.35, CRIMSON)
    m.wall((17.4, y+1.3), (-17.4, y+1.3)).panel(17.4, 20.8, 34.8, 20, "26282c", .06)
    m.wall((15.5, y+1.3), (-15.5, y+1.3)).panel(15.5, 22.4, 31, 17.6, display("a83640"), .16)
    m.wall((17.4, y+1.3), (-17.4, y+1.3)).panel(17.4, 20.9, 34.8, 1.1, RIBBON, .16)
    for s in (-1, 1):
        m.light(s*22, -122, 7, 15, "ffd7a2")
        m.light(s*20, -78, 9, 17, "ffe3bd")


def turn(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    return ring if area > 0 else ring[::-1]


def build(m):
    raised(m, football)
    lines = []
    raised(m, lambda m: lines.extend(bowl(m)))
    frame(m, *lines)
    raised(m, south)
    tower(m)
    lights(m)
    # Brick lift shaft standing off the north-east corner of the east stand.
    m.box(96.3, 60.6, 8, 13.4, 4.2, 30.3, BRICK, 1.25, top="b5aba2", bottom=False)
    m.box(92.6, 58.5, 25.2, 4.5, 3.2, .8, WHITE)
