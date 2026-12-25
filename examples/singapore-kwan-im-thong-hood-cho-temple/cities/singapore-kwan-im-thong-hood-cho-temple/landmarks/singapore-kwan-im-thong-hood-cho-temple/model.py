"""Kwan Im Thong Hood Cho Temple. Street on -Y, +X toward Middle Road.

Plan extents follow two machine-inferred footprints. Heights, roof curves,
openings and the forecourt are original estimates.
"""
from art import glass, metal, lit, warm, standing_seam, setts

NAME = "Kwan Im Thong Hood Cho Temple"
FRONT = [(-13.5, -9), (13.5, -9), (13.5, 9), (-13.5, 9)]
REAR = [(-10.2, 9.6), (16.6, 9.6), (16.6, 25), (-10.2, 25)]
PLACE = dict(
    name=NAME, at=[103.8530155, 1.3009189], angle=50, group="attraction",
    view=[0, 0, 7, 19.85, 50, 6],
    replace=[FRONT, REAR],
    lot=dict(surface="plaza", ground=[
        (-14.8, -18.3), (14.8, -18.3), (14.8, 8.4), (17.4, 8.4), (17.4, 26),
        (-10.8, 26), (-10.8, 9.9), (-14.8, 9.9)]),
)

GREEN = standing_seam("7da08a")
JADE = "3f7560"
OCHRE = "c58035"
GOLD = "d9a040"
RED = "a02c2b"
SOFFIT = "7d2525"
STONE = "b9aa98"
TRIM = "cbbfae"
POST = "6e2b2a"
DARK = glass("28313a")
PALE = "8d9690"


def outline(cx, cy, w, d, z, lift, n):
    """Counterclockwise eave line whose corners sweep up."""
    ring = []
    corners = [(-w, -d), (w, -d), (w, d), (-w, d)]
    for (a, b), (c, e) in zip(corners, corners[1:]+corners[:1]):
        for i in range(n):
            t = i/n
            s = abs(2*t-1)**4
            ring.append((cx+a+(c-a)*t, cy+b+(e-b)*t, z+lift*s))
    return ring


def strip(m, low, high, paint):
    for i in range(len(low)):
        j = (i+1) % len(low)
        m.quad(low[i], low[j], high[j], high[i], paint)


def drop(ring, h):
    return [(x, y, z-h) for x, y, z in ring]


def eave(m, cx, cy, w, d, z, lift, n, wall, edge, deep=.55):
    """Tile edge, red rafter band and the sloping underside to the wall."""
    top = outline(cx, cy, w, d, z, lift, n)
    mid = drop(top, deep*.4)
    low = drop(top, deep)
    strip(m, mid, top, edge)
    strip(m, low, mid, RED)
    strip(m, outline(cx, cy, wall[0], wall[1], z-deep-.35, 0, n), low, SOFFIT)
    return top


def finial(m, x, y, z, side, s, paint):
    """An abstract upswept ridge end, not a figure."""
    m.beam((x, y, z), (x+side*.35*s, y, z+.65*s), .2*s, paint, 5, .15*s)
    m.beam((x+side*.35*s, y, z+.65*s), (x-side*.1*s, y, z+1.05*s), .15*s, paint, 5, .06*s)


def hall(m, cx, cy, w, d, z, top, ridge, wall, lift=.9, field=GREEN, edge=JADE, s=1., n=None, hip=OCHRE):
    """Hip-and-gable roof with a concave pitch and four swept hips."""
    n = n or (10 if m.detail else 4)
    if n % 2:
        n += 1
    rows = [0, .22, .48, .74, 1] if m.detail else [0, .48, 1]
    split = .48
    eave(m, cx, cy, w, d, z, lift, n, wall, edge, .55*s)

    def row(t):
        k = min(t/split, 1)
        return (w+(ridge-w)*k, d*(1-t), z+(top-z)*(.62*t+.38*t*t), lift*(1-k)**2)

    def line(t, side):
        a, b, h, up = row(t)
        pts = []
        for i in range(n+1):
            q = 2*i/n-1
            x, y = {0: (a*q, -b), 1: (a, b*q), 2: (-a*q, b), 3: (-a, -b*q)}[side]
            pts.append((cx+x, cy+y, h+up*q**4))
        return pts

    for t, u in zip(rows, rows[1:]):
        for side in range(4):
            if side % 2 and t >= split:
                continue
            a, b = line(t, side), line(u, side)
            step = 1 if t < split else n
            for i in range(0, n, step):
                m.quad(a[i], a[i+step], b[i+step], b[i], field)
    # Gable ends, slightly inside the verge.
    upper = [row(t) for t in rows if t >= split]
    for sx in (1, -1):
        x = cx+sx*ridge
        pts = [(x, cy-b, h) for _, b, h, _ in upper]
        pts += [(x, cy+b, h) for _, b, h, _ in upper[-2::-1]]
        for i in range(1, len(pts)-1):
            tri = (pts[0], pts[i+1], pts[i]) if sx > 0 else (pts[0], pts[i], pts[i+1])
            m.tri(*tri, OCHRE)
        for sy in (1, -1):
            path = [(cx+sx*row(t)[0], cy+sy*row(t)[1], row(t)[2]+row(t)[3]+.1*s) for t in rows]
            for a, b in zip(path, path[1:]):
                m.beam(a, b, .2*s, hip, 5 if m.detail else 3)
            if m.detail and s > .5:
                x0, y0, z0 = path[0]
                m.beam((x0, y0, z0), (x0+sx*.45*s, y0+sy*.45*s, z0+.5*s), .16*s, hip, 5, .05*s)
                x1, y1, z1 = path[1]
                m.beam((x1, y1, z1), (x1+sx*.1, y1+sy*.1, z1+.7*s), .15*s, hip, 5, .05*s)
        finial(m, cx+sx*ridge, cy, top+.35*s, sx, s, GOLD)
    m.box(cx, cy, top-.12, 2*ridge, .42*s, .62*s, OCHRE, bottom=False)
    if m.detail:
        m.box(cx, cy, top+.5*s, 2*ridge+.2*s, .56*s, .12*s, JADE)


