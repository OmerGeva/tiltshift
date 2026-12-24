"""Nationwide Arena. A clipped elliptical vault over a brick drum, with the
street wings, plaza atrium, corner tower, practice rink and round pavilion.

Plan points are written in the survey frame (metres east and north of the
city origin) and heights as survey elevation above 220 m. S() and L() move
them to the object's own origin, where the map ground is 225.18 m.
"""
from math import cos, sin, tau
from art import (brick, ashlar, metal, glass, curved_glass, window, warm, glow,
                 circle, edges, along, pavers)

PLACE = dict(name="Nationwide Arena", at=[-83.0060201, 39.9692522], angle=0,
             group="arena", order=1, view=[8, -4, 12, 17.35, 58, -42],
             anchor=[0, 2, 39], detail=120, replace=[])

BRICK = brick("9c5642")
DEEP = brick("87493a")
STONE = ashlar("d9c39c")
STEEL = metal("565f66")
EAVE = metal("454d54")
FASCIA = metal("a4abae")
SOFFIT = "8b9396"
VAULT = "d5dad9"
LOWROOF = "c9cdca"
FLAT = "bfc1bc"
GLASS = glass("3f6474")
PANE = curved_glass("456b7c")
MULL = metal("828c91")
LIT = window("8d7a5d")
UNIT = metal("a9afb0")


def L(e): return e-5.18


def P(x, y): return (x-340, y-28)


def S(points): return [P(*p) for p in points]


# --- the vault, a least-squares fit to the lidar roof returns ---------------

def crown(x, y, west=False):
    x, y = x-340, y-30
    z = 42.54+.00303*y-.000227*x*y-.00233*y*y
    return L(z-3.72+.01*y if west else z)


def reach(y, d=0):
    """Half width of the plan ellipse at a northing, pulled in by d."""
    t = min(.999, abs(y-31)/(64.5-d))
    return (76-d)*(1-t**2.1)**(1/2.1)


def rows(d, e, n, west=False):
    """Matching west and east points on n+1 lines from south to north."""
    out = []
    for i in range(n+1):
        # Closer stations toward both ends, where the ellipse turns fastest.
        t = .5-.5*cos(i/n*tau/2)
        if west:
            y = (-7+e)*(1-t)+(73.5-e)*t
            out.append(((340-reach(y, d), y), (296.5, y)))
        else:
            def line(x):
                return (-26-.035*(x-296)+e)*(1-t)+(90.4-.03*(x-296)-e)*t
            x = 340+reach(line(380), d)
            for _ in range(6):
                x = 340+reach(line(x), d)
            a = 295+(0 if d == 0 else 1.6)
            out.append(((a, line(a)), (x, line(x))))
    return out


def shell(m, west):
    n = 14 if west else 26
    outer = rows(0, 0, n, west)
    inner = rows(4.6, 1.7, n, west)

    def ring(grid): return [b for _, b in grid]+[a for a, _ in grid[::-1]]

    def up(p, drop=0): return (*P(*p), crown(*p, west)-drop)
    for (a, b), (c, d) in zip(outer, outer[1:]):
        m.quad(up(a), up(b), up(d), up(c), LOWROOF if west else VAULT)
    o, i = ring(outer), ring(inner)
    count = len(o)
    for k in range(count):
        j = (k+1) % count
        buried = west and k < n         # this side runs under the main vault
        if buried:
            continue
        a, b, c, d = o[k], o[j], i[k], i[j]
        m.quad(up(a, 1.15), up(b, 1.15), up(b), up(a), FASCIA)
        m.quad(up(c, 2.35), up(d, 2.35), up(b, 1.15), up(a, 1.15), SOFFIT)
        foot = L(32.2)
        step = not west and n < k < count-1  # the riser above the low roof
        solid = step or k in (n, count-1)
        m.quad((*P(*c), foot), (*P(*d), foot), up(d, 2.35), up(c, 2.35),
               FASCIA if step else PANE)
        if solid:
            continue
        # Interior light in a few bays of the clerestory, never a full band.
        high = min(up(c, 2.35)[2], up(d, 2.35)[2])
        w = m.wall(P(*c), P(*d))
        parts = max(1, round(w.length/3.1))
        cell = w.length/parts
        for q in range(parts):
            if high-foot > 3 and (k*7+q*5) % 11 < 2:
                w.panel((q+.5)*cell, foot+.5, cell*.82, min(2.3, high-foot-1), LIT, .07)
            if m.detail and high-foot > 1:
                t = q/parts
                top = up(c, 2.35)[2]*(1-t)+up(d, 2.35)[2]*t
                w.panel(q*cell, foot, .16, top-foot-.05, MULL, .1)
        if m.detail:
            for h in (.33, .66):
                p, r = up(c, 2.35), up(d, 2.35)
                lo = [foot+(v[2]-foot)*h for v in (p, r)]
                e0, e1 = w.xy(0, .1), w.xy(w.length, .1)
                m.quad((*e0, lo[0]), (*e1, lo[1]), (*e1, lo[1]+.14), (*e0, lo[0]+.14), MULL)
    if m.detail and not west:
        # Exposed frame ends carry a thin rail past both straight eaves.
        for side, out in ((0, -1.1), (n, 1.1)):
            a, b = outer[side]
            pts = [along(a, b, (j+.4)/8) for j in range(8)]
            for x, y in pts:
                z = crown(x, y)
                m.beam((*P(x, y-out*2), z+.16), (*P(x, y+out), z-.3), .16, FASCIA, 4)
            ends = [(*P(x, y+out), crown(x, y)-.3) for x, y in (pts[0], pts[-1])]
            m.beam(*ends, .15, FASCIA, 4)


