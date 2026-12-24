"""Prudential Center, Newark. A barrel-crowned arena roof set at an angle
inside a square block of slate, red brick and glass, with two round lobbies.

Plan and heights are measured from the 2014 USGS survey. Local z is metres
above the interpolated grade at the arena centre (8.8 m elevation). The streets
around it lie 0.3 to 1.4 m higher, so walls continue below zero.
"""
from math import cos, sin, tau, radians
from art import (ashlar, brick, circle, display, edges, glass, lit, metal, rectangle,
                 standing_seam, warm, window)

PLACE = dict(name="Prudential Center", at=[-74.17107103, 40.73363980], angle=-20.3,
             group="arena", order=1, view=[4, -14, 16, 17.35, 58, -47],
             anchor=[0, 0, 51], detail=110, replace=[])

SLATE = ashlar("555b62")
SIDE = metal("474e56")
RED = brick("ac4d39")
RETURN = brick("8b3c30")
ANNEX = brick("a35242")
DECK = "b9bab5"
WHITE = "eceded"
SCREEN = metal("a9afb2")
DUCT = metal("adb3b4")
TRIM = metal("9fb0b5")
FIN = metal("2f363d")
PANE = glass("5d8894")
TOWER = glass("76a5ae")
SHOP = glass("3f5f69")
WARM = ("ffd596", "ffc77d", "ffe2b2")

BASE, SILL, HEAD, TOP, ROOF = -1.2, 11.2, 33.2, 37.8, 36.5
W, E, S, N = -71, 76, -75.5, 76
R = 11.7
TOWERS = [(63.5, 63.3), (63.5, -64)]
SKEW = radians(-13.2)

# Measured edge of the high roof, counterclockwise from its west side.
HULL = [(-63.3, -29.2), (-51.7, -39.7), (3.3, -53), (26.7, -58.3), (42.5, -53.8),
        (47.2, -46.7), (52.5, -25), (61.3, 11.7), (61.7, 29.2), (49, 39.2),
        (-28.3, 57), (-45, 52.5), (-48.3, 46.7), (-53.3, 31.7), (-63.3, -13.3)]


def notches(k=0):
    """Inner curves where the block wraps each tower, k metres back from it."""
    (x, y), (u, v) = TOWERS
    arc = [radians(15*i) for i in range(7)]
    r = R+.03+k
    lower = [(u-r*cos(a), v+r*sin(a)) for a in arc]
    upper = [(x-r*sin(a), y-r*cos(a)) for a in arc]
    return lower, upper


def pick(*key):
    """A steady pseudo-random number from 0 to 1 for each room."""
    n = 17
    for k in key:
        n = (n*1103 + int(k)*7919 + 331) % 100003
        n = n*n % 99991
    return n/99991


def crown(x, y):
    """Least-squares surface through the roof returns, within 0.1 m."""
    u, v = x/60, y/60
    return 49.14 - .21*u - 5.87*u*u + 2.67*u*v - .28*v*v


def clip(ring, a, b, c):
    """Part of a convex ring where a*x+b*y >= c."""
    out = []
    for p, q in edges(ring):
        d, e = a*p[0]+b*p[1]-c, a*q[0]+b*q[1]-c
        if d >= 0:
            out.append(p)
        if d*e < 0:
            t = d/(d-e)
            out.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    return out


