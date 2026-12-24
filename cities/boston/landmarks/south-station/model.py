"""South Station. The 1899 granite headhouse on Dewey Square, the 2025 glass
tower standing over its concourse, the new podium and roof garden, and the
1995 bus terminal behind. One connected building above the train platforms.

Boston's survey has the station in a low vertical datum and the tower in
another. Both are moved here to a street level of 4.5 m, so station heights
drop 7.2 m and tower heights drop 2.9 m. Plan coordinates are east and north.
"""
from math import cos, sin, radians, pi, tau
from art import (ashlar, brick, curtain, glass, rectangle,
                 turf, warm, washed, window, edges)

SITE = [(-6, -82), (30, 14), (37, 26), (36, 30), (24, 36), (54, 100), (22, 124),
        (-6, 139), (-34, 137), (-56, 108), (-72, 62), (-124, -80), (-146, -146),
        (-156, -204), (-46, -173), (-27, -117)]

PLACE = dict(name="South Station", at=[-71.0549421, 42.3510434], angle=0,
             group="transit", order=21, view=[-22, 95, 84, 16.7, 59, 159],
             anchor=[-25, 128, 46], detail=80, frame=420,
             replace=[SITE], clear=[SITE])

GRANITE = ashlar("bd9f8e")
ROUGH = ashlar("a98a7a")
TRIM = "cdb3a2"
SHADE = "967768"
TAN = brick("a5795d")
SASH = "35545a"
PANE = glass("3d5866")
ROOM = window("ffd08a")
ROOF = "6e7275"
DARKROOF = "565c61"
MEMBRANE = "d3d5d2"
SKY = curtain("6f97bc")
CROWNSKY = curtain("80a6c8")
LINE = "4f6f8d"
SILVER = "aeb5b8"
PANEL = "a3aaac"
JOINT = "7f888b"
PRECAST = ashlar("bba595")
VOUSSOIR = "9c8473"
VAULT = warm("e2b884")
CONCRETE = "aba9a2"
VOID = "2f3840"
GREENGLASS = glass("48696a")
PAVE = "cfc8ba"
PLANT = "5b7d49"

AX = radians(-20.3)
CX, CY, R = -12.7, 98.2, 39.1
MID = 108.4


def P(u, v):
    """The track grid. V runs north along the platforms."""
    return (u*cos(AX)-v*sin(AX), u*sin(AX)+v*cos(AX))


def grid(u0, v0, u1, v1):
    return [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]


def F(d, r=R):
    """A point on the curved front, d degrees clockwise from the clock."""
    a = radians(MID-d)
    return (CX+r*cos(a), CY+r*sin(a))


def busy(i, j, k=0):
    return (i*37+j*61+k*23+i*j*7) % 11 < 3


def strip(m, a, b, z, h, tint, out=.06):
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, h, tint, out)


# Headhouse -----------------------------------------------------------------

def triple(m, w, s, i, brickwork=True):
    """Three stacked floors, each with three sashes, between granite piers."""
    if brickwork:
        w.panel(s, 11.7, 4.7, 11.1, TAN, .05)
    if not m.detail:
        w.panel(s, 12.1, 4.1, 10.2, PANE, .09)
    for j in range(3):
        z = 12.1+j*3.6
        for k in (-1, 0, 1):
            on = busy(i, j, k)
            if m.detail:
                w.panel(s+k*1.45, z, 1.18, 2.85, SASH, .1)
                w.panel(s+k*1.45, z+.12, .98, 1.22, ROOM if on else PANE, .14)
                w.panel(s+k*1.45, z+1.47, .98, 1.24, ROOM if on else PANE, .14)
            elif on:
                w.panel(s+k*1.45, z+.1, 1.0, 2.6, ROOM, .14)
        if m.detail:
            w.box(s, z-.24, 4.6, .3, .22, TRIM, .1)


def footing(m, w, s, i, arched):
    """The rusticated two-storey base."""
    if arched:
        w.arch(s, .5, 4.5, 8.1, TRIM, .07, 10 if m.detail else 5)
        w.arch(s, .5, 3.7, 7.6, PANE, .12, 10 if m.detail else 5)
        w.panel(s, .5, 3.7, 2.6, ROOM if i % 3 == 0 else PANE, .17)
        w.panel(s, 4.0, 3.7, .5, SASH, .2)
        return
    for k in (-1, 1):
        on = busy(i, 5, k)
        w.panel(s+k*1.4, 6.9, 1.55, 2.4, ROOM if on else PANE, .1)
        w.panel(s+k*1.4, .8, 1.9, 3.6, warm("cf9a5e") if i % 2 else PANE, .1)
        if m.detail:
            w.box(s+k*1.4, 6.65, 1.9, .3, .25, TRIM, .1)
            a, b = s+k*1.4-1.05, s+k*1.4+1.05
            m.quad(w.pt(a, 3.8, 1.1), w.pt(b, 3.8, 1.1), w.pt(b, 4.6, .15),
                   w.pt(a, 4.6, .15), "a8393a")


def wing(m, a, b, n, arches, seed, flat=False):
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        triple(m, w, s, i+seed)
        footing(m, w, s, i+seed, i in arches)
        if m.detail and i:
            w.panel(step*i, 11.6, 1.0, 11.2, TRIM, .07)
    if m.detail:
        for z in (1.4, 2.8, 4.2, 5.6, 7.0, 8.4, 9.8):
            w.panel(w.length/2, z, w.length, .07, SHADE, .04)


