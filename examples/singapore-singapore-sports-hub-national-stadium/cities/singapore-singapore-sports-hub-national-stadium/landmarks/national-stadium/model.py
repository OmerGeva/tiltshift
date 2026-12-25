"""National Stadium, Kallang, Singapore. Drawn with its moving roof parked open.

Local +X runs along the pitch, away from the city. The dome opens to the river
at -X. One spherical cap carries the cladding, ribs, trusses and moving halves.
"""
from math import asin, cos, hypot, pi, sin, sqrt, tau
from art import circle, glass, lit, metal, seats, standing_seam, turf, warm

HALF = 44.0        # half width of the fixed opening
BACK = 72.0        # inland end of the opening
EDGE, SPRING, TOP = 155.0, 11.0, 80.0
R = (EDGE**2+(TOP-SPRING)**2)/(2*(TOP-SPRING))
MOUTH = pi-asin(HALF/EDGE)
CORNER = asin(HALF/EDGE)+.32

PLACE = dict(
    name="National Stadium", at=[103.8743704, 1.3044698], angle=42,
    group="attraction", view=[-12, 0, 22, 17.05, 56, 78], detail=150, anchor=[0, 0, 84],
    replace=[circle(0, 0, 154.5, 48)],
    lot=dict(ground=circle(0, 0, 156.2, 64), surface="plaza"),
)

ROOF = standing_seam("98a0a4")
MOVER = standing_seam("c6ccce")
RIB = metal("cfd8dd")
LOUVRE = metal("dfe1dd")
STEEL = metal("dfe4e6")
SHADE = metal("4b5459")
SOFFIT = metal("798388")
BASE = [metal("40403f"), metal("4d4b48"), metal("363839")]
CONCRETE = "b9b8b1"
GLASS = glass("3b4a53")
PANEL = metal("8c9498")
RED, WINE, WHITE = seats("b53a35"), seats("a2322f"), seats("ddd3cc")


def rise(x, y, up=0.0):
    return TOP-R+sqrt(max(0, R*R-x*x-y*y))+up


def on(x, y, up=0.0):
    return (x, y, rise(x, y, up))


def face(m, a, b, c, d, tint, up=True):
    """A quad that looks up, or down, whichever order its corners arrive in."""
    n = (c[0]-a[0])*(d[1]-b[1])-(c[1]-a[1])*(d[0]-b[0])
    pts = (a, b, c, d) if (n > 0) == up else (d, c, b, a)
    for t in ((0, 1, 2), (0, 2, 3)):
        p, q, r = (pts[i] for i in t)
        if min(hypot(p[0]-q[0], p[1]-q[1]), hypot(q[0]-r[0], q[1]-r[1]), hypot(p[0]-r[0], p[1]-r[1])) > .02:
            m.tri(p, q, r, tint)


def lip(t):
    """The opening's outline, matched to a point on the round eave."""
    a = abs(t)
    if a <= CORNER:
        return BACK, HALF*t/CORNER
    f = (cos(CORNER)-cos(a))/(cos(CORNER)-cos(MOUTH))
    return BACK+(EDGE*cos(MOUTH)-BACK)*f, HALF if t > 0 else -HALF


def loft(t, s):
    x, y = EDGE*cos(t), EDGE*sin(t)
    u, v = lip(t)
    return x+(u-x)*s, y+(v-y)*s


BAYS = 22


def hem(t):
    """Solid cladding stops in a scallop above each open bay of louvres."""
    return .17+.1*abs(sin((t+MOUTH)/(2*MOUTH)*BAYS*pi))


def shell(m):
    n = BAYS*(4 if m.detail else 2)
    ts = [-MOUTH+2*MOUTH*i/n for i in range(n+1)]
    steps = 4 if m.detail else 3
    for t, u in zip(ts, ts[1:]):
        for j in range(steps):
            def at(k, e):
                h = hem(k)
                return on(*loft(k, h+(1-h)*e))
            face(m, at(t, j/steps), at(u, j/steps), at(u, (j+1)/steps), at(t, (j+1)/steps), ROOF)
    # Dark air behind the louvres, and the underside seen through the opening.
    us = ts[::4 if m.detail else 2]
    for t, u in zip(us, us[1:]):
        face(m, on(*loft(t, 0), -2.4), on(*loft(u, 0), -2.4), on(*loft(u, .3), -2.4), on(*loft(t, .3), -2.4), SHADE)
        for a, b in ((.02, .5), (.5, 1)):
            face(m, on(*loft(t, a), -3.1), on(*loft(u, a), -3.1), on(*loft(u, b), -3.1), on(*loft(t, b), -3.1), SOFFIT, False)
    # White blades step up the open part of every bay.
    rows = 6 if m.detail else 3
    ws = ts[::2] if m.detail else ts
    for j in range(rows):
        s = .008+.225*j/rows
        d = .021 if m.detail else .038
        for t, u in zip(ws, ws[1:]):
            k = (t+u)/2
            if s > hem(k)+.02:
                continue
            face(m, on(*loft(t, s), -.7), on(*loft(u, s), -.7), on(*loft(u, s+d), -.2), on(*loft(t, s+d), -.2), LOUVRE)


