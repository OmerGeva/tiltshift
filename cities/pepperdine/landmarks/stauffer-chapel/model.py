"""Stauffer Chapel, Pepperdine University, Malibu.

Local axes: +X runs along the nave to the ocean window (southeast), -X is the
entrance front (northwest). Heights in the profile are above the level terrace.
Measured values come from USGS lidar. See source.json for the estimates.
"""
from math import cos, pi, sin
from art import glass, leaf, metal, pavement, window

PLACE = dict(name="Stauffer Chapel", at=[-118.70622120, 34.03792293], angle=-44.9,
             group="attraction", view=[0, 0, 6.5, 20.0, 60, 108], detail=60,
             anchor=[0, 0, 21.2], replace=[])

F = 2.1          # surveyed terrace above the 32 m map ground at the anchor
END = 12.17      # half length of the vault
GLASS = (-11.33, 11.27)
SPRING, HALF, CROWN = 6., 4.28, 10.3
PITCH = 1.2      # horizontal glazing bars
BAYS = (-5.5, 0, 5.47)

SHELL = "f4f1ea"
RIM = "dcd6c9"
SOFFIT = "cfc7b8"
WALL = "ebe6db"
GRASS = leaf("8cb572")
BAR = "4b4541"
BRONZE = metal("6f665c")
DARK = ("26323b", "2b3040", "2d3a3c", "35303b", "28363f")
ROOM = ("50657f", "80694a", "4a6f6d", "6b5875")

# Outer shell, (half width, height), read from the survey cross section.
SECTION = [(5.5, 0), (5.5, 5.4), (5.4, 6.3), (5.2, 7.1), (4.92, 7.9), (4.6, 8.5),
           (4.2, 9.15), (3.7, 9.72), (3.1, 10.22), (2.5, 10.6), (1.75, 10.94),
           (.95, 11.16), (0, 11.25)]
COARSE = (0, 1, 3, 5, 7, 9, 11, 12)


def outer(detail):
    half = SECTION if detail else [SECTION[i] for i in COARSE]
    return half + [(-y, z) for y, z in half[-2::-1]]


def opening(n):
    """The arch around the glass has the same number of points as the shell."""
    k = n-2
    return ([(HALF, 0)] + [(HALF*cos(pi*i/(k-1)), SPRING+(CROWN-SPRING)*sin(pi*i/(k-1)))
                           for i in range(k)] + [(-HALF, 0)])


def clip(poly, axis, limit, keep):
    """One edge of a convex polygon clip. keep is +1 above or -1 below."""
    out = []
    for i, p in enumerate(poly):
        q = poly[i-1]
        a, b = keep*(q[axis]-limit), keep*(p[axis]-limit)
        if a*b < 0:
            t = a/(a-b)
            out.append(tuple(u+t*(v-u) for u, v in zip(q, p)))
        if b >= 0:
            out.append(p)
    return out


def cell(poly, y0, y1, z0, z1):
    for args in ((0, y0, 1), (0, y1, -1), (1, z0, 1), (1, z1, -1)):
        poly = clip(poly, *args)
        if len(poly) < 3:
            return []
    return poly


def face(m, x, poly, side, tint):
    """Fill a counterclockwise (y,z) polygon looking along -X (side=1) or +X."""
    pts = [(x, y, F+z) for y, z in (poly if side > 0 else poly[::-1])]
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(pts[0], a, b, tint)


def end_wall(m, side, arch):
    x = GLASS[0] if side < 0 else GLASS[1]
    width = 2*HALF/5
    rows = [0, 1.15] + [1.15+PITCH*i for i in range(1, 8)]
    if not m.detail:
        face(m, x, arch, side, glass(DARK[0]))
    for i in range(5):
        for j, z in enumerate(rows):
            y = -HALF+i*width
            top = rows[j+1] if j+1 < len(rows) else CROWN+1
            poly = cell(arch, y+.04, y+width-.04, z+.04, top-.04)
            if not poly:
                continue
            seed = (i*5+j*7+i*j+(3 if side > 0 else 0)) % 17
            lit = seed in (2, 6, 9, 13)
            if side < 0 and i == 2 and j < 2:
                continue
            if lit:
                face(m, x+side*.03, poly, side, window(ROOM[(i+2*j) % 4]))
            elif m.detail:
                face(m, x+side*.03, poly, side, glass(DARK[(2*i+3*j) % 5]))
    if m.detail:
        face(m, x, arch, side, BAR)
    # Bronze bars, kept proud of the panes at close range.
    for i in range(1, 5):
        y = -HALF+i*width
        t = min(1, abs(y)/HALF)
        h = SPRING+(CROWN-SPRING)*(1-t*t)**.5
        m.box(x+side*.08, y, F, .16, .13, h, BRONZE, top=False, bottom=False)
    if m.detail:
        for z in rows[1:]:
            t = max(0, (z-SPRING)/(CROWN-SPRING))
            m.box(x+side*.07, 0, F+z-.05, .14, 2*HALF*(1-t*t)**.5, .1, BRONZE)
    if side < 0:
        for y in (-.42, .42):
            m.box(x-.1, y, F, .12, .8, 2.28, "6b5242")
            if m.detail:
                m.box(x-.19, y*.3, F+.95, .06, .05, .45, metal("c9b48c"))