# --- brick body ------------------------------------------------------------

def drum(m):
    east = [(340+reach(y, 3), y) for y in (-15, -8, 0, 9, 19, 31, 43, 53, 61, 67)]
    west = [(340-reach(y, 3), y) for y in (67, 60, 51, 41, 31, 21, 11, 3, -5)]
    ring = S([(277.5, -24.5), (296, -24.4), (390.5, -28), (390.5, -17)]+east +
             [(407.5, 70), (407.5, 85), (376, 86.4), (297.5, 88.7), (297.5, 90.8),
              (275.5, 90.8), (275.5, 71)]+west+[(277.5, -7)])
    m.prism(ring, L(-1), L(32.2), BRICK, cap=FLAT)
    for i, w in enumerate(m.walls(ring)):
        # A pale coping, continuous under the clerestory.
        w.panel(w.length/2, L(31.55), w.length, .65, STONE, .09)
        if m.detail and w.length > 6:
            w.panel(w.length/2, L(28.6), w.length, .24, DEEP, .06)
    m.prism(S([(270, -26), (278, -26), (278, -6), (270, -6)]), L(-1), L(36), BRICK, cap=FLAT)
    if m.detail:
        # Plant on the two southern roof corners.
        for x, y in ((284, -11), (287.5, -17), (384.5, -23)):
            m.box(*P(x, y), L(32.2), 2.4, 3, 1.1, UNIT)
    # Louvres and dock doors on the plain garage side.
    w = m.wall(P(372, 86.5), P(300, 88.63))
    for i in range(6):
        w.panel(8+11*i, L(18.2), 6.6, 3.4, EAVE, .12)


def bays(m, w, n, grade, seed, margin=.8, upper=True):
    """One street front: brick below, tall metal-framed glass above."""
    g0, g1 = grade
    span = (w.length-2*margin)/n
    for i in range(n):
        s = margin+span*(i+.5)
        g = g0+(g1-g0)*s/w.length
        levels = [(12.0, 3.0)]
        if g < 7:
            levels.append((max(6.7, g+.7), 3.6))
        if g < 3.2:
            levels.append((g+.6, 3.7))
        if g >= 7:
            levels = [(g+.4, 3.1), (12.6, 2.5)]
        for j, (z, h) in enumerate(levels):
            on = (i*7+j*5+seed) % 11 < 3
            w.panel(s, L(z), span*.7, h, LIT if on else GLASS, .1)
            if m.detail:
                w.panel(s, L(z)-.32, span*.76, .3, STONE, .13)
                for q in (-.175, .175):
                    w.panel(s+q*span, L(z), .13, h, EAVE, .14)
                w.panel(s, L(z)+h*.62, span*.7, .12, EAVE, .14)
        if upper:
            on = (i*5+seed) % 9 < 2
            w.panel(s, L(16.5), span*.84, 7.0, GLASS, .1)
            if on:
                w.panel(s, L(17), span*.74, 2.6, LIT, .15)
            if m.detail:
                for q in (-.21, 0, .21):
                    w.panel(s+q*span, L(16.5), .12, 7, MULL, .2)
                for z in (18.3, 20.1, 21.9):
                    w.panel(s, L(z), span*.84, .12, MULL, .2)
        if m.detail:
            for t in ([i, n] if i == n-1 else [i]):
                x = min(w.length-.55, max(.55, margin+span*t))
                w.box(x, L(g-1), 1.05, .5, 15.7-g, BRICK, .2)
                w.box(x, L(14.7), 1.25, .74, .75, STONE, .26)
                w.box(x, L(g-1), 1.2, .7, 1.9, STONE, .24)
                if upper:
                    w.panel(x, L(15.6), .5, 8.3, STEEL, .3)


