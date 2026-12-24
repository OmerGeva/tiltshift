"""Plaza Lofts · 311 West Fifth Street, Austin. Original geometry in metres.

Local +X runs east along Fifth and +Y north. Z starts at the Guadalupe kerb.
"""
from math import cos, pi, sin
from art import (ashlar, clear_glass, glass, lit_stone, metal, rectangle, standing_seam,
                 warm, water, window)

PLACE = dict(name="Plaza Lofts", at=[-97.74647393, 30.26776768], angle=-18.15,
             group="building", order=88, view=[2, 0, 27, 18.5, 42, 100], detail=62,
             # The 2023 outline continues east as another building. Cut only this end.
             buildingCut=[[6, 0, 46, 44]], anchor=[-2, 0, 55])

STONE, TRIM = ashlar("dccfba"), "efe5d3"
BASE = ashlar("d3c4ad")
PANE = "46545a"
RAIL = "39403f"
ROOF = standing_seam("80766f")
DECK = "cfc6b6"

FLOOR, RISE, LEVELS = 12.3, 3.17, 10
TERRACE = 44.0
W, E, S, N = -13.4, 14.3, -20.3, 18.1


def occupied(face, floor, bay):
    """A fixed, irregular third of the rooms. Both meshes share it."""
    return (face*37+floor*floor*11+bay*23+floor*bay*7) % 19 < 4


def pane(face, floor, bay):
    return window(PANE) if occupied(face, floor, bay) else glass(PANE)


def stack(m, wall, face, places, width, *, tall=2.05, sill=.68, skip=()):
    for i in range(LEVELS):
        z = FLOOR+i*RISE
        for j, s in enumerate(places):
            wall.panel(s, z+sill, width, tall, pane(face, i, j), .05)
            if m.detail:
                wall.panel(s, z+sill-.17, width+.24, .17, TRIM, .1)
                wall.panel(s, z+sill, .08, tall, TRIM, .09)
                wall.panel(s, z+sill+tall*.7, width, .07, TRIM, .09)


def bow(x0, x1, y, depth, side, n):
    """A shallow arc from one end to the other, always anticlockwise."""
    pts = [(x0+(x1-x0)*i/n, y+side*depth*sin(pi*i/n)**.72) for i in range(n+1)]
    return pts if side < 0 else pts[::-1]


def rail(m, path, z):
    """Open metal guard. Horizontal bands survive minification better than bars."""
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        for h, t in ((.98, .1), (.62, .05), (.32, .05)) if m.detail else ((.93, .15),):
            m.quad((x0, y0, z+h), (x1, y1, z+h), (x1, y1, z+h+t), (x0, y0, z+h+t), RAIL)
            if m.detail:
                m.quad((x1, y1, z+h), (x0, y0, z+h), (x0, y0, z+h+t), (x1, y1, z+h+t), RAIL)


def turret(m, face, y):
    """Clipped corner bay with a small open terrace on top."""
    x, r = -11.65, 2.98
    ring = [(x+r*cos(pi*(2*i+1)/8), y+r*sin(pi*(2*i+1)/8)) for i in range(8)]
    m.prism(ring, FLOOR-.3, 43.1, STONE, DECK)
    for k, w in enumerate(m.walls(ring)):
        if k == 7 or (y > 0 and k in (5, 6)) or (y < 0 and k in (0, 1)):
            continue
        w.box(w.length/2, 43.1, w.length+.2, .3, 1.15, TRIM, -.03)
        w.box(w.length/2, 42.3, w.length+.36, .42, .4, TRIM, .16)
        stack(m, w, face+k, [w.length/2], 1.28)


def pergola(m, x, y, w, d, along):
    """Slatted shade at the measured 46.8 m crown level."""
    top = 46.8
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(x+sx*(w/2-.2), y+sy*(d/2-.2), TERRACE, .36, .36, top-TERRACE-.3, TRIM)
    if along == "y":
        for sx in (-1, 1):
            m.box(x+sx*(w/2-.2), y, top-.44, .24, d, .3, TRIM)
        count = round(d/(1.05 if m.detail else 2.1))
        for i in range(count):
            m.box(x, y-d/2+d*(i+.5)/count, top-.15, w+.5, d/count*.48, .15, TRIM)
    else:
        for sy in (-1, 1):
            m.box(x, y+sy*(d/2-.2), top-.44, w, .24, .3, TRIM)
        count = round(w/(1.05 if m.detail else 2.1))
        for i in range(count):
            m.box(x-w/2+w*(i+.5)/count, y, top-.15, w/count*.48, d+.5, .15, TRIM)


