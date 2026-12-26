"""Binh Tay Market, Ho Chi Minh City. Tiled halls around a court, with a clock tower gate.

Overall length and width are published and the site follows an Open Buildings outline.
Roof tiers, tower, court and stalls are rounded estimates judged by eye. Metres, with
the Thap Muoi Street front on -Y.
"""
from art import ceramic, glass, pavers, rectangle, shingle, warm, washed

W, D = 108.6/2, 89.2/2           # published overall size, halved
COURT = (25.0, 15.5)             # half size of the open court

PLACE = dict(name="Binh Tay Market", at=[106.65107533, 10.74937515], angle=-169.6,
             group="attraction", view=[0, -14, 6, 17.1, 58, 200], detail=60,
             replace=[[[-W, -D], [W, -D], [W, D], [-W, D]]],
             lot=dict(ground=[-W-3, -D-5, W+3, D+2.6], surface="plaza"))

WALL = "e9bd60"
TRIM = "f3d991"
SHADE = "cc9c48"
TILE = shingle("b86d50")
EDGE = "6f8a72"
LATTICE = "f2e8ce"
DARK = glass("443a33")
BLUE = ceramic("6f93bf")
GOODS = ("b0665a", "5f8796", "c9984f", "6f8f6d", "c8b48f", "a58a72")


def slopes(m, a, b, z0, z1, paint=TILE, inward=False):
    """Four roof planes between two centred boxes given as half sizes."""
    p = rectangle(0, 0, 2*a[0], 2*a[1])
    q = rectangle(0, 0, 2*b[0], 2*b[1])
    for i in range(4):
        j = (i+1) % 4
        s = [(*p[i], z0), (*p[j], z0), (*q[j], z1), (*q[i], z1)]
        m.quad(*(s[::-1] if inward else s), paint)


def shrink(k):
    return (W-k, D-k)


def halls(m):
    """Two roof tiers and a raised ridge run around the court."""
    # Stalls behind an open arcade, then a pent roof.
    m.prism(rectangle(0, 0, 2*W-3, 2*D-3), 0, 5.2, WALL, cap=False)
    slopes(m, (W+2.7, D+2.1), shrink(2.6), 3.6, 5.1)
    m.prism(rectangle(0, 0, 2*W-5.2, 2*D-5.2), 5, 7, WALL, cap=False)
    slopes(m, shrink(1.1), shrink(10), 6.7, 9.5)
    m.prism(rectangle(0, 0, 2*W-20, 2*D-20), 9.4, 10.7, WALL, cap=False)
    inner = COURT[0]+7, COURT[1]+7
    ridge = ((W-10+inner[0])/2, (D-10+inner[1])/2)
    slopes(m, shrink(9), ridge, 10.4, 12.6)
    slopes(m, (inner[0]-1, inner[1]-1), ridge, 10.4, 12.6, inward=True)
    slopes(m, (COURT[0]-1.4, COURT[1]-1.4), inner, 6.4, 9.5, inward=True)
    p = rectangle(0, 0, 2*inner[0], 2*inner[1])
    m.sides(p[::-1], 9.4, p[::-1], 10.7, WALL)
    c = rectangle(0, 0, 2*COURT[0], 2*COURT[1])
    m.sides(c[::-1], 0, c[::-1], 6.9, WALL)
    # Open passages and lattice vents look onto the court.
    for k, (a, b) in enumerate(zip(c[1:]+c[:1], c)):
        wall = m.wall(a, b)
        n = round(wall.length/4.4)
        step = wall.length/n
        for i in range(n):
            wall.panel((i+.5)*step, .1, step-1.1, 3.4, warm("8c6a48") if (i*3+k) % 5 == 0 else DARK, .06)
            wall.panel((i+.5)*step, 4.6, step-1.3, 1.1, LATTICE, .06)
        wall.box(wall.length/2, 3.8, wall.length, 1.2, .25, TRIM, .3)
    # Eaves and ridges.
    for (hx, hy), z in (((W+2.7, D+2.1), 3.55), (shrink(1.1), 6.65), (shrink(9), 10.35)):
        for wall in m.walls(rectangle(0, 0, 2*hx, 2*hy)):
            wall.box(wall.length/2, z, wall.length, .3, .28, TRIM, -.1)
    r = [(*v, 12.65) for v in rectangle(0, 0, 2*ridge[0], 2*ridge[1])]
    m.rail(r, .28, EDGE, 4, True)
    for i, v in enumerate(rectangle(0, 0, 2, 2)):
        sx, sy = (1 if v[0] > 0 else -1), (1 if v[1] > 0 else -1)
        m.beam((sx*(W-1.1), sy*(D-1.1), 6.8), (sx*(W-10), sy*(D-10), 9.6), .22, EDGE, 4)
        m.beam((sx*(W+2.7), sy*(D+2.1), 3.7), (sx*(W-2.6), sy*(D-2.6), 5.2), .2, EDGE, 4)
    # Shop fronts between posts. A scattered third are lit at night.
    for k, wall in enumerate(m.walls(rectangle(0, 0, 2*W-3, 2*D-3))):
        n = round(wall.length/4.2)
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            if k == 0 and abs(s-wall.length/2) < 8:
                continue
            on = (i*7+k*3) % 10 < 4
            wall.panel(s, .1, step-.6, 3, warm("8c6a48") if on else DARK, .05)
            if m.detail:
                wall.panel(s, .1, step-.9, 1, GOODS[(i*5+k) % 6], .12)
                wall.panel(s, 2.7, step-.7, .55, GOODS[(i*3+k+1) % 6], .14)
                wall.box(s+step/2, 0, .5, .5, 3.5, TRIM, 1.6)
    for k, wall in enumerate(m.walls(rectangle(0, 0, 2*W-5.2, 2*D-5.2))):
        n = round(wall.length/(4.2 if m.detail else 12.6))
        wall.row(n, 5.35, 1.15, wall.length/n-.9, lambda i: LATTICE if i % 4 else DARK, out=.06)
    for wall in m.walls(rectangle(0, 0, 2*W-20, 2*D-20)):
        n = round(wall.length/(3.4 if m.detail else 10.2))
        wall.row(n, 9.65, .75, wall.length/n-.7, DARK, out=.05)


