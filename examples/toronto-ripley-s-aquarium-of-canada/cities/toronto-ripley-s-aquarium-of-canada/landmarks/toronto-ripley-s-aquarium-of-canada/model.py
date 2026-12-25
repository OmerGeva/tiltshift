"""Ripley's Aquarium of Canada: a folded metal shell lifted over a glass lobby.

Plan points follow City of Toronto massing record 2963. Local origin is in the
middle of the roof, with Bremner Boulevard to the south and the plaza southwest.
"""
from math import cos, sin, hypot, pi
from art import (glass, metal, standing_seam, warm, washed, window)

GROUND = [(-65, -29), (-62.5, -41), (-56.5, -50), (-54.5, -54.5), (-49, -54.5),
          (-41, -52), (-30, -48.5), (-13, -36), (8, -27.5), (35.6, -16.2),
          (33.6, 1), (26.6, 27), (22.6, 38), (11, 45.3), (13.8, 61.3),
          (-16.3, 52.8), (-13.2, 43.4), (-49, 32.8), (-56, 6), (-61, -12)]
OUTLINE = [(-62, -25), (-46.2, -41.3), (-20.8, -32), (-4.5, -26.6), (16.5, -21),
           (33.8, -14.2), (32, 0), (24.8, 26), (21, 36.7), (9, 43.7), (11.8, 59.3),
           (-14.2, 51.6), (-11.2, 42), (-47.4, 31.3), (-53.6, 5), (-55.9, -10.8)]
PODIUM = [(-47.4, -44), (-15.4, -34.2), (-9.4, -32.4), (-8.6, -28.8), (-20.8, -32), (-46.2, -41.3)]
RAMP = [(-42.8, -46.5), (-41.4, -50.1), (-31.3, -47.1), (-32.4, -43.5)]
STAIRS = [(-63.4, -29), (-60.4, -40.2), (-54.3, -47.4), (-47.4, -44), (-54.7, -36.6), (-58.8, -26)]

PLACE = dict(name="Ripley's Aquarium of Canada", at=[-79.386, 43.6424], angle=0,
             group="attraction", view=[-39, -27, 6, 18.35, 62, 38], detail=70,
             replace=[OUTLINE, PODIUM, RAMP, STAIRS], lot=dict(ground=GROUND, surface="plaza"))

PANEL = metal("d3d7d8")
WHITE = metal("e3e6e6")
ROOF = "d9dddd"
DASH = metal("7d858b")
SLIT = metal("a5acb0")
SOFFIT = metal("888f94")
LIP = metal("b8bfc2")
RIB = standing_seam("dde1e1")
CONCRETE = "cbc8c0"
STEP = "bcb8ae"
PANE = glass("4f6872")
FRAME = metal("dfe5e6")
DARK = metal("41494f")
TEAL = metal("2f91a8")
TERRACE = 2.6
COURSE, PLATE = .98, 3.5

# Top edge of the shell. Only the highest corner is a surveyed height.
W_TIP, S_TIP = (-62, -25, 14.7), (-46.2, -41.3, 16.3)
S1, S2, S3, S4, S5 = ((-30, -33.6, 14.8), (-22.3, -28.7, 13.4), (-4, -22.3, 12.1),
                      (16, -18.6, 10.8), (32, -12.6, 9.7))
E1, E2, R1, R2 = (31, 0, 9.5), (24.3, 25.8, 9.2), (7, 20.7, 10.2), (1.5, 45.4, 9.5)
N1, N2 = (-10.6, 41.9, 9.5), (-47, 31, 9.5)
W1, W2 = (-51, 6, 12), (-54.6, -10.5, 14)
HIP, HALL = (-20, -8, 11.8), (-34.5, -16, 13.6)
# Lower edge, lifted off the ground around the lobby.
W_LOW, S_LOW = (-62, -25, 12.3), (-46.2, -41.3, 13.8)
S_KNEE, S_FOOT = (-29.5, -35.1, 9.3), (-20.8, -31.9, 2.2)
W_KNEE, W_FOOT = (-55.9, -10.8, 7.4), (-53.6, 5, 1.2)
# Lobby glass leans outward as it rises.
GW, GS, GK, GE = ((-53.9, -24.6, TERRACE), (-41.5, -37.3, TERRACE),
                  (-29.5, -33.6, TERRACE), (-21.6, -31.5, TERRACE))
HW, HS, HK = (-55.6, -25.2, 10.3), (-42.3, -38.8, 11.5), (-29.7, -34.4, 9.05)
WMID, WHEAD = (-53.9, -10.8, TERRACE), (-54.9, -10.9, 7.3)


