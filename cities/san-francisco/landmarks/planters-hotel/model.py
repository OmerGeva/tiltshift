"""Planters Hotel, 282 Second Street and 606 Folsom Street, completed about 1907.

Metres in a frame turned to the street grid. +X faces Folsom Street and +Y
faces Second Street, so the corner entrance is at (+X, +Y). See source.json.
"""
from art import glass, metal, warm, window

PLACE = dict(name="Planters Hotel", at=[-122.3971121, 37.7855474], angle=-45,
             group="building", order=60, view=[1, 0, 6.5, 19.5, 57, -68], detail=54,
             replace=[[[-14, -13.8], [12.3, -13.8], [12.3, 13.4], [-14, 13.4]]])

X0, X1, Y0, Y1 = -12.1, 12.4, -15.35, 12.65    # walls
XW, YW = -14.15, 5.0                           # deeper wing on Second Street
TOP = 13.95                                    # cornice edge and parapet
NOTCH, SOFFIT = 2.3, 3.6                       # recessed corner entrance

WALL, SHADE, TRIM = "cabda8", "aca08c", "9a947c"
CORNICE, UNDER, OCHRE = "a39d85", "827c68", "c0824c"
ROOF, RIM, PLANT, PLANT_TOP = "d5d6d3", "c5c4bd", "bdbebb", "d0d1ce"
DARK, BLIND, SHOP = glass("4b5254"), glass("8a8374"), glass("3f4a4c")
STEEL = metal("aeb1b0")

SILLS, HEAD = (5.05, 7.65, 10.6), 1.8
# Bays as (distance along the wall, windows, sash width, spacing).
FOLSOM = [(1.7, 1, 1.05, 0), (5.2, 2, 1.05, 1.42), (9.8, 2, 1.05, 1.42), (14.4, 2, 1.05, 1.42),
          (19.0, 2, 1.05, 1.42), (22.6, 1, 1.05, 0), (26.3, 1, 1.05, 0)]
SECOND = [(2.1, 1, .95, 0), (7.0, 2, .95, 1.3), (11.25, 1, .95, 0), (13.28, 1, .95, 0),
          (15.3, 1, .95, 0), (19.6, 2, .95, 1.3), (24.45, 1, .95, 0)]


def pane(face, floor, n):
    """The same few rooms are occupied at both levels of detail."""
    h = (face*4177 + floor*7919 + n*2621 + floor*n*613) % 101
    return warm("a89c78") if h < 9 else window("8b8b7a") if h < 17 else BLIND if h < 42 else DARK


def slab(w, a, b, lo, hi, out, tint, top=None):
    """A block standing off a wall. The hidden rear is never drawn."""
    m, p = w.model, w.pt
    m.quad(p(a, lo, out), p(b, lo, out), p(b, hi, out), p(a, hi, out), tint)
    m.quad(p(a, lo, 0), p(a, lo, out), p(a, hi, out), p(a, hi, 0), tint)
    m.quad(p(b, lo, out), p(b, lo, 0), p(b, hi, 0), p(b, hi, out), tint)
    m.quad(p(a, hi, out), p(b, hi, out), p(b, hi, 0), p(a, hi, 0), top or tint)
    m.quad(p(a, lo, 0), p(b, lo, 0), p(b, lo, out), p(a, lo, out), tint)


def course(m, lo, hi, e, tint, e2=None, bottom=True, top=True):
    """A moulding along both streets that turns the corner in one piece."""
    e2 = e if e2 is None else e2

    def line(d, z):
        return [(X1+d, Y0, z), (X1+d, Y1+d, z), (XW, Y1+d, z)]
    a, b, wall, foot = line(e, lo), line(e2, hi), line(0, hi), line(0, lo)
    for i in (0, 1):
        m.quad(a[i], a[i+1], b[i+1], b[i], tint)
        if top:
            m.quad(b[i], b[i+1], wall[i+1], wall[i], tint)
        if bottom:
            m.quad(foot[i], foot[i+1], a[i+1], a[i], UNDER)
    m.quad(foot[0], a[0], b[0], wall[0], tint)
    m.quad(a[2], foot[2], wall[2], b[2], tint)


def upper_floors(m, w, face, bays):
    count = 0
    for s, n, width, gap in bays:
        span = (n-1)*gap+width
        for k, z in enumerate(SILLS):
            a, b = s-span/2-.16, s+span/2+.16
            w.panel(s, z-.12, b-a, HEAD+.24, TRIM, .05)
            for j in range(n):
                c = s+(j-(n-1)/2)*gap
                w.panel(c, z, width, HEAD, pane(face, k, count+j), .09)
                if m.detail:
                    w.panel(c, z+HEAD/2-.035, width, .07, TRIM, .12)
            if m.detail:
                slab(w, a-.06, b+.06, z-.22, z-.1, .2, TRIM)
            if k != 1:
                top = z+HEAD
                if m.detail:
                    slab(w, a-.1, b+.1, top+.13, top+.29, .26, CORNICE)
                    for e in (a+.02, b-.02):
                        w.panel(e, top-.18, .16, .32, CORNICE, .14)
                    for j in range(n):  # a plain raised keystone, no copied ornament
                        w.panel(s+(j-(n-1)/2)*gap, top-.03, .26, .17, CORNICE, .14)
                else:
                    w.panel(s, top+.12, b-a+.2, .17, CORNICE, .1)
        count += n


