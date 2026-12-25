"""Wait Chapel: portico, tiered steeple, fan-shaped hall and rear divinity wings.

Local -Y faces the plaza. Z=0 is 290.7 m NAVD88 at the front walk.
"""
from math import pi, cos, sin, radians, tau
from art import (rectangle, circle, along, edges, scale, brick, ashlar,
                 washed, standing_seam, glass, window, metal)
from details import roundel, sash

PLACE = dict(
    name='Wait Chapel',
    at=[-80.27884670588907, 36.13508682937291],
    angle=37.75,
    group='landmark',
    order=10,
    detail=62,
    replace=[],
    view=[0, 16, 21, 18.55, 60, -9],
)

RED = brick("a9604a")
DARK = brick("985541")
STONE = ashlar("e6dfca")
SMOOTH = "e6dfca"
TRIM = "f0ead7"
WHITE = washed("f3ecd6")
COPPER = standing_seam("83ab99")
PATINA = metal("78a190")
OLD = metal("5f8377")
FLAT = "69686a"
PALE = "b9b1a0"
PANE = glass("3c4a56")
LAMP = window("ffd291")
LOUVER = "27312f"


def mirror(ring):
    return [(-x, y) for x, y in reversed(ring)]


def stack(m, profile, tint, n=8):
    """Eight-sided tapering shell with flat faces toward the four fronts."""
    for (a, z), (b, t) in zip(profile, profile[1:]):
        m.column(0, 0, z, a, t-z, tint, n, b, cap=False, phase=pi/n)


def pane(w, s, z, width, h, fill, bars=2):
    """Rectangular sash with a pale frame."""
    if w.model.detail:
        w.panel(s, z-.13, width+.3, h+.28, TRIM, .05)
        w.panel(s, z, width, h, fill, .085)
        w.panel(s, z+h*.48, width, .09, TRIM, .115)
        for i in range(1, bars):
            w.panel(s+width*(i/bars-.5), z, .06, h, TRIM, .115)
    else:
        w.panel(s, z, width, h, fill, .07)


def lunette(w, s, z, r, fill):
    """Half-round window above the stone belt, with a small boss over it."""
    m = w.model
    n = 10 if m.detail else 5
    layers = [(r+.24, TRIM, .06), (r, fill, .1)] if m.detail else [(r, fill, .08)]
    for size, tint, out in layers:
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.tri(w.pt(s, z, out), w.pt(s+size*cos(a), z+size*sin(a), out),
                  w.pt(s+size*cos(b), z+size*sin(b), out), tint)
    if m.detail:
        w.panel(s, z-.2, 2*r+.7, .2, TRIM, .12)
        for a in (pi*.25, pi*.5, pi*.75):
            m.wire(w.pt(s, z, .13), w.pt(s+r*cos(a), z+r*sin(a), .13), .04, TRIM)
        roundel(w, s, z+r+1.05, .4, TRIM, STONE, .08, .1, 10)


def order(m, x, y, z, top, r):
    """Plain Doric column. The taper and square cap survive at a distance."""
    n = 14 if m.detail else 6
    m.column(x, y, z, r, top-z-.28, SMOOTH, n, r*.82, cap=False)
    m.box(x, y, top-.28, r*2.3, r*2.3, .28, TRIM)
    if m.detail:
        m.column(x, y, z, r*1.16, .26, TRIM, n)
        m.column(x, y, top-.56, r*.82, .28, TRIM, n, r*1.12, cap=False)


def gable(m, x0, x1, front, back, z, ridge, face, roof=COPPER, trim=TRIM, lip=.32):
    """Gable with its triangular face at Y=front. Works in either direction."""
    c = (x0+x1)/2
    out = lip if front > back else -lip
    a, b, p = (x0, front, z), (x1, front, z), (c, front, ridge-.1)
    m.tri(*((a, b, p) if front < back else (b, a, p)), face)
    y = front+out
    for u in (x0, x1):
        q = [(u, y, z), (c, y, ridge), (c, back, ridge), (u, back, z)]
        if (u == x1) != (y > back):
            q.reverse()
        m.quad(*q, roof)
    for u in (x0, x1):
        m.beam((u, y, z-.02), (c, y, ridge-.12), .2, trim, 4)


