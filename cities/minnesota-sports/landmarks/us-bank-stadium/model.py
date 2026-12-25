"""U.S. Bank Stadium, Minneapolis. A folded zinc hull under one off-centre ridge.

Survey points below are east, north and height in the minnesota-sports frame.
Heights are above the 259.5 m plaza. The two roof planes and their edges come
from USGS lidar returns. Fold lines, glazing and the sunken field are drawn.
"""
from math import hypot, pi
from art import (along, clear_glass, display, edges, glass, lit, metal, seats,
                 standing_seam, turf, washed)

SHIFT = 20.  # The anchor sits on level ground 20 m south of the pack origin.
T = (.72592, -.68778)    # along the ridge, prow to southeast
N = (-.68778, -.72592)   # across it, towards the film roof
W = (-.4075, -.9132)     # down the film slope, parallel to the west glass

ZINC = standing_seam("4b5056")
FOLD = standing_seam("3d4248")
SLATE = standing_seam("5b6167")
BLACK = metal("292d32")
RUST = metal("7a4030")
WHITE = "e9ecea"
DECK = "b9bfc1"
STRIP = "cfd2cf"
STEEL = metal("d5dadb")
PANE = clear_glass("a9cbd8")
FILM = clear_glass("dfeaec")
DARK = glass("4f7284")
FLOOR = "a9a59d"
SEAT = "5a3f86"
FIELD_Z = -13.


def p(x, y, z): return (x, y + SHIFT, z)
def uv(u, v): return (-72 + u*T[0] + v*N[0], 78 + u*T[1] + v*N[1] + SHIFT)
def north(x, y): return 75.9195 - .262768*x - .159916*y
def south(x, y): return 72.0474 + .103339*x + .226496*y
def on(plane, x, y, up=0): return p(x, y, plane(x, y) + up)


# Roof edge, clockwise from the prow.
PROW = on(south, -72, 78)
RN = on(north, 64, 69.5)
RE = on(north, 161, -21)
RF = on(north, 174, -67)
RR = on(south, 147.5, -127.2)
RS = on(south, 79, -188.5)
RT = on(south, 32, -168)
RU = on(south, -28, -129.5)
RM = on(south, -61, -95.25)
RW = on(south, -94, -61)
RC = on(south, -54.5, 27.5)
FOOT = p(-49.9, 38, 0)

# Top and foot of the zinc walls, which stand outside the roof gutter.
TN, BN = p(60, 74, 42), p(57, 87, -3)
TE, BE = p(163, -8, 31.5), p(163, -7, -7)
TF, BF = p(184, -82, 31.5), p(184.5, -82, -7)
TR, BR = p(152.5, -126, 50), p(159, -122, -5)
TQ, BQ = p(147, -132, 50), p(149, -138, -5)
BP = p(113, -175, -7)
TS, BS = p(77, -194, 30), p(77, -196, -7)
TT, BT = p(35, -173, 31), p(33, -177, -5)
TU, BU = p(-33, -130, 34), p(-41, -132, -3)
TM, BM = p(-60, -99, 40), p(-67, -108, -3)
TW, BW = p(-94, -61.3, 46), p(-93, -64, -3)


def lerp(a, b, t): return tuple(i + (j-i)*t for i, j in zip(a, b))
def drop(a, h): return (a[0], a[1], a[2]-h)


