"""London Waterloo: Victory Arch, bowed offices, concourse, main shed and the 1993 shed."""
from math import atan2, cos, hypot, pi, sin
from art import (ashlar, brick, curtain, glass, metal, standing_seam,
                 warm, washed)

# Local metres, east and north. Approximate extents from the generalized OS shape.
# FRONT runs from Waterloo Road to the west side of the arch, street on the right.
FRONT = [(172.5, 73.5), (121.2, 143.2), (103.2, 136.1), (83.5, 150), (62.6, 159.7),
         (30.5, 163.7), (-12.5, 177.4), (-22.1, 180.5), (-25.4, 177.4), (-47, 179.3),
         (-51.3, 182.3)]
BACK = [(156.4, 61.7), (113, 121.5), (100, 119), (75, 134.5), (57.5, 142.5),
        (27, 147), (-17, 160.5), (-26, 162), (-28, 161.5), (-47, 162.5), (-54.4, 163)]
SOUTH, EAST = (18.9, -92.5), (137.4, 35.5)
CORNER = (156.4, 56.1)
WEST = [(-89, -7), (-58.9, 51), (-43.4, 72.1)]
STEP = [(-48.9, 76.2), (-24, 122)]
INTL_W = [(-63.8, 156), (-104.5, 103.3), (-119.7, 80.5), (-132.6, 54.9), (-142.6, 27.1),
          (-148.2, 5.8), (-152.2, -20.1), (-153.3, -41.8), (-150.3, -84.3),
          (-149.3, -107.5), (-153.3, -216.8), (-152.9, -239.9)]
INTL_E = [(-24.8, 123.5), (-48.9, 76.2), (-64.5, 54.9), (-81.4, 25.7), (-93.5, 13.8),
          (-99.9, -7.7), (-109.7, -59.5), (-112.9, -93.6), (-118.7, -238.8)]
CANOPIES = [[(-75, -17), (-79, -25), (-86, -46), (-91, -71)],
            [(-63, -23), (-68, -33.7), (-73.6, -48.4), (-77.7, -63), (-80, -76.6)],
            [(-47, -36), (-57, -55.5), (-61, -66), (-68.7, -87.6)],
            [(-33, -48), (-51.6, -81), (-58.7, -96.6)]]

SITE = FRONT + [(-54.2, 168.8), (-59.7, 153)] + INTL_W + INTL_E[:3:-1] + [
    (-89, -7), SOUTH, CORNER, (153, 59.2)]
LOT = [(174.4, 73.6), (121.6, 145.4), (103.4, 137.9), (84.2, 151.6), (63, 161.3),
       (31, 165.4), (-22.4, 182.4), (-25.8, 179.1), (-46.6, 181), (-52.3, 184.4),
       (-56, 169), (-60.6, 155.4), (-64.1, 158.2), (-105.7, 104.2), (-121, 81.2),
       (-134, 55.4), (-144, 27.5), (-149.7, 6), (-153.7, -20), (-154.9, -41.8),
       (-151.8, -84.4), (-150.8, -107.5), (-154.8, -216.8), (-154.4, -241.4),
       (-117.2, -240.4), (-111.3, -93.7), (-108.2, -59.7), (-101.6, -25), (-70, -25),
       (18.9, -94.7), (158.4, 56), (156, 59.4)]

PLACE = dict(name="London Waterloo", at=[-0.113344, 51.5022012], angle=0,
             group="attraction", view=[2, 62, 8, 16.75, 57, 205], anchor=[-36, 170, 24],
             detail=60, replace=[SITE], lot=dict(ground=LOT, surface="plaza"))

STONE = ashlar("ddd5c3")
PALE = "ebe4d4"
SHADE = "bdb3a0"
RED = brick("a65e49")
WARM = warm("d8bd8c")
PANE = glass("4d5c66")
ROOF = metal("8b8d8b")
SLATE = standing_seam("5b626a")
GLAZE = glass("a7aeac")
GLAZE2 = glass("949d9d")
WHITE = metal("eeeae0")
VAULT = "e2e3df"  # matte, so unlit roofs stay quiet at night
GUTTER = "dcddd8"
STEEL = metal("68757c")
BLUE = metal("3f7fae")
CREAM = metal("d8ccb2")
TAUPE = metal("ada391")
AQUA = glass("829698")
PLANT = metal("b5b9b8")