def portico(m):
    # Stone podium, six columns and one return column on each side.
    m.box(0, -7.4, -1.5, 22.1, 8.4, 1.83, "c9c2b1")
    m.box(0, -7.1, -1.5, 21.3, 7.6, 2.05, SMOOTH)
    for i in range(6):
        order(m, -9.45+3.78*i, -9.82, .55, 9.75, .74)
    for s in (-1, 1):
        order(m, s*9.45, -6.45, .55, 9.75, .74)
        m.box(s*9.45, -3.65, .55, 1.3, .7, 9.2, SMOOTH)
    m.box(0, -6.95, 9.75, 20.5, 7.1, 1.95, SMOOTH)
    m.box(0, -7.12, 11.7, 21.4, 7.46, .42, TRIM)
    gable(m, -10.7, 10.7, -10.5, -3.4, 12.12, 15.95, SMOOTH)
    if m.detail:
        w = m.wall((-10.25, -10.5), (10.25, -10.5))
        w.panel(10.25, 10.52, 20.5, .12, TRIM, .06)
        for i in range(11):
            for k in (-1, 0, 1):
                w.panel(.8+1.89*i+k*.24, 10.72, .13, .86, "cfc7b2", .05)
            w.box(.8+1.89*i, 11.5, .95, .3, .2, TRIM, .15)


def front(m):
    """Brick entrance block that carries the tower between two flat roofs."""
    ring = rectangle(0, 1.8, 21.4, 10.4)
    m.prism(ring, -3, 13.8, RED, PALE)
    walls = m.walls(ring)
    for i in (0, 1, 3):
        w = walls[i]
        w.box(w.length/2, 13.62, w.length+.08, .42, .7, STONE, -.17)
        if i:
            w.panel(w.length/2, 8.05, w.length, .5, STONE, .05)
    w = walls[0]
    c = w.length/2
    # Central doorway, its fanlight and the window above.
    w.box(c, .55, 3.7, .35, 5.0, STONE, .12)
    w.panel(c, .55, 2.1, 2.75, "473c33", .33)
    w.arch(c, 3.3, 2.1, 1.35, LAMP, .34, 8)
    pane(w, c, 6.6, 2.3, 2.2, LAMP, 4)
    for s in (-1, 1):
        w.box(c+s*7.55, .55, 1.9, .25, 3.3, STONE, .08)
        w.panel(c+s*7.55, .55, 1.4, 2.8, "473c33", .24)
        if m.detail:
            w.panel(c, .55, .07, 2.75, TRIM, .36)
            w.panel(c+s*.55, 1.6, .7, 1.4, LAMP, .35)


