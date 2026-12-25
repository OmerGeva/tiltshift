"""400 California Street, the 1908 Bank of California hall. Metres. See source.json.

Local axes follow the street grid: +x faces Sansome, -y California, +y Halleck.
Rim, cornice, roof and garden levels are lidar measurements. Facade divisions
below the entablature are judged by eye within the measured corner piers.
"""
from math import cos, sin, tau, pi
from art import ashlar, glass, metal, pavers, warm

PLACE = dict(name="400 California Street", at=[-122.4014595, 37.7933199], angle=9.0,
             group="building", view=[1, -3, 8, 20.15, 63, -50], detail=52,
             replace=[[[-14.2, -19.9], [13.2, -19.9], [14.3, -17.7], [14.3, 19.9],
                       [-13.9, 19.9]]])

STONE = ashlar("c9c4b8")
SMOOTH = "cdc8bc"
CARVED = "d6d1c5"
SHADE = "a9a498"
PANE = glass("26313a")
ROOM = warm("3a3630")
BRONZE = metal("4c463c")
ROOF = "8d8c88"

BASE, SPRING, FRIEZE = 1.35, 15.2, 16.45
SOUTH = [-12.7 + 4.75 * i for i in range(6)]
EAST = [-14.4 + 28.4 * i / 7 for i in range(1, 7)]
NORTH = [-12.3 + 21.2 * i / 7 for i in range(1, 7)]


def rim(d):
    """Entablature outline. The portico is slightly narrower than the hall."""
    d = max(d, .01)
    e = min(d, 1.)
    return [(-13.4-d, -19.6-d), (11.75+d, -19.6-d), (11.75+d, -17.2-e),
            (12.5+d, -17.2-e), (12.5+d, 17.75+d), (-14.1, 17.75+d),
            (-14.1, -13.3), (-14.1-d, -13.3), (-14.1-d, -17.2-e), (-13.4-d, -17.2-e)]


def hole(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def slab(m, w, s, e, n, z, top, paint, cap=None):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, paint, top=cap, bottom=False)


def inward(m, ring, z, top, paint):
    m.sides(ring[::-1], z, ring[::-1], top, paint)


def column(m, x, y, r):
    if not m.detail:
        m.box(x, y, BASE, 2.3*r, 2.3*r, .5, SMOOTH, bottom=False)
        m.column(x, y, BASE+.5, r, 11.6, SMOOTH, 8, r*.87, cap=False)
        m.column(x, y, 13.45, r*.9, SPRING-13.45, CARVED, 8, r*1.3, cap=False)
        return
    m.box(x, y, BASE, 2.45*r, 2.45*r, .24, SMOOTH, bottom=False)
    m.lathe(x, y, [(r*1.2, BASE+.24), (r*1.2, BASE+.42), (r*1.04, BASE+.5),
                   (r*1.12, BASE+.62), (r, BASE+.72)], SMOOTH, 12)
    # Sixteen shallow flutes catch the light down the shaft.
    def flute(q):
        return [(x+q*(1 if i % 2 else .91)*cos(tau*i/32),
                 y+q*(1 if i % 2 else .91)*sin(tau*i/32)) for i in range(32)]
    m.sides(flute(r), BASE+.72, flute(r*.87), 13.4, SMOOTH)
    m.lathe(x, y, [(r*.96, 13.4), (r*.96, 13.52), (r*.84, 13.52),
                   (r*.88, 14.3), (r*1.18, 14.95)], "bcb7ab", 12)
    # Two rows of plain leaves and four corner scrolls suggest the capital.
    for z, h, lean, turn in ((13.52, .62, .3, 0), (13.95, .68, .42, .5)):
        for i in range(8):
            a = tau*(i+turn)/8
            c, s = cos(a), sin(a)
            wide = r*.3
            def at(q, t, v):
                return (x+q*c-t*s, y+q*s+t*c, v)
            lo, hi = r*.92, r*(.98+lean)
            m.quad(at(lo, -wide, z), at(lo, wide, z), at(hi, wide*.75, z+h),
                   at(hi, -wide*.75, z+h), CARVED)
            m.tri(at(hi, -wide*.75, z+h), at(hi, wide*.75, z+h), at(hi+.08, 0, z+h-.2), CARVED)
    for i in range(4):
        a = pi/4 + tau*i/4
        m.box(x+r*1.27*cos(a), y+r*1.27*sin(a), 14.62, .3, .3, .36, CARVED, a)
    m.box(x, y, 14.96, 2.45*r, 2.45*r, SPRING-14.96, CARVED)


