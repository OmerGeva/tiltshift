"""Neiman Marcus, 150 Stockton Street. Original metric model. See source.json.

Local axes follow the block: +x runs along Geary Street, +y faces Geary.
Heights are above local ground, about 17.6 m NAVD88.
"""
from math import ceil, cos, floor, sin, tau
from art import clear_glass, glass, lit, metal, warm, window

W, E, S, N = -46.2, 46.3, -20.7, 21.3
TOP, TERRACE, UPPER, PLANT = 27.45, 23.0, 31.6, 32.9
LOW = 18.9                          # lower Geary frontage at the east end
GX, GY, GLASS = -32.0, 7.3, 21.0    # glazed corner: east edge, south edge, head

PLACE = dict(name="Neiman Marcus", at=[-122.4059098, 37.7873724], angle=8.82,
             group="building", view=[-25, 5, 13, 18.8, 62, 137], detail=54,
             replace=[[(W, S), (32.8, S), (E, -20.5), (E, -12.5), (49, -12.45),
                       (48.5, -3.5), (E, -3.4), (E, 19.2), (30.4, 19.2),
                       (30.3, 21.5), (W, 21.3)]])

DARK, LIGHT, MEAN = "7c625b", "ab9589", "8f776d"
PLAIN = "8f756c"
WALL, ROOF, DECK = "cbbfb0", "c3b8aa", "b3aca2"
TRIM = metal("d5d6cf")
CREAM = "ded3bd"
PANE = glass("3d5059")

TALL_N = [-14.5, -10.0, -5.6, -1.2, 3.3]
TALL_W = [2.3, -2.0, -6.3]


def street(x, y):
    """Sidewalk height at the two show fronts, from bare-earth returns."""
    return .28 - .0243*x if y > 20 else .28 + .042*y


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def clip(poly, box):
    x0, z0, x1, z1 = box
    for axis, edge, side in ((0, x0, 1), (0, x1, -1), (1, z0, 1), (1, z1, -1)):
        out = []
        for a, b in zip(poly, poly[1:] + poly[:1]):
            p, q = side*(a[axis]-edge), side*(b[axis]-edge)
            if p >= 0:
                out.append(a)
            if p*q < 0:
                t = p/(p-q)
                out.append(tuple(u+(v-u)*t for u, v in zip(a, b)))
        poly = out
        if len(poly) < 3:
            return []
    return poly


def harlequin(m, wall, boxes, covered):
    """Two-tone diamonds on the granite, cut cleanly at each panel edge."""
    w, h = 1.2, 1.72
    for box in boxes:
        s0, z0, s1, z1 = box
        m.quad(wall.pt(s0, z0), wall.pt(s1, z0), wall.pt(s1, z1), wall.pt(s0, z1),
               DARK if m.detail else MEAN)
        if not m.detail:
            continue
        for row in range(floor(max(z0, -1)/h), ceil(z1/h)+1):
            for col in range(floor(s0/w), ceil(s1/w)+1):
                s, z = col*w, row*h
                if any(a <= s-w/2 and s+w/2 <= c and b <= z-h/2 and z+h/2 <= d
                       for a, b, c, d in covered):
                    continue
                p = clip([(s, z-h/2), (s+w/2, z), (s, z+h/2), (s-w/2, z)], box)
                for i in range(1, len(p)-1):
                    m.tri(*[wall.pt(*q, .05) for q in (p[0], p[i], p[i+1])], LIGHT)


def opening(m, wall, s, z, w, h, rows=1, occupied=()):
    """A pale metal surround with panes. Occupied panes stay lit at both scales."""
    wall.panel(s, z-.16, w+.32, h+.32, TRIM, .11)
    wall.panel(s, z, w, h, PANE, .17)
    for i in occupied:
        wall.panel(s, z+i*h/rows+.1, w-.2, h/rows-.2, window("c9b890"), .22)
    if m.detail:
        for i in range(1, rows):
            wall.panel(s, z+i*h/rows-.06, w, .12, TRIM, .25)