def tower(m):
    h = 5.95
    ring = rectangle(0, 0, 2*h, 2*h)
    m.prism(ring, 12, 26.5, RED, cap=False)
    for i, w in enumerate(m.walls(ring)):
        c = w.length/2
        w.box(c, 19.55, w.length+.3, .3, .72, STONE)
        w.box(c, 21.15, w.length+.24, .24, .36, STONE)
        sash(w, c, 21.55, 2.35, 4.45, LAMP if i in (0, 1) else PANE, TRIM, .09)
        for s in (.48, 3.15, w.length-3.15, w.length-.48):
            w.box(s, 21.5, .92, .22, 4.55, DARK, .08)
            if m.detail:
                w.box(s, 26.02, 1.1, .34, .5, TRIM, .12)
        if m.detail:
            for j in range(7):
                for s in (.42, w.length-.42):
                    w.box(s, 12.7+j*.95, .86, .1, .55, DARK, .03)
    m.box(0, 0, 26.5, 12.25, 12.25, 1.05, WHITE)
    m.box(0, 0, 27.55, 13.0, 13.0, .62, WHITE, top=PATINA)
    for x in (-5.55, 5.55):
        for y in (-5.55, 5.55):
            m.box(x, y, 28.17, 1.12, 1.12, .95, PATINA)
            n = 8 if m.detail else 5
            m.column(x, y, 29.12, .34, .3, WHITE, n, .5, cap=False)
            m.column(x, y, 29.42, .5, 1.1, WHITE, n, .42, cap=False)
            m.column(x, y, 30.52, .42, .43, WHITE, n, .1)

    # Clock stage. Its four main faces are wider than the canted corners.
    k, f = 4.72, 2.65
    stage = [(-f, -k), (f, -k), (k, -f), (k, f), (f, k), (-f, k), (-k, f), (-k, -f)]
    m.prism(scale(stage, 1.12), 28.17, 28.75, PATINA, cap=False, roof=scale(stage, 1.02))
    m.prism(stage, 28.17, 33.62, WHITE, cap=False)
    lip = scale(stage, 1.115)
    m.prism(lip, 33.62, 34.2, WHITE, WHITE, bottom=True)
    belfry = [(3.84*cos(-5*pi/8+pi*i/4), 3.84*sin(-5*pi/8+pi*i/4)) for i in range(8)]
    m.prism(scale(stage, 1.09), 34.2, 35.75, PATINA, cap=False, roof=belfry)
    for i, w in enumerate(m.walls(stage)):
        c = w.length/2
        if i % 2:
            continue
        for s in (.33, w.length-.33):
            w.panel(s, 28.8, .56, 4.8, TRIM, .09)
        roundel(w, c, 31.15, 1.9, WHITE, TRIM, .07, .16, 24 if m.detail else 10)
        if m.detail:
            w.clock(c, 31.15, 1.55, .14, face=washed("faf8ee"), ink="3f4a55", hour=8, minute=42)
        else:
            roundel(w, c, 31.15, 1.55, washed("faf8ee"), "3f4a55", .14, .22, 10)
            for a, length in ((tau*.725, .75), (tau*.7, 1.1)):
                m.wire(w.pt(c, 31.15, .2), w.pt(c+length*sin(a), 31.15+length*cos(a), .2), .07, "3f4a55")
        # Small copper-backed pediment over each dial.
        a, b, p = w.pt(-.3, 34.2, .56), w.pt(w.length+.3, 34.2, .56), w.pt(c, 35.3, .56)
        q = w.pt(c, 35.3, -1.05)
        m.tri(a, b, p, WHITE)
        m.tri(a, p, q, PATINA)
        m.tri(p, b, q, PATINA)
        m.rail([a, p, b], .12, WHITE, 4)

    # Louvered bell chamber.
    m.prism(belfry, 35.75, 41.6, WHITE, cap=False)
    for w in m.walls(belfry):
        c = w.length/2
        if m.detail:
            w.arch(c, 36.45, 2.16, 4.68, TRIM, .05, 10)
            w.box(c, 40.95, .34, .2, .55, TRIM, .08)
            w.box(0, 35.75, .42, .3, 5.8, TRIM, .02)
        w.arch(c, 36.5, 1.76, 4.4, LOUVER, .1, 10 if m.detail else 5)
        if m.detail:
            for j in range(9):
                w.panel(c, 36.72+j*.4, 1.74, .09, "5b6b64", .135)
    stack(m, [(4.0, 41.55), (4.3, 41.85), (4.3, 42.25)], WHITE)
    stack(m, [(3.8, 41.55), (4.0, 41.55)], WHITE)
    stack(m, [(4.3, 42.25), (3.62, 42.75), (3.36, 43.5), (3.2, 44.5), (2.85, 45.15), (2.08, 45.6)], PATINA)

    # Copper lantern and spire.
    stack(m, [(1.98, 45.6), (1.98, 48.0), (2.4, 48.15), (2.4, 48.45), (2.1, 48.5)], OLD)
    drum = circle(0, 0, 1.98, 8, pi/8)
    for i, w in enumerate(m.walls(drum)):
        if i % 2:
            roundel(w, w.length/2, 46.85, .53, PANE, PATINA, .06, .13, 12 if m.detail else 7)
    stack(m, [(2.1, 48.5), (1.76, 49.3), (1.6, 51), (.27, 62.6)], COPPER)
    if m.detail:
        for x, y in circle(0, 0, 1, 8, pi/8):
            m.beam((1.6*x, 1.6*y, 51), (.27*x, .27*y, 62.6), .055, PATINA, 4)
    m.ellipsoid(0, 0, 62.92, .5, .5, .5, PATINA, 12 if m.detail else 7, 6 if m.detail else 4)
    m.column(0, 0, 63.35, .085, 3.4, OLD, 5, .045)
    path = [(-.6, 0, 65.75), (-.48, 0, 65.2), (0, 0, 65.02), (.48, 0, 65.2), (.6, 0, 65.75)]
    m.rail(path, .06, OLD, 4)


