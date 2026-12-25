"""Former Theatre St. Francis, 333-337 Geary Street. Original geometry in metres.

The origin is the middle of the Geary facade at sidewalk level. +Y faces the street.
"""
from math import cos, pi, sin
from art import brick, glass

FRONT = [(-5.5, -23.1), (5.3, -23.1), (5.3, .7), (-5.5, .7)]
REAR = [(-7.8, -41.3), (6.6, -41.3), (6.6, -25.7), (4.7, -25.7), (4.7, -23.4),
        (-4.8, -23.4), (-4.8, -25.7), (-6.9, -25.7), (-7.8, -32)]
PLACE = dict(name="Theatre St. Francis", at=[-122.4087228, 37.7872058], angle=9.2,
             group="building", view=[-.4, -5.5, 8, 20.85, 47, 187], detail=62,
             replace=[FRONT, REAR])

WALL = "d8cbb2"
TRIM = "e6dcc6"
GREEN = "2f6350"
ROOF = "c9c6bd"
MID, HALF = -.48, 3.12
PYLONS = (-4.7, 3.73)


def outer(x):
    return 15.42 - .85*((x-MID)/HALF)**2


def lower(x):
    return 11.75 - .8*((x-MID)/HALF)**2


def bx(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=bottom)


def face(m, x0, x1, y, z0, z1, paint):
    """A quad that looks at the street."""
    m.quad((x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1), paint)


def arch(m, curve, drop, y0, y1, paint, back=False):
    """A curved slab. drop is a depth below the curve or a function of X."""
    n = 14 if m.detail else 8
    xs = [MID-HALF+2*HALF*i/n for i in range(n+1)]
    low = drop if callable(drop) else lambda x: curve(x)-drop
    for a, b in zip(xs, xs[1:]):
        za, zb, la, lb = curve(a), curve(b), low(a), low(b)
        m.quad((b, y1, lb), (a, y1, la), (a, y1, za), (b, y1, zb), paint)
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), paint)
        if back:
            m.quad((a, y0, la), (b, y0, lb), (b, y0, zb), (a, y0, za), paint)
        else:
            m.quad((a, y1, la), (b, y1, lb), (b, y0, lb), (a, y0, la), paint)


def arch_cells(m, curve, y, paint):
    n = 15 if m.detail else 7
    fill = .68 if m.detail else 1
    for i in range(n):
        c = MID-HALF+2*HALF*(i+.5)/n
        a, b = c-HALF/n*fill, c+HALF/n*fill
        m.quad((b, y, curve(b)-.5), (a, y, curve(a)-.5), (a, y, curve(a)-.13),
               (b, y, curve(b)-.13), paint)


def shell(m, x, y, z, r, paint):
    n = 9
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri((x, y+.16, z), (x+r*cos(b), y, z+r*1.15*sin(b)),
              (x+r*cos(a), y, z+r*1.15*sin(a)), "b9b79c" if i % 2 else paint)


def frame(m, x, y, z0, z1, w, paint, crest=True):
    t = .13
    bx(m, x-w/2, x-w/2+t, y, y+.09, z0, z1, paint)
    bx(m, x+w/2-t, x+w/2, y, y+.09, z0, z1, paint)
    bx(m, x-w/2, x+w/2, y, y+.09, z1, z1+t, paint)
    if crest:
        m.quad((x+.16, y+.1, z1), (x-.16, y+.1, z1), (x-.06, y+.1, z1+.42),
               (x+.06, y+.1, z1+.42), paint)


def skylight(m, y0, y1, z, peak):
    """A long hipped roof light across the hall."""
    x0, x1, c = -3.45, 2.75, (y0+y1)/2
    pane, bar = glass("718c99"), "d5d9d6"
    curb = z+.28
    bx(m, x0, x1, y0, y1, z, curb, "b9bbb5", top=False)
    e = 1.0
    a, b, c1, d = (x0, y0, curb), (x1, y0, curb), (x1, y1, curb), (x0, y1, curb)
    p, q = (x0+e, c, peak), (x1-e, c, peak)
    m.quad(a, b, q, p, pane)
    m.quad(c1, d, p, q, pane)
    m.tri(b, c1, q, pane)
    m.tri(d, a, p, pane)
    if m.detail:
        up = lambda v: (v[0], v[1], v[2]+.03)
        m.beam(up(p), up(q), .05, bar, 4)
        for u, v in ((a, p), (d, p), (b, q), (c1, q)):
            m.beam(up(u), up(v), .045, bar, 4)
        for i in range(1, 6):
            x = x0+e+(x1-x0-2*e)*i/6
            for y in (y0, y1):
                m.beam((x, y, curb+.03), (x, c, peak+.03), .03, bar, 3)