def eave(m, ring, z=25.2):
    """A thin dark slab at the lidar roof edge, with a pale membrane."""
    m.prism(S(ring), L(z-.95), L(z), EAVE, cap=FLAT, bottom=True)


def street_wings(m):
    # The long wing narrows eastward along the boulevard.
    body = S([(276.8, -50.3), (389.4, -33.6), (389.4, -27.5), (276.8, -24.3)])
    m.prism(body, L(-1), L(15.6), BRICK, cap=False)
    m.prism(body, L(15.6), L(24.3), STEEL, cap=False)
    eave(m, [(275.4, -52), (390.2, -35), (390.2, -28), (275.4, -25.4)])
    w = m.walls(body)
    bays(m, w[0], 14, (1.2, 4.3), 2)
    bays(m, w[3], 3, (1.1, 1.1), 5)
    # Glazed strip where the vault's south eave meets the wing roof.
    a, b = P(300, -25.2), P(372, -27.9)
    q = m.wall(a, b)
    m.quad(q.pt(0, L(25.3), 1.9), q.pt(72, L(25.3), 1.9),
           q.pt(72, L(27.4), -.2), q.pt(0, L(27.4), -.2), GLASS)

    body = S([(401, -32.8), (448, -25.1), (448, -15.8), (401, -15.2)])
    m.prism(body, L(-1), L(15.6), BRICK, cap=False)
    m.prism(body, L(15.6), L(24.3), STEEL, cap=False)
    eave(m, [(400.4, -34.5), (449.7, -26.5), (449.7, -14.3), (400.4, -13.6)])
    w = m.walls(body)
    bays(m, w[0], 6, (4.9, 6.8), 4)
    bays(m, w[1], 1, (7, 8), 1)
    bays(m, m.wall(body[2], P(428, -15.54)), 2, (8, 8), 8)
    # Three quiet storeys on the far side of the plaza.
    body = S([(419, 13.6), (446.6, 13.6), (446.8, 84.4), (416, 84.4)])
    m.prism(body, L(-1), L(24.3), BRICK, cap=False)
    eave(m, [(418.4, 12.2), (447.7, 12.2), (448.8, 34), (449, 85.5), (414.6, 85.8), (416.6, 50)])
    for k, (wall, n) in enumerate(zip(m.walls(body)[:3], (5, 13, 5))):
        bays(m, wall, n, (8.1, 8.4), 3+k*4, upper=False)
        span = (wall.length-1.6)/n
        for i in range(n):
            s = .8+span*(i+.5)
            on = (i*7+k*3) % 10 < 3
            wall.panel(s, L(17.6), span*.66, 4.4, LIT if on else GLASS, .1)
            if m.detail:
                wall.panel(s, L(17.6), .13, 4.4, MULL, .14)
                wall.panel(s, L(20.2), span*.66, .12, MULL, .14)
        wall.panel(wall.length/2, L(16.3), wall.length, .45, STONE, .09)
    # Open-topped plant well.
    x0, x1, y0, y1 = 418.5, 431.5, 37.5, 68.5
    for x, y, a, b in ((425, y0, 13, .4), (425, y1, 13, .4),
                       (x0, 53, .4, 31), (x1, 53, .4, 31)):
        m.box(*P(x, y), L(25.2), a, b, 3.6, EAVE)
    for i in range(4):
        m.box(*P(424.3, 42+7.2*i), L(25.2), 6, 5.4, 3.0, UNIT)
        if m.detail:
            for d in (-1.4, 1.4):
                m.column(*P(424.3+d, 42+7.2*i), L(28.2), 1.05, .25, EAVE, 8)