def arena_roof(m):
    # The roof bends in one direction. Strips along the ridge keep it smooth.
    cuts = [-72+12*i for i in range(13)]
    rise = lambda p: (*p, crown(*p))
    for lo, hi in zip(cuts, cuts[1:]):
        strip = clip(clip(HULL, 1, -.23, lo), -1, .23, -hi)
        if len(strip) < 3:
            continue
        for i in range(1, len(strip)-1):
            m.tri(rise(strip[0]), rise(strip[i]), rise(strip[i+1]), WHITE)
        for p, q in edges(strip):
            s, t = p[0]-.23*p[1], q[0]-.23*q[1]
            if abs(s-t) < .01 and min(abs(s-lo), abs(s-hi)) < .01:
                if m.detail and abs(s-hi) < .01:
                    a, b = rise(p), rise(q)
                    m.beam((a[0], a[1], a[2]+.02), (b[0], b[1], b[2]+.02), .09, "cfd4d6", 3)
                continue
            a, b = rise(p), rise(q)
            m.quad((*p, ROOF-3), (*q, ROOF-3), (*q, b[2]-.9), (*p, a[2]-.9), SCREEN)
            m.quad((*p, a[2]-.9), (*q, b[2]-.9), b, a, metal("d9dcdb"))


def curtain_bay(m, wall, s0, s1, z0, z1, nx, nz, key, share, tint=PANE, out=.06):
    """One dark pane, a few occupied rooms and a fine mullion grid."""
    w, h = (s1-s0)/nx, (z1-z0)/nz
    wall.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint, out)
    for j in range(nz):
        for i in range(nx):
            r = pick(key, i, j)
            if r < share:
                wall.panel(s0+(i+.5)*w, z0+j*h+.25, w-.35, h-.5,
                           window(WARM[int(r*1000) % 3]), out+.05)
    if m.detail:
        for i in range(nx+1):
            wall.panel(s0+i*w, z0, .16, z1-z0, TRIM, out+.12)
        for j in range(nz+1):
            wall.panel((s0+s1)/2, z0+j*h-.08, s1-s0, .16, TRIM, out+.11)


