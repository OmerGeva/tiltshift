"""Phillip and Patricia Frost Museum of Science, Miami.

Two white panelled wings joined by open galleries, a planetarium sphere in
their elbow, and a tapering aquarium under a thin pierced canopy. Outlines and
heights follow the 2024 USGS survey. X and Y are metres east and north of the
lot origin. Zero is the street beside the planetarium. The plaza is 3.65 m up.
"""
from math import asin, atan2, cos, hypot, pi, radians, sin, sqrt, tau
from art import (along, circle, clear_glass, edges, glass, leaf, metal, pavers,
                 rectangle, standing_seam, warm, water, window)

DECK, ROOF, TOP = 3.65, 24.4, 25.7
FLOORS = (7.9, 12.15, 16.4, 20.4)
TILT = radians(24.67)

WHITE = "eef0ef"
PANEL = "e9ecec"
PARAPET = "f3f4f2"
TEAL = "7ccabf"
CONCRETE = "a9adac"
SOFFIT = "b9a68c"
ROOFTOP = "d5d8d5"
CANOPY = "dcdedb"
SHADE = "4b5355"
DARK = "293238"
PAVING = pavers("d3d0c7")
SOLAR = glass("34486a")
PANE = glass("35505f")
STEEL = metal("dfe4e4")
GREEN = leaf("5f8048")
SHRUB = leaf("76904f")
LIT = (warm("cfae7a"), window("a9b9bb"), warm("b99a70"))

# The two wings share one roof. The first four walls carry the white panels.
NW, NE = (-27.3, 23.3), (28., 48.7)
WN, SW, SE = (-55.5, -20.7), (-55., -55.3), (-27.6, -58.9)
EAST_END = (35.4, 32.1)
ELBOW = [(-27.5, 12.6), (-27.5, -1), (-28.6, -5.5), (-31.5, -9.3), (-35, -12), (-45.6, -16)]
COURT = [(-27.8, -58.6), (-28.6, -27), (-28.6, -16), (-27, -10), (-20, -2),
         (38.7, 24.7), EAST_END]
WINGS = [SW, SE, *COURT[1:6], NE, NW, *ELBOW, WN]
NORTH_CORE = [(-24, -.5), (37.4, 27.65), NE, NW, (-27.5, 12.8), (-24, 12.8)]
WEST_CORE = [SW, (-31.6, -58.38), (-31.6, -20), (-36, -16.2), (-44.4, -19.1), (-45.7, -16.1), WN]

ATRIUM = [(-28.6, -26), (-21.8, -26), (-21.5, -15.5), (-19.5, -10.5), (-15.3, -6.3),
          (38.4, 16.7), (38.2, 24.1), (-20, -2), (-27, -10), (-28.6, -16)]
LIFT = [(-17, -7.5), (-20, -4), (-23, -6.5), (-26.5, -12), (-27.5, -16), (-23, -17), (-21, -11.5)]
VESSEL = [(-22, -26.5), (-22, -41), (-21, -46.5), (-18.5, -50), (-14.5, -52.6), (-10, -53.5),
          (-4, -52), (1.5, -48.9), (14, -43.5), (22.5, -36.5), (27, -30), (31, -23.8),
          (36.5, -14.3), (43, -5), (48, 2), (49.5, 6.5), (49.7, 12), (49.3, 17.2), (47.5, 20),
          (44, 20.5), (38.4, 16.7), (12, 5.4), (-15.3, -6.3), (-19.5, -10.5), (-21.5, -15.5)]
OPENINGS = [[(5, -3), (6, -1.2), (8.5, -.4), (11, -.9), (12.6, -4.5), (12.2, -7), (10.8, -6.8)],
            [(13.2, .6), (14.4, -.5), (18, -.4), (18, 2.6), (16.6, 3.4)],
            [(25.3, -3), (30.6, -3), (30.8, -1.8), (29.4, 1.6), (28.3, 2), (25.4, -.4)],
            [(38.2, 9.6), (39.2, 8.4), (44, 7.4), (44.8, 8.4), (44.8, 14.4), (43.4, 15.7), (38.5, 13.4)]]