def atrium(m):
    hall = [(396, -14.8), (427, -14.8), (423.2, 12.4), (420.4, 12.4),
            (417, 50), (414.6, 78), (404, 78), (404, 60), (408, 30)]
    m.prism(S(hall), L(-1), L(23.4), STEEL, cap=FLAT)
    w = m.wall(P(426.9, -14.2), P(423.25, 12))
    n = 5
    span = w.length/n
    for i in range(n):
        s = span*(i+.5)
        w.panel(s, L(12.2), span*.86, 9.1, GLASS, .1)
        if i in (1, 3):
            w.panel(s-span*.2, L(13), span*.36, 3.4, LIT, .15)
        if i in (0, 2):
            w.panel(s+span*.2, L(17.2), span*.34, 1.7, LIT, .15)
        if m.detail:
            for q in (-.26, -.09, .09, .26):
                w.panel(s+q*span, L(12.2), .1, 9.1, MULL, .2)
            for z in (13.9, 15.6, 17.3, 19):
                w.panel(s, L(z), span*.86, .1, MULL, .2)
    for i in range(n+1):
        w.box(min(w.length-.35, max(.35, i*span)), L(7), .7, .6, 15.6, STEEL, .2)
    w.box(w.length/2, L(22.5), w.length, .9, .9, EAVE, .3)
    # Four stone ticket piers, with door canopies between them.
    pitch = 6.1
    for i in range(4):
        s = 3.3+pitch*i
        w.box(s, L(7), 2.7, 4.6, 6.4, STONE, 2.3)
        w.panel(s, L(9.3), 1.2, 1.9, GLASS, 4.7)
        if i < 3:
            c = s+pitch/2
            w.panel(c, L(8.1), pitch-2.8, 2.9, warm("8b8068"), .3)
            w.box(c, L(11.5), pitch-1.5, 5.6, .55, EAVE, 2.9)
            m.light(*w.xy(c, 3.4), L(10.8), 6.5, "ffc48c")
            if m.detail:
                for q in (-1.1, 0, 1.1):
                    w.panel(c+q, L(8.1), .13, 2.9, EAVE, .34)
    # The roof sign's support frame. It is left blank on purpose.
    for z in (24.5, 26.9):
        m.beam(w.pt(1, L(z), -.7), w.pt(w.length-1, L(z), -.7), .15, FASCIA, 4)
    for i in range(9 if m.detail else 5):
        k = (w.length-2)*i/(8 if m.detail else 4)+1
        m.beam(w.pt(k, L(23.3), -.7), w.pt(k, L(27), -.7), .13, FASCIA, 4)


def tower(m):
    x, y = P(395, -24)
    m.box(x, y, L(-1), 10, 11.6, 32.4, BRICK, top=STONE, bottom=False)
    m.box(x, y, L(31.4), 10.3, 11.9, .8, STONE)
    m.box(x, y, L(32.2), 8.4, 9.6, 9.4, BRICK, bottom=False)
    m.box(x, y, L(35.1), 8.6, 9.8, .5, STONE)
    m.box(x, y, L(41.6), 8.7, 9.9, .5, STONE)
    # The lantern is a glass room inside stacked open louvres.
    m.box(x, y, L(42.1), 5.6, 6.6, 5.6, glow("9fc3bd"), top=False, bottom=False)
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x+a*3.5, y+b*4.1, L(42.1), .45, .45, 5.7, FASCIA)
    for k, z in enumerate((44.2, 45.5, 46.8)):
        w, d = 8.5+.45*k, 9.9+.45*k
        for s in (-1, 1):
            m.box(x, y+s*d/2, L(z), w, .7, .28, FASCIA)
            m.box(x+s*w/2, y, L(z), .7, d, .28, FASCIA)
    m.box(x, y, L(47.8), 10, 11.4, .4, FASCIA)
    crown_ring = circle(x+.8, y+.3, 2.9, 16)
    m.prism(crown_ring, L(48.2), L(50), UNIT, cap=STEEL)
    m.light(x, y, L(45), 9, "a9e4dd")
    # A slender lit stair slot and stacked windows on the street faces.
    s, e = m.wall((x-5, y-5.8), (x+5, y-5.8)), m.wall((x+5, y-5.8), (x+5, y+5.8))
    for j, z in enumerate((7.2, 13.2, 19.2)):
        s.panel(5, L(z), 3.2, 3.2, LIT if j == 1 else GLASS, .1)
        if m.detail:
            s.panel(5, L(z+3.5), 3.2, 1.9, EAVE, .1)
            s.panel(5, L(z), .14, 3.2, MULL, .15)
    for q, wid in ((s, 5), (e, 5.8)):
        q.panel(wid, L(25.8), 1.3, 5.2, GLASS, .1)
    if m.detail:
        for z in (12, 22.3):
            for f in m.walls([(x-5, y-5.8), (x+5, y-5.8), (x+5, y+5.8), (x-5, y+5.8)]):
                f.panel(f.length/2, L(z), f.length, .4, STONE, .06)


