"""Spectrum Center, Charlotte. Original geometry from USGS lidar.

+X points along the long roof vault, 44 degrees north of east, away from
Trade Street. +Y points towards Fifth Street. Z is above the survey ground
at the placement point, 219.15 m.
"""
from math import atan2, cos, hypot, radians, sin, sqrt
from art import (brick, curtain, display, edges, glass, lit, metal,
                 warm)

PLACE = dict(name="Spectrum Center", at=[-80.83930029590124, 35.22512618899273],
             angle=44, group="stadium", order=30, detail=70,
             view=[-12, 8, 15, 17.6, 58, 71], anchor=[0, 5, 45], replace=[])

# Least-squares circle through the edges of the two lower roofs.
CX, CY, R = -1.9, 5.4, 71.8
NORTH, SOUTH = 39.2, -29.0          # long edges of the raised vault
VAULT, ROOF, SEAM = "dfe2e2", "d0d5d7", "bcc3c6"
EDGE, SOFFIT = metal("dfe3e4"), "c9d0d4"
LOUVRE, RIB = metal("343d48"), "78838c"
RED, STONE = brick("a3543f"), "cdbfa6"
GREYS = [metal(c) for c in ("8f969d", "7f878f", "a1a7ac", "888f97")]
TEAL, PANE = "7fb0ab", glass("2f4d59")
ROOM = warm("5d6d68")          # occupied rooms, quiet by day
FRAME = metal("c3cbce")


def vault_z(u): return 43.6 - .00157*(u+2.77)**2
def dome_z(u, v): return 37.4 - .00049*((u-CX)**2+(v-CY)**2)
def trade(v): return -72.8 + 3.2*((v-5.1)/34.1)**2
def fifth(v): return 69.5 - 4*((v-5.1)/34.1)**2


def ring(deg, r):
    a = radians(deg)
    return CX+r*cos(a), CY+r*sin(a)


def inward(p, d):
    x, y = p[0]-CX, p[1]-CY
    k = 1-d/hypot(x, y)
    return CX+x*k, CY+y*k


def strip(m, path, z0, z1, tint):
    """Upright faces along an open path, outside on the right."""
    for a, b in zip(path, path[1:]):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def front(s, out=0):
    v = 37.4 - 64.6*s
    return trade(v)+2.1-out, v


def back(s, out=0):
    v = -27.2 + 64.6*s
    return fifth(v)-1.5+out, v


def patch(m, f, s0, s1, z0, z1, tint, out=0, step=.125):
    if not m.detail:
        step = .25
    n = max(1, round((s1-s0)/step))
    strip(m, [f(s0+(s1-s0)*i/n, out) for i in range(n+1)], z0, z1, tint)


def recess(m, f, s0, s1, z0, z1, depth, back_tint, trim):
    patch(m, f, s0, s1, z0, z1, back_tint, -depth)
    n = 3 if m.detail else 1
    for i in range(n):
        a, b = s0+(s1-s0)*i/n, s0+(s1-s0)*(i+1)/n
        p, q, r, s = f(a), f(b), f(b, -depth), f(a, -depth)
        m.quad((*p, z0), (*q, z0), (*r, z0), (*s, z0), trim)
        m.quad((*s, z1), (*r, z1), (*q, z1), (*p, z1), trim)
    strip(m, [f(s0), f(s0, -depth)], z0, z1, trim)
    strip(m, [f(s1, -depth), f(s1)], z0, z1, trim)


