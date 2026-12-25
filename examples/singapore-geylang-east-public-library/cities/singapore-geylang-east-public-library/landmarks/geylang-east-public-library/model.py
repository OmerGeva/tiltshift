"""Geylang East Public Library, opened 1988, 50 Geylang East Avenue 1.

Geylang East Avenue 1 is on the negative Y side. The plan follows one machine
inferred footprint. Heights and facade dimensions are estimates by eye.
"""
from math import cos, pi, sin

from art import glass, leaf, metal, pavers, turf, warm

F = .75                           # terrace above the lawn
FRONT = -24.4                     # street face of the upper storey
CORE = FRONT + 4.5                # recessed ground floor wall
WEST, EAST = -24.3, 27.4          # ends of the street front
P0, P1 = -9.1, 4.6                # the tall portal
PIER = 1.25
ROOF, PARAPET = F + 11.6, F + 12.1
LINTEL, CROWN = F + 11.9, F + 15.5
TOWER = F + 14.3

# Open Buildings outline squared to the street front, counterclockwise.
OUTLINE = [(-24.3, -24.4), (27.4, -24.4), (27.4, -11.6), (19.8, -11.6), (19.8, 16.2),
           (7.9, 16.2), (7.9, 24.4), (-1.4, 24.4), (-1.4, 12.4), (-27.4, 12.4),
           (-27.4, -14.8), (-24.3, -14.8)]

PLACE = dict(
    name="Geylang East Public Library",
    at=[103.885918073, 1.317403499],
    angle=244.884,
    group="attraction",
    view=[1.5, -12, 6, 19.3, 50, 94],
    detail=70,
    replace=[OUTLINE],
    lot=dict(ground=[(-25, -30), (28.4, -30), (28.4, -11), (20.6, -11), (20.6, 17),
                     (8.7, 17), (8.7, 25.2), (-2.2, 25.2), (-2.2, 12.6), (-27.6, 12.6), (-27.6, -15.3), (-25, -15.3)],
             driveway=dict(path=[[-14.4, -27], [-14.4, -29.9]], width=6, color="aaa9a3")),
)

WHITE = "eeefec"
SOFT = "e0e3e2"
CREAM = "f0eee6"
BLUE = "a9b9c4"
SLATE = "75828d"
COLUMN = "8296a8"
COPING = "50555a"
DECK = "8d9294"
LIME = "9fbd3c"
TEAL = "2c8f95"
LEAF_GREEN = "7fa63a"
FASCIA = "8cc46a"
OLIVE = "8da33a"
STEEL = metal("8b9299")
PANE = glass("2b3941")
LAMP = warm("3a4850")             # the same glass by day, lit at night
BLOCK = "b9c8c8"
WALK = pavers("aaa9a3")
STEP = "c1c0ba"


def bx(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def face(m, x0, x1, z0, z1, y, tint):
    """A flat panel that looks at the street."""
    m.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), tint)


