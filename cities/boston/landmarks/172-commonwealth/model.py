"""172 Commonwealth Avenue, a brownstone rowhouse with a bow and a loggia.

The Boston survey gives the plan (6.0 x 20.8 m) and the roof slope. Storeys,
bow, openings and trim are original estimates informed by eye from photos.
Local +Y is the street front and faces the Commonwealth Avenue Mall.
"""
from math import sin, cos, pi, radians
import numpy as np
from art import (ashlar, brick, glass, window, metal, pavers,
                 earcut)

PLACE = dict(name="172 Commonwealth Avenue", group="building",
             at=[-71.0791201, 42.3511835], angle=20.2,
             view=[0, 8, 9, 20.1, 62, 168], anchor=[0, 0, 19.5],
             replace=[[0, 0, 3, 3]])

E, W, N, S = 3.02, -2.97, 10.40, -10.41      # surveyed corners
FRONT, REAR = 18.3, 17.2                     # surveyed roof edge heights
BASE = -.6
STONE = ashlar("a3695b")
TRIM = "985f52"
CARVED = "875347"
PALE = "b17a6b"
BRICK = brick("94503f")
COPPER = "7fb5a0"
IRON = metal("2b2f33")
FRAME = "33302f"
DARK = glass("394a55")
LIT = window("e8b878")
CREAM = "cfae82"
ROOF = "74797a"

CX, HALF, OUT = .86, 2.10, 1.05               # bow, estimated
R = (HALF*HALF+OUT*OUT)/(2*OUT)
CY = N+OUT-R
T = 53.13


def pane(on): return LIT if on else DARK


def bow_at(deg, r=0):
    """Degrees run from the east end (-T) to the west end (+T)."""
    a = radians(deg)
    return CX-(R+r)*sin(a), CY+(R+r)*cos(a)


def bow_ring(m, r=0):
    n = 14 if m.detail else 7
    pts = [bow_at(-T+2*T*i/n, r) for i in range(n+1)]
    return [(pts[-1][0], N-.02), (pts[0][0], N-.02)]+pts


def band(m, r, z, top, paint, cap=None):
    """A bow course with a visible top and underside."""
    ring = bow_ring(m, r)
    m.sides(ring[1:]+ring[:1], z, ring[1:]+ring[:1], top, paint)
    m.cap(ring, top, cap or paint)
    if m.detail:
        inner = bow_ring(m)
        for i in range(1, len(ring)-1):      # underside, facing down
            m.quad((*inner[i], z), (*inner[i+1], z), (*ring[i+1], z), (*ring[i], z), paint)


def bow_panel(m, a, b, z, h, paint, r=.03):
    n = max(1, round((b-a)/(7 if m.detail else 15)))
    for i in range(n):
        p, q = bow_at(a+(b-a)*i/n, r), bow_at(a+(b-a)*(i+1)/n, r)
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)


def bow_sash(m, a, b, z, h, on, meeting=True):
    bow_panel(m, a-1.4, b+1.4, z-.07, h+.14, FRAME, .035)
    bow_panel(m, a, b, z, h, pane(on), .07)
    if m.detail and meeting:
        bow_panel(m, a, b, z+h*.5-.035, .07, FRAME, .10)


def post(m, deg, z, h, w, paint, r=.03, d=.2):
    m.box(*bow_at(deg, r), z, w, d, h, paint, radians(deg), bottom=False)


def sash(m, w, s, z, wide, h, on, stone=TRIM):
    w.panel(s, z-.07, wide+.14, h+.14, FRAME, .035)
    w.panel(s, z, wide, h, pane(on), .07)
    if m.detail:
        w.panel(s, z+h*.5-.035, wide, .07, FRAME, .10)
        w.box(s, z-.23, wide+.34, .24, .16, stone, .08)


def voussoirs(m, w, s, z, r1, r2, out, tints, n=9):
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        def at(t, r): return w.pt(s-r*cos(t), z+r*sin(t), out)
        m.quad(at(b, r1), at(b, r2), at(a, r2), at(a, r1), tints[i % len(tints)])


# Loggia openings: centre X, half width. The arches spring at one height.
ARCHES = [(1.86, .74), (.0, .74), (-1.86, .74)]
SILL, SPRING, BACK = 13.85, 14.62, N-1.35


def opening(x, r, n):
    s = -x
    return [(s-r, SILL), (s+r, SILL)]+[(s+r*cos(pi*i/n), SPRING+r*sin(pi*i/n)) for i in range(n+1)]