def shopfront(m, w, s, width, lo, hi, tint, lights=1):
    w.panel(s, lo-.13, width+.28, hi-lo+.26, TRIM, .05)
    w.panel(s, lo, width, hi-lo, tint, .09)
    if m.detail:
        for j in range(1, lights):
            w.panel(s-width/2+width*j/lights, lo, .08, hi-lo, TRIM, .12)
        slab(w, s-width/2-.2, s+width/2+.2, lo-.22, lo-.1, .18, TRIM)


def entrance(m, w, s, ground, width, tint):
    """Dark doors between ochre panels and plain pilasters."""
    half = width/2
    w.panel(s, ground, width+1.7, 3.6-ground, OCHRE, .045)
    w.panel(s, ground, width, 3.1-ground, tint, .09)
    for e in (-1, 1):
        c = s+e*(half+1.0)
        if m.detail:
            slab(w, c-.2, c+.2, -1, 3.45, .2, WALL)
            slab(w, c-.27, c+.27, 3.45, 3.62, .27, CORNICE)
        else:
            w.panel(c, -1, .4, 4.6, WALL, .1)
    if m.detail:
        w.panel(s, 2.45, width, .1, TRIM, .12)
        for j in range(3):
            w.panel(s-half+width*j/2, ground, .1, 3.1-ground, TRIM, .12)


def deck_height(y):
    return 13.88+(y-Y1)*.0165


