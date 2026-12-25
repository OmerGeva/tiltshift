"""Lambeau Field · Green Bay, Wisconsin.

Heights are metres above the sunken playing surface. Ring radii come from
the 2020 USGS returns, sampled every ten degrees around the bowl centre.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import (along, ashlar, brick, display, edges, glass, lit,
                 metal, rectangle, seats, turf, warm, window)
from architecture import mechanical
from details import flag

PLACE = {'name': 'Lambeau Field',
 'at': [-88.0622012, 44.501324],
 'angle': 0,
 'group': 'attraction',
 'order': 1,
 'view': [6, -4, 14, 16.55, 50, 208],
 'detail': 190,
 'replace': [],
 'anchor': [0, 138, 47]}

GREEN = metal("3f6450")
DEEP = metal("2e4c3e")
STEEL = metal("4b6d5a")
BRICK = brick("a45a42")
CREAM = ashlar("dccfb4")
STONE = ashlar("cfc6b3")
ROOF = "e6e6e1"
CONCRETE = "b9b8b0"
GOLD = "e9b93c"
ALLOY = seats("c6cbcd")
CLUB = seats("376450")
PANE = glass("4f7180")
DARK = glass("2f3d42")
VOID = "343c3b"
ROOM = window("5b6a63")

# Mirror-symmetric quarter profiles, 0 to 90 degrees in tens.
INNER = [39, 39.8, 41.3, 44.2, 48.4, 55.5, 63, 66, 65.3, 65.2]
FRONT = [92.3, 93.6, 96, 101.3, 108.7, 114.8, 118.5, 120, 120, 118.5]
OUTER_N = [118, 118, 118, 120.5, 126.8, 132, 135, 136.5, 136, 136]
OUTER_W = [109, 109, 112.5, 119, 126.8, 132, 135, 136.5, 136, 136]
OUTER_S = [118, 118, 118, 122, 133.5, 139.5, 142.5, 144, 143.5, 143]


def look(table, a):
    a %= 360
    q = a if a <= 90 else 180-a if a <= 180 else a-180 if a <= 270 else 360-a
    i = min(8, int(q//10))
    return table[i]+(table[i+1]-table[i])*(q/10-i)


def polar(a, r):
    return r*cos(radians(a)), r*sin(radians(a))


def field(a): return polar(a, look(INNER, a))
def rim(a, d=0): return polar(a, look(FRONT, a)+d)


def outer(a):
    a %= 360
    if 90 <= a <= 215:
        return polar(a, look(OUTER_W, a))
    return polar(a, look(OUTER_S if 215 < a < 325 else OUTER_N, a))


def site(*points):
    """Points measured in the city frame, moved to the bowl centre."""
    return [(x+16, y-36) for x, y in points]


def skin(m, a, b, z, top, tint):
    """A vertical face, outward to the right of A to B."""
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def slab(m, a, b, c, d, z, tint, back=None):
    """Roof strip. A and B are the near edge, C and D lie behind B and A."""
    h = z if back is None else back
    m.quad((*a, z), (*d, h), (*c, h), (*b, z), tint)


def gridiron(m):
    white = "f4f3e6"
    ring = [field(a) for a in range(0, 360, 10)]
    m.cap(ring, .7, "59706a")
    m.cap([polar(a, min(look(INNER, a)-3.2, 61.5)) for a in range(0, 360, 10)], .82, turf("4c8044"))
    for j in range(10):
        if j % 2:
            m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .9, turf("578d4c"))
    for s in (-1, 1):
        m.cap(rectangle(s*25.3, 0, 1.83, 113.4), .99, white)
        m.cap(rectangle(0, s*55.78, 48.77, 1.83), .99, white)
        y = s*54.86
        m.column(0, s*56.6, .7, .2, 3, GOLD, 6)
        if m.detail:
            m.beam((-2.82, y, 3.85), (2.82, y, 3.85), .1, GOLD, 4)
            m.beam((0, s*56.6, 3.65), (0, y, 3.85), .13, GOLD, 4)
            for x in (-2.82, 2.82):
                m.beam((x, y, 3.85), (x, y, 14.5), .09, GOLD, 4)
            for x in (-12, 12):
                m.beam((x, s*61.5, .2), (x, s*61.5, 29.5), .11, STEEL, 4)
            m.wire((-12, s*61.5, 29.4), (12, s*61.5, 29.4), .03, "6d7a75")
    for j in range(-10, 11, 1 if m.detail else 2):
        m.cap(rectangle(0, j*4.572, 48.77, .3 if j % 10 else .42), 1.0, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .65, .14), 1.0, white)


def bowl(m):
    """One continuous rake, with silver benches and gold aisles."""
    z0, z1, step = 1.3, 21.9, 5
    rows = 10 if m.detail else 1

    def at(a, t, up=0.):
        return (*along(field(a), rim(a), t), z0+(z1-z0)*t+up)
    for a in range(0, 360, step):
        b = a+step
        skin(m, field(b), field(a), 0, z0, DEEP)
        east = a >= 325 or a < 40
        cut = .8
        for lo, hi, n in ((0, cut, rows), (cut, 1, 3 if m.detail else 1)):
            tint = CLUB if east and lo else ALLOY
            for j in range(n):
                s, t = lo+(hi-lo)*j/n, lo+(hi-lo)*(j+1)/n
                rise = (z1-z0)*(t-s) if m.detail else 0
                if rise:
                    m.quad(at(b, s), at(a, s), at(a, s, rise), at(b, s, rise), tint)
                m.quad(at(b, s, rise), at(a, s, rise), at(a, t), at(b, t), tint)
        # The gold rail divides the original benches from the back rows.
        p, q = at(b, cut, .1), at(a, cut, .1)
        m.quad(p, q, (*q[:2], q[2]+2.35), (*p[:2], p[2]+2.35), GOLD if m.detail else "c1a457")
        if not m.detail:
            continue

        def strip(s, t, w, tint, up):
            """A radial strip centred on the section boundary."""
            c, e = at(a, s, up), at(a, t, up)
            n = radians(a)
            u, v = -sin(n)*w/2, cos(n)*w/2
            m.quad((c[0]+u, c[1]+v, c[2]), (c[0]-u, c[1]-v, c[2]),
                   (e[0]-u, e[1]-v, e[2]), (e[0]+u, e[1]+v, e[2]), tint)
        strip(0, cut, .85, GOLD, 2.06)
        strip(cut, 1, .85, GOLD, 2.1)
        if a % 10 == 0:
            x, y, z = at(a, .5, 1.2)
            m.box(x, y, z, 3, 2, 1.75, GOLD, radians(a), bottom=False)
            p = polar(a, hypot(x, y)-1.56)
            u, v = -sin(radians(a))*.7, cos(radians(a))*.7
            m.quad((p[0]+u, p[1]+v, z+.1), (p[0]-u, p[1]-v, z+.1), (p[0]-u, p[1]-v, z+1.5), (p[0]+u, p[1]+v, z+1.5), VOID)
        else:
            x, y, z = at(a, .9, 1.1)
            m.box(x, y, z, 2.7, 2.5, 2.3, DEEP, radians(a), top=GREEN, bottom=False)
    # Team tunnel at the southeast corner and the south service landing.
    c, d = site((13, -21), (27, -39))
    a = atan2(d[1]-c[1], d[0]-c[0])
    n = (-sin(a)*3.1, cos(a)*3.1)
    m.quad((c[0]-n[0], c[1]-n[1], 3.5), (d[0]-n[0], d[1]-n[1], 8.7),
           (d[0]+n[0], d[1]+n[1], 8.7), (c[0]+n[0], c[1]+n[1], 3.5), DEEP)
    m.quad((c[0]+n[0], c[1]+n[1], .7), (c[0]-n[0], c[1]-n[1], .7),
           (c[0]-n[0], c[1]-n[1], 3.5), (c[0]+n[0], c[1]+n[1], 3.5), VOID)
    m.box(0, -80, 3, 7, 11, 4.9, CONCRETE, bottom=False)


def suites(m, a, b, top, i):
    """Two glazed gallery levels look down to the field."""
    w = m.wall(rim(b), rim(a))
    n = w.length
    w.panel(n/2, 21.5, n, top-21.5, GREEN, 0)
    w.panel(n/2, 24.4, n, 3.7, DARK, .06)
    w.panel(n/2, 30.1, n, 3.9, DARK, .06)
    if top > 40:
        w.panel(n/2, 37, n, 3.5, PANE, .06)
    # A few occupied rooms, identical at both levels of detail.
    if i % 3 == 0:
        w.panel(n*.3, 24.7, n*.24, 2.5, ROOM, .1)
    if i % 4 == 1:
        w.panel(n*.68, 30.4, n*.24, 2.6, ROOM, .1)
    if m.detail:
        w.panel(n/2, 28.5, n, .5, GOLD if i % 2 else STEEL, .12)
        for u in (.02, .34, .66):
            w.panel(n*u, 24.4, .22, 9.6, STEEL, .13)
        w.box(n/2, top-.7, n, 1.1, .9, GREEN, .5)


def bays(m, a, b, p, q, top, i, base=3.0):
    """Brick piers in front of an open concourse, under a green steel storey."""
    w = m.wall(p, q)
    n = w.length
    w.panel(n/2, -3, n, 12, STONE, 0)
    w.panel(n/2, 9, n, 15.3, VOID, 0)
    w.panel(n/2, 24.3, n, 2.3, CREAM, .05)
    w.panel(n/2, 26.6, n, top-26.6, GREEN, 0)
    if m.detail:
        w.panel(n/2, 27.2, n*.52, 2.2, PANE, .07)
    w.panel(n/2, 30.9, n*.52, 4.1, PANE, .07)
    if i % 3 == 1:
        w.panel(n*.37, 31.2, n*.21, 3.4, ROOM, .12)
    if i % 5 == 2:
        w.panel(n*.62, 27.4, n*.21, 1.8, ROOM, .12)
    if not m.detail:
        w.panel(0.85, 0, 1.7, 27.6, BRICK, .6)
        return
    w.box(0, -3, 2.3, 1.9, 12, BRICK, .55, top=CREAM)
    w.box(0, 9, 1.7, 1.5, 18.6, BRICK, .55, top=CREAM)
    w.box(0, 27.6, 1.95, 1.7, .9, CREAM, .55)
    w.panel(0, 28.5, .8, top-28.5, DEEP, .3)
    w.panel(n/2, 16.2, n, .85, CREAM, .1)
    w.panel(n/2, 17.05, n, 1.05, STEEL, .12)
    w.panel(n/2, 9, .4, 27.5, STEEL, .14)
    w.panel(n/2, 32.8, n*.52, .22, DEEP, .15)
    w.box(n/2, top-.55, n, .8, .75, GREEN, .35)


def stands(m, cuts, kind):
    """The raised south seats, stacked above the continuous lower bowl."""
    lid = 52. if kind == "board" else 42.
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        def deck(d, z, e, h, tint, n=4):
            n = n if m.detail else 1
            for j in range(n):
                s, t = j/n, (j+1)/n
                lo, hi = z+(h-z)*s, z+(h-z)*t
                p, q = rim(a, d+(e-d)*s), rim(b, d+(e-d)*s)
                u, v = rim(a, d+(e-d)*t), rim(b, d+(e-d)*t)
                up = hi-lo if m.detail else 0
                if up:
                    m.quad((*q, lo), (*p, lo), (*p, lo+up), (*q, lo+up), tint)
                m.quad((*q, lo+up), (*p, lo+up), (*u, hi), (*v, hi), tint)
        w = m.wall(rim(b), rim(a))
        w.panel(w.length/2, 21.5, w.length, 6, GREEN, 0)
        w.panel(w.length/2, 23, w.length, 2.5, DARK, .07)
        deck(0, 27.4, 2.6, 28.4, CLUB, 1)
        skin(m, rim(b, 2.6), rim(a, 2.6), 28.4, 36, DARK)
        v = m.wall(rim(b, 2.6), rim(a, 2.6))
        v.panel(v.length/2, 33.8, v.length, 2.2, GREEN, .08)
        if i % 2:
            v.panel(v.length*.4, 29.2, v.length*.3, 2.9, ROOM, .1)
        deck(2.6, 36, 9.7, 41, CLUB)
        if kind == "board":
            skin(m, rim(b, 9.7), rim(a, 9.7), 41, 52.3, GREEN)
            u = m.wall(rim(b, 9.7), rim(a, 9.7))
            u.panel(u.length/2, 43, u.length, 5.6, DARK, .08)
            if i % 2 == 0:
                u.panel(u.length*.6, 43.5, u.length*.3, 3.8, ROOM, .13)
            slab(m, rim(a, 9.7), rim(b, 9.7), outer(b), outer(a), lid, ROOF)
        else:
            skin(m, rim(b, 9.7), rim(a, 9.7), 41, 43.2, GREEN)
            deck(9.7, 43.2, 17, 48.6, CLUB)
            # A pale canopy falls away from the lights along its front edge.
            for z, y in ((54, 50.4), (53.4, 49.8)):
                slab(m, rim(a, 10.4), rim(b, 10.4), rim(b, 21.5), rim(a, 21.5), z,
                     ROOF if z == 54 else DEEP, y)
            skin(m, rim(b, 10.4), rim(a, 10.4), 53.4, 54, STEEL)
            skin(m, rim(a, 21.5), rim(b, 21.5), lid, 50.4, GREEN)
            slab(m, rim(a, 21.5), rim(b, 21.5), outer(b), outer(a), lid, ROOF)
            p, q = rim(a, 10.6), rim(b, 10.6)
            u = m.wall(q, p)
            u.panel(u.length/2, 54.3, u.length*.86, .8, lit("fff2d3"), .2)
            if m.detail:
                m.beam((*p, 55.4), (*q, 55.4), .16, STEEL, 4)
                for j in range(4):
                    m.beam((*along(p, q, j/4), 54), (*along(p, q, (j+.5)/4), 55.4), .08, STEEL, 3)
                    m.beam((*along(p, q, (j+.5)/4), 55.4), (*along(p, q, (j+1)/4), 54), .08, STEEL, 3)
        bays(m, a, b, outer(a), outer(b), lid, i)
    # Close the two exposed ends with green steel.
    for a, flip in ((cuts[0], False), (cuts[-1], True)):
        path = [(0, 21.5), (24, 21.5), (24, lid), (21.5, lid if kind == "board" else 50.4),
                (10.4, 52 if kind == "board" else 54), (9.7, 43.2), (2.6, 36), (0, 27.4)]
        pts = [(*rim(a, d), z) for d, z in path]
        for j in range(1, len(pts)-1):
            f = (pts[0], pts[j], pts[j+1])
            m.tri(*(f[::-1] if flip else f), GREEN)


def ring(m):
    i = 0
    for a in range(0, 360, 5):
        b = a+5
        if 220 <= a < 310:
            continue
        west = 145 <= a < 215
        top = 42. if west or 215 <= a < 220 or 310 <= a < 320 else 37.5
        i += 1
        suites(m, a, b, top, i)
        p, q = outer(a), outer(b)
        slab(m, rim(a), rim(b), q, p, top, ROOF)
        if top != 37.5 and a in (145, 310):
            skin(m, rim(a), p, 37.4, 42, GREEN)
        if a in (215, 315):
            skin(m, q, rim(b), 37.4, 42, GREEN)
        if 40 <= a < 145 or a in (215, 310, 315):
            bays(m, a, b, p, q, top, i)
        elif west:
            # A lower brick arcade projects below the press box wing.
            c, d = polar(a, look(OUTER_W, a)+7.7), polar(b, look(OUTER_W, b)+7.7)
            w = m.wall(p, q)
            w.panel(w.length/2, 24, w.length, top-24, GREEN, 0)
            w.panel(w.length/2, 29.8, w.length*.56, 5.8, PANE, .07)
            w.panel(w.length/2, 37.4, w.length*.6, 1.7, DARK, .07)
            if i % 3 == 0:
                w.panel(w.length*.36, 30.2, w.length*.24, 2.3, ROOM, .12)
            slab(m, p, q, d, c, 25, ROOF)
            v = m.wall(c, d)
            n = v.length
            v.panel(n/2, -3, n, 28, BRICK, 0)
            v.panel(n/2, 9.5, n*.76, 9.4, VOID, .06)
            v.panel(n/2, 19.7, n, .9, CREAM, .09)
            if m.detail:
                for u in (0, .5):
                    v.box(n*u, -3, 1.5, 1.3, 31, BRICK, .4, top=CREAM)
                    v.box(n*u, 27.8, 1.75, 1.5, .9, CREAM, .4)
                    w.panel(n*u*.9, 25, .6, top-25, DEEP, .2)
                w.box(w.length/2, top-.5, w.length, .8, .7, GREEN, .35)
        else:
            skin(m, p, q, -3, top, GREEN)
            if m.detail:
                w = m.wall(p, q)
                w.panel(w.length/2, 34.4, w.length, .5, DEEP, .08)
    # Rooftop exhaust boxes line the entire ring.
    if m.detail:
        for a in list(range(48, 134, 12)):
            r = look(FRONT, a)+10
            m.box(*polar(a, r), 37.5, 2.1, 2.1, 1.7, STEEL, radians(a), bottom=False)
        for a in (152, 163, 197, 208):
            m.box(*polar(a, look(FRONT, a)+9), 42, 3, 2.4, 1.7, STEEL, radians(a), bottom=False)


def slots(m):
    """Narrow lower links on either side of the central south stand."""
    for a, b in ((252.5, 255), (285, 287.5)):
        skin(m, rim(b), rim(a), 21.5, 38, GREEN)
        slab(m, rim(a), rim(b), outer(b), outer(a), 38, ROOF)
        skin(m, outer(a), outer(b), -3, 38, GREEN)


def mast(m, a, b, z):
    """Three posts carry a pair of floodlight rows. The lamps face the field."""
    w = m.wall(a, b)
    n = w.length
    for u in ((.12, .5, .88) if m.detail else (.12, .88)):
        w.box(n*u, z, .7, .7, 55.2-z, STEEL, 0)
    if m.detail:
        w.box(n/2, 51.1, n, .5, .35, STEEL, 0)
        w.box(n/2, 54.1, n, .5, .3, STEEL, 0)
    w.panel(n/2, 51.7, n-.5, .95, lit("fff3da"), .42)
    w.panel(n/2, 53, n-.5, .95, lit("fff3da"), .42)
    w.panel(n/2, 51.45, n, 2.65, DEEP, -.28)
    m.quad(w.pt(n, 51.45, -.3), w.pt(0, 51.45, -.3), w.pt(0, 54.1, -.3), w.pt(n, 54.1, -.3), DEEP)
    if m.detail:
        for j in range(1, 14):
            w.panel(n*j/14, 51.6, .18, 2.4, STEEL, .48)
        w.box(n/2, 44.5, n*.76, .35, .35, STEEL, 0)
        for u, v in ((.12, .5), (.5, .88)):
            m.beam(w.pt(n*u, 44.7), w.pt(n*v, 51), .09, STEEL, 3)
            m.beam(w.pt(n*v, 44.7), w.pt(n*u, 51), .09, STEEL, 3)
    m.light(*w.xy(n/2, 6), 50, 26, "fff0d2")


def board(m, y, z, side):
    """A 67 m screen in a plain green housing. The faces stay blank."""
    m.box(0, y, z, 69.4, 4.2, 17.2, GREEN, top=STEEL)
    # The outward normal points toward midfield at both ends.
    if side > 0:
        w = m.wall((-34.7, y-2.1), (34.7, y-2.1))
    else:
        w = m.wall((34.7, y+2.1), (-34.7, y+2.1))
    w.panel(34.7, z+1.9, 67.06, 14.63, display("33505a"), .12)
    w.panel(34.7, z+.35, 67.06, 1.1, DARK, .12)
    top = z+17.2
    m.beam((-15, y, top+3.2), (15, y, top+3.2), .18, STEEL, 4)
    if m.detail:
        m.beam((-15, y, top+.5), (15, y, top+.5), .18, STEEL, 4)
    for j in range(7 if m.detail else 3):
        x = -15+30*j/(6 if m.detail else 2)
        m.beam((x, y, top), (x, y, top+3.2), .14, STEEL, 4)
        if m.detail and j < 6:
            m.beam((x, y, top+.5), (x+5, y, top+3.2), .09, STEEL, 3)
    if m.detail:
        back = m.wall((34.7*side, y+2.1*side), (-34.7*side, y+2.1*side))
        for j in range(1, 7):
            back.panel(back.length*j/7, z, .4, 17.2, DEEP, .08)


def tower(m, plan, z, face, crown=3.4, sides=None):
    """A brick shaft with a pale cap and a plain square plaque."""
    m.prism(plan, -3.5, z-crown, BRICK, cap=False)
    m.prism(plan, z-crown, z, CREAM, ROOF)
    for i, w in enumerate(m.walls(plan)):
        if i in face:
            w.panel(w.length/2, z-crown-7, min(6, w.length*.6), 6, CREAM, .1)
        if sides and i in sides:
            w.panel(w.length/2, -3.5, w.length, z+3.5, CREAM, .06)


def gates(m):
    # North gate: twin brick shafts, a green clock bay and the tall board.
    m.box(0, 128.4, 37.5, 48, 11, 4.2, GREEN, top=ROOF)
    for s in (-1, 1):
        x = s*8
        m.box(x, 140, -3, 6, 9.2, 45, BRICK, bottom=False, top=False)
        m.box(x, 140, 42, 6.15, 9.35, 3.1, CREAM, top=ROOF)
        m.box(s*4.4, 140.2, -3, 1.3, 9.4, 48.1, CREAM, bottom=False, top=ROOF)
    m.box(0, 139.4, -3, 7.6, 8.6, 45, GREEN, bottom=False, top=ROOF)
    w = m.wall((3.8, 143.7), (-3.8, 143.7))
    w.panel(3.8, 10, 5.4, 13.6, PANE, .1)
    w.panel(3.8, 25.4, 7.4, 1.5, CREAM, .12)
    if m.detail:
        w.clock(3.8, 35.6, 2.7, .2, hour=1, minute=0)
        for z in (13.4, 16.8, 20.2):
            w.panel(3.8, z, 5.4, .3, STEEL, .16)
    else:
        w.panel(3.8, 33.4, 4.6, 4.6, CREAM, .2)
    m.box(0, 149, 2, 22, 10, 9.7, BRICK, bottom=False, top=ROOF)
    w = m.wall((11, 154), (-11, 154))
    w.panel(11, 4.6, 17, 4.6, DARK, .08)
    w.box(11, 9.5, 19.5, 2.6, .8, GREEN, 1.1)
    for u in (4, 11, 18):
        w.box(u, 3, 1.5, 1.3, 7, BRICK, .6)
    m.light(0, 156, 8, 9, "ffd59a")
    board(m, 124.6, 41.7, 1)

    # West gate: paired shafts flank a glazed centre bay.
    for s in (-1, 1):
        y = s*14.7
        m.box(-117, y, -3, 14, 10.4, 44.4, BRICK, bottom=False, top=False)
        m.box(-117, y, 41.4, 14.15, 10.55, 3.5, CREAM, top=ROOF)
        m.box(-115.5, s*8.6, -3, 14.2, 2.2, 47.9, CREAM, bottom=False, top=ROOF)
        w = m.wall((-124, y+5.2), (-124, y-5.2))
        w.panel(5.2, 33.4, 6, 6, CREAM, .12)
    m.box(-115, 0, -3, 14, 15.4, 44.7, GREEN, bottom=False, top=ROOF)
    w = m.wall((-122, 7.6), (-122, -7.6))
    w.panel(7.6, -3, 15.2, 23, BRICK, .05)
    for j in range(3):
        u = 7.6+(j-1)*4.95
        w.panel(u, 8.6, 3.5, 7.4, PANE, .12)
        w.panel(u, 20.6, 3.9, 3.2, PANE, .12)
        w.panel(u, 25.2, 4.3, 6.4, PANE, .12)
        w.panel(u, 34.6, 3.8, 3.3, PANE, .12)
        if j != 1:
            w.panel(u-.9, 25.4, 1.7, 2.7, ROOM, .18)
        if m.detail:
            for z in (28.2, 36.1):
                w.panel(u, z, 4.3, .24, STEEL, .19)
            w.panel(u, 8.6, .3, 31, STEEL, .2)
    w.box(7.6, 41, 17.5, 3, .5, DEEP, 1.4)
    w.box(7.6, 9.7-.6, 15, 3.2, .6, GREEN, 1.6)
    for u in (2.65, 7.6, 12.55):
        w.panel(u, 5.2, 3.3, 3.4, DARK, .14)
    m.light(-126, 0, 9, 9, "ffd59a")
    # The west wing ends in brick and pale masonry shafts.
    for a in (145, 215):
        p = polar(a, look(OUTER_W, a)+1.5)
        m.box(*p, -3, 8, 7.5, 45.6, BRICK, radians(a), bottom=False, top=ROOF)
        m.box(*polar(a, look(OUTER_W, a)+1.6), -3, 8.2, 2.4, 45.9, CREAM, radians(a), bottom=False, top=ROOF)

    # Low glazed entry canopies along the parking lots.
    for a in (40, 135, 230, 302):
        p = polar(a, look(OUTER_S if a > 200 else OUTER_N, a)+3)
        ang = radians(a+90)
        base = 1.5 if a != 302 else -3
        m.box(*p, base, 17, 7, 10.2-base, BRICK, ang, bottom=False, top=ROOF)
        c = polar(a, look(OUTER_S if a > 200 else OUTER_N, a)+6.5)
        t = (cos(ang)*8.5, sin(ang)*8.5)
        w = m.wall((c[0]-t[0], c[1]-t[1]), (c[0]+t[0], c[1]+t[1]))
        w.panel(8.5, base+3.3, 13.4, 3.7, DARK, .08)
        w.box(8.5, 9.1, 16, 2.4, .6, GREEN, 1)


def south(m):
    """The angled stair tower behind the south board, plus the southeast lift."""
    board(m, -131.8, 52, -1)
    plan = site((-42, -114.7), (-5.3, -132), (7.5, -105.8), (-38, -104))
    m.prism(plan, -3, 51.7, GREEN, ROOF)
    w = m.wall(plan[0], plan[1])
    n = w.length
    for u in (3.6, n-3.6):
        w.box(u, -3, 7, 1.6, 52.5, BRICK, .4, top=False)
        w.box(u, 49.5, 7.1, 1.7, 3.2, CREAM, .4)
        w.panel(u, 41.4, 5, 5, CREAM, 1.32)
    for u in (8.1, n-8.1):
        w.box(u, -3, 1.9, 1.5, 55.7, CREAM, .4)
    w.panel(n/2, -3, n-18, 19, BRICK, .1)
    for j in range(5):
        u = n/2+(j-2)*4.4
        for k, z in enumerate((9, 19, 25.5, 32, 38.5)):
            w.panel(u, z, 3.4, 4.6, ROOM if (j*3+k*2) % 7 == 1 else PANE, .18)
    w.box(n/2, 7.6, n-19, 3.8, .7, GREEN, 1.9)
    w.panel(n/2, 3, n-21, 4, DARK, .18)
    w.box(n/2, 45.8, n-17, 2, .5, DEEP, .9)
    m.light(*w.xy(n/2, 5), 7, 9, "ffd59a")
    if m.detail:
        mechanical(m, -2, -146, 51.7, 13, 6, 2.2, STEEL)
        e = m.wall(plan[1], plan[2])
        for z in (12, 20, 28, 36, 44):
            e.panel(e.length/2, z, e.length*.7, 3, PANE, .1)
    lift = site((31.7, -100.8), (43.3, -109.7), (47, -101.7), (41.7, -94))
    m.prism(lift, -4, 46.8, BRICK, ROOF)
    for w in m.walls(lift)[:2]:
        w.panel(w.length/2, 42.2, w.length, 4.6, CREAM, .1)
        w.panel(w.length/2, 8, w.length*.4, 31, PANE, .12)


def atrium(m):
    """Sloping glass hall, its circular lantern and the long brick east front."""
    # Hall roof falls from the glazed north edge into the valley.
    ridge = site((87, 115), (145, 85.8))
    valley = site((92, 91), (136, 71.4))
    floor = site((97, -2), (105, -2), (143.5, 78), (145, 85.8), (87, 115), (92, 91), (98, 60), (101.5, 35), (101, 10))
    front = m.wall(ridge[1], ridge[0])
    n = front.length
    # A flat floor sits just above the ring's lower eastern wall.
    m.cap(floor, 32.5, ROOF)
    out = [(x+.45*3.4, y+.89*3.4) for x, y in ridge]
    m.quad((*valley[0], 32.7), (*valley[1], 32.7), (*out[1], 35.2), (*out[0], 35.2), ROOF)
    m.quad((*out[0], 34.2), (*out[1], 34.2), (*ridge[1], 33.8), (*ridge[0], 33.8), "70777a")
    skin(m, out[1], out[0], 34.2, 35.2, "7f8788")
    front.panel(n/2, -3, n, 36.8, glass("6d98ab"), 0)
    columns = 9
    for j in range(columns+1):
        front.panel(.3+(n-.6)*j/columns, 6, .42, 27.8, metal("aebbbe"), .1)
    front.panel(n/2, 26.4, n, 1, STEEL, .2)
    for j, k in ((1, 0), (4, 2), (6, 1), (7, 3)):
        front.panel(n*(j+.5)/columns, 7.4+k*4.7, n/columns*.62, 3.4, ROOM, .06)
    if m.detail:
        for k in range(6):
            front.panel(n/2, 9.3+k*3.45, n, .16, metal("aebbbe"), .13)
        for j in range(columns):
            u, v = n*j/columns, n*(j+1)/columns
            up = j % 2
            m.beam(front.pt(u, 33.2 if up else 27.2, .45), front.pt(v, 27.2 if up else 33.2, .45), .2, STEEL, 4)
    # Storefront podium and terrace.
    deck = site((145, 85.8), (150, 92), (155.8, 100), (152, 106.5), (107, 124), (101, 108.6))
    m.prism(deck, -3, 6.2, GREEN, "b9b3a7")
    w = m.wall(deck[3], deck[4])
    for j in range(7):
        u = w.length*(j+.5)/7
        if j != 3:
            w.panel(u, .6, 5.3, 4, warm("9c8c6a") if j in (1, 5) else DARK, .09)
    w.box(w.length/2, .2, 6.4, 3, 4.6, DARK, 1.4, top=DEEP)
    if m.detail:
        w.panel(w.length/2, 6.2, w.length, 1.05, STEEL, .02)
    # Lantern drum over the middle of the hall.
    x, y = site((111, 35))[0]
    m.column(x, y, 32, 10, 8.9, GREEN, 24 if m.detail else 12, cap=ROOF)
    m.box(x-11, y, 32.4, 8, 5, 8.3, GREEN, bottom=False, top=ROOF)
    if m.detail:
        m.column(x, y, 40.9, 3.4, .5, STEEL, 12)
        m.column(x, y, 34.2, 10.08, 2.2, DARK, 24, cap=False)

    # Long east range. The green upper floor steps back behind brick piers.
    ne, knee, end = site((166.7, 69.2), (106.7, -55.8), (94, -80.3))
    # Gate shafts interrupt this one straight frontage.
    t2a, t2d, t3a = (along(knee, ne, t) for t in (.393, .297, .094))
    back = site((80, -73), (90, -48.7), (109, -11.7), (103, -6), (146, 79.7))
    m.prism([knee, ne, back[4], back[3], back[2], back[1]], -3.5, 32.5, GREEN, ROOF)
    m.prism([end, knee, back[1], back[0]], -3.5, 28.8, BRICK, ROOF)

    def range_front(p, q, count, seed, base):
        w = m.wall(p, q)
        n = w.length
        s = n/count
        # Projecting lower storeys are wider than the green upper floor.
        w.box(n/2, -3.5, n, 1.6, 25.2, BRICK, .8, top=CREAM)
        w.panel(n/2, -3.5, n, 5.4, STONE, 1.64)
        for j in range(count):
            u = s*(j+.5)
            w.panel(u, base+3, s*.62, 3.6, DARK, 1.68)
            w.panel(u, base+8.6, s*.62, 9.2, ROOM if (j+seed) % 5 == 2 else PANE, 1.68)
            w.panel(u, 23.4, s*.64, 5.6, DARK, .06)
            if m.detail:
                w.panel(u, base+17.8, s*.7, .55, CREAM, 1.74)
                w.panel(u, base+8.2, s*.7, .45, CREAM, 1.74)
                w.panel(u, base+8.6, .28, 9.2, STEEL, 1.74)
                w.panel(u, base+13, s*.62, .5, STEEL, 1.76)
                w.box(s*j, -3.5, 1.6, .9, 26.8, BRICK, 2, top=CREAM)
                w.box(s*j, 21.7, .5, .5, 10.4, STEEL, 1.1)
        w.box(n/2, 32, n, 1.9, .55, GREEN, .8)
    range_front(t2a, ne, 9, 0, 0)
    range_front(t3a, t2d, 4, 1, 2.2)
    # A monitor roof traces the seam between the hall and east range.
    a, b = site((104, -5), (143.5, 78))
    m.beam((*a, 32.6), (*b, 32.6), 1.7, ROOF, 4)
    # Northeast corner block: brick, paired windows and a louvred crown.
    block = site((166.7, 69.2), (176.3, 90), (155.8, 100), (146, 79.7))
    m.prism(block, -3.5, 35.2, BRICK, CREAM)
    cx, cy = sum(p[0] for p in block)/4, sum(p[1] for p in block)/4
    m.prism([(cx+(x-cx)*.94, cy+(y-cy)*.94) for x, y in block], 35.2, 39.9, GREEN, ROOF)
    for i, w in enumerate(m.walls(block)[:2]):
        n = w.length
        w.panel(n/2, -3.5, n, 5, STONE, .06)
        for z, h in ((2.6, 4.5), (9.4, 9.6), (22.4, 7.8)):
            w.panel(n/2, z-.6, n*.55, h+1.5, CREAM, .08)
            for s in (-1, 1):
                w.panel(n/2+s*n*.13, z, n*.23, h, ROOM if (z == 9.4) == (s*(i*2-1) > 0) and z != 2.6 else PANE, .14)
                if m.detail:
                    w.panel(n/2+s*n*.13, z+h*.52, n*.23, .3, STEEL, .19)
                    w.panel(n/2+s*n*.13, z, .2, h, STEEL, .19)
        w.box(n/2, 7.6, n*.6, 2.2, .5, GREEN, 1)
        if m.detail:
            for j in range(4):
                w.panel(n/2, 36.1+j*.95, n*.92, .16, STEEL, -.45)
    # Two gate shafts on the east front.
    for quad in (((125, -18.7), (131.5, -6), (114, 1.2), (108.5, -11.7)),
                 ((106.7, -55.8), (114.3, -43.4), (96, -36), (90.8, -48.7))):
        tower(m, site(*quad), 41.5, (0,), 3.6, (1, 3))


def annex(m):
    """Attached low service wings and the raised east entry terrace."""
    parts = [([(107, -57), (139, -72), (134, -83), (101, -68)], 15, BRICK),
             ([(101, -68), (134, -83), (90, -172), (57, -157)], 9.6, BRICK),
             ([(57, -157), (90, -172), (80, -192), (48, -176)], 6, STONE),
             ([(46, -104), (23, -138), (57, -154), (82, -102)], 5, STONE),
             ([(8, -106), (-10, -146), (13, -156), (38, -107), (30, -101)], 8.6, BRICK),
             ([(-10, -147), (-18, -165), (-6, -170), (1, -153)], 7.7, BRICK),
             ([(133, -8), (107, -57), (139, -72), (144, -63), (162, -68), (173, -38), (159, -32), (162, -21)], 5.6, STONE)]
    for ring, z, tint in parts:
        area = sum(a*d-b*c for (a, b), (c, d) in edges(ring))
        plan = site(*(ring if area > 0 else ring[::-1]))
        m.prism(plan, -5, z, tint, "c4c0b6" if z == 5.6 else ROOF)
        if m.detail and tint is BRICK:
            for w in m.walls(plan):
                w.panel(w.length/2, z-.9, w.length, .7, CREAM, .07)
                if w.length > 40:
                    k = round(w.length/8)
                    for j in range(k):
                        w.panel(w.length*(j+.5)/k, 2, 4, 3.4, DARK, .07)
    # Wide stairs from the parking lot to the raised terrace.
    p, q = site((162, -68), (173, -38))
    w = m.wall(p, q)
    n = w.length
    steps = 8 if m.detail else 1
    if m.detail:
        for j in range(steps):
            w.box(n/2, -2, n-2, 1.15, 7.2-(j+1)*.72, STONE, .6+j*1.15)
    else:
        a, b, c, d = w.xy(1), w.xy(n-1), w.xy(n-1, 9.4), w.xy(1, 9.4)
        m.quad((*d, -.4), (*c, -.4), (*b, 5.5), (*a, 5.5), STONE)
    if m.detail:
        for u in (.6, n-.6):
            w.box(u, -2, 5, 4, 10.6, BRICK, 0, top=CREAM)


def build(m):
    gridiron(m)
    bowl(m)
    ring(m)
    slots(m)
    stands(m, [255, 260, 265, 270, 275, 280, 285], "board")
    stands(m, [220, 225, 230, 235, 240, 245, 252.5], "canopy")
    stands(m, [287.5, 292.5, 297.5, 302.5, 310], "canopy")
    # Mast lines follow separate roof returns on all six banks.
    for s in (-1, 1):
        pairs = [((s*98, 14.7), (s*94.6, 33.4)), ((s*94.6, -33.6), (s*98, -14.7)),
                 ((s*85.4, 77.2), (s*72.4, 97))]
        for p, q in pairs:
            z = 42. if s < 0 and abs(p[1]) < 60 and abs(q[1]) < 60 else 37.5
            mast(m, *((q, p) if s > 0 else (p, q)), z)
        m.light(s*18, 0, 28, 46, "fff3dc")
        flag(m, s*54.8, 114, 37.5, 21.5, 1.7)
    gates(m)
    south(m)
    atrium(m)
    annex(m)
