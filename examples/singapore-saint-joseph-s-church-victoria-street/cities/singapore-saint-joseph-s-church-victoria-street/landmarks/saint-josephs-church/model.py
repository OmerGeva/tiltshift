"""Saint Joseph's Church, 143 Victoria Street. The street is on the negative Y side."""
from math import cos, sin, pi, hypot, radians
from art import (circle, edges, glass, metal, shingle, warm, washed)

FOOT = [(-5.6, -28.3), (5.6, -28.3), (5.6, -19.7), (11, -18.6), (11, -12), (10.1, -12),
        (10.1, 12.2), (21.9, 12.2), (21.9, 25.3), (10, 26.2), (9.3, 32), (4.6, 38),
        (-4.6, 38), (-9.3, 32), (-10, 26.2), (-21.9, 25.3), (-21.9, 12.2), (-10.1, 12.2),
        (-10.1, -12), (-11, -12), (-11, -18.6), (-5.6, -19.7)]
PLOT = [(-6.6, -29.3), (6.6, -29.3), (6.6, -20.4), (12, -19.6), (13.2, -13), (13.2, -9.5), (11.1, -5),
        (11.1, 11.7), (22.2, 11.7), (22.2, 25.6), (10.5, 26.7), (9.7, 32.2), (4.9, 38.4),
        (-4.9, 38.4), (-9.7, 32.2), (-10.5, 26.7), (-22.2, 25.6), (-22.2, 11.7), (-11.1, 11.7),
        (-11.1, -9.8), (-12, -12.2), (-12, -19.6), (-6.6, -20.4)]

PLACE = dict(name="Saint Joseph's Church", at=[103.8532010, 1.2983583], angle=50.5,
             group="attraction", view=[0, 0, 11, 19.15, 60, -22], replace=[FOOT],
             lot=dict(ground=PLOT, surface="plaza"))

STONE = "f6ead0"
TRIM = "fbf2de"
PARAPET = washed("f7ecd3")
MOULD = "a69e92"
PLINTH = "b9b0a2"
ROOF = shingle("c47a5c")
DECK = "8f8b84"
DOME = metal("86bbb2")
LOUVRE = "4b4d50"
DARK = glass("3a4650")
WARM = warm("77705f")
TILE = "7f9bb5"
DOOR = "4a3f38"


def pointed(half, rise, n):
    """One side of a pointed arch, from its springing to the apex."""
    t = .4*pi
    return [(-half*(1-(1-cos(t*i/n))/(1-cos(t))), rise*sin(t*i/n)/sin(t)) for i in range(n+1)]


def lancet(m, w, s, z, width, h, tint, out=.09, frame=.2, bars=0):
    n = 4 if m.detail else 2

    def leaf(half, z0, top, paint, d):
        rise = min(half*1.55, (top-z0)*.7)
        left = [(x, top-rise+v) for x, v in pointed(half, rise, n)]
        ring = [(-half, z0), (half, z0)] + [(-x, v) for x, v in left] + left[-2::-1]
        for a, b in zip(ring[1:], ring[2:]):
            m.tri(w.pt(s+ring[0][0], ring[0][1], d), w.pt(s+a[0], a[1], d), w.pt(s+b[0], b[1], d), paint)
    if frame and (m.detail or width > 1.9):
        leaf(width/2+frame, z-frame*.5, z+h+frame*1.5, MOULD, out-.045)
    leaf(width/2, z, z+h, tint, out)
    if m.detail and bars:
        for i in range(1, bars):
            m_s = s-width/2+width*i/bars
            w.box(m_s, z, .07, .07, h*(.93 if bars == 2 else .8), MOULD, out+.02)
        w.box(s, z+h*.52, width, .07, .07, MOULD, out+.02)


def louvres(m, w, s, z, width, h):
    lancet(m, w, s, z, width, h, LOUVRE, frame=.16)
    if m.detail:
        for i in range(5):
            w.panel(s, z+.25+i*h*.13, width*.92, .13, MOULD, .13)


