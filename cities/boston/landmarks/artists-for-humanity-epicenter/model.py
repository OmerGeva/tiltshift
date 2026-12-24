"""Artists for Humanity EpiCenter, 100 West Second Street, Boston.

The 2004 studio building stands behind a sunken court. The 2018 addition wraps
its west side with corrugated steel and staggered, charcoal-framed windows.
The outline, roof edges and solar canopy come from the Boston 3D survey.
Window bays follow a regular grid that was laid out by eye.
"""
from math import atan2
from art import glass, window, metal, standing_seam

# Survey corners in metres, counterclockwise from the inner corner of the court.
COURT = (-7.09, -15.64)
SE = (10.31, -21.13)
NE = (23.27, 19.50)
NW = (4.20, 25.54)
SW = (-30.29, -14.38)
WING = (-9.09, -21.57)
RING = [COURT, SE, NE, NW, SW, WING]

PLACE = dict(name="Artists for Humanity EpiCenter", at=[-71.0536858, 42.3430317],
             angle=0, group="attraction", view=[-3, -2, 6, 19.05, 56, 18], detail=52,
             replace=[RING], clear=[RING])

ROOF = 15.22
BASE = -1.5                     # Carries the walls below the sloping street.
STEEL = standing_seam("9ca5a9")
OLD_STEEL = standing_seam("919b9f")
SEAM = "737e86"
CHARCOAL = "30343a"
MEMBRANE = "b4b9b8"
COPING = "a0a8ac"
SPANDREL = "6f8793"
ALUMINIUM = "a3adb3"
CONCRETE = "b6b3aa"
PANE = [glass(c) for c in ("4c6674", "567280", "435b69")]
ROOM = [window(c) for c in ("8b8f86", "979689")]

# Solar canopy: origin at its low southwest corner, U across and V up the slope.
CANOPY = (-5.67, -11.69)
U, V = (.9508, -.3097), (.3097, .9508)
WIDE, LONG, LOW, HIGH = 15.27, 29.63, 16.27, 20.17
TURN = atan2(U[1], U[0])


def occupied(seed, bay):
    """The same rooms glow in both levels. About a third of the bays."""
    return (seed * 5 + bay * 7 + bay * bay * seed) % 10 < 3


def panes(m, w, start, bay, n, rows, seed, out=.1, gap=.11):
    """Glass over a dark backing. The backing shows through as the mullions."""
    if not m.detail:
        z, top = rows[0][0], rows[-1][1]
        w.panel(start + n * bay / 2, z, n * bay - gap, top - z, PANE[seed % 3], out)
    for j, (z, top) in enumerate(rows):
        for i in range(n):
            on = occupied(seed, i)
            if not (m.detail or on):
                continue
            tint = ROOM[(i + j) % 2] if on else PANE[(i + seed) % 3]
            w.panel(start + (i + .5) * bay, z + gap / 2, bay - gap, top - z - gap,
                    tint, out if m.detail else out + .05)


def shop_window(m, w, unit, first, n, z, top, seed, pad=.75, low=None, high=None, rows=None):
    """One staggered opening in a flat charcoal surround."""
    start, width = first * unit, n * unit
    low = z - .8 if low is None else low
    high = top + .8 if high is None else high
    w.panel(start + width / 2, low, width + 2 * pad, high - low, CHARCOAL, .04)
    panes(m, w, start, unit, n, rows or [(z, z + .72), (z + .72, top)], seed)
    if m.detail:
        # A shallow projecting lip gives the opening a shadow.
        for s in (start, start + width):
            w.box(s, z - .04, .12, .16, top - z + .08, CHARCOAL, .1)
        for level in (z - .1, top - .02):
            w.box(start + width / 2, level, width + .12, .16, .12, CHARCOAL, .1)