VALLEY, RIDGE, EAVE = 15., 21., 18.4


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def at(path, t):
    """Point at a fraction of the path length."""
    spans = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:])]
    left = max(0, min(1, t))*sum(spans)
    for a, b, d in zip(path, path[1:], spans):
        if left <= d+1e-6:
            return mix(a, b, min(1, left/d))
        left -= d
    return path[-1]


def furrow(bay, side, u):
    """Curving shed line. u runs from Station Approach towards the river."""
    if bay == 4 and side == 1:
        # Both sides of the step share one valley. The northern bays run on past it.
        return furrow(5, 0, u*.958)
    k = bay+side
    a = mix(SOUTH, EAST, k/9)
    b = at(WEST, k/5) if bay < 5 else at(STEP, (k-5)/4)
    dx, dy = b[0]-a[0], b[1]-a[1]
    d = hypot(dx, dy)
    bow = (2+20*k/9)*4*u*(1-u)
    return a[0]+u*dx+dy/d*bow, a[1]+u*dy-dx/d*bow


def main_shed(m):
    n = 12 if m.detail else 6
    # White gutters flank each valley, with glazed pitches rising between them.
    section = [(0, VALLEY), (.075, VALLEY+.25), (.5, RIDGE), (.925, VALLEY+.25), (1, VALLEY)]
    tint = [GUTTER, GLAZE, GLAZE2, GUTTER]
    for bay in range(9):
        rows = [[(*furrow(bay, s, i/n), z) for i in range(n+1)] for s, z in section]
        for j, (a, b) in enumerate(zip(rows, rows[1:])):
            for i in range(n):
                m.quad(a[i], b[i], b[i+1], a[i+1], tint[j])
        if m.detail:
            for i in range(n):
                m.wire(rows[2][i], rows[2][i+1], .2, WHITE)
            for i in range(1, 15):
                u = i/15
                top = (*furrow(bay, .5, u), RIDGE+.05)
                for s in (.075, .925):
                    m.wire((*furrow(bay, s, u), VALLEY+.3), top, .055, STEEL)
        for end, turn in ((0, 1), (n, -1)):
            p = [r[end] for r in rows]
            low, high = (p[0], p[-1]) if turn < 0 else (p[-1], p[0])
            wall = m.wall(high[:2], low[:2])
            m.tri(high, low, p[2], curtain("71868e"))
            shed_wall(m, wall, bay, turn > 0)
            for q in (p[0], p[-1]):
                m.wire((*q[:2], VALLEY), p[2], .27, WHITE)
    a, b = at(WEST, 1), STEP[0]
    m.quad((*b, 0), (*a, 0), (*a, VALLEY), (*b, VALLEY), STEEL)
    # Open country end: a deep glazed screen above dark track openings.
    for i in range(n):
        p, q = furrow(0, 0, (i+1)/n), furrow(0, 0, i/n)
        w = m.wall(p, q)
        m.quad(w.pt(0, 0, -2.5), w.pt(w.length, 0, -2.5), w.pt(w.length, 7.4, -2.5),
               w.pt(0, 7.4, -2.5), glass("28323a"))
        w.panel(w.length/2, 7.2, w.length, VALLEY-7.2, curtain("7f959c"), 0)
        w.box(w.length/2, 6.7, w.length, .8, .7, WHITE)
        w.box(.3, 0, .65, .65, 6.7, STEEL)
        if m.detail:
            for t in (.25, .5, .75):
                w.panel(w.length*t, 7.4, .22, 7.4, WHITE, .08)