def minus(a, b): return tuple(p-q for p, q in zip(a, b))


def mix(a, b, t): return tuple(p+(q-p)*t for p, q in zip(a, b))


def normal(a, b, c):
    u, v = minus(b, a), minus(c, a)
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    k = sum(q*q for q in n)**.5
    return tuple(q/k for q in n)


def face(m, tint, toward, *points):
    """Fan of a planar shape, turned to face the given direction."""
    n = normal(*points[:3])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        points = points[::-1]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def at(q, u, v, out=0.):
    """Point on a folded quad: lower left, lower right, upper right, upper left."""
    a, b, c, d = q
    if u >= v:
        p = tuple(a[i]+(b[i]-a[i])*(u-v)+(c[i]-a[i])*v for i in range(3))
        n = normal(a, b, c)
    else:
        p = tuple(a[i]+(c[i]-a[i])*u+(d[i]-a[i])*(v-u) for i in range(3))
        n = normal(a, c, d)
    return tuple(p[i]+n[i]*out for i in range(3))


def patch(m, q, u0, u1, v0, v1, tint, out):
    m.quad(at(q, u0, v0, out), at(q, u1, v0, out), at(q, u1, v1, out), at(q, u0, v1, out), tint)


def clip(points, axis, limit, side):
    """Keep the part of a 3D polygon on one side of a plane."""
    def d(p): return (sum(a*b for a, b in zip(p, axis))-limit)*side
    out = []
    for p, q in zip(points, points[1:]+points[:1]):
        u, v = d(p), d(q)
        if u >= 0:
            out.append(p)
        if u*v < 0:
            out.append(mix(p, q, u/(u-v)))
    return out