def roofs(m):
    n = 28 if m.detail else 14
    us = [i/n for i in range(n+1)]
    # Raised vault. Its short ends bow gently outwards.
    vs = [SOUTH+(NORTH-SOUTH)*j/6 for j in range(7)]
    def top(t, v, drop=0):
        u = trade(v)+(fifth(v)-trade(v))*t
        return u, v, vault_z(u)-drop
    for a, b in zip(us, us[1:]):
        for c, d in zip(vs, vs[1:]):
            m.quad(top(a, c), top(b, c), top(b, d), top(a, d), VAULT)
        m.quad(top(a, SOUTH, 1.5), top(b, SOUTH, 1.5), top(b, SOUTH), top(a, SOUTH), EDGE)
        m.quad(top(b, NORTH, 1.5), top(a, NORTH, 1.5), top(a, NORTH), top(b, NORTH), EDGE)
        for y, k in ((SOUTH, 1.3), (NORTH, -1.3)):
            p, q = top(a, y, 1.5), top(b, y, 1.5)
            r, s = (q[0], y+k, q[2]), (p[0], y+k, p[2])
            m.quad(*((s, r, q, p) if k > 0 else (p, q, r, s)), SOFFIT)
    for c, d in zip(vs, vs[1:]):
        m.quad(top(0, d, 1.5), top(0, c, 1.5), top(0, c), top(0, d), EDGE)
        m.quad(top(1, c, 1.5), top(1, d, 1.5), top(1, d), top(1, c), EDGE)
        for t, k in ((0, 2.6), (1, -2.6)):
            p, q = top(t, c, 1.5), top(t, d, 1.5)
            r, s = (q[0]+k, q[1], q[2]), (p[0]+k, p[1], p[2])
            m.quad(*((p, q, r, s) if k > 0 else (s, r, q, p)), SOFFIT)
    if m.detail:                                # membrane seams across the vault
        for i in range(1, 14):
            u = -67+9.4*i
            m.wire((u, SOUTH+.3, vault_z(u)+.06), (u, NORTH-.3, vault_z(u)+.06), .07, SEAM)
    # Dark ribbed wall between the vault and the lower roofs.
    for y, sgn in ((SOUTH+1.3, 1), (NORTH-1.3, -1)):
        path = [-66+130*t for t in us]
        for a, b in zip(path, path[1:]):
            a, b = (a, b) if sgn > 0 else (b, a)
            m.quad((a, y, 32), (b, y, 32), (b, y, vault_z(b)-1.5), (a, y, vault_z(a)-1.5), LOUVRE)
        if m.detail:
            for i in range(1, 22):
                u = -66+130*i/22
                low = max(33, dome_z(u, y))
                m.box(u, y-.25*sgn, low, .5, .5, vault_z(u)-1.5-low, RIB, top=False, bottom=False)
    # Shallow domed roofs either side.
    for line, sgn in ((NORTH-1.3, 1), (SOUTH+1.3, -1)):
        half = sqrt(R*R-(line-CY)**2)
        lim = atan2(abs(line-CY), half)
        rim = []
        for i in range(n+1):
            a = lim+(3.141592654-2*lim)*i/n
            rim.append((CX+R*cos(a)*sgn, CY+R*sin(a)*sgn))
        rows = 4 if m.detail else 3
        def pt(p, k):
            v = line+(p[1]-line)*k/rows
            return p[0], v, dome_z(p[0], v)
        for p, q in zip(rim, rim[1:]):
            for k in range(rows):
                m.quad(pt(p, k+1), pt(q, k+1), pt(q, k), pt(p, k), ROOF)
            z = dome_z(*p)
            strip(m, [p, q], z-1.5, z, EDGE)
            a, b = inward(p, 2.9), inward(q, 2.9)
            m.quad((*a, z-1.5), (*b, z-1.5), (*q, z-1.5), (*p, z-1.5), SOFFIT)
            strip(m, [a, b], 30, z-1.5, LOUVRE)
    # Paired exhaust stacks near the Trade Street edge.
    for y in (-17, -14.5, 14.5, 17):
        m.column(-66.5, y, vault_z(-66.5)-.1, .55, 1.6, metal("8d9699"), 8 if m.detail else 5)