def shed_wall(m, w, bay, road):
    s = w.length/2
    w.panel(s, 0, w.length, 5, RED if road else SHADE, 0)
    w.panel(s, 5, w.length, VALLEY-5, glass("7a8d95"), 0)
    w.box(0, 0, .9, .8, VALLEY, STONE if road else STEEL)
    if m.detail:
        w.panel(s, 4.8, w.length, .45, PALE, .08)
        w.panel(s, 10, w.length, .25, WHITE, .08)
        for i in range(1, 5):
            w.panel(w.length*i/5, 5, .25, VALLEY-5, WHITE, .07)
        if road:
            for i in range(3):
                x = w.length*(i+.5)/3
                w.panel(x, .4, 3.2, 3.6, WARM if (bay*2+i) % 7 == 1 else PANE, .06)


SHED_EDGE = [furrow(8, 1, i/16) for i in range(17)]


def band(t):
    """Matching points on the shed edge and the back of the offices."""
    if t <= 18:
        return at(SHED_EDGE, t/18), at(BACK, .8*t/18)
    k = (t-18)/4
    return mix(STEP[1], (-59.5, 153), k), at(BACK, .8+.2*k)


def concourse(m):
    """Fifteen hipped skylights and newer white vaults."""
    for i in range(18):
        if 9 <= i < 12:
            continue
        (a, d), (b, c) = band(i), band(i+1)
        e, f = mix(a, b, .5), mix(d, c, .5)
        p, q = (*mix(e, f, .1), EAVE), (*mix(e, f, .9), EAVE)
        a, b, c, d = [(*v, VALLEY+.15) for v in (a, b, c, d)]
        m.quad(a, d, q, p, GLAZE2)
        m.quad(c, b, p, q, GLAZE)
        m.tri(b, a, p, GLAZE)
        m.tri(d, c, q, GLAZE)
        if m.detail:
            m.wire(p, q, .2, WHITE)
            for u, v in ((a, p), (b, p), (c, q), (d, q)):
                m.wire(u, v, .13, WHITE)
            for t in (.33, .67):
                for u, v in ((a, d), (b, c)):
                    m.wire(mix(u, v, t), mix(p, q, t), .05, STEEL)
        m.wire(a, d, .3, WHITE)
    for t0, t1, rise in ((9, 12, 4.7), (18, 20, 4.9), (20, 22, 4.9)):
        steps = 9 if m.detail else 5
        rows = []
        for j in range(steps+1):
            k = j/steps
            a, b = band(t0+(t1-t0)*k)
            z = VALLEY+.15+rise*sin(pi*k)**.75
            rows.append(((*a, z), (*b, z)))
        for (a, b), (d, c) in zip(rows, rows[1:]):
            m.quad(a, b, c, d, VAULT)
        for side in (0, 1):
            ring = [r[side] for r in rows]
            for p, q in zip(ring[1:], ring[2:]):
                if side:
                    m.tri(ring[0], q, p, VAULT)
                else:
                    m.tri(ring[0], p, q, VAULT)
        if m.detail:
            for a, b in rows[1:-1]:
                m.wire(a, b, .07, SHADE)
    # The exposed end beside Station Approach.
    w = m.wall(EAST, BACK[0])
    w.panel(w.length/2, 0, w.length, VALLEY+.2, STONE, 0)
    for i in range(4):
        w.panel(w.length*(i+.5)/4, 6, 4.4, 7.4, PANE)
        if m.detail:
            w.panel(w.length*(i+.5)/4, .5, 4.2, 4, WARM if i == 2 else PANE)


def windows(m, w, s, bay, brickwork):
    """One facade bay. Only the occupied rooms are lit, at both levels."""
    wide = 2.15
    if brickwork:
        w.panel(s, 6, 3.25, 10.6, RED, .04)
    for f, (z, h) in enumerate(((1.1, 3), (6.6, 3.5), (11, 2.6), (14.4, 1.8))):
        on = (bay*7+f*5+bay*f*3) % 17 < 3
        if m.detail or on:
            w.panel(s, z, wide, h, WARM if on else PANE, .12)
        elif f == 1:
            w.panel(s, 6.6, wide, 9.6, PANE, .08)
        if m.detail:
            w.panel(s, z-.3, wide+.5, .28, PALE, .16)
            if f == 1:
                w.panel(s, z+h, wide+.6, .4, PALE, .16)
            w.panel(s, z+h*.52, wide, .1, SHADE, .16)