def corner(m, north, west):
    """The glazed corner and the 1909 rotunda, much simplified, behind it."""
    # Lining, floor and ceiling. The two outer sides are open to the glass.
    a, b, c, d = (W, GY), (GX, GY), (GX, N), (W, N)
    m.quad((*b, 0), (*a, 0), (*a, GLASS), (*b, GLASS), CREAM)
    m.quad((*c, 0), (*b, 0), (*b, GLASS), (*c, GLASS), CREAM)
    m.cap([a, b, c, d], 1.05, "b5a78f")
    m.quad((*a, GLASS), (*d, GLASS), (*c, GLASS), (*b, GLASS), CREAM)

    x, y = -38.8, 14.0
    n = 16

    def oval(r):
        return [(x+r*1.04*cos(tau*i/n), y+r*.96*sin(tau*i/n)) for i in range(n)]

    def ring(z, r, h, paint, upper=None, cap=False):
        m.prism(oval(r), z, z+h, paint, cap=cap, roof=oval(upper or r))

    ring(1.05, 5.3, 17.2, glass("4b4238"))
    # A few occupied bays on each gallery, the same at both scales.
    drum = m.walls(oval(5.3))
    for z, h, bays in ((1.3, 4.6, (4, 6, 9)), (7.4, 3.6, (3, 7)),
                       (12.4, 3.2, (5, 8, 10)), (17.0, 1.1, (4, 7, 9))):
        for i in bays:
            drum[i].panel(drum[i].length/2, z, drum[i].length*.8, h, window("d8bd8a"), .06)
    # Gallery fascias with their slim oval of bulbs.
    for z in (6.2, 11.2, 15.8):
        ring(z, 6.2, .95, CREAM, cap=CREAM)
        ring(z+.12, 6.27, .16, lit("ffc873"))
    # Leaded amber dome over the restaurant.
    ring(18.25, 5.3, 1.3, warm("e3bd6c"), 4.1)
    ring(19.55, 4.1, .9, warm("f0dca6"), 2.2)
    if m.detail:
        for i in range(8):
            t = tau*(i+.5)/8
            px, py = x+6.0*cos(t), y+5.6*sin(t)
            m.column(px, py, 1.05, .24, 16.7, CREAM, 6, cap=False)

    # Point-fixed glass skin, then its light steel lines.
    for wall, lo, hi in ((north, E-GX, E-W), (west, 0, N-GY)):
        mid, span = (lo+hi)/2, hi-lo
        wall.panel(mid, .2, span, GLASS-.2, clear_glass("a9cdc4"), .02)
        for z in (6.65, 11.65, 16.25):
            wall.panel(mid, z-.22, span, .44, metal("bfd2cb"), .06)
        wall.panel(mid, GLASS-.12, span, .34, TRIM, .12)
        for s in (lo, hi):
            wall.panel(s+(.13 if s == lo else -.13), .2, .26, GLASS-.2, TRIM, .1)
        for i in range(1, 5):
            if m.detail or i in (2, 3):
                wall.panel(lo+span*i/5, .2, .17, GLASS-.2, metal("d2ddd6"), .08)
        if m.detail:
            for z in (3.7, 9.1, 13.9, 18.6):
                wall.panel(mid, z, span, .08, metal("bfd2cb"), .07)
            wall.panel(mid, 1.1, 5.4, 2.5, glass("2f3c3d"), .1)
            for i in range(5):
                wall.panel(mid-2.7+i*1.35, 1.1, .1, 2.5, TRIM, .13)
    m.light(W-1, N+1, 2.2, 9, "ffd49a")


def fronts(m, north, west):
    xs = lambda x: E-x      # position along the Geary wall
    ys = lambda y: N-y      # position along the Stockton wall
    covered = [(xs(x)-1.3, -1, xs(x)+1.3, 12) for x in TALL_N]
    harlequin(m, north, [
        (xs(GX), GLASS, xs(W), TOP), (xs(7.2), -3, xs(GX), TOP),
        (xs(19), -3, xs(7.2), LOW), (xs(30.3), -3, xs(19), LOW),
        (xs(E), -3, xs(30.3), LOW)], covered)
    harlequin(m, west, [(0, GLASS, ys(GY), TOP), (ys(GY), -3, ys(S), TOP)],
              [(ys(y)-1.3, -1, ys(y)+1.3, 12) for y in TALL_W])
    # The plain slab of the eastern addition rises past the lower frontage.
    m.quad(north.pt(xs(30.3), LOW), north.pt(xs(19), LOW),
           north.pt(xs(19), TOP), north.pt(xs(30.3), TOP), PLAIN)

    for i, x in enumerate(TALL_N):
        z = street(x, N)+.35
        opening(m, north, xs(x), z, 2.6, 12.1-z, 4, ((0,), (), (0, 2), (), (1,))[i])
    for i, x in enumerate((-24.2, -20.3)):
        opening(m, north, xs(x), 19.1, 2.9, 3.4, 1, (0,) if i else ())
    for i, y in enumerate(TALL_W):
        z = street(W, y)+.35
        opening(m, west, ys(y), z, 2.6, 12.1-z, 4, ((), (0, 1), ())[i])
    for i in range(5):
        opening(m, west, ys(-8.9-i*2.35), 16.4, 1.25, 1.7, 1, (0,) if i in (1, 4) else ())
    # Street doors and shop windows. Positions east of x=7 are estimates.
    for i, x in enumerate((23, 27, 34, 38.3, 42.6)):
        opening(m, north, xs(x), street(x, N)+.35, 3.1, 3.7, 1, (0,) if i in (1, 3) else ())
    opening(m, north, xs(-20.3), street(-20, N)+.1, 2.3, 3.4)
    opening(m, west, ys(-16.4), street(W, -16)+.1, 3.0, 3.5)
    if m.detail:
        for x in (-29.6, -27.5, -25.4):
            opening(m, north, xs(x), street(x, N)+1.2, 1.1, 1.7)
        north.box(xs(-20.3), street(-20, N)+3.6, 3, 1.5, .18, "38302e", .75)
        west.box(ys(-16.4), street(W, -16)+3.7, 3.6, 1.3, .18, "38302e", .65)

    # Fine pale coping and the seam at the corner above the glass.
    for wall, lo, hi in ((north, xs(7.2), xs(W)), (north, xs(30.3), xs(19)), (west, 0, ys(S))):
        wall.panel((lo+hi)/2, TOP-.26, hi-lo, .28, TRIM, .1)
    for a, b in ((xs(E), xs(30.3)), (xs(19), xs(7.2))):
        north.panel((a+b)/2, LOW-.3, b-a, .32, TRIM, .1)
    north.panel(xs(W)-.14, GLASS, .28, TOP-GLASS, TRIM, .09)
    west.panel(.14, GLASS, .28, TOP-GLASS, TRIM, .09)