def corners(m):
    """A small square lantern roof at each corner of the ring."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*(W-14.5), sy*(D-14.5)
            m.box(x, y, 9, 8, 8, 4, WALL, top=False, bottom=False)
            for wall in m.walls(rectangle(x, y, 8, 8)):
                wall.row(3, 11.3, 1.2, 1.9, LATTICE, margin=.5, out=.06)
            m.prism(rectangle(x, y, 11, 11), 12.8, 15.2, TILE, roof=rectangle(x, y, 1.2, 1.2), bottom=True, cap=EDGE)
            m.column(x, y, 15.1, .3, 1.1, EDGE, 6, .08)


def gable(m, w, z, half, rise, wall, trim, out):
    """Low stepped gable end facing the street."""
    a, b, c = w.pt(-half+w.length/2, z, out), w.pt(half+w.length/2, z, out), w.pt(w.length/2, z+rise, out)
    m.tri(a, b, c, wall)
    m.rail([a, c, b], .3, trim, 5)


def side_gates(m):
    """Plain gabled entrances in the middle of the other three sides."""
    for a, b, half in (((W-1, -6.5), (W-1, 6.5), W), ((-W+1, 6.5), (-W+1, -6.5), W), ((6.5, D-1), (-6.5, D-1), D)):
        w = m.wall(a, b)
        c = w.length/2
        x, y = w.xy(c, -4.5)
        m.box(x, y, 0, 13, 11, 7.6, WALL, w.angle, bottom=False)
        w.panel(c, 0, 6, 4.6, DARK, 1.06)
        w.panel(c, 5.2, 7.4, 1.3, SHADE, 1.06)
        gable(m, w, 7.8, 6.8, 3.4, WALL, TRIM, 1.1)
        p = [w.pt(c-7.6, 7.6, 1.9), w.pt(c+7.6, 7.6, 1.9)]
        q = [w.pt(c-7.6, 7.6, -10), w.pt(c+7.6, 7.6, -10)]
        r0, r1 = w.pt(c, 11.4, 1.1), w.pt(c, 11.4, -10)
        m.quad(p[1], q[1], r1, r0, TILE)
        m.quad(q[0], p[0], r0, r1, TILE)
        m.tri(q[1], q[0], r1, WALL)


def hipped(m, x, y, hx, hy, kx, ky, z, h):
    """Broad eaves with an upturned glazed edge."""
    m.prism(rectangle(x, y, 2*hx, 2*hy), z, z+h, TILE, roof=rectangle(x, y, 2*kx, 2*ky), bottom=True)
    for wall in m.walls(rectangle(x, y, 2*hx, 2*hy)):
        wall.box(wall.length/2, z-.22, wall.length+.1, .3, .3, TRIM)
    eave, top = rectangle(x, y, 2*hx, 2*hy), rectangle(x, y, 2*kx, 2*ky)
    for p, q in zip(eave, top):
        m.beam((*p, z+.15), (*q, z+h+.1), .2, EDGE, 4)
        m.beam((*p, z+.15), (x+(p[0]-x)*1.06, y+(p[1]-y)*1.06, z+.95), .16, EDGE, 4, .05)


def clock_gate(m):
    y = -D                       # street face of the market
    # Portal with a tall entrance and a tiled hood.
    m.box(0, y+2.95, 0, 13.2, 11.7, 8.1, WALL, bottom=False)
    front = m.wall((-6.6, y-2.9), (6.6, y-2.9))
    front.panel(6.6, 0, 6.8, 4.7, DARK, .05)
    front.panel(6.6, .2, 2.6, 4.3, warm("8c6a48"), .1)
    front.panel(6.6, 5.1, 8, 1.7, SHADE, .06)
    for s in (-1, 1):
        front.box(6.6+s*4.4, 0, .9, .35, 7.6, TRIM, .1)
        front.panel(6.6+s*5.6, .9, 1.2, 2.6, LATTICE, .06)
        for x in (6.2, 3.8):
            m.beam((s*x, y-2.9, 6), (s*x, y-4, 7.7), .22, TRIM, 4)
    m.box(0, y-1.8, 7.7, 17.4, 4.8, .35, TRIM)
    m.quad((-8.9, y-4.4, 8), (8.9, y-4.4, 8), (8.9, y-1.2, 9.1), (-8.9, y-1.2, 9.1), TILE)
    for s in (-1, 1):
        t = [(s*8.9, y-4.4, 8), (s*8.9, y-1.2, 8), (s*8.9, y-1.2, 9.1)]
        m.tri(*(t if s > 0 else t[::-1]), TRIM)
    # Gable filled with blue and white ceramic.
    m.prism([(-6.4, y-1.2), (6.4, y-1.2), (6.4, y+2), (-6.4, y+2)], 8, 9.6, WALL)
    w = m.wall((-6.4, y-1.2), (6.4, y-1.2))
    w.panel(6.4, 8.95, 8.2, .5, BLUE, .06)
    m.tri(w.pt(0, 9.6), w.pt(12.8, 9.6), w.pt(6.4, 12.7), WALL)
    m.tri(w.pt(2.3, 9.8, .06), w.pt(10.5, 9.8, .06), w.pt(6.4, 11.9, .06), BLUE)
    m.rail([w.pt(0, 9.6), w.pt(6.4, 12.75), w.pt(12.8, 9.6)], .3, TRIM, 5)
    for s in (-1, 1):
        q = [(s*6.4, y-1.2, 9.6), (s*6.4, y+4, 9.6), (0, y+4, 12.7), (0, y-1.2, 12.7)]
        m.quad(*(q if s > 0 else q[::-1]), TILE)
    # Broad middle storey under a deep bracketed roof.
    cy = y+7.2
    m.box(0, cy, 8, 15, 12, 5.3, WALL, bottom=False)
    for wall in m.walls(rectangle(0, cy, 15, 12)):
        wall.row(4, 11.3, 1.4, 2.6, LATTICE, margin=.8, out=.07)
        if m.detail:
            wall.row(4, 11.55, .16, 2.3, SHADE, margin=.8, out=.1)
            wall.row(4, 12.2, .16, 2.3, SHADE, margin=.8, out=.1)
            for i in range(5):
                s = .4+i*(wall.length-.8)/4
                m.beam(wall.pt(s, 10.6, .1), wall.pt(s, 12.8, 2.3), .17, TRIM, 4)
    hipped(m, 0, cy, 10.6, 9, 4.7, 3.6, 13, 2)
    # Clock stage and its cap.
    m.box(0, cy, 14.6, 8.6, 6.6, 3.7, WALL, bottom=False)
    for k, wall in enumerate(m.walls(rectangle(0, cy, 8.6, 6.6))):
        c = wall.length/2
        for s in (-1, 1):
            wall.panel(c+s*c*.68, 15.6, 1.4 if k % 2 == 0 else 1.1, 2.1, LATTICE, .06)
        if m.detail:
            wall.clock(c, 16.7, 1.05, .12, ink="3f5563", hour=9, minute=50)
        else:
            wall.panel(c, 15.8, 1.8, 1.8, TRIM, .1)
    hipped(m, 0, cy, 5.6, 4.6, 3, 1.1, 18.1, 1.1)
    m.box(0, cy, 19.1, 6.2, .5, .55, EDGE)
    if m.detail:
        # Glazed ridge beasts in outline.
        for s in (-1, 1):
            m.rail([(s*2.9, cy, 19.6), (s*2.3, cy, 20.1), (s*1.6, cy, 19.8), (s*1, cy, 20.2), (s*.5, cy, 19.9)], .16, EDGE, 5)
        m.column(0, cy, 19.6, .32, .9, EDGE, 7, .1)
    m.beam((0, cy, 19.6), (0, cy, 22), .05, "8f949a", 4)


def court(m):
    m.box(0, 0, 0, 2*COURT[0]-.1, 2*COURT[1]-.1, .1, pavers("c3b39a"), bottom=False)
    for x in (-13, 13):
        m.box(x, 0, .1, 14, 14, .35, "7f9d62", bottom=False)
        for i, (dx, dy) in enumerate(((-4, -4), (4, -3), (-3, 4), (4, 4))):
            if m.detail or i % 2:
                m.tree(x+dx, dy, .4, 6.5+i*.6)


def build(m):
    halls(m)
    corners(m)
    side_gates(m)
    clock_gate(m)
    court(m)
    y = -D
    for x in (-40, -24, 24, 40):
        m.light(x, y-2, 3, 8, "ffc27a")
    for x, v, z, r in ((0, y-5, 4, 9), (-5, y-4, 10, 7), (5, y-4, 10, 7), (0, 0, 3, 9)):
        m.light(x, v, z, r, "ffcf8c")