def eagle(m, x, y, z):
    """A simple silhouette for the 1899 roof sculpture."""
    s = "a89685"
    m.column(x, y, z, .85, .7, s, 8, .6)
    m.ellipsoid(x, y, z+1.75, .55, .5, 1.15, s, 8, 5)
    m.ellipsoid(x+.12, y+.3, z+3.0, .28, .36, .36, s, 7, 4)
    ax = radians(MID-90)
    for k in (-1, 1):
        def q(u, h): return (x+u*k*cos(ax), y+u*k*sin(ax), z+h)
        pts = [q(.35, .9), q(1.15, .7), q(1.45, 2.7), q(.55, 2.4)]
        m.quad(*pts, s)
        m.quad(*pts[::-1], s)


def clock_gable(m):
    a, b = F(10.7, R+1.75), F(-10.7, R+1.75)
    w = m.wall(a, b)
    c = w.length/2
    depth = 2.6
    # Shoulders, clock block and the curved top follow the survey's profile.
    for s, z, wide, h in ((c, 29.4, 14.9, 1.2), (c, 30.6, 10.6, 6.9)):
        w.box(s, z, wide, depth, h, GRANITE, -depth/2, TRIM)
    w.box(c, 37.3, 11.2, depth+.5, .45, TRIM, -depth/2)
    n = 10 if m.detail else 6
    arc = [(c+4.0*cos(pi*i/n), 37.75+2.3*sin(pi*i/n)) for i in range(n+1)]
    for (s1, z1), (s2, z2) in zip(arc, arc[1:]):
        m.quad(w.pt(s1, z1), w.pt(s2, z2), w.pt(s2, z2, -depth), w.pt(s1, z1, -depth), TRIM)
        m.tri(w.pt(c, 37.75), w.pt(s1, z1), w.pt(s2, z2), GRANITE)
        m.tri(w.pt(c, 37.75, -depth), w.pt(s2, z2, -depth), w.pt(s1, z1, -depth), GRANITE)
    if m.detail:
        w.clock(c, 34.1, 2.05, .16, washed("efe6d0"), "2f3436", 10, 9)
        for k in (-1, 1):
            w.box(c+k*4.4, 30.9, 1.1, .3, 6.1, TRIM, .1)
            pts = [w.pt(c+k*5.3, 30.6, -.3), w.pt(c+k*7.4, 30.6, -.3), w.pt(c+k*5.3, 34.6, -.3)]
            m.tri(*(pts if k > 0 else pts[::-1]), TRIM)
            m.tri(*(pts[::-1] if k > 0 else pts), TRIM)
    else:
        w.panel(c, 32.3, 3.5, 3.5, washed("efe6d0"), .12)
    eagle(m, *w.xy(c, -depth/2), 39.9)
    # The shallow triangular pediment below it.
    p = [w.pt(c-7.6, 26.0, .5), w.pt(c+7.6, 26.0, .5), w.pt(c, 28.9, .5)]
    m.tri(*p, GRANITE)
    m.rail([p[0], p[2], p[1]], .28, TRIM, 5)
    m.quad(p[0], p[2], w.pt(c, 28.9, -1), w.pt(c-7.6, 26, -1), TRIM)
    m.quad(p[2], p[1], w.pt(c+7.6, 26, -1), w.pt(c, 28.9, -1), TRIM)


def ionic(m, x, y, a):
    z, h = 12.0, 10.7
    n = 9 if m.detail else 5
    m.column(x, y, z, .72, h, TRIM, n, .6, cap=False)
    if m.detail:
        m.box(x, y, z-.35, 1.75, 1.75, .5, TRIM, a, bottom=False)
        m.box(x, y, z+h-.75, 1.95, 1.1, .5, SHADE, a)
        m.box(x, y, z+h-.25, 1.75, 1.6, .35, TRIM, a)


