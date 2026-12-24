"""Fan-roofed ballpark, open to the sky, with brick arcades and a clock tower.

Local metres equal the survey frame. Z=0 is the playing field, 183.0 m in the
survey. The plaza outside is about 5 m higher. Each roof wing is laid out on
two axes from the hinge behind home plate. U runs out along the foul line and
V runs in toward the field.
"""
from math import cos, sin, radians, hypot, pi
from art import (along, edges, circle, rectangle, metal, glass, window, brick,
                 ashlar, standing_seam, turf, clay, seats, display, lit, washed)
from architecture import stand, section

HUB = (-84, 80)
HOME = (-50.4, 46.5)
AXIS = radians(-38.5)
PIVOT = (-94, 82.5, 64.5)  # where the arches converge

PLACE = dict(
    name='American Family Field',
    at=[-87.971, 43.028],
    angle=0,
    group='stadium',
    order=1,
    detail=70,
    replace=[],
    cut=[[(88, 58), (89, 114), (-62, 116), (-98, 110), (-118, 92), (-127, 62),
          (-86, -93), (-40, -83), (2, -69), (37.6, -41.6), (65, -6), (82, 35.5)]],
    view=[-18, 14, 24, 16.98, 53, -36],
)

BRICK = brick("a5634c")
STONE = ashlar("d9ccb2")
RIM = "e0d5be"
ROOF = standing_seam("a9bdb4")
ROOF2 = standing_seam("9db3aa")
UNDER = "4c5c57"
STEEL = metal("9fb1a9")
TRUSS = metal("6f837b")
GREEN = "50695e"
DARK = "2f463e"
SIDING = "a5aca4"
BEAM = "d8d0bd"
PANE = glass("54706d")
ROOM = window("a99368")
SEAT = "2f5a4a"
CONC = "b3ada0"
TAR = "5d6062"

# Survey roof profiles, (distance along the wing, height above the field).
FIXED_N = [(-9, 46), (3, 51), (17, 57), (31, 61.3), (45, 64.8), (59, 66.7), (80, 67.2),
           (101, 66), (115, 63.4), (129, 59.7), (143, 55.8), (157, 51.2), (171, 46.3)]
FIXED_S = [(1, 46), (10, 52), (24, 57.2), (38, 61.6), (52, 64.4), (66, 66.4), (80, 67.2),
           (94, 67), (108, 65), (122, 62), (136, 58.8), (150, 54), (172, 46.2)]
MOVE_N = [(4, 69.6), (17, 76), (31, 79.6), (45, 82.4), (59, 84.2), (76, 85.2),
          (94, 84.3), (108, 82), (122, 79), (136, 75.2), (150, 70), (164, 61.2), (172, 56.6)]
MOVE_S = [(9, 62.6), (24, 68.6), (38, 73), (52, 76.2), (66, 78), (80, 79),
          (94, 78.8), (108, 77.4), (122, 75), (136, 71.2), (150, 66.6), (164, 60.2), (173, 55.8)]
ARCH_N = [(6, 75.3), (17, 83.4), (31, 90.6), (45, 95.3), (59, 98.8), (73, 100.8),
          (87, 100.8), (101, 98.9), (115, 95.2), (129, 90), (143, 82.6), (157, 71.8), (168, 60)]
ARCH_S = [(8, 66.6), (24, 77), (38, 83.6), (52, 89), (66, 92.7), (80, 94.4),
          (94, 94), (108, 91.8), (122, 88.2), (136, 82.8), (150, 75), (164, 63.4), (170, 58)]


def level(profile, u):
    for (a, z), (b, t) in zip(profile, profile[1:]):
        if u <= b:
            return z+(t-z)*(u-a)/(b-a)
    return profile[-1][1]


def north(u, v):
    return HUB[0]+u, HUB[1]-v


def south(u, v):
    return HUB[0]+.225*u+.974*v, HUB[1]-.974*u+.225*v


def mirror(p):
    """Reflect across the line from home plate through second base."""
    nx, ny = -sin(AXIS), cos(AXIS)
    d = (p[0]-HOME[0])*nx+(p[1]-HOME[1])*ny
    return p[0]-2*d*nx, p[1]-2*d*ny


def field_at(distance, degrees):
    a = AXIS+radians(degrees)
    return HOME[0]+distance*cos(a), HOME[1]+distance*sin(a)