def balustrade(m, a, b, z, h=1.15):
    w = m.wall(a, b)
    if not m.detail:
        for out in (.12, -.12):
            q = [w.pt(0, z, out), w.pt(w.length, z, out), w.pt(w.length, z+h, out), w.pt(0, z+h, out)]
            m.quad(*(q if out > 0 else q[::-1]), PARAPET)
        m.quad(w.pt(0, z+h, .12), w.pt(w.length, z+h, .12), w.pt(w.length, z+h, -.12), w.pt(0, z+h, -.12), PARAPET)
        return
    w.box(w.length/2, z, w.length, .3, .2, PARAPET)
    w.box(w.length/2, z+h-.24, w.length, .32, .24, PARAPET)
    n = max(2, round(w.length/.62))
    for i in range(n):
        x, y = w.xy(w.length*(i+.5)/n)
        m.box(x, y, z+.2, .2, .2, h-.44, PARAPET, w.angle, top=False, bottom=False)


def pinnacle(m, x, y, z, r=.45, h=2.2):
    if not m.detail and r < .4:
        m.column(x, y, z, r*1.1, h, TRIM, 3, upper=.05, cap=False)
        return
    m.column(x, y, z, r, h*.36, TRIM, 6 if m.detail else 4, cap=False)
    if m.detail:
        m.column(x, y, z+h*.36, r*1.18, .12, TRIM, 6)
    m.column(x, y, z+h*.36, r*.95, h*.64, TRIM, 6 if m.detail else 4, upper=.07)
    if m.detail:
        m.box(x, y, z+h*.86, .34, .34, .16, TRIM)


def cross(m, x, y, z, h, tint="dcd8cf"):
    m.box(x, y, z, .16, .16, h, tint)
    m.box(x, y, z+h*.6, h*.52, .16, .16, tint)


def extrude(m, pts, near, far, tint, place, skip=()):
    """A vertical outline, counterclockwise from outside, extended inward."""
    for i in range(1, len(pts)-1):
        m.tri(*[place(u, near, z) for u, z in (pts[0], pts[i], pts[i+1])], tint)
        m.tri(*[place(u, far, z) for u, z in (pts[0], pts[i+1], pts[i])], tint)
    for i, (a, b) in enumerate(edges(pts)):
        if i not in skip:
            m.quad(place(a[0], near, a[1]), place(a[0], far, a[1]),
                   place(b[0], far, b[1]), place(b[0], near, b[1]), tint)


def arched(m, a, b, centre, half, spring, apex, base, top, thick):
    """A freestanding wall with one open pointed arch."""
    w = m.wall(a, b)
    left = pointed(half, apex-spring, 6 if m.detail else 3)
    curve = [(centre+x, spring+z) for x, z in left] + [(centre-x, spring+z) for x, z in left[-2::-1]]
    for out, flip in ((0, False), (-thick, True)):
        def face(*p):
            q = [w.pt(s, z, out) for s, z in p]
            m.quad(*(q[::-1] if flip else q), STONE)
        face((0, base), (centre-half, base), (centre-half, top), (0, top))
        face((centre+half, base), (w.length, base), (w.length, top), (centre+half, top))
        for p, q in zip(curve, curve[1:]):
            face(p, q, (q[0], top), (p[0], top))
    path = [(centre-half, base)] + curve + [(centre+half, base)]
    for p, q in zip(path, path[1:]):
        m.quad(w.pt(*p, 0), w.pt(*p, -thick), w.pt(*q, -thick), w.pt(*q, 0), MOULD)
    if m.detail:
        for p, q in zip(path, path[1:]):
            def outer(v):
                k = 1 + .32/half
                return (centre+(v[0]-centre)*k, v[1]+(.38*(v[1]-spring)/(apex-spring) if v[1] > spring else 0))
            m.quad(w.pt(*p, .04), w.pt(*q, .04), w.pt(*outer(q), .04), w.pt(*outer(p), .04), MOULD)