def front(m):
    """Front wall with three real openings into a shallow loggia."""
    n = 10 if m.detail else 5
    outer = [(-E, BASE), (-W, BASE), (-W, FRONT), (-E, FRONT)]
    holes = [opening(x, r, n) for x, r in ARCHES]
    pts = outer+[p for h in holes for p in h]
    ends = np.cumsum([4]+[len(h) for h in holes], dtype=np.uint32)
    xy = np.array(pts, dtype=np.float64)
    for tri in earcut.triangulate_float64(xy, ends).reshape(-1, 3):
        a, b, c = (pts[i] for i in tri)
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            b, c = c, b
        m.tri(*[(-s, N, z) for s, z in (a, b, c)], STONE)
    for h in holes:                          # reveals face into the opening
        for (s, z), (u, v) in zip(h, h[1:]+h[:1]):
            m.quad((-u, N, v), (-s, N, z), (-s, N-.38, z), (-u, N-.38, v), PALE)
    back = m.wall((E-.05, BACK), (W+.05, BACK))
    back.panel(back.length/2, 13.0, back.length, 2.75, CREAM, 0)
    for x, on in ((1.62, 0), (-.1, 1), (-1.9, 0)):
        s = E-.05-x
        back.panel(s, 13.15, .86, 2.02, FRAME, .03)
        back.panel(s, 13.25, .7, 1.82, pane(on), .06)
    m.quad((W, BACK, 13.0), (E, BACK, 13.0), (E, N, 13.0), (W, N, 13.0), CARVED)
    m.quad((W, N, 15.75), (E, N, 15.75), (E, BACK, 15.75), (W, BACK, 15.75), CREAM)


def shell(m):
    m.quad((W, S, BASE), (E, S, BASE), (E, S, REAR), (W, S, REAR), BRICK)
    m.quad((E, S, BASE), (E, N, BASE), (E, N, FRONT), (E, S, REAR), BRICK)
    m.quad((W, N, BASE), (W, S, BASE), (W, S, REAR), (W, N, FRONT), BRICK)
    m.quad((W, S, REAR), (E, S, REAR), (E, N, FRONT), (W, N, FRONT), ROOF)


def bow(m):
    ring = bow_ring(m)
    m.prism(ring, BASE, 10.0, TRIM)
    band(m, .10, .95, 1.18, PALE)
    # Parlour: three tall sashes separated by broad fluted piers.
    for a, b, on in ((-42, -25, 0), (-13, 13, 1), (25, 42, 0)):
        bow_sash(m, a, b, 1.75, 2.95, on)
    if m.detail:
        for d in (-48, -21.5, -16.5, 16.5, 21.5, 48):
            post(m, d, 1.18, 3.72, .13, PALE)
    # Carved band as a plain running relief.
    band(m, .20, 4.9, 5.08, PALE)
    band(m, .15, 5.08, 5.88, CARVED)
    band(m, .24, 5.88, 6.06, PALE)
    if m.detail:
        for i in range(13):
            x, y = bow_at(-48+8*i, .15)
            m.ellipsoid(x, y, 5.48, .17, .06, .24, PALE, 6, 4, radians(-48+8*i))
    # Second floor: five lights with coloured transoms above.
    for i, on in enumerate((0, 1, 1, 0, 0)):
        c = -41+20.5*i
        bow_sash(m, c-7.6, c+7.6, 6.32, 2.02, on)
        bow_panel(m, c-7.6, c+7.6, 8.55, .52, glass("5e6f68"), .06)
        if m.detail:
            for k in range(3):
                bow_panel(m, c-5.6+4*k, c-2.6+4*k, 8.66, .27,
                          glass(("a98a55", "6a8b86", "9d6656")[(i+k) % 3]), .08)
    if m.detail:
        for i in range(6):
            post(m, -51.2+20.5*i, 6.06, 3.12, .15, PALE)
        bow_panel(m, -T, T, 8.40, .11, PALE, .13)
    band(m, .10, 9.22, 9.38, PALE)
    band(m, .20, 9.84, 10.02, "394a43", "66665f")
    # Curved iron balcony on top.
    n = 12 if m.detail else 6
    pts = [(*bow_at(-T+2*T*i/n, .1), 11.0) for i in range(n+1)]
    pts = [(pts[0][0], N+.04, 11.0)]+pts+[(pts[-1][0], N+.04, 11.0)]
    m.rail(pts, .035, IRON, 4)
    if m.detail:
        for z in (10.16, 10.48, 10.76):
            m.rail([(x, y, z) for x, y, _ in pts], .016, IRON, 3)
        for i in range(29):
            x, y = bow_at(-T+2*T*i/28, .1)
            m.beam((x, y, 10.0), (x, y, 11.0), .013, IRON, 3)