def west_wall(m):
    w = m.wall(NW, SW)
    unit = w.length / 35
    # Bays from the north corner. Three rows step past one another.
    shop_window(m, w, unit, 1.5, 5, 6.7, 10.0, 1, low=5.0, high=10.75)
    shop_window(m, w, unit, 5.5, 5, 11.0, 13.85, 2, low=10.0, high=ROOF)
    shop_window(m, w, unit, 3.5, 5, .35, 4.35, 3, low=BASE, high=5.1,
                rows=[(.35, 3.3), (3.3, 4.35)])
    shop_window(m, w, unit, 11, 5, 1.3, 4.7, 4)
    shop_window(m, w, unit, 16, 5, 11.0, 13.85, 6, low=10.0, high=ROOF)
    shop_window(m, w, unit, 17, 5, 6.7, 10.0, 7, high=10.75)
    shop_window(m, w, unit, 29, 5, 1.7, 5.0, 8)


def north_wall(m):
    w = m.wall(NE, NW)
    unit = w.length / 13
    shop_window(m, w, unit, 5, 5, 11.0, 13.85, 9, low=10.0, high=ROOF)
    shop_window(m, w, unit, 2.8, 5, 6.7, 10.0, 11, low=5.8, high=10.75)
    shop_window(m, w, unit, 7.5, 4, .15, 5.1, 12, low=BASE, high=6.0,
                rows=[(.15, 3.1), (3.1, 4.2), (4.2, 5.1)])
    w.panel(9.5 * unit, .15, 1.9, 2.75, "c9983f", .13)


def street_wall(m):
    """West Second Street, west of the court."""
    w = m.wall(SW, WING)
    unit = w.length / 15
    shop_window(m, w, unit, 1.2, 5, 10.9, 13.8, 13, low=9.4, high=ROOF)
    shop_window(m, w, unit, 3.6, 4, .95, 6.9, 14, low=BASE, high=9.4, pad=1.05,
                rows=[(.95, 3.8), (3.8, 5.3), (5.3, 6.9)])
    shop_window(m, w, unit, 9.6, 5, .95, 3.7, 16, low=BASE, high=5.4)
    # The return has a dark door bay and a full-height joint at the old wall.
    r = m.wall(WING, COURT)
    r.panel(3.1, BASE, 4.6, 5.0, CHARCOAL, .04)
    panes(m, r, 1.5, 1.05, 3, [(.75, 2.0), (2.0, 2.85)], 17)
    r.panel(r.length - .45, BASE, .9, ROOF - BASE, CHARCOAL, .05)


def court_wall(m):
    """The first building: a glass bay above the garage doors, then steel."""
    w = m.wall(COURT, SE)
    w.panel(1.1, BASE, 2.2, ROOF - BASE, SEAM, .03)
    # Garage doors open on the court below the glass bay.
    w.panel(7.1, BASE, 9.8, 4.6 - BASE, CHARCOAL, .04)
    panes(m, w, 2.6, 1.5, 6, [(.55, 2.2), (2.2, 3.85)], 18)
    # The bay stands forward of the wall and slightly above the roof edge.
    first, last, out = 2.2, 12.0, .75
    bay = [w.xy(first, out), w.xy(last, out), w.xy(last, -.3), w.xy(first, -.3)]
    m.prism(bay, 4.55, ROOF + .3, SPANDREL, cap=ALUMINIUM, bottom=True)
    f = m.wall(bay[0], bay[1])
    step = f.length / 8
    for k, z in enumerate((5.45, 10.0)):
        f.panel(f.length / 2, z, f.length, 3.55, ALUMINIUM, .025)
        panes(m, f, 0, step, 8, [(z, z + .8), (z + .8, z + 3.55)], 19 + 3 * k, .07, .09)
    if m.detail:
        for i in range(9):
            f.box(min(max(i * step, .05), f.length - .05), 4.55, .09, .12,
                  ROOF + .3 - 4.55, ALUMINIUM, .1)
    # A slim recessed bay lights the stair beside the entrance.
    w.panel(12.9, BASE, 1.8, ROOF - BASE, SPANDREL, .035)
    panes(m, w, 12.1, 1.6, 1, [(4.9, 7.0), (7.0, 9.0)], 21, .08)
    panes(m, w, 12.1, 1.6, 1, [(9.9, 11.7), (11.7, 13.7)], 22, .08)
    # Entrance door, deep canopy and its yellow frame.
    w.panel(13.7, .3, 2.0, 2.6, PANE[2], .09)
    w.box(14.4, 3.95, 4.7, 3.0, .22, "5a5f62", 1.5, top="858c8e")
    for s in (12.15, 16.65):
        w.box(s, 3.9, .16, 3.1, .34, "d8a928", 1.55)
    w.box(14.4, 3.9, 4.7, .16, .34, "d8a928", 3.05)
    if m.detail:
        for s in (12.15, 16.65):
            m.beam(w.pt(s, 6.8, .05), w.pt(s, 4.2, 2.9), .045, ALUMINIUM, 4)
        for s in (12.25, 16.55):
            m.beam(w.pt(s, .1, 2.8), w.pt(s, 3.95, 2.8), .07, ALUMINIUM, 5)
        m.light(*w.xy(14.4, 1.6), 3.8, 5.5, "ffd596")