def block(m):
    # The corner towers sit in notches. Glass on the east and south is set back.
    lower, upper = notches()
    near, far = notches(.7)

    def plan(east=E, south=S, ea=0, eb=0, sa=0, sb=0):
        ring = [(W, S)]
        if south != S:
            ring += [(sa, S), (sa, south), (sb, south), (sb, S)]
        ring += [(51.8, S), *lower, (E, -52.3)]
        if east != E:
            ring += [(E, ea), (east, ea), (east, eb), (E, eb)]
        return ring + [(E, 51.6), *upper, (51.8, N), (-48, N), (-48, 47), (W, 47)]

    m.prism(plan(), BASE, SILL, SLATE, SIDE)
    m.prism(plan(E-2.8, S+2.8, -27, 27, -14, 36), SILL, HEAD, SLATE, cap=False)
    # The west service strip stops lower than the rest of the block.
    high = [(W, S), (51.8, S), *lower, (E, -52.3), (E, 51.6), *upper,
            (51.8, N), (-48, N), (-48, 47), (-54, 27), (-64, -27.5), (W, -27.5)]
    m.prism(high, HEAD, TOP, SLATE, cap=False, bottom=True)
    inner = [(W+.7, S+.7), (51.1, S+.7), *near, (E-.7, -51.6),
             (E-.7, 50.9), *far, (51.1, N-.7), (-47.3, N-.7),
             (-47.3, 47), (-53.4, 27), (-63.4, -28.2), (W+.7, -28.2)]
    m.cap(high, TOP, SIDE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, SIDE)
    m.cap(inner, ROOF, DECK)
    strip = [(W, -27.5), (-64, -27.5), (-54, 27), (-48, 47), (W, 47)]
    m.prism(strip, HEAD, 35, SIDE, DECK)

    # East front on Mulberry Street.
    east = m.wall((E, -52.3), (E, 51.6))
    back = m.wall((E-2.8, -27), (E-2.8, 27))
    curtain_bay(m, back, 0, 54, SILL, HEAD, 20, 8, 1, .2)
    south = m.wall((W, S), (52, S))
    sback = m.wall((-14, S+2.8), (36, S+2.8))
    # The annex rises in front of the lower glass on Lafayette Street.
    curtain_bay(m, sback, 0, 50, 17, HEAD, 18, 6, 2, .18)
    # The south recess begins above the low wings.
    m.box(11, S+1.4, SILL, 50, 2.8, 17-SILL, SLATE, bottom=False)
    # Brick returns face into both recesses.
    m.wall((E, -27), (E-2.8, -27)).panel(1.4, SILL, 2.8, HEAD-SILL, RETURN, .05)
    m.wall((E-2.8, 27), (E, 27)).panel(1.4, SILL, 2.8, HEAD-SILL, RETURN, .05)
    m.wall((-14, S), (-14, S+2.8)).panel(1.4, SILL, 2.8, HEAD-SILL, RETURN, .05)
    m.wall((36, S+2.8), (36, S)).panel(1.4, SILL, 2.8, HEAD-SILL, RETURN, .05)
    for a, b in ((4.4, 25.3), (79.3, 99.5)):
        east.panel((a+b)/2, SILL, b-a, HEAD-SILL, RED, .1)
    south.panel(31.5, 17, 51, HEAD-17, RED, .1)
    south.panel(114, 17, 14, HEAD-17, RED, .1)

    # Ground floor lobby, louvres and entries along the east pavement.
    curtain_bay(m, east, 1, 102.9, 1, 6.9, 40, 2, 3, .22, SHOP)
    east.box(51.95, 7, 102.5, .75, .4, SIDE, .3)
    if m.detail:
        for j in range(5):
            east.panel(51.95, 8.3+.38*j, 56, .17, "30363c", .07)
    for s in (14, 40, 52, 64, 90):
        east.box(s, 4.4, 5, 1.7, .32, FIN, .85)
        east.panel(s, 1.35, 4.2, 2.8, lit("ffd69a"), .22)
        if m.detail:
            for k in range(-2, 3):
                east.panel(s+k*1.05, 1.3, .12, 2.9, FIN, .28)
        m.light(*east.xy(s, 2.8), 4.2, 7.5, "ffcf8a")

    # The video wall is a row of separate slats, so the lobby can see out.
    for i in range(16):
        s = 51.95+(i-7.5)*1.86
        east.box(s, 15.4, 1.12, .42, 14.2, FIN, -.2)
        east.panel(s, 15.6, .98, 13.8, display("4c7f9e"), .06)
        if m.detail:
            east.box(s+.93, SILL, .24, .4, HEAD-SILL, FIN, -.55, top=False)
    # A blank fascia stands in for the sign.
    east.box(51.95, 34.6, 25, .3, 1.5, "dfe3e4", .17)
    south.box(82, 34.7, 21, .3, 1.4, "dfe3e4", .17)

    # The quieter north and west walls are interpreted from the visible frame.
    north = m.wall((52, N), (-48, N))
    for a, b in ((5, 30), (70, 95)):
        north.panel((a+b)/2, SILL, b-a, HEAD-SILL, RED, .1)
    curtain_bay(m, north, 34, 66, SILL, HEAD, 12, 8, 4, .16)
    curtain_bay(m, north, 5, 95, 1.7, 6.4, 34, 1, 5, .2, SHOP)
    west = m.wall((W, 47), (W, S))
    for i in range(5):
        west.panel(13+24*i, SILL, 20, HEAD-SILL, RED, .1)
    if m.detail:
        for i in range(4):
            west.panel(25+24*i, 0, 5.2, 4.7, metal("7d868b"), .1)