def windows(m, wall, bays, seed, door=None):
    """Tall bronze sash. A few scattered lights stay on at both scales."""
    for i, (s, w) in enumerate(bays):
        low = 6.9 if i == door else 3.0
        high = 14.9
        wall.panel(s, low, w, high-low, PANE, .04)
        rows = 5 if i == door else 7
        step = (high-low)/rows
        for j in range(rows):
            for k in range(3):
                if (i*7 + j*5 + k*11 + seed*3) % 17 == 0:
                    wall.panel(s+(k-1)*w/3, low+j*step+.09, w/3-.12, step-.18, ROOM, .07)
        if m.detail:
            for k in (-1, 1):
                wall.panel(s+k*w/6, low, .09, high-low, BRONZE, .1)
            for j in range(1, rows):
                wall.panel(s, low+j*step-.05, w, .1, BRONZE, .11)
            if i != door:
                wall.box(s, low-.24, w+.2, .36, .22, CARVED, .1)


def shrub(m, x, y, z, r, h):
    m.ellipsoid(x, y, z+h/2, r, r, h/2, "5f7350", 7 if m.detail else 5, 4 if m.detail else 3)


def build(m):
    # Hall walls, set back behind the engaged columns on Sansome and Halleck.
    core = hole(-14.1, -16.8, 10.9, 16.2)
    m.sides(core, BASE, core, SPRING, STONE)
    for box in ((9.0, -17.2, 12.4, -14.4), (9.0, 14.0, 12.4, 17.6),
                (-14.1, 14.9, -12.3, 17.6), (-14.1, -17.2, -12.0, -13.3)):
        slab(m, *box, BASE, SPRING, STONE, False)
    # Granite plinth. It opens at the California Street entrance.
    slab(m, -14.15, -17.35, 12.6, 17.8, -1.3, BASE, STONE)
    slab(m, -13.75, -19.85, -2.1, -17.35, -1.3, BASE, STONE)
    slab(m, .45, -19.85, 12.1, -17.35, -1.3, BASE, STONE)
    slab(m, -2.1, -19.75, .45, -17.35, -1.3, .12, SHADE)

    for x in SOUTH:
        column(m, x, -18.7, .85)
        slab(m, x-.72, -17.45, x+.72, -16.8, BASE, SPRING, SMOOTH, False)
    for y in EAST:
        column(m, 11.62, y, .76)
    for x in NORTH:
        column(m, x, 16.9, .7)

    south = m.wall((-14.1, -16.8), (10.9, -16.8))
    windows(m, south, [((a+b)/2+14.1, 2.7) for a, b in zip(SOUTH, SOUTH[1:])], 1, door=2)
    east = m.wall((10.9, -16.8), (10.9, 16.2))
    edge = [-14.4]+EAST+[14.0]
    windows(m, east, [((a+b)/2+16.8, 2.45) for a, b in zip(edge, edge[1:])], 2)
    north = m.wall((10.9, 16.2), (-14.1, 16.2))
    edge = [-12.3]+NORTH+[8.9]
    windows(m, north, [(10.9-(a+b)/2, 1.55) for a, b in zip(edge, edge[1:])][::-1], 3)

    # Pedimented entrance in the middle bay, facing California Street.
    x = -.82
    front = m.wall((x-1.7, -17.4), (x+1.7, -17.4))
    slab(m, x-1.6, -17.4, x+1.6, -16.8, .12, 5.7, CARVED)
    front.panel(1.7, .14, 1.9, 4.4, PANE, .05)
    front.panel(1.7, 3.25, 1.7, 1.05, ROOM, .08)
    slab(m, x-1.65, -17.75, x+1.65, -16.8, 5.4, 5.72, CARVED)
    a, b, c = (x-1.75, 5.72), (x+1.75, 5.72), (x, 6.75)
    m.tri(*[(p, -17.8, z) for p, z in (a, b, c)], CARVED)
    m.quad((b[0], -17.8, 5.72), (b[0], -16.8, 5.72), (x, -16.8, 6.75), (x, -17.8, 6.75), SMOOTH)
    m.quad((x, -17.8, 6.75), (x, -16.8, 6.75), (a[0], -16.8, 5.72), (a[0], -17.8, 5.72), SMOOTH)
    if m.detail:
        front.panel(1.7, .14, .1, 3.1, BRONZE, .09)
        front.panel(1.7, 3.12, 1.9, .14, BRONZE, .1)
        for k in (-1.17, 1.17):
            front.box(1.7+k, .12, .34, .3, 5.28, SMOOTH, .12)

    # Architrave, blank frieze, dentil band and the broad measured cornice.
    under = rim(0)
    m.cap(under[::-1], SPRING, SHADE)
    m.sides(rim(0), SPRING, rim(0), FRIEZE, SMOOTH)
    m.sides(rim(.14), FRIEZE, rim(.14), FRIEZE+.2, CARVED)
    m.cap(rim(.14), FRIEZE+.2, CARVED, [rim(0)[::-1]])
    m.sides(rim(0), FRIEZE+.2, rim(0), 18.0, SMOOTH)
    m.sides(rim(.2), 18.0, rim(.2), 18.5, SHADE)
    m.sides(rim(.2), 18.5, rim(.62), 18.72, SMOOTH)
    m.cap(rim(1.3)[::-1], 18.95, SHADE)
    m.sides(rim(.62), 18.72, rim(.62), 18.95, SMOOTH)
    m.sides(rim(1.3), 18.95, rim(1.3), 19.35, CARVED)
    m.sides(rim(1.3), 19.35, rim(1.54), 19.62, CARVED)
    m.sides(rim(1.54), 19.62, rim(1.54), 19.8, CARVED)
    m.cap(rim(1.54), 19.8, SMOOTH, [rim(.16)[::-1]])
    if m.detail:
        def blocks(a, b, gap, size, depth, z, h, paint):
            wall = m.wall(a, b)
            n = max(1, round(wall.length/gap))
            for i in range(n):
                s = wall.length*(i+.5)/n
                p, q = s-size/2, s+size/2
                m.quad(wall.pt(p, z, depth), wall.pt(q, z, depth),
                       wall.pt(q, z+h, depth), wall.pt(p, z+h, depth), paint)
                for t, u in ((p, (0, depth)), (q, (depth, 0))):
                    m.quad(wall.pt(t, z, u[0]), wall.pt(t, z, u[1]),
                           wall.pt(t, z+h, u[1]), wall.pt(t, z+h, u[0]), paint)
        r, k = rim(.2), rim(.62)
        for i in (0, 3, 4):
            blocks(r[i], r[i+1], .62, .34, .2, 18.08, .36, CARVED)
            blocks(k[i], k[i+1], 1.24, .42, .55, 18.73, .21, CARVED)

    # Attic rim, back step and the lower roof behind it.
    inner = hole(-12.95, -18.38, 10.76, 16.72)
    back = hole(-12.6, -16.25, 9.72, 15.1)
    m.sides(rim(.16), 19.8, rim(.16), 21.45, STONE)
    m.sides(rim(.16), 21.45, rim(.02), 21.75, SMOOTH)
    m.cap(rim(.02), 21.75, SMOOTH, [inner[::-1]])
    inward(m, inner, 20.95, 21.75, SMOOTH)
    m.cap(inner, 20.95, SHADE, [back[::-1]])
    inward(m, back, 20.5, 20.95, SMOOTH)

    # Roof garden: sunken paving, low wall, planters, two trees and two shrubs.
    court = hole(-7.3, -6.7, 6.4, 7.6)
    m.cap(back, 20.5, ROOF, [court[::-1]])
    inward(m, court, 20.2, 20.5, SMOOTH)
    m.cap(court, 20.2, pavers("99958d"))
    for box in ((6.0, -5.5, 6.55, 7.5), (3.0, 7.0, 6.0, 7.5), (3.0, -5.5, 6.0, -5.0)):
        slab(m, *box, 20.2, 21.3, SMOOTH)
    soil = "6b6d50"
    for w, s, e, n in ((-5.2, 7.9, -.4, 12.9), (-5.2, -11.9, -.4, -6.9),
                       (3.2, 9.1, 7.9, 14.4), (3.2, -12.9, 7.9, -7.9)):
        slab(m, w, s, e, n, 20.4, 21.0, SMOOTH, soil)
    shrub(m, -2.5, 10.4, 20.9, 1.05, 2.4)
    shrub(m, -2.5, -8.4, 20.9, 1.05, 2.4)
    # Each surveyed crown is about 6 m across, so three stems share a planter.
    for x, y in ((5.8, 11.7), (5.8, -10.3)):
        for dx, dy, h in ((-1.1, -1.0, 4.6), (1.3, -.2, 5.0), (-.3, 1.4, 4.5)):
            m.tree(x+dx, y+dy, 21.0, h)