def headhouse(m):
    k = 24 if m.detail else 16
    # Counterclockwise from Summer Street round to Atlantic Avenue.
    front = [F(52-104*i/k) for i in range(k+1)]
    inner = [F(52-104*i/k, R-1.35) for i in range(k+1)]
    east = [(38.1, 80.4), (52.1, 99.9)]
    back = [(-68.7, 62.9), (-46.0, 54.4), (-34.8, 88.7), (-30.7, 101.7), (3.1, 111.8),
            (8.3, 108.5), (34.3, 84.2)]
    base = east+front+back
    m.prism(base, -1, 11.2, ROUGH, cap=TRIM)
    m.prism(east+inner+back, 11.2, 28.2, GRANITE, cap=ROOF)
    # Entablature and parapet
    lip = [F(52-104*i/k, R+.35) for i in range(k+1)]
    for p, q in zip(lip, lip[1:]):
        m.quad((*p, 22.7), (*q, 22.7), (*q, 25.4), (*p, 25.4), GRANITE)
    band = lip+inner[::-1]
    m.cap(band, 25.4, TRIM)
    m.cap([p for p in band[::-1]], 22.7, SHADE)
    crown = [F(52-104*i/k, R+.9) for i in range(k+1)]
    m.prism(crown+inner[::-1], 25.4, 26.1, TRIM)
    m.prism([F(52-104*i/k, R-.1) for i in range(k+1)]+inner[::-1], 26.1, 29.4, GRANITE, cap=TRIM)
    outline = east+[front[0]], [front[-1]]+back[:2]
    for path in outline:
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, 10.7, w.length+.5, .8, .6, TRIM, 0)
            w.box(w.length/2, 25.2, w.length+1.0, 1.7, .9, TRIM, -.1)
            w.box(w.length/2, 28.2, w.length, .6, 1.2, GRANITE, -.4, TRIM)
            if m.detail:
                w.box(w.length/2, 23.0, w.length, .5, .35, TRIM, -.05)
    if m.detail:
        for a, b in zip([F(52-104*i/k, R+.35) for i in range(k)], [F(52-104*i/k, R+.35) for i in range(1, k+1)]):
            strip(m, a, b, 10.7, .6, TRIM, .02)
            strip(m, a, b, 24.3, .22, SHADE, .02)
    # Colonnade: solid piers, engaged columns, three floors of windows behind.
    for d0, d1 in ((-52, -46.5), (-27.8, -22.6), (22.6, 27.8), (46.5, 52)):
        w = m.wall(F(d1, R+.1), F(d0, R+.1))
        w.box(w.length/2, 11.2, w.length, 1.5, 11.6, GRANITE, -.75)
        w.box(w.length/2, 26.1, w.length, 1.8, 4.1, GRANITE, -.8, TRIM)
    for d in (30.6, 35.1, 39.6, 44.0, 15.2, 20.3):
        for e in (-1, 1):
            ionic(m, *F(e*d, R-.35), radians(MID-90-e*d))
    for d in (5.4, 9.2):
        for e in (-1, 1):
            ionic(m, *F(e*d, R+1.0), radians(MID-90-e*d))
    w = m.wall(F(10.7, R+1.75), F(-10.7, R+1.75))
    w.box(w.length/2, 22.7, w.length, 2.4, 3.2, GRANITE, -1.2, TRIM)
    w.box(w.length/2, 25.5, w.length+.8, 3.0, .5, TRIM, -1.1)
    w.box(w.length/2, -.5, w.length, 2.6, 11.9, ROUGH, -1.3, TRIM)
    if m.detail:
        w.box(w.length/2, 10.7, w.length+.3, .5, .6, TRIM, 0)
    for i, d in enumerate((-41.8, -37.3, -32.9, -17.8, -13.0, -2.6, 2.6, 0, 13.0, 17.8, 32.9, 37.3, 41.8)):
        w = m.wall(F(d+1.75, R-1.35), F(d-1.75, R-1.35))
        s = w.length/2
        wide = 2.1 if abs(d) != 2.6 else .95
        if not m.detail:
            w.panel(s, 12.1, wide, 10.1, PANE, .07)
        for j in range(3):
            on = busy(i, j, 4)
            z = 12.1+j*3.55
            if m.detail:
                w.panel(s, z-.1, wide+.3, 2.95, SASH, .07)
                w.panel(s, z, wide, 2.7, ROOM if on else PANE, .11)
                w.panel(s, z+1.3, wide, .1, SASH, .15)
            elif on:
                w.panel(s, z, wide, 2.7, ROOM, .11)
    # Three arched entrances and shop windows in the base.
    for d, wide, high, r in ((0, 6.5, 9.4, R+1.75), (-16.6, 5.8, 8.9, R), (16.6, 5.8, 8.9, R)):
        w = m.wall(F(d+5, r), F(d-5, r))
        s = w.length/2
        n = 12 if m.detail else 6
        w.arch(s, 0, wide+1.1, high+.5, TRIM, .12, n)
        w.arch(s, 0, wide, high, glass("35565c"), .17, n)
        w.panel(s, 0, wide, 3.0, warm("dca257"), .22)
        w.panel(s, 3.9, wide, 1.2, SASH, .24)
        if m.detail:
            for q in (-.25, 0, .25):
                w.panel(s+q*wide, 5.1, .14, high-5.9, SASH, .24)
                w.panel(s+q*wide, 0, .16, 3.9, SASH, .26)
            w.box(s, high+.1, .8, .5, 1.1, TRIM, .2)
            m.light(*w.xy(s, 2.2), 3.4, 9, "ffcf8c")
    for i, d in enumerate((-49, -42.5, -36, -29.5, 29.5, 36, 42.5, 49)):
        w = m.wall(F(d+3, R), F(d-3, R))
        footing(m, w, w.length/2, i, False)
    wing(m, east[1], front[0], 8, (), 3)
    wing(m, front[-1], back[0], 8, (2, 5, 6, 7), 14)
    for a, b, seed in ((east[0], east[1], 31), (back[0], back[1], 40)):
        w = m.wall(a, b)
        for i, s in enumerate((w.length*.5,)):
            triple(m, w, s, seed+i)
            footing(m, w, s, seed+i+(seed % 3), True)
        for s in (w.length*.2, w.length*.8):
            triple(m, w, s, seed+int(s), False)
    clock_gable(m)
    if m.detail:
        # Balustrade openings and rooftop rooms, positioned from the survey.
        for e in (-1, 1):
            for d in range(30, 46, 3):
                w = m.wall(F(e*d+1.1, R-.1), F(e*d-1.1, R-.1))
                w.panel(w.length/2, 27.6, w.length, 1.1, SHADE, .05)
        for x, y, w, d, h, a in ((-37, 111, 3.2, 10.5, 1.7, .3), (-2.7, 119, 3, 9.5, 1.7, .33),
                                 (-52.5, 87, 3, 9, 1.8, AX), (-48.5, 71, 10, 3.6, 1.9, AX),
                                 (37, 96.5, 2.4, 5, 2, -.62), (40.5, 95.5, 2.4, 4, 2, -.62)):
            m.box(x, y, 28.1, w, d, h, MEMBRANE, a)
        m.box(15.5, 119.4, 28.1, 7.5, 7, 3.2, "8e8a84", -.62)
        for i in range(6):
            m.box(14+i*3.2, 109-i*2.3, 28.1, 1.6, 1.6, 1.1, "a9adad", -.62)
    # The Atlantic Avenue wing has a pale roof.
    m.prism([(-66.6, 63.7), (-47.2, 56.6), (-36.4, 89.6), (-52.6, 100.2)], 28.0, 28.45, "c9c3b8")
    m.box(-47.2, 106.6, 28.1, 6, 7, 5.4, GRANITE, AX, DARKROOF)
    m.box(-39.6, 125.2, 28.1, 2.2, 2.2, 4.6, GRANITE, .6, TRIM)
    # Low waiting hall inside the crescent
    hall = [(-45.6, 54.9), (37.6, 80.8), (34.3, 84.2), (8.3, 108.5), (3.1, 111.8), (-30.7, 101.7), (-34.8, 88.7)]
    m.prism(hall, 0, 17.2, GREENGLASS, cap=DARKROOF)
    if m.detail:
        w = m.wall(hall[0], hall[1])
        for i in range(17):
            w.panel(w.length*i/16, 0, .3, 17.2, JOINT, .08)
        for i in range(5):
            m.box(-22+i*9, 88+i*2.4, 17.2, 2, 1.4, .9, "9da2a2", .3)