def offices(m):
    # Start, end and character of each frontage. The mansard sits on the bow.
    kinds = ["brick", "quoin", "brick", "mansard", "brick", "column", "plain", "wing", "arch", "wing"]
    total = 0
    for j, kind in enumerate(kinds):
        a, b, c, d = FRONT[j], FRONT[j+1], BACK[j+1], BACK[j]
        w, top = m.wall(a, b), 17.4
        s = w.length/2
        body = STONE
        if kind != "arch":
            w.panel(s, 0, w.length, top, body, 0)
        m.quad((*c, 14), (*d, 14), (*d, 19.4), (*c, 19.4), SHADE)
        m.quad((*a, 18.5), (*b, 18.5), (*c, 18.5), (*d, 18.5), ROOF)
        # Cornice, blocking course and parapet run continuously.
        w.box(s, top, w.length+.5, 1.5, .75, PALE, .15)
        w.box(s, 18.1, w.length, .55, 2, STONE, -.25)
        if m.detail:
            w.box(s, 5.3, w.length, .5, .45, PALE, .1)
            w.box(s, 16.5, w.length, .35, .3, PALE, .05)
            w.box(s, 20.1, w.length+.2, .85, .25, PALE, -.2)
        n = {"brick": round(w.length/4.6), "mansard": 5, "column": 10, "plain": 2}.get(kind, 0)
        for i in range(n):
            s = w.length*(i+.5)/n
            windows(m, w, s, total, kind == "brick")
            total += 1
            e = w.length*i/n
            if kind == "column":
                x, y = w.xy(e+.2, .55)
                m.column(x, y, 5.7, .62, 10.7, PALE, 8 if m.detail else 5, .52, cap=False)
                if m.detail:
                    w.box(e+.2, 16, 1.6, 1.3, .5, PALE, .5)
                    w.box(e+.2, 5.2, 1.6, 1.3, .55, PALE, .5)
            elif m.detail and i:
                w.box(e, 5.7, .75, .4, 10.8, PALE, .1)
        if kind == "mansard":
            f, g, h, k = mix(a, d, .05), mix(b, c, .05), mix(b, c, .8), mix(a, d, .8)
            low = [f, g, h, k]
            mid = (sum(p[0] for p in low)/4, sum(p[1] for p in low)/4)
            high = [mix(p, mid, .2) for p in low]
            m.prism(low, 19.2, 24.6, SLATE, cap=ROOF, roof=high)
            front = m.wall(f, g)
            for i in range(4):
                x = front.length*(i+.5)/4
                front.box(x, 20.6, 2.1, 1.7, 2.1, PALE, -.75)
                front.panel(x, 21, 1.2, 1.25, WARM if i == 1 else PANE, .16)
            m.edge(high, 24.6, .22, PALE, 4)
    # A bank of attic glazing, set back above the Waterloo Road frontage.
    a, b = mix(FRONT[0], BACK[0], .22), mix(FRONT[1], BACK[1], .22)
    w = m.wall(mix(a, b, .06), mix(a, b, .94))
    w.box(w.length/2, 18.5, w.length, 5, 3, STONE, -2.5, ROOF)
    for i in range(22):
        if m.detail or i % 9 == 4:
            w.panel(w.length*(i+.5)/22, 19.3, 2.2, 1.6, WARM if i % 9 == 4 else PANE, .06)
    if not m.detail:
        w.panel(w.length/2, 19.3, w.length*.96, 1.6, PANE, .03)
    # Stone pavilions punctuate either end of the bow.
    for (x, y), turn, size in (((111.6, 135.6), atan2(-7.1, -18), 12.5),
                               ((29, 158.6), atan2(9, -38), 9.5)):
        m.box(x, y, 0, size, 11.6, 22.6, STONE, turn, ROOF, False)
        m.box(x, y, 21.2, size+1.2, 12.8, .7, PALE, turn)
        m.box(x, y, 22.6, size-1, 10.6, .9, STONE, turn, ROOF)
        c, q = cos(turn), sin(turn)
        def corner(u, v):
            return x+u*c-v*q, y+u*q+v*c
        w = m.wall(corner(-size/2, -5.8), corner(size/2, -5.8))
        # Local -Y is the street once the pavilion turns with its frontage.
        for f, z in enumerate((1.4, 7, 12, 16.7)):
            for i in range(3):
                on = (i+f*2) % 7 == 3
                if m.detail or on:
                    w.panel(w.length*(i+.5)/3, z, 1.7, 2.9, WARM if on else PANE, .06)
        if m.detail:
            for u in (.6, size-.6):
                w.box(u, 0, 1.2, .6, 21.2, PALE)
    # East corner return, curved in reality and chamfered here.
    w = m.wall((153, 59.2), FRONT[0])
    w.panel(w.length/2, 0, w.length, 20.1, STONE, 0)
    w.box(w.length/2, 17.4, w.length, 1.5, .75, PALE, .15)
    for i in range(5):
        windows(m, w, w.length*(i+.5)/5, i+3, False)
    # West return behind the arch.
    for a, b, h in ((FRONT[-1], (-54.2, 168.8), 20.1), ((-54.2, 168.8), (-59.7, 153), VALLEY+.4)):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, h, STONE, 0)
        for z in (6.6, 11):
            w.panel(w.length/2, z, 2.2, 2.7, PANE)