def body(m):
    # Nave and transepts share one plinth and one eaves height.
    for ring in ([(-9.7, -12), (9.7, -12), (9.7, 26), (-9.7, 26)],):
        m.prism(ring, 0, 11.5, STONE, cap=False)
    for side in (-1, 1):
        x = side*15.7
        m.box(x, 18.75, 0, 12, 12.5, 11.5, STONE, top=False, bottom=False)
        for y in (12.3, 25.2):
            m.box(side*15.8, y, 11.1, 11.6, .5, .4, MOULD)
        m.box(side*9.9, .1, 11.1, .5, 24.2, .4, MOULD)

    # Roof planes meet in real valleys. Transept ridges sit below the nave ridge.
    peak, slope, ridge, top = 20.5, 9/10.15, 17.2, 3.72
    for s in (-1, 1):
        def q(*p):
            pts = [(s*x, y, z) for x, y, z in p]
            m.quad(*(pts if s > 0 else pts[::-1]), ROOF)

        def t(*p):
            pts = [(s*x, y, z) for x, y, z in p]
            m.tri(*(pts if s > 0 else pts[::-1]), ROOF)
        q((10.15, -11, 11.5), (10.15, 12.1, 11.5), (0, 12.1, peak), (0, -11, peak))
        t((10.15, 12.1, 11.5), (top, 18.75, ridge), (0, 12.1, peak))
        t((0, 12.1, peak), (top, 18.75, ridge), (0, 25.4, peak))
        t((top, 18.75, ridge), (10.15, 25.4, 11.5), (0, 25.4, peak))
        q((10.15, 12.1, 11.5), (21.4, 12.1, 11.5), (21.4, 18.75, ridge), (top, 18.75, ridge))
        q((21.4, 25.4, 11.5), (10.15, 25.4, 11.5), (top, 18.75, ridge), (21.4, 18.75, ridge))
        for i in range(4):
            y, z = -6.2+i*4.6, 14.9
            x0, x1 = (peak-z)/slope, (peak-z-1.7)/slope
            pts = [(s*(x0+.02), y-1.05*s, z), (s*(x0+.02), y+1.05*s, z), (s*(x0+.25), y, z+1.7)]
            m.tri(*pts, MOULD)
            for a, b in ((0, 2), (2, 1)):
                m.tri(pts[a], pts[b], (s*x1, y, z+1.7), ROOF)
    m.beam((0, -11, peak), (0, 26, peak), .17, "b06a50", 4)

    # Raised copings on the four end gables.
    extrude(m, [(-10.3, 11.3), (10.3, 11.3), (10.3, 12.2), (0, 21.3), (-10.3, 12.2)],
            -11.5, -11, STONE, lambda u, v, z: (u, v, z))
    extrude(m, [(-10.2, 11.3), (10.2, 11.3), (10.2, 12.1), (0, 21.2), (-10.2, 12.1)],
            -26.2, -25.4, STONE, lambda u, v, z: (-u, -v, z))
    for s in (-1, 1):
        extrude(m, [(-6.75, 0), (6.75, 0), (6.75, 12.2), (0, 18.1), (-6.75, 12.2)],
                -21.9, -21.3, STONE, lambda u, v, z, s=s: (-s*v, 18.75+s*u, z), skip=(0,))
        if m.detail:
            for d in (-1, 1):
                m.beam((s*21.6, 18.75+d*6.85, 12.2), (s*21.6, 18.75, 18.2), .2, TRIM, 4)
                m.box(s*21.6, 18.75+d*6.5, 0, 1.1, .8, 10.6, STONE, bottom=False)
    if m.detail:
        for d in (-1, 1):
            m.beam((d*10.3, 25.9, 12.1), (0, 25.9, 21.3), .2, TRIM, 4)

    lamps = {(1, 1), (1, 4), (-1, 0), (-1, 3)}
    for s in (-1, 1):
        w = m.wall((9.7, -12), (9.7, 12.5)) if s > 0 else m.wall((-9.7, 12.5), (-9.7, -12))
        for i in range(5):
            c = w.length*(i+.5)/5
            lancet(m, w, c, 6.4, 1.7, 4.2, WARM if (s, i) in lamps else DARK, bars=2)
            lancet(m, w, c, 1.4, 1.5, 2.7, WARM if (s, i) == (1, 2) else DARK)
            if i:
                b = w.length*i/5
                w.box(b, 0, .65, .9, 6.2, STONE)
                if m.detail:
                    w.box(b, 6.2, .55, .55, 3.6, STONE)
        for front in (True, False):
            y = 12.5 if front else 25
            a, b = sorted((s*9.7, s*21.3), reverse=not front)
            w = m.wall((a, y), (b, y))
            for i, c in enumerate((.17, .5, .83)):
                big = i == 1
                on = (i == 1) == (s > 0) and front and i != 2
                lancet(m, w, w.length*c, 6.4, 2 if big else 1.25, 4.1 if big else 3.6, WARM if on else DARK, bars=2)
                if big and front:
                    lancet(m, w, w.length*c, .1, 1.9, 3.7, DOOR, frame=.32)
                else:
                    lancet(m, w, w.length*c, 1.3, 1.7, 2.7, DARK)
            for c in (.335, .665):
                w.box(w.length*c, 0, .6, .7, 8.6, STONE)
        end = m.wall((21.9, 12.1), (21.9, 25.4)) if s > 0 else m.wall((-21.9, 25.4), (-21.9, 12.1))
        lancet(m, end, end.length/2, 6.6, 3, 6.6, DARK if s > 0 else WARM, bars=3)
        for c in (.25, .75):
            lancet(m, end, end.length*c, 1.3, 1.7, 2.8, DARK)
        lancet(m, end, end.length/2, .1, 1.9, 3.7, DOOR, frame=.3)
    back = m.wall((10.2, 26.2), (-10.2, 26.2))
    lancet(m, back, 10.2, 17.3, .9, 2, DARK)