def court(m):
    """Low street and side walls of the court, on their survey lines."""
    street = m.wall((-6.9, -24.85), (3.0, -27.9))
    side = m.wall((-8.95, -24.2), COURT)
    street.box(street.length / 2, -.6, street.length, .45, 1.75, CONCRETE)
    side.box(1.9, -.6, 2.3, .4, 1.75, CONCRETE)
    # Entrance bridge from the pavement to the front door.
    walk = m.wall(COURT, SE)
    walk.box(14.4, -.6, 4.4, 7.0, .92, CONCRETE, 3.5)
    if m.detail:
        for z in (1.55, 1.95):
            street.box(street.length / 2, z, street.length, .06, .06, "3e4447")
        for i in range(8):
            street.box(.15 + i * (street.length - .3) / 7, 1.15, .07, .07, .86, "3e4447")
        for s in (12.25, 16.55):
            walk.box(s, 1.2, .06, 3.4, .06, "3e4447", 5.2)
            for out in (3.6, 5.2, 6.8):
                walk.box(s, .3, .06, .06, .95, "3e4447", out)


def canopy_point(u, v, lift=0):
    return (CANOPY[0] + u * U[0] + v * V[0], CANOPY[1] + u * U[1] + v * V[1],
            LOW + (HIGH - LOW) * v / LONG + lift)