def facet(m, a0, a1, z0, z1, seed, floors=5):
    """A metal panel wall behind one tapering strip of teal glass."""
    w = m.wall(ring(a0, 70.7), ring(a1, 69.7))
    L, wide, slim = w.length, min(3.5, w_share(a0, a1)), 1.5
    def x(z): return wide+(slim-wide)*(z-z0)/(z1-z0)
    def face(a, b, c, d, low, high, tint, out=0):
        m.quad(w.pt(a, low, out), w.pt(b, low, out), w.pt(c, high, out), w.pt(d, high, out), tint)
    h = (z1-z0)/floors
    for i in range(floors):
        low, high = z0+i*h, z0+(i+1)*h
        glow = (seed*3+i*5) % 7 < 3
        face(0, x(low), x(high-1), 0, low, high-1, ROOM if glow else PANE, -.2)
        face(0, x(high-1), x(high), 0, high-1, high, TEAL, -.12)
    # Projecting side of the panel, and the white cap over the glass.
    prev = ring(a0, 69.0)
    strip(m, [prev, w.xy(0, 0)], z0, z1, FRAME)
    w.box(slim/2+.2, z1-.1, slim+.8, 1.7, 1.2, EDGE, -.3)
    if not m.detail:
        face(x(z0), L, L, x(z1), z0, z1, GREYS[0])
        return
    rows = max(4, round((z1-z0)/1.55))
    cols = max(2, round((L-wide)/3.8))
    for j in range(rows):
        lo, hi = z0+(z1-z0)*j/rows, z0+(z1-z0)*(j+1)/rows
        cuts = [slim+(L-slim)*k/cols for k in range(1, cols)]
        cuts = [c for c in cuts if c > wide+.4]
        left = [(x(lo), x(hi))]+[(c, c) for c in cuts]
        right = [(c, c) for c in cuts]+[(L, L)]
        for k, ((a, d), (b, c)) in enumerate(zip(left, right)):
            face(a, b, c, d, lo, hi, GREYS[(j*7+k*5+seed*3+j*k) % 11 % 4])
    m.beam(w.pt(x(z0), z0, .04), w.pt(x(z1), z1, .04), .13, FRAME, 4)
    m.beam(w.pt(0, z0, .04), w.pt(0, z1, .04), .13, FRAME, 4)


def w_share(a0, a1): return radians(a1-a0)*70*.34


def bowl(m):
    west = [122.5, 131.5, 142, 152.4]
    for i, (a, b) in enumerate(zip(west, west[1:])):
        facet(m, a, b, 7.2, 32.2, i)
        # Shopfront under the panels, facing the plaza.
        w = m.wall(ring(a, 70.2), ring(b, 69.7))
        w.panel(w.length/2, -1, w.length, 7.2, PANE, 0)
        w.panel(w.length/2, 6.2, w.length, 1, TEAL, 0)
        if m.detail:
            for j in range(6):
                w.panel(w.length*(j+.5)/6, 1, .16, 5.2, FRAME, .06)
            if i < 2:
                w.panel(w.length*(.25+.33*i), 1, w.length/6-.3, 4.4, ROOM, .04)
    # One dark, blank screen on the middle panel, as in the reference views.
    w = m.wall(ring(142, 70.7), ring(152.4, 69.7))
    w.box(w.length*.6, 21.6, 6.6, .7, 5.2, LOUVRE, .45)
    w.panel(w.length*.6, 22.1, 5.9, 4.2, display("33424f"), .85)
    for i, (a, b) in enumerate(((208.5, 222), (222, 236.5))):
        facet(m, a, b, 10.4, 32.2, i+4, 4)
    # The walls continue above the lower rooms on the other sides.
    for start, end, n, z in ((28.5, 122.5, 8, 22.5), (236.5, 331.5, 8, 23.6)):
        for i in range(n):
            a = start+(end-start)*i/n
            facet(m, a, a+(end-start)/n, z, 32.2, i+7, 2)