def entry(m, w):
    s = E+1.98
    w.panel(s, .78, 1.56, 3.62, TRIM, .02)
    voussoirs(m, w, s, 3.62, .66, 1.18, .07, (PALE, TRIM), 9)
    w.arch(s, .80, 1.32, 3.48, FRAME, .09, 10 if m.detail else 5)
    w.arch(s, 3.52, 1.10, .66, window("e2ab68"), .12, 8 if m.detail else 4)
    w.panel(s, .92, 1.10, 2.44, "3d302b", .12)
    w.panel(s, 1.95, .76, 1.28, DARK, .15)
    if m.detail:
        for z in (1.12, 1.40, 1.68):
            w.panel(s, z, .76, .19, "54423a", .15)
        w.panel(s, .94, 1.02, .13, metal("b99552"), .15)
        for k in (-.77, .77):
            w.box(s+k, .78, .16, .22, 2.84, PALE, .1)
            w.box(s+k, 3.52, .26, .3, .2, PALE, .12)
    # Slender arched light with a fan of stone above it.
    w.panel(s, 5.10, 1.55, .66, CARVED, .05)
    voussoirs(m, w, s, 8.45, .24, .85, .04, (PALE, TRIM), 7)
    w.arch(s, 7.02, .48, 1.68, FRAME, .07, 8 if m.detail else 4)
    w.arch(s, 7.10, .32, 1.52, DARK, .10, 8 if m.detail else 4)
    for i in range(4):                       # stone steps up to the door
        m.box(-1.98, N+1.51-.35*i, BASE, 1.72, .35, .19*(i+1)-BASE, TRIM, bottom=False)
    m.box(-1.98, N+.02, BASE, 1.72, .42, .78-BASE, TRIM, bottom=False)


def upper(m, w):
    for x, on in ((1.92, 0), (.12, 0), (-1.68, 1)):
        sash(m, w, E-x, 10.18, .92, 2.15, on)
        w.box(E-x, 12.39, 1.28, .16, .3, PALE, .05)
    mid, full = w.length/2, w.length
    w.box(mid, 12.92, full, .34, .17, PALE, .12)
    # Loggia: parapet panels, squat columns, capitals and arch stones.
    if m.detail:
        for x in (1.86, .0):
            w.panel(E-x, 13.18, 1.3, .54, PALE, .035)
    for x in (.93, -.93):
        m.column(x, N-.16, SILL-.05, .17, .62, PALE, 10 if m.detail else 6, cap=False)
        m.box(x, N-.13, SILL+.55, .46, .50, .22, PALE)
    for x, r in ARCHES:
        voussoirs(m, w, E-x, SPRING, r, r+.18, .05, (PALE, TRIM), 9)
    # Leaf frieze reduced to a repeating scroll of plain rings.
    w.box(mid, 15.92, full-.5, .16, .13, PALE, .06)
    w.panel(mid, 16.05, full-.5, 1.0, CARVED, .05)
    if m.detail:
        for i in range(8):
            s, a = .62+(full-1.24)*i/7, 1 if i % 2 else -1
            pts = [w.pt(s+a*(.33-.022*j)*cos(.72*j), 16.55+(.36-.024*j)*sin(.72*j), .08)
                   for j in range(12)]
            m.rail(pts, .035, PALE, 3)
    for z, d in ((17.05, .18), (17.27, .24), (17.49, .30)):
        w.box(mid, z, full-.5, d, .16 if m.detail else .2, PALE, d/2-.02)
    w.box(mid, 17.72, full-.44, .5, .62, COPPER, .16)
    w.box(mid, 18.28, full-.44, .62, .12, COPPER, .2)
    for s in (.2, full-.2):                  # corbelled end piers
        w.box(s, 15.75, .40, .5, 3.1, TRIM, .15)
        w.box(s, 18.85, .46, .58, .16, PALE, .15)
        w.box(s, 15.5, .34, .3, .25, PALE, .1)


def landing(m, z, x0, x1, reach):
    """One fire escape landing, kept inside this frontage."""
    x, d = (x0+x1)/2, x1-x0
    m.box(x, N+reach/2+.03, z, d, reach, .07, IRON)
    ring = [(x0, N+.05), (x0, N+reach), (x1, N+reach), (x1, N+.05)]
    m.rail([(*p, z+.98) for p in ring], .026, IRON, 4)
    if m.detail:
        m.rail([(*p, z+.2) for p in ring], .014, IRON, 3)
        for i in range(12):
            m.beam((x0+d*i/11, N+reach, z), (x0+d*i/11, N+reach, z+.98), .012, IRON, 3)
        for k in (x0+.15, x1-.15):
            m.beam((k, N+.02, z-.55), (k, N+reach-.05, z), .025, IRON, 4)