# Tower ---------------------------------------------------------------------

LOW = [(16.5, 26.6), (25.5, 49.9), (17.9, 75.1), (4.2, 84.6), (2.6, 82.9), (-18.6, 76.1),
       (-21.1, 76.8), (-26.8, 61.5), (-18.6, 35.9), (1.8, 21.6), (3.3, 23.2), (14.7, 26.4)]
WAIST = [(14.8, 24.8), (17.4, 47.2), (9.6, 72.5), (1.9, 84.6), (-19.0, 78.2), (-18.6, 63.9),
         (-10.7, 38.8), (4.4, 21.7)]
CROWN = [(13.4, 20.3), (14.5, 46.7), (6.8, 72.0), (-.2, 86.3), (-2.9, 86.35), (-5.5, 86.0), (-8.0, 85.5),
         (-10.3, 84.9), (-12.6, 84.1), (-14.8, 83.0), (-16.6, 81.9), (-18.1, 80.6), (-15.8, 64.7),
         (-7.9, 39.7), (8.1, 18.5)]


def shaft(m, ring, z, top, paint, seed, base):
    """Glass skin with one fine spandrel per floor and unequal mullions."""
    m.sides(ring, z, ring, top, paint)
    if not m.detail:
        for w in m.walls(ring):
            if w.length > 8:
                for q in range(3):
                    w.panel(w.length/2, z+(top-z)*(q+1)/4, w.length, .5, LINE, .1)
        return
    for i, w in enumerate(m.walls(ring)):
        if w.length < 2:
            continue
        n = max(1, round(w.length/3.05))
        for j in range(n if n > 1 else 0):
            w.panel(w.length*(j+.5)/n, z, .12, top-z, LINE, .07)
        f = 0
        h = base
        while h < top-1:
            if h > z:
                w.panel(w.length/2, h, w.length, .26, LINE, .1)
            h += 3.9
            f += 1


def rim(m, ring, z, inset, tint):
    x = sum(p[0] for p in ring)/len(ring)
    y = sum(p[1] for p in ring)/len(ring)
    k = 1-inset/22
    inner = [(x+(a-x)*k, y+(b-y)*k) for a, b in ring]
    m.cap(ring, z, tint, [inner[::-1]])
    return inner


def tower(m):
    # The older footprint of the glass begins above the arched hall.
    m.cap(LOW[::-1], 18.0, "c9b79f")
    m.sides(LOW, 18.0, LOW, 24.4, SILVER)
    shaft(m, LOW, 24.4, 138, SKY, 0, 26)
    shaft(m, WAIST, 24.4, 186.5, SKY, 1, 26)
    shaft(m, CROWN, 24.4, 206, CROWNSKY, 2, 26)
    m.cap(CROWN[::-1], 18.02, "c9b79f")
    m.sides(CROWN, 18.0, CROWN, 24.4, SILVER)
    for ring, z in ((LOW, 138), (WAIST, 186.5)):
        m.cap(ring, z-1.1, ROOF)
        inner = rim(m, ring, z, .7, SILVER)
        m.sides(inner[::-1], z-1.1, inner[::-1], z, "8996a0")
    inner = rim(m, CROWN, 206, 1.7, SILVER)
    m.sides(inner[::-1], 192, inner[::-1], 206, "8996a0")
    m.cap(inner, 192, "9ba3a7")
    if m.detail:
        for w in m.walls(LOW):
            if w.length > 5:
                w.panel(w.length/2, 21.2, w.length, .8, "68747b", .07)
        # Fans and ductwork seen through the open crown.
        for x, y in ((-8, 77), (-6.8, 72), (-4.5, 63)):
            m.box(x, y, 192, 5, 4.4, 4.6, "bfc4c4", AX)
            m.column(x, y, 196.6, 1.7, .5, "4d575d", 10)
        for x, y, w, d in ((5, 47, 6, 7), (-6, 56, 3, 13), (3, 33, 5, 5), (8, 27, 4, 5), (0, 40, 2.4, 9), (4, 61, 4, 6)):
            m.box(x, y, 192, w, d, 3.4, "ccd0ce", AX)
        m.box(-17, 51, 136.9, 3, 17, 2.4, "a5a199", -.31)
        # Louvres near the south tip
        w = m.wall(CROWN[-1], CROWN[0])
        for j in range(9):
            w.panel(w.length/2, 130+j*7.8, w.length*.8, 2.6, "27394a", .12)
    for ring, i in ((CROWN, 0), (CROWN, 3), (CROWN, 11)):
        x, y = ring[i]
        m.light(x, y, 206.4, 5, "ff6053", True)


