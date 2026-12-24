"""Powell Library, UCLA. An original interpretation on USGS lidar massing.

Recipe coordinates are the survey's own: site-frame metres east and north, and
NAVD88 elevation. P() and E() move them to the object origin.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, clay, glass, lit_stone, metal, warm
from details import archway, roundel

OX, OY, DATUM = 261.7, 89.2, 135.96

PLACE = dict(name="Powell Library", at=[-118.4421649, 34.0718042], angle=0,
             group="attraction", view=[0, -6, 11, 18.85, 57, 204], detail=62,
             replace=[], anchor=[0, 0, 38.5])

BRICK, DEEP = brick("b96d52"), "96503f"
STONE, TRIM = ashlar("d9c5a0"), "e6d5b3"
TILE, RIDGE = clay("c38c73"), "d3a48c"
DARK, ROOF, DUCT = glass("40505c"), "b9b6ab", "b4b7b2"
COPPER = metal("76a596")
SHADE = "54362f"
GLOW = warm("5c6260")


def P(x, y): return x-OX, y-OY
def E(z): return z-DATUM
def R(x0, x1, y0, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]


def block(m, x0, x1, y0, y1, z0, z1, paint, cap=None):
    m.prism(R(x0, x1, y0, y1), E(z0), E(z1), paint, cap)


def octagon(cx, cy, apothem, half=None):
    """Flat sides face the compass points. half stretches those four sides."""
    a, h = apothem, half or apothem*0.41421
    return [P(cx+u, cy+v) for u, v in
            ((h, -a), (a, -h), (a, h), (h, a), (-h, a), (-a, h), (-a, -h), (-h, -a))]


def pane(seed, share=3):
    """Occupied rooms are the same at both detail levels."""
    return GLOW if (seed*7+seed//3*5) % 11 < share else DARK


def arched(m, w, s, z, width, h, fill, n=6, trim=TRIM, border=.2):
    if m.detail:
        w.arch(s, z, width+2*border, h+border, trim, .05, n)
        w.arch(s, z+.05, width, h-.05, fill, .1, n)
    else:
        w.arch(s, z, width, h, fill, .07, 4)


def mullions(w, s, z, width, h):
    for u in (-.2, .2):
        w.panel(s+u*width, z+.1, .07, h-width*.32, "b9c0b9", .13)
    for t in (.24, .48, .72):
        w.panel(s, z+h*t, width, .07, "b9c0b9", .135)


def pitched(m, x0, x1, y0, y1, z0, eave, ridge, along_x, over=.3):
    """Brick block with a ridge, tiled slopes and a pale raking edge.

    A north-south wing dies into the north range, so only its south end shows.
    """
    ring = R(x0, x1, y0, y1)
    m.prism(ring, E(z0), E(eave), BRICK, cap=False)
    if along_x:
        c = (y0+y1)/2
        slopes = [((x0, y0-over), (x1, y0-over), (x1, c), (x0, c)),
                  ((x1, y1+over), (x0, y1+over), (x0, c), (x1, c))]
        ends = [((x1, y0), (x1, y1), (x1, c)), ((x0, y1), (x0, y0), (x0, c))]
    else:
        c = (x0+x1)/2
        run = y1+2.8  # the ridge passes into the taller north roof
        slopes = [((x1+over, y0), (x1+over, y1), (c, run), (c, y0)),
                  ((x0-over, y1), (x0-over, y0), (c, y0), (c, run))]
        ends = [((x0, y0), (x1, y0), (c, y0))]
    for a, b, c1, d in slopes:
        m.quad((*P(*a), E(eave)), (*P(*b), E(eave)), (*P(*c1), E(ridge)), (*P(*d), E(ridge)), TILE)
        # A shallow boxed cornice closes the underside.
        w = m.wall(P(*a), P(*b))
        w.box(w.length/2, E(eave)-.42, w.length, .56, .4, TRIM, -over+.24)
    for a, b, t in ends:
        m.tri((*P(*a), E(eave)), (*P(*b), E(eave)), (*P(*t), E(ridge)), BRICK)
        m.rail([(*P(*a), E(eave)), (*P(*t), E(ridge)), (*P(*b), E(eave))], .2, TRIM, 4)
    a, b = slopes[0][3], slopes[0][2]
    m.beam((*P(*a), E(ridge)), (*P(*b), E(ridge)), .14, RIDGE, 4)


def corbels(m, w, z, a, b, spacing=.85, rise=None):
    """A Lombard band: small shaded hoods between pale corbels."""
    if not m.detail:
        return
    n = max(2, round((b-a)/spacing))
    step = (b-a)/n
    for i in range(n):
        s = a+(i+.5)*step
        up = rise(s) if rise else 0
        w.arch(s, E(z)+up, step*.62, .66, DEEP, .045, 3)
        w.panel(s-step/2, E(z)+up-.12, .2, .32, TRIM, .06)


def stone_base(m, w, top=142.9, low=136.0):
    """Banded basement and a string course. It blends to one tone far away."""
    L = w.length
    if m.detail:
        w.box(L/2, E(low)-2.4, L+.24, .26, 2.4+top-low, STONE)
        for i in range(8):
            w.panel(L/2, E(138.65)+i*.54, L+.2, .17, "b06b51", .15)
    else:
        w.box(L/2, E(low)-2.4, L+.24, .26, 2.4+top-low, "cdae8b")
    w.box(L/2, E(top), L+.4, .42, .22, TRIM)


def gallery(m, w, a, b, n, z=143.12):
    """Blind dwarf arcade: brick niches and pale colonnettes."""
    w.panel((a+b)/2, E(z), b-a, 2.5, TRIM, .08)
    step = (b-a)/n
    if m.detail:
        for i in range(n):
            w.arch(a+(i+.5)*step, E(z)+.22, step*.62, 1.95, "aa6048", .12, 4)
    else:
        w.panel((a+b)/2, E(z)+.35, b-a-.3, 1.55, "b87c60", .12)


def great_window(m, w, s, z, width, h, seed, share=6):
    arched(m, w, s, z, width, h, pane(seed, share), 8, TRIM, .26)
    if m.detail:
        mullions(w, s, z, width, h)


def reading_room(m):
    """North range: banded base, dwarf gallery and paired tall windows."""
    x0, x1, y0, y1 = 228.5, 295.3, 79.3, 98.9
    pitched(m, x0, x1, y0, y1, 132, 154.6, 158.75, True)
    for side, (a, b) in enumerate(((x1, 271.2), (252.2, x0))):
        w = m.wall(P(a, y1), P(b, y1))
        stone_base(m, w)
        w.box(w.length/2, E(145.62), w.length+.3, .36, .24, TRIM)
        bay = w.length/3
        for i in range(3):
            c = (i+.5)*bay
            gallery(m, w, c-bay*.42, c+bay*.42, 8)
            for k in (-1, 1):
                great_window(m, w, c+k*1.72, E(146.2), 1.95, 6.35, side*6+i*2+(k > 0))
            for k in (-1, 0, 1):
                w.panel(c+k*1.75, E(139.5), 1.05, 2.05, pane(20+side*9+i*3+k), .17)
                if m.detail:
                    w.panel(c+k*1.75, E(139.5), .1, 2.05, TRIM, .19)
                    w.panel(c+k*1.75, E(137.35), .95, .62, DARK, .17)
            if m.detail:
                roundel(w, c, E(152.55), .42, DEEP, TRIM, .06, .13, 8)
                if i:
                    w.box(i*bay, E(143.12), .7, .34, 2.6, TRIM)
        corbels(m, w, 153.3, .3, w.length-.3, .9)
    for side, (a, b) in enumerate(((P(x1, y0), P(x1, y1)), (P(x0, y1), P(x0, y0)))):
        w = m.wall(a, b)
        c = w.length/2
        stone_base(m, w)
        w.box(c, E(145.62), w.length+.3, .36, .24, TRIM)
        gallery(m, w, 1.1, w.length-1.1, 18)
        for i in (-1, 0, 1):
            great_window(m, w, c+i*3.35, E(146.2), 2.6, 6.8, 13+side*3+i)
        if m.detail:
            for i in (-.5, .5):
                m.column(*w.xy(c+i*3.35, .22), E(146), .22, 4.8, TRIM, 7)
            for i in (-1, 1):
                roundel(w, c+i*6.9, E(151.4), .5, DEEP, TRIM, .06, .15, 8)
        for i in range(5):
            if side == 0 or i in (0, 4):
                w.panel(c+(i-2)*3.6, E(139.5), 1.05, 2.05, pane(41+side*5+i), .17)
        corbels(m, w, 153.4, .6, w.length-.6, .95,
                lambda s, c=c: 4.15*(1-abs(s-c)/c)-.35)


def entrance(m):
    """Gabled north pavilion, its corner turrets, triple window and porch."""
    y, xc = 100.35, 261.78
    ring = [P(270.3, 91), P(270.3, y), P(253.2, y), P(253.2, 91)]
    side, peak = E(155.25), E(158.75)
    m.sides(ring, E(132), ring, side, BRICK)
    top_n, top_s = (*P(xc, y), peak), (*P(xc, 91), peak)
    m.tri((*ring[1], side), (*ring[2], side), top_n, BRICK)
    m.quad((*ring[0], side), (*ring[1], side), top_n, top_s, TILE)
    m.quad((*ring[2], side), (*ring[3], side), top_s, top_n, TILE)
    m.rail([(*ring[1], side), top_n, (*ring[2], side)], .24, TRIM, 4)
    w = m.wall(ring[1], ring[2])
    c = w.length/2
    stone_base(m, w)
    w.box(c, E(145.62), w.length, .38, .24, TRIM)
    w.panel(c, E(143.14), w.length-3, 2.45, TRIM, .08)
    if m.detail:
        for i in range(12):
            s = c+(i-5.5)*1.13
            if abs(s-c) > 2.5:
                w.arch(s, E(143.35), .66, 2, "ad6950", .12, 4)
                roundel(w, s, E(144.7), .2, TRIM, TRIM, .14, .05, 6)
    # A broad stone arcade carries the three tall lights of the rotunda stair.
    for i in (-1, 0, 1):
        s = c+i*3.35
        w.arch(s, E(146), 3.2, 6.65, TRIM, .06, 10 if m.detail else 6)
        w.arch(s, E(146), 2.4, 6.15, GLOW if i else warm("626a68"), .12, 8 if m.detail else 5)
        if m.detail:
            mullions(w, s, E(146), 2.4, 6.15)
    for i in (-.5, .5):
        m.column(*w.xy(c+i*3.35, .3), E(145.85), .27, 4.7, TRIM, 8 if m.detail else 4)
        if m.detail:
            w.box(c+i*3.35, E(150.5), .8, .62, .45, TRIM, .24)
    roundel(w, c, E(155), .98, SHADE, TRIM, .1, .3, 16 if m.detail else 8)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            m.beam(w.pt(c, E(155), .16), w.pt(c+.8*cos(a), E(155)+.8*sin(a), .16), .05, TRIM, 3)
        corbels(m, w, 154.1, 1.6, w.length-1.6, .92,
                lambda s: 3.5*(1-abs(s-c)/c)-.1)
    for s in (-5.05, 5.05):
        for k in (-.62, .62):
            arched(m, w, c+s+k, E(139.4), .85, 2.5, pane(60+int(s+k*3)), 5)
    for x in (253.7, 269.82):
        turret(m, x, 99.35)
    porch(m)


def turret(m, x, y):
    u, v = P(x, y)
    m.box(u, v, E(132), 2.75, 3.1, E(145.7)-E(132), STONE if m.detail else "cdae8b", top=TRIM)
    m.box(u, v, E(145.7), 2.25, 2.6, 10.55, BRICK, top=False, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(u, v, E(138.65)+i*.54, 2.8, 3.15, .17, "b06b51", top=False, bottom=False)
        for i in range(9):  # pale quoins at the outer corners
            for s in (-1, 1):
                m.box(u+s*.93, v+1.12, E(146.1)+i*.72, .46, .46, .36, TRIM, top=False, bottom=False)
        for i in range(4):
            m.box(u, v, E(152.8)+i*.78, 2.32, 2.67, .39, TRIM, top=False, bottom=False)
        m.box(u, v+1.33, E(149), .2, .06, 1.6, SHADE)
    m.box(u, v, E(156.05), 2.6, 2.75, .28, TRIM)
    n = 8 if m.detail else 6
    m.column(u, v, E(156.33), .98, .55, TRIM, n)
    m.column(u, v, E(156.88), .5, 1.55, SHADE, 6, cap=False)
    for i in range(n):
        a = tau*(i+.5)/n
        m.column(u+.82*cos(a), v+.82*sin(a), E(156.88), .13, 1.55, TRIM, 5 if m.detail else 3, cap=False)
    m.column(u, v, E(158.35), 1.02, .3, TRIM, n)
    m.column(u, v, E(158.65), 1.06, 2.15, TILE, n, 0)


def porch(m):
    xa, xb, y0, y1, eave, peak = 259, 264.55, 100.35, 101.65, E(144.25), E(145.25)
    xc = (xa+xb)/2
    m.box(*P(xc, (y0+y1)/2), E(136), xb-xa, y1-y0, eave-E(136), STONE, top=False)
    a, b, t = P(xb, y1), P(xa, y1), P(xc, y1)
    c, d, q = P(xb, y0), P(xa, y0), P(xc, y0)
    m.tri((*a, eave), (*b, eave), (*t, peak), STONE)
    m.quad((*c, eave), (*a, eave), (*t, peak), (*q, peak), TRIM)
    m.quad((*b, eave), (*d, eave), (*q, peak), (*t, peak), TRIM)
    m.rail([(*a, eave), (*t, peak), (*b, eave)], .14, TRIM, 4)
    w = m.wall(a, b)
    s = w.length/2
    w.arch(s, E(137.2), 3.4, 6.35, "715044", .05, 10 if m.detail else 5)
    w.panel(s, E(137.2), 2.2, 3.55, SHADE, .09)
    w.panel(s, E(137.25), 1.7, 3, warm("b49768"), .13)
    if m.detail:
        archway(w, s, E(141.85), 1.7, .5, .2, STONE, TRIM, .22, 12)
        w.panel(s, E(140.3), 1.7, .1, SHADE, .15)
        w.panel(s, E(137.25), .1, 3, SHADE, .15)
        for k in (-1.9, 1.9):
            m.column(*w.xy(s+k, .2), E(137.2), .2, 4.4, "9c6657", 7)
            w.box(s+k, E(141.55), .55, .5, .4, TRIM, .18)
    # Platform and eight risers down to the walk, between brick cheeks.
    for i in range(8 if m.detail else 3):
        k = i if m.detail else i*3.5
        m.box(*P(261.8, 100.3+(6.6-k*.46)/2), E(135.3), 16.6, 6.6-k*.46,
              .82+k*.155, "bf7a62" if i < 7 and m.detail else "c79a80")
    for x in (252.3, 271.4):
        m.box(*P(x, 104.4), E(135), 2, 4.6, 2.35, BRICK, top=TRIM)
    for x in (256.2, 267.4):
        m.light(*P(x, 102.6), E(139.4), 9, "ffc476")
    m.light(*P(261.78, 103), E(140), 7, "ffcf8a")


def tower(m):
    """Two-stage octagon with open belfry arcades and a copper lantern."""
    cx, cy = 261.85, 89.4
    low, high = octagon(cx, cy, 9.02), octagon(cx, cy, 6.85)
    m.prism(low, E(150), E(161.4), BRICK, cap=False)
    m.prism(octagon(cx, cy, 9.36), E(161.4), E(161.68), TRIM, cap=False, bottom=True)
    m.prism(octagon(cx, cy, 9.36), E(161.68), E(162.65), TILE, cap=False, roof=octagon(cx, cy, 7.1))
    m.prism(high, E(162.5), E(166.6), BRICK, cap=False)
    m.prism(octagon(cx, cy, 7.18), E(166.6), E(166.85), TRIM, cap=False, bottom=True)
    m.prism(octagon(cx, cy, 7.18), E(166.85), E(170.45), TILE, cap=False, roof=octagon(cx, cy, .5))
    for i, w in enumerate(m.walls(low)):
        w.box(w.length/2, E(158.95), w.length+.1, .2, .26, DEEP)
        corbels(m, w, 159.9, .35, w.length-.35, .86)
        if m.detail:
            w.panel(w.length/2, E(161.05), w.length, .16, TRIM, .05)
            for k in (-2.1, 2.1):
                w.arch(w.length/2+k, E(156.7), .6, 1.5, SHADE, .06, 4)
    for w in m.walls(high):
        c = w.length/2
        if m.detail:
            w.panel(c, E(163.3), 3.75, .16, TRIM, .09)
        for k in (-1, 0, 1):
            s = c+k*1.16
            if m.detail:
                w.arch(s, E(163.45), 1.3, 2.45, TRIM, .05, 6)
            w.arch(s, E(163.45), .93, 2.2, SHADE, .09, 6 if m.detail else 3)
        for k in (-.58, .58):
            if m.detail:
                m.column(*w.xy(c+k, .16), E(163.45), .12, 1.7, TRIM, 6)
        corbels(m, w, 165.95, .3, w.length-.3, .5)
    for a, b in zip(octagon(cx, cy, 7.18), octagon(cx, cy, .5)):
        m.beam((*a, E(166.85)), (*b, E(170.45)), .11, RIDGE, 3)
    # Copper lantern. The survey's highest return is 173.52.
    u, v = P(cx, 89.3)
    n = 8 if m.detail else 6
    m.column(u, v, E(170.2), .78, .4, COPPER, n, .55)
    m.column(u, v, E(170.6), .27, 1.2, "3d5a55", 6, cap=False)
    for i in range(n):
        a = tau*(i+.5)/n
        m.column(u+.44*cos(a), v+.44*sin(a), E(170.6), .09, 1.2, COPPER, 4 if m.detail else 3, cap=False)
    m.column(u, v, E(171.8), .66, .16, COPPER, n)
    m.column(u, v, E(171.96), .56, 1.44, COPPER, n, .05)
    if m.detail:
        m.dome(u, v, E(173.36), .1, .16, COPPER, 6, 2)
    else:
        m.column(u, v, E(173.4), .06, .12, COPPER, 4)


def wing(m, x0, x1, eave, ridge, east):
    y0, y1 = 24.5, 79.3
    pitched(m, x0, x1, y0, y1, 130, eave, ridge, False)
    outer = m.wall(P(x1, y0), P(x1, y1)) if east else m.wall(P(x0, y1), P(x0, y0))
    inner = m.wall(P(x0, 41.3), P(x0, y0)) if east else m.wall(P(x1, y0), P(x1, 41.3))
    drop = eave-152.95
    for side, (w, bays) in enumerate(((outer, 8), (inner, 3))):
        bay = w.length/bays
        c = w.length/2
        w.box(c, E(134)-1, w.length+.2, .24, 5.1, STONE if m.detail else "d9c5a0")
        w.box(c, E(148.35+drop), w.length+.1, .3, .26, TRIM)
        corbels(m, w, 151.75+drop, .3, w.length-.3, .86)
        for i in range(bays):
            mid = (i+.5)*bay
            seed = 80+i*5+side*37+east*61
            for k in (-1, 0, 1):
                arched(m, w, mid+k*1.5, E(148.75+drop), 1.12, 2.5, pane(seed+k), 5, TRIM, .17)
            if side and not east:
                # Tall blind arcade on the west wing's court side.
                for k in (-1, 0, 1):
                    w.arch(mid+k*1.75, E(138.6), 1.25, 7.7, DEEP, .05, 6 if m.detail else 3)
                    for f in range(2):
                        w.panel(mid+k*1.75, E(139.2+f*3.4), .85, 2.2, pane(seed+9+f*4+k), .1)
                continue
            if m.detail:
                w.panel(mid, E(140.3), 4.5, 6.7+drop, DEEP, .035)
            for f, z in enumerate((140.6+.6*drop, 144.2+.6*drop)):
                for k in (-1, 0, 1):
                    w.panel(mid+k*1.42, E(z), 1.08, 2.5, pane(seed+7+f*8+k), .09)
                    if m.detail:
                        w.panel(mid+k*1.42, E(z+1.6), 1.08, .09, TRIM, .11)
                        w.panel(mid+k*1.42, E(z), .08, 2.5, TRIM, .115)
                if m.detail:
                    w.box(mid, E(z)-.2, 4.4, .24, .18, TRIM)
    w = m.wall(P(x0, y0), P(x1, y0))
    c = w.length/2
    w.box(c, E(133), w.length+.2, .24, 5.1, STONE if m.detail else "d9c5a0")
    rise = ridge-eave
    corbels(m, w, eave-1.35, .5, w.length-.5, 1.02,
            lambda s: rise*(1-abs(s-c)/c))
    if east:
        w.box(c, E(147.3), w.length, .2, .22, TRIM)
        for i in (-1, 0, 1):
            arched(m, w, c+i*2.6, E(147.9), 1.6, 3.2, pane(150+i), 6)
        for i in (-1, 1):
            arched(m, w, c+i*3, E(142.6), 1.35, 2.7, pane(155+i), 6)
        if m.detail:  # climbing dwarf arcade below the rake
            for i in range(-5, 6):
                s = c+i*1.12
                z = E(eave)+rise*(1-abs(i)*1.12/c)-2.35
                if abs(i) > 3 or z > E(151.4):
                    w.panel(s-.45, z, .15, .85, TRIM, .09)
        m.rail([(*P(x0, y0+.25), E(eave+.4)), (*P((x0+x1)/2, y0+.25), E(156.4)),
                (*P(x1, y0+.25), E(eave+.4))], .22, TRIM, 4)
    else:
        arched(m, w, c, E(146.9), 1.7, 3.3, pane(160), 6, TRIM, .34)
        w.box(c, E(146.1), 4.2, 1.5, .28, TRIM, .5)
        w.box(c, E(146.38), 4.2, .2, .85, TRIM, 1.15)
        for k in (-2, 2):
            w.box(c+k, E(146.38), .2, 1.2, .85, TRIM, .6)
        for i in (-1, 0, 1):
            arched(m, w, c+i*4, E(142.2), 1.4, 2.7, pane(163+i), 6)


def parapet(m, x0, x1, y0, y1, z0, deck, rim, t=.3):
    """Flat roof inside a real, thin parapet."""
    ring, hole = R(x0, x1, y0, y1), R(x0+t, x1-t, y0+t, y1-t)
    m.sides(ring, E(z0), ring, E(rim), BRICK)
    m.cap(ring, E(rim), TRIM, [hole[::-1]])
    m.sides(hole[::-1], E(deck), hole[::-1], E(rim), "b98f78")
    m.cap(hole, E(deck), ROOF)


def duct(m, path, z0, z1, width=1.1):
    for a, b in zip(path, path[1:]):
        w = m.wall(P(*a), P(*b))
        w.box(w.length/2, E(z0), w.length+width*.7, width, z1-z0, DUCT)


def centre(m):
    """Rear rotunda, the link to the tower, service decks and south front."""
    block(m, 244.4, 280.5, 57.8, 75, 132, 150.1, BRICK, ROOF)
    # Rotunda. Compass sides are a little longer than the diagonals.
    ring = octagon(261.95, 66.8, 8.05, 4.0)
    eave = octagon(261.95, 66.8, 8.35, 4.15)
    m.prism(ring, E(150), E(155.85), BRICK, cap=False)
    m.prism(eave, E(155.8), E(156.05), TRIM, cap=False, bottom=True)
    peak = (*P(261.95, 66.8), E(159.6))
    for a, b in zip(eave, eave[1:]+eave[:1]):
        m.tri((*a, E(156.05)), (*b, E(156.05)), peak, TILE)
        m.beam((*a, E(156.05)), peak, .1, RIDGE, 3)
    for k, w in enumerate(m.walls(ring)):
        if k == 3:
            continue
        corbels(m, w, 154.6, .3, w.length-.3, .8)
        n = 4 if k % 2 == 1 or k == 7 else 3
        for i in range(n):
            arched(m, w, w.length*(i+.5)/n, E(151.8), .85, 1.75, pane(170+k*4+i), 5, TRIM, .14)
    # Tiled neck between the rotunda and the tower.
    x0, x1, xc, y0, y1 = 257.55, 266.05, 261.75, 72.6, 81.2
    m.prism(R(x0, x1, y0, y1), E(150), E(155.7), BRICK, cap=False)
    for a, b, s, n in ((x0, xc, y1, y0), (x1, xc, y0, y1)):
        m.quad((*P(a, s), E(155.7)), (*P(a, n), E(155.7)), (*P(b, n), E(157.48)), (*P(b, s), E(157.48)), TILE)
    # Hip-edged shoulders either side, with a sunken flat deck.
    for side, x, y in ((-1, 250.4, 73.9), (1, 273.5, 73.0)):
        near = xc+side*4.2
        a, b = sorted((x, near))
        block(m, a, b, y, 79.4, 132, 154.5, BRICK, False)
        inner, back = x-side*2.9, y+2.7
        q = [(x, y), (near, y), (near, back), (inner, back), (inner, 81.5), (x, 81.5)]
        z = [154.5, 154.5, 155.6, 155.6, 155.6, 154.5]
        pts = [(*P(*p), E(h)) for p, h in zip(q, z)]
        for f in ((0, 1, 2, 3), (0, 3, 4, 5)):
            f = f if side < 0 else f[::-1]
            m.quad(*[pts[i] for i in f], TILE)
        a, b = sorted((inner, near))
        block(m, a, b, back, 81.5, 154.4, 155.32, BRICK, ROOF)
    block(m, 244.4, 247.2, 75, 79.4, 132, 148.5, BRICK, ROOF)
    block(m, 247.2, 250.4, 75, 79.4, 132, 145.9, BRICK, ROOF)
    block(m, 273.5, 280.5, 75, 79.4, 132, 146.0, BRICK, ROOF)
    # Low glazed monitors over the flanking rooms.
    for a, b in ((244.7, 253.6), (270.3, 278.4)):
        m.box(*P((a+b)/2, 66.8), E(150.1), b-a, 6.6, .45, TRIM, top=False, bottom=False)
        p = [(*P(u, v), E(h)) for u, v, h in ((a, 63.5, 150.55), (b, 63.5, 150.55), (b, 66.8, 151.4),
                                              (a, 66.8, 151.4), (b, 70.1, 150.55), (a, 70.1, 150.55))]
        m.quad(p[0], p[1], p[2], p[3], "8f9c98")
        m.quad(p[4], p[5], p[3], p[2], "8f9c98")
        m.tri(p[1], p[4], p[2], TRIM)
        m.tri(p[5], p[0], p[3], TRIM)
    # Surveyed duct runs and plant.
    duct(m, [(245.9, 51.8), (245.4, 60), (242.4, 62.5)], 150, 152.4, 1.8)
    duct(m, [(242.4, 62.5), (242.4, 70), (246.6, 70)], 151, 153.85, 1.7)
    duct(m, [(246.4, 71), (246.4, 75.4)], 150, 153.6, 2)
    duct(m, [(270, 59.6), (274, 58.3), (277.4, 58.4), (279.7, 60.7), (279.7, 69.8), (277.6, 73.2), (273.6, 73.8)],
         150.1, 153.3, 1.1)
    m.box(*P(274.9, 71.4), E(150.1), 2.9, 2.6, 2.65, "c6c7c0")
    m.column(*P(274.8, 61.4), E(150.1), 1.35, 2.1, "c6c7c0", 12 if m.detail else 7)
    # Late twentieth-century infill blocks and the south court front.
    parapet(m, 244.5, 252.95, 41.4, 57.8, 131, 150.15, 150.72)
    parapet(m, 271.15, 280.5, 41.4, 57.8, 131, 151.5, 152.35)
    for x, y, w, d, h in ((276.2, 51.3, 5.4, 1.4, 153), (275.2, 54.3, 1.5, 3, 152.9), (278, 54.3, 1.5, 3, 152.9)):
        m.box(*P(x, y), E(151.5), w, d, h-151.5, DUCT)
    m.box(*P(247, 48.8), E(150.15), 4, 3.2, 1.1, DUCT)
    parapet(m, 252.95, 271.15, 47.7, 57.8, 131, 147.35, 148.03)
    block(m, 253.4, 270.6, 53.7, 57.8, 146.9, 150.4, BRICK, ROOF)
    bay = [P(*p) for p in ((257.5, 53.7), (259.3, 49.7), (264.8, 49.7), (266.7, 53.7))]
    m.prism(bay, E(146.9), E(150.4), BRICK, ROOF)
    for i, (a, b) in enumerate(zip(bay, bay[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, E(150.1), w.length, .24, .3, TRIM)
        n = 4 if i == 1 else 2
        for j in range(n):
            w.panel(w.length*(j+.5)/n, E(148.25), .9, 1.35, pane(210+i*4+j), .06)
    for a, b in ((252.4, 256), (267.8, 271.6)):
        block(m, a, b, 53.6, 57.7, 146.9, 153.2, BRICK, False)
        ring = R(a-.2, b+.2, 53.4, 57.9)
        m.prism(ring, E(153.15), E(153.3), TRIM, cap=False, bottom=True)
        u, v = P((a+b)/2, 55.65)
        for p, q in zip(ring, ring[1:]+ring[:1]):
            m.tri((*p, E(153.3)), (*q, E(153.3)), (u, v, E(153.65)), TILE)
    # Small roof dormer beside the east wing's junction.
    block(m, 283, 286.2, 76.2, 79.4, 153.5, 156.5, BRICK, TILE)
    south_front(m)


def south_front(m):
    w = m.wall(P(252.95, 47.7), P(271.15, 47.7))
    c = w.length/2
    w.box(c, E(133), w.length, .2, 3.9, STONE if m.detail else "d9c5a0")
    # Five-light opening over two stacked rows of three.
    w.panel(c, E(144.1), 7.6, 2.75, TRIM, .05)
    for i in range(5):
        w.panel(c+(i-2)*1.4, E(144.3), 1.08, 2.35, pane(230+i, 4), .09)
    w.panel(c, E(135.4), 8.3, 6.75, TRIM, .11)
    for f, (z, h) in enumerate(((135.7, 2.2), (139.05, 2.8))):
        for i in (-1, 0, 1):
            w.panel(c+i*2.6, E(z), 1.8, h, pane(240+f*4+i, 4), .15)
    w.box(c, E(139), 7.3, .3, .16, TRIM, .25)
    w.box(c, E(139.85), 7.3, .3, .16, TRIM, .25)
    if m.detail:
        for i in range(21):
            w.box(c+(i-10)*.35, E(139.16), .13, .13, .7, TRIM, .25)
        for z in (138.9, 140.3, 141.7, 146.9, 147.4):
            for s in (2.4, w.length-2.4):
                w.panel(s, E(z), 4.6, .14, TRIM, .04)
    for x, face in ((248.7, 244.5), (275.8, 271.15)):
        b = m.wall(P(face, 41.4), P(face+(8.45 if x < 260 else 9.35), 41.4))
        q = b.length/2
        for f, z in enumerate((140.3, 143.8, 147.6)):
            for k in (-.8, .8):
                b.panel(q+k, E(z), 1.15, 2.05, pane(int(x)+f*3+(k > 0)), .07)
            if m.detail:
                b.box(q, E(z)-.18, 3.2, .22, .16, TRIM)
                b.panel(q, E(z)+2.75, b.length-1.2, .16, DEEP, .05)


def annex(m):
    """Surveyed low block at the west gable. Its wall openings are estimated."""
    parapet(m, 221, 228.6, 85, 91.5, 130, 146.3, 146.55)
    w = m.wall(P(221, 91.5), P(221, 85))
    w.box(w.length/2, E(131), w.length+.2, .22, 8, STONE if m.detail else "cdae8b")
    for i in (-1, 1):
        arched(m, w, w.length/2+i*1.5, E(141.4), 1.2, 2.8, pane(260+i), 5)


def build(m):
    reading_room(m)
    entrance(m)
    tower(m)
    wing(m, 229.75, 244.4, 150.8, 153.8, False)
    wing(m, 280.55, 295.2, 152.95, 155.95, True)
    centre(m)
    annex(m)
