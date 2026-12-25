"""Furness's red library: battlemented stair tower, gabled apse and glass book stack.

Plan and roof heights follow USGS lidar returns. Local axes turn 8.7 degrees
clockwise with the building. E() turns a survey elevation into model height.
"""
from math import cos, pi, sin
from art import (ashlar, brick, glass, metal, shingle,
                 warm, window)

PLACE = dict(name="Fisher Fine Arts Library", at=[-75.19271275, 39.95162174], angle=-8.7,
             group="attraction", view=[-3, -2, 12, 18.45, 57, 118], anchor=[-10.6, 7.3, 46],
             detail=52, replace=[])

BASE = 15.26  # survey ground at the origin, metres NAVD88


def E(z):
    return z-BASE


BRICK, TERRA, TRIM = "a14c3b", "b9604a", "c8705a"
STONE, TILE, COPPER, LEAD = "7f5447", "c0714f", "86b3a1", "a3adb0"
FLAT, PALE, DARK = "55585a", "c9bfae", "4a5a63"
FOOT = E(12.6)  # below the lowest pavement, on 34th Street
CX, AV, AR = .7, 22.3, 7.1       # apse centre and wall radius
BV, BR = 21.6, 12.2              # low reading-room ring


def pick(key, share=4):
    """Stable scatter of occupied rooms."""
    return (key*7919+key*key*31+11) % 17 < share


def pane(wall, s, z, w, h, key, arched=False, out=.06):
    paint = window("8a7a66") if pick(key) else glass(DARK)
    m = wall.model
    if m.detail:
        if arched:
            wall.arch(s, z-.16, w+.5, h+.42, TRIM, out-.03, 8)
        else:
            wall.panel(s, z-.16, w+.36, h+.4, TRIM, out-.03)
    if arched:
        wall.arch(s, z, w, h, paint, out, 8 if m.detail else 4)
    else:
        wall.panel(s, z, w, h, paint, out)
    if m.detail:
        wall.panel(s, z, .09, h, "74382e", out+.03)
        wall.panel(s, z+h*(.5 if not arched else .55), w, .09, "74382e", out+.03)


def band(m, ring, z, h, out, paint):
    """A projecting course. Each course has a lid and a soffit."""
    n = len(ring)
    big = []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        p, q = (bx-ax, by-ay), (cx-bx, cy-by)
        lp, lq = (p[0]**2+p[1]**2)**.5, (q[0]**2+q[1]**2)**.5
        n1, n2 = (p[1]/lp, -p[0]/lp), (q[1]/lq, -q[0]/lq)
        k = out/(1+n1[0]*n2[0]+n1[1]*n2[1])
        big.append((bx+(n1[0]+n2[0])*k, by+(n1[1]+n2[1])*k))
    m.prism(big, z, z+h, paint, bottom=True)


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def arc(cx, cy, r, a, b, n):
    return [(cx+r*cos(pi*(a+(b-a)*i/n)/180), cy+r*sin(pi*(a+(b-a)*i/n)/180)) for i in range(n+1)]


def merlon(m, x, y, z, w, d, h, angle):
    """Pointed terracotta cap on a brick upstand."""
    m.box(x, y, z, w, d, h*.45, BRICK, angle, top=TERRA, bottom=False)
    c, s = cos(angle), sin(angle)
    at = lambda u, v, k: (x+u*c-v*s, y+u*s+v*c, z+k)
    u, v, lo = w*.5, d*.62, h*.45
    p = [at(-u, -v, lo), at(u, -v, lo), at(u, v, lo), at(-u, v, lo)]
    f, b = at(0, -v, h), at(0, v, h)
    m.tri(p[0], p[1], f, TERRA)
    m.tri(p[2], p[3], b, TERRA)
    m.quad(p[1], p[2], b, f, TRIM)
    m.quad(p[3], p[0], f, b, TRIM)


def crenels(m, a, b, z, n, top, depth=.6):
    """Tall and short points alternate, as on the tower."""
    w = m.wall(a, b)
    for i in range(n):
        s = w.length*(i+.5)/n
        merlon(m, *w.xy(s, -depth*.55), z, w.length/n*.86, depth,
               (top-z)*(1 if i % 2 == 0 else .66), w.angle)


def finial(m, x, y, z, h, paint):
    n = 6 if m.detail else 4
    m.column(x, y, z, h*.2, h*.5, paint, n, upper=h*.07, cap=False)
    m.column(x, y, z+h*.5, h*.07, h*.2, paint, n, upper=h*.2, cap=False)
    m.column(x, y, z+h*.7, h*.2, h*.3, paint, n, upper=0)