def parabola(m, w, s, wide, high, fill, out=.1):
    """A parabolic arch, with a stone ring and a softly lit vault behind."""
    n = 14 if m.detail else 8
    for scale, tint, d in ((1.16, VOUSSOIR, out), (1, fill, out+.07), (.62, VOUSSOIR, out+.12), (.52, "8c6a4c", out+.17)):
        if scale < 1 and not m.detail:
            continue
        W, H = wide*scale, high*(1+(scale-1)*.55)
        pts = [w.pt(s+W/2*q, H*(1-abs(q)**2.4), out=d) for q in [1-2*i/n for i in range(n+1)]]
        mid = w.pt(s, 0, d)
        for a, b in zip(pts, pts[1:]):
            m.tri(mid, a, b, tint)


def great_space(m):
    base = [(16.2, 27.2), (25.0, 49.9), (18.2, 73.6), (-25.4, 60.2), (-18.4, 36.3), (1.8, 22.1)]
    m.prism(base, -1, 18, PRECAST, cap=False)
    for i, wide in ((1, 17), (0, 14)):
        w = m.wall(base[i], base[i+1])
        parabola(m, w, w.length*.5, wide, 14.6, VAULT)
        m.light(*w.xy(w.length/2, 3), 5, 14, "ffcf93")
        if m.detail:
            for j in range(1, 7):
                w.panel(w.length/2, j*2.6, w.length, .06, VOUSSOIR, .04)


# Podium --------------------------------------------------------------------

# The east edge is squared to the track grid, within half a metre of the record.
DECK = [P(6.8, -74.1), P(6.8, 28.9), (15.8, 27), (1.8, 21.9), (-18.4, 36.1), (-26, 59.4),
        (-50.2, 51.4), P(-64.9, 30.5), P(-64.9, 0), P(-70, 0), P(-70, -74.1)]
PARK = 31.0


def podium(m):
    # Tracks pass underneath. Set the lower wall back behind the columns.
    m.prism(grid(-84, -73, 5, 28), -1, 7.6, VOID, cap=False)
    m.prism(DECK, 7.6, PARK, PANEL, cap="8d8f8c")
    m.cap(DECK[::-1], 7.6, "474d50")
    south = grid(-85.8, -74.1, -70, 0)
    m.prism(south, 7.6, 29.4, PANEL, cap=MEMBRANE)
    # Glass offices and lobby on Atlantic Avenue.
    glassbox = grid(-86.2, 0, -64.9, 30.6)
    m.prism(glassbox, 7.0, PARK, ashlar("b1a59a"), cap="b9b6ae", bottom=True)
    m.prism(grid(-83.4, 1, -66, 29.5), -1, 7.0, warm("d9b27c"), cap=False)
    a, b = P(-86.2, 30.6), P(-86.2, 0)
    w = m.wall(a, b)
    w.panel(w.length*.44, 8.2, w.length*.86, 19.6, curtain("6d8f9e"), .1)
    n = m.wall(P(-64.9, 30.6), P(-86.2, 30.6))
    n.panel(n.length*.7, 8.2, n.length*.58, 19.6, curtain("6d8f9e"), .1)
    w.box(w.length*.45, 7.0, w.length*.92, 3.4, .5, "b99a78", 1.5, MEMBRANE)
    w.box(w.length*.45, 28.6, w.length*.92, 3, .3, SILVER, 1.2)
    # The stone stair hall above the terrace, with its open steel roof.
    m.prism(grid(-78, 3.8, -65.2, 30.4), PARK, 37.4, ashlar("a89e95"), cap="8c8a85")
    for s in range(1, 8):
        if m.detail:
            w.panel(w.length*s*.86/7.6, 8.2, .16, 19.6, "4b6069", .16)
    if m.detail:
        for j in range(1, 5):
            w.panel(w.length*.44, 8.2+j*3.92, w.length*.86, .22, "4b6069", .15)
            n.panel(n.length*.7, 8.2+j*3.92, n.length*.58, .22, "4b6069", .15)
        for s in range(6):
            w.box(w.length*(.06+s*.15), 0, .5, .5, 7, "d0cbc0", -.6)
            m.light(*w.xy(w.length*(.06+s*.15), 2), 4, 8, "ffd69a")
        m.prism(grid(-75.5, 8, -67.5, 27), 37.4, 38.0, "bfc4c2", cap=MEMBRANE)
        for j in range(5):
            m.box(*P(-71.5, 9.5+j*4), 38.0, 7.4, .4, .4, "5f87a5", AX)
        # Thin roof seams on the white membrane
        for v in range(-66, 0, 11):
            m.box(*P(-78, v), 29.4, 15.4, .3, .12, "b9bcba", AX, bottom=False)
        m.box(*P(-66, -33), PARK, 5.4, 5.8, 2.9, MEMBRANE, AX)
        m.box(*P(-2.5, -52), PARK, 3, 7.5, 2.6, MEMBRANE, AX)
    # Louvred garage walls. One vertical rhythm on all exposed faces.
    walls = [m.wall(P(-85.8, 0), P(-85.8, -74.1)), m.wall(P(-85.8, -74.1), P(6.8, -74.1)),
             m.wall(P(6.8, -74.1), P(6.8, 28.9))]
    for i, q in enumerate(walls):
        z0 = 19.4 if i == 1 else 9.4
        levels = 3 if i == 1 else 5
        top = 28.6
        for j in range(levels):
            h = (top-z0)/levels
            q.panel(q.length/2, z0+j*h+.9, q.length-1.8, h-1.6, "59646a", .06)
        if m.detail:
            c = round(q.length/6.2)
            for j in range(c+1):
                q.panel(.5+(q.length-1)*j/c, 7.6 if i != 1 else 18.6, .55, top+1-(7.6 if i != 1 else 18.6), SILVER, .12)
    for i, q in enumerate((walls[0], walls[2])):
        for j in range(8 if m.detail else 4):
            t = (j+.5)/(8 if m.detail else 4)
            q.box(q.length*t, -1, 1.5, 1.5, 8.7, CONCRETE, -.9)
    garden(m)