def figures(m, w, s, out, z, k):
    """Plain massing for a seated central figure and two reclining companions."""
    n, rows = (7, 4) if m.detail else (5, 3)
    for u, rx, rz in ((0, .8, 1.35), (-1.25, .85, .75), (1.25, .85, .75)):
        x, y = w.xy(s+u*k, out)
        m.ellipsoid(x, y, z+rz*k-.15, rx*k, .75*k, rz*k, SHADE, n, rows, w.angle)
        if m.detail:
            m.ellipsoid(x, y, z+(2*rz+.12)*k-.15, .3*k, .3*k, .36*k, SHADE, 5, 3)


def victory_arch(m):
    w = m.wall(FRONT[8], FRONT[9])
    s = w.length/2
    n = 16 if m.detail else 8
    r, spring = 4.3, 8.2
    # The wall is cut around a real opening, with a deep vault behind it.
    for x0, x1 in ((0, s-r), (s+r, w.length)):
        w.panel((x0+x1)/2, 0, x1-x0, 17.4, STONE, 0)
    curve = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (x, z), (u, v) in zip(curve, curve[1:]):
        m.quad(w.pt(x, z), w.pt(u, v), w.pt(u, 17.4), w.pt(x, 17.4), STONE)
        m.quad(w.pt(u, v), w.pt(x, z), w.pt(x, z, -3), w.pt(u, v, -3), SHADE)
    m.quad(w.pt(s-r, 0), w.pt(s-r, 0, -3), w.pt(s-r, spring, -3), w.pt(s-r, spring), SHADE)
    m.quad(w.pt(s+r, 0, -3), w.pt(s+r, 0), w.pt(s+r, spring), w.pt(s+r, spring, -3), SHADE)
    w.panel(s, 0, 2*r, 5.6, warm("e7bd79"), -3)
    w.arch(s, 5.6, 2*r, spring+r-5.6, PANE, -2.9, n)
    w.box(s, 5.3, 2*r, .6, .9, metal("33475a"), -2.2)
    # Raised archivolt, keystone and a blank sunburst surround to the clock.
    for q, width, tint, out in ((r+.35, .7, PALE, .35), (r+1.35, 1.1, SHADE, .2), (r+2.15, .5, PALE, .4)):
        if q > r+1 and q < r+2 and not m.detail:
            continue
        for i in range(n):
            pts = []
            for a, rr in ((i, q-width/2), (i+1, q-width/2), (i+1, q+width/2), (i, q+width/2)):
                t = pi*a/n
                pts.append(w.pt(s+rr*cos(t), spring+rr*sin(t), out))
            m.quad(pts[1], pts[0], pts[3], pts[2], tint)
    w.box(s, spring+r, 1.3, 1.1, 2.7, PALE, .3)
    rays = 20 if m.detail else 10
    for i in range(rays):
        a0, a1 = 2*pi*(i-.42)/rays, 2*pi*(i+.42)/rays
        reach = 2 if i % 2 else 1.7
        m.tri(w.pt(s, 7.3, .5),
              w.pt(s+reach*cos(a0), 7.3+reach*sin(a0), .5),
              w.pt(s+reach*cos(a1), 7.3+reach*sin(a1), .5), metal("c9b684"))
    if m.detail:
        w.clock(s, 7.3, 1.05, .6, hour=10, minute=9)
    else:
        w.panel(s, 6.6, 1.4, 1.4, washed("fff2d0"), .6)
    # Projecting plinths and heavily simplified 1922 sculptural groups.
    for side in (-1, 1):
        x = s+side*7.4
        w.box(x, 0, 3.7, 2.4, 7, STONE, 1.1)
        w.box(x, 7, 4.2, 2.9, .5, PALE, 1.1)
        w.panel(x, 2, 1.5, 3.4, PANE, 2.35)
        figures(m, w, x, 1.1, 7.5, 1)
        for z in (9.9, 13.4):
            w.panel(s+side*8.5, z, 1.6, 2.2, WARM if side > 0 and z > 13 else PANE, .07)
        if m.detail:
            w.panel(s+side*8.5, 13.05, 2.1, .3, PALE, .1)
        # Flagpoles
        px, py = w.xy(s+side*5, -1.5)
        m.column(px, py, 18.5, .13, 12, WHITE, 5, .08)
        if side < 0:
            m.quad((px, py, 28.3), (px+3, py-.5, 28.2), (px+3, py-.5, 30), (px, py, 30.1), metal("48588f"))
            m.quad((px, py, 30.1), (px+3, py-.5, 30), (px+3, py-.5, 28.2), (px, py, 28.3), metal("48588f"))
    w.box(s, 20.1, 7, 1.6, .9, PALE, -.2)
    figures(m, w, s, -.2, 21, .95)
    if m.detail:
        for i in range(1, 8):
            u = r*(i/4-1)
            w.panel(s+u, 6.2, .14, max(.3, spring+(r*r-u*u)**.5-6.2), PALE, -2.8)
        w.panel(s, 8.4, 2*r, .16, PALE, -2.8)
        for i in range(3):
            w.box(s, 0, 12-i*1.1, 2.4-i*.8, .15*(i+1), PALE, 1.2-i*.4)
        for i in (7, 9):
            u = m.wall(FRONT[i], FRONT[i+1])
            for z, h in ((1.4, 2), (6.8, 3.4), (12.6, 2.4)):
                u.panel(u.length/2, z, 1.7, h, PANE)
    m.light(*w.xy(s, 2.5), 4, 13, "ffd59a")