def skirt(m, cx, cy, w, d, z, iw, id_, top, wall, lift=.55):
    n = 10 if m.detail else 4
    a = eave(m, cx, cy, w, d, z, lift, n, wall, JADE, .5)
    b = outline(cx, cy, iw, id_, top, 0, n)
    strip(m, a, b, GREEN)
    m.cap([p[:2] for p in b[::n]], top, "9b9488")
    rim = [p[:2] for p in b[::n]]
    m.edge(rim, top+.05, .17, OCHRE, 4 if m.detail else 3)
    for i in range(4):
        x, y, h = a[i*n]
        m.beam((x, y, h+.08), (*rim[i], top+.1), .17, OCHRE, 5 if m.detail else 3)
    return rim


def parapet(m, w, y0, y1, z):
    path = [(-w, y1), (-w, y0), (w, y0), (w, y1)]
    for a, b in zip(path, path[1:]):
        m.beam((*a, z+.85), (*b, z+.85), .08, PALE, 4 if m.detail else 3)
        if m.detail:
            m.beam((*a, z+.45), (*b, z+.45), .05, PALE, 3)
            k = max(2, round((abs(b[0]-a[0])+abs(b[1]-a[1]))/1.6))
            for i in range(k+1):
                t = i/k
                m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z, .17, .17, 1.12, PALE, bottom=False)


def upper_openings(m, front, right, left):
    # Three broad bays, with one occupied room and dark clerestories elsewhere.
    for i, (s, w) in enumerate(((5, 3.6), (10, 4.9), (15, 3.6))):
        front.panel(s, 11.05, w, 1.45, DARK)
        if i == 1:
            front.panel(s, 8.25, 1.7, 2.1, DARK)
        else:
            front.panel(s, 8.35, w, 1.75, glass("4a3629"))
        if i == 2:
            front.panel(s+.9, 8.5, 1.4, 1.4, warm("d79a55"), .07)
        if m.detail:
            for j in range(1, 4):
                front.box(s-w/2+w*j/4, 11.05, .07, .06, 1.45, "39403f", .06)
            for j in (1, 2, 3) if i != 1 else ():
                front.box(s-w/2+w*j/4, 8.35, .07, .06, 1.75, "5d4433", .09)
            front.box(s, 10.9, w+.2, .2, .15, TRIM, .08)
    for wall in (right, left):
        for i, s in enumerate((3.2, 8.6)):
            wall.panel(s, 11.05, 4, 1.45, DARK)
            wall.panel(s, 8.35, 4, 1.75, DARK)
            if m.detail:
                for j in (1, 2):
                    wall.box(s-2+4*j/3, 11.05, .07, .06, 1.45, "39403f", .06)
    right.panel(4.2, 8.5, 1.2, 1.4, warm("d79a55"), .07)
    for s in (.35, 2.7, 7.2, 12.8, 17.3, 19.65):
        front.box(s, 8, .42, .34, 4.5, TRIM, .14)
        if m.detail:
            front.box(s, 12.05, .6, .75, .35, TRIM, .3)