def oval(cu, cv, ru, rv, n):
    return [P(cu+ru*cos(tau*i/n), cv+rv*sin(tau*i/n)) for i in range(n)]


def garden(m):
    """Roof garden: an oval walk around a lawn, planting beds and a pavilion."""
    z = PARK
    n = 28 if m.detail else 14
    cu, cv = -28.3, -7
    bed = oval(cu, cv-1, 25, 27, n)
    m.cap(bed, z+.12, PLANT)
    m.prism(grid(-46, 16, -28, 34), z, z+.14, PLANT)
    m.cap(oval(cu, cv, 15.4, 20.8, n), z+.24, PAVE)
    m.cap(oval(cu, cv, 12.8, 18.0, n), z+.34, "6f9152")
    m.cap(oval(cu, cv, 10.6, 15.6, n), z+.44, PAVE)
    m.cap(oval(cu, cv+1.6, 8.6, 11.9, n), z+.54, turf("7da355"))
    m.box(*P(cu, cv), z+.56, 1.7, 31, .1, PAVE, AX+.95, bottom=False)
    m.box(*P(cu-9, cv+27), z+.16, 1.8, 18, .12, PAVE, AX+.12, bottom=False)
    m.prism(grid(-6.5, -28, 1.5, 20), z, z+.2, PAVE)
    m.prism(grid(-4, -26, -1, 18), z+.2, z+.7, PLANT)
    pav = [(-24.5, 35.8), (-19.3, 36.9), (-25.8, 58.6), (-51.5, 50.2), (-53.4, 37.6), (-27.3, 45.2)]
    m.prism(pav, z+4.0, z+4.7, "42484b", cap="6b7667", bottom=True)
    core = [(-25.4, 38.5), (-21.6, 39.2), (-26.8, 56.4), (-49.6, 49.0), (-51.4, 40.0), (-28.2, 46.8)]
    m.prism(core, z, z+4.0, warm("a77f52"), cap=False)
    if not m.detail:
        return
    for a, b in edges(core):
        w = m.wall(a, b)
        c = max(1, round(w.length/3.2))
        for i in range(c):
            w.panel(w.length*(i+.5)/c, z+.1, w.length/c-.35, 3.7, glass("4b6163"), .06) if i % 3 else None
            w.panel(w.length*i/c, z, .22, 4, "33393c", .1)
    for i in range(15):
        a = tau*(i+.3)/15
        if 4 <= i <= 5 or i == 12:
            continue
        m.tree(*P(cu+14.3*cos(a), cv+19.4*sin(a)), z+.4, 5.2+(i*7) % 3*.6, "birch")
    for i in range(10):
        a = tau*(i+.5)/10
        m.tree(*P(cu+20.5*cos(a), cv-1+24*sin(a)), z+.2, 4.4+(i*5) % 3*.5, "birch")
    for i in range(6):
        m.tree(*P(-2.5, -23+i*7.6), z+.7, 5.2, "birch")
    for i in range(10):
        a = tau*i/10
        m.light(*P(cu+11.8*cos(a), cv+16.9*sin(a)), z+1, 4.4, "ffd392", True)
    # Low rail at the terrace edge
    for a, b in ((P(6.4, -73.6), P(6.4, 27)), (P(-69, -73.6), P(6.4, -73.6))):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .25, 1.05, SILVER, -.1)


# Dorchester Avenue side ----------------------------------------------------