def inset(ring, t):
    """Move every side of a right-angled counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            if abs(a[1]-b[1]) < .001:
                y = a[1] + (t if b[0] > a[0] else -t)
            else:
                x = a[0] + (-t if b[1] > a[1] else t)
        out.append((x, y))
    return out


def parapet(m, ring, z0, z1, t=.3):
    inner = inset(ring, t)
    m.sides(ring, z0, ring, z1, WHITE)
    m.sides(inner[::-1], z0, inner[::-1], z1, SOFT)
    m.cap(ring, z1, COPING, [inner])


def grid(m, x0, x1, n, z0, z1, y, depth, lit, seed=0, pale=WHITE):
    """Two rows of deep square openings. Their sides are painted green and teal."""
    w, h, t = (x1-x0)/n, (z1-z0)/2, .13
    back = y + depth
    for r in range(2):
        for i in range(n):
            a, b = x0+i*w+t, x0+(i+1)*w-t
            c, d = z0+r*h+t, z0+(r+1)*h-t
            on = (i, r) in lit
            hue = (LIME, TEAL, LEAF_GREEN, LIME, TEAL)[(i*3+r*2+seed) % 5]
            if m.detail:
                face(m, a, b, c, d, back-.02, LAMP if on else PANE)
                m.quad((a, y, c), (a, back, c), (a, back, d), (a, y, d), hue)
                m.quad((b, back, c), (b, y, c), (b, y, d), (b, back, d), hue)
                m.quad((a, back, d), (b, back, d), (b, y, d), (a, y, d), hue)
                m.quad((a, y, c), (b, y, c), (b, back, c), (a, back, c), SOFT)
            else:
                face(m, a, b, c, d, y-.03, LAMP if on else PANE)
                face(m, a, a+.27, c, d, y-.05, hue)
    if m.detail:
        # One face of the white lattice, all in the plane of the wall.
        for i in range(n+1):
            x = x0+i*w
            face(m, max(x0, x-t), min(x1, x+t), z0, z1, y, pale)
        for r in range(3):
            z = z0+r*h
            for i in range(n):
                face(m, x0+i*w+t, x0+(i+1)*w-t, max(z0, z-t), min(z1, z+t), y, pale)


def wing(m, x0, x1, g0, g1, n, lit, seed):
    """The overhanging top storey, open where the lattice sits."""
    a, b, top = F+7.6, F+10.3, ROOF
    bx(m, x0, x1, FRONT, CORE, F+6.5, a, WHITE)
    bx(m, x0, x1, FRONT, CORE, b, top, WHITE, top=False)
    y = FRONT+1 if m.detail else FRONT
    bx(m, g0, g1, y, CORE, a, b, WHITE, top=False, bottom=False)
    bx(m, x0, g0, FRONT, CORE, a, b, WHITE, top=False, bottom=False)
    bx(m, g1, x1, FRONT, CORE, a, b, WHITE, top=False, bottom=False)
    grid(m, g0, g1, n, a, b, FRONT, .95, lit, seed)
    if m.detail:
        face(m, x0, x1, F+11.18, F+11.23, FRONT-.02, "c9cdcc")


def half_disc(cx, cy, rx, ry, n):
    return [(cx-rx*cos(pi*i/n), cy-ry*sin(pi*i/n)) for i in range(n+1)]


def shell(m):
    # Terrace, following the plan.
    m.prism(OUTLINE, 0, F, STEP)
    # All three storeys behind the street front, then the lower rear parts.
    m.prism([(WEST, CORE), (EAST, CORE), (EAST, -11.6), (19.8, -11.6), (19.8, 2), (-27.4, 2),
             (-27.4, -14.8), (WEST, -14.8)], F, ROOF, WHITE, cap=False)
    m.prism([(-27.4, 2), (19.8, 2), (19.8, 16.2), (7.9, 16.2), (7.9, 12.4), (-27.4, 12.4)],
            F, F+8, WHITE, cap=DECK)
    m.prism([(-1.4, 12.4), (7.9, 12.4), (7.9, 24.4), (-1.4, 24.4)], F, F+4.4, SOFT, cap=DECK)
    top = [(WEST, FRONT), (EAST, FRONT), (EAST, -11.6), (19.8, -11.6), (19.8, 2), (-27.4, 2),
           (-27.4, -14.8), (WEST, -14.8)]
    m.cap(top, ROOF, DECK)
    parapet(m, top, ROOF, PARAPET)
    parapet(m, [(-27.4, 2), (19.8, 2), (19.8, 16.2), (7.9, 16.2), (7.9, 12.4), (-27.4, 12.4)],
            F+8, F+8.5)
    parapet(m, [(-1.4, 12.4), (7.9, 12.4), (7.9, 24.4), (-1.4, 24.4)], F+4.4, F+4.8)


def portal(m):
    y = FRONT-.3
    for a in (P0, P1-PIER):
        bx(m, a, a+PIER, y, CORE, 0, LINTEL, WHITE, top=False)
    bx(m, P0, P1, y, FRONT+9.5, LINTEL, CROWN, WHITE, top=DECK)
    ring = [(P0, y), (P1, y), (P1, FRONT+9.5), (P0, FRONT+9.5)]
    parapet(m, ring, CROWN, CROWN+.3)
    # The auditorium drum hangs inside the frame.
    cx, n = (P0+P1)/2, 40 if m.detail else 20
    cy = FRONT+4.75
    m.column(cx, cy, F+6.95, 4.5, LINTEL-F-6.95, CREAM, n, cap=False)
    m.lathe(cx, cy, [(4.12, F+6.3), (4.12, F+6.8), (4.5, F+6.95)], SOFT, n)
    m.cap(sorted_ring(cx, cy, 4.12, n), F+6.3, SOFT)
    # Tall dark slots beside it.
    for s, lamp in ((-1, 1), (1, 3)):
        x = cx+s*5.05
        face(m, x-.5, x+.5, F+6.4, LINTEL, CORE-.05, PANE)
        for k in range(4):
            z = F+6.4+k*1.38
            if k == lamp:
                face(m, x-.45, x+.45, z+.08, z+1.28, CORE-.09, LAMP)
            if m.detail:
                face(m, x-.5, x+.5, z-.05, z+.05, CORE-.12, SOFT)
    # Second floor band and the plain, unlettered sign panel.
    bx(m, P0+PIER, P1-PIER, FRONT+2.6, CORE, F+3, F+6, SLATE)
    bx(m, cx-5.15, cx+5.15, FRONT-.65, FRONT+2.6, F+3, F+5.9, BLUE, top=DECK)
    if m.detail:
        for s in (-1, 1):
            for r in range(2):
                face(m, cx+s*5.3-.12, cx+s*5.3+.12, F+3.3+r*1.25, F+4.4+r*1.25, FRONT+2.55, PANE)


def sorted_ring(x, y, r, n):
    """Clockwise, so that the cap looks down."""
    return [(x+r*cos(-2*pi*i/n), y+r*sin(-2*pi*i/n)) for i in range(n)]


def ground_floor(m, x0, x1, bays, lit, block=()):
    """Low green wall, tall panes and panels of glass block."""
    y, w = CORE, (x1-x0)/bays
    face(m, x0, x1, F, F+1, y-.05, OLIVE)
    face(m, x0, x1, F+1, F+3, y-.04, PANE)
    for i in range(bays):
        a = x0+i*w
        if i in block:
            face(m, a, a+w, F+1, F+3, y-.07, BLOCK)
            if m.detail:
                for k in range(1, 6):
                    face(m, a+w*k/6-.02, a+w*k/6+.02, F+1, F+3, y-.09, "94a5a6")
                for k in range(1, 6):
                    face(m, a, a+w, F+1+k/3-.02, F+1+k/3+.02, y-.09, "94a5a6")
        elif i in lit:
            face(m, a+.12, a+w-.12, F+1.1, F+2.9, y-.07, LAMP)
        if m.detail:
            face(m, a-.05, a+.05, F+1, F+3, y-.11, SLATE)
    if m.detail:
        face(m, x0, x1, F+2.2, F+2.28, y-.12, SLATE)


def lower_front(m):
    # West, over the entrance. Offices look out above a curved canopy.
    x0, x1, y = -19.1, P0, FRONT+1.7
    bx(m, WEST+1, x1, y+.6, CORE, F+3.4, F+6.5, BLUE)
    bx(m, x0, x1, y, y+.6, F+3.4, F+4.2, BLUE)
    face(m, x0, x1, F+6.3, F+6.5, y, BLUE)
    if not m.detail:
        bx(m, x0, x1, y, y+.6, F+4.2, F+6.5, BLUE)
    grid(m, x0, x1, 8, F+4.2, F+6.3, y, .55, {(1, 0), (4, 1), (5, 1)}, 2, BLUE)
    disc = half_disc(-14.5, y, 4.6, 4.3, 24 if m.detail else 12)
    m.prism(disc, F+3.3, F+4.25, FASCIA, cap=SLATE)
    m.cap(disc[::-1], F+3.3, WHITE)
    # Doors, with a few lit panes, and a plain wall with a dark notice case.
    face(m, WEST+1, x1, F, F+3.4, CORE-.04, BLUE)
    face(m, -14.2, x1-.2, F, F+3.1, CORE-.08, PANE)
    for i in range(5):
        a = -14.2+i*.98
        if i in (1, 2, 4):
            face(m, a+.08, a+.9, F+.1, F+2.25, CORE-.11, LAMP)
        if m.detail:
            face(m, a-.04, a+.04, F, F+3.1, CORE-.14, STEEL)
    if m.detail:
        face(m, -14.2, x1-.2, F+2.35, F+2.45, CORE-.15, STEEL)
        face(m, -17.4, -15.7, F+1.1, F+2.3, CORE-.09, "36434d")
    m.column(-14.9, FRONT+2.3, F, .38, 3.3, COLUMN, 12 if m.detail else 6, cap=False)
    m.light(-12, FRONT+2, F+2.6, 6, "ffdca4")

    # Middle, beneath the sign panel.
    ground_floor(m, P0+PIER, P1-PIER, 6, {1, 4}, (0,))
    m.column((P0+P1)/2, FRONT+1.6, F, .42, 3, COLUMN, 12 if m.detail else 6, cap=False)

    # East, a long plain panel between the portal and the corner drum.
    x0, x1 = P1, 21.4
    bx(m, x0, EAST-1, FRONT+2.2, CORE, F+3, F+6.5, SLATE)
    bx(m, x0+.7, x1, FRONT+.9, FRONT+2.2, F+2.9, F+5.7, BLUE)
    face(m, x0, x1, F+5.75, F+6.42, FRONT+2.15, PANE)
    for a in (7.6, 13.6, 14.9):
        face(m, a, a+1.2, F+5.8, F+6.38, FRONT+2.11, LAMP)
    ground_floor(m, x0, x1, 8, {4, 6}, (0, 1, 2))
    for x in (10.2, 15.8):
        m.column(x, FRONT+2, F, .38, 3, COLUMN, 12 if m.detail else 6, cap=False)

    # Round stair drums stand under both square corners.
    for x in (WEST+2.85, EAST-3.05):
        m.column(x, FRONT+2.95, 0, 2.8, F+6.5, WHITE, 32 if m.detail else 16, cap=False)
        if m.detail:
            for z in (F+2.6, F+4.4):
                m.column(x, FRONT+2.95, z, 2.82, .05, "c9cdcc", 32, cap=False)


def corners(m):
    for x0, x1 in ((WEST, WEST+5.6), (EAST-6, EAST)):
        ring = [(x0, FRONT), (x1, FRONT), (x1, FRONT+6), (x0, FRONT+6)]
        m.prism(ring, ROOF, TOWER-.3, WHITE, cap=DECK)
        parapet(m, ring, TOWER-.3, TOWER)


def panes(m, a, b, bays, rows, lit, width=1.5, height=1.4):
    """Plain windows on the sides and back, where no clear photo was found."""
    w = m.wall(a, b)
    for r, z in enumerate(rows):
        for i in range(bays):
            s = w.length*(i+.5)/bays
            on = (i*7+r*5+lit) % 11 < 2
            if m.detail:
                w.panel(s, z-.1, width+.2, height+.2, SOFT, .03)
                w.panel(s, z, width/2-.04, height, LAMP if on else PANE, .06)
                w.panel(s+width/4+.02, z, width/2-.04, height, LAMP if on else PANE, .065)
            else:
                w.panel(s, z, width, height, LAMP if on else PANE, .06)


def other_sides(m):
    low, mid, high = F+1.2, F+4.9, F+8.4
    panes(m, (EAST, CORE+1.5), (EAST, -11.6), 3, (mid, high), 4)
    panes(m, (19.8, -11.6), (19.8, 2), 5, (low, mid, high), 1)
    panes(m, (19.8, 2), (19.8, 16.2), 5, (low, mid), 6)
    panes(m, (19.8, 16.2), (7.9, 16.2), 4, (low, mid), 3)
    panes(m, (7.9, 16.2), (7.9, 24.4), 3, (low,), 2)
    panes(m, (7.9, 24.4), (-1.4, 24.4), 3, (low,), 8)
    panes(m, (-1.4, 12.4), (-27.4, 12.4), 9, (low, mid), 5)
    panes(m, (19.8, 2), (-27.4, 2), 16, (F+9.2,), 7, 1.5, 1.2)
    panes(m, (-27.4, 12.4), (-27.4, -14.8), 9, (low, mid), 9)
    panes(m, (-27.4, 2), (-27.4, -14.8), 6, (high,), 2)


def rooftop(m):
    # Low plant and vents. Only their presence near the front parapet is known.
    bx(m, -21, -11, -13.5, -5, ROOF, ROOF+.75, "aeb3b4", top="9ca2a4", bottom=False)
    bx(m, 7.5, 17.5, -13.5, -5, ROOF, ROOF+.75, "aeb3b4", top="9ca2a4", bottom=False)
    for x, y in ((-15.4, -16.6), (13, -16.4)):
        m.column(x, y, ROOF, .45, .8, "d7dad9", 10 if m.detail else 6)
    for x, y, z in ((-5.5, -8, ROOF), (-1.5, -8, ROOF), (2, -8, ROOF), (12.5, 8, F+8), (15.3, 8, F+8)):
        bx(m, x-.9, x+.9, y-.7, y+.7, z, z+1.15, "c7cbca", top="737b80", bottom=False)
        if m.detail:
            m.column(x, y, z+1.15, .5, .08, "4c5459", 12)
    if m.detail:
        for x in (-18.5, -16, -13.5, 10, 12.5, 15):
            bx(m, x-.05, x+.05, -13.5, -5, ROOF+.75, ROOF+.82, "8b9193", bottom=False)
        # Two small air conditioners sit in the lattice, as they do today.
        for i in (0, 1):
            x = 5.25+(i+.5)*1.24
            bx(m, x-.36, x+.36, FRONT+.35, FRONT+.7, F+9.1, F+9.65, "e6e8e6")


def grounds(m):
    m.quad((-24.9, -29.9, .03), (28.3, -29.9, .03), (28.3, FRONT, .03), (-24.9, FRONT, .03), turf("7d9a50"))
    # Broad steps to the entrance, with a ramp beside the portal.
    for i in range(4):
        bx(m, -19.4, -11.4, FRONT-(4-i)*.42, FRONT, i*.15, (i+1)*.15, STEP, bottom=False)
    m.quad((-11.2, -29.4, .05), (-9.5, -29.4, .05), (-9.5, FRONT, F), (-11.2, FRONT, F), "aaa9a3")
    m.tri((-9.5, -29.4, .03), (-9.5, FRONT, .03), (-9.5, FRONT, F), STEP)
    m.tri((-11.2, FRONT, .03), (-11.2, -29.4, .03), (-11.2, FRONT, F), STEP)
    m.quad((-19.4, -29.9, .06), (-9.4, -29.9, .06), (-9.4, -26, .06), (-19.4, -26, .06), WALK)
    if m.detail:
        for x in (-11.25, -9.45):
            m.rail([(x, -29.3, .95), (x, FRONT, F+.95)], .035, STEEL, 4)
            for k in range(4):
                y = -29.3+k*1.65
                z = .05+(y+29.6)/5.2*(F-.05)
                m.beam((x, y, z), (x, y, z+.92), .03, STEEL, 4)
    # Covered walk toward the crossing, cut at the lot line.
    a, b, y0, y1 = -18.3, -12.7, -29.8, -25.9
    m.quad((a, y0, 4.35), (b, y0, 4.35), (b, y1, 4.35), (a, y1, 4.35), "dfe2e1")
    m.quad((a, y1, 4.2), (b, y1, 4.2), (b, y0, 4.2), (a, y0, 4.2), "cfd3d2")
    m.sides([(a, y0), (b, y0), (b, y1), (a, y1)], 4.2, [(a, y0), (b, y0), (b, y1), (a, y1)], 4.35, STEEL)
    for y in (y0+.5, y1-.5):
        for x in (a+.4, b-.4):
            m.column(x, y, 0, .13, 4.2, STEEL, 8 if m.detail else 4, cap=False)
        if m.detail:
            m.beam((a, y, 4.1), (b, y, 4.1), .1, STEEL, 4)
    # Two bare flagpoles before the sign panel.
    for x in (-4.7, -.4):
        m.column(x, -26.6, 0, .06, 6.2, metal("c3c8ca"), 6 if m.detail else 4)
    for x in (-7.4, -2.5, 2.3, 6.6, 9.4, 12.8, 16.4, 20.2):
        m.ellipsoid(x, -26, .55, .85, .75, .65, leaf("55763a"), 8 if m.detail else 5, 5 if m.detail else 3)
    for x, y, h, kind in ((-6.6, -28.9, 4.6, ""), (1.2, -29, 5, ""), (8, -28.7, 5.8, ""), (12.2, -29, 5, ""),
                          (17.8, -28.3, 8, ""), (23.7, -28.4, 6.5, "palm")):
        m.tree(x, y, .03, h, kind)


def build(m):
    shell(m)
    wing(m, WEST, P0, -20.5, -9.3, 9, {(2, 0), (6, 1), (7, 1)}, 0)
    wing(m, P1, EAST, 5.25, 21.37, 13, {(3, 1), (8, 0), (9, 0), (11, 1)}, 3)
    corners(m)
    portal(m)
    lower_front(m)
    other_sides(m)
    rooftop(m)
    grounds(m)