def apse(m):
    low = [(9.2, 26), (9.2, 32), (4.5, 37.95), (-4.5, 37.95), (-9.2, 32), (-9.2, 26)]
    high = [(6, 26), (6, 30.6), (2.9, 34.4), (-2.9, 34.4), (-6, 30.6), (-6, 26)]
    for ring, z0, z1 in ((low, 0, 4.6), (high, 6.4, 11.2)):
        for a, b in zip(ring, ring[1:]):
            m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), STONE)

    def grow(ring, k):
        return [(x*k, 26+(y-26)*k) for x, y in ring]
    outer, inner = grow(low, 1.03), high
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*a, 4.6), (*b, 4.6), (*d, 6.6), (*c, 6.6), ROOF)
    eave = grow(high, 1.07)
    tip = (0, 30.2, 15.9)
    hub = (0, 26, 15.9)
    m.quad((*eave[0], 11.2), (*eave[1], 11.2), tip, hub, ROOF)
    m.quad((*eave[4], 11.2), (*eave[5], 11.2), hub, tip, ROOF)
    for i in (1, 2, 3):
        m.tri((*eave[i], 11.2), (*eave[i+1], 11.2), tip, ROOF)
    for i, (a, b) in enumerate(zip(low, low[1:])):
        w = m.wall(a, b)
        for c in ((.5,) if i in (0, 4) else (.28, .72)):
            lancet(m, w, w.length*c, 1.3, 1.6, 2.6, WARM if i == 3 and c < .5 else DARK, bars=2)
    for i, (a, b) in enumerate(zip(high, high[1:])):
        w = m.wall(a, b)
        lancet(m, w, w.length/2, 7, 2.1, 3.7, WARM if i in (1, 2) else DARK, bars=3)
    if m.detail:
        for ring, z in ((low, 4.35), (high, 10.9)):
            for a, b in zip(ring, ring[1:]):
                w = m.wall(a, b)
                w.box(w.length/2, z, w.length, .4, .25, MOULD)


def octagon(m, x, y, apothem, z, top, tint=STONE):
    ring = circle(x, y, apothem/cos(pi/8), 8, pi/8)
    m.prism(ring, z, top, tint, cap=DECK)
    return ring