# From the home plate corner out to the right field pole, then its reflection.
SIDE = [(-68, 45), (-67, 28), (-62, 3), (-53, -12), (-47, -29), (-43, -42), (-41, -58)]
WALL = [(-117, 66), (-116, 40), (-108, 0), (-102, -24), (-97, -45), (-92, -65), (-88, -84)]
FRONT = [mirror(p) for p in SIDE[::-1]]+[(-64, 57)]+SIDE
BACK = [mirror(p) for p in WALL[::-1]]+[(-91, 78)]+WALL
FENCE = [(-38.8, -58), (-28, -59), (-14, -57.6), (-4, -56.5), (5, -54), (12, -52),
         (21, -48.5), (30, -43), (38, -36), (45, -29.4), (50, -21.5), (54.5, -12),
         (58, -1), (61, 9), (62, 20), (61, 32), (58, 41), (56.6, 50), (54, 58.7)]
FIELD = SIDE+FENCE+[mirror(p) for p in SIDE[::-1]]+[(-64, 57)]


def ring(t, inner):
    """The outfield roof track. T runs from right field to left field."""
    a = radians(-75+69*t)
    r = 168-6*t if inner is True else 179-6*t if inner is False else 179-6*t+inner
    return HUB[0]+r*cos(a), HUB[1]+r*sin(a)


def diamond(m):
    m.cap(FIELD, .1, clay("a8694c"))
    cx, cy = -2, 6
    grass = [(cx+(x-cx)*.915, cy+(y-cy)*.915) for x, y in FIELD]
    m.cap(grass, .2, turf("5f9d4b"))
    if m.detail:
        for k in range(-7, 8, 2):
            strip = grass
            for s, b in ((1, k*8.2), (-1, (k+1)*8.2)):
                out = []
                for p, q in edges(strip):
                    d = s*(.7826*(p[1]-6)+.6225*(p[0]+2)-b)
                    e = s*(.7826*(q[1]-6)+.6225*(q[0]+2)-b)
                    if d >= 0:
                        out.append(p)
                    if d*e < 0:
                        out.append(along(p, q, d/(d-e)))
                strip = out
            if len(strip) > 2:
                m.cap(strip, .24, turf("6cab55"))
    mound = field_at(18.44, 0)
    a = AXIS
    arc = [(mound[0]+28.96*cos(a+t), mound[1]+28.96*sin(a+t))
           for t in (radians(-100+200*i/20) for i in range(21))]
    m.cap([field_at(-2, 0)]+arc, .3, clay("bb7a55"))
    m.cap(rectangle(*field_at(19.4, 0), 24.4, 24.4, a+pi/4), .36, turf("66a551"))
    m.column(*HOME, .3, 4, .1, clay("bb7a55"), 14 if m.detail else 8)
    m.column(*mound, .36, 2.74, .25, clay("bb7a55"), 14 if m.detail else 8, 1.6)
    if m.detail:
        for d, t in ((0, 0), (27.43, 45), (38.8, 0), (27.43, -45)):
            m.box(*field_at(d, t), .42, .8, .8, .09, "fffbec", a+pi/4)
        m.box(*mound, .61, .3, .7, .05, "fffbec", a)
    for t, d in ((45, 104.2), (-45, 102.7)):
        end = field_at(d, t)
        w = m.wall(field_at(1, t), end)
        m.quad(w.pt(0, .4, -.1), w.pt(0, .4, .1), w.pt(w.length, .4, .1), w.pt(w.length, .4, -.1), "fffbec")
        m.column(*end, .1, .28, 25, "f0bd35", 6)
    for p, q in zip(FENCE, FENCE[1:]):
        w = m.wall(q, p)
        L = w.length
        w.panel(L/2, .1, L, 2.5, "26405f", .15)
        m.quad(w.pt(0, 2.6, .15), w.pt(L, 2.6, .15), w.pt(L, 2.6, -.4), w.pt(0, 2.6, -.4), "edc04a")