def ribbon(m, path, width, tint, up):
    """A shallow raised strap over the dome."""
    sides = []
    for i, (x, y) in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = width/2/hypot(dx, dy)
        sides.append((on(x-dy*k, y+dx*k, up), on(x+dy*k, y-dx*k, up)))
    for (a, b), (c, d) in zip(sides, sides[1:]):
        face(m, a, b, d, c, tint)


def rib(foot, way, steps):
    """A strap that leans as it climbs, and ends where it meets the opening."""
    def at(s):
        r, t = EDGE*(1-.74*s), foot+way*(.5*s+.55*s*s)
        return r*cos(t), r*sin(t)

    def clear(s):
        x, y = at(s)
        return x > BACK+.6 or abs(y) > HALF+.6

    low, high = 0., 1.
    if not clear(.03):
        return []
    for i in range(1, 101):
        if not clear(i/100):
            low, high = (i-1)/100, i/100
            break
    for _ in range(12):
        mid = (low+high)/2
        low, high = (mid, high) if clear(mid) else (low, mid)
    n = max(1, round(steps*low/.7))
    return [at(low*j/n) for j in range(n+1)]


def ribs(m):
    """Two families of ribs fan from each foot and cross over the bays."""
    for i in range(BAYS+1):
        for way in (-1, 1):
            path = rib(-MOUTH+.012+(2*MOUTH-.024)*i/BAYS, way, 9 if m.detail else 5)
            if len(path) > 1:
                ribbon(m, path, 2.3 if m.detail else 2.7, RIB, .75)
    n = 56 if m.detail else 28
    ribbon(m, [loft(-MOUTH+2*MOUTH*i/n, .99) for i in range(n+1)], 1.7, RIB, .62)


def truss(m, path, depth, r):
    """A two-chord arch. Diagonals only close up."""
    low = [(x, y, z-depth) for x, y, z in path]
    n = 4 if m.detail else 3
    m.rail(path, r, STEEL, n)
    m.rail(low, r, STEEL, n)
    if m.detail:
        for i in range(len(path)-1):
            a, b = (path[i], low[i+1]) if i % 2 else (low[i], path[i+1])
            m.beam(a, b, r*.6, STEEL, 3)


def trusses(m):
    n = 22 if m.detail else 11
    for side in (-1, 1):
        x0 = EDGE*cos(MOUTH)
        truss(m, [on(x0+(BACK-x0)*i/n, side*(HALF-.8), -.5) for i in range(n+1)], 4.2, .75)
    n = 12 if m.detail else 6
    for x in (-52, 10):
        truss(m, [on(x, -HALF+2*HALF*i/n, 2.35) for i in range(n+1)], 4.4, .62)
    truss(m, [on(BACK-.8, -HALF+2*HALF*i/n, -.5) for i in range(n+1)], 4.2, .75)


def movers(m):
    """Two translucent halves, parked over the fixed roof on either flank."""
    nx, ny = (12, 5) if m.detail else (8, 3)
    for side in (-1, 1):
        def at(i, j, up=3.6):
            v = j/ny
            w = -115+13*v*v
            e = 75-9*v*v
            return on(w+(e-w)*i/nx, side*(45.2+43*v), up)
        for i in range(nx):
            for j in range(ny):
                face(m, at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1), MOVER)
        outline = ([(i, 0) for i in range(nx)]+[(nx, j) for j in range(ny)] +
                   [(i, ny) for i in range(nx, 0, -1)]+[(0, j) for j in range(ny, 0, -1)])
        for p, q in zip(outline, outline[1:]+outline[:1]):
            a, b, c, d = at(*p, 1.2), at(*q, 1.2), at(*q), at(*p)
            m.quad(*((a, b, c, d) if side > 0 else (b, a, d, c)), STEEL)
        if m.detail:
            for i in range(1, nx):
                for j in range(ny):
                    a, b = at(i, j, 3.72), at(i, j+1, 3.72)
                    face(m, (a[0]-.3, *a[1:]), (a[0]+.3, *a[1:]), (b[0]+.3, *b[1:]), (b[0]-.3, *b[1:]), PANEL)


def oval(a, b, n):
    return [(a*cos(tau*i/n), b*sin(tau*i/n)) for i in range(n)]