def cladding(m, q, tint, seed, density, run):
    """Level metal courses with an irregular scatter of darker plates.

    The courses share one height grid, so they line up across every fold.
    """
    m.quad(*q, tint)
    axis, up = (*run, 0), (0, 0, 1)
    for tri in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
        n = normal(*tri)
        zs, us = [p[2] for p in tri], [p[0]*run[0]+p[1]*run[1] for p in tri]

        def plate(z0, z1, u0, u1, tone, out):
            shape = list(tri)
            for a, limit, side in ((up, z0, 1), (up, z1, -1), (axis, u0, 1), (axis, u1, -1)):
                shape = clip(shape, a, limit, side)
                if len(shape) < 3:
                    return
            shape = [tuple(p[i]+n[i]*out for i in range(3)) for p in shape]
            for b, c in zip(shape[1:], shape[2:]):
                m.tri(shape[0], b, c, tone)

        for r in range(int(min(zs)//COURSE), int(max(zs)//COURSE)+1):
            shift = r % 2*PLATE/2
            for c in range(int((min(us)-shift)//PLATE), int((max(us)-shift)//PLATE)+1):
                if (seed+r*37+c*23+r*c*11+r*r*5) % 101 < density:
                    plate(r*COURSE+.05, (r+1)*COURSE-.05, c*PLATE+shift+.04,
                          (c+1)*PLATE+shift-.04, DASH, .1)
            if m.detail:
                plate(r*COURSE-.03, r*COURSE+.03, -999, 999, SLIT, .06)


def shell(m):
    south = [((S_LOW, S_KNEE, S1, S_TIP), 26), ((S_KNEE, S_FOOT, S2, S1), 38),
             (((-20.8, -31.9, 0), (-4.5, -26.6, 0), S3, S2), 24)]
    west = [((W_KNEE, W_LOW, W_TIP, W2), 26), ((W_FOOT, W_KNEE, W2, W1), 34),
            (((-47.4, 31.3, 0), (-53.6, 5, 0), W1, N2), 13)]
    for q, density in south:
        cladding(m, q, PANEL, 17, density, (.946, .325))
    for q, density in west:
        cladding(m, q, PANEL, 48, density, (-.2, -.98))
    cladding(m, (W_LOW, S_LOW, S_TIP, W_TIP), PANEL, 9, 24, (.696, -.718))
    # Close the narrow joints where the raised shell meets the grounded walls.
    for base, foot, top in (((-53.6, 5, 0), W_FOOT, W1), ((-20.8, -31.9, 0), S_FOOT, S2)):
        m.tri(base, foot, top, PANEL)
        m.tri(base, top, foot, PANEL)
    # Toward the east the plates fade into plain white metal.
    for i, q in enumerate([((-4.5, -26.6, 0), (16.5, -21, 0), S4, S3),
                           ((16.5, -21, 0), (33.8, -14.2, 0), S5, S4),
                           ((33.8, -14.2, 0), (32, 0, 0), E1, S5),
                           ((32, 0, 0), (24.8, 26, 0), E2, E1)]):
        m.quad(*q, WHITE)
        if m.detail:
            for r in range(9):
                for c in range(5):
                    if (r*13+c*29+i*41) % 10 < 3:
                        u, v = (c+.2+.3*(r % 2))/5.2, (r+.6)/10
                        patch(m, q, u, min(1, u+.13), v, v+.012, DASH, .09)
    up = (0, 0, 1)
    for a, b in ((W_TIP, S_TIP), (S_TIP, S1), (W2, W_TIP)):
        face(m, ROOF, up, HALL, a, b)
    ring = [S1, S2, S3, S4, S5, E1, E2, R1, R2, N1, N2, W1, W2, HALL]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        face(m, ROOF, up, HIP, a, b)
    # Underside, which falls from the fascia back to the glass.
    down = (0, 0, -1)
    for q in ((W_LOW, S_LOW, HS), (W_LOW, HS, HW), (S_LOW, S_KNEE, HK), (S_LOW, HK, HS),
              (S_KNEE, S_FOOT, GE), (S_KNEE, GE, HK), (W_LOW, HW, WHEAD),
              (W_LOW, WHEAD, W_KNEE), (W_KNEE, WHEAD, W_FOOT)):
        face(m, SOFFIT, down, *q)
    west_out = (-1, 0, 0)
    face(m, CONCRETE, west_out, W_FOOT, WMID, WHEAD)
    face(m, CONCRETE, west_out, WMID, GW, HW)
    face(m, CONCRETE, west_out, WMID, HW, WHEAD)
    if m.detail:
        m.rail([W1, W2, W_TIP, S_TIP, S1, S2, S3, S4, S5], .13, LIP, 4)
        m.rail([W_FOOT, W_KNEE, W_LOW, S_LOW, S_KNEE, S_FOOT], .12, LIP, 4)
        # Recessed lamp strips in the soffit.
        for t in (.14, .34, .56, .78):
            a, b = mix(W_LOW, S_LOW, t), mix(HW, HS, t)
            p, q = mix(a, b, .4), mix(a, b, .85)
            m.beam((p[0], p[1], p[2]-.08), (q[0], q[1], q[2]-.08), .05, warm("d9cfb8"), 4)


def lobby(m):
    front, side = (GW, GS, HS, HW), (GS, GK, HK, HS)
    glow = (window("88b9d2"), warm("b9b4a4"), window("8c93cf"), window("79bfc4"))
    levels = (0, .27, .62, 1)
    for k, (q, cols) in enumerate(((front, 16), (side, 11))):
        m.quad(*q, PANE)
        for r in range(3):
            for c in range(cols):
                h = (c*c*5+c*3+r*17+k*9+c*r*7) % 17
                if h < 6:
                    patch(m, q, (c+.09)/cols, (c+.91)/cols, levels[r]+.03, levels[r+1]-.03, glow[(c*3+r*2+k) % 4], .1)
        for v in levels[1:3]:
            m.beam(at(q, 0, v, .12), at(q, 1, v, .12), .11, FRAME, 4)
        if m.detail:
            for c in range(cols+1):
                m.beam(at(q, c/cols, 0, .12), at(q, c/cols, 1, .12), .07, FRAME, 4)
    face(m, PANE, (.3, -1, 0), GK, GE, HK)
    if m.detail:
        for t in (.2, .4, .6, .8):
            a, b = mix(GK, GE, t), mix(HK, GE, t)
            m.beam((a[0], a[1]-.1, a[2]), (b[0], b[1]-.1, b[2]), .07, FRAME, 4)
    # Entrance and exit vestibules, with blank portal frames.
    a = pi*-45.68/180
    n = (sin(a), -cos(a))
    for t in (.24, .74):
        x, y, _ = mix(GW, GS, t)
        x, y = x+n[0]*1.5, y+n[1]*1.5
        m.box(x, y, TERRACE, 5, 3.2, 3.1, TEAL, a, bottom=False)
        w = m.wall((x+n[0]*1.6-2.5*cos(a), y+n[1]*1.6-2.5*sin(a)),
                   (x+n[0]*1.6+2.5*cos(a), y+n[1]*1.6+2.5*sin(a)))
        w.panel(2.5, TERRACE+.05, 3.8, 2.3, PANE, .08)
        for s in (1.3, 3.2):
            w.panel(s, TERRACE+.1, .8, 2, warm("d5c39c"), .16)
        if m.detail:
            for s in (.6, 1.8, 2.5, 3.7, 4.4):
                w.panel(s, TERRACE+.05, .1, 2.3, FRAME, .2)
        m.light(x+n[0]*2.6, y+n[1]*2.6, TERRACE+2.4, 6, "ffe0b0")
    for t in (.2, .5, .8):
        x, y, z = mix(mix(W_LOW, S_LOW, t), mix(HW, HS, t), .5)
        m.light(x, y, z-4, 5.5, "d6e4ff")


def terrace(m):
    top = [(-58.8, -26), (-54.7, -36.6), (-47.4, -44)]
    foot = [(-63.4, -29), (-60.4, -40.2), (-54.3, -47.4)]
    ring = top+[(-15.4, -34.2), (-15.4, -29), (-52.5, 4.6), (-55.4, 4.6), (-58.9, -12.5)]
    m.prism(ring, 0, TERRACE, CONCRETE, "c6c3bb")
    n = 15 if m.detail else 5
    last = foot
    for i in range(n):
        path = [mix(p, q, (i+1)/n) for p, q in zip(foot, top)]
        z0, z = TERRACE*i/n, TERRACE*(i+1)/n
        for j in range(2):
            m.quad((*last[j], z0), (*last[j+1], z0), (*last[j+1], z), (*last[j], z), STEP)
            if i < n-1:
                m.quad((*last[j], z), (*last[j+1], z), (*path[j+1], z), (*path[j], z), "d0ccc3")
        last = path
    # Stepped cheek walls close both ends of the flight.
    for j, side in ((0, 1), (2, -1)):
        a, b = foot[j], top[j]
        l = hypot(b[0]-a[0], b[1]-a[1])
        ox, oy = -(b[1]-a[1])/l*.2*side, (b[0]-a[0])/l*.2*side
        for s in (-1, 1):
            p, q = (a[0]+ox*s, a[1]+oy*s), (b[0]+ox*s, b[1]+oy*s)
            face(m, CONCRETE, (ox*s, oy*s, 0), (*p, 0), (*q, 0), (*q, TERRACE+.35), (*p, .4))
        face(m, CONCRETE, (0, 0, 1), (a[0]-ox, a[1]-oy, .4), (a[0]+ox, a[1]+oy, .4),
             (b[0]+ox, b[1]+oy, TERRACE+.35), (b[0]-ox, b[1]-oy, TERRACE+.35))
        face(m, CONCRETE, (a[0]-b[0], a[1]-b[1], 0), (a[0]-ox, a[1]-oy, 0),
             (a[0]+ox, a[1]+oy, 0), (a[0]+ox, a[1]+oy, .4), (a[0]-ox, a[1]-oy, .4))
    if m.detail:
        def points(path, t):
            p = path[0:2] if t < 1 else path[1:3]
            return mix(p[0], p[1], t % 1)
        for t in (.35, .7, 1.15, 1.45, 1.75):
            a, b = points(foot, t), points(top, t)
            for z in (.55, 1.0):
                m.beam((*a, z), (*b, TERRACE+z), .035, metal("aeb5b8"), 4)
            for s in (0, .33, .67, 1):
                p = mix(a, b, s)
                m.beam((*p, TERRACE*s), (*p, TERRACE*s+1), .035, metal("aeb5b8"), 4)
        for path in ([(-47.2, -43.7), (-15.8, -34)], [(-58.5, -25.6), (-58.6, -12.6), (-55.3, 4.2)]):
            for a, b in zip(path, path[1:]):
                for z in (.55, 1.05):
                    m.beam((*a, TERRACE+z), (*b, TERRACE+z), .035, metal("aeb5b8"), 4)
                k = int(hypot(b[0]-a[0], b[1]-a[1])/1.8)
                for i in range(k+1):
                    p = mix(a, b, i/k)
                    m.beam((*p, TERRACE), (*p, TERRACE+1.05), .035, metal("aeb5b8"), 4)
    # Short flight off the east end of the podium.
    a, b, c, d = (-15.4, -34.2), (-9.4, -32.4), (-8.6, -28.9), (-15.4, -30.6)
    k = 10 if m.detail else 4
    for i in range(k):
        z = TERRACE*(k-i-1)/k
        if z:
            p, q = mix(a, b, i/k), mix(a, b, (i+1)/k)
            t, u = mix(d, c, (i+1)/k), mix(d, c, i/k)
            m.prism([p, q, t, u], 0, z, STEP, "d0ccc3")
    # Low garage-ramp enclosure in front of the podium.
    m.prism(RAMP, 0, 2.5, WHITE, CONCRETE)


def pylon(m):
    """Freestanding screen beside the surveyed stair foot. The face stays blank."""
    a = pi*-80/180
    c, s = cos(a), sin(a)
    x, y = STAIRS[2][0]+2.6, STAIRS[2][1]-2.1
    def ring(w, d, shift=0):
        return [(x+u*c-v*s, y+u*s+v*c) for u, v in
                ((shift-w/2, -d/2), (shift+w/2, -d/2), (shift+w/2, d/2), (shift-w/2, d/2))]
    m.prism(ring(2.3, 1.3), 0, 3.9, WHITE, cap=False, roof=ring(1.9, 1.3))
    m.prism(ring(1.9, 1.3), 3.9, 5.3, WHITE, cap=False, roof=ring(6.4, 1.8))
    m.prism(ring(6.4, 1.8), 5.3, 9.9, WHITE)
    r = ring(6.4, 1.8)
    for p, q in ((r[0], r[1]), (r[2], r[3])):
        m.wall(p, q).panel(3.2, 5.75, 5.7, 3.7, glass("20292f"), .1)


def service(m):
    # Ribbed north wall and lower service block.
    for a, b, za, zb in ((N1, (-47.4, 31.3), 9.5, 9.5),):
        m.quad((a[0], a[1], 0), (b[0], b[1], 0), (N2[0], N2[1], zb), (a[0], a[1], za), RIB)
    block = [(-14.2, 51.6), (-11.2, 42), (-10.2, 38.4), (8.8, 44), (11.8, 59.3)]
    m.prism(block, 0, 8.4, RIB, ROOF)
    # Sunken plant roof behind the northeast parapet.
    low = [(7, 20.7), (24.3, 25.8), (21, 36.6), (9, 43.7), (1.5, 45.4)]
    m.cap(low, 6.6, "d2d6d6")
    for a, b in ((R1, R2), (E2, R1)):
        m.quad((b[0], b[1], 6.6), (a[0], a[1], 6.6), a, b, WHITE)
    for a, b in (((24.8, 26), (21, 36.7)), ((21, 36.7), (9, 43.7))):
        m.quad((*a, 0), (*b, 0), (*b, 7.7), (*a, 7.7), RIB)
        m.quad((*b, 6.6), (*a, 6.6), (*a, 7.7), (*b, 7.7), WHITE)
    m.quad((24.8, 26, 7.7), (24.3, 25.8, 7.7), (24.3, 25.8, 9.2), (24.8, 26, 9.2), WHITE)
    tilt = .29
    m.box(19.2, 30.6, 6.64, 7.2, 8.6, .12, DARK, tilt)
    for i in range(4):
        v = -3.1+i*2.05
        x, y = 19.2-v*sin(tilt), 30.6+v*cos(tilt)
        m.box(x, y, 6.76, 5.2, 1.5, 1.7, metal("9aa3a7"), tilt)
        if m.detail:
            for u in (-1.4, 1.4):
                m.column(x+u*cos(tilt), y+u*sin(tilt), 8.46, .6, .14, DARK, 10)
    if m.detail:
        east = m.wall((8.8, 44), (11.8, 59.3))
        for s in (4.5, 9.5):
            east.panel(s, .1, 3.6, 4.2, metal("9ea6a9"), .08)
        for i in range(4):
            m.column(8+i*1.9, 38.4-i*.3, 6.6, .28, .9, metal("aab1b4"), 8)
        m.wall((-14.2, 51.6), (-11.2, 42)).panel(5, .1, 1.1, 2.2, metal("9ea6a9"), .08)


def roofscape(m):
    """Token vents, spaced evenly between the surveyed roof corners.

    Their number and spacing are illustrative, not observed positions.
    """
    for t in (.3, .62):
        x, y, z = mix(HALL, HIP, t)
        m.column(x, y, z-.3, .7, 1, metal("aeb5b8"), 10)
    if m.detail:
        for corner in (N2, R1, E1, S4):
            for t in (.45, .8) if corner is E1 else (.7,):
                x, y, z = mix(HIP, corner, t)
                m.box(x, y, z-.4, 1.3, .8, 1.1, metal("b4babd"), .29)


def build(m):
    m.cap(GROUND, .03, "d2cec5")
    shell(m)
    lobby(m)
    terrace(m)
    service(m)
    roofscape(m)
    pylon(m)