def practice_rink(m):
    hall = S([(226.8, -1.6), (273, -1.6), (282, 30), (277, 70),
              (245, 70), (245, 68), (219, 65.6)])
    m.prism(hall, L(-1), L(13.5), BRICK, cap=FLAT)
    walls = m.walls(hall)
    for w in (walls[0], walls[-1], walls[-2]):
        w.panel(w.length/2, L(12.8), w.length, .7, STONE, .08)
    w = walls[-1]
    for i in range(9):
        s = w.length*(i+.5)/9
        w.panel(s, L(2.4), 3.5, 4.6, LIT if i in (2, 7) else GLASS, .1)
        if m.detail:
            w.box(s+w.length/18, L(-1), .9, .5, 13.6, DEEP, .15)
            w.panel(s, L(4.8), 3.5, .14, MULL, .15)
            w.panel(s, L(2.4), .14, 4.6, MULL, .15)
    if m.detail:
        # Long membrane seams on the shallow rink roof.
        for i in range(1, 9):
            y = 1+7*i
            m.box(*P(243.4-i*.45, y), L(13.5), 35.5+i*.9, .16, .1, LOWROOF, bottom=False)
    south = S([(246, -23.4), (273, -23.4), (273, -1.6), (246, -1.6)])
    m.prism(south, L(-1), L(12.9), BRICK, cap=FLAT)
    w = m.walls(south)[0]
    for i in range(4):
        w.panel(3+5.9*i, L(1.5), 4.1, 3.6, LIT if i == 1 else GLASS, .1)
        w.panel(3+5.9*i, L(7.2), 4.1, 3.2, GLASS, .1)
        if m.detail:
            w.panel(3+5.9*i, L(1.5), .13, 3.6, MULL, .15)
    w.panel(w.length/2, L(12.2), w.length, .7, STONE, .08)
    m.prism(S([(245, 66), (276, 66), (276, 84.6), (245, 84.6)]), L(-1), L(14.8), BRICK, cap=FLAT)
    m.box(*P(245.3, 77.5), L(14.8), .5, 14, 1.4, BRICK)
    m.box(*P(260.5, 84.3), L(14.8), 31, .5, 1.4, BRICK)
    # Cooling towers on the low service deck north of the rink.
    m.prism(S([(219, 68), (244.7, 70.4), (244.7, 79), (220, 77.4)]), L(-1), L(8), DEEP, cap=FLAT)
    for i in range(4):
        x, y = P(223.1+6*i, 73.1+.45*i)
        m.box(x, y, L(8), 5.2, 6.6, 5.2, UNIT, top=FASCIA)
        if m.detail:
            for d in (-1.6, 1.6):
                m.column(x, y+d, L(13.2), 1.35, .35, EAVE, 10)


def pavilion(m):
    x, y = P(232, -20.6)
    n = 24
    m.prism(circle(x, y, 14.1, n), L(-1), L(15.5), DEEP, cap=False)
    m.prism(circle(x, y, 15.7, n), L(15.4), L(16.2), EAVE, cap=LOWROOF, bottom=True)
    ring = circle(x, y, 12.9, 12)
    inner = circle(x, y, 12.2, 12)
    m.sides(ring, L(16.2), ring, L(18.8), STEEL)
    m.sides(inner[::-1], L(16.2), inner[::-1], L(18.8), STEEL)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, L(18.8)), (*b, L(18.8)), (*d, L(18.8)), (*c, L(18.8)), FASCIA)
    m.box(x+1.5, y+4.4, L(16.2), 9, 7, 2.0, UNIT, top=FLAT)
    if m.detail:
        for a, b in ((-4, -4), (1, -5), (4, -2)):
            m.box(x+a, y+b, L(16.2), 1.9, 1.5, .8, UNIT)
    for i, w in enumerate(m.walls(circle(x, y, 14.1, n))):
        if i in (1, 2, 3, 4):       # joined to the rink block
            continue
        w.panel(w.length/2, L(1.6), w.length*.8, 4.6, LIT if i % 7 == 2 else GLASS, .1)
        w.panel(w.length/2, L(7.8), w.length*.8, 6.6, LIT if i % 11 == 6 else GLASS, .1)
        if m.detail:
            w.panel(w.length/2, L(1.6), .12, 4.6, MULL, .15)
            w.panel(w.length/2, L(7.8), .12, 6.6, MULL, .15)
            w.panel(w.length/2, L(11), w.length*.8, .12, MULL, .15)
            w.panel(w.length/2, L(6.6), w.length, .5, STONE, .08)


def build(m):
    with m.drape():
        # Only the entrance forecourt between the two eastern wings.
        m.cap(S([(428, -13.6), (455, -13.6), (455, 11), (423.6, 11)]), .16, pavers("a8685a"))
        if m.detail:
            for x in (434, 444):
                m.cap(S([(x, -13.6), (x+.9, -13.6), (x+.9, 11), (x, 11)]), .21, "d3bfa2")
    drum(m)
    shell(m, True)
    shell(m, False)
    street_wings(m)
    atrium(m)
    tower(m)
    practice_rink(m)
    pavilion(m)