def east_side(m):
    """Raised busway and the long vent housing beside the postal annex."""
    way = grid(7.0, -74.1, 17.4, 21)
    m.prism(way, 16.6, 18.5, CONCRETE, cap="a4a6a2", bottom=True)
    vent = grid(18.0, -57.6, 26.2, 19.4)
    m.prism(vent, 19.5, 25.5, SILVER, cap="c4c9c9", bottom=True)
    n = 8 if m.detail else 4
    for i in range(n):
        v = -54+70*i/(n-1)
        m.box(*P(22.1, v), -1, 1.6, 1.2, 20.5, CONCRETE, AX, top=False)
        if i < n-1:
            m.box(*P(12, v), -1, 1.4, 1.2, 17.6, CONCRETE, AX, top=False)
    for v, r in ((14.5, 2.1), (9.6, 1.1), (5, 2.1), (.2, 1.2), (-4.4, 2.1), (-10.6, 2.1), (-20, 2.1), (-41, 2.1), (-50, 1.3)):
        x, y = P(22.1, v)
        m.column(x, y, 25.5, r+.25, .45, "9aa2a4", 12 if m.detail else 7, cap=False)
        m.column(x, y, 25.5, r, .3, "39444a", 12 if m.detail else 7)
    if m.detail:
        w = m.wall(vent[1], vent[2])
        o = m.wall(vent[3], vent[0])
        for q in (w, o):
            for j in range(13):
                q.panel(q.length*j/12.999+.01, 19.5, .22, 6, JOINT, .06)
        for i in range(9):
            v = -54+i*7.8
            m.beam((*P(6.9, v), 26.5), (*P(18, v+3.4), 24.5), .28, SILVER, 5)


# Bus terminal --------------------------------------------------------------

def cars(m):
    tint = ("d5d7d6", "3c4348", "8a9195", "7d2f2f", "e6e6e2", "32506d", "5a6064")
    k = 0
    for u in (-56.5, -51, -34, -28.5, -12):
        for v in range(-168, -100, 3):
            k += 1
            if (k*13) % 17 < 6 or (u < -60 and v < -160) or (u > -40 and v < -150):
                continue
            m.box(*P(u, v), 18.6, 4.4, 1.8, 1.35, tint[(k*5) % 7], AX, bottom=False)