def bowl(m):
    def deck(f, b, z, top, rows, base):
        stand(m, f, b, z, top, rows, SEAT, CONC, base=base)
        if m.detail:
            for (p, q), (u, v) in zip(zip(f, f[1:]), zip(b, b[1:])):
                m.quad((*p, z-.06), (*q, z-.06), (*v, top-.06), (*u, top-.06), "274639")

    def tier(s, t, z, top, rows, base):
        deck(section(FRONT, BACK, s), section(FRONT, BACK, t), z, top, rows, base)
    tier(0, .5, 1.1, 5.6, 7, -.5)
    tier(.4, .66, 8.7, 13.6, 5, 7.4)
    tier(.6, .77, 15.8, 19.4, 3, 14.5)
    tier(.64, 1, 23.2, 35, 7, 21.7)
    # Ribbon boards on the balcony fronts, and the club windows between them.
    for s, z, h, paint in ((.595, 14.5, 1, display("3f6f9c")), (.398, 7.3, .9, DARK)):
        line = section(FRONT, BACK, s)
        for p, q in zip(line, line[1:]):
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)
    line = section(FRONT, BACK, .72)
    for j, (p, q) in enumerate(zip(line, line[1:])):
        m.quad((*p, 19.2), (*q, 19.2), (*q, 21.7), (*p, 21.7), window("a08a5c") if j%4 == 1 else PANE)
    for j in (5, 9) if m.detail else ():
        p, q = FRONT[j-1:j+1]
        m.wall(q, p).box(hypot(p[0]-q[0], p[1]-q[1])/2, .2, 15, 3, 2.3, DARK, -1, "708177")
    # Left field and right field decks stand on the fence.
    for a, b, two in ((14, 19, True), (0, 5, False)):
        f = FENCE[a:b]
        if two:
            b1 = [(74, 23), (74.5, 32), (74, 41), (73.5, 50), (73, 60)]
            deck(f, b1, 7.9, 11.4, 4, 0)
            deck(section(f, b1, .62)[1:], section(f, b1, 1.13)[1:], 21.8, 25.2, 3, 20.4)
        else:
            b1 = [(-43, -79), (-32, -79), (-17, -76), (-4, -71), (8, -65)]
            deck(f, b1, 8.3, 12.4, 5, 0)
            deck(section(f, b1, .5)[:3], b1[:3], 23.4, 28.6, 4, 22)
    # Batter's eye and the planted terrace beside it.
    f = FENCE[4:15]
    back = [ring(t, True) for t in (.2, .26, .33, .4, .47, .54, .61, .68, .75, .81, .86)]
    for (p, q), (r, s) in zip(zip(f, f[1:]), zip(back, back[1:])):
        m.quad((*p, 0), (*q, 0), (*q, 7.6), (*p, 7.6), DARK)
        m.quad((*p, 7.6), (*q, 7.6), (*s, 8.6), (*r, 8.6), "687a66")


def tiled(m, w, z, top, out, panes, lights=0, seed=0, cross=2):
    """Dark glazing with a few single occupied panes, the same at both scales."""
    width = w.length
    count = max(1, round(width/panes))
    m.quad(w.pt(0, z, out), w.pt(width, z, out), w.pt(width, top, out), w.pt(0, top, out), PANE)
    for i in range(lights):
        j = (seed*5+i*7) % count
        k = (seed+i*2) % cross
        h = (top-z)/cross
        w.panel((j+.5)*width/count, z+k*h+.15, width/count-.3, h-.3, ROOM, out+.05)
    if m.detail:
        for j in range(1, count):
            w.panel(j*width/count, z, .2, top-z, GREEN, out+.09)
        for k in range(1, cross):
            w.panel(width/2, z+k*(top-z)/cross-.13, width, .26, GREEN, out+.11)


def bay(m, w, s, width, seed, arched):
    """One tall opening, its green sash and the canopy over the doors."""
    if arched:
        if m.detail:
            w.arch(s, 10, width+1.5, 16.1, "8a4a38", .1, 10)
        w.arch(s, 10, width, 15.2, PANE, .16, 10 if m.detail else 5)
        cols, rows, clear = 4, 4, 15.2-width/2
    else:
        w.panel(s, 10, width, 15.3, PANE, .16)
        cols, rows, clear = 3, 4, 15.3
    for k in {(seed*3) % (cols*rows), (seed*7+4) % (cols*rows)} if seed % 3 else ((seed*5+1) % (cols*rows),):
        a, b = k % cols, k//cols
        w.panel(s+width*((a+.5)/cols-.5), 10+clear*b/rows+.2, width/cols-.3, clear/rows-.4,
                ROOM, .22)
    w.panel(s, 5.2, width, 3.3, window("b98e54") if seed % 2 else glass("39474a"), .5)
    m.quad(w.pt(s-width/2-.5, 8.6, 2.4), w.pt(s+width/2+.5, 8.6, 2.4),
           w.pt(s+width/2+.5, 9.2, .3), w.pt(s-width/2-.5, 9.2, .3), "5f7a6d")
    if m.detail:
        for a in range(1, cols):
            w.panel(s+width*(a/cols-.5), 10, .22, clear, GREEN, .26)
        for b in range(1, rows+arched):
            w.panel(s, 10+clear*b/rows-.14, width, .28, GREEN, .29)