ORB = (-41.38, 1.05, 7.84, 13.28)
POOL = (0, -26.3, 15.3)

PLAZA = [(-29, -57.6), (-19, -57.6), (-10, -56.2), (-3, -54.6), (2.6, -51.2), (15.3, -45.8),
         (24.5, -38.2), (29.2, -31.4), (33.2, -25), (38.6, -15.7), (45.1, -6.4), (50.4, 1),
         (52, 6), (52.2, 12), (51.8, 18.3), (49.2, 22.2), (43.2, 25), (32, 50.4), (27.4, 48.4),
         (36, 28), (-22, 1), (-30, -14)]
# Plaza edge to the ground: stairs at the two mouths, planted banks between.
STAIRS = {0, 11, 12, 13, 14, 15, 16}

PLACE = dict(
    name="Frost Museum of Science", at=[-80.1879, 25.78537], angle=0, group="attraction",
    view=[-8, -4, 9, 18.35, 58, 122], anchor=[-5, -8, 31], detail=130,
    replace=[WINGS, circle(*ORB[:2], ORB[3], 20), VESSEL, ATRIUM],
)


def u(x, y):
    """Metres along and in from the north wing's street corner."""
    return (NW[0]+x*cos(TILT)+y*sin(TILT), NW[1]+x*sin(TILT)-y*cos(TILT))