def plant(m):
    # Main packages survive in the overview; small vents appear close by.
    items = [(0, .2, 7, 5, 2.6), (0, .42, 4, 4, 1.8), (0, .72, 9, 4, 2.4), (2, .5, 6, 5, 2.2),
             (4, .35, 9, 4, 2.4), (4, .7, 6, 5, 2.7), (5, .35, 8, 4, 2), (5, .75, 5, 5, 2.8)]
    for j, t, a, b, h in items:
        p = mix(mix(FRONT[j], FRONT[j+1], t), mix(BACK[j], BACK[j+1], t), .72)
        d = atan2(FRONT[j+1][1]-FRONT[j][1], FRONT[j+1][0]-FRONT[j][0])
        m.box(*p, 18.5, a, b, h, PLANT, d, bottom=False)
        if m.detail:
            for k in (-1, 0, 1):
                m.column(p[0]+k*a*.3*cos(d), p[1]+k*a*.3*sin(d), 18.5+h, .8, .35, STEEL, 8)


def international(m):
    """The long tapering shed. Steel shells face the station, glass faces west."""
    section = [(0, 5), (.035, 9.2), (.15, 13.4), (.34, 15.4), (.58, 14.4), (.82, 10.8), (1, 6.2)]
    bays = 36
    stripes = ((0, .4, CREAM), (.4, .72, TAUPE), (.72, 1, AQUA)) if m.detail else ((0, .72, CREAM), (.72, 1, AQUA))

    def ring(t):
        a, b = at(INTL_W, t), at(INTL_E, t)
        return [(*mix(a, b, f), z) for f, z in section]
    for i in range(bays):
        for lo, hi, tint in stripes:
            a, b = ring((i+lo)/bays), ring((i+hi)/bays)
            for j in range(len(section)-1):
                m.quad(a[j], b[j], b[j+1], a[j+1], glass("71898f") if j < 2 else tint)
        a, b = ring(i/bays), ring((i+1)/bays)
        if m.detail:
            for p, q in zip(a[:3], a[1:3]):
                m.beam((p[0], p[1], p[2]+.5), (q[0], q[1], q[2]+.5), .24, BLUE, 3)
            for j in (0, 1, 2):
                m.wire((*a[j][:2], a[j][2]+.4), (*b[j][:2], b[j][2]+.4), .15, BLUE)
        for p, q in ((a[0], b[0]), (b[-1], a[-1])):
            w = m.wall(p[:2], q[:2])
            m.quad((*p[:2], 0), (*q[:2], 0), q, p, SHADE)
            if m.detail:
                w.panel(w.length/2, .8, w.length*.62, 3.1, WARM if i % 11 == 3 else PANE)
    for t in (0, 1):
        r = ring(t)
        base = [(*p[:2], 0) for p in r]
        for j in range(len(r)-1):
            q = (base[j], base[j+1], r[j+1], r[j])
            m.quad(*(q if t else (q[1], q[0], q[3], q[2])), curtain("60777f"))
        for p, q in zip(r, r[1:]):
            m.wire(p, q, .35, BLUE)