def main_hall(m):
    lower = [(-11, -5.6), (11, -5.6), (11, 7.6), (-11, 7.6)]
    m.prism(lower, 0, 7, STONE, cap=False)
    m.box(0, -1.2, .06, 26.4, 15, .3, "8f8178", bottom=False)
    front, right, _, left = m.walls(lower)
    front.panel(11, .4, 5.4, 4.2, glass("2a2322"))
    front.panel(11, .45, 3.2, 2.7, warm("c98744"), .07)
    for s in (3.6, 7, 15, 18.4):
        front.panel(s, .4, 2.5, 3.6, glass("332827"))
    front.panel(7, 1, 1.1, 1.8, warm("b87842"), .07)
    front.panel(18.4, 1, 1.1, 1.8, warm("b87842"), .07)
    front.panel(11, 5.3, 21, .75, GOLD)
    for wall in (right, left):
        for s in (3, 7, 10.5):
            wall.panel(s, 1, 2, 3, DARK)
    for x in (-12.7, -9.4, -6.2, -3.1, 3.1, 6.2, 9.4, 12.7):
        m.column(x, -8, .3, .3, 6.2, POST, 10 if m.detail else 5, cap=False)
    for x in (-12.7, 12.7):
        for y in (-3, 2.5, 7.6):
            m.column(x, y, .3, .3, 6.2, POST, 8 if m.detail else 4, cap=False)
    skirt(m, 0, 0, 13.5, 9, 7, 11.4, 7, 8.05, (11, 5.6))
    parapet(m, 11.1, -6.7, 6.7, 8.05)

    upper = [(-10, -5.3), (10, -5.3), (10, 6.3), (-10, 6.3)]
    m.prism(upper, 8, 12.6, STONE, cap=False)
    f, r, _, l = m.walls(upper)
    upper_openings(m, f, r, l)
    hall(m, 0, .5, 12.3, 8.3, 13, 18.1, 7.2, (10, 5.8), 1.05)
    # Small ridge jewel between two low waves.
    m.column(0, .5, 18.6, .32, .45, GOLD, 8, .2)
    m.ellipsoid(0, .5, 19.3, .26, .26, .32, RED, 7 if m.detail else 4, 4 if m.detail else 3)
    if m.detail:
        for sx in (-1, 1):
            path = [(sx*(1+i*.75), .5, 18.85+(.28 if i % 2 else 0)) for i in range(8)]
            m.rail(path, .13, GOLD, 4)


def rear_hall(m):
    m.box(1.5, 8.7, 0, 13, 4.8, 11.3, STONE, top="8f8a81", bottom=False)
    base = [(-8.2, 11.3), (14.6, 11.3), (14.6, 23.3), (-8.2, 23.3)]
    m.prism(base, 0, 11.6, STONE, cap=False)
    walls = m.walls(base)
    skirt(m, 3.2, 17.3, 13.4, 7.7, 6.7, 11.4, 6, 7.6, (11.4, 6))
    for k, wall in enumerate(walls[1:]):
        count = 5 if k == 1 else 3
        for floor, z in enumerate((1.4, 8.6)):
            for i in range(count):
                s = wall.length*(i+.5)/count
                on = (i*3+floor*2+k) % 7 == 1
                wall.panel(s, z, 2.1, 1.7, DARK)
                if on:
                    wall.panel(s-.45, z+.1, .9, 1.4, warm("d79a55"), .07)
                if m.detail:
                    wall.box(s, z-.15, 2.4, .25, .15, TRIM, .1)
                    wall.box(s, z, .08, .06, 1.7, "39403f", .06)
    hall(m, 3.2, 17.3, 13.4, 7.7, 12, 16.6, 8.3, (11.4, 6), .95)
    if m.detail:
        for y in (12.3, 13.5):
            m.box(15, y, 8.3, .7, .9, .75, "d9d8d2")


def gate(m, x, y, half, height, w, d, rise, ridge, s):
    """Granite portal under a small tiled roof. All sign panels stay blank."""
    wide = .75*s
    for sx in (-1, 1):
        m.box(x+sx*half, y, 0, wide, wide*1.15, height, POST, top=False, bottom=False)
        if m.detail:
            m.box(x+sx*half, y, 0, wide+.25, wide+.4, .35, "8f8178", bottom=False)
            m.box(x+sx*(half+.15), y, height-.35, wide+.3, wide*1.7, .35, PALE)
    band = 1.15*s
    m.box(x, y, height-band, 2*half+wide, .5*s, band, POST)
    face = m.wall((x-half, y-.25*s), (x+half, y-.25*s))
    face.panel(half, height-band+.18*s, 2*half-wide-.15, band-.36*s, "24717c", .05)
    face.panel(half, height-band+.18*s, half*.66, band-.36*s, GOLD, .09)
    if m.detail:
        n = 4 if s > .8 else 2
        for i in range(n):
            bx = x-half+2*half*i/(n-1)
            m.box(bx, y, height, .4*s, d*1.35, .3*s, PALE)
    hall(m, x, y, w, d, height+.62*s, height+.62*s+rise, ridge, (half, .3), .5*s,
         OCHRE, JADE, .55*s+.05, 8 if m.detail else 2, JADE)
    count = 5 if s > .8 else 3
    for i in range(count):
        gx = x-w*.88+2*w*.88*i/(count-1)
        gz = height+.18*s
        if m.detail:
            m.ellipsoid(gx, y-d+.12, gz, .17, .17, .17, lit("fff0d2"), 7, 4)
        elif i % 2 == 0:
            m.box(gx, y-d+.12, gz-.14, .26, .26, .28, lit("fff0d2"))