def front(m):
    # Outer bays stand a little behind the three central bays.
    for s in (-1, 1):
        m.box(s*8.75, -15.15, 0, 4, 6.3, 12.4, STONE, top=DECK, bottom=False)
    m.box(0, -15.15, 0, 13.6, 8.3, 12.4, STONE, top=DECK, bottom=False)
    face = m.wall((-6.8, -19.3), (6.8, -19.3))
    for x, z, w, h, tint in ((-4.7, 7, 2.3, 4.2, WARM), (4.7, 7, 2.3, 4.2, DARK),
                             (-1.15, 7.4, 1.35, 3.7, DARK), (1.15, 7.4, 1.35, 3.7, WARM)):
        lancet(m, face, 6.8+x, z, w, h, tint, bars=3 if w > 2 else 2)
    for x in (-4.7, 0, 4.7):
        lancet(m, face, 6.8+x, .15, 2.8 if x == 0 else 2, 4.5 if x == 0 else 3.9, DOOR, frame=.35)
        if m.detail and x:
            lancet(m, face, 6.8+x, 2.55, 1.7, 1.35, DARK, out=.13, frame=0)
    for s in (-1, 1):
        for w, mid in ((m.wall(*sorted(((s*6.8, -18.3), (s*10.75, -18.3)))), 1.975),
                       (m.wall((10.75, -18.3), (10.75, -12)) if s > 0 else m.wall((-10.75, -12), (-10.75, -18.3)), 3.15)):
            if mid < 2:
                mid += s*.15
            for d in (-.75, .75):
                lancet(m, w, mid+d, 6.8, .95, 4.3, WARM if (s > 0) == (d > 0) and mid > 3 else DARK)
            lancet(m, w, mid, 1.3, 1.9, 3.2, DARK, bars=3)
            if m.detail:
                for d in (-.55, .55):
                    w.panel(mid+d, 5.35, .55, .75, TILE, .05)
        if m.detail:
            for d in (-.6, .6):
                face.panel(6.8+s*4.7+d, 5.3, .55, .75, TILE, .05)

    # Polygonal piers, cornice, pierced parapet and crocketed finials.
    posts = [(s*x, y, r) for s in (-1, 1) for x, y, r in
             ((2.6, -19.35, .5), (6.8, -19.2, .72), (10.6, -18.15, .6), (10.6, -12.2, .5))]
    for x, y, r in posts:
        m.column(x, y, 0, r, 12.5, STONE, 8 if m.detail else 5, cap=False, phase=pi/8)
        m.column(x, y, 12.3, r*1.2, 1.4, TRIM, 8 if m.detail else 5, phase=pi/8)
        pinnacle(m, x, y, 13.7, r*.82, 2.3)
        if m.detail:
            m.column(x, y, 0, r*1.22, .8, PLINTH, 8, phase=pi/8)
    top = [((-10.7, -12.2), (-10.7, -18.3)), ((-10.7, -18.3), (-6.8, -18.3)), ((-6.8, -19.3), (6.8, -19.3)),
           ((6.8, -18.3), (10.7, -18.3)), ((10.7, -18.3), (10.7, -12.2))]
    for a, b in top:
        w = m.wall(a, b)
        w.box(w.length/2, 12.05, w.length, .55, .35, MOULD)
        if m.detail:
            n = round(w.length/.75)
            for i in range(n):
                w.box(w.length*(i+.5)/n, 11.65, .28, .4, .4, TRIM)
        balustrade(m, a, b, 12.4)

    # Belfries on the outer bays.
    for s in (-1, 1):
        x, y = s*8.55, -15.3
        ring = octagon(m, x, y, 1.95, 12.4, 17)
        for i, (a, b) in enumerate(edges(ring)):
            louvres(m, m.wall(a, b), hypot(a[0]-b[0], a[1]-b[1])/2, 13.5, .95, 2.75)
        crown(m, x, y, 1.95, 17, .9, .2, 1.35)
        m.column(x, y, 17.15, 1.75, 2.2, TRIM, 8, upper=.06, phase=pi/8)
        cross(m, x, y, 19.2, 1.1)


def crown(m, x, y, apothem, z, rail, r, h):
    """An octagonal cornice with a balustrade and eight finials."""
    k = 1/cos(pi/8)
    m.column(x, y, z-.3, apothem*k+.22, .35, MOULD, 8, phase=pi/8, cap=DECK)
    ring = circle(x, y, (apothem+.05)*k, 8, pi/8)
    for a, b in edges(ring):
        balustrade(m, a, b, z+.05, rail)
    for a in ring:
        pinnacle(m, *a, z+.05, r, rail+h)


def tower(m):
    x, y, a = 0, -14.6, 3.4
    ring = octagon(m, x, y, a, 12.4, 23.2)
    for i, (p, q) in enumerate(edges(ring)):
        w = m.wall(p, q)
        c = w.length/2
        louvres(m, w, c, 17.1, 1.55, 4.4)
        w.panel(c, 14, 1.75, 2.75, MOULD, .045)
        w.panel(c, 14.15, 1.45, 2.4, WARM if i in (1, 5, 6) else DARK, .09)
        if m.detail:
            w.box(c, 14.15, .1, .08, 2.4, MOULD, .11)
            w.box(c, 16.75, 2, .3, .18, TRIM, .05)
            for j in range(4):
                w.box(w.length*(j+.5)/4, 22.35, .26, .3, .5, TRIM, .05)
    for p in ring:
        m.column(*p, 12.4, .3, 10.8, STONE, 6 if m.detail else 4, cap=False)
    crown(m, x, y, a, 23.3, 1.25, .27, 1.35)
    n = 16 if m.detail else 12
    m.lathe(x, y, [(3.12, 23.4), (3.15, 24.6), (3.02, 25.7), (2.62, 27), (1.95, 28.1), (1.1, 28.75), (.95, 28.9)], DOME, n)
    if m.detail:
        for i in range(8):
            t = pi/8+i*pi/4
            pts = [(x+r*cos(t), y+r*sin(t), z) for r, z in ((3.15, 24.6), (3.03, 25.7), (2.63, 27), (1.96, 28.1), (1.1, 28.8))]
            m.rail(pts, .06, DOME, 3)
    m.column(x, y, 28.75, .8, 1.75, LOUVRE, 8, phase=pi/8, cap=False)
    for px, py in circle(x, y, .85, 8, pi/8):
        m.box(px, py, 28.75, .16, .16, 1.75, TRIM, top=False, bottom=False)
    m.column(x, y, 30.5, 1.2, .22, DOME, 8, phase=pi/8)
    m.column(x, y, 30.72, 1.2, .8, DOME, 8, upper=.12, phase=pi/8)
    cross(m, x, y, 31.45, 2.05)