def outset(ring, d):
    """Move each corner of a counterclockwise ring out by d."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        p, q = hypot(b[0]-a[0], b[1]-a[1]), hypot(c[0]-b[0], c[1]-b[1])
        n = ((b[1]-a[1])/p, (a[0]-b[0])/p)
        t = ((c[1]-b[1])/q, (b[0]-c[0])/q)
        k = d/max(.45, 1+n[0]*t[0]+n[1]*t[1])
        out.append((b[0]+(n[0]+t[0])*k, b[1]+(n[1]+t[1])*k))
    return out


def opening(side, c, r, columns):
    """Window groups read from photographs: paired rows and ragged clusters."""
    key = (c*7+r*13+c*r*3+side*5) % 11
    if side in (0, 1):                               # north, east return
        return r in (2, 3, 5, 6, 12, 13) and c % 8 not in (0, 7) and 1 < c < columns-2 and key < 6
    if side == 2:                                    # west, counted from the north end
        if c < 9:
            return (r in (14, 15, 16) and 1 <= c < 8) or (r in (4, 5, 7, 8) and c % 4 and key < 7)
        return r in (3, 6, 7, 10, 13, 14, 16) and c % 5 not in (0, 1) and key < 8
    return r in (2, 3, 5, 6, 8, 9, 12, 13, 15, 16) and c % 7 not in (0, 6) and key < 7


def screen(m, side, a, b):
    """White square panels, each a shallow pillow, with windows let into some."""
    wall = m.wall(a, b)
    base, rows = 2.6, 19
    n = round(wall.length/1.24)
    w, h = wall.length/n, (TOP-base)/rows
    if not m.detail:
        wall.panel(wall.length/2, base, wall.length, TOP-base, PANEL, .12)
    for r in range(rows):
        z = TOP-(r+1)*h
        for c in range(n):
            s = (c+.5)*w
            if opening(side, c, r, n):
                key = (c*5+r*11+side*7) % 17
                tint = LIT[key] if key < 3 else PANE
                if m.detail:
                    wall.panel(s, z, w, h, PANEL, .02)
                    wall.panel(s, z+h*.17, w*.68, h*.66, tint, .06)
                else:
                    wall.panel(s, z+h*.17, w*.68, h*.66, tint, .2)
            elif m.detail:
                p = [wall.pt(s-w/2, z, .02), wall.pt(s+w/2, z, .02),
                     wall.pt(s+w/2, z+h, .02), wall.pt(s-w/2, z+h, .02)]
                # The high point wanders, which gives the wall its woven shadow.
                peak = wall.pt(s+(.2 if (c+r) % 2 else -.2)*w, z+h*(.6 if r % 2 else .4), .16)
                for i in range(4):
                    m.tri(p[i], p[(i+1) % 4], peak, PANEL)
    # Closed top and foot, so the screen reads as a slab in front of the floors.
    for z, flip in ((TOP, 1), (base, 0)):
        q = [wall.pt(0, z, .02), wall.pt(wall.length, z, .02),
             wall.pt(wall.length, z, -.4), wall.pt(0, z, -.4)]
        m.quad(*(q if flip else q[::-1]), PARAPET)
    m.quad(wall.pt(wall.length, ROOF, -.4), wall.pt(0, ROOF, -.4),
           wall.pt(0, TOP, -.4), wall.pt(wall.length, TOP, -.4), PARAPET)


def gallery(m, path, floors, rail=True):
    """White solid balustrades along the open edge of each floor."""
    for z in floors:
        for a, b in zip(path, path[1:]):
            x, y = along(a, b, .5)
            m.box(x, y, z-.4, hypot(b[0]-a[0], b[1]-a[1])+.12, .2, 1.35, PARAPET,
                  atan2(b[1]-a[1], b[0]-a[0]))
            if m.detail and rail:
                m.wire((*a, z+1.3), (*b, z+1.3), .04, STEEL)


def wings(m):
    for core in (NORTH_CORE, WEST_CORE):
        m.prism(outset(core, -.42), DECK, ROOF-.6, TEAL, cap=False)
    # Parking level, set back behind a line of posts.
    m.prism(outset(WINGS, -1.6), 0, DECK, SHADE, cap=False)
    inner = outset(WINGS, -.3)
    for z in FLOORS:
        m.prism(inner, z-.35, z, WHITE, cap="c9cbc7", bottom=True)
    m.prism(inner, DECK-1.05, DECK, CONCRETE, cap=PAVING, bottom=True)
    m.prism(outset(WINGS, -.03), ROOF-.7, ROOF, WHITE, cap=ROOFTOP)
    m.cap(outset(WINGS, -.03)[::-1], ROOF-.7, SOFFIT)
    walls = [(NE, NW), (EAST_END, NE), (WN, SW), (SW, SE)]
    for side, (a, b) in enumerate(walls):
        screen(m, side, a, b)
        wall = m.wall(a, b)
        n = round(wall.length/7.6)
        for i in range(n+1):
            if side != 1:
                wall.box(.4+(wall.length-.8)*i/n, 0, .8, .8, 2.6, CONCRETE, -.7)
        if side == 0:
            for i in range(n):
                wall.panel(wall.length*(i+.5)/n, .9, 4.6, 1.2,
                           LIT[0] if i % 3 == 1 else DARK, -1.55)
        for i in range(max(2, n//2)):
            m.light(*wall.xy(wall.length*(i+.5)/max(2, n//2), 1.5), 2.2, 9, "7fa6ff")
    dock = m.wall(WN, SW)
    for s in (3.4, 8.2):
        dock.panel(s, 0, 4, 4.6, metal("7b8386"), .26)
    # Teal end walls either side of the galleries, with blank banner panels.
    for a, b, s in ((NW, (-27.5, 12.8), 5.4), ((-45.7, -16.1), WN, 5.4)):
        end = m.wall(a, b)
        end.panel(end.length/2, DECK, end.length, ROOF-.7-DECK, TEAL, -.2)
        end.panel(s, 15.1, 7.8, 7.6, "23375c", -.1)
        if m.detail:
            for z in FLOORS:
                end.panel(end.length/2, z, end.length, .06, "63b0a6", -.17)
    gallery(m, ELBOW, FLOORS)
    gallery(m, COURT, FLOORS)
    gallery(m, [NW, ELBOW[0]], (), False)
    # Doors and rooms behind the galleries.
    backs = [((-24.3, 12.4), (-24.3, 0), 4), ((-36, -16.6), (-44.2, -19.5), 3),
             ((-23, -.5), (37, 27.05), 17), ((-31.95, -57), (-31.95, -21), 10)]
    for j, (a, b, n) in enumerate(backs):
        wall = m.wall(a, b)
        for f, z in enumerate((DECK, *FLOORS)):
            for i in range(n):
                key = (i*7+f*5+j*3+i*f) % 9
                if key < 6:
                    lamp = key < 2
                    if m.detail or lamp or key < 4:
                        wall.panel(wall.length*(i+.5)/n, z+.05, 2.2 if j > 1 else 1.3, 2.6,
                                   LIT[key] if lamp else PANE, .5)
    if m.detail:
        for a, b in list(zip(COURT, COURT[1:]))[:5]:
            k = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/8.4))
            for i in range(k):
                x, y = along(a, b, (i+.5)/k)
                t = atan2(b[1]-a[1], b[0]-a[0])
                m.column(x-.9*sin(t), y+.9*cos(t), DECK, .42, ROOF-.7-DECK, WHITE, 8, cap=False)


def plant(m, x, y, z, w, d, h, angle=0, tint=GREEN):
    m.box(x, y, z, w, d, h, tint, angle, bottom=False)


def rooftops(m):
    # North wing. Cooling units, plant rooms, a long sloped roof and solar arrays.
    for x, y in ((-11.6, 25.3), (-4.7, 28.6)):
        m.box(x, y, ROOF, 6, 5.4, 1.42, metal("aab1b0"), TILT)
        for t in (-1.5, 1.5):
            m.column(x+t*cos(TILT), y+t*sin(TILT), ROOF+1.42, 1.15, .12, DARK, 10)
    m.box(-7.3, 20.7, ROOF, 22.6, 5, 3.6, WHITE, TILT, top="cfd3d1")
    m.box(-14.4, 13.1, ROOF, 5.4, 8.6, 3.6, WHITE, TILT, top="cfd3d1")
    if m.detail:
        m.box(-9.8, 19.5, ROOF+3.6, 4, 2.2, 1.1, metal("b4bbba"), TILT)
        m.box(-1.2, 23.4, ROOF+3.6, 3, 2, .9, metal("b4bbba"), TILT)
        for i in range(5):
            a = along((-15.4, 15), (1.6, 22.8), i/4)
            m.box(a[0]+1.05, a[1]-2.3, ROOF, 1.1, .1, 2.2, PANE if i % 3 else LIT[0], TILT)
    low = [(p, ROOF+.45) for p in (u(30, 18.6), u(55, 18.6))]
    high = [(p, ROOF+1.25) for p in (u(55, 13), u(30, 13))]
    ring = [p for p, _ in low+high]
    top = [(*p, z) for p, z in low+high]
    m.quad(*top, standing_seam("c9cecc"))
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], ROOF), (*ring[j], ROOF), top[j], top[i], WHITE)
    for x, y, w, d in ((48.4, 3.2, 18, 3.4), (32.6, 4.2, 7, 4), (44.6, 20.6, 15.6, 7.6),
                       (56, 19.6, 5.4, 9)):
        rows = max(2, round(d/1.75))
        for i in range(rows if m.detail else 1):
            deep = d/rows if m.detail else d
            p = u(x, y+(i+.5)*deep-d/2)
            m.box(*p, ROOF+.4, w, deep-(.34 if m.detail else 0), .3, SOLAR, TILT)
    for y0, h in ((20, 1.7), (15.2, .9), (9.6, 1.4), (4.6, 1)):
        plant(m, -22.7, y0, ROOF, 1.9, 4.2, h, tint=GREEN if h > 1 else SHRUB)
    plant(m, 9.4, 20.6, ROOF, 8, 2.4, .8, TILT, SHRUB)
    # West wing. Stair and plant house, solar pergola and planted edges.
    m.box(-45.2, -41.2, ROOF, 9.4, 10.3, 3.6, WHITE, top="cfd3d1")
    m.box(-37.5, -41.2, ROOF, 6, 10.4, 8.5, WHITE, top="cfd3d1")
    if m.detail:
        m.box(-37.5, -41.2, ROOF+8.5, 5.5, 9.9, .02, "aeb5b4", bottom=False)
        for y in (-44.4, -41.2, -38):
            m.box(-49.95, y, ROOF, .12, 2, 2.3, PANE)
    m.box(-41, -24, ROOF+1.6, 10.6, 5.8, .22, SOLAR)
    for x in (-45.9, -36.1):
        for y in (-26.5, -21.5):
            m.box(x, y, ROOF, .2, .2, 1.6, STEEL)
    for x, y, w, d, h in ((-53.5, -39, 1.6, 21, .6), (-47.4, -53.8, 9, 1.8, 1.5),
                          (-50.2, -24.6, 2.6, 4.4, 1.7), (-53, -26.8, 2.4, 2.6, 2.6),
                          (-41.5, -29.9, 6.5, 1.8, 1.4), (-33.5, -41, 1.1, 9, .9)):
        plant(m, x, y, ROOF, w, d, h, tint=GREEN if h > 1 else SHRUB)


def lift_tower(m):
    m.prism(LIFT, DECK, 24.9, glass("60777c"), cap=False)
    m.prism(LIFT, 24.9, 31.1, WHITE, cap="d2d6d4")
    if m.detail:
        for x, y in LIFT:
            m.beam((x, y, DECK), (x, y, 24.9), .16, "d9a53a", 4)
        for z in FLOORS[1::2]:
            m.edge(LIFT, z, .1, "d9a53a", 4)
        m.edge(LIFT, 26.9, .07, "c5caca", 4)


def atrium(m):
    m.cap(ATRIUM, 24.62, clear_glass("b8d0d6"))
    # White steel grid. The rails follow the bend between the two wings.
    outer = [(-28.6, -26), (-28.6, -16), (-27, -10), (-20, -2), (38.2, 24.1)]
    inner = [(-21.8, -26), (-21.5, -15.5), (-19.5, -10.5), (-15.3, -6.3), (38.4, 16.7)]
    for t in (0, .33, .67, 1) if m.detail else (0, .5, 1):
        line = [along(a, b, t) for a, b in zip(outer, inner)]
        m.rail([(*p, 24.68) for p in line], .15, WHITE, 4)
    for k, n in enumerate((5, 3, 4, 26) if m.detail else (2, 1, 1, 9)):
        for i in range(n):
            t = i/n
            m.beam((*along(outer[k], outer[k+1], t), 24.7), (*along(inner[k], inner[k+1], t), 24.7),
                   .13 if m.detail else .24, WHITE, 4)
    # Bridges cross the open court to the aquarium levels.
    for x, z in ((6, 12.15), (6, 16.4), (27, 16.4)):
        p, q = (x-4.4, .4593*(x-4.4)+7.2), (x, .4362*x-1.6)
        c = along(p, q, .5)
        a = atan2(q[1]-p[1], q[0]-p[0])
        m.box(*c, z-.6, hypot(q[0]-p[0], q[1]-p[1])+1.6, 3.2, .6, WHITE, a, top=PAVING)
        if m.detail:
            for side in (-1.55, 1.55):
                m.box(c[0]-side*sin(a), c[1]+side*cos(a), z, 9, .06, 1.1, glass("a9c3c6"), a)
    m.box(-25.1, -35.6, 15.8, 8.2, 4.4, .6, WHITE, top=PAVING)
    for y in (-37.7, -33.5):
        m.box(-25.1, y, 16.4, 7.2, .1, 1.15, PARAPET)


def foot(i, p):
    """Where the aquarium wall lands. The northeast prow leans out furthest."""
    lean = {13: .5, 14: .75, 15: .95, 16: 1, 17: 1, 18: .95, 19: .7, 12: .25, 20: .4}.get(i, .1)
    cx, cy = (24, -3) if 9 <= i <= 21 else (-3, -28)
    d = hypot(cx-p[0], cy-p[1])
    k = (2.2+9*lean)/d
    return p[0]+(cx-p[0])*k, p[1]+(cy-p[1])*k


def aquarium(m):
    top = outset(VESSEL, -1.9)
    base = [foot(i, p) for i, p in enumerate(top)]
    n = len(top)
    mouth = range(8, 13)                                   # entrance, southeast flank
    z1, zm = 17.4, 9.9
    t = (zm-DECK)/(z1-DECK)
    for i in range(n):
        j = (i+1) % n
        a, b = top[i], top[j]
        c, d = base[i], base[j]
        if i in mouth:
            c, d = along(c, a, t), along(d, b, t)
        z = zm if i in mouth else DECK
        m.quad((*c, z), (*d, z), (*b, z1), (*a, z1), WHITE)
        m.quad((*b, 16.4), (*a, 16.4), (*a, z1), (*b, z1), PARAPET)
    m.cap(top, 16.4, PAVING)
    # Shop front behind the mouth, its ceiling and the leaning columns.
    lip = [along(base[i], top[i], t) for i in range(8, 14)]
    back = [(8, -34), (15, -28.5), (20, -22), (24, -15), (30, -8), (34, -2)]
    for i in range(5):
        m.quad((*lip[i+1], zm), (*lip[i], zm), (*back[i], zm), (*back[i+1], zm), "6d6a64")
        front = m.wall(back[i], back[i+1])
        k = 4 if m.detail else 2
        for q in range(k):
            tint = LIT[0] if (i*3+q) % 4 == 1 else PANE
            front.panel((q+.5)*front.length/k, DECK, front.length/k-.12, zm-DECK, tint)
        front.panel(front.length/2, DECK, front.length, zm-DECK, DARK, 0)
        p = along(lip[i], back[i], .2)
        m.beam((p[0]-.5, p[1]+.5, DECK), (*p, zm), .5, CONCRETE, 8 if m.detail else 5)
    for a, b, c in ((base[8], lip[0], back[0]), (lip[5], base[13], back[5])):
        za, zb = (DECK, zm) if a is base[8] else (zm, DECK)
        zc = DECK
        m.tri((*a, za), (*b, zb), (*c, zc), CONCRETE)
        m.tri((*c, zc), (*b, zb), (*a, za), CONCRETE)
        lintel = b if a is base[8] else a
        m.tri((*lintel, zm), (*c, zc), (*c, zm), CONCRETE)
        m.tri((*c, zm), (*c, zc), (*lintel, zm), CONCRETE)
    if m.detail:
        seams(m, base, top, mouth, z1, zm)
        m.edge(outset(top, -.1), z1+.35, .05, STEEL, 4)
    canopy(m)


def seams(m, base, top, mouth, z1, zm):
    """Slanting joints of the tiled wall."""
    steps = [0]
    for a, b in edges(top):
        steps.append(steps[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    total = steps[-1]

    def at(s, t):
        s %= total
        i = max(k for k in range(len(top)) if steps[k] <= s+1e-9)
        f = (s-steps[i])/(steps[i+1]-steps[i])
        p, q = along(base[i], base[(i+1) % len(base)], f), along(top[i], top[(i+1) % len(top)], f)
        x, y = along(p, q, t)
        nx, ny = q[0]-24 if i > 8 else q[0]+3, q[1]+3 if i > 8 else q[1]+28
        d = hypot(nx, ny) or 1
        return (x+nx/d*.05, y+ny/d*.05, DECK+(z1-DECK)*t), i

    count = round(total/4.4)
    for k in range(count):
        s0 = k*total/count
        if s0 > steps[18]:                                 # plain wall on the court
            break
        for j in range(4):
            (a, i), (b, h) = at(s0+j*2.6, j/4), at(s0+(j+1)*2.6, (j+1)/4)
            if (i in mouth or h in mouth) and j < 2:
                continue
            if i == h:
                m.wire(a, b, .035, "a5abab")
        for t in (.3, .72):
            (a, i), (b, h) = at(s0+10.4*t, t), at(s0+10.4*t+2.6, t-.17)
            if i == h and i not in mouth:
                m.wire(a, b, .03, "a5abab")


def canopy(m):
    under, rim = outset(VESSEL, -1.1), VESSEL
    m.sides(under, 22.75, rim, 23.35, CANOPY)
    m.sides(rim, 23.35, rim, 23.8, CANOPY)
    m.cap(rim, 23.8, CANOPY, OPENINGS)
    lower = [p[::-1] for p in OPENINGS]
    m.cap(under[::-1], 22.75, SOFFIT, lower)
    for hole in lower:
        m.sides(hole, 22.75, hole, 23.8, WHITE)
    posts = [(-18.6, -34), (-17, -46), (-6, -48.4), (10, -41.8), (22, -32), (30, -20), (37, -9),
             (44.6, 3), (46, 16), (34, 11.6), (20, 5.6), (5, -.6), (-11, -7.6), (22, -8), (35, 3)]
    for x, y in posts:
        m.column(x, y, 16.4, .32, 6.4, WHITE, 8 if m.detail else 4, cap=False)
    x, y, r = POOL
    m.column(x, y, 16.4, 12.6, .9, WHITE, 28 if m.detail else 16, cap=water("2d86a6"))
    # Pleated white cover over the tank, a little above the canopy.
    m.column(x, y, 23.8, 13.4, 2.1, SHADE, 24 if m.detail else 14, cap=False)
    a = radians(-35)
    ca, sa = cos(a), sin(a)

    def at(s, t, z):
        return x+s*ca-t*sa, y+s*sa+t*ca, z
    n, w = 6, 2*(r-.35)/6
    half = lambda t: max(3.6, sqrt(max(0, r*r-t*t)))
    for i in range(n):
        t0, t1, t2 = (-(r-.35)+w*(i+k) for k in (0, .5, 1))
        lo, mid, hi = half(t0), half(t1), half(t2)
        for p, q, zp, zq, sp, sq in ((t0, t1, 25.95, 27.25, lo, mid), (t1, t2, 27.25, 25.95, mid, hi)):
            m.quad(at(-sp, p, zp), at(sp, p, zp), at(sq, q, zq), at(-sq, q, zq), "f4f5f3")
        for s in (1, -1):
            ends = [at(s*lo, t0, 25.95), at(s*hi, t2, 25.95), at(s*mid, t1, 27.25)]
            m.tri(*(ends if s > 0 else ends[::-1]), "dfe2e1")
    m.cap(circle(x, y, r-.7, 16)[::-1], 25.9, "d8dbd9")
    # Solar arrays laid flat between the openings.
    for px, py, pw, pd in ((20.6, -6, 10.4, 6), (28.4, 7, 14, 4.2), (36.4, 5.2, 6, 7)):
        rows = 4 if m.detail else 1
        for i in range(rows):
            v = (i+.5)*pd/rows-pd/2
            m.box(px-v*sin(TILT), py+v*cos(TILT), 23.86, pw, pd/rows-(.35 if m.detail else 0),
                  .14, SOLAR, TILT, bottom=False)


def planetarium(m):
    x, y, z, r = ORB
    n, rows = (40, 14) if m.detail else (20, 7)
    low = -asin(z/r)

    def at(i, j):
        t = low+(pi/2-low)*j/rows
        b = tau*i/n
        return x+r*cos(t)*cos(b), y+r*cos(t)*sin(b), z+r*sin(t)
    for j in range(rows):
        for i in range(n):
            a, b, c, d = at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)
            # An exposed concrete cradle under the shell, on the gallery side.
            b0 = (tau*(i+.5)/n+pi) % tau-pi
            swing = (b0+.55)/1.25
            tint = "7f8a92" if abs(swing) < 1 and (a[2]+c[2])/2 < 7.6*cos(swing*pi/2) else WHITE
            if j == rows-1:
                m.tri(a, b, d, tint)
            else:
                m.quad(a, b, c, d, tint)
    if m.detail:
        def skin(i, j):
            return tuple(c+(p-c)*1.004 for p, c in zip(at(i, j), (x, y, z)))
        # Shell joints run along the mesh, two facets apart.
        for i in range(0, n, 2):
            for j in range(rows-1):
                m.wire(skin(i, j), skin(i, j+1), .045, "a4aaac")
        for i in range(n):
            m.wire(skin(i, 6), skin(i+1, 6), .055, "8f9699")


def grounds(m):
    m.prism(PLAZA, 0, DECK, CONCRETE, cap=PAVING)
    out = outset(PLAZA, 4.2)
    out[0], out[17] = (-29, -61.8), (35.8, 52.1)           # square ends
    n = 8 if m.detail else 1
    for i in range(17):
        j = i+1
        a, b, c, d = PLAZA[i], PLAZA[j], out[i], out[j]
        if i in STAIRS and m.detail:
            for k in range(n):
                p, q = along(a, c, k/n), along(b, d, k/n)
                e, f = along(a, c, (k+1)/n), along(b, d, (k+1)/n)
                z, y = DECK*(1-k/n), DECK*(1-(k+1)/n)
                if k:
                    m.quad((*p, y), (*q, y), (*q, z), (*p, z), CONCRETE)
                if k < n-1:
                    m.quad((*p, y), (*e, y), (*f, y), (*q, y), PAVING)
        else:
            m.quad((*c, .03), (*d, .03), (*b, DECK), (*a, DECK),
                   PAVING if i in STAIRS else SHRUB)
    # Close the ends of the bank and stairs.
    for i, flip in ((0, 0), (17, 1)):
        p = [(*PLAZA[i], 0), (*out[i], 0), (*PLAZA[i], DECK)]
        m.tri(*(p[::-1] if flip else p), CONCRETE)
        m.tri(*(p if flip else p[::-1]), CONCRETE)
    # Upper terrace and retaining wall behind the planetarium.
    terrace = [(-27.6, 19), (-31.6, 16.6), (-34, 9), (-46, -11), (-54.6, -15), (-55.4, -20.6),
               (-45.6, -16), (-35, -12), (-31.5, -9.3), (-28.6, -5.5), (-27.5, -1)]
    m.prism(terrace, 0, DECK, CONCRETE, cap=PAVING)
    if m.detail:
        m.rail([(*p, DECK+1) for p in terrace[:3]], .05, STEEL, 4)
        m.rail([(*p, DECK+1) for p in terrace[3:6]], .05, STEEL, 4)
    # Grass bed around the sphere.
    x, y = ORB[:2]
    arc = [radians(a) for a in range(72, 243, 19)]
    for a, b in zip(arc, arc[1:]):
        p = [(x+q*cos(t), y+q*sin(t)) for q, t in ((12.4, a), (15.2, a), (15.2, b), (12.4, b))]
        m.prism([p[0], p[1], p[2], p[3]], 0, .5, SHRUB)
    for px, py, h in ((-31.5, 19.8, 5.8), (-34, 18.6, 5.1), (-55.6, -9, 5.4), (-54.6, -11.6, 4.6)):
        m.tree(px, py, 0, h, "palm")
    for px, py, h in ((41.8, 11.6, 6.6), (28, -.8, 6), (8.6, -3.4, 4.6)):
        m.tree(px, py, 16.4, h, "oak")
    for px, py, h in ((-4, -57.6, 5), (8, -52, 5.6), (20.6, -45, 5.4), (30, -35.2, 6), (36, -25.4, 5.4)):
        m.tree(px, py, 1, h, "palm" if h < 5.5 else "oak")
    for px, py in ((-24, -45), (-24, -30), (-12, -3), (8, 6), (28, 15), (24, -28), (34, -12)):
        m.light(px, py, DECK+4, 8, "ffd6a0")
    for px, py in ((-52, 11), (-57, -2)):
        m.light(px, py, .8, 12, "8aa9ff")


def build(m):
    grounds(m)
    wings(m)
    rooftops(m)
    atrium(m)
    lift_tower(m)
    aquarium(m)
    planetarium(m)