def hall(m):
    """Fan-shaped auditorium: brick shell, copper skirt and flat center."""
    half = [(18.0, 8.8), (20.5, 14.6), (13.9, 38.9), (13.9, 43.9), (12.7, 47.3), (4.5, 49.1)]
    deck = [(13.5, 11.8), (15.7, 15.3), (9.75, 40.2), (9.0, 42.6), (7.4, 44.4), (3.8, 45.8)]
    shell = [(0, 4.4)] + half + mirror(half)
    top = [(0, 8.3)] + deck + mirror(deck)
    m.prism(shell, -4.5, 14.3, RED, STONE)
    eave = [along(a, b, .15) for a, b in zip(shell, top)]
    m.prism(eave, 14.3, 18.42, COPPER, FLAT, roof=top)
    m.box(0, 7.4, 17.4, 5.4, 4.2, 1.12, FLAT)
    if m.detail:
        # Copper hips and the lip around the membrane roof.
        m.edge(top, 18.42, .13, PATINA, 4)
        for a, b in zip(eave[1:], top[1:]):
            m.beam((*a, 14.32), (*b, 18.42), .1, PATINA, 4)
    walls = m.walls(shell)
    for i in (0, 1, 2, 3, 9, 10, 11, 12):
        w = walls[i]
        c = w.length/2
        w.box(c, 13.75, w.length+.1, .3, .57, STONE, .08)
        if i not in (3, 9):
            w.box(c, 8.05, w.length+.06, .2, .5, STONE, .05)
        if i in (0, 12):
            s = 14.7 if i == 0 else w.length-14.7
            lunette(w, s, 8.95, 1.35, PANE)
        elif i in (1, 11):
            lunette(w, c, 8.95, 1.35, LAMP if i == 1 else PANE)
            pane(w, c, 2.6, 1.7, 3.3, PANE, 3)
        elif i in (2, 10):
            for j in range(5):
                s = w.length*(j+.5)/5
                lit = (j+i) % 4 == 1
                lunette(w, s, 8.95, 1.35, LAMP if lit else PANE)
                pane(w, s, 2.6, 1.7, 3.3, LAMP if (2*j+i) % 7 == 4 else PANE, 3)