def vault_ends(m):
    # Trade Street brick front, set above a glazed terrace.
    f, dark = front, LOUVRE
    recess(m, f, 0, 1, 10.4, 14, 2.1, PANE, STONE)
    for s0, s1, z0, z1 in ((0, .03, 14, 31.3), (.03, .22, 14, 22.3), (.03, .22, 27, 31.3),
                           (.22, .54, 14, 31.3), (.54, .7, 27, 31.3), (.7, .97, 14, 22.3),
                           (.7, .97, 27, 31.3), (.97, 1, 14, 31.3)):
        patch(m, f, s0, s1, z0, z1, RED)
    recess(m, f, .03, .22, 22.3, 27, 1.1, dark, STONE)
    recess(m, f, .7, .97, 22.3, 27, 1.1, dark, STONE)
    recess(m, f, .54, .7, 14, 27, 1.5, glass("4d8184"), STONE)
    patch(m, f, 0, 1, 31.3, 32, STONE, .15)
    patch(m, f, 0, 1, 32, 35.2, dark, -.6)
    g = back
    patch(m, g, 0, 1, 12, 31.3, RED)
    patch(m, g, 0, 1, 31.3, 32, STONE, .15)
    patch(m, g, 0, 1, 32, 35.2, dark, -.6)
    for s in (.12, .4, .68):
        patch(m, g, s, s+.2, 22.3, 27, dark, .08, .1)
    # Returns from the brick ends to the round walls.
    for a, b in ((( -60, 37.4), front(0)), (front(1), (-60, -27.2)),
                 ((60, -27.2), back(0)), (back(1), (60, 37.4))):
        strip(m, [a, b], 10.4, 31.6, RED)
        strip(m, [a, b], 31.6, 35.4, dark)
    m.cap([front(i/8) for i in range(9)]+[(-60, -27.2), (-60, 37.4)], 32, STONE)
    m.cap([back(i/8) for i in range(9)]+[(60, 37.4), (60, -27.2)], 32, STONE)
    if not m.detail:
        for z in (17.8, 29.2):
            patch(m, f, .22, .54, z, z+.45, STONE, .07)
        return
    for z in (16.1, 18.2, 20.3):
        for s0, s1 in ((0, .54), (.7, 1)):
            patch(m, f, s0, s1, z, z+.32, STONE, .07)
        patch(m, g, 0, 1, z, z+.32, STONE, .07)
    patch(m, f, 0, 1, 29.1, 29.4, STONE, .07)
    for s in (.05, .2, .35, .5, .65, .8, .95):
        m.column(*f(s, -.7), 10.4, .42, 3.6, "b9b3a6", 8, cap=False)
    for s in (0.01, .24, .5, .73, .99):        # pale dividers in the clerestory
        m.box(*f(s, -.2), 32, .9, .8, 3.2, EDGE, top=False)
    for i in range(1, 8):                      # teal bay mullions
        a = .54+.16*i/8
        m.box(*f(a, -1.38), 14, .12, .14, 13, FRAME, top=False, bottom=False)
    for z in (17.2, 20.4, 23.7):
        patch(m, f, .54, .7, z, z+.7, TEAL, -1.42)
    for a, z in ((.56, 14.2), (.6, 18), (.64, 21.2), (.58, 24.5)):
        patch(m, f, a, a+.036, z, z+2.3, ROOM, -1.44)
    for s0, s1 in ((.03, .22), (.7, .97)):
        for i in range(1, 7):
            patch(m, f, s0, s1, 22.3+.67*i, 22.45+.67*i, RIB, -1.02)
    for a in (.08, .27, .41, .58, .85):        # a few occupied terrace bays
        patch(m, f, a, a+.055, 10.9, 13.2, ROOM, -2.0)


def shops(m):
    """Low brick arcade on Trade Street with an open terrace on top."""
    plan = [(-52, 60.5), (-70.6, 60), (-70.6, -56.5), (-66.5, -56.5), (-65.5, -52),
            (-55.5, -52), (-44, -62), (-37.5, -58), (-45, -40), (-60, -24), (-60, 38)]
    m.prism(plan, -2, 10.6, RED, "bdb49f")
    face = m.wall(plan[1], plan[2])
    n = 18
    pitch = face.length/n
    for i in range(n):
        s = pitch*(i+.5)
        entry = i in (2, 8, 9, 14)
        glow = i in (2, 5, 9, 12, 16)
        face.panel(s, .3, pitch*.72, 4.2, ROOM if glow else PANE, .05)
        face.panel(s, 5.9, pitch*.72, 2.4, TEAL if i % 3 else PANE, .05)
        if m.detail:
            face.box(pitch*i, -1, .95, .5, 10.4, RED, .25, STONE)
            face.box(s, 4.7, pitch*.78, .8, .3, STONE, .4)
            face.panel(s, .3, .12, 4.2, FRAME, .09)
            if entry:
                face.box(s, 3.4, pitch*.85, 2.4, .25, FRAME, 1.2)
        if i % 3 == 1:
            m.light(*face.pt(s, 3.6, 1.8), 7, "ffc98a")
    face.box(face.length/2, 10.2, face.length, .7, 1.0, STONE, 0)
    if m.detail:
        for a, b in ((plan[0], plan[1]), (plan[2], plan[3]), (plan[4], plan[5]), (plan[5], plan[6])):
            w = m.wall(a, b)
            w.box(w.length/2, 10.2, w.length, .6, 1, STONE, 0)
            if w.length > 8:
                w.row(max(2, round(w.length/5)), 1.6, 4, 2.8, PANE, 1)