def gabled_bay(m, wall, s, z, eave, peak, width, key, back):
    """One arched attic window under a stepped terracotta gable."""
    a, b = wall.pt(s-width/2, z, .2), wall.pt(s+width/2, z, .2)
    a1, b1 = wall.pt(s-width/2, eave, .2), wall.pt(s+width/2, eave, .2)
    top, rear = wall.pt(s, peak, .2), (*back[:2], peak)
    inner = [wall.pt(s-width/2, eave, -1), wall.pt(s+width/2, eave, -1)]
    m.quad(a, b, b1, a1, TERRA)
    m.tri(a1, b1, top, TERRA)
    m.quad(wall.pt(s-width/2, z, 0), a, a1, wall.pt(s-width/2, eave, 0), BRICK)
    m.quad(b, wall.pt(s+width/2, z, 0), wall.pt(s+width/2, eave, 0), b1, BRICK)
    m.quad(inner[0], a1, top, rear, shingle(TILE))
    m.quad(b1, inner[1], rear, top, shingle(TILE))
    pane(wall, s, z+.35, width*.52, min(2.75, peak-z-1.4), key, True, .27)
    if m.detail:
        for p in (a1, b1):
            m.beam(p, top, .13, TRIM, 4)
        finial(m, *wall.xy(s, .15), peak-.05, 1.0, TERRA)


# ------------------------------------------------------------------ main hall

def nave(m):
    west, east, south = CX-AR, CX+AR, 1.6
    steps = 21 if m.detail else 14
    curve = arc(CX, AV, AR, 0, 180, steps)
    body = [(west, south), (east, south)]+curve
    eave, ridge = E(34), E(41.5)
    m.prism(body, FOOT, eave, brick(BRICK), cap=False)
    r = AR+.28
    lip = arc(CX, AV, r, 0, 180, steps)
    apex = (CX, AV, ridge)
    tile = shingle(TILE)
    for p, q in zip(lip, lip[1:]):
        m.tri((*p, eave-.25), (*q, eave-.25), apex, tile)
    m.quad((CX-r, AV, eave-.25), (CX-r, south, eave-.25), (CX, south, ridge), apex, tile)
    m.quad((CX+r, south, eave-.25), (CX+r, AV, eave-.25), apex, (CX, south, ridge), tile)
    # The hipped crossing drops to a valley beside the tower.
    m.quad((CX, 1.8, E(41.8)), (CX, 8.6, E(35.7)), (-6.6, 8.6, E(35.7)), (-6.6, 1.8, E(41.8)), tile)
    m.beam((CX, 1.8, ridge+.1), (CX, AV, ridge+.1), .24, COPPER, 4)
    m.column(CX, AV+.1, ridge-.55, 1.0, 1.5, COPPER, 8, upper=.16, cap=False)
    finial(m, CX, AV+.1, E(42.35), 1.35, "5e8177")
    # Long roof light on the 34th Street slope.
    def slope(u, v, up=.12):
        return (u, v, ridge-(u-CX)*(ridge-eave+.25)/r+up)
    m.quad(slope(1.05, 2.6), slope(3.9, 2.6), slope(3.9, 11.6), slope(1.05, 11.6), glass("8099a4"))
    if m.detail:
        for i in range(8):
            v = 2.6+i*9/7
            m.beam(slope(1.05, v), slope(3.9, v), .06, COPPER, 3)
        m.beam(slope(3.95, 2.6), slope(3.95, 11.6), .1, COPPER, 3)
    # Apse bays: round arches, square windows, then gabled attic windows.
    bays = [(CX+AR*cos(a), AV+AR*sin(a), a) for a in [pi*(i+.5)/7 for i in range(7)]]
    bays += [(west, 20.7, pi), (west, 17.6, pi)]
    for i, (x, y, a) in enumerate(bays):
        t = (-sin(a), cos(a))
        k = AR*(1-cos(pi/steps/2)) if a != pi else 0
        x, y = x-k*cos(a), y-k*sin(a)
        w = m.wall((x-1.5*t[0], y-1.5*t[1]), (x+1.5*t[0], y+1.5*t[1]))
        back = (x-2.4*cos(a), y-2.4*sin(a))
        gabled_bay(m, w, 1.5, E(31.15), E(34.3), E(36.5), 2.55, 40+i, back)
        pane(w, 1.5, E(28.1), 1.5, 1.75, 60+i, out=.12)
        pane(w, 1.5, E(24.75), 1.75, 1.75, 80+i, True, .12)
        if m.detail and i < 7:
            g = pi*(i+1)/7
            if i < 6:   # projecting water spouts, simplified to plain blocks
                m.beam((CX+7*cos(g), AV+7*sin(g), E(31.2)), (CX+8.3*cos(g), AV+8.3*sin(g), E(31.45)), .17, TERRA, 4, .11)
    for z, h, o, c in [(27.2, .35, .28, TERRA), (30.5, .4, .14, TRIM), (33.55, .3, .3, COPPER)]:
        band(m, body, E(z), h, o, c)
    # East cross gable above the Lea wing.
    gv, half, front = 17.2, 3.75, 8.45
    ez, top = E(34), E(41.35)
    m.prism(rect(4, front, gv-half, gv+half), E(24), ez, brick(BRICK), cap=False)
    m.tri((front, gv-half, ez), (front, gv+half, ez), (front, gv, top), brick(BRICK))
    for side in (-1, 1):
        a, b = (front, gv+side*half, ez), (front, gv, top)
        c, d = (CX, gv, top), (CX, gv+side*half, ez)
        m.quad(*((a, b, c, d) if side > 0 else (d, c, b, a)), tile)
        m.beam((front, gv+side*(half+.15), ez), (front, gv, top+.12), .22, TERRA, 4)
    finial(m, front-.1, gv, E(41.4), 1.5, TERRA)
    w = m.wall((front, gv-half), (front, gv+half))
    pane(w, 3.75, E(30), 2.2, 2.9, 3)
    for j, s in enumerate((1.2, 6.3)):
        pane(w, s, E(31.1), 1.15, 1.6, 101+j)
    if m.detail:
        w.arch(3.75, E(35.2), 1.8, 2.1, TRIM, .08, 8)
    w = m.wall((east, south), (east, gv-half))
    for i in range(4):
        pane(w, 1.7+i*2.75, E(31.05), 1.4, 2.3, 110+i, True, .1)
        pane(w, 1.7+i*2.75, E(27.6), 1.3, 1.5, 120+i, out=.1)