def pier(m, w, s, width):
    """A brick buttress. The hidden back, top and foot are left out."""
    a, b = s-width/2, s+width/2
    w.panel(s, 9, width, 18, BRICK, .7)
    if not m.detail:
        return
    m.quad(w.pt(a, 9, 0), w.pt(a, 9, .7), w.pt(a, 27, .7), w.pt(a, 27, 0), BRICK)
    m.quad(w.pt(b, 9, .7), w.pt(b, 9, 0), w.pt(b, 27, 0), w.pt(b, 27, .7), BRICK)


PODIUM = [(105.5, 61), (105.5, 118), (-58, 120), (-70, 130), (-81, 129.5), (-94, 122.5),
          (-107, 114.5), (-118, 102.5), (-127, 89.5), (-133.5, 74), (-137.5, 57),
          (-138.5, 39.5), (-126.5, 38), (-87.5, -121), (-35, -109), (-35.5, -96)]


def podium(m):
    m.cap(PODIUM+[(-41, -91), (-88, -92), (-125, 68), (-122, 73), (-97, 73), (-92, 85), (-92.5, 113), (86, 113),
                  (86, 61)], 29.4, TAR)
    walls = m.walls(PODIUM)[:15]+[m.wall((87, 61), (105.5, 61))]
    for i, w in enumerate(walls):
        L, c = w.length, w.length/2
        w.panel(c, -2, L+.6, 11, STONE, .3)
        w.panel(c, 9, L, 18, BRICK, 0)
        w.panel(c, 27, L+1.1, 3.2, STONE, .55)
        m.quad(w.pt(-.55, 30.2, .55), w.pt(L+.55, 30.2, .55), w.pt(L, 30.2, -.7), w.pt(0, 30.2, -.7), RIM)
        m.quad(w.pt(L, 29.4, -.7), w.pt(0, 29.4, -.7), w.pt(0, 30.2, -.7), w.pt(L, 30.2, -.7), RIM)
        m.quad(w.pt(0, 27, 0), w.pt(L, 27, 0), w.pt(L, 27, .55), w.pt(0, 27, .55), RIM)
        m.quad(w.pt(0, 9, .3), w.pt(L, 9, .3), w.pt(L, 9, 0), w.pt(0, 9, 0), RIM)
        if 4 <= i <= 10:
            bay(m, w, c, 9.6, i, True)
            for s in (1.5, L-1.5):
                pier(m, w, s, 2.1)
            if m.detail:
                for s in (1.5, L-1.5):
                    for z in (12, 14.5, 17):
                        w.panel(s, z, 1.8, .45, RIM, .74)
                    w.panel(s, 24.3, 1, 1, GREEN, .74)
                w.panel(c, 29.1, L, .4, RIM, .8)
        elif L > 30:
            n = {0: 3, 1: 9, 12: 9, 13: 3}[i]
            reach = L-(11 if i == 1 else 0)
            for j in range(n):
                s = (j+.5)*reach/n
                bay(m, w, s, reach/n*.52, i+j*2, False)
            for j in range(n+1):
                pier(m, w, min(reach-1.4, max(1.4, j*reach/n)), 2.6)
    # Blank fascia over the main entrance. The real sign lettering is left out.
    pts = [(-109, 107.5), (-117.5, 98), (-123.5, 87.5)]
    for p, q in zip(pts, pts[1:]):
        w = m.wall(p, q)
        w.box(w.length/2, 33, w.length, 1.1, 5.4, "26354f")
        w.box(w.length/2, 38.4, w.length+.4, 1.5, 1.2, "d9ab4b")
        for s in (1.5, w.length-1.5):
            m.beam(w.pt(s, 29.4, -3.5), w.pt(s, 38, -.4), .22, TRUSS, 4)
    if m.detail:
        for x, y, w, d, a in ((-129, 52, 5, 3, 0), (-111, -12, 3, 6, .23), (-104, -42, 3, 7, .23), (-97, -70, 3, 5, .23),
                              (-60, 116.7, 7, 3, 0), (20, 116.4, 8, 2.5, 0), (98, 100, 5, 7, 0), (98, 78, 5, 5, 0),
                              (-70, -109, 7, 4, .23), (-50, -103, 6, 4, .23), (-100, 104, 4, 4, .6)):
            m.box(x, y, 29.4, w, d, 2, "8b9391", a)