def terminal(m):
    deck = [(-19.4, -71.6), (-7.2, -75.6), (-18.1, -105.3), (-34.4, -111.6), (-51.4, -157.5), (-47.1, -159),
            (-51.5, -171), (-122, -193.4), (-138.6, -198.2), (-148.5, -201.8), (-138.4, -171.2),
            (-134.4, -160.3), (-121.6, -125.6), (-126.9, -123.6), (-117.7, -99), (-109, -83.5), (-97.9, -87.6), (-83.4, -48.2)]
    plan = deck[::-1]  # counterclockwise
    m.prism(plan, 7.0, 18.5, CONCRETE, cap="7f8385")
    m.cap(deck, 7.0, "454b4e")
    m.prism([(x*.965-2.5, y*.965-4) for x, y in plan], -1, 7, VOID, cap=False)
    # Ramp and driveway shelf outside the main frame, west and east.
    m.prism([(-150, -202.9), (-138.6, -198.2), (-129.8, -174.3), (-133.4, -160.6), (-137.5, -152.5)], 5.5, 12.6, CONCRETE, cap="8b8f90", bottom=True)
    m.prism([(-51.4, -157.5), (-47.1, -159), (-51.2, -173), (-44.4, -175.6), (-22.7, -116.5), (-30.3, -113.7), (-34.4, -111.6)], 13.5, 16.9, CONCRETE, cap="8b8f90", bottom=True)
    if m.detail:
        for t in (.12, .4, .7, .95):
            m.box(-26-20*t, -119-54*t, -1, 1.4, 1.4, 14.5, CONCRETE, AX, top=False)
            m.box(-138-11*t, -160-39*t, -1, 1.2, 1.2, 6.6, CONCRETE, AX, top=False)
    # Parapet around the parking deck
    for a, b in ((deck[0], deck[1]), (deck[1], deck[2]), (deck[3], deck[4]), (deck[5], deck[6])):
        w = m.wall(b, a)
        w.box(w.length/2, 18.5, w.length, .5, 1.1, CONCRETE, -.25)
    w = m.wall((-150, -202.9), (-50.8, -171.4))
    w.box(w.length/2, 13.5, w.length, 1.4, 11, PANEL, -.7)
    for j in range(3):
        w.panel(w.length/2, 14.9+j*3.2, w.length-3, 1.4, "5b666b", .06)
    # Open concrete frame along Atlantic Avenue
    frame = m.wall((-119.4, -92.3), (-137.6, -141.9))
    for z in (6.4, 11.6, 16.8):
        frame.box(frame.length/2, z, frame.length, 2.2, 1.6, CONCRETE, 0)
    for i in range(6):
        frame.box(frame.length*(i+.1)/5.2, -1, 1.5, 1.8, 18, CONCRETE, 0)
    side = m.wall((-121.6, -125.6), (-148.5, -201.8))
    side.panel(side.length/2, 8.6, side.length, 3, VOID, .06)
    side.panel(side.length/2, 13.6, side.length, 3, VOID, .06)
    # Metal clad entrance block, a deep glass wall under a heavy frame.
    hall = [(-114.9, -81.4), (-97.9, -87.6), (-86.4, -57), (-103.6, -50.7)]
    m.prism(hall, 16.2, 25.7, PANEL, cap="8a9092", bottom=True)
    glassy = [(-110.4, -80.6), (-97.9, -85.2), (-87.6, -57.7), (-100.4, -53.2)]
    m.prism(glassy, -1, 16.2, GREENGLASS, cap=False)
    m.prism([(-106.4, -84.5), (-97.9, -87.6), (-93.9, -77), (-102.5, -73.8)], 25.7, 32.7, PANEL, cap="8a9092")
    w = m.wall(hall[3], hall[0])
    for s in (1.1, w.length-1.1):
        w.box(s, -1, 2.2, 4, 17.2, SILVER, -2)
    for i in (1, 2):
        m.column(*w.xy(w.length*i/3, -1.6), -1, .75, 17.2, SILVER, 12 if m.detail else 6, cap=False)
    for j in range(3):
        w.panel(w.length/2, 19.4+j*2, w.length, .95, "5b666b", .08)
    g = m.wall(glassy[3], glassy[0])
    lobby = warm("c4a469")
    for i in range(6):
        if i % 3 != 1:
            g.panel(g.length*(i+.5)/6, 0, g.length/6-.4, 3.4, lobby, .08)
    if m.detail:
        for i in range(13):
            g.panel(g.length*i/12, 0, .14, 16.2, JOINT, .14)
        for j in range(1, 7):
            g.panel(g.length/2, j*2.4, g.length, .14, JOINT, .13)
        for z in (17.2, 18.4, 25.0):
            w.panel(w.length/2, z, w.length, .08, JOINT, .06)
        c = w.length*.6
        w.box(c, 3.9, 8.5, 5, .7, SILVER, .2)
        for q in (-3.4, 3.4):
            m.column(*w.xy(c+q, 1.8), 0, .3, 3.9, SILVER, 8, cap=False)
        m.light(*w.xy(c, 2.5), 3.4, 8, "ffd294")
        for j in range(4):
            w.box(w.length/2, 0, w.length+8, 6-j*1.1, .2+j*.2, "a49c92", 4.2-j*.5)
    # Glazed stair towers, survey plan positions.
    for x, y, top in ((-105.0, -46.2, 24.6), (-119.1, -84.0, 24.6), (-142.6, -147.3, 24.1)):
        m.box(x, y, 0, 5.8, 5.8, top, glass("6f929b"), AX, top=SILVER)
        r = rectangle(x, y, 5.9, 5.9, AX)
        if m.detail:
            for p in r:
                m.beam((*p, 0), (*p, top), .16, JOINT, 4)
            for j in range(1, 8):
                m.edge(r, top*j/8, .1, JOINT, 4)
            for q in m.walls(r):
                for j in range(3):
                    q.panel(2.95, 2+j*7, 3.6, .5, "7c4a48", .05)
        else:
            m.box(x, y, top, 6.2, 6.2, .3, JOINT, AX)
    # Roof pieces: rotunda, stair houses, louvred exhaust stacks.
    x, y = -56.6, -74.3
    m.column(x, y, 18.5, 8.4, 5.4, PANEL, 28 if m.detail else 12, cap=False)
    m.column(x, y, 23.9, 8.4, .8, DARKROOF, 28 if m.detail else 12, 7.2)
    m.column(x, y, 24.7, 2.3, .9, warm("e7ddbb"), 12 if m.detail else 7, .4)
    blocks = [((-78.2, -73.3), 7.7, 23, 26.6, DARKROOF), ((-115.3, -121.6), 9, 12.2, 33.0, PANEL),
              ((-132.1, -168.4), 9, 12.0, 33.2, PANEL), ((-125.2, -144), 8.2, 28, 23.8, PANEL),
              ((-37.8, -72.0), 7.6, 11, 27.6, DARKROOF), ((-43.7, -91.2), 7, 12, 26.0, DARKROOF)]
    for (x, y), w, d, top, tint in blocks:
        m.box(x, y, 18.5, w, d, top-18.5, tint, AX, "7b8184")
        if m.detail and tint == PANEL:
            for q in m.walls(rectangle(x, y, w, d, AX)):
                for z in range(20, int(top), 2):
                    q.panel(q.length/2, z, q.length, .1, JOINT, .06)
    for x, y, w, d in ((-41.1, -137.6, 5.4, 22.4), (-32.9, -115.4, 5.4, 6), (-26.1, -97.3, 5.4, 11.7),
                       (-20.5, -82.1, 5.4, 11.7), (-48.2, -154.6, 5.4, 6.6)):
        m.box(x, y, 16, w, d, 14.3, PANEL, AX, "5d666a")
    for x, y in ((-43.9, -145.2), (-42.1, -140.2), (-40.1, -135.3), (-32.8, -115.4), (-25, -94.6), (-21.5, -84.5)):
        m.column(x, y, 30.3, 1.75, 2.4, SILVER, 12 if m.detail else 7, cap="2c3439")
    m.prism([(-108.7, -173.9), (-96.0, -169.7), (-83.1, -165.8), (-96.7, -160.8), (-105.1, -163.9)], 18.5, 24, PANEL, cap=DARKROOF)
    if m.detail:
        cars(m)
        for u in (-65, -42.5, -20):
            for v in (-155, -125, -108):
                x, y = P(u, v)
                if u == -65 and v < -150:
                    continue
                m.column(x, y, 18.5, .12, 6.5, JOINT, 5)
                m.light(x, y, 25.1, 11, "ffd9a0", True)


def build(m):
    headhouse(m)
    great_space(m)
    tower(m)
    podium(m)
    east_side(m)
    terminal(m)