def ring_room(m):
    """Low rusticated reading room wrapped around the apse."""
    n = 22 if m.detail else 14
    outer = arc(CX+.1, BV, BR, 0, 180, n)+[(CX+.1-BR, 14.2)]
    inner = arc(CX, AV, AR-.05, 0, 180, n)+[(CX-AR+.05, 14.2)]
    foot = arc(CX+.1, BV, BR+.45, 0, 180, n)+[(CX-.35-BR, 14.2)]
    eave = E(22.2)
    for i in range(len(outer)-1):
        a, b, c, d = outer[i], outer[i+1], inner[i+1], inner[i]
        f, g = foot[i], foot[i+1]
        m.quad((*f, FOOT), (*g, FOOT), (*b, eave), (*a, eave), ashlar(STONE))
        m.quad((*a, eave), (*b, eave), (*c, E(24.15)), (*d, E(24.15)), shingle(TILE))
        m.beam((*a, eave+.08), (*b, eave+.08), .28, COPPER, 5 if m.detail else 3)
    for i, deg in enumerate((13, 38, 63, 88, 113, 138, 163)):
        a = pi*deg/180
        t, o = (-sin(a), cos(a)), (cos(a), sin(a))
        ring = []
        for r, s in ((11.2, -1.35), (11.2, 1.35), (8.6, 1.35), (8.6, -1.35)):
            ring.append((CX+r*o[0]+s*t[0], BV+.15+r*o[1]+s*t[1], E(22.55+(11.7-r)/5*1.95)+.12))
        m.quad(*ring, window("667f8a") if i in (2, 5) else glass("5d717c"))
        if m.detail:
            for k in (.33, .67):
                p = [tuple(u+(v-u)*k for u, v in zip(ring[j], ring[l])) for j, l in ((0, 1), (3, 2))]
                m.beam(*p, .05, COPPER, 3)
    for i in range(1, 12):
        a = pi*(i+.5)/12
        p, t = (CX+.1+(BR+.13)*cos(a), BV+(BR+.13)*sin(a)), (-sin(a), cos(a))
        w = m.wall((p[0]-t[0], p[1]-t[1]), (p[0]+t[0], p[1]+t[1]))
        for s in (.45, 1.55):
            w.panel(s, E(20.0), .62, .95, window("8a7a66") if pick(i*3+int(s), 3) else glass(DARK), .1)


# --------------------------------------------------------- crossing and tower