def corner(m, x, y, key, start, stop):
    """Round glass lobby. The visible arc has 28 of the 40 facets."""
    n, z0, z1, floors = 40, BASE, 37.3, 11
    ring = circle(x, y, R, n)
    m.sides(ring, z0, ring, z1, TOWER)
    m.cap(ring, z1, WHITE)
    m.sides(circle(x, y, R+.12, n), z1-.5, circle(x, y, R+.12, n), z1+.5, TRIM)
    inner = circle(x, y, R-.25, n)
    m.sides(inner[::-1], z1, inner[::-1], z1+.5, TRIM)
    for i in range(n):
        a = tau*(i+.5)/n
        if cos(a-start) < stop:
            continue
        w = m.wall(ring[i], ring[(i+1) % n])
        h = (z1-1.5)/floors
        for j in range(floors):
            r = pick(key, i, j)
            if r < .22:
                w.panel(w.length/2, 1.5+j*h+.25, w.length-.3, h-.5,
                        window(WARM[int(r*1000) % 3]), .06)
        if m.detail:
            w.panel(0, 1, .17, z1-1, TRIM, .13)
            for j in range(floors):
                w.panel(w.length/2, 1.5+j*h-.1, w.length, .2, TRIM, .12)
    # Doors look toward the street corner.
    for d in (-.36, -.12, .12, .36):
        a = start+d
        c, s = cos(a), sin(a)
        p, q = (x+(R+.1)*c, y+(R+.1)*s), (-s*1.15, c*1.15)
        w = m.wall((p[0]-q[0], p[1]-q[1]), (p[0]+q[0], p[1]+q[1]))
        w.panel(1.15, 1.2, 2.1, 2.9, lit("ffdba6"), .15)
        w.box(1.15, 4.5, 2.9, 1.8, .28, FIN, .9)
        if m.detail:
            w.panel(1.15, 1.2, .12, 2.9, FIN, .2)
    m.light(x+14.5*cos(start), y+14.5*sin(start), 4.8, 11, "ffd28e")


def annex(m):
    """Low brick wings on Lafayette Street, stepping down from the west."""
    y0, y1 = -111.8, S+.05
    parts = [(W, -47, 26.4), (-47, 25.5, 17.4), (25.5, 51.7, 13.6)]
    for a, b, z in parts:
        ring = [(a, y0), (b, y0), (b, y1), (a, y1)]
        m.prism(ring, BASE, z, ANNEX, DECK)
    # The eastern wing keeps its brick parapet above a sunken equipment deck.
    m.box(38.6, y0+.35, 13.6, 26.2, .7, 3.9, ANNEX)
    m.box(51.35, -93.7, 13.6, .7, 35.5, 3.9, ANNEX)
    m.box(38.5, -94.4, 13.6, 24, 3.2, 3.7, DUCT)
    m.box(36.5, -82.4, 13.6, 7, 3.5, 2.2, SCREEN)
    m.box(-57, -94, 26.4, 12, 5, 2.9, DUCT)
    m.box(-57, -82, 26.4, 10, 4, 1.5, DUCT)
    m.box(-11, y0+.2, 17.4, 72.5, .4, .7, ANNEX)
    front = m.wall((W, y0), (51.7, y0))
    for i in range(16):
        s = 7+7.2*i
        k = pick(6, i) < .3
        front.panel(s, 1.4, 4.7, 3.7, window(WARM[i % 3]) if k else SHOP, .08)
        if m.detail:
            front.panel(s, 1.4, .13, 3.7, TRIM, .13)
            front.panel(s, 5.2, 5.1, .3, "d1c5b4", .12)
    if m.detail:
        front.panel(61.3, 9.4, 122, .22, "71372d", .07)
        front.panel(61.3, 13.0, 122, .22, "71372d", .07)
    side = m.wall((51.7, y0), (51.7, y1))
    side.panel(24, 1.3, 9.6, 4, lit("ffd69a"), .1)
    side.box(24, 5.6, 11, 2.2, .4, FIN, 1.1)
    if m.detail:
        for i in range(7):
            side.panel(19.2+1.6*i, 1.3, .14, 4, FIN, .16)
    m.light(55.5, -87.8, 4.6, 9, "ffcf8a")