def podium(m):
    plan = [(-13.3, -20.9), (E, -20.5), (E, 19.4), (-13.3, 19.4), (-15.2, 17.7),
            (-15.2, 15.6), (-14.7, 15.0), (-14.7, -16.4), (-15.2, -17.0), (-15.2, -19.2)]
    m.prism(plan, -1.8, FLOOR, BASE, DECK)
    for k, w in enumerate(m.walls(plan)):
        if k == 1:
            continue
        c, L = w.length/2, w.length
        w.box(c, FLOOR-.55, L+.4, .7, .55, TRIM, .2)
        w.box(c, 5.35, L+.1, .24, .32, TRIM, .08)
        if L < 4:
            if L > 1.8:
                w.panel(c, 6.5, 1.2, 3.6, glass(PANE), .05)
            continue
        n = 9 if k == 6 else 7
        step = L/n
        for j in range(n):
            s = step*(j+.5)
            if k == 6 and j == 4:       # park entrance under a two-storey arch
                w.arch(s, .15, 5.3, 9.3, TRIM, .16, 14 if m.detail else 8)
                w.arch(s, .15, 4.5, 8.75, warm("66675f"), .24, 14 if m.detail else 8)
                w.box(s, 3.25, 4.5, .3, .24, metal("5d5347"), .3)
                for q in (-1.12, 0, 1.12):
                    w.panel(s+q, .15, .11, 7.7, TRIM, .3)
                if m.detail:
                    w.panel(s, 6.5, 4.5, .12, TRIM, .31)
                    for t in (pi/4, 3*pi/4):
                        m.beam(w.pt(s, 6.65, .3), w.pt(s+2.15*cos(t), 6.65+2.15*sin(t), .3),
                               .055, TRIM, 4)
                m.light(*w.pt(s, 3.0, 1.8), 6, "ffd7a0")
                continue
            if k == 6 and j in (3, 5):
                step_w = step*.42
            else:
                step_w = step*.66
            shop = window("59605c") if (j*5+k) % 4 == 0 else glass("4c585a")
            w.panel(s, 1.05, step_w, 3.55, shop, .05)
            w.panel(s, 6.55, step_w, 3.2, glass("555d5c"), .05)
            if m.detail:
                w.panel(s, 3.65, step_w, .11, TRIM, .1)
                w.panel(s, 1.05, .1, 3.55, TRIM, .1)
                for q in range(1, 4):   # louvred parking openings
                    w.panel(s, 6.55+.8*q, step_w, .13, BASE, .09)
                w.panel(s, 6.34, step_w+.3, .2, TRIM, .12)
        if m.detail:
            for j in range(1, n):
                if not (k == 6 and j in (4, 5)):
                    w.panel(j*step, -.5, .5, 11.9, STONE, .07)