def crossing(m):
    a, b, c, d = -13.4, 7.85, -11.55, 1.7
    eave = E(33.2)
    m.prism(rect(a, b, c, d), FOOT, eave, brick(BRICK), cap=False)
    p, q, r, s = -6.7, CX, -5.4, 1.8
    deck, tile, o = E(41.8), shingle(TILE), .3
    z = eave-.1
    A, B, C, D = (a-o, c-o, z), (b+o, c-o, z), (b+o, d, z), (a-o, d, z)
    P, Q, R, S = (p, r, deck), (q, r, deck), (q, s, deck), (p, s, deck)
    m.quad(A, B, Q, P, tile)
    m.quad(B, C, R, Q, tile)
    m.quad(D, A, P, S, tile)
    mid = ((p+q)/2, (r+s)/2, E(42.35))
    for u, v in ((P, Q), (Q, R), (R, S), (S, P)):
        m.tri(u, v, mid, FLAT)
        m.beam(u, v, .22, COPPER, 4)
    for x, y in ((p, r), (q, r)):
        finial(m, x, y, deck, 1.6, "5e8177")
    band(m, rect(a, b, c, d), E(32.75), .4, .3, TERRA)
    # Louvre just below the west side of the deck.
    m.box(p-.75, -.6, E(40.0), 1.5, 2.6, 1.2, COPPER, bottom=False)
    # West dormer and the pair of gables above the stair bay.
    m.box(-10.2, -4.3, E(33.0), 4.3, 5.4, 4.9, brick(BRICK), top=LEAD, bottom=False)
    w = m.wall((-12.35, -1.6), (-12.35, -7.0))
    for i, s in enumerate((1.4, 4.0)):
        gabled_bay(m, w, s, E(33.4), E(36.4), E(38.7), 2.6, 130+i, (-10.6, -1.6-s))
    # South dormer over the glass stack.
    m.box(.5, -9.1, E(33.0), 5.2, 4.6, 4.9, brick(BRICK), top=LEAD, bottom=False)
    w = m.wall((-2.1, -11.4), (3.1, -11.4))
    for i, s in enumerate((1.35, 3.85)):
        gabled_bay(m, w, s, E(33.4), E(36.3), E(38.4), 2.5, 134+i, (-2.1+s, -9.6))
    w = m.wall((b, c), (b, d))
    pane(w, 2.6, E(29.7), 1.9, 2.4, 141, True, .1)
    for i in range(3):
        pane(w, 6.2+i*2.5, E(29.8), 1.1, 1.6, 142+i, out=.1)
    w = m.wall((a, -5.1), (a, c))
    for i in range(2):
        pane(w, 1.9+i*2.7, E(29.2), 1.5, 2.0, 150+i, out=.1)