def rooftop(m):
    # Long air handlers follow the turned roof. Size and top height are surveyed.
    for x, y, w, d, z in [
            (-20.3, 68.5, 26, 3.8, 40.4), (-22, 61.6, 25, 3.8, 40.4), (-1.2, 60.7, 9.5, 4.5, 40.4),
            (-48.3, -48.3, 24, 3.8, 40.4), (-49, -55.7, 25, 3.8, 40.4), (-28.3, -56, 10, 4, 40.4),
            (-3.7, -59, 9, 4, 40.4), (16.5, -61.5, 23, 3.6, 40.4), (14, -68, 25, 3.6, 40.4),
            (-11.2, 60.5, 3, 13, 40.4), (-36.3, -52, 3, 13, 40.4), (3.5, -60, 3, 10, 40.4),
            (32.5, 57.5, 3.8, 27, 40.4), (39.6, 57, 3.8, 25, 40.4), (24.5, 54.4, 4.4, 10, 40.4),
            (48, 48.5, 4, 13, 39), (13, 61, 4.2, 9, 38.4), (-16.5, -67, 3.6, 11, 38.4)]:
        m.box(x, y, ROOF, w, d, z-ROOF, DUCT, SKEW, bottom=False)
        if m.detail:
            along_x = w > d
            n = max(1, round(max(w, d)/5))
            for i in range(n):
                t = ((i+.5)/n-.5)*max(w, d)
                dx, dy = (t, 0) if along_x else (0, t)
                m.box(x+dx*cos(SKEW)-dy*sin(SKEW), y+dx*sin(SKEW)+dy*cos(SKEW), z,
                      1.9, 1.9, .22, "8b9396", SKEW, bottom=False)
    for x, y, w, d, z in [(68, 7.7, 5, 15, 40.4), (66.5, -32.5, 2.8, 12, 38.6),
                          (60, -46.2, 14, 4.8, 39.9), (-36, -65.5, 12, 3.8, 38.9)]:
        m.box(x, y, ROOF, w, d, z-ROOF, DUCT, bottom=False)
    # Ribbed screen beside the northeast tower, and its southern counterparts.
    ne = [(55, 34.7), (61.9, 29.4), (62, 27), (75, 27), (75, 50.6), (63.5, 50.6), (55, 50.6)]
    m.prism(ne, ROOF, 39.8, standing_seam("aeb5b7"), DECK)
    m.box(41.5, -66.5, ROOF, 18.6, 16.4, 2.1, standing_seam("a4abad"), top=DECK)
    m.box(-66, -56, ROOF, 9.6, 12, 2.5, standing_seam("a4abad"), top=DECK)
    for y in (39.5, 32.5, 26.2, 20):
        m.box(-62.6, y, 35, 7.8, 4.6, 7.4, DUCT)
        if m.detail:
            m.column(-62.6, y, 42.4, 1.7, .25, "6d777b", 10)
    # Flat landing pad on the southwest deck. No lettering is drawn.
    m.box(-55, -67.5, ROOF, 13.5, 13.5, .5, "a4adae", SKEW)
    if m.detail:
        a, b = circle(-55, -67.5, 5, 24), circle(-55, -67.5, 4.55, 24)
        for i in range(24):
            j = (i+1) % 24
            m.quad((*a[i], ROOF+.57), (*a[j], ROOF+.57), (*b[j], ROOF+.57), (*b[i], ROOF+.57), WHITE)
    # Two slim masts have matching survey tops, 58 m above local grade.
    for x, y, foot, z in ((-7.1, -52.4, ROOF, 58.0), (15.5, 48.0, ROOF, 58.2)):
        m.beam((x, y, foot), (x, y, z), .3, metal("8b959a"), 5, r2=.16)


def build(m):
    block(m)
    corner(m, *TOWERS[0], 7, radians(40), -.35)
    corner(m, *TOWERS[1], 8, radians(-40), -.35)
    annex(m)
    # Low service room in the northwest step of the plan.
    m.box(-59.5, 52.4, BASE, 23, 10.8, 11.2-BASE, SIDE, top=DECK)
    arena_roof(m)
    rooftop(m)