def pylon(m, x):
    wall, trim, green = WALL, TRIM, GREEN
    bx(m, x-1.08, x+1.08, -3.75, .35, -1, 14.93, wall, top=False)
    # Flared cornice around a sunken roof.
    x0, x1, y0, y1 = x-1.25, x+1.25, -3.95, .55
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+.35, y0+.35), (x1-.35, y0+.35), (x1-.35, y1-.35), (x0+.35, y1-.35)]
    m.prism(ring, 14.88, 15.66, trim, cap=False, bottom=True)
    m.cap(ring, 15.66, trim, [inner[::-1]])
    m.sides(inner[::-1], 15.2, inner[::-1], 15.66, trim)
    m.cap(inner, 15.2, ROOF)
    n, side = (4, 7) if m.detail else (1, 1)
    k = .7 if m.detail else .92
    for i in range(n):
        c, w = x0+2.5*(i+.5)/n, 2.5/n*k
        face(m, c-w/2, c+w/2, y1+.03, 15.0, 15.44, green)
    for i in range(side):
        c, w = y0+4.5*(i+.5)/side, 4.5/side*k
        a, b = c-w/2, c+w/2
        e, f = x1+.03, x0-.03
        m.quad((e, a, 15.0), (e, b, 15.0), (e, b, 15.44), (e, a, 15.44), green)
        m.quad((f, b, 15.0), (f, a, 15.0), (f, a, 15.44), (f, b, 15.44), green)
    # Tall green niche with a shell at its foot, on a bracket.
    if m.detail:
        frame(m, x, .35, 11.5, 13.7, .86, green)
        shell(m, x, .42, 11.35, .5, green)
        bx(m, x-.42, x+.42, .35, .72, 11.1, 11.33, trim, bottom=True)
        bx(m, x-.17, x+.17, .35, .56, 10.3, 11.1, green, bottom=True)
        bx(m, x-1.14, x+1.14, .35, .43, 10.8, 10.95, trim, bottom=True)
        bx(m, x-.72, x+.72, .35, .4, 14.2, 14.55, trim, bottom=True)
    else:
        face(m, x-.4, x+.4, .4, 11.1, 11.85, green)
        for s in (-1, 1):
            face(m, x+s*.36-.09, x+s*.36+.09, .4, 11.85, 13.8, green)