def tower(m):
    x, y = -65, 125
    b = rectangle(x, y, 13.6, 12.6)
    m.prism(b, -1, 9, STONE, cap=False)
    m.prism(b, 9, 45.8, BRICK, RIM)
    for z, h, g in ((9, .7, 14.4), (37, 1.1, 15), (45.6, 1.3, 15.4)):
        m.box(x, y, z, g, g-1, h, STONE)
    m.box(x, y, 46.9, 11.6, 10.6, 4.1, PANE, top=False, bottom=False)
    for u in (-1, 1) if m.detail else ():
        for v in (-1, 1):
            m.box(x+u*5.5, y+v*5, 46.9, 1.2, 1.2, 4.1, STONE)
    m.box(x, y, 51, 17, 16, .7, "71867c")
    m.prism(rectangle(x, y, 16.4, 15.4), 51.7, 53.3, standing_seam("71867c"), roof=rectangle(x, y, 9, 8))
    for i, w in enumerate(m.walls(b)):
        c = w.length/2
        w.panel(c, 12, 4.2, 23.6, PANE, .1)
        for k in ((i*2+1) % 6, (i*3+4) % 6):
            w.panel(c+(1 if k % 2 else -1), 12.3+k*3.93, 1.8, 3.3, ROOM, .15)
        if m.detail:
            w.panel(c, 12, .22, 23.6, GREEN, .19)
            for k in range(1, 6):
                w.panel(c, 12+k*3.93, 4.2, .25, GREEN, .21)
            for s in (1.4, w.length-1.4):
                w.box(s, 9.7, 1.6, .5, 27.3, BRICK, .2)
        # A clean dial on each face.
        n = 18 if m.detail else 10
        dial = [w.pt(c+2.9*cos(2*pi*k/n), 41.8+2.9*sin(2*pi*k/n), .22) for k in range(n)]
        for k in range(1, n-1):
            m.tri(dial[0], dial[k], dial[k+1], washed("f4ead2"))
        if m.detail:
            for k in range(12):
                a = 2*pi*k/12
                m.beam(w.pt(c+2.2*cos(a), 41.8+2.2*sin(a), .3), w.pt(c+2.6*cos(a), 41.8+2.6*sin(a), .3), .09, "2c3337", 3)
        for a, r in ((2.4, 1.5), (.9, 2.3)):
            m.beam(w.pt(c, 41.8, .36), w.pt(c+r*cos(a), 41.8+r*sin(a), .36), .13, "2c3337", 3)


def truss(m, at, line, profile, lo, hi, drop):
    """A curved lattice under one roof edge."""
    n = 24 if m.detail else 10
    us = spread(lo, hi, n)
    pts = [(*at(u, line(u)), level(profile, u)) for u in us]
    low = [(x, y, z-drop) for x, y, z in pts]
    m.rail(pts, .5, STEEL, 4 if m.detail else 3)
    m.rail(low, .46, STEEL, 4 if m.detail else 3)
    for i in range(n):
        a, b = (pts[i], low[i+1]) if i % 2 else (low[i], pts[i+1])
        m.wire(a, b, .27, TRUSS)
        if m.detail and i:
            m.wire(pts[i], low[i], .22, TRUSS)


def panel(m, at, flip, a, b, profile, us, tint):
    """One barrel-curved roof leaf between two radiating edge lines."""
    for u, v in zip(us, us[1:]):
        z, t = level(profile, u), level(profile, v)
        p, q, r, s = at(u, a(u)), at(v, a(v)), at(v, b(v)), at(u, b(u))
        top = [(*p, z), (*q, t), (*r, t), (*s, z)]
        if not flip:
            top = top[::-1]
        m.quad(*top, tint)
        m.quad(*[(x, y, h-.9) for x, y, h in top[::-1]], UNDER)
    for u in (us[0], us[-1]):
        p, q, z = at(u, a(u)), at(u, b(u)), level(profile, u)
        face = [(*p, 45.5), (*q, 45.5), (*q, z), (*p, z)]
        if (u == us[0]) != flip:
            face = face[::-1]
        m.quad(*face, GREEN)


