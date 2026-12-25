"""Sir J. J. College of Architecture, the old building on Dr D N Road, Mumbai.

A stone studio block of about 1909 with a plain rendered floor added on top.
The entrance court opens on the negative Y side, which faces just north of east.
Plan from one machine-inferred footprint. All heights are estimates.
"""
from math import cos, pi, sin

from art import ashlar, glass, leaf, metal, pavers, warm

W, D = 26.0, 12.85            # half length and half depth of the walls
CW, CE, CY = -14.05, 14.5, -4.2  # court between the wings, and its back wall
RING = [(-W, -D), (CW, -D), (CW, CY), (CE, CY), (CE, -D), (W, -D), (W, D), (-W, D)]
PORTAL = .22                  # middle of the court wall

PLACE = dict(
    name="Sir J. J. College of Architecture",
    at=[72.8339486, 18.9441539],
    angle=99.4,
    group="attraction",
    view=[0, -3, 6, 19.35, 60, -78],
    detail=60,
    replace=[[(-26.4, -13.2), (-14.45, -13.2), (-14.45, -4.6), (14.9, -4.6), (14.9, -13.2),
              (26.4, -13.2), (26.4, 13.2), (-26.4, 13.2)]],
    lot=dict(ground=[-27.4, -14.4, 27.4, 14.2], surface="plaza"),
)

BASALT = ashlar("81796c")
STONE = ashlar("c0a47c")
PALE = ashlar("cfb68f")
SHADE = ashlar("9c835f")
CREAM = "e4dbc3"               # plain paint, so the added floor stays dark at night
LEDGE = "d3c9b0"
ROOF = "aaa498"
PANE = glass("38434a")
LAMP = warm("38434a")
BLACK = metal("2b2b2c")
DOOR = "3a3431"
PAVE = pavers("a89f90")

SILL, SPRING = 4.75, 5.1      # studio windows, half-round above the spring line
STRING, CORNICE, TOP = 3.35, 7.75, 8.45
LOW, HIGH = 9.75, 11.7        # window band of the added floor
EAVE, PARAPET = 12.75, 13.35