def build(m):
    wall, trim, green, roof = WALL, TRIM, GREEN, ROOF
    side = "bdb29d"

    # Low side bays, main hall and the taller rear block.
    m.prism([(-7.3, -26.4), (6.35, -26.4), (6.35, -1.2), (5.7, -1.2), (5.7, 0),
             (-6.75, 0), (-6.75, -10.4), (-7.3, -11.2)], -1, 9.5, side, cap=roof)
    bx(m, -5.2, 4.6, -23.8, -.7, 9.5, 12.6, side, top=roof)
    m.prism([(-7.4, -41.8), (6.65, -41.8), (6.65, -26.4), (4.85, -26.4), (4.85, -23.8),
             (-5.1, -23.8), (-5.1, -26.4), (-7.4, -26.4)], -1, 15.15, side, cap=roof)
    # Street face of both side bays.
    for x0, x1 in ((-6.75, -5.78), (4.81, 5.7)):
        bx(m, x0, x1, -.4, .08, -1, 9.95, wall, top=trim)

    # Centre bay, with the arched parapet standing free above the hall.
    arch(m, outer, lambda x: -1, -.75, .1, wall, back=True)
    arch(m, outer, .62, .1, .46, trim)
    arch_cells(m, outer, .49, green)
    arch(m, lower, .6, .1, .42, trim)
    arch_cells(m, lower, .45, green)
    for x in PYLONS:
        pylon(m, x)

    # Panels between the two arches.
    if m.detail:
        frame(m, MID, .1, 12.05, 13.75, 1.75, green)
        shell(m, MID, .14, 11.8, .62, green)
        for s in (-1, 1):
            for off in (1.62, 2.42):
                x = MID+s*off
                z = outer(x)
                frame(m, x, .1, lower(x)+.1, z-1.3, .6, green)
                shell(m, x, .16, lower(x)+.08, .37, green)
            bx(m, MID+s*1.14-.11, MID+s*1.14+.11, .1, .2, lower(MID+s*1.14), 14.55, trim)
        # Slim relief strips on the east pylon.
        for x in (3.05, 4.41):
            bx(m, x-.06, x+.06, .35, .42, 5.8, 10.1, green)
        bx(m, 2.99, 4.47, .35, .42, 10.1, 10.2, green)
    else:
        for x in (-2.9, -2.1, -1.35, .39, 1.14, 1.94):
            face(m, x-.1, x+.1, .15, lower(x), outer(x)-1.1, green)

    # Shopfront. All wording is left out and the hoardings are plain.
    stone, board, dark = brick("8b7a65"), "80624b", "30313c"
    bx(m, -3.7, 5.65, .1, .5, -1, 4.05, stone, top=False)
    face(m, 2.85, 4.95, .54, 0, 2.6, board)
    face(m, -.95, 2.6, .54, 1.15, 2.6, board)
    face(m, -3.1, -1.05, .54, 0, 2.65, dark)
    bx(m, -6.72, -3.72, .08, .46, -1, 5.15, dark)
    if m.detail:
        face(m, 3.15, 3.95, .58, 0, 2.2, "6d513e")
        for x in (-.95, -.06, .83, 1.72, 2.6):
            bx(m, x-.05, x+.05, .54, .62, 1.1, 2.65, "5e4737")
        bx(m, -1.0, 2.65, .54, .66, 1.03, 1.15, "5e4737")
        bx(m, -6.4, -4.0, .46, .52, .2, 3.4, "3d3f4c")
    bx(m, -3.7, 5.65, .1, .82, 4.05, 5.65, "ddd6c8", top=trim, bottom=True)
    # Barrel awning.
    line = [(.82, 4.05), (1.28, 3.8), (1.5, 3.35), (1.5, 2.72)] if m.detail else \
        [(.82, 4.05), (1.5, 3.45), (1.5, 2.72)]
    fabric = "1f5c44"
    for (ya, za), (yb, zb) in zip(line, line[1:]):
        m.quad((5.65, yb, zb), (-3.7, yb, zb), (-3.7, ya, za), (5.65, ya, za), fabric)
    for x, order in ((5.65, 1), (-3.7, -1)):
        pts = [(x, .5, 2.72)]+[(x, y, z) for y, z in line[::-1]]+[(x, .5, 4.05)]
        for a, b in zip(pts[1:], pts[2:]):
            m.tri(*((pts[0], a, b) if order > 0 else (pts[0], b, a)), fabric)
    if m.detail:
        for i in range(1, 12):
            x = -3.7+9.35*i/12
            for (ya, za), (yb, zb) in zip(line, line[1:]):
                m.quad((x+.03, yb+.02, zb), (x-.03, yb+.02, zb), (x-.03, ya+.02, za+.02),
                       (x+.03, ya+.02, za+.02), "174534")
    # Blank blade sign over the pavement.
    bx(m, 5.4, 5.66, .12, 2.35, 5.75, 7.65, "d6cfc2", top="333b38", bottom=True)
    if m.detail:
        bx(m, 5.37, 5.69, 2.35, 2.45, 5.7, 7.7, "333b38", bottom=True)
        m.beam((5.53, 2.3, 7.65), (4.2, .1, 8.7), .025, "4b4c49", 3)
    for x in (-2.2, 1, 4.2):
        m.light(x, 1.15, 2.6, 3.4, "ffc27c", True)

    # Survey roof forms, from the street to the back of the lot.
    bx(m, -5.55, -1.45, -8, -3.95, 9.5, 15.48, wall, top=roof)
    m.beam((-.7, -.75, 14.75), (-.7, -7, 13.65), .13, "a49c8c", 4)
    bx(m, -6.65, -5.75, -13.7, -7.4, 9.5, 14.1, side, top=roof)
    bx(m, -5.95, -5.2, -21.4, -13.2, 9.5, 13.75, side, top=roof)
    for y0, y1 in ((-7.6, -4.2), (-19.2, -14.6)):
        bx(m, 4.6, 4.95, y0, y1, 9.5, 13.45, side, top=trim)
    for y0, y1, z, peak in ((-12.3, -9.9, 12.6, 13.55), (-17.8, -15.4, 12.6, 13.85),
                            (-22.9, -20.5, 12.6, 13.75), (-28.5, -25.4, 15.15, 16.35),
                            (-33.6, -30.5, 15.15, 16.5)):
        skylight(m, y0, y1, z, peak)
    bx(m, -7.4, -7.1, -32.2, -26.4, 15.15, 15.85, side, top=trim)
    bx(m, -7.35, -5.0, -41.75, -39.6, 15.15, 17.75, wall, top=roof)