def tower(m):
    body = rectangle((W+E)/2, (S+N)/2, E-W, N-S)
    m.prism(body, FLOOR, TERRACE, STONE, DECK)
    south, east, north, west = m.walls(body)
    # Windows sit between the balcony bays, mirrored on the two street ends.
    for face, w, y, side in ((1, south, S, -1), (3, north, N, 1)):
        def at(x):
            return x-W if side < 0 else E-x
        stack(m, w, face*10, [at(-7.0), at(5.75)], 1.95)
        for x0, x1, depth, top, code in ((-5.2, 4.1, 1.35, 9, 0), (7.4, 14.0, 1.62, 10, 4)):
            mid, width = (x0+x1)/2, x1-x0
            for i in range(LEVELS):
                z = FLOOR+i*RISE
                n = 3 if code == 0 else 2
                for j in range(n):
                    w.panel(at(mid+(j-(n-1)/2)*width*.29), z+.12, width*.25, 2.55,
                            pane(face*10, i, code+j), .05)
                if i:
                    arc = bow(x0, x1, y, depth, side, 8 if m.detail else 4)
                    m.prism(arc, z-.2, z+.04, TRIM, bottom=m.detail)
                    rail(m, arc, z)
            if top == 10:               # solid crescent parapet, on the roof plan too
                arc = bow(x0, x1, y, depth, side, 8 if m.detail else 4)
                m.prism(arc, TERRACE-.45, TERRACE, TRIM, DECK, bottom=True)
                for a, b in zip(arc, arc[1:]):
                    f = m.wall(a, b)
                    f.box(f.length/2, TERRACE, f.length+.05, .24, .95, TRIM, -.1)
        w.box(w.length/2, TERRACE-.75, w.length, .3, .4, TRIM, .12)
        w.box(w.length/2, TERRACE, w.length, .28, 1.0, TRIM, -.12)
    # Balconies on the park side stand 1.4 m proud between paired-window bays.
    stack(m, west, 50, [6.0, 8.25, 30.2, 32.45], 1.5)
    for i in range(LEVELS):
        z = FLOOR+i*RISE
        for j in range(6):
            west.panel(11.55+j*3.08, z+.12, 2.5, 2.55, pane(57, i, j), .05)
        if i:
            m.box(W-.7, -1.1, z-.2, 1.4, 18.6, .24, TRIM)
            path = [(W, 8.2), (W-1.4, 8.2), (W-1.4, -10.4), (W, -10.4)]
            rail(m, path, z)
    for y in (8.2, 2.0, -4.2, -10.4):
        m.box(W-.22, y, FLOOR, .44, .62, TERRACE-FLOOR, STONE, top=TRIM)
    west.box(west.length/2, TERRACE-.75, west.length, .3, .4, TRIM, .12)
    west.box(west.length/2, TERRACE, west.length, .28, 1.0, TRIM, -.12)
    # The east side is plain. Its regular openings are inferred.
    stack(m, east, 70, [3.0+4.05*j for j in range(9)], 1.7)
    turret(m, 80, 15.75)
    turret(m, 90, -17.95)