def slab(m, u0, u1, v0, v1, thick, tint, lift=0):
    """A sloping plate on the plane of the canopy."""
    low = [canopy_point(u, v, lift - thick) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    top = [canopy_point(u, v, lift) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    m.quad(*top, tint)
    m.quad(*low[::-1], tint)
    for i in range(4):
        j = (i + 1) % 4
        m.quad(low[i], low[j], top[j], top[i], tint)


def solar(m):
    # The survey cuts a small notch in the east edge for the stair house.
    slab(m, 0, 14.05, 0, LONG, .28, ALUMINIUM, -.05)
    slab(m, 14.05, WIDE, 0, 15.5, .28, ALUMINIUM, -.05)
    slab(m, 14.05, WIDE, 19.5, LONG, .28, ALUMINIUM, -.05)
    across, along = (9, 17) if m.detail else (3, 4)
    du, dv = WIDE / across, LONG / along
    for i in range(across):
        for j in range(along):
            u0, u1, v0, v1 = i * du + .06, (i + 1) * du - .06, j * dv + .06, (j + 1) * dv - .06
            spans = [(u0, u1, v0, v1)]
            if u1 > 14.05 and v1 > 15.5 and v0 < 19.5:
                spans = [(u0, 13.99, v0, v1), (14.05, u1, v0, 15.44), (14.05, u1, 19.56, v1)]
            for a, b, c, d in spans:
                if b - a > .1 and d - c > .1:
                    m.quad(*[canopy_point(*p) for p in ((a, c), (b, c), (b, d), (a, d))],
                           glass(("263f5d", "2a4464")[(i + j) % 2] if m.detail else "28425f"))
    # Raised steel frame, open to the south and west.
    columns = (.25, 5.1, 10.1, 13.9)
    for v in (.4, 7.6, 14.8, 22.0, 29.2) if m.detail else (.4, 14.8, 29.2):
        for u in columns if m.detail else columns[::3]:
            x, y, z = canopy_point(u, v, -.3)
            m.box(x, y, ROOF - .02, .2, .2, z - ROOF + .02, "59636a", TURN, top=False, bottom=False)
    # Grey wind screen below the high north edge.
    a, b = canopy_point(WIDE, LONG - .12), canopy_point(0, LONG - .12)
    screen = m.wall(a[:2], b[:2])
    screen.box(screen.length / 2, 17.35, screen.length, .1, 2.35, "8d999f")
    if m.detail:
        for i in range(10):
            screen.box(.08 + i * (screen.length - .16) / 9, 17.3, .1, .16, 2.45, "59636a", .04)
        for i in range(3):
            m.beam(canopy_point(columns[i], 29.2, -3.9 + .1), canopy_point(columns[i + 1], 29.2, -.4),
                   .08, "59636a", 4)


def roof(m):
    def at(u, v):
        return canopy_point(u, v)[:2]

    # Stair house, plant room and the sloping equipment strip are surveyed.
    m.box(*at(15.83, 17.5), ROOF, 3.52, 3.82, HIGH - ROOF, "b2babd", TURN, top=MEMBRANE, bottom=False)
    plant = [(-9.33, -9.81), (-7.23, -10.54), (-5.23, -4.78), (-7.33, -4.05)]
    m.prism(plant, ROOF, 18.67, "a4adb1", cap="c9cecf")
    # South half stays low and the north half steps up, as in the survey.
    for ring, z0, z1 in (
            ([(9.13, -15.57), (10.74, -16.10), (15.30, -2.13), (13.68, -1.60)], 15.52, 17.77),
            ([(14.86, 2.03), (16.53, 1.49), (19.68, 11.14), (18.01, 11.69)], 17.77, 18.67)):
        top = [(*ring[0], z0), (*ring[1], z0), (*ring[2], z1), (*ring[3], z1)]
        m.quad(*top, "959fa4")
        for i in range(4):
            p, q = top[i], top[(i + 1) % 4]
            m.quad((*p[:2], ROOF), (*q[:2], ROOF), q, p, "87929a")
    # The cooling unit west of the plant room is in the 2025 aerial photo only.
    ux, uy = -11.2, -8.0
    m.box(ux, uy, ROOF, 3.0, 5.2, 1.9, "8c979c", TURN, top="707b81", bottom=False)
    if m.detail:
        for i in (-1, 1):
            for j in range(4):
                u, v = i * .72, (j - 1.5) * 1.22
                m.column(ux + u * U[0] + v * V[0], uy + u * U[1] + v * V[1], ROOF + 1.9,
                         .5, .14, "d3d8d9", 10, cap="414b50")
        for x, y, s in ((-17.5, -12.6, 1.1), (-13.4, -15.4, 1.4), (8.4, 20.5, .8), (17.9, 17.5, .8)):
            m.box(x, y, ROOF, s, s, .7, "aab2b5", TURN, bottom=False)


def build(m):
    for a, b in zip(RING, RING[1:] + RING[:1]):
        old = a in (COURT, SE)
        m.quad((*a, BASE), (*b, BASE), (*b, ROOF), (*a, ROOF), OLD_STEEL if old else STEEL)
    m.cap(RING, ROOF, MEMBRANE)
    for w in m.walls(RING):
        w.box(w.length / 2, ROOF - .1, w.length, .18, .2, COPING)
    west_wall(m)
    north_wall(m)
    street_wall(m)
    court_wall(m)
    court(m)
    solar(m)
    roof(m)