# Outer edge of the Fifth Street roof, taken from the survey, clockwise reversed.
WING = [(73.8, 34.5), (71, 43.5), (65, 53.5), (58.5, 62.5), (52, 70), (46, 75.8), (38, 82.3),
        (30, 86.6), (22, 90.8), (14, 93.4), (4, 94.9), (-8, 95.2), (-19, 94.3), (-31, 92.6),
        (-41, 86.2)]


def wing(m):
    inner = [ring(a, 69) for a in range(116, 24, -7)]
    roof = WING+[(-34, 72.3)]+inner
    m.cap(roof, 23.9, ROOF)
    closed = WING+[(-34, 72.3)]
    strip(m, closed, 22.5, 23.9, EDGE)
    m.cap(roof[::-1], 22.5, "dfe5ea")
    # East: brick base, terrace glass and stone band. West: the tall lobby.
    east = [inward(p, 1.6) for p in WING[:10]]
    lobby = [inward(p, 3) for p in WING[9:14]]+[(-34.6, 82.6)]
    strip(m, east, -1, 11.4, RED)
    strip(m, east, 11.4, 12.1, STONE)
    strip(m, east, 12.1, 18, PANE)
    strip(m, east, 18, 22.5, GREYS[0])
    strip(m, [east[-1], lobby[0]], -1, 22.5, STONE)
    strip(m, lobby, -1, 7.4, RED)
    strip(m, lobby, 7.4, 8, STONE)
    pane = curtain("4f7c93")
    strip(m, lobby, 8, 22.5, pane)
    end = [lobby[-1], (-29.8, 71.4)]
    strip(m, end, -1, 22.5, pane)
    strip(m, [ring(28.5, 69), east[0]], -1, 22.5, RED)
    for i, (a, b) in enumerate(zip(east, east[1:])):
        w = m.wall(a, b)
        k = max(2, round(w.length/4.4))
        for j in range(k):
            s = w.length*(j+.5)/k
            on = (i*5+j*3) % 7 == 1
            if m.detail:
                w.panel(s, 5.6, w.length/k*.62, 3.2, PANE, .06)
                w.box(w.length*j/k, 12.1, .3, .4, 5.9, FRAME, .1, None)
            if on:
                w.panel(s, 12.6, w.length/k*.7, 4.4, ROOM, .08)
    # Two fine blue lines are part of the lobby's night appearance.
    for a, b in list(zip(lobby, lobby[1:]))+[tuple(end)]:
        w = m.wall(a, b)
        for z in (13.1, 19.8):
            w.panel(w.length/2, z, w.length-.6, .38, lit("5b86ff"), .16)
        k = max(2, round(w.length/2.1)) if m.detail else 1
        for j in range(k+1):
            big = j in (0, k)
            low = 8 if a != lobby[-1] else 5.4
            w.panel(min(max(w.length*j/k, .3), w.length-.3), low, .55 if big else .13,
                    22.5-low, FRAME, .11 if big else .08)
        if m.detail:
            for z in (10.7, 15.7, 18.1):
                w.panel(w.length/2, z, w.length, .14, FRAME, .07)
    # Main Trade Street entrance at the open west end.
    w = m.wall(*end)
    w.box(w.length/2, 4.8, w.length+1, 4.4, .6, FRAME, 2.1)
    for i in range(5):
        s = w.length*(i+.5)/5
        w.panel(s, .7, 1.9, 3.3, ROOM if i % 2 else PANE, .1)
        if m.detail:
            w.panel(s, .7, .1, 3.3, FRAME, .15)
    m.light(*w.pt(w.length/2, 4.2, 3), 10, "ffd49c")
    # A blank 15.2 by 4.1 m sign panel at the head of the entrance.
    w = m.wall((-41, 86.2), (-34, 72.3))
    w.box(w.length/2, 19.6, 15.2, .6, 4.1, LOUVRE, .3)
    w.panel(w.length/2, 19.9, 14.7, 3.5, display("33424f"), .64)
    # Low roof on the light rail side, visible in the survey at 14.4 m.
    deck = [(29, 87.2), (31, 91.6), (11, 98.6), (-4, 99), (-4, 95)]
    m.prism(deck, 13.7, 14.4, EDGE, "d6dad9", bottom=True)
    for p in ((29, 91.2), (20, 94.6), (10.5, 97.8), (-3, 98.2)):
        m.column(*p, 3, .35, 10.8, "a9b0b3", 8 if m.detail else 4, cap=False)
    # Five doors to the rail plaza, under the lobby's brick plinth.
    w = m.wall(lobby[2], lobby[3])
    for i in range(5):
        w.panel(w.length/2+(i-2)*1.9, 4.2, 1.6, 2.7, ROOM if i in (1, 4) else PANE, .08)
    w.box(w.length/2, 7.1, 10.6, 2, .35, FRAME, 1)
    if m.detail:
        for a in (102, 105.5, 109, 112.5):      # round vents on the wing roof
            m.column(*ring(a, 78.5), 23.9, .7, .5, "aeb5b7", 10)