def arch(m, at, line, profile, roof, us, lean=0):
    """Freestanding tubular arch above a moving leaf, on upright struts."""
    pts = [(*at(u, line(u)+lean), level(profile, u)) for u in us]
    m.beam(PIVOT, pts[0], .72, STEEL, 5 if m.detail else 3)
    m.rail(pts, .72, STEEL, 5 if m.detail else 3)
    for i in range(1, len(us)-1):
        if m.detail or i % 2:
            u = us[i]
            z = level(roof, u)
            if pts[i][2]-z > 2.5:
                m.beam((*at(u, line(u)), z), pts[i], .42, STEEL, 4 if m.detail else 3)


def spread(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def wing(m, at, flip, edge, fixed, moving, arches, a, b, both):
    n = 14
    lo, hi = fixed[0][0], fixed[-1][0]
    us = spread(lo, hi, n)
    outer = lambda u: edge
    inner = lambda u: a(u)+4
    panel(m, at, flip, outer, inner, fixed, us, ROOF2)
    # The big side window under the outer arch, above a band of plain panels.
    def rise(i):
        return level(fixed, us[i])
    for i in range(n):
        p, q = at(us[i], edge+.6), at(us[i+1], edge+.6)
        if flip:
            p, q = q, p
        z, t = (rise(i+1), rise(i)) if flip else (rise(i), rise(i+1))
        w = m.wall(q, p)
        m.quad((*q, 29.4), (*p, 29.4), (*p, 41), (*q, 41), SIDING if 0 < i < n-1 else GREEN)
        m.quad((*q, 41), (*p, 41), (*p, z-.5), (*q, t-.5), PANE)
        c, d = at(us[i], edge+1.8), at(us[i+1], edge+1.8)
        if flip:
            c, d = d, c
        m.quad((*c, 29.4), (*d, 29.4), (*d, t-.9), (*c, z-.9), glass("7c979a"))
        if m.detail:
            back = m.wall(c, d)
            for s in (0, .5):
                back.panel(max(.2, s*back.length), 33, .32, z+(t-z)*s-34, TRUSS, .12)
            for h in range(39, int(min(z, t)), 6):
                back.panel(back.length/2, h, back.length, .26, TRUSS, .15)
        k = (i*5+(3 if flip else 1)) % 7
        if k < 3 and min(z, t) > 47.5+k*4:
            w.panel(w.length/2+(k-1)*2, 42+k*4, 3.3, 3.5, ROOM, .07)
        if m.detail:
            for s in (0, 1/3, 2/3):
                w.panel(max(.13, s*w.length), 41, .26, (t+(z-t)*s)-42, TRUSS, .12)
            for h in range(45, int(min(z, t)), 4):
                w.panel(w.length/2, h, w.length, .22, TRUSS, .15)
    # Service wall behind the seats, below the glass.
    p, q = at(lo, edge+1.8), at(hi, edge+1.8)
    if flip:
        p, q = q, p
    m.quad((*p, -1), (*q, -1), (*q, 29.4), (*p, 29.4), "5b7067")
    truss(m, at, lambda u: edge-.1, fixed, lo+2, hi-2, 4.2)
    # End walls of the fixed leaf.
    for u, back in ((lo, False), (hi, True)):
        p, q = at(u, edge), at(u, inner(u))
        face = [(*p, 29.4), (*q, 29.4), (*q, 45.6), (*p, 45.6)]
        if back == flip:
            face = face[::-1]
        m.quad(*face, GREEN)
    # Moving leaves, parked over the fixed roof.
    ms = spread(moving[0][0], moving[-1][0], 14)
    panel(m, at, flip, a, b, moving, ms, ROOF)
    shelf = [(u, z-6.8) for u, z in moving]
    if m.detail:
        panel(m, at, flip, lambda u: a(u)+3, lambda u: b(u)-2, shelf, ms, ROOF2)
    ts = ms[0]+.5, ms[-1]-3
    truss(m, at, b, moving, *ts, 5.4)
    if m.detail:
        truss(m, at, lambda u: b(u)-2, shelf, *ts, 5)
    truss(m, at, a, moving, *ts, 5.4)
    # Dark cladding closes the step between the fixed and raised leaves.
    for u, v in zip(ms, ms[1:]):
        p, q = at(u, a(u)+3.2), at(v, a(v)+3.2)
        z, t = max(45, level(fixed, u)-1.5), max(45, level(fixed, v)-1.5)
        face = [(*p, z), (*q, t), (*q, level(moving, v)-.9), (*p, level(moving, u)-.9)]
        if not flip:
            face = face[::-1]
        m.quad(*face, "566e65")
        if not m.detail:
            continue
        c, d = at(u, a(u)+4.2), at(v, a(v)+4.2)
        lift = [(*c, z), (*d, t), (*d, level(moving, v)-.9), (*c, level(moving, u)-.9)]
        m.quad(*(lift if not flip else lift[::-1]), UNDER)
    span = spread(arches[0][0], arches[-1][0], 18 if m.detail else 10)
    arch(m, at, a, arches, moving, span)
    second = [(u, z-(z-level(moving, u))*.42) for u, z in arches]
    arch(m, at, lambda u: a(u)-3.2 if 5 < u < 165 else a(u)-1.6, second, fixed if not both else moving, span)
    if both:
        arch(m, at, b, arches, moving, span)
    # Banks of field lights on the lower chord.
    for u in (40, 58, 76, 94, 112):
        p = at(u-6, b(u)+.7)
        q = at(u+6, b(u+3)+.7)
        z, t = level(moving, u-6)-12.6, level(moving, u+6)-12.6
        face = [(*p, z), (*q, t), (*q, t+2), (*p, z+2)]
        m.quad(*(face[::-1] if flip else face), lit("fff6df"))
    m.light(*at(76, b(76)+14), 40, 75, "fff0cf")


def hinge(m):
    """The steel tripod where every moving leaf turns, behind home plate."""
    x, y, z = PIVOT
    m.column(x, y, z-2.6, 2.6, 5.2, STEEL, 10 if m.detail else 6)
    m.column(x, y, z-1, 3.7, 1.6, TRUSS, 10 if m.detail else 6)
    feet = [(-101, 97), (-108, 90), (-107, 80)]
    for p in feet:
        m.beam((*p, 29.4), PIVOT, .8, STEEL, 5 if m.detail else 3)
    for t in (.25, .5, .75):
        ps = [along((*p, 29.4), PIVOT, t) for p in feet]
        for p, q in zip(ps, ps[1:]):
            m.wire(p, q, .3, STEEL)
        for p, q in zip(feet, feet[1:]):
            m.wire(along((*p, 29.4), PIVOT, t-.25), along((*q, 29.4), PIVOT, t), .25, STEEL)
    # A trussed tie runs back over the seats to the first leaf.
    m.beam(PIVOT, (*north(5, 1), 66), .8, STEEL, 4 if m.detail else 3)
    m.beam(PIVOT, (*south(10, -11), 60), .8, STEEL, 4 if m.detail else 3)
    # Close the corner behind the top row, between the two wings.
    for p, q in (((-93, 86.3), (-98.5, 75.2)),):
        m.quad((*p, 29.4), (*q, 29.4), (*q, 58), (*p, 58), GREEN)
        p, q = (-92, 86), (-97.5, 75)
        m.quad((*q, 29.4), (*p, 29.4), (*p, 58), (*q, 58), UNDER)


def outfield(m):
    n = 20 if m.detail else 10
    ts = spread(0, 1, n)
    for j, (s, t) in enumerate(zip(ts, ts[1:])):
        i = j*20//n
        a, b, c, d = ring(s, True), ring(t, True), ring(t, False), ring(s, False)
        e, f = ring(t, 3.6), ring(s, 3.6)
        m.quad((*d, 46), (*c, 46), (*b, 46), (*a, 46), "aeb0a7")
        m.quad((*b, 39.4), (*a, 39.4), (*a, 46), (*b, 46), BEAM)
        m.quad((*d, 39.4), (*c, 39.4), (*c, 46), (*d, 46), BEAM)
        m.quad((*a, 39.4), (*b, 39.4), (*c, 39.4), (*d, 39.4), UNDER)
        m.quad((*d, 34.6), (*c, 34.6), (*c, 39.4), (*d, 39.4), GREEN)
        if m.detail:
            m.quad((*c, 34.6), (*d, 34.6), (*d, 39.4), (*c, 39.4), UNDER)
        m.quad((*f, 32.2), (*e, 32.2), (*c, 34.6), (*d, 34.6), ROOF2)
        w = m.wall(f, e)
        opening = 4 <= i < 8 or 12 <= i < 16
        w.panel(w.length/2, -2, w.length, 9.5, "6a7470", 0)
        if opening:
            tiled(m, w, 7.5, 31, 0, w.length/(2 if m.detail else 4), 1 if i in (4, 6, 12, 14) else 0, i, 5)
        else:
            w.panel(w.length/2, 7.5, w.length, 23.5, SIDING, 0)
            if m.detail:
                for z in (13, 19, 25):
                    w.panel(w.length/2, z, w.length, .2, "8f9791", .05)
        w.panel(w.length/2, 31, w.length, 1.2, GREEN, .12)
        e, f = ring(t, 1.9), ring(s, 1.9)
        m.quad((*a, 8.5), (*f, 8.5), (*e, 8.5), (*b, 8.5), "8d9088")
        m.quad((*e, 0), (*f, 0), (*f, 32.2), (*e, 32.2), PANE if opening else "8b938c")
        if i in (2, 3, 4, 5, 14, 15, 16, 17):
            w2 = m.wall(b, a)
            w2.panel(w2.length/2, 46.3, w2.length-.6, 1.5, lit("fff6df"), .1)
            m.quad((*a, 46), (*b, 46), (*b, 47.9), (*a, 47.9), TRUSS)
        if m.detail:
            m.wire((*d, 46.9), (*c, 46.9), .08, STEEL)
    for t in (0, .2, .4, .6, .8, 1):
        a = radians(-75+69*t)
        x, y = ring(t, 1.6)
        m.box(x, y, -2, 2.4, 2.8, 41.4, DARK, a+pi/2)
        x, y = ring(t, -5.4)
        m.box(x, y, 39, 12.8, 2.6, 7.9, BEAM, a)
        x, y = ring(t, True)
        if m.detail or .1 < t < .9:
            m.box(x, y, 0, 2, 2.4, 39.4, DARK, a)
    # Inner end walls behind the last sections of the bowl.
    for p, q in (((-88, -92), (-39, -82)), ((87.4, 58), (87.4, 114))):
        m.quad((*q, -1), (*p, -1), (*p, 46), (*q, 46), "5b7067")
    # The deck joins the roof ends to the two corner blocks.
    m.box(90, 90, 29.4, 6, 57, 16.6, GREEN, top=BEAM)
    m.box(-61.2, -95, 29.4, 54, 6, 16.4, GREEN, .227, BEAM)
    # Blank screens in center and right field.
    for t, width, z, h in ((.53, 44, 13.2, 25.5), (.2, 22, 16, 12)):
        a = radians(-75+69*t)
        r = 160 if width > 30 else 163
        x, y = HUB[0]+r*cos(a), HUB[1]+r*sin(a)
        side = a+pi/2
        m.box(x, y, z, width, 1.8, h, "253447", side)
        u = (cos(side), sin(side))
        x, y = x-1*cos(a), y-1*sin(a)
        w = m.wall((x+u[0]*width/2, y+u[1]*width/2), (x-u[0]*width/2, y-u[1]*width/2))
        w.panel(width/2, z+h*.2, width*.64, h*.72, display("4c7ea3"), .1)
        for s in (.09, .91):
            w.panel(width*s, z+h*.2, width*.13, h*.72, display("3b5c79"), .1)
        w.panel(width/2, z+h*.05, width*.94, h*.1, display("6e8f9c"), .1)
        for s in (.2, .8) if m.detail else ():
            m.box(*w.xy(width*s, -1.8), 7, 1.4, 1.4, z-6, DARK, side)
    # The mascot's little house and its yellow slide in left field.
    m.box(67, 31, 8, 5, 6, 8, GREEN)
    m.box(67, 31, 16, 6, 7, 1.8, "c9b27c", top="8d5740")
    slide = [(64.6, 28, 16), (61.8, 26.6, 15), (60.6, 23.4, 14), (62.2, 20.6, 13), (65, 20, 12)]
    m.rail(slide, .55, "f2bd33", 5 if m.detail else 3)


def build(m):
    m.cap([(-124, 62), (-86, -92), (-40, -83), (2, -69), (37.6, -41.6), (65, -6), (82, 35.5),
           (88, 58), (88, 113), (-62, 115), (-98, 109), (-117, 92)], -.7, "77736a")
    diamond(m)
    bowl(m)
    podium(m)
    tower(m)
    outfield(m)
    wing(m, north, False, -34, FIXED_N, MOVE_N, ARCH_N,
         lambda u: -10.9-.135*u, lambda u: 1.6+.1*u, True)
    wing(m, south, True, -42, FIXED_S, MOVE_S, ARCH_S,
         lambda u: -18.5-.145*u, lambda u: -11+.105*u, False)
    hinge(m)