def plain_sides(m):
    """Rear and side openings are quiet estimates, mostly dark."""
    back = m.wall((W, S), (E, S))
    for f, z in enumerate((1.2, 4.55, 7.9, 11.1, 14.0)):
        for b in range(2):
            sash(m, back, 1.55+2.9*b, z, 1.0, 1.85, (f, b) in ((1, 0), (3, 1)), PALE)
    side = m.wall((E, S), (E, N))
    for f, z in enumerate((4.6, 7.95, 11.15, 14.1)):
        for b, s in enumerate((4.2, 8.9)):
            sash(m, side, s, z, .78, 1.6, (f, b) == (2, 0), PALE)


def roof_z(y): return REAR+(FRONT-REAR)*(y-S)/(N-S)


def roof(m):
    # Low copings, west of centre skylight, hatch and rear equipment.
    for x in (E-.11, W+.11):
        q = [(x-.11, S), (x+.11, S), (x+.11, N-.3), (x-.11, N-.3)]
        for i in range(4):
            (a, b), (c, d) = q[i], q[(i+1) % 4]
            m.quad((a, b, roof_z(b)-.05), (c, d, roof_z(d)-.05),
                   (c, d, roof_z(d)+.24), (a, b, roof_z(b)+.24), TRIM)
        m.quad(*[(a, b, roof_z(b)+.24) for a, b in q], "8d8a84")
    m.box(-.9, -.6, roof_z(-.6)-.1, 1.75, 2.0, .42, "aaa99f", bottom=False)
    m.box(-.9, -.6, roof_z(-.6)+.32, 1.45, 1.7, .06, DARK, bottom=False)
    m.box(-1.5, -8.6, roof_z(-8.6)-.1, 1.9, 1.05, .95, "c9ccc8", bottom=False)
    m.box(E-.42, 7.2, roof_z(7.2)-.1, .72, 1.35, 1.6, BRICK, top="6f625b", bottom=False)
    if m.detail:
        m.box(-.9, -.6, roof_z(-.6)+.38, .06, 1.7, .04, "aaa99f")
        m.box(-.9, -.6, roof_z(-.6)+.38, 1.45, .06, .04, "aaa99f")
        m.box(.55, -3.0, roof_z(-3)-.1, .8, .95, .42, "84898a", bottom=False)
        m.box(-1.4, -6.9, roof_z(-6.9)-.1, .65, .65, .7, "b9bdbb", bottom=False)
        for x, y in ((1.7, -.4), (1.2, -6.1), (-1.8, 3.8)):
            m.column(x, y, roof_z(y)-.1, .08, .6, metal("9ba1a2"), 6)
        for y in (6.9, 7.5):
            m.column(E-.42, y, roof_z(7.2)+1.5, .13, .45, "a9654d", 8)


def garden(m):
    """Brownstone curb, clipped shrubs and the entry path."""
    m.box(.95, 14.55, BASE, 4.0, .28, .46-BASE, TRIM, bottom=False)
    for x in (-.91, 2.81):
        m.box(x, 13.0, BASE, .28, 2.82, .46-BASE, TRIM, bottom=False)
    m.box(-2.80, 13.0, BASE, .28, 3.2, .62-BASE, TRIM, bottom=False)
    m.box(.95, 13.0, BASE, 3.44, 2.82, .3-BASE, "4c5638", bottom=False)
    m.box(-1.85, 13.05, BASE, 1.6, 3.2, .06-BASE, pavers("8b9094"), bottom=False)
    if m.detail:
        for i in range(5):
            for j in range(2):
                m.ellipsoid(-.3+.63*i, 13.0+.75*j, .58, .37, .37, .38,
                            ("4f6b3b", "5a7443")[(i+j) % 2], 8, 5, i)


def build(m):
    w = m.wall((E, N), (W, N))
    shell(m)
    front(m)
    bow(m)
    entry(m, w)
    upper(m, w)
    landing(m, 13.05, -2.9, -1.1, .85)
    landing(m, 9.95, -2.9, -1.3, .95)
    landing(m, 6.1, -2.9, -1.3, .95)
    plain_sides(m)
    roof(m)
    garden(m)