def normal(a, b, c):
    u, v = [[k-i for i, k in zip(a, q)] for q in (b, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    size = hypot(*n)
    return tuple(i/size for i in n)


def out(a, n, d): return tuple(i + d*j for i, j in zip(a, n))


def fan(m, points, tint):
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def strip(m, a, b, width, tint, n, lift=.2):
    """A flat band centred on a line that lies in a face with normal n."""
    d = [j-i for i, j in zip(a, b)]
    size = hypot(*d)
    d = [i/size for i in d]
    s = (n[1]*d[2]-n[2]*d[1], n[2]*d[0]-n[0]*d[2], n[0]*d[1]-n[1]*d[0])
    a, b = out(a, n, lift), out(b, n, lift)
    m.quad(out(a, s, -width/2), out(b, s, -width/2),
           out(b, s, width/2), out(a, s, width/2), tint)


def clip(poly, origin, axis, lo, hi):
    """Keep the part of a convex polygon between two parallel lines."""
    def side(ring, limit, sign):
        result = []
        for a, b in edges(ring):
            da, db = [sign*((q[0]-origin[0])*axis[0]+(q[1]-origin[1])*axis[1]-limit)
                      for q in (a, b)]
            if da >= 0: result.append(a)
            if da*db < 0: result.append(along(a, b, da/(da-db)))
        return result
    first = side(poly, lo, 1)
    return side(first, hi, -1) if first else []


def roof(m):
    ridge = [PROW, RN, RE, RF, RR]
    fan(m, [RN, PROW, RR, RF, RE], DECK)
    # Opaque strip beside the ridge and the borders of the film roof.
    q = [on(south, -48.2, 20.5), on(south, 50, -47.5), on(south, 141, -124.5)]
    west = on(south, -86.8, -62.5)
    fan(m, [RC, q[0], q[1], RR, PROW], STRIP)
    m.tri(q[1], q[2], RR, STRIP)
    m.quad(RW, west, q[0], RC, WHITE)
    film = [west, on(south, -58, -93.4), on(south, -26.8, -127), on(south, 32.3, -165.7),
            on(south, 78.5, -185.8), q[2], q[1], q[0]]
    border = [RW, RM, RU, RT, RS, RR]
    for a, b, c, d in zip(border, border[1:], film[1:], film):
        m.quad(a, b, c, d, WHITE)
    # Pillows are shallow white ribs over one clear sheet. The coarse version
    # carries half as many at twice the width, so the tone stays the same.
    flat = [a[:2] for a in film]
    fan(m, film, FILM)
    across = (-W[1], W[0])
    origin = q[0][:2]
    reach = [(a[0]-origin[0])*across[0]+(a[1]-origin[1])*across[1] for a in flat]
    pitch = 3.05 if m.detail else 6.1
    k = int(min(reach)//pitch)
    # The outline is convex apart from its slight kink beside the ridge.
    while k*pitch < max(reach):
        piece = clip(flat, origin, across, (k+.18)*pitch, (k+.82)*pitch)
        if len(piece) > 2:
            fan(m, [(x, y, south(x, y-SHIFT)+.32) for x, y in piece], "f1f4f3")
        k += 1
    # Black fascia hangs below the edge. Its blade deepens at the prow.
    low = [lerp(PROW, FOOT, .125), drop(RN, 4), drop(RE, 3.4), drop(RF, 3.8), drop(RR, 4.6)]
    for a, b, c, d in zip(ridge, ridge[1:], low[1:], low):
        m.quad(b, a, d, c, BLACK)
    lower = [RR, RS, RT, RU, RM, RW]
    for a, b in zip(lower, lower[1:]):
        h, g = [4.6 if i is RR else 1.2 if i is RW else 3.4 for i in (a, b)]
        m.quad(b, a, drop(a, h), drop(b, g), BLACK)
    for a, b in zip(ridge[:-1], ridge[1:]):
        m.beam(a, b, .32, "dfe3e2", 4)
    for a, b in zip([RR, RS, RT, RU, RM, RW, RC], [RS, RT, RU, RM, RW, RC, PROW]):
        m.beam(a, b, .32, WHITE, 4)
    # The open snow gutter follows the north edge.
    up = normal(PROW, RR, RN)
    for a, b in ((PROW, RN), (RN, RE), (RE, RF), (RF, RR)):
        mid = [(PROW[i]+RN[i]+RE[i]+RF[i]+RR[i])/5 for i in range(3)]
        inset = [lerp(i, mid, 2.7/hypot(i[0]-mid[0], i[1]-mid[1])) for i in (a, b)]
        strip(m, *inset, 1.5, "59636a", up, .1)
        if m.detail:
            n = int(hypot(a[0]-b[0], a[1]-b[1])/5.5)
            for i in range(1, n):
                c, d = lerp(a, b, i/n), lerp(*inset, i/n)
                strip(m, c, lerp(c, d, 1.45), .4, "dfe3e2", up, .16)
    # Service rail just north of the crest, from the measured +1.9 m line.
    def crest(u, h):
        x, y = uv(u, -2)
        return (x, y, north(x, y-SHIFT)+h)
    m.beam(crest(12, 1.8), crest(292, 1.8), .16, "7b8488", 4)
    if m.detail:
        m.beam(crest(12, .95), crest(292, .95), .1, "7b8488", 3)
        for i in range(36):
            m.beam(crest(12+8*i, 0), crest(12+8*i, 1.8), .12, "7b8488", 3)
    # Two obstruction beacons on short masts.
    for x, y, top in ((-52, 55.5, 87.5), (42.3, -33.8, 77.2)):
        a = on(south, x, y)
        m.column(a[0], a[1], a[2]-.2, .2, top-a[2]-.7, STEEL, 6)
        m.column(a[0], a[1], top-.95, .5, .95, lit("ff4635"), 8)


def ribbon(m, a, b, c, d, bays, skip=4):
    """Clerestory panes. a-b is the sill and d-c the head."""
    n = normal(a, b, c)
    # The tall northwest opening is warped, so follow it bay by bay.
    parts = bays if b[2] > a[2]+3 else 3
    for i in range(parts):
        s, t = i/parts, (i+1)/parts
        m.quad(lerp(a, b, s), lerp(a, b, t), lerp(d, c, t), lerp(d, c, s), DARK)
    for i in range(bays):
        if (i*7+3) % 5 >= skip:
            continue
        s, t = (i+.12)/bays, (i+.88)/bays
        q = [lerp(a, b, s), lerp(a, b, t), lerp(d, c, t), lerp(d, c, s)]
        q = [lerp(q[j], q[(j+2) % 4], .06) for j in range(4)]
        m.quad(*[out(k, n, .14) for k in q], washed("a7cad0"))


def grid(m, tri, columns, rows, n):
    """Mullions on a triangle, parallel to its base and falling from its apex."""
    if not m.detail:
        return
    apex, a, b = tri
    for i in range(1, columns):
        m.wire(out(lerp(a, b, i/columns), n, .14), out(apex, n, .14), .07, "c5d0d3")
    for i in range(1, rows):
        t = i/rows
        m.wire(out(lerp(apex, a, t), n, .14), out(lerp(apex, b, t), n, .14), .08, "c5d0d3")


def rooms(m, tri, spots):
    """Small occupied bays behind the entry glass, at both detail levels."""
    apex, a, b = tri
    n = normal(*tri)
    for t, s, w in spots:
        c, d = [lerp(lerp(a, apex, t), lerp(b, apex, t), k) for k in (s, s+w)]
        rise = 2.4/hypot(*(i-j for i, j in zip(apex, lerp(a, b, .5))))
        q = [c, d, lerp(d, apex, rise), lerp(c, apex, rise)]
        m.quad(*[out(k, n, .13) for k in q], lit("d9e7dc"))


def walls(m):
    # Northwest. A zinc blade springs from the north corner to the prow.
    tip = lerp(PROW, FOOT, .37)
    crown, spring = p(25, 73.7, 48), p(36, 87.5, -2)
    head = [lerp(PROW, FOOT, .125), drop(RN, 4)]
    fan(m, [spring, BN, TN, crown, tip][::-1], ZINC)
    fan(m, [spring, BN, TN, crown, tip], ZINC)
    over = lerp(*head, .71)
    behind = p(30, 80, -2)
    ribbon(m, TN, crown, over, head[1], 11)
    ribbon(m, crown, tip, head[0], over, 24)
    m.tri(TN, (RN[0], RN[1], TN[2]), head[1], DARK)
    face = (tip, FOOT, behind)
    m.tri(FOOT, behind, tip, DARK)
    m.tri(spring, tip, behind, RUST)
    n = normal(FOOT, behind, tip)
    if n[1] < 0: n = tuple(-i for i in n)
    grid(m, face, 26, 15, n)
    rooms(m, (tip, FOOT, behind), ((.05, .14, .1), (.05, .34, .13), (.05, .58, .08),
                                   (.16, .22, .09), (.16, .55, .12), (.31, .4, .1)))
    # The dark west face of the prow with its blank screen.
    m.tri(PROW, FOOT, RC, FOLD)
    n = normal(PROW, FOOT, RC)
    m.beam(PROW, FOOT, .5, RUST, 4)
    def face_pt(s, z):
        a = lerp(PROW, FOOT, (PROW[2]-z)/PROW[2])
        b = lerp(RC, FOOT, (RC[2]-z)/RC[2])
        return out(lerp(a, b, s), n, .35)
    m.quad(face_pt(.2, 43), face_pt(.24, 28), face_pt(.86, 26.5), face_pt(.88, 41), BLACK)
    n2 = out((0, 0, 0), n, .15)
    m.quad(*[tuple(i+j for i, j in zip(face_pt(*q), n2)) for q in
             ((.25, 42), (.29, 29), (.81, 27.7), (.83, 40.2))], display("56668a"))

    # Zinc walls clockwise from the north corner.
    def zinc(a, b, c, d, tint):       # foot a-b, crown c-d, seen from outside
        m.tri(a, b, c, tint); m.tri(a, c, d, tint)
    m.tri(BE, BN, TE, ZINC); m.tri(BN, TN, TE, ZINC)
    zinc(BF, BE, TE, TF, SLATE)
    zinc(BR, BF, TF, TR, ZINC)
    m.tri(BP, BQ, TQ, ZINC); m.tri(BP, TQ, TS, SLATE); m.tri(BS, BP, TS, FOLD)
    zinc(BT, BS, TS, TT, ZINC)
    zinc(BU, BT, TT, TU, ZINC)
    zinc(BM, BU, TU, TM, FOLD)
    zinc(BW, BM, TM, TW, ZINC)
    m.quad(BW, TW, RW, p(-93.9, -61, 0), RUST)

    # Clerestory above, set back on the roof line behind a flat gutter.
    loop = [(TN, RN, 4), (TE, RE, 3.4), (TF, RF, 3.8), (TR, RR, 4.6), (TQ, RR, 4.6),
            (TS, RS, 3.4), (TT, RT, 3.4), (TU, RU, 3.4), (TM, RM, 3.4), (TW, RW, 1.2)]
    bays = [26, 9, 11, 1, 17, 10, 14, 9, 9]
    for (a, r, h), (b, s, g), n in zip(loop, loop[1:], bays):
        c, d = (r[0], r[1], a[2]), (s[0], s[1], b[2])
        m.quad(b, a, c, d, "60686d")
        if hypot(c[0]-d[0], c[1]-d[1]) > 1:
            ribbon(m, d, c, drop(r, h), drop(s, g), n)
        m.beam(a, b, .3, BLACK, 4)
        if m.detail and n > 5:
            for i in range(1, n):
                m.beam(lerp(a, b, i/n), lerp(c, d, i/n), .16, "9da5a8", 3)

    # The tall glass split below the east end of the ridge.
    cleft = (p(149.8, -129.5, 53), p(148.5, -137, -5), p(158, -123, -5))
    m.tri(*cleft, DARK)
    n = normal(*cleft)
    grid(m, cleft, 6, 15, n)
    m.tri(TR, cleft[2], BR, RUST); m.tri(TR, cleft[0], cleft[2], RUST)
    m.tri(TQ, BQ, cleft[1], RUST); m.tri(TQ, cleft[1], cleft[0], RUST)
    rooms(m, cleft, ((.1, .2, .3), (.24, .5, .3), (.47, .25, .4)))

    # Triangular entry glass cut into the northeast and southwest walls.
    def cut(a, b, c, d, corners, cols, rows, spots, trim):
        # a-b foot, c-d crown. Corners are fractions along the wall and heights.
        # Each cut stays inside the lower of the two triangles in its wall.
        foot, head = (a, d) if trim else (b, c)
        def at(s, z):
            low = lerp(a, b, s)
            t = (z-low[2])/(head[2]-foot[2])
            return tuple(i+t*(k-j) for i, j, k in zip(low, foot, head))
        n = normal(a, b, head)
        tri = tuple(out(at(*q), n, .25) for q in corners)
        m.tri(*tri, DARK)
        grid(m, tri, cols, rows, n)
        rooms(m, tri, spots)
        m.beam(tri[0], tri[1 if trim else 2], .85, RUST, 4)
        m.beam(tri[0], tri[2 if trim else 1], .5, BLACK, 4)
    cut(BE, BN, TN, TE, ((.06, 26), (.31, -5), (.95, -2)), 24, 9,
        ((.1, .08, .1), (.1, .3, .07), (.1, .5, .12), (.1, .78, .06), (.3, .12, .12), (.3, .5, .1), (.5, .3, .15)), True)
    cut(BT, BS, TS, TT, ((.88, 23), (.04, -4), (.7, -6)), 14, 8,
        ((.12, .2, .12), (.12, .55, .1), (.33, .35, .15)), False)

    # One pale band runs around the east half, changing pitch at every fold.
    def band(a, b, c, d, za, zb, lift=.3):
        def at(q, r, z): return lerp(q, r, (z-q[2])/(r[2]-q[2]))
        if c == d or lift > 1:
            strip(m, at(a, d, za), at(b, c, zb), 1.35, WHITE, normal(a, b, c), lift)
            return
        # Bend the band where the wall folds along its diagonal.
        t = (za-a[2])/(c[2]-a[2]-zb+za)
        q = lerp(a, c, t)
        strip(m, at(a, d, za), q, 1.35, WHITE, normal(a, c, d), lift)
        strip(m, q, at(b, c, zb), 1.35, WHITE, normal(a, b, c), lift)
    band(BE, BN, TN, TE, 13.5, 3.5, 1.35)
    band(BF, BE, TE, TF, 16, 13.5)
    band(BR, BF, TF, TR, 11, 16)
    band(BP, BQ, TQ, TQ, 11.5, 12.5)
    band(BS, BP, TS, TS, 9, 11.5)
    q, r = [lerp(BP, k, (11.5-BP[2])/(k[2]-BP[2])) for k in (TS, TQ)]
    strip(m, q, r, 1.35, WHITE, normal(BP, TQ, TS), .3)
    if m.detail:
        # Scattered dark louvres and service openings.
        for a, b, c, d, marks in ((BF, BE, TE, TF, ((.25, 21, 3), (.32, 21, 3), (.7, 5, 5))),
                                  (BR, BF, TF, TR, ((.35, 22, 3), (.45, 22, 3), (.6, 4, 5)))):
            for s, z, w in marks:
                if z > a[2]+s*(c[2]-a[2]):      # above the fold
                    q, u, v, n = lerp(d, c, s), d, a, normal(a, c, d)
                    along_wall = tuple(j-i for i, j in zip(d, c))
                else:
                    q, u, v, n = lerp(a, b, s), b, c, normal(a, b, c)
                    along_wall = tuple(j-i for i, j in zip(a, b))
                t = (z-q[2])/(v[2]-u[2])
                mid = tuple(i+t*(k-j) for i, j, k in zip(q, u, v))
                k = w/2/hypot(*along_wall)
                strip(m, tuple(i-k*j for i, j in zip(mid, along_wall)),
                      tuple(i+k*j for i, j in zip(mid, along_wall)), 3, "23272b", n, .3)


def west(m):
    """The clear plaza wall with five tall pivoting doors."""
    a, b = p(-94, -61, 0), FOOT
    fan(m, [b, a, RW, RC][::-1], PANE)
    n = (-.9132, .4075, 0)
    run = hypot(b[0]-a[0], b[1]-a[1])
    corner = hypot(RC[0]-a[0], RC[1]-a[1])
    def head(s):
        if s <= corner: return RW[2]+(RC[2]-RW[2])*s/corner
        return RC[2]*(run-s)/(run-corner)
    def at(s, z, d=.12): return out(lerp(a, b, s/run)[:2]+(z,), n, d)
    step = 3.4 if m.detail else 13.6
    for i in range(1, int(run/step)+1):
        s = i*step
        if head(s) > 1: m.beam(at(s, 0), at(s, head(s)), .1 if m.detail else .17, STEEL, 3)
    for k in range(1, 15 if m.detail else 4):
        z = k*(4.6 if m.detail else 18.4)
        s0 = max(0, (z-RW[2])/(RC[2]-RW[2])*corner)
        s1 = run-(run-corner)*z/RC[2]
        if s1 > s0: m.beam(at(s0, z), at(s1, z), .08 if m.detail else .14, STEEL, 3)
    m.beam(at(0, 0), at(0, RW[2]), .75, WHITE, 4)
    # Door leaves step from 29 m by the prow down to 23 m.
    s0, wide = 17, 14.6
    for i in range(6):
        h = 22.9+1.2*min(i, 5)
        m.beam(at(s0+i*wide, 0, .4), at(s0+i*wide, h, .4), .34, STEEL, 4)
    m.beam(at(s0, 22.9, .4), at(s0+5*wide, 28.9, .4), .34, STEEL, 4)
    for i in range(5):
        c = at(s0+(i+.5)*wide, 0, .9)
        m.box(c[0], c[1], -.1, 9.4, 1.7, 3.3, STEEL, pi/2-.4197, "dfe3e2", False)
        if m.detail:
            for j in range(6):
                e = at(s0+(i+.5)*wide+(j-2.5)*1.5, .1, 1.82)
                f = at(s0+(i+.5)*wide+(j-2.5)*1.5+1.1, .1, 1.82)
                m.quad(f, e, drop(e, -2.5), drop(f, -2.5), lit("ffe5ba") if (i+2*j) % 4 == 0 else DARK)


def tier(m, near, far, z, top, rows, color=SEAT):
    """One rake between two edges, given in ridge coordinates."""
    a, b = [uv(*q) for q in near]
    c, d = [uv(*q) for q in far]
    rows = rows if m.detail else 1
    tint = seats(color)
    for i in range(rows):
        s, t = i/rows, (i+1)/rows
        h0, h1 = z+(top-z)*s, z+(top-z)*t
        l, r, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
        if m.detail:
            m.quad((*l, h0), (*r, h0), (*r, h1), (*l, h1), tint)
            h0 = h1
        m.quad((*l, h0), (*r, h0), (*v, h1), (*u, h1), tint)
    m.quad((*c, top), (*d, top), (*d, top-3), (*c, top-3), FLOOR)
    m.quad((*a, z-1.4), (*b, z-1.4), (*b, z), (*a, z), "e2e0dc")


PIT = [(84, -44), (84, 62), (108, 86), (212, 86), (240, 62), (240, -44), (212, -68), (108, -68)]
RIM = [(97, -20), (97, 38), (103, 44), (217, 44), (223, 38), (223, -20), (217, -26), (103, -26)]


def bowl(m):
    # The sunken field and lower bowl. Depth is estimated.
    ring = [uv(*q) for q in RIM]
    m.cap(ring[::-1] if area(ring) < 0 else ring, FIELD_Z, turf("53803f"))
    mid, half = 9., 24.4
    for i in range(12):
        a = 105.15+9.144*i
        end = i in (0, 11)
        q = [uv(a, mid-half), uv(a, mid+half), uv(a+9.144, mid+half), uv(a+9.144, mid-half)]
        m.quad(*[(*k, FIELD_Z+.1) for k in q], turf("67488f" if end else "67994e" if i % 2 else "5c8d46"))
    marks = [105.15+9.144*(1+i/2) for i in range(21)] if m.detail else [114.3, 160, 205.7]
    for a in marks:
        q = [uv(a-.16, mid-half), uv(a-.16, mid+half), uv(a+.16, mid+half), uv(a+.16, mid-half)]
        m.quad(*[(*k, FIELD_Z+.2) for k in q], "f0f3ea")
    for v in (mid-half, mid+half):
        q = [uv(105, v-.5), uv(105, v+.5), uv(215, v+.5), uv(215, v-.5)]
        m.quad(*[(*k, FIELD_Z+.2) for k in q], "f0f3ea")
    if m.detail:
        for u in (105.15, 214.9):
            x, y = uv(u, mid)
            c, d = uv(u, mid-2.82), uv(u, mid+2.82)
            m.beam((x, y, FIELD_Z), (x, y, FIELD_Z+3), .16, "f3d34a", 5)
            m.beam((*c, FIELD_Z+3), (*d, FIELD_Z+3), .12, "f3d34a", 4)
            for q in (c, d): m.beam((*q, FIELD_Z+3), (*q, FIELD_Z+10.7), .1, "f3d34a", 4)
    order = list(zip(RIM, RIM[1:]+RIM[:1], PIT, PIT[1:]+PIT[:1]))
    for (a, b, c, d) in order:
        tier(m, (a, b), (c, d), FIELD_Z+1.4, .6, 12)
    # Concourse floor between the lower bowl and the hull.
    rim = [q[:2] for q in (p(-91.5, -61.5, 0), lerp(BM, TM, .16), lerp(BU, TU, .2), lerp(BT, TT, .3), p(76, -192, 0), p(112, -173, 0), p(148, -136, 0),
                           p(157, -123, 0), p(182, -82, 0), p(161, -9, 0), p(57, 84, 0), p(30, 79.5, 0), FOOT)]
    hole = [uv(*q) for q in PIT]
    m.cap(rim, .4, FLOOR, [hole])
    # Club level and upper deck on both sidelines, then the east end.
    for s in (-1, 1):
        def v(k): return mid+s*k
        tier(m, ((104, v(66)), (216, v(66))), ((104, v(82)), (216, v(82))), 8, 15.5, 9)
        tier(m, ((104, v(80)), (216, v(80))), ((112, v(99)), (208, v(99))), 21.5, 32, 11)
    tier(m, ((230, -48), (230, 66)), ((250, -48), (250, 66)), 7, 15.5, 9)
    tier(m, ((240, -46), (240, 64)), ((262, -40), (262, 58)), 21.5, 32, 11)
    # Hanging video boards at both ends.
    for u, side in ((92, 1), (231, -1)):
        a, b = uv(u, -9), uv(u, 27)
        q = [(*a, 9), (*b, 9), (*b, 20), (*a, 20)]
        m.quad(*(q if side > 0 else q[::-1]), display("6a7fa2"))
        a, b = uv(u-side*.7, -9.6), uv(u-side*.7, 27.6)
        q = [(*a, 8.4), (*b, 8.4), (*b, 20.6), (*a, 20.6)]
        m.quad(*(q[::-1] if side > 0 else q), BLACK)


def area(ring):
    return sum(a[0]*b[1]-a[1]*b[0] for a, b in edges(ring))/2


def trusses(m):
    """The deep ridge truss and the frames that carry the film."""
    def crest(u, h):
        x, y = uv(u, 1)
        return (x, y, south(x, y-SHIFT)-h)
    r = .5 if m.detail else .7
    m.beam(crest(22, 1.6), crest(290, 1.6), r, STEEL, 5)
    m.beam(crest(40, 12), crest(278, 10), r, STEEL, 5)
    if m.detail:
        for i in range(16):
            a = 40+14.8*i
            m.beam(crest(a, 12), crest(a+7.4, 1.8), .3, STEEL, 4)
            m.beam(crest(a+7.4, 1.8), crest(a+14.8, 11), .3, STEEL, 4)
    # Seven frames fall parallel to the plaza wall.
    south_edge = [RW, RM, RU, RT, RS, RR]
    for i in range(7):
        u = 58+32*i
        x, y = uv(u, 2)
        for a, b in zip(south_edge, south_edge[1:]):
            dx, dy = b[0]-a[0], b[1]-a[1]
            det = W[0]*-dy + dx*W[1]
            k = ((a[0]-x)*-dy + dx*(a[1]-y))/det
            s = (W[0]*(a[1]-y)-W[1]*(a[0]-x))/det
            if k > 0 and 0 <= s <= 1:
                k -= 2.5
                break
        else:
            continue
        def at(t, h):
            q = (x+W[0]*k*t, y+W[1]*k*t)
            return (*q, south(q[0], q[1]-SHIFT)-h)
        m.beam(at(0, 1.1), at(1, 1.1), .32, STEEL, 4)
        m.beam(at(.04, 6), at(.96, 4.5), .32, STEEL, 4)
        if m.detail:
            n = max(3, int(k/9))
            for j in range(n):
                m.beam(at(j/n, 1.1), at((j+.5)/n, 5.2), .17, STEEL, 3)
                m.beam(at((j+.5)/n, 5.2), at((j+1)/n, 1.1), .17, STEEL, 3)


def build(m):
    bowl(m)
    trusses(m)
    walls(m)
    west(m)
    roof(m)
    # Field lighting reads through the film after dark.
    for u in (118, 160, 202):
        m.light(*uv(u, 9), FIELD_Z+16, 42, "dfeaf2")
    # Entrance pools at the plaza doors and the two glazed cuts.
    for x, y in ((-90, -44), (-78, -17), (-66, 10), (-20, 72), (105, 48)):
        m.light(x, y+SHIFT, 5, 13, "ffdcaa")


# The ground slopes about 5 m across the site, so it opens below the whole hull.
# The concourse floor covers the opening and the walls reach below grade.
PLACE = dict(name="U.S. Bank Stadium", at=[-93.258, 44.97382003], angle=0,
             group="attraction", order=1, view=[22, -22, 26, 16.72, 59, 138],
             detail=230, replace=[], anchor=[20, -20, 84],
             cut=[[(x, y+SHIFT) for x, y in
                   ((-91, -60), (-64, -105), (-38, -128), (34, -172), (76, -190),
                    (110, -170), (146, -135), (156, -122), (180, -82), (159, -10),
                    (55, 82), (33, 81), (-48, 38))]])