def bowl(m):
    m.cap(oval(72, 53, 32), .55, "a9503f")
    m.cap([(-54, -35), (54, -35), (54, 35), (-54, 35)], .7, turf("5f9b4b"))
    if m.detail:
        for x, y, w, d in ((0, 34, 105, .5), (0, -34, 105, .5), (-52.5, 0, .5, 68), (52.5, 0, .5, 68), (0, 0, .5, 68)):
            m.cap([(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)], .8, "eef0e8")
        ring = circle(0, 0, 9.15, 20)
        for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
            m.quad((a, b, .8), (c, d, .8), (c*.95, d*.95, .8), (a*.95, b*.95, .8), "eef0e8")
    n = 60 if m.detail else 40
    tiers = [(72, 53, 3, 88, 68, 11), (89, 69, 14, 101, 82, 22), (102, 83, 25, 114, 98, 34)]
    for k, (a, b, z, c, d, top) in enumerate(tiers):
        near, far = oval(a, b, n), oval(c, d, n)
        for i in range(n):
            j = (i+1) % n
            # The upper tiers stop at the river end, which frames the skyline.
            if k and cos(tau*(i+.5)/n) < -.84:
                if k == 1:
                    deck = circle(0, 0, 113, n)
                    m.quad((*near[i], 11), (*near[j], 11), (*deck[j], 7), (*deck[i], 7), CONCRETE)
                continue
            rows = 3 if m.detail else 1
            for q in range(rows):
                def at(p, r, f):
                    return p[0]+(r[0]-p[0])*f, p[1]+(r[1]-p[1])*f, z+(top-z)*f
                code = (i*7+q*5+k*3+i*q) % 13
                tint = (WHITE if code in (2, 7) else WINE if code % 3 == 0 else RED) if m.detail else RED
                m.quad(at(near[i], far[i], q/rows), at(near[j], far[j], q/rows),
                       at(near[j], far[j], (q+1)/rows), at(near[i], far[i], (q+1)/rows), tint)
            low = .55 if k == 0 else tiers[k-1][5]
            m.quad((*near[j], low), (*near[i], low), (*near[i], z), (*near[j], z), CONCRETE)
            if k == 2:
                m.quad((*far[i], SPRING), (*far[j], SPRING), (*far[j], top), (*far[i], top), CONCRETE)
    # Unlit replay screen above the inland stand.
    m.box(97, 0, 35, 1.4, 25, 9, metal("20272b"))


def podium(m):
    n = 88 if m.detail else 44
    ring = circle(0, 0, 151.5, n)
    for i, w in enumerate(m.walls(ring)):
        t = tau*(i+.5)/n
        front = cos(t) < cos(MOUTH)
        top = 7.0 if front else SPRING-.4
        if front:
            w.panel(w.length/2, 0, w.length, top, GLASS, 0)
            if m.detail:
                w.box(w.length/2, 0, .9, .9, top, STEEL, .7)
            continue
        bands = 4 if m.detail else 1
        for j in range(bands):
            w.panel(w.length/2, top*j/bands, w.length, top/bands, BASE[(i*5+j*7+i*j) % 3 if m.detail else 0], 0)
        cell = i if not m.detail else i//2
        if cell % 7 in (1, 4) and (not m.detail or i % 2 == 0):
            w.panel(w.length/2, .4, 4.2, 3.1, warm("c79c68"), .12)
    # Terrace on the podium roof, seen between the wall and the feet of the dome.
    outer, inner = circle(0, 0, 155.2, 44), circle(0, 0, 113, 44)
    for i in range(44):
        j = (i+1) % 44
        front = cos(tau*(i+.5)/44) < cos(MOUTH)+.012
        z = 7.0 if front else SPRING-.4
        m.quad((*outer[i], z), (*outer[j], z), (*inner[j], z), (*inner[i], z), CONCRETE)
        m.quad((*outer[i], z-1), (*outer[j], z-1), (*outer[j], z), (*outer[i], z), LOUVRE if front else BASE[1])
        m.quad((*outer[j], z-1), (*outer[i], z-1), (*(p*.976 for p in outer[i]), z-1), (*(p*.976 for p in outer[j]), z-1), SHADE)
    # Blank entrance panel. Its lettering is left out.
    m.box(-143, 17, 7, 2.2, 30, 10.5, PANEL)
    for side in (-1, 1):
        m.box(-134, side*30, 7, 9, 13, 1.1, "5d8a4c")


def build(m):
    podium(m)
    bowl(m)
    shell(m)
    ribs(m)
    trusses(m)
    movers(m)
    for x in (-40, 0, 40):
        for side in (-1, 1):
            m.light(x, side*22, 1, 27, "fff0d2")
            if m.detail:
                m.box(x, side*(HALF-2.2), rise(x, HALF)-6.4, 6, .6, .7, lit("fff0cf"))
    for i in range(9):
        t = pi+(i-4)*.5
        m.light(154*cos(t), 154*sin(t), 2, 11, "ffc98c")