def crown(m):
    # Roof terrace and pool within the shade structures.
    pergola(m, -11.9, -1, 3.4, 27.2, "y")
    pergola(m, -1.6, 16.1, 12.8, 3.6, "x")
    pergola(m, -4.0, -18.2, 8.0, 3.6, "x")
    m.box(-4.4, -7.1, TERRACE, 6.6, 5.2, 1.2, "b69a78")
    pool = [(-9.2, 6.8), (-7.9, -2.9), (-3.0, -3.6), (-1.9, -.4), (-5.2, 2.0), (-7.5, 7.2)]
    m.prism(pool, TERRACE, TERRACE+.16, "eee9dd", water("62bfd0"))
    if m.detail:
        for a, b in zip(pool, pool[1:]+pool[:1]):
            m.beam((*a, TERRACE+.2), (*b, TERRACE+.2), .14, "f1ece2", 4)
        for x, y, w, d in ((-6.4, 11.2, 5.4, 1.2), (-2.3, 9.4, 1.2, 4.0), (-8.6, -13.6, 1.2, 3.4)):
            m.box(x, y, TERRACE, w, d, .55, "a99b86", top="64824f")
        for i in range(5):
            m.box(-2.2, 6.4-i*1.05, TERRACE+.18, 1.8, .55, .3, "f3efe5")
        for x, y in ((-12, 15.9), (-11, 17), (-12, -18)):
            m.column(x, y, 43.1, .55, .74, "8c5f45", 8)
    # Three measured roof blocks step up to the penthouse ridge.
    m.box(3.1, 12.4, TERRACE, 6.2, 9.4, 2.7, STONE, top="aaa8a3")
    m.box(3.1, 1.0, TERRACE, 6.2, 13.4, 4.2, STONE, top="9d9d9b")
    m.box(3.1, -13.0, TERRACE, 6.2, 14.6, 2.7, STONE, top="aaa8a3")
    f = m.wall((0, 7.7), (0, -5.7))
    for j in range(4):
        f.panel(1.9+j*3.2, TERRACE+.5, 2.4, 2.5, pane(61, 2, j), .05)
    g = m.wall((0, -5.7), (0, -20.3))
    for j in range(4):
        g.panel(2.1+j*3.4, TERRACE+.3, 2.4, 2.0, pane(63, 3, j), .05)
    # Long penthouse roof: twin ridges around a sunken equipment trough.
    x0, x1, x2, x3 = 5.9, 7.55, 12.85, 14.45
    y0, y1, y2, y3 = -20.4, -19.3, 17.0, 18.2
    m.prism([(x0, y0), (x3, y0), (x3, y3), (x0, y3)], TERRACE, EAVE, STONE, cap=False)
    low = [(x0, y0, EAVE), (x3, y0, EAVE), (x3, y3, EAVE), (x0, y3, EAVE)]
    high = [(x1, y1, CREST), (x2, y1, CREST), (x2, y2, CREST), (x1, y2, CREST)]
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], high[j], high[i], ROOF)
    m.wall((x0, y0), (x3, y0)).box((x3-x0)/2, EAVE-.25, x3-x0+.3, .4, .32, TRIM, .1)
    m.wall((x3, y0), (x3, y3)).box((y3-y0)/2, EAVE-.25, y3-y0+.3, .4, .32, TRIM, .1)
    m.wall((x3, y3), (x0, y3)).box((x3-x0)/2, EAVE-.25, x3-x0+.3, .4, .32, TRIM, .1)
    a, b, c, d = 8.05, 12.35, -18.6, 16.3
    ridge = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
    m.cap(ridge, CREST, "91877f", holes=[[(a, c), (a, d), (b, d), (b, c)]])
    for p, q in (((a, c), (a, d)), ((a, d), (b, d)), ((b, d), (b, c)), ((b, c), (a, c))):
        m.quad((*p, 50.5), (*q, 50.5), (*q, CREST), (*p, CREST), "91877f")
    m.cap([(a, c), (b, c), (b, d), (a, d)], 50.5, "a3a4a3")
    m.box((a+b)/2, -14.9, 50.5, b-a, 7.3, 1.8, "a3a4a3", bottom=False)
    m.box((a+b)/2, 13.6, 50.5, b-a, 5.2, .8, "d9dad5", bottom=False)
    for x, y in ((8.4, -17), (12.2, -16.8), (10.4, 16.0)):
        m.column(x, y, 50.5, .2, 54.7-50.5, metal("a4a7a5"), 6)
    if m.detail:
        for i in range(4):
            m.box(10.2, 8-i*4.7, 50.5, 1.1, 1.1, .75, "7e8586")
        for i in range(2):
            m.box(9.6+1.35*i, -14, 52.3, .8, 2.6, .28, "6f7576")


EAVE, CREST = 48.0, 53.3


def annex(m):
    """Low garage strip on the shared lot line, with its measured roof steps."""
    x0, x1 = E, 29
    parts = ((-19.5, -13, 9.1), (-13, -6, 10.6), (-6, 10.5, 7.0), (10.5, 19.4, 9.4))
    for y0, y1, z in parts:
        m.box((x0+x1)/2, (y0+y1)/2, -1.8, x1-x0, y1-y0, z+1.8, BASE, top="a9a59c")
    for a, b, z, face in (((x0, -19.5), (x1, -19.5), 9.1, 0), ((x1, 19.4), (x0, 19.4), 9.4, 1)):
        w = m.wall(a, b)
        w.box(w.length/2, z-.4, w.length, .4, .55, TRIM, .12)
        w.box(w.length/2, 5.35, w.length, .24, .32, TRIM, .08)
        for j in range(3):
            s = w.length*(j+.5)/3
            w.panel(s, 1.0 if j != 1 else .9, 3.3, 3.6,
                    "4b4f4d" if j == 1 else window("59605c") if j == 2 else glass("4c585a"), .05)
            w.panel(s, 6.3, 3.3, 1.7, glass("555d5c"), .05)
    # Close the neighbouring survey shell where the tight cut opens it.
    PARTY = 28.97
    m.quad((PARTY, 19.55, -1.8), (PARTY, -19.55, -1.8),
           (PARTY, -19.55, SHELL), (PARTY, 19.55, SHELL), "b8b2a8")


SHELL = 55.6


def build(m):
    podium(m)
    tower(m)
    crown(m)
    annex(m)