def canopies(m):
    for line in CANOPIES:
        for i, (a, b) in enumerate(zip(line, line[1:])):
            d = hypot(b[0]-a[0], b[1]-a[1])
            c, turn = mix(a, b, .5), atan2(b[1]-a[1], b[0]-a[0])
            m.box(*c, 4.3, d+.6, 4.6, .4, VAULT, turn)
            if m.detail:
                for t in (.25, .75):
                    m.column(*mix(a, b, t), 0, .18, 4.3, STEEL, 5, cap=False)
    # Glazed hipped canopy at the Station Approach exit, clear of the road below.
    a, b, c, d = (34.4, 179.9), (31.2, 165.5), (62.8, 161.5), (65.3, 173)
    n = 4
    for i in range(n):
        p, q = mix(a, d, i/n), mix(a, d, (i+1)/n)
        s, t = mix(b, c, i/n), mix(b, c, (i+1)/n)
        e, f = mix(p, q, .5), mix(s, t, .5)
        u, v = (*mix(e, f, .2), 8.2), (*mix(e, f, .8), 8.2)
        p, q, s, t = [(*k, 6.6) for k in (p, q, s, t)]
        m.quad(p, s, v, u, GLAZE2)
        m.quad(t, q, u, v, GLAZE)
        m.tri(q, p, u, GLAZE)
        m.tri(s, t, v, GLAZE)
        m.wire(u, v, .16, WHITE)
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        w = m.wall(p, q)
        w.box(w.length/2, 6.1, w.length, .4, .5, WHITE)
        w.box(.3, 0, .4, .4, 6.1, STEEL)
        w.box(w.length/2, 0, .4, .4, 6.1, STEEL)


def build(m):
    main_shed(m)
    concourse(m)
    offices(m)
    victory_arch(m)
    plant(m)
    international(m)
    canopies(m)
    for x, y in ((150, 107), (128, 137), (72, 158), (8, 173)):
        m.light(x, y, 4, 9, "ffcf92")