def skylight(m):
    n = 10
    base = [(-37+8.3*cos(tau*i/n+.35), 10.4+7.5*sin(tau*i/n+.35)) for i in range(n)]
    peak = (-35.8, 11.1, 26.9)
    for i, (a, b) in enumerate(zip(base, base[1:]+base[:1])):
        m.quad((*a, TERRACE), (*b, TERRACE), (*b, TERRACE+.4), (*a, TERRACE+.4), "9b9d95")
        m.tri((*a, TERRACE+.4), (*b, TERRACE+.4), peak, glass(("7f8983", "8d968e")[i % 2]))
        if m.detail:
            m.beam((*a, TERRACE+.45), (peak[0], peak[1], peak[2]+.05), .09, metal("c5cac2"), 4)


def unit(m, x, y, z, w, d, h, fans=2):
    """Packaged rooftop unit. Fans are illustrative."""
    m.box(x, y, z, w, d, h, metal("d3d2ca"), bottom=False)
    if m.detail:
        m.box(x, y, z+h, w-.7, d*.46, .22, metal("a9aba6"), bottom=False)
        for i in range(fans):
            m.column(x, y+d*.29+i*1.5, z+h, .55, .16, metal("60686a"), 8)


def roofs(m):
    # Low terrace around the rotunda skylight, held inside tall parapets.
    m.cap([(W+.5, S), (-14, S), (-14, -3.8), (-20, -3.8), (-20, N-.5), (W+.5, N-.5)],
          TERRACE, ROOF)
    m.cap([(W, S), (W+.5, S), (W+.5, N-.5), (-20, N-.5), (-20, N), (W, N)], TOP, "d8d0c4")
    m.quad((W+.5, S, TERRACE), (W+.5, N-.5, TERRACE), (W+.5, N-.5, TOP), (W+.5, S, TOP), WALL)
    m.quad((W+.5, N-.5, TERRACE), (-20, N-.5, TERRACE), (-20, N-.5, TOP), (W+.5, N-.5, TOP), WALL)
    for a, b, top in (((-20, N-.5), (-20, -3.8), TOP), ((-20, -3.8), (-14, -3.8), TOP),
                      ((-14, -3.8), (-14, -9.8), TOP), ((-14, -9.8), (-14, S), PLANT)):
        m.quad((*a, TERRACE), (*b, TERRACE), (*b, top), (*a, top), WALL)

    # Main roof, with the Geary notch cut out of it.
    m.cap([(-20, -3.8), (-14, -3.8), (-14, 8.4), (29.8, 8.4), (29.8, 11), (E, 11),
           (E, 19.2), (30.3, 19.2), (30.3, N), (19, N), (19, 19.6), (7.2, 19.6),
           (7.2, N), (-20, N)], TOP, ROOF)
    m.cap(rect(-14, -9.8, 1.2, -3), TOP, DECK)
    # Upper storey and the plant deck behind its bent wall.
    m.prism([(-14, -3), (13, -3), (20, -1.3), (E, -1.3), (E, 11), (29.8, 11),
             (29.8, 8.4), (-14, 8.4)], TOP, UPPER, WALL, cap=ROOF)
    m.prism([(1.2, S), (E, S), (E, -1.3), (20, -1.3), (13, -3), (1.2, -3)],
            TOP, PLANT, WALL, cap=DECK)
    m.prism(rect(-14, S, 1.2, -9.8), TOP, PLANT, WALL, cap=DECK)

    # Party walls, plain above the lower neighbours.
    m.quad((W, S, -3), (E, S, -3), (E, S, TOP), (W, S, TOP), WALL)
    m.quad((E, S, -3), (E, 19.2, -3), (E, 19.2, TOP), (E, S, TOP), WALL)
    m.quad((E, 19.2, -3), (E, N, -3), (E, N, LOW), (E, 19.2, LOW), WALL)
    m.prism([(E, -12.45), (49, -12.45), (48.5, -3.5), (E, -3.5)], -3, 8.3, WALL, cap=DECK)

    # Notches above the lower Geary frontage.
    m.cap(rect(30.3, 19.2, E, N-.4), LOW-1.1, DECK)
    m.box((30.3+E)/2, N-.21, LOW-1.1, E-30.3, .4, 1.1, WALL, bottom=False)
    m.quad((E, 19.2, LOW-1.1), (30.3, 19.2, LOW-1.1), (30.3, 19.2, TOP+1.1), (E, 19.2, TOP+1.1), WALL)
    m.box((30.3+E)/2, 19.0, TOP, E-30.3, .4, 1.1, WALL, bottom=False)
    m.quad((30.3, 19.2, LOW-1.1), (30.3, N, LOW-1.1), (30.3, N, TOP), (30.3, 19.2, TOP), PLAIN)
    m.cap(rect(7.2, 19.6, 19, N), LOW, DECK)
    m.quad((19, 19.6, LOW), (7.2, 19.6, LOW), (7.2, 19.6, TOP), (19, 19.6, TOP), glass("6f8d8c"))
    m.quad((7.2, 19.6, LOW), (7.2, N, LOW), (7.2, N, TOP), (7.2, 19.6, TOP), PLAIN)
    m.quad((19, N, LOW), (19, 19.6, LOW), (19, 19.6, TOP), (19, N, TOP), PLAIN)
    back = m.wall((19, 19.6), (7.2, 19.6))
    back.panel(3.7, 23.3, 2.5, 3.1, window("c9b890"), .06)
    for i in range(5):
        back.panel(.12+i*(back.length-.24)/4, LOW, .2, TOP-LOW, TRIM, .1)
    back.panel(back.length/2, 22.4, back.length, .3, TRIM, .12)

    # Equipment measured from laser returns, simplified to plain volumes.
    skylight(m)
    unit(m, -35.7, -10.5, TERRACE, 2.9, 8.6, 2.5)
    for x in (-29.3, -23.3, -17.5):
        unit(m, x, -10.6, TERRACE, 2.7, 12.6, 2.5)
    m.box(-23.6, -18.3, TERRACE, 14.5, 1.7, 1.2, metal("aaaaa3"), bottom=False)
    m.box(-7.0, -15.3, PLANT, 11.8, 8.2, 2.3, metal("bbb8ae"), bottom=False)
    unit(m, 5.6, -13.4, PLANT, 3.9, 12.6, 2.3)
    unit(m, 19.2, -13.2, PLANT, 3.9, 12, 2.3)
    unit(m, 28.2, -13.2, PLANT, 3.9, 12, 2.3)
    m.box(12.8, -17.3, PLANT, 6.4, 6.6, 3.0, "a99a8b", bottom=False)
    m.prism([(38, S+.02), (E-.02, S+.02), (E-.02, -6.6), (33.6, -6.6), (33.6, -16), (38, -16)],
            PLANT, 35.9, WALL, cap=ROOF)
    m.box(42.2, -15.6, 35.9, 6.4, 1.8, 1.2, metal("9b9c96"), bottom=False)
    if m.detail:
        path = [(-43.5, -.4), (-40, -2.2), (-36.5, -.9), (-33.5, -2.3), (-27, -2.4)]
        for a, b in zip(path, path[1:]):
            m.beam((*a, TERRACE+.9), (*b, TERRACE+.9), .75, metal("bab9b0"), 6)
        for x, y in ((-8, 3), (3, 3.4), (17, 4), (30, 4.2), (38, 5)):
            m.box(x, y, UPPER, .9, .9, .6, metal("8e8f8a"), bottom=False)
        for x in range(-12, 0, 2):
            m.box(x, -15.3, PLANT+2.3, .3, 7.4, .14, metal("8a8b86"), bottom=False)


def build(m):
    north = m.wall((E, N), (W, N))
    west = m.wall((W, N), (W, S))
    fronts(m, north, west)
    corner(m, north, west)
    roofs(m)