def south(m):
    """Lower rooms, service deck and rooms behind the bowl."""
    outer = []
    for i in range(13):
        a = 237.5+(334.6-237.5)*i/12
        outer.append(ring(a, 81.6-2.8*min(1, i/7)))
    inner = [ring(237.5+(334.6-237.5)*i/12, 69) for i in range(12, -1, -1)]
    m.prism(outer+inner, 2, 24.2, RED, "d9dcd9")
    m.edge(outer, 24.2, .3, STONE, 4) if m.detail else None
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 17.2, w.length-1.4, 4, LOUVRE if i % 3 else glass("4d8184"), .07)
        w.panel(w.length/2, 22.6, w.length, .6, STONE, .09)
        if m.detail:
            w.panel(w.length/2, 12.6, w.length, .35, STONE, .09)
            if i in (2, 6, 9):
                w.panel(w.length*.3, 17.6, 2.6, 3, ROOM, .11)
    m.box(-33, -59.3, 2, 8, 8.4, 36.9, metal("48525c"), top="9ba2a5")
    deck = [(-32, -60), (-32, -98.6), (-22.7, -101.3), (-21.2, -110), (41.9, -107.2),
            (81.3, -66.5), (60, -45.5), (30, -55), (0, -62)]
    m.prism(deck, -4.5, 7.8, RED, "d3d3cb")
    for a, b in list(zip(deck[1:], deck[2:]))[:4]:
        w = m.wall(a, b)
        w.box(w.length/2, 7.4, w.length, .6, 1, STONE, 0)
        k = max(1, round(w.length/6.4))
        for j in range(k):
            s = w.length*(j+.5)/k
            w.panel(s, 2, w.length/k*.66, 3.6, ROOM if j % 6 == 2 else PANE, .06)
            if m.detail:
                w.box(w.length*j/k, .2, .9, .4, 7.2, RED, .2, STONE)
    # Fifth Street support rooms at two surveyed roof levels.
    for plan, top in (([(64, -28.4), (97, -28), (97, 7.5), (64, 7)], 14.3),
                      ([(64, 5), (77, 5), (77, 20), (74.4, 34), (64, 36)], 18.7)):
        m.prism(plan, -4, top, RED, "d3d3cb")
        for i, w in enumerate(m.walls(plan)[:3]):
            w.panel(w.length/2, top-.8, w.length, .8, STONE, .1)
            k = max(1, round(w.length/6))
            for j in range(k):
                if m.detail or j % 2:
                    w.panel(w.length*(j+.5)/k, top-6.2, w.length/k*.6, 3,
                            ROOM if (i+j) % 5 == 3 else PANE, .06)
    # Screened service yard, open to the sky.
    with m.drape():
        m.cap([(60.5, -45.5), (81.3, -66.5), (95.5, -47), (97, -28), (66, -28)], .12, "a4a8a7")
    m.box(68, -39, -3, 9, 4.5, 10.7, metal("8f989b"), -.79)
    for a, b in (((81.3, -66.5), (95.5, -47)), ((95.5, -47), (97, -28))):
        w = m.wall(a, b)
        w.box(w.length/2, -3, w.length, .5, 8, RED, 0, STONE)


def build(m):
    roofs(m)
    bowl(m)
    vault_ends(m)
    shops(m)
    wing(m)
    south(m)