def garden_wall(m, a, b):
    y = -15.6
    mid, wide = (a+b)/2, b-a
    m.box(mid, y, 0, wide, .42, 2.3, "bd7430", top=False, bottom=False)
    for sy in (-1, 1):
        m.quad(*[(p, y+q, h) for p, q, h in (
            ((a, -.5, 2.25), (b, -.5, 2.25), (b, 0, 2.75), (a, 0, 2.75)) if sy < 0 else
            ((b, .5, 2.25), (a, .5, 2.25), (a, 0, 2.75), (b, 0, 2.75)))], OCHRE)
    face = m.wall((a, y-.21), (b, y-.21))
    face.panel(wide/2, .95, wide*.62, .95, "2c7780", .05)
    m.box(mid, y-.62, 0, wide-.1, .8, .5, "7a5148", bottom=False)
    if m.detail:
        m.beam((a, y, 2.78), (b, y, 2.78), .13, OCHRE, 5)
        for i in range(int(wide/.42)):
            q = a+.2+i*.42
            m.beam((q, y-.55, 2.27), (q, y-.02, 2.8), .07, GOLD, 4)
        face.panel(wide/2, 1.12, wide*.5, .6, GOLD, .08)
        for q in (a+.4, b-.4):
            m.ellipsoid(q, y, 3.02, .15, .15, .2, "e8d8cc", 6, 4)


def forecourt(m):
    m.prism(PLACE["lot"]["ground"], 0, .05, setts("8b6f66"))
    m.box(0, -12.4, .05, 28.2, 5.9, .03, "77716c", bottom=False)
    gate(m, 0, -15.6, 3.25, 5.1, 4.4, 2.2, 1.35, 2.9, 1)
    for x in (-9, 9):
        gate(m, x, -15.6, 1.2, 3.55, 2.25, 1.45, .95, 1.4, .62)
    for a, b in ((-14.1, -10.5), (-7.5, -3.7), (3.7, 7.5), (10.5, 14.1)):
        garden_wall(m, a, b)
    # Plain red cloth gathered over the main opening.
    y = -15.98
    for sx in (-1, 1):
        pts = [(sx*2.88, y, 3.95), (0, y, 3.95), (0, y, 3.5), (sx*2.1, y, 3.05), (sx*2.88, y, 1.6)]
        for i in range(1, 4):
            t = (pts[0], pts[i], pts[i+1])
            m.tri(*(t if sx > 0 else t[::-1]), "b3202a")
    # Tiled link from the main portal back to the veranda.
    for sx in (-1, 1):
        a, b = (sx*2.7, -13.6, 5.35), (sx*2.7, -8.9, 5.35)
        c, d = (0, -8.9, 6.5), (0, -13.6, 6.5)
        m.quad(*((a, b, c, d) if sx > 0 else (b, a, d, c)), GREEN)
        under = (d, c, b, a) if sx > 0 else (c, d, a, b)
        m.quad(*[(x, y, z-.12) for x, y, z in under], SOFFIT)
        m.box(sx*2.7, -11.25, 5.05, .16, 4.7, .34, RED)
        for y in (-12.6, -10.2):
            m.column(sx*2.5, y, .05, .22, 5.1, POST, 8 if m.detail else 4, cap=False)
    m.beam((0, -13.6, 6.55), (0, -9, 6.55), .15, OCHRE, 4)
    # Maroon awnings over the incense court.
    maroon = standing_seam("8c3446")
    for sx in (-1, 1):
        x0, x1 = sorted((sx*3.1, sx*12.6))
        p = [(x0, -12.9, 4.7), (x1, -12.9, 4.7), (x1, -8.7, 6.15), (x0, -8.7, 6.15)]
        m.quad(*p, maroon)
        m.quad(*[(x, y, z-.05) for x, y, z in p[::-1]], "64303a")
        m.box((x0+x1)/2, -12.9, 4.4, x1-x0, .06, .32, maroon)
        m.box(sx*6, -14.3, 0, .09, .09, 7.8, metal("cfd2d1"), bottom=False)
        if m.detail:
            for x in (x0+.2, x1-.2):
                m.beam((x, -12.8, .05), (x, -12.8, 4.6), .06, metal("9a9d9c"), 5)
    m.light(0, -13, 3.5, 7, "ffb46b")
    for x in (-9, 9):
        m.light(x, -16.6, 3, 3.5, "ffd3a0")


def build(m):
    forecourt(m)
    main_hall(m)
    rear_hall(m)