def rear(m):
    # Stage end, with its brick attic and broad pediment.
    ring = rectangle(0, 52.1, 18.5, 16.3)
    m.prism(ring, -4.5, 12.65, RED, PALE)
    for i in (1, 2, 3):
        w = m.walls(ring)[i]
        w.box(w.length/2, 11.15, w.length+.8, .55, .55, TRIM, .2)
        w.box(w.length/2, 12.5, w.length+.1, .35, .27, STONE, -.1)
        if i == 2:
            for s in (.18, .82):
                pane(w, w.length*s, 8.1, 1.0, 1.5, PANE)
    gable(m, -5.65, 5.65, 60.25, 44.6, 12.68, 14.83, RED)

    # Three-storey classroom wings.
    half = [(12.8, 41.5), (27.85, 41.5), (27.85, 62.4), (17.2, 62.4),
            (17.2, 56.9), (9.0, 56.9), (9.0, 43), (12.8, 43)]
    for side in (0, 1):
        plan = mirror(half) if side else half
        m.prism(plan, -5, 9.65, RED, PALE)
        for i, w in enumerate(m.walls(plan)):
            if max(abs(w.a[0]), abs(w.b[0])) < 13:
                continue
            w.box(w.length/2, 9.55, w.length+.08, .36, .38, STONE, -.12)
            w.panel(w.length/2, 7.95, w.length, .42, STONE, .05)
            w.panel(w.length/2, -1.95, w.length, .24, STONE, .05)
            n = max(1, round(w.length/3.45))
            for j in range(3):
                for q in range(n):
                    s = w.length*(q+.5)/n
                    if abs(w.xy(s)[0]) < 14.8 and w.xy(s)[1] < 44:
                        continue
                    lit = (5*q+3*j+2*i+side) % 7 == 0
                    pane(w, s, -1.0+3.12*j, 1.3, 2.05, LAMP if lit else PANE)

    # The 1999 divinity entrance: low hall with four columns under a gable.
    hallway = rectangle(0, 61.8, 18.3, 3.3)
    m.prism(hallway, -5, 6.7, RED, PALE)
    for i in (1, 2, 3):
        w = m.walls(hallway)[i]
        w.box(w.length/2, 6.1, w.length+.2, .3, .6, STONE)
        if i == 2:
            for s in (1.75, w.length-1.75):
                for z in (-1.3, 2.3):
                    pane(w, s, z, 1.35, 2.3, LAMP if z < 0 and s < 3 else PANE)
    m.box(0, 66.2, -5, 10.7, 6.0, 8.6, RED)
    m.box(0, 67.7, 3.5, 10.9, 8.7, 1.65, STONE)
    m.box(0, 67.8, 5.15, 11.3, 9.0, .36, TRIM)
    gable(m, -5.65, 5.65, 71.95, 60.3, 5.51, 7.3, SMOOTH)
    m.box(0, 70.4, -5, 11.2, 4.0, 3.35, STONE)
    for j in range(4 if m.detail else 2):
        n = 4 if m.detail else 2
        m.box(0, 72.4+2.0*(j+.5)/n, -5, 9.2, 2.0/n, 3.35-1.0*(j+.6)/n, "d5cfbf")
    for i in range(4):
        order(m, -4.65+3.1*i, 71.2, -1.65, 3.5, .43)
    w = m.wall((5.35, 69.2), (-5.35, 69.2))
    w.box(5.35, -1.65, 2.3, .2, 3.3, TRIM, .03)
    w.panel(5.35, -1.65, 1.75, 2.1, "d9d2b7", .15)
    w.arch(5.35, .5, 1.75, .95, LAMP, .15, 8 if m.detail else 5)
    for s in (2.1, 8.6):
        pane(w, s, -.9, 1.45, 2.3, PANE, 3)
    m.light(0, 72.6, 1.2, 6, "ffc987")


def arcade(m, side):
    """Curved open colonnade between the hall and the neighboring residence."""
    cx, cy = 12.5, -1.5
    lo, hi = radians(-3), radians(62)
    n = 9
    k = 9 if m.detail else 5

    def at(r, t):
        a = lo+(hi-lo)*t
        return side*(cx+r*cos(a)), cy+r*sin(a)

    def band(r0, r1, z0, z1, tint, cap):
        inner = [at(r0, i/k) for i in range(k+1)]
        outer = [at(r1, i/k) for i in range(k+1)]
        ring = outer+inner[::-1]
        if side < 0:
            ring.reverse()
        m.prism(ring, z0, z1, tint, cap, bottom=True)

    band(11.9, 16.9, -3.2, .42, RED, "b98d78")
    band(12.0, 16.75, 5.35, 6.35, STONE, PALE)
    band(11.8, 16.95, 6.35, 6.68, TRIM, PALE)
    for r in (12.4, 16.35):
        for i in range(n):
            x, y = at(r, (i+.5)/n)
            m.column(x, y, .42, .31, 4.65, SMOOTH, 9 if m.detail else 5, .26, cap=False)
            if m.detail:
                m.box(x, y, 5.07, .68, .68, .28, TRIM, side*(lo+(hi-lo)*(i+.5)/n))
        rail = [(*at(r, i/k), 7.42) for i in range(k+1)]
        m.rail(rail, .1, TRIM, 4)
        if m.detail:
            for x, y, z in rail:
                m.box(x, y, 6.68, .42, .42, .92, TRIM)
            for i in range(n*6):
                x, y = at(r, (i+.5)/(n*6))
                m.wire((x, y, 6.68), (x, y, 7.36), .06, TRIM)


def build(m):
    hall(m)
    front(m)
    tower(m)
    portico(m)
    rear(m)
    for side in (-1, 1):
        arcade(m, side)
    # Warm entry light and restrained uplighting on the white stages.
    m.light(0, -6.6, 8.6, 8, "ffd08d")
    for x, y in ((0, -6.2), (6.2, 0), (0, 6.2), (-6.2, 0)):
        m.light(x, y, 28.8, 6, "ffe7bd")