def grow(ring, d):
    """Move every wall of a right-angled outline outward by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (ax, ay), (bx, by) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            if ax == bx:
                x = ax+(d if by > ay else -d)
            else:
                y = ay+(d if ax > bx else -d)
        out.append((x, y))
    return out


def course(m, z, h, out, tint, ring=RING):
    """A projecting moulding all round, with its upper and lower faces."""
    outer, inner = grow(ring, out), grow(ring, -.05)
    m.sides(outer, z, outer, z+h, tint)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        a, b, c, d = outer[i], outer[j], inner[j], inner[i]
        m.quad((*a, z+h), (*b, z+h), (*c, z+h), (*d, z+h), tint)
        m.quad((*d, z), (*c, z), (*b, z), (*a, z), tint)


def fan(m, w, s, z, r, tint, out, n):
    """A half disc on the wall."""
    p = [w.pt(s+r*cos(pi*i/n), z+r*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(p, p[1:]):
        m.tri(w.pt(s, z, out), a, b, tint)


def studio(m, w, s, on, order):
    """One half-round studio window with two stone mullions."""
    r, n = 1.08, 10 if m.detail else 5
    if m.detail:
        fan(m, w, s, SPRING, r+.3, PALE, .04, n)
        w.panel(s, SILL, 2*r+.6, SPRING-SILL, PALE, .04)
    fan(m, w, s, SPRING, r, PANE, .08, n)
    w.panel(s, SILL, 2*r, SPRING-SILL, PANE, .08)
    if on:
        w.panel(s, SILL+.06, .56, 1.2, LAMP, .11)
    if m.detail:
        for t in (-.4, .4):
            w.box(s+t, SILL, .17, .24, 1.33, PALE, .1)
        w.box(s, SPRING+r-.06, .36, .34, .62, PALE, .08)
        w.box(s, SILL-.14, 2*r+.4, .3, .14, PALE, .1)
        if order:
            w.panel(s, 3.68, 2*r+.1, .86, SHADE, .03)


def column(m, w, s):
    """Engaged column on a bracket, between the bays of the front."""
    x, y = w.xy(s, .2)
    if m.detail:
        m.column(x, y, 3.85, .23, 3.35, PALE, 10, upper=.19, cap=False)
        w.box(s, 3.65, .6, .55, .2, PALE, .2)
        w.box(s, 7.2, .62, .5, .2, PALE, .2)
        w.box(s, 7.4, .5, .5, .35, PALE, .2)
        w.box(s, 2.75, .42, .36, .6, PALE, .14)
    else:
        w.box(s, 3.65, .42, .4, 4.1, PALE, .2)


def attic_bay(m, w, s, wide, on):
    """The added floor: a shaded band of windows between closely set fins."""
    for i in range(3):
        w.panel(s+wide*(i-1)/3, LOW, wide/3-.14, HIGH-LOW, PANE, .03)
    if on:
        w.panel(s-wide/6 if on == 1 else s+wide/6, LOW+.1, wide/3-.26, 1.6, LAMP, .06)
    if m.detail:
        for i in range(1, 3):
            w.box(s-wide/2+wide*i/3, LOW, .16, .34, HIGH-LOW, CREAM, .12)


def facade(m, a, b, k, n, order=False, skip=(), margin=.85):
    """Even bays on one wall. The occupied rooms are the same at both scales."""
    w = m.wall(a, b)
    step = (w.length-2*margin)/n
    for i in range(n):
        s = margin+step*(i+.5)
        if not any(lo < s < hi for lo, hi in skip):
            studio(m, w, s, (i*5+k*3) % 7 in (1, 4), order)
        up = (i*3+k*5) % 8
        attic_bay(m, w, s, step-.5, 1 if up == 2 else 2 if up == 5 else 0)
    if order:
        for i in range(n+1):
            s = margin+step*i
            if not any(lo-.4 < s < hi+.4 for lo, hi in skip):
                column(m, w, s)
    return w


def brackets(m):
    """Blocks under the old stone cornice."""
    if m.detail:
        for a, b in zip(RING, RING[1:]+RING[:1]):
            w = m.wall(a, b)
            n = max(2, round(w.length/.95))
            for i in range(n):
                w.box(w.length*(i+.5)/n, CORNICE+.13, .24, .4, .25, PALE, .19)


def portal(m, w, s):
    """The baroque entrance: banded piers, a deep arch and a scrolled attic."""
    n = 12 if m.detail else 6
    half, r, front, spring = 2.85, 1.3, .85, 5.55
    for side in (-1, 1):
        mid = side*(half+r)/2
        w.box(s+mid, 0, half-r, front, CORNICE+.1, STONE, front/2)
        if m.detail:
            for i in range(11):
                w.box(s+mid, 1.0+.6*i, half-r+.12, front+.12, .42, PALE, front/2)
        w.box(s+mid, 0, half-r+.2, front+.2, .8, SHADE, front/2)
        w.box(s+mid, CORNICE+.1, half-r+.55, front+.75, .4, PALE, front/2)
        w.box(s+mid, 8.25, half-r-.1, front-.1, .7, STONE, front/2)
        if m.detail:
            x, y = w.xy(s+side*(half-.7), front/2)
            m.column(x, y, 8.95, .42, .34, PALE, 10)
    # Spandrels around the arch, with a pale vault behind it.
    arc = [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(b, zb, front), w.pt(a, za, front), w.pt(a, CORNICE+.1, front), w.pt(b, CORNICE+.1, front), STONE)
        m.quad(w.pt(a, za, front), w.pt(b, zb, front), w.pt(b, zb, .06), w.pt(a, za, .06), LEDGE)
    fan(m, w, s, spring, r, "8f9aa3", .06, n)
    w.panel(s, 4.95, 2*r, spring-4.95, "8f9aa3", .06)
    w.box(s, 3.6, 2*r, front-.15, 1.35, PALE, (front-.15)/2)
    w.panel(s, .5, 2*r, 3.1, "302b28", .06)
    w.panel(s, .55, 1.0, 2.5, warm("4a3e33"), .09)
    if m.detail:
        for t in (-.85, .85):
            x, y = w.xy(s+t, .5)
            m.column(x, y, .5, .17, 2.8, BLACK, 10, upper=.14, cap=False)
            w.box(s+t, 3.3, .46, .4, .3, BLACK, .5)
            w.box(s+t, .5, .42, .42, .14, BLACK, .5)
        for i in range(7):
            w.panel(s-.6+.2*i, .5, .035, 2.3, BLACK, .13)
        w.box(s, spring+r-.1, .5, .3, .95, PALE, front+.05)
    # Raised centre of the attic. Its tablet is left blank.
    w.box(s, CORNICE+.1, 2*r+.2, front-.1, 2.2, STONE, front/2)
    w.box(s, 9.95, 2*r+.6, front+.35, .3, PALE, front/2)
    if m.detail:
        w.panel(s, 8.6, 1.7, .95, PALE, front+.01)
    # Rounded steps, inside the forecourt.
    for i, (radius, top) in enumerate(((2.0, .17), (1.65, .34), (1.3, .5))):
        half_ring = [w.xy(s+radius*cos(pi*j/n), front-.25+radius*.62*sin(pi*j/n)) for j in range(n+1)]
        ring = half_ring[::-1]
        if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(ring, ring[1:]+ring[:1])) < 0:
            ring = ring[::-1]
        m.prism(ring, 0, top, PALE)
    m.light(*w.xy(s, 2.4), 3.1, 5, "ffc987")


def side_door(m, w, s):
    """The banded doorway at the west end of the south wall."""
    n = 10 if m.detail else 5
    r, spring = 1.0, 3.45
    w.box(s, 0, 4.2, .5, 5.5, STONE, .25)
    if m.detail:
        for side in (-1, 1):
            for i in range(6):
                w.box(s+side*1.58, .75+.62*i, 1.08, .62, .36, PALE, .25)
    w.panel(s, .55, 2*r, spring-.55, DOOR, .53)
    fan(m, w, s, spring, r, DOOR, .53, n)
    w.box(s, 5.15, 4.7, 1.1, .28, PALE, .5)
    w.box(s, 5.43, 3.7, .4, 2.3, STONE, .2)
    w.box(s, CORNICE-.05, 4.1, .8, .5, PALE, .4)
    for i in range(3):
        w.box(s, 0, 2.3, .5+.32*(3-i), .18*(i+1), PALE, .5+.16*(3-i))
    if m.detail:
        w.box(s, spring+r-.1, .5, .3, .8, PALE, .6)
        for i in range(4):
            for j in range(4):
                w.panel(s-.69+.46*i, .75+.66*j, .32, .5, "51483f", .55)


def forecourt(m):
    ring = [(CW+.12, -D), (CE-.12, -D), (CE-.12, CY-.05), (CW+.12, CY-.05)]
    m.cap(ring, .06, PAVE)
    # Round planter, flagpole and shade trees, placed by eye from the photographs.
    n = 20 if m.detail else 10
    x, y = -6.6, -9.6
    m.column(x, y, .06, 1.9, .6, "bd9a69", n, cap="6d5b46")
    if m.detail:
        m.column(x, y, .6, 2.0, .14, "cdb083", n, cap=False)
        m.column(x, y, .74, 2.0, .01, "6d5b46", n)
        for a in range(5):
            m.ellipsoid(x+1.15*cos(a*1.257), y+1.15*sin(a*1.257), 1.05, .6, .6, .5, leaf("4f6b3c"), 7, 4)
    m.column(-4.9, -6.6, .06, .5, .3, "c9c2b4", 10 if m.detail else 6)
    m.column(-4.9, -6.6, .3, .06, 7.2, metal("c8cacb"), 6, upper=.04)
    m.tree(-6.6, -9.6, .7, 5.5)
    m.tree(-10.6, -8.6, .06, 8.5)
    m.tree(9.8, -9.0, .06, 9)


def build(m):
    m.sides(RING, 0, RING, STRING, BASALT)
    m.sides(RING, STRING, RING, TOP, STONE)
    upper = grow(RING, -.18)
    m.sides(upper, TOP, upper, PARAPET, CREAM)
    course(m, 0, .5, .14, SHADE)
    course(m, STRING, .28, .16, PALE)
    course(m, CORNICE, .16, .12, PALE)
    course(m, CORNICE+.38, .32, .42, PALE)
    course(m, LOW-.2, .16, .2, LEDGE, upper)
    course(m, HIGH, .16, .38, LEDGE, upper)
    course(m, EAVE, .2, .5, LEDGE, upper)
    inner = grow(RING, -.45)
    m.cap(upper, PARAPET, LEDGE, [inner[::-1]])
    m.sides(inner[::-1], 12.95, inner[::-1], PARAPET, LEDGE)
    m.cap(inner, 12.95, ROOF)
    brackets(m)

    mid = PORTAL-CW
    front = facade(m, (CW, CY), (CE, CY), 1, 10, True, [(mid-2.9, mid+2.9)], .35)
    facade(m, (-W, -D), (CW, -D), 2, 4, True)
    facade(m, (CE, -D), (W, -D), 3, 4, True)
    facade(m, (CW, -D), (CW, CY), 4, 3, True, margin=.6)
    facade(m, (CE, CY), (CE, -D), 5, 3, True, margin=.6)
    facade(m, (W, -D), (W, D), 6, 8)
    facade(m, (W, D), (-W, D), 7, 16)
    # The wall runs from west to east here, so the doorway comes first.
    south = facade(m, (-W, D), (-W, -D), 8, 8, skip=[(0, 5.2)])
    portal(m, front, mid)
    side_door(m, south, 2.55)
    forecourt(m)