def tower(m):
    a, b, c, d = -16.3, -4.8, 1.55, 13.0
    ring = rect(a, b, c, d)
    m.prism([(x+(.4 if x > -10 else -.4), y+(.4 if y > 7 else -.4)) for x, y in ring],
            FOOT, E(21.4), ashlar(STONE), cap=TERRA, roof=ring)
    m.prism(ring, E(21.4), E(44.6), brick(BRICK), cap=False)
    # Parapet has a real inner face around the low pyramid roof.
    inner = rect(a+.55, b-.55, c+.55, d-.55)
    for (p, q), (r, s) in zip(zip(ring, ring[1:]+ring[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*p, E(44.6)), (*q, E(44.6)), (*s, E(44.6)), (*r, E(44.6)), TERRA)
        m.quad((*s, E(43.7)), (*r, E(43.7)), (*r, E(44.6)), (*s, E(44.6)), BRICK)
        m.tri((*r, E(43.75)), (*s, E(43.75)), (-10.6, 7.3, E(44.85)), FLAT)
    for z, h, o, col in [(21.4, .3, .12, TERRA), (29.2, .35, .16, TRIM), (32.0, .4, .16, TERRA),
                         (39.35, .3, .16, TRIM), (42.9, .35, .22, TERRA), (43.25, .4, .48, TRIM)]:
        if m.detail or z > 42:
            band(m, ring, E(z), h, o, col)
    corners = [(p, q) for p, q in zip(ring, ring[1:]+ring[:1])]
    for p, q in corners:
        crenels(m, p, q, E(44.6), 11, E(45.95))
    # Free-standing chimney stack on the north face.
    m.prism(rect(-11.7, -8.95, 11.2, 14.0), FOOT, E(48.6), brick(BRICK), cap=False)
    stack = rect(-11.7, -8.95, 11.2, 14.0)
    m.prism([(x+(.12 if x > -10 else -.12), y+(.12 if y > 12 else -.12)) for x, y in stack],
            E(49.4), E(50.45), TERRA, cap="3a302d")
    m.prism([(x+(-.18 if x > -10 else .18), y+(-.18 if y > 12 else .18)) for x, y in stack],
            E(48.6), E(49.4), brick(BRICK), cap=False)
    band(m, stack, E(48.3), .35, .22, TRIM)
    if m.detail:
        band(m, stack, E(46.6), .3, .15, TRIM)
    # One lidar return marks the pole's tip at 59.2 m.
    m.beam((-10.9, 7.5, E(44.7)), (-10.9, 7.5, E(59.15)), .13, "d8d6ce", 5, .06)
    # College Green face.
    w = m.wall((a, d), (a, c))
    mid = w.length/2
    for face in m.walls(ring):
        for i in range(5):
            s = face.length/2+(i-2)*1.55
            face.panel(s, E(40.45), 1.1, 1.35, window("8a7a66") if pick(i+int(face.a[0]), 2) else glass(DARK), .07)
            if m.detail:
                face.arch(s, E(40.35), 1.45, 2.3, TERRA, .035, 8)
                face.box(s-.78, E(40.1), .26, .3, 1.75, TRIM, .12)
        if m.detail:
            face.box(face.length/2+3.1, E(40.1), .26, .3, 1.75, TRIM, .12)
    if m.detail:
        w.panel(mid, E(32.45), 8.3, 6.85, TERRA, .04)
        w.arch(mid, E(30.4), 7.2, 8.45, TRIM, .08, 18)
        for i in range(15):   # fan of rock-faced voussoirs
            t = pi*(i+.5)/15
            p = lambda r: w.pt(mid+r*cos(t), E(35.25)+r*sin(t), .11)
            m.beam(p(3.65), p(min(4.15/max(abs(cos(t)), .01), 4.0/sin(t))), .045, STONE, 3)
    w.arch(mid, E(30.65), 6.3, 7.75, "76382e", .12, 16 if m.detail else 8)
    for k in (-1, 1):
        s = mid+k*1.5
        w.arch(s, E(30.8), 2.55, 5.5, warm("7c8f98") if k > 0 else glass("536772"), .17, 12 if m.detail else 6)
        if m.detail:
            for z in (32.0, 33.3, 34.6):
                w.panel(s, E(z), 2.5, .08, "8a4639", .21)
            w.panel(s, E(30.8), .08, 4.3, "8a4639", .21)
    centre = w.pt(mid, E(36.7), .19)
    ring_n = 12 if m.detail else 8
    pt = lambda t: w.pt(mid+1.05*cos(t), E(36.7)+1.05*sin(t), .19)
    for i in range(ring_n):
        m.tri(centre, pt(2*pi*i/ring_n), pt(2*pi*(i+1)/ring_n), glass("5d7580"))
        if m.detail:
            m.beam(pt(2*pi*i/ring_n), pt(2*pi*(i+1)/ring_n), .1, TERRA, 4)
            if i % 2 == 0:
                m.beam(centre, pt(2*pi*i/ring_n), .06, TERRA, 3)
    if m.detail:
        w.box(mid, E(30.25), 7.4, .5, .4, TRIM, .15)
        m.beam(w.pt(mid, E(30.6), .28), w.pt(mid, E(35), .28), .17, TERRA, 6)
    pane(w, 3.4, E(25.6), 2.2, 2.8, 161, True)
    pane(w, 8.3, E(22.4), 2.3, 2.9, 162, True)
    for i in range(3):
        w.panel(6.9+i*1.35, E(19.6), .95, 1.2, glass(DARK), .32)
    w = m.wall((b, d), (a, d))
    for i, z in enumerate((25.6, 30.6, 35.2)):
        pane(w, 9.6, E(z), 1.8, 2.5, 165+i, True)
    # Link between tower and reading-room ring.
    m.prism(rect(-10.9, -6.2, 12.9, 15.7), FOOT, E(31.05), brick(BRICK), cap=shingle(TILE))
    w = m.wall((-10.9, 15.7), (-10.9, 14.1))
    pane(w, .8, E(27.6), .8, 1.7, 171)


def stair_bay(m):
    ring = rect(-16.25, -13.3, -5.1, 1.6)
    m.prism(ring, FOOT, E(33.4), brick(BRICK), cap=FLAT)
    band(m, ring, E(32.5), .4, .3, TERRA)
    crenels(m, (-16.25, 1.2), (-16.25, -5.1), E(33.4), 7, E(34.6), .5)
    crenels(m, (-16.25, -5.1), (-13.3, -5.1), E(33.4), 3, E(34.6), .5)
    w = m.wall((-16.25, 1.1), (-16.25, -5.1))
    for i in range(3):
        pane(w, 1.0+i*2.05, E(29.6), 1.15, 1.7, 180+i)


# ---------------------------------------------------------------- entry porch

def arch_wall(m, a, b, z0, spring, radius, eave, peak, thick=1.0):
    """Gabled wall with a true round opening."""
    w = m.wall(a, b)
    mid, n = w.length/2, 14 if m.detail else 8
    stone, red = ashlar("8b5b4b"), TERRA
    for lo, hi in ((0, mid-radius), (mid+radius, w.length)):
        for out in (0, -thick):
            q = [w.pt(lo, z0, out), w.pt(hi, z0, out), w.pt(hi, spring, out), w.pt(lo, spring, out)]
            m.quad(*(q if out == 0 else q[::-1]), stone)
    roof = lambda s: peak-(peak-eave)*abs(s-mid)/mid
    pts = [(0, spring), (mid-radius, spring)]
    pts += [(mid-radius*cos(pi*i/n), spring+radius*sin(pi*i/n)) for i in range(1, n)]
    pts += [(mid+radius, spring), (w.length, spring)]
    for (s, z), (t, y) in zip(pts, pts[1:]):
        m.quad(w.pt(s, z), w.pt(t, y), w.pt(t, roof(t)), w.pt(s, roof(s)), red)
        if 0 < s and t < w.length:
            m.quad(w.pt(s, z, -thick), w.pt(t, y, -thick), w.pt(t, y), w.pt(s, z), TRIM)
    for s, sign in ((mid-radius, 1), (mid+radius, -1)):
        q = [w.pt(s, z0), w.pt(s, z0, -thick), w.pt(s, spring, -thick), w.pt(s, spring)]
        m.quad(*(q if sign > 0 else q[::-1]), stone)
    top = w.pt(mid, peak, .05)
    for s in (0, w.length):
        m.beam(w.pt(s, eave, .05), top, .24, TRIM, 4)
    finial(m, *w.xy(mid, -.1), peak, 1.45, TERRA)
    if m.detail:
        for i in range(n):
            p = lambda j: w.pt(mid-(radius+.12)*cos(pi*j/n), spring+(radius+.12)*sin(pi*j/n), .06)
            m.beam(p(i), p(i+1), .13, TRIM, 4)
        w.box(mid, spring+radius+.55, w.length*.72, .25, .22, TRIM, .08)
        # Blank tympanum: the carved emblem is deliberately omitted.
        w.arch(mid, spring+radius+.85, 2.5, 1.55, "a65340", .07, 10)
        for s in ((mid-radius)/2, w.length-(mid-radius)/2):
            w.box(s, spring-.35, mid-radius+.25, .5, .35, TRIM, 0)


def porch(m):
    a, b, c, d = -25.1, -17.0, -5.25, 2.85
    floor, spring, eave, peak = E(18.75), E(21.5), E(25.7), E(28.1)
    m.prism(rect(a, b+.7, c, d), FOOT, floor, ashlar(STONE), cap="a99a8b")
    for p, q in (((a, d), (a, c)), ((b, d), (a, d)), ((a, c), (b, c))):
        arch_wall(m, p, q, floor, spring, 2.65, eave, peak)
    x, y = (a+b)/2, (c+d)/2
    tile, mid = shingle(TILE), (x, y, peak)
    # Cross-gabled roof, four valleys meeting at the centre.
    ring = [(a, c), (b+.75, c), (b+.75, d), (a, d)]
    ends = [(x, c), (b+.75, y), (x, d), (a, y)]
    for i, (p, e) in enumerate(zip(ring, ends)):
        q = ring[(i+1) % 4]
        m.tri((*p, eave), (*e, peak), mid, tile)
        m.tri((*e, peak), (*q, eave), mid, tile)
    m.beam((a, y, peak), (b+.7, y, peak), .16, COPPER, 4)
    m.beam((x, c, peak), (x, d, peak), .16, COPPER, 4)
    m.quad((a+1, d-1, E(24.6)), (b+.6, d-1, E(24.6)), (b+.6, c+1, E(24.6)), (a+1, c+1, E(24.6)), "dcc79b")
    # Doors and leaded fan window on the inner wall.
    door = m.wall((b+.5, d), (b+.5, c))
    m.quad(door.pt(0, floor), door.pt(door.length, floor), door.pt(door.length, eave), door.pt(0, eave), BRICK)
    door.arch(4.05, floor+.02, 4.7, 5.0, "4b332c", .05, 12 if m.detail else 6)
    door.arch(4.05, E(21.8), 4.2, 2.1, warm("c9a66b"), .1, 12 if m.detail else 6)
    if m.detail:
        for i in range(4):
            door.panel(2.7+i*.9, floor+.25, .62, 1.9, glass("3d474b"), .1)
        m.beam((x, y, E(24.6)), (x, y, E(23.3)), .04, "3b3936", 3)
        m.column(x, y, E(22.5), .22, .8, warm("ffd9a0"), 6, .34)
    m.light(x, y, E(22.9), 7, "ffc27c")
    # Broad west and north stairs between low stone cheeks.
    n = 9 if m.detail else 4
    for i in range(n):
        k, z = i/n, floor-(i+1)*(floor-E(16.95))/(n+1)
        run = 3.3*(i+1)/n
        old = 3.3*i/n
        m.box(a-(run+old)/2, y, FOOT, run-old, 6.3, z-FOOT, "a78a7c", bottom=False)
        run, old = run*1.09, old*1.09
        m.box(x, d+(run+old)/2, FOOT, 6.1, run-old, z-FOOT, "a78a7c", bottom=False)
    for px, py in ((a-3.7, y-3.35), (a-3.7, y+3.35), (x-3.2, d+3.7), (x+3.2, d+3.7)):
        m.box(px, py, FOOT, 1.0, 1.0, E(18.2)-FOOT, TERRA, bottom=False)
        m.box(px, py, E(18.2), 1.3, 1.3, .25, TRIM)
    for p, q in (((a, y-3.1), (a-3.5, y-3.1)), ((a, y+3.1), (a-3.5, y+3.1)),
                 ((x-3, d), (x-3, d+3.4)), ((x+3, d), (x+3, d+3.4))):
        m.beam((*p, floor+.35), (*q, E(17.7)), .32, STONE, 4)


# ------------------------------------------------- later wings and glass stack

def lea_wing(m):
    a, b, c, d = 7.7, 19.85, -10.25, 21.6
    m.prism(rect(a, b+.18, c-.18, d+.18), FOOT, E(15.7), ashlar(STONE))
    m.prism(rect(a, b, c, d), E(15.7), E(24.75), brick(BRICK), cap=False)
    m.quad((a, 3.9, E(24.0)), (b, 3.9, E(24.0)), (b, d, E(24.0)), (a, d, E(24.0)), FLAT)
    m.quad((a, c, E(24.6)), (b, c, E(24.6)), (b, 3.9, E(24.6)), (a, 3.9, E(24.6)), FLAT)
    m.quad((b, 3.9, E(24)), (a, 3.9, E(24)), (a, 3.9, E(24.6)), (b, 3.9, E(24.6)), BRICK)
    for x, y, w, h in ((b-.16, (c+d)/2, .5, d-c+.3), ((a+b)/2, d-.12, b-a, .5), ((a+b)/2, c+.12, b-a, .5)):
        m.box(x, y, E(23.95), w, h, .85, TERRA)
    for x, y, w, h, top in ((9.9, 12.2, 2.2, 1.7, 25.9), (13.8, 9.6, 4.1, 1.8, 26.3),
                            (13.6, 5.7, 4.0, 1.8, 26.3), (14.2, -1.4, 1.7, 5.2, 25.3), (15.2, 1.6, 2, 2, 25.4)):
        z = 24.0 if y > 3.9 else 24.6
        m.box(x, y, E(z), w, h, top-z, metal("c4c8c5"), bottom=False)
    if m.detail:
        for x, y in ((14.9, 9.6), (13.6, 9.6), (12.9, 5.7), (14.2, 5.7)):
            m.column(x, y, E(26.31), .55, .06, "4c5151", 10)
    w = m.wall((b, c), (b, d))
    if m.detail:
        for z, h, o in ((19.0, .75, .05), (22.9, .3, .08)):
            w.box(w.length/2, E(z), w.length, .16, h, TERRA, o)
    for i, s in enumerate((2.3, 6.9, 11.0, 15.3, 18.6, 23.0, 26.0, 29.2)):
        pane(w, s, E(16.1), 1.45, 2.5, 200+i, out=.17)
        if i != 1 and i != 0:
            pane(w, s, E(20.0), 1.65, 2.7, 210+i, out=.17)
    # Projecting reading-room bay, without the inscriptions on either side.
    y = c+7.6
    bay = [(b, y-2.4), (b+1.05, y-2.4), (b+2.0, y-1.35), (b+2.0, y+1.35), (b+1.05, y+2.4), (b, y+2.4)]
    low = [(b+(p-b)*.45, y+(q-y)*.8) for p, q in bay]
    m.prism(low, E(18.35), E(19.2), TERRA, cap=False, roof=bay, bottom=True)
    m.prism(bay, E(19.2), E(23.3), brick(BRICK), cap=False)
    m.prism(bay, E(23.3), E(24.25), shingle(TILE), roof=[(b+(p-b)*.2, y+(q-y)*.8) for p, q in bay])
    for i in (1, 2, 3):
        f = m.wall(bay[i], bay[i+1])
        pane(f, f.length/2, E(20.0), f.length*.6, 2.6, 226+i)
    f = m.wall((b, d), (a+5.4, d))
    for i in range(2):
        pane(f, 2+i*3, E(20.0), 1.4, 2.6, 232+i)
        pane(f, 2+i*3, E(17.0), 1.3, 1.6, 235+i)


def book_stack(m):
    """Stepped glazed roof over the iron stack, plus the lower gallery at west."""
    s, n = -24.4, -11.5
    prof = [(-13.9, 26.45), (-6.35, 28.35), (-6.35, 30.15), (.5, 32.7), (6.95, 30.25),
            (6.95, 28.3), (14.4, 25.8), (16.1, 22.15)]
    m.prism(rect(-13.9, 16.1, s, n), FOOT, E(22.15), brick("8f5446"), cap=False)
    sheet, iron = glass("8d9fa3"), "7e9a92"
    for (x, z), (u, y) in zip(prof, prof[1:]):
        m.quad((x, s, E(z)), (u, s, E(y)), (u, n, E(y)), (x, n, E(z)), sheet)
    # End walls close the section below the stepped sheets.
    for (x, z), (u, y) in zip(prof, prof[1:]):
        if u > x:
            m.quad((u, n, E(22.1)), (x, n, E(22.1)), (x, n, E(z)), (u, n, E(y)), BRICK)
    m.quad((-13.9, n, E(22.1)), (-13.9, s, E(22.1)), (-13.9, s, E(26.45)), (-13.9, n, E(26.45)), BRICK)
    m.beam((.5, s, E(32.75)), (.5, n, E(32.75)), .16, COPPER, 4)
    for v in (-15.8, -20.0):
        for p, q in zip(prof, prof[1:]):
            if p[0] != q[0]:
                m.beam((p[0], v, E(p[1])+.05), (q[0], v, E(q[1])+.05), .12, COPPER, 3)
    if m.detail:
        for p, q in zip(prof, prof[1:]):
            count = max(1, round(abs(q[0]-p[0])/1.25))
            for i in range(count):
                x, z = p[0]+(q[0]-p[0])*i/count, p[1]+(q[1]-p[1])*i/count
                m.beam((x, s, E(z)+.03), (x, n, E(z)+.03), .045, iron, 3)
    w = m.wall((16.1, s), (16.1, n))
    for i in range(5):
        pane(w, 1.5+i*2.45, E(18.6), 1.3, 2.3, 240+i)
        pane(w, 1.5+i*2.45, E(15.3), 1.3, 2.0, 250+i)
    # 1931 Collegiate Gothic gallery facing College Green.
    ring = rect(-21.3, -13.8, -23.9, -5.35)
    m.prism(ring, FOOT, E(26.0), brick("946053"), cap=FLAT)
    m.prism(rect(-21.45, -13.8, -24.05, -5.35), FOOT, E(18.1), PALE)
    band(m, ring, E(25.4), .55, .14, PALE)
    w = m.wall((-21.3, -5.35), (-21.3, -23.9))
    for i in range(5):
        x = 2.1+i*3.6
        pale_window(w, x, E(19.1), 2.1, 3.6, 260+i)
        w.panel(x, E(23.9), 1.0, .95, glass(DARK), .07)
        if m.detail:
            w.box(x+1.8, FOOT, .5, .7, E(24.6)-FOOT, PALE, .1)


def pale_window(w, s, z, width, h, key):
    if w.model.detail:
        w.panel(s, z-.2, width+.5, h+.4, PALE, .05)
    w.panel(s, z, width, h, window("8a7a66") if pick(key, 5) else glass("596a70"), .08)
    if w.model.detail:
        for k in (-1, 1):
            w.panel(s+k*width/6, z, .1, h, PALE, .11)
        w.panel(s, z+h*.62, width, .1, PALE, .11)


def duhring(m):
    a, b, c, d = -16.25, 16.4, -34.65, -24.3
    ring = rect(a, b, c, d)
    m.prism(rect(a-.15, b+.15, c-.15, d), FOOT, E(17.4), ashlar("7f5a4e"))
    m.prism(ring, E(17.4), E(32.9), brick("964a3b"), cap=False)
    m.cap(ring, E(32.35), FLAT)
    band_paint = TERRA
    for p, q, n in ((ring[0], ring[1], 27), (ring[1], ring[2], 9), (ring[2], ring[3], 27), (ring[3], ring[0], 9)):
        w = m.wall(p, q)
        w.box(w.length/2, E(32.3), w.length, .4, .6, band_paint, -.1)
        for i in range(n):
            if m.detail or i % 2 == 0:
                w.box(w.length*(i+.5)/n, E(32.9), w.length/n*.55, .45, .45, TERRA, -.18)
        if m.detail:
            for z in (21.3, 25.2, 29.1):
                w.box(w.length/2, E(z), w.length, .14, .28, TERRA, .03)
    # Small gable on each short end.
    for x, y0, y1 in ((a-.05, -27.6, -31.3), (b+.05, -31.3, -27.6)):
        w = m.wall((x, y0), (x, y1))
        p = [w.pt(0, E(32.8)), w.pt(w.length, E(32.8)), w.pt(w.length/2, E(34.4))]
        q = [w.pt(0, E(32.8), -.4), w.pt(w.length, E(32.8), -.4), w.pt(w.length/2, E(34.4), -.4)]
        m.tri(*p, TERRA)
        m.tri(*q[::-1], TERRA)
        m.quad(p[1], q[1], q[2], p[2], TRIM)
        m.quad(p[2], q[2], q[0], p[0], TRIM)
    for wi, (p, q, n) in enumerate(((ring[0], ring[1], 9), (ring[1], ring[2], 3), (ring[3], ring[0], 3))):
        w = m.wall(p, q)
        for f, z in enumerate((18.2, 22.1, 26.0, 29.7)):
            for i in range(n):
                pane(w, w.length*(i+.5)/n, E(z), 1.9, 2.3, 300+wi*50+f*11+i, out=.09)
    # Long north-light over the top floor.
    s, n, r, lo, hi = -32.3, -29.2, -30.75, E(32.45), E(34.0)
    m.quad((-12.6, s, lo), (12.6, s, lo), (12.6, r, hi), (-12.6, r, hi), metal("d5dbda"))
    m.quad((12.6, n, lo), (-12.6, n, lo), (-12.6, r, hi), (12.6, r, hi), glass("8fa4aa"))
    m.tri((12.6, s, lo), (12.6, n, lo), (12.6, r, hi), LEAD)
    m.tri((-12.6, n, lo), (-12.6, s, lo), (-12.6, r, hi), LEAD)
    for x, y, w, h in ((-1.2, -26.4, 1.2, 1.2), (2.4, -27.7, 1, 1), (4.6, -25.6, 1.2, .9)):
        m.box(x, y, E(32.35), w, h, .8, metal("bfc5c3"), bottom=False)


def build(m):
    nave(m)
    ring_room(m)
    crossing(m)
    tower(m)
    stair_bay(m)
    porch(m)
    lea_wing(m)
    book_stack(m)
    duhring(m)
