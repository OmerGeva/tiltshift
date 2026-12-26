"""Cloud Forest conservatory. A tall glass shell under eleven fanned white ribs.

Local +Y faces Marina Reservoir. Ribs rise steeply from the water side, then
run down a long slope to closely spaced feet on the garden side.
"""
from math import cos, hypot, pi, sin, sqrt, tau

from art import glass, metal, warm

A, B = 54, 43       # half axes, estimated so the ellipse matches the published 7,300 m2
TOP = 58            # published height, to the crown of the tallest rib
CROWN = .3          # share of each rib's run between the water-side foot and its crown
LIFT = 2.1          # ribs stand clear of the glass


def oval(k, n=40):
    return [(k*A*cos(tau*i/n), k*B*sin(tau*i/n)) for i in range(n)]


def pad(d, n=40):
    return [((A+d)*cos(tau*i/n), (B+d)*sin(tau*i/n)) for i in range(n)]


PLACE = dict(
    name="Cloud Forest", at=[103.86601, 1.28387], angle=-28, group="attraction",
    view=[0, 0, 22, 18.1, 62, 158], detail=52,
    replace=[[[round(x, 2), round(y, 2)] for x, y in oval(1, 28)]],
    lot=dict(ground=[[round(x, 2), round(y, 2)] for x, y in pad(5)], surface="plaza"),
)

WHITE = metal("f3f4f1")
STEEL = metal("c3ccce")


def height(u):
    k = (u-.1)/(1.1 if u < .1 else .9)
    return max(0, 1-abs(k)**2.3)**.72


def shell(u, v, top):
    """Point on the glass. u runs along the shore, v from water to garden."""
    north = pi*(1-u)/2
    south = pi*1.5+pi/2*(.55*u+.45*u**3)
    x0, y0, x1, y1 = A*cos(north), B*sin(north), A*cos(south), B*sin(south)
    # Crowd samples towards the steep side.
    s = v**1.45
    if s < CROWN:
        z = (1-(1-s/CROWN)**2)**.68
    else:
        z = 1-((s-CROWN)/(1-CROWN))**1.7
    return x0+(x1-x0)*s, y0+(y1-y0)*s, top*height(u)*max(0, z)


def unit(p):
    r = sqrt(sum(q*q for q in p)) or 1
    return tuple(q/r for q in p)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def frame(u, v, top):
    e = .004
    p, q = shell(u, max(0, v-e), top), shell(u, min(1, v+e), top)
    r, s = shell(u-e, v, top), shell(u+e, v, top)
    along = unit([b-a for a, b in zip(p, q)])
    out = unit(cross(along, [b-a for a, b in zip(r, s)]))
    if out[2] < 0:
        out = tuple(-c for c in out)
    return shell(u, v, top), along, out


def rib(m, u, top, n):
    """A tapering blade on struts, carried to the ground at both feet."""
    path = []
    for i in range(n+1):
        v = .012+.976*i/n
        p, along, out = frame(u, v, top)
        size = .52+.48*sin(pi*i/n)
        c = tuple(a+b*LIFT for a, b in zip(p, out))
        path.append((c, unit(cross(out, along)), out, 1.12*size, .75*size))
        if m.detail and i % 3 == 1 and p[2] > 3:
            m.wire(p, c, .11, STEEL)
    for end, step in ((0, 1), (-1, -2)):
        c, side, out, w, d = path[end]
        q = path[step][0]
        fall = max(.15, (q[2]-c[2])/hypot(q[0]-c[0], q[1]-c[1]))
        run = c[2]/fall/hypot(q[0]-c[0], q[1]-c[1])
        run = min(run, 2.5/hypot(q[0]-c[0], q[1]-c[1]))
        foot = (c[0]-(q[0]-c[0])*run, c[1]-(q[1]-c[1])*run, 0)
        path.insert(0 if end == 0 else len(path), (foot, side, out, w*.8, d*.8))
    rings = [[tuple(p+a*w*i+b*d*j for p, a, b in zip(c, side, out))
              for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
             for c, side, out, w, d in path]
    for a, b in zip(rings, rings[1:]):
        for i in range(4):
            j = (i+1) % 4
            m.quad(a[i], b[i], b[j], a[j], WHITE)
    return max(p[2] for r in rings for p in r)


def pane(i, j, nu, nv):
    """Blue-green glass with small tonal shifts and a few lit bays by the planted tower."""
    u, v = (i+.5)/nu, (j+.5)/nv
    pick = (i*37+j*61+i*j*7) % 29
    if .3 < u < .78 and .12 < v < .8 and pick < 2:
        return warm("6f9c94")
    return glass(("447f88", "4b8890", "3f7882", "518d93")[(i*5+j*3+i*j) % 4])


def plinth(m):
    ring, inner = pad(.6), oval(.97)
    m.prism(ring, 0, .75, "d9d9d2", cap=False)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], .75), (*ring[j], .75), (*inner[j], .75), (*inner[i], .75), "d9d9d2")


def build(m):
    us = [-.88+1.79*i/10 for i in range(11)]
    n = 22 if m.detail else 13
    # Settle the glass so the highest rib edge is exactly the published height.
    top = 55.
    for _ in range(3):
        probe = type(m)(False)
        top += TOP-max(rib(probe, u, top, 22) for u in us)
    for u in us:
        rib(m, u, top, n)
    nu, nv = 36, 20  # Same panes, and so the same lit bays, at both scales.
    grid = [[shell(-1+2*i/nu, j/nv, top) for j in range(nv+1)] for i in range(nu+1)]
    grid = [[(x, y, max(z, .76)) for x, y, z in row] for row in grid]
    for i in range(nu):
        for j in range(nv):
            m.quad(grid[i][j], grid[i][j+1], grid[i+1][j+1], grid[i+1][j], pane(i, j, nu, nv))
    if m.detail:
        for i in range(1, nu):
            for j in range(nv):
                m.wire(grid[i][j], grid[i][j+1], .07, STEEL)
        for j in range(1, nv):
            for i in range(nu):
                m.wire(grid[i][j], grid[i+1][j], .07, STEEL)
    plinth(m)