def shell(m):
    out = outer(m.detail)
    arch = opening(len(out))
    for (a, b), (c, d) in zip(zip(out, out[1:]), zip(arch, arch[1:])):
        m.quad((-END, a[0], F+a[1]), (END, a[0], F+a[1]),
               (END, b[0], F+b[1]), (-END, b[0], F+b[1]), SHELL)
        for side in (-1, 1):
            x, g = side*END, GLASS[0] if side < 0 else GLASS[1]
            q = [(x, p[0], F+p[1]) for p in (c, a, b, d)]
            m.quad(*(q if side > 0 else q[::-1]), RIM)
            r = [(x, c[0], F+c[1]), (x, d[0], F+d[1]), (g, d[0], F+d[1]), (g, c[0], F+c[1])]
            m.quad(*(r if side > 0 else r[::-1]), SOFFIT)
    for side in (-1, 1):
        end_wall(m, side, arch)


def side_window(m, x, s, k):
    """A tall raised bay with an arched, recessed stained glass opening."""
    w, h, y0, y1 = 1.86, 8.3, 4.3, 5.85
    r, spring = .66, 7.15
    n = 8 if m.detail else 4
    def p(u, z, y=y1):
        return (x-s*u, s*y, F+z)
    # Roof, two cheeks and the front around the opening.
    m.quad(p(-w/2, h), p(w/2, h), p(w/2, h, y0), p(-w/2, h, y0), SHELL)
    m.quad(p(w/2, 0), p(w/2, 0, y0), p(w/2, h, y0), p(w/2, h), WALL)
    m.quad(p(-w/2, 0, y0), p(-w/2, 0), p(-w/2, h), p(-w/2, h, y0), WALL)
    for a, b in ((-w/2, -r), (r, w/2)):
        m.quad(p(a, 0), p(b, 0), p(b, h), p(a, h), WALL)
    curve = [(r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(curve, curve[1:]):
        m.quad(p(b, zb), p(a, za), p(a, h), p(b, h), WALL)
    back = y1-.32
    ring = [(r, 0)] + curve + [(-r, 0)]
    if m.detail:
        for (a, za), (b, zb) in zip(ring, ring[1:]):
            m.quad(p(a, za), p(b, zb), p(b, zb, back), p(a, za, back), SOFFIT)
    def pane(poly, y, tint):
        pts = [p(u, z, y) for u, z in poly]
        for a, b in zip(pts[1:], pts[2:]):
            m.tri(pts[0], a, b, tint)
    pane(ring, back, BAR if m.detail else glass(DARK[1]))
    for i, u in enumerate((-r, 0)):
        for j in range(7):
            z = PITCH*j
            poly = cell(ring, u+.045, u+r-.045, z+.05, z+PITCH-.05)
            if not poly:
                continue
            if (i*5+j*3+k*4) % 9 in (1, 5):
                pane(poly, back+.03, window(ROOM[(i+j+k) % 4]))
            elif m.detail:
                pane(poly, back+.03, glass(DARK[(i+2*j+k) % 5]))


def sides(m):
    for s in (-1, 1):
        # Low aisle ledges run between the taller window bays.
        stops = [-11.2] + [e for x in BAYS for e in (x-.93, x+.93)] + [11.2]
        for a, b in zip(stops[::2], stops[1::2]):
            m.box((a+b)/2, s*5.4, F, b-a, .8, 6, WALL, top=SHELL, bottom=False)
            if m.detail:
                m.box((a+b)/2, s*5.52, F+6, b-a-.5, .3, .05, "aaa79f", bottom=False)
        for k, x in enumerate(BAYS):
            side_window(m, x, s, k+(4 if s > 0 else 0))


def spire(m):
    x, n = -5.57, 10 if m.detail else 6
    m.column(x, 0, F+11.0, .62, 1.25, SHELL, n, .46)
    m.column(x, 0, F+12.25, .3, .45, BRONZE, n, .13)
    m.column(x, 0, F+12.6, .15, 6.1, BRONZE, 8 if m.detail else 5, .1)
    m.box(x, 0, F+18.6, .09, .09, 1.9, BRONZE)
    m.box(x, 0, F+19.92, .08, .88, .09, BRONZE)


def terrace(m):
    """The level shelf the chapel stands on, filling the coarse map slope."""
    n = 10 if m.detail else 6
    def ring(grow, back):
        # The bank fades out where the hilltop is already level with the floor.
        k = 6 if m.detail else 3
        side = [(-13.2-back+i*(23.2+back)/k, 6.3+min(grow, 1.6)+i*(.6+max(0, grow-1.6))/k)
                for i in range(k+1)]
        bend = [(10+(6.2+grow)*sin(pi*i/n), -(6.9+grow)*cos(pi*i/n)) for i in range(1, n)]
        return [(x, -y) for x, y in side]+bend+side[::-1]
    top, foot = ring(0, 0), ring(10.5, .4)
    m.prism(foot, F-7, F-.04, GRASS, roof=top)
    walk = [(-13.2, -3.2), (-12.1, -3.2), (-12.1, 3.2), (-13.2, 3.2)]
    m.cap(walk, F+.02, pavement("d5cbb8"))
    apron = [(11.2, -5.5)] + [(11.2+4.4*sin(pi*i/n), -5.5*cos(pi*i/n)) for i in range(1, n)] + [(11.2, 5.5)]
    m.cap(apron, F, pavement("d5c5a6"))
    # Low planters flank the door and line the foot of the ocean window.
    for y in (-2.5, 2.5):
        m.box(-12.3, y, F, .6, 2.6, .42, "c9bfae", top="7c8a58", bottom=False)
    m.box(11.95, 0, F, .7, 7.6, .5, "c9bfae", top="7c8a58", bottom=False)


def build(m):
    terrace(m)
    shell(m)
    sides(m)
    spire(m)
    m.light(-13.1, 0, F+.3, 5, "ffc890")