def build(m):
    fine = m.detail
    plan = [(X0, Y0), (X1, Y0), (X1, Y1), (XW, Y1), (XW, YW), (X0, YW)]
    cx, cy = X1-NOTCH, Y1-NOTCH
    base = [(X0, Y0), (X1, Y0), (X1, cy), (cx, cy), (cx, Y1), (XW, Y1), (XW, YW), (X0, YW)]
    m.prism(base, -3, SOFFIT, WALL, cap=False)
    m.prism(plan, SOFFIT, TOP, WALL, cap=False)

    # Corner entrance: soffit, paving, one pier and doors on the inner walls.
    m.quad((cx, cy, SOFFIT), (cx, Y1, SOFFIT), (X1, Y1, SOFFIT), (X1, cy, SOFFIT), SHADE)
    m.box(X1-NOTCH/2, Y1-NOTCH/2, -.6, NOTCH, NOTCH, 1.02, "a39f96", bottom=False)
    m.box(X1-.32, Y1-.32, -.6, .62, .62, SOFFIT+.6, WALL, top=False, bottom=False)
    inner = [m.wall((X1, cy), (cx, cy)), m.wall((cx, cy), (cx, Y1))]
    inner[0].panel(NOTCH/2, .42, NOTCH-.1, 3.0, OCHRE, .04)
    inner[0].panel(NOTCH/2, .42, 1.15, 2.7, warm("b59b6c"), .08)
    inner[1].panel(NOTCH/2, .42, NOTCH-.1, 3.0, OCHRE, .04)
    inner[1].panel(NOTCH/2, .9, 1.3, 2.1, SHOP, .08)
    if fine:
        m.box(X1-.32, Y1-.32, 3.3, .76, .76, .3, CORNICE)
        inner[0].panel(NOTCH/2, 2.5, 1.15, .09, TRIM, .11)

    folsom = m.wall((X1, Y0), (X1, Y1))
    second = m.wall((X1, Y1), (XW, Y1))
    upper_floors(m, folsom, 0, FOLSOM)
    upper_floors(m, second, 1, SECOND)

    # Street floor. Sidewalks fall about a metre away from the corner.
    shopfront(m, folsom, 1.75, 1.5, .55, 3.1, SHOP, 2)
    shopfront(m, folsom, 5.3, 3.0, .55, 3.1, window("7d7a68"), 3)
    shopfront(m, folsom, 9.8, 2.7, .65, 3.1, SHOP, 2)
    entrance(m, folsom, 14.4, -.1, 1.9, warm("a18d68"))
    shopfront(m, folsom, 19.0, 2.8, .75, 3.1, SHOP, 2)
    shopfront(m, folsom, 22.6, 1.2, .75, 3.1, DARK)
    folsom.panel(24.9, .3, .7, 3.1, OCHRE, .05)
    second.panel(3.1, .3, 1.1, 3.1, OCHRE, .05)
    shopfront(m, second, 5.1, 1.3, .75, 3.1, SHOP)
    shopfront(m, second, 7.9, 2.5, .65, 3.1, window("7d7a68"), 2)
    entrance(m, second, 12.6, -.1, 1.7, SHOP)
    shopfront(m, second, 17.3, 2.5, .45, 3.1, SHOP, 2)
    shopfront(m, second, 21.0, 2.5, .35, 3.1, DARK, 2)
    shopfront(m, second, 24.6, 1.4, .3, 3.1, SHOP)

    # Three cornices in taupe over ochre bands.
    course(m, 3.62, 3.9, .08, OCHRE, bottom=False, top=False)
    course(m, 3.9, 4.16, .2, CORNICE, .42)
    course(m, 9.83, 10.03, .07, OCHRE, bottom=False, top=False)
    course(m, 10.03, 10.27, .12, CORNICE, .28)
    course(m, 12.76, 13.02, .08, OCHRE, bottom=False, top=False)
    course(m, 13.02, 13.42, .16, CORNICE, top=False)
    course(m, 13.42, TOP, .68, CORNICE, .85)
    if fine:
        course(m, 4.68, 4.79, .1, CORNICE)
        for w, start in ((folsom, .25), (second, .25)):
            n = round((w.length-.5)/.72)
            for i in range(n+1):
                s = start+(w.length-.5)*i/n
                a, b, z, h, d = s-.12, s+.12, 13.22, 13.42, .58
                w.model.quad(w.pt(a, z, d), w.pt(b, z, d), w.pt(b, h, d), w.pt(a, h, d), CORNICE)
                w.model.quad(w.pt(a, z, .16), w.pt(a, z, d), w.pt(a, h, d), w.pt(a, h, .16), CORNICE)
                w.model.quad(w.pt(b, z, d), w.pt(b, z, .16), w.pt(b, h, .16), w.pt(b, h, d), CORNICE)
            n = round(w.length/.36)
            for i in range(n):
                w.panel(w.length*(i+.5)/n, 13.05, .18, .13, RIM, .19)

    # Plain rear and side walls also have windows. Side ones clear the neighbour.
    rear = m.wall((X0, YW), (X0, Y0))
    for face, (w, spots, floors) in enumerate((
            (rear, (2.2, 5.8, 9.4, 13.4, 17.4), (0, 1, 2)),
            (m.wall((XW, Y1), (XW, YW)), (2.0, 5.6), (0, 1, 2)),
            (m.wall((X0, Y0), (X1, Y0)), (3, 7.6, 12.2, 16.8, 21.4), (2,)))):
        for n, s in enumerate(spots):
            for k in floors:
                if fine:
                    w.panel(s, SILLS[k]-.1, 1.15, 1.8, TRIM, .04)
                w.panel(s, SILLS[k], .95, 1.6, pane(face+2, k, n), .08)

    # Pale roof draining to the southwest behind a low parapet.
    t = .28
    lip = [(X0+t, Y0+t), (X1-t, Y0+t), (X1-t, Y1-t), (XW+t, Y1-t), (XW+t, YW+t), (X0+t, YW+t)]
    m.cap(plan, TOP, RIM, [lip[::-1]])
    m.prism(lip[::-1], 13.3, TOP, RIM, cap=False)
    for x, lo, hi in ((X0+t, Y0+t, YW+t), (XW+t, YW+t, Y1-t)):
        a, b = deck_height(lo), deck_height(hi)
        m.quad((x, lo, a), (X1-t, lo, a), (X1-t, hi, b), (x, hi, b), ROOF)

    def unit(x0, x1, y0, y1, top, tint=PLANT, lid=PLANT_TOP):
        m.box((x0+x1)/2, (y0+y1)/2, 13.3, x1-x0, y1-y0, top-13.3, tint, top=lid, bottom=False)

    unit(-6, .1, .8, 4.7, 16.58, "c7c4ba", ROOF)         # stair and lift house
    unit(1.2, 6.2, .8, 4.4, 15.4, "c7c4ba", ROOF)        # lower plant house
    m.column(2.4, 2.7, 15.4, .3, 3.0, STEEL, 8)          # flue, highest point
    m.column(4.6, 3.1, 15.4, .32, 1.65, STEEL, 8)
    unit(-.6, 4.5, -6.4, -4.4, 14.57)
    unit(4.5, 7.3, -5.7, -3.4, 14.84)
    unit(-13, -9.6, -10.4, -9.0, 15.22, STEEL, STEEL)    # duct over the rear wall
    m.box(-12.55, -9.7, 9, .9, 1.4, 4.3, STEEL, top=False)
    if fine:
        unit(-5.8, -4.0, -2.8, .8, 14.65)
        unit(0, 2, -8, -6.4, 14.6)
        for y0, y1 in ((-6.2, -3.9), (-10.4, -8)):
            unit(-3.2, -2, y0, y1, 14.55, RIM, glass("8b999b"))
        unit(3.5, 4.5, -10, -8, 14.6)
        unit(5.6, 7.3, -10.2, -8.6, 14.8, STEEL, STEEL)
        unit(3.3, 4.8, -14.7, -13.8, 14.67)
        rear_door = m.wall((-6, .8), (.1, .8))
        rear_door.panel(4.8, 13.72, 1, 2.1, SHADE, .05)
        m.column(-10.5, -10.6, 13.3, .28, 2.7, STEEL, 8)
        m.column(5.8, 9.3, 13.5, .3, 1.75, STEEL, 8)
        m.column(-11.3, 9.9, 13.5, .28, 1.15, STEEL, 8)
        m.column(-11.95+.4, -.7, 13.3, .24, 1.9, STEEL, 8)