def porch(m):
    # Open carriage porch with one arch per side and a solid link to the front.
    n, s = -19.3, -28.2
    arched(m, (-5.5, s), (5.5, s), 5.5, 3.1, 3.05, 5.75, 0, 6.6, .9)
    arched(m, (5.5, s), (5.5, n), 3.6, 2.05, 3.05, 5.5, 0, 6.6, .7)
    arched(m, (-5.5, n), (-5.5, s), 5.3, 2.05, 3.05, 5.5, 0, 6.6, .7)
    m.box(0, (n+s)/2, 6.25, 11, n-s, .4, STONE, top=DECK)
    m.box(0, (n+s)/2, .02, 9.6, n-s-.8, .1, "cfc6b6", bottom=False)
    for side in (-1, 1):
        for y, r in ((s+.35, 1.05), (n-2.2, .55)):
            m.column(side*5.05, y, 0, r, 7.9, STONE, 8 if m.detail else 5, cap=TRIM, phase=pi/8)
            if m.detail:
                m.column(side*5.05, y, 0, r*1.12, .8, PLINTH, 8, phase=pi/8)
                m.column(side*5.05, y, 6.4, r*1.13, .3, MOULD, 8, phase=pi/8)
            pinnacle(m, side*5.05, y, 7.9, .42, 1.2)
        balustrade(m, *(((5.4, s+.8), (5.4, n)) if side > 0 else ((-5.4, n), (-5.4, s+.8))), 6.65, 1.1)
        balustrade(m, *sorted(((side*4.4, s+.15), (side*2.1, s+.15))), 6.65, 1.1)
        if m.detail:
            for x in (3.35, 3.8):
                m.column(side*x, s+.1, 0, .2, 2.9, TRIM, 8)
            m.box(side*3.6, s+.1, 2.85, 1, .55, .3, TRIM)
    # Three canopied niches are kept blank.
    m.box(0, s+.75, 6.65, 4.3, .4, 2.5, STONE)
    for x in (-1.4, 0, 1.4):
        w = m.wall((x-.7, s+.55), (x+.7, s+.55))
        lancet(m, w, .7, 6.95, 1, 2, MOULD, frame=0)
        m.box(x, s+.4, 8.95, 1.35, .8, .5 if x else .75, TRIM)
    if m.detail:
        for x in (-2.1, -.7, .7, 2.1):
            m.box(x, s+.4, 6.65, .16, .5, 2.4, TRIM)
    m.box(0, -24, 6.13, .7, .7, .12, warm("ffd9a0"), top=False)


def stair(m):
    """The exterior spiral stair behind the north-east belfry."""
    x, y = 11.35, -9.7
    m.column(x, y, 0, .1, 9.2, "c9c4ba", 6)
    if m.detail:
        path = [(x+1.05*cos(i*pi/5), y+1.05*sin(i*pi/5), .3+i*.29) for i in range(28)]
        for a, b in zip(path, path[1:]):
            m.quad((x, y, a[2]), a, b, (x, y, b[2]), "bdb7ab")
            m.quad((x, y, b[2]), b, a, (x, y, a[2]), "bdb7ab")
        m.rail([(a, b, z+.95) for a, b, z in path], .05, "c9c4ba", 3)


def build(m):
    for part in (body, apse, front, tower, porch, stair):
        part(m)
