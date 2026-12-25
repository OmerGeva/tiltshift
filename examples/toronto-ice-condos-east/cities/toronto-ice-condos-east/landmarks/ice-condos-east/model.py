"""ICE Condos east tower, 14 York Street, Toronto."""
from math import hypot
from art import circle, edges, floodlit, glass, lit, metal, turf, warm

# Plan points are thinned from City of Toronto 3D Massing record 2614.
# Each side runs counterclockwise between the four corners of the glass shaft.
SW = [(-15.8, 12.3), (-13.6, 2.4), (-9.8, -7.1), (-4.5, -15.8)]
S = [(-4.5, -15.8), (-.6, -16.5), (3.4, -16.5), (7.4, -15.7), (11.1, -14.4), (14.6, -12.4)]
E = [(14.6, -12.4), (15.1, -4.3), (14.2, 3.8), (11.8, 11.6), (10.2, 15.3)]
N = [(10.2, 15.3), (3.6, 16.2), (-3.1, 16), (-9.6, 14.7), (-15.8, 12.3)]
SHAFT = SW[:-1] + S[:-1] + E[:-1] + N[:-1]

# Balcony crescents outside those sides. The east one is an estimate.
SW_OUT = [(-15.8, 12.3), (-16.6, 12), (-16.5, 7.2), (-14.4, -1.2), (-11, -9.1),
          (-8.1, -13.7), (-6.2, -15.2), (-4.5, -15.8)]
E_OUT = [(14.6, -12.4), (16.2, -11.6), (17, -4.2), (16.1, 4.2), (13.9, 11.8), (12.3, 14.7), (10.2, 15.3)]
S_OUT = [(-4.5, -15.8), (-1.4, -17.2), (3.3, -17.9), (8.1, -17.3), (12.5, -15.5), (14.1, -13.8), (14.6, -12.4)]
N_OUT = [(10.2, 15.3), (4.9, 17), (0, 17.6), (-4.9, 17.4), (-9.8, 16.4), (-14.4, 14.5),
         (-15.7, 13.2), (-15.8, 12.3)]

BASE = [(-16.7, 13.8), (-16.4, 6.7), (-14.8, -.3), (-12, -6.9), (-8.1, -13), (-3.2, -18.2), (3.9, -19.4),
        (11.1, -19.1), (17.9, -16.6), (17, -5.2), (15.2, 6), (12.4, 17), (5, 18.2), (-2.4, 18), (-9.8, 16.6)]
CANOPY = [(-17.9, 7.6), (-12.4, -3.4), (-8.9, -8.5), (-.5, -17.5), (6, -16.6), (12.1, -14), (17.4, -10),
          (16, -2), (13.4, 5.7), (7.1, 16.1), (-.5, 15.3), (-7.9, 13.1), (-14.7, 9.7)]
HOLES = [(-3.44, -2.45, 5.49), (-10.58, 5.37, 3.34), (-2.92, 8.65, 3.34), (5.14, 8.75, 3.34),
         (8.75, 1.6, 3.34), (11.24, -7.64, 3.34), (1.61, -11.53, 3.34)]

PLACE = dict(name="ICE Condos East", at=[-79.38161, 43.6420], angle=0, group="attraction",
             view=[0, 0, 116, 16.85, 60, -38],
             replace=[BASE],
             lot=dict(ground=[(round(x*1.07, 2), round(y*1.07, 2)) for x, y in BASE], surface="plaza"))

DECK, TOP, FLOORS, SHIFT = 13., 212.5, 64, 26
RISE = (TOP-DECK)/FLOORS
CROWN, CAP = 227.4, 234.2

PANE = glass("5d7f87")
BLUE = glass("9dbcc3")
DARK = glass("273c49")
FROST = "b5cdca"
RAIL = "cadbd6"
SLAB = "a9a89f"
CONCRETE = "dedcd3"
SOFFIT = floodlit("dcb45c")
STEEL = metal("8b979a")
ROOMS = [warm("b9a27c"), warm("a99a83"), warm("93a0a3")]


def far(path):
    """Drop the last rounding point next to a corner for the distant version."""
    return path[:-2] + path[-1:]


def sides(k):
    """Balconies swap to the other pair of sides partway up."""
    lower = k < SHIFT
    for side, (inner, outer) in enumerate(((SW, SW_OUT), (S, S_OUT), (E, E_OUT), (N, N_OUT))):
        porch = lower == (side in (0, 2))
        yield side, inner, outer, porch


def strip(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def balcony(m, inner, outer, z, fins):
    ring = outer + inner[-2:0:-1]
    m.cap(ring, z, SLAB)
    under = [(x, y, z-.27) for x, y in ring]
    before = len(m.faces)
    m.cap(ring, z-.27, SLAB)
    m.faces[before:] = [(a, c, b, t) for a, b, c, t in m.faces[before:]]
    strip(m, outer, z-.27, z, SLAB)
    strip(m, outer, z, z+1.12, RAIL)
    if fins:
        for i in (2, 4):
            x, y = outer[i]
            u, v = min(inner, key=lambda p: hypot(p[0]-x, p[1]-y))
            d = hypot(x-u, y-v)
            t = min(1, 2.1/d)*.93
            a, b = (x, y), (x+(u-x)*t, y+(v-y)*t)
            for p, q in ((a, b), (b, a)):
                m.quad((*p, z), (*q, z), (*q, z+2.3), (*p, z+2.3), FROST)


def floor(m, k):
    z = DECK+k*RISE
    for side, inner, outer, porch in sides(k):
        if m.detail and porch:
            balcony(m, inner, outer, z, True)
        if not m.detail:
            outer = far(outer)
        face = inner if m.detail or not porch else outer
        if not porch or not m.detail:
            pushed = [m.wall(a, b) for a, b in zip(face, face[1:])]
            for w in pushed:
                w.panel(w.length/2, z, w.length, 1.17, RAIL if porch else FROST, .06)
        for i, (a, b) in enumerate(zip(inner, inner[1:])):
            w = m.wall(a, b)
            count = 3 if w.length > 8.5 else 2 if w.length > 5 else 1
            step = w.length/count
            for j in range(count):
                key = (k*37+side*101+i*53+j*29+(k*k*7+j*k*11+i*k*5) % 83) % 101
                on = key < 15
                s, low = step*(j+.5), z+1.2
                if on:
                    out, high = .09, 1.62
                    if porch and m.detail:
                        # Full-height balcony doors show below the slab above.
                        low, high = z+.05, 2.7
                    elif porch:
                        high = 1.1
                        # Place the same room just outside the solid distant envelope.
                        x, y = w.xy(s, 0)
                        out = reach(outer, x, y, w)+.12
                    w.panel(s, low, step*.46, high, ROOMS[key % 3], out)
                elif m.detail and not porch and key % 3:
                    w.panel(s+step*.12*(key % 2*2-1), low, step*.36, 1.62, BLUE if key % 3 == 1 else DARK, .09)


def reach(outer, x, y, w):
    """Distance from one inner facade point out to its balcony edge."""
    nx, ny = w.sn, -w.cs
    best = 0
    for (a, b), (c, d) in zip(outer, outer[1:]):
        ex, ey = c-a, d-b
        det = nx*ey-ny*ex
        if abs(det) > 1e-6:
            t = ((a-x)*ey-(b-y)*ex)/det
            u = ((a-x)*ny-(b-y)*nx)/det
            if -.01 <= u <= 1.01:
                best = max(best, t)
    return best


def base(m):
    m.prism(SHAFT, 0, DECK, glass("577583"), cap=False)
    m.prism(BASE, DECK-.95, DECK-.1, CONCRETE, cap=turf("728759"))
    before = len(m.faces)
    m.cap(BASE, DECK-.95, CONCRETE)
    m.faces[before:] = [(a, c, b, t) for a, b, c, t in m.faces[before:]]
    for n, (a, b) in enumerate(edges(SHAFT)):
        w = m.wall(a, b)
        if n % 3 == 1:
            w.panel(w.length/2, .35, min(3.2, w.length*.6), 3.7, warm("bfa77e"), .08)
        if m.detail:
            for t in (.02, .34, .67):
                w.panel(w.length*t+.1, 0, .16, DECK-1, STEEL, .06)
            for z in (4.3, 8.4):
                w.panel(w.length/2, z, w.length, .2, STEEL, .07)
    # The podium's leaning supports, kept within this tower's own outline.
    for i in range(0, len(BASE), 2):
        x, y = BASE[i]
        u, v = BASE[(i+1) % len(BASE)]
        m.beam((x*.93, y*.93, 0), (x*.8+u*.14, y*.8+v*.14, DECK-.9), .27, CONCRETE, 6 if m.detail else 3)


def crown(m):
    m.prism(SHAFT, TOP, CROWN-3.5, glass("587f94"), cap="b6b3a9")
    for a, b in edges(SHAFT):
        w = m.wall(a, b)
        half = w.length/2
        w.panel(half, TOP+.1, w.length, 1.15, FROST, .07)
        w.panel(half, TOP+1.5, w.length, 1.1, "38454b", .06)
        # Glass wind screen above the mechanical floors, with two faces.
        w.panel(half, CROWN-3.5, w.length, 3.5, glass("85a9b6"), .02)
        m.wall(b, a).panel(half, CROWN-3.5, w.length, 3.5, glass("85a9b6"), .02)
        w.panel(half, CROWN-3.7, w.length, .3, STEEL, .09)
        w.panel(half, CROWN-.3, w.length, .3, STEEL, .09)
        if m.detail:
            n = max(2, round(w.length/1.9))
            for i in range(n):
                w.panel(w.length*(i+.5)/n, TOP+2.6, .11, CROWN-TOP-2.9, STEEL, .06)
    m.box(-4, 3, CROWN-3.5, 9, 7, 3.3, "aaa9a2", -.2, bottom=False)
    m.box(6.5, -5, CROWN-3.5, 5, 6, 2.5, STEEL, -.2, bottom=False)
    # The thin concrete canopy and its seven real openings.
    under = CAP-1.05
    rings = [circle(x, y, r, (26 if r > 5 else 18) if m.detail else 12) for x, y, r in HOLES]
    soffit = [(x*.965, y*.965) for x, y in CANOPY]
    m.cap(CANOPY, CAP, "eeece4", rings)
    before = len(m.faces)
    m.cap(soffit, under, SOFFIT, rings)
    m.faces[before:] = [(a, c, b, t) for a, b, c, t in m.faces[before:]]
    m.sides(soffit, under, CANOPY, CAP, CONCRETE)
    for r in rings:
        for a, b in edges(r):
            m.quad((*b, under), (*a, under), (*a, CAP), (*b, CAP), SOFFIT)
    for x, y in ((-10, 1), (-2, 11.8), (9.6, 5.6), (6.8, -6.8), (-3, -9.5)):
        foot = (x*.84, y*.84, CROWN-3.5)
        for dx, dy in ((-1.7, .9), (1.7, -.9)):
            m.beam(foot, (x+dx, y+dy, under+.02), .2, STEEL, 5 if m.detail else 3)
        if m.detail:
            m.light(x, y, CROWN-.5, 6.5, "ffe08a")
    # Small red aviation light, seen in night photographs.
    m.column(4.4, -15.2, CAP, .12, .85, STEEL, 5)
    m.column(4.4, -15.2, CAP+.85, .26, .45, lit("e84532"), 6)


def build(m):
    base(m)
    if m.detail:
        m.prism(SHAFT, DECK, TOP, PANE, cap=False)
    else:
        lower = far(SW_OUT)[:-1] + S[:-1] + far(E_OUT)[:-1] + N[:-1]
        upper = SW[:-1] + far(S_OUT)[:-1] + E[:-1] + far(N_OUT)[:-1]
        turn = DECK+SHIFT*RISE
        m.prism(lower, DECK, turn, PANE, cap=SLAB)
        m.prism(upper, turn, TOP, PANE, cap=SLAB)
    for k in range(FLOORS):
        floor(m, k)
    crown(m)
