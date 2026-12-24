"""Baker House. A brick wave to the river, two climbing stair halls behind.

The plan comes from MassGIS and USGS survey data in metres, registered to the
laser roof. Bays, sashes and stair slopes are original, estimated design.
"""
from math import hypot
import numpy as np
import mapbox_earcut as earcut
from art import brick, metal, glass, window, along
from details import cafe

PLACE = dict(name="Baker House", at=[-71.09579644, 42.35667987], angle=0,
             group="building", view=[2, -2, 8, 17.75, 58, -24], detail=60,
             replace=[[.6, -3.3, 4, 9]])

BRICK = brick("a96a59")
DEEP = brick("965a4b")
STUCCO = "b36d57"
CONCRETE = "b9b4a6"
LIME = "cdc8ba"
ROOF = "bcc0bc"
WHITE = "cfcec6"
COPING = metal("a9b0ab")
BRONZE = metal("5d5650")
FRAME = "e6e1d4"
DARK = glass("44545e")
LIT = window("ffd49a")
STEEL = metal("7c8582")
WOOD = "a8703f"

BASE, FLOOR, DECK, TOP = 1.65, 2.835, 18.67, 19.6

# River front, west to east. Straight runs and arcs (centre radius sampled).
SOUTH = [(-37.4, -38.3), (-7.63, 2.33), (-7.08, 3.11), (-6.41, 3.81), (-5.22, 4.62),
         (-3.86, 5.11), (-2.42, 5.25), (-.54, 4.88), (9.19, -1.04), (10.87, -1.89),
         (13.45, -2.58), (16.12, -2.64), (18.72, -2.07), (21.12, -.9), (23.17, .81),
         (24.03, 1.83), (29.35, 11.06), (30.7, 12.18), (32.52, 12.93), (34.0, 13.1),
         (35.93, 12.74), (52.5, 3.05)]
# Stepped east end and the back of the east wing.
EAST = [(52.5, 3.05), (53.9, 5.6), (52.4, 6.5), (53.0, 8.7), (51.4, 9.7), (51.8, 11.2),
        (49.2, 12.8), (50.0, 15.1), (49.6, 16.0), (39.6, 21.8), (35.0, 24.6)]
# The projecting stair hood, its notch and the west stair.
HOOD = [(35.0, 24.6), (33.7, 26.3), (33.6, 28.3), (33.0, 29.3), (30.8, 30.3), (30.2, 29.7)]
N, C, W = (16.6, 11.3), (2.5, 19.4), (-19.4, 9.5)
WEST = [(-19.4, 9.5), (-19.7, 7.3), (-24.4, 5.1), (-24.6, -2.6), (-40.5, -9.7)]
TEETH = [(-40.5, -9.7), (-40.2, -10.9), (-41.0, -13.7), (-40.5, -14.4), (-41.0, -16.8),
         (-40.7, -18.3), (-41.3, -21.0), (-41.0, -22.1), (-41.6, -25.2), (-41.3, -26.8)]
TIP = [(-41.3, -26.8), (-43.5, -30.3), (-42.1, -31.4), (-42.6, -32.7), (-41.0, -33.6),
       (-41.2, -35.3), (-39.1, -36.8), (-37.4, -38.3)]
OUT = 1.9  # projection of the climbing stairs beyond the brick, estimated


def occupied(side, row, bay):
    return (bay*37 + row*61 + side*29 + bay*row*13) % 11 < 3


def inset(ring, d):
    """Mitred inward offset of a counterclockwise ring."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (b[0]-a[0], b[1]-a[1]), (c[0]-b[0], c[1]-b[1])
        lu, lv = hypot(*u), hypot(*v)
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/max(.35, 1+p[0]*q[0]+p[1]*q[1])
        out.append((b[0]+(p[0]+q[0])*k, b[1]+(p[1]+q[1])*k))
    return out


def chain(*runs):
    ring = []
    for run in runs:
        for p in run:
            if not ring or hypot(p[0]-ring[-1][0], p[1]-ring[-1][1]) > .02:
                ring.append(p)
    return ring[:-1] if hypot(ring[0][0]-ring[-1][0], ring[0][1]-ring[-1][1]) < .02 else ring


def meet(a, b, c, d):
    ux, uy, vx, vy = b[0]-a[0], b[1]-a[1], d[0]-c[0], d[1]-c[1]
    t = ((c[0]-a[0])*vy-(c[1]-a[1])*vx)/(ux*vy-uy*vx)
    return a[0]+t*ux, a[1]+t*uy


def elevation(m, wall, points, paint, out=0):
    """Fill one polygon drawn in distance and height on a wall."""
    xy = np.array(points, dtype=np.float64)
    for tri in earcut.triangulate_float64(xy, np.array([len(points)], dtype=np.uint32)).reshape(-1, 3):
        a, b, c = [points[i] for i in tri]
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            b, c = c, b
        m.tri(*[wall.pt(*p, out) for p in (a, b, c)], paint)


def sash(m, w, s, z, wide, high, on):
    """Painted frame, dark or lit pane and one meeting rail."""
    w.panel(s, z, wide, high, FRAME, .05)
    w.panel(s, z+.11, wide-.22, high-.22, LIT if on else DARK, .1)
    if m.detail:
        w.panel(s, z+high*.5, wide-.2, .08, FRAME, .14)


def ribbon(m, w, start, stop, z, high, side, row):
    """Joined stair hall sashes, with occupied bays lit one at a time."""
    n = max(1, round((stop-start)/1.22))
    step = (stop-start)/n
    w.panel((start+stop)/2, z, stop-start, high, FRAME, .05)
    if not m.detail:
        w.panel((start+stop)/2, z+.12, stop-start-.24, high-.24, DARK, .1)
    for i in range(n):
        on = occupied(side, row, i)
        s = start+(i+.5)*step
        if m.detail or on:
            w.panel(s, z+.12, step-.22, high-.24, LIT if on else DARK, .1 if m.detail else .15)


def river_front(m):
    """Every window sits on a flat facet. Short piers turn the curve."""
    lengths = [0]
    for a, b in zip(SOUTH, SOUTH[1:]):
        lengths.append(lengths[-1]+hypot(b[0]-a[0], b[1]-a[1]))

    def at(s):
        for i in range(len(SOUTH)-1):
            if s <= lengths[i+1]+1e-6:
                return along(SOUTH[i], SOUTH[i+1], (s-lengths[i])/(lengths[i+1]-lengths[i]))
        return SOUTH[-1]

    n = 44
    pitch = lengths[-1]/n
    line = [SOUTH[0]]
    for i in range(n):
        line += [at((i+.5)*pitch-.78), at((i+.5)*pitch+.78)]
    line.append(SOUTH[-1])
    for i, (a, b) in enumerate(zip(line, line[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, TOP-BASE, BRICK, 0)
        if not i % 2:
            continue
        for row in range(6):
            z = BASE+.86+row*FLOOR
            sash(m, w, w.length/2, z, 1.42, 1.42, occupied(1, row, i//2))
            if m.detail:
                w.panel(w.length/2, z-.12, 1.52, .12, CONCRETE, .09)
    return line


def stair(m, a, b, profile, side, falling=False):
    """A stucco stair hall. Its underside climbs one floor per flight."""
    w = m.wall(a, b)
    L = w.length
    elevation(m, w, [*profile, (L, TOP), (0, TOP)], STUCCO)
    for (s, z), (t, y) in zip(profile, profile[1:]):
        m.quad(w.pt(s, z, -OUT), w.pt(t, y, -OUT), w.pt(t, y), w.pt(s, z), STUCCO)
    # Stepped glazing follows the treads; level ribbons light the lounges.
    n = int((L-1.4)/1.3)
    for i in range(n):
        s = .95+i*1.3
        for (p, z), (q, y) in zip(profile, profile[1:]):
            if p <= s <= q:
                base = z+(y-z)*(s-p)/(q-p)
        sash(m, w, s, base+1.05, 1.18, 1.4, occupied(side, 7, i))
    for row, size in ((3, 5.6), (4, 9.4), (5, 13.4)):
        start, stop = (L-size, L-.55) if falling else (.55, size)
        ribbon(m, w, start, stop, BASE+.86+row*FLOOR, 1.45, side, row)
    if m.detail:
        for (s, z), (t, y) in zip(profile, profile[1:]):
            m.beam(w.pt(s, z, .03), w.pt(t, y, .03), .07, COPING, 4)


def openings(m, a, b, side, count, rows, wide=1.1, margin=.8, high=1.25):
    w = m.wall(a, b)
    for i in range(count):
        for row in rows:
            sash(m, w, margin+(w.length-2*margin)*(i+.5)/count,
                 BASE+.95+row*FLOOR, wide, high, occupied(side, row, i))


def shell(m):
    south = river_front(m)
    teeth = TEETH if m.detail else [TEETH[0], TEETH[-1]]
    ring = chain(south, EAST, HOOD, [N, C, W], WEST, teeth, TIP)

    # Raised parapet and pale membrane, both on one shared outline.
    lip = inset(ring, .34)
    m.cap(ring, TOP, COPING, holes=[lip[::-1]])
    for p, q in zip(lip, lip[1:]+lip[:1]):
        m.quad((*q, DECK), (*p, DECK), (*p, TOP), (*q, TOP), ROOF)
    m.cap(lip, DECK, ROOF)

    # Recessed concrete garden level under the floating brick wave.
    low = [m.wall(a, b).xy(0, -.32) for a, b in zip(south, south[1:])]
    low.append(m.wall(south[-2], south[-1]).xy(m.wall(south[-2], south[-1]).length, -.32))
    for i, (a, b) in enumerate(zip(low, low[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, -1.05, w.length, BASE+1.05, CONCRETE, 0)
        m.quad((*a, BASE), (*b, BASE), (*south[i+1], BASE), (*south[i], BASE), DEEP)
        if i % 2 and not 25 < i < 40:
            w.panel(w.length/2, .5, 1.3, .82, LIT if occupied(4, 1, i) else DARK, .05)
    for a, b in ((south[0], low[0]), (low[-1], south[-1])):
        m.quad((*a, -1.05), (*b, -1.05), (*b, BASE), (*a, BASE), BRICK)

    for run in (EAST, WEST, teeth, TIP):
        for a, b in zip(run, run[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, -1.05, w.length, TOP+1.05, BRICK, 0)

    # Brick wall behind the two stairs.
    e = m.wall(HOOD[-1], N)
    v = m.wall(C, W)
    e0, e1 = e.xy(e.length, -OUT), e.xy(1.3, -OUT)
    v0, v1 = v.xy(0, -OUT), v.xy(v.length, -OUT)
    n1, c1 = meet(e0, e1, N, C), meet(v0, v1, N, C)
    under = [HOOD[0], (32.9, 25.6), e1, n1, c1, v1, WEST[0]]
    for a, b in zip(under, under[1:]):
        if (a, b) == (n1, c1):
            continue
        w = m.wall(a, b)
        w.panel(w.length/2, -1.05, w.length, 14.6, DEEP, 0)
    # Central stucco wall between the stairs, down to the entrance roof.
    mid = m.wall(N, C)
    M = mid.length
    bend = 9.1
    elevation(m, mid, [(0, 4.3), (bend, 4.5), (13.0, 7.1), (M, 7.1), (M, TOP), (0, TOP)], STUCCO)
    c0 = mid.xy(M-1.9)
    w = m.wall(n1, c0)
    w.panel(w.length/2, -1.05, w.length, 8.3, DEEP, -.06)
    for row, end in ((1, 7.2), (2, 9.0), (3, 11.2), (4, 11.2), (5, 11.2)):
        ribbon(m, mid, .8, end, BASE+.86+row*FLOOR, 1.45, 5, row)
    for i in range(5):
        s = 9.5+i*1.3
        z = 5.55+min(2.6, max(0, (s-bend)*2.6/3.9))
        sash(m, mid, s, z, 1.18, 1.4, occupied(5, 8, i))

    east = [(0, 4.3), (1.5, 4.5), (5.4, 7.15), (7.2, 7.15), (11.1, 9.98), (12.9, 9.98),
            (16.8, 12.8), (e.length, 12.8)]
    west = [(0, 7.1), (1.8, 7.1), (5.8, 9.98), (7.8, 9.98), (11.8, 12.8), (v.length, 12.8)]
    # The east wall runs down toward the notch, so reverse its climb.
    stair(m, HOOD[-1], N, [(e.length-s, z) for s, z in east[::-1]], 2, True)
    stair(m, C, W, west, 3)

    # Chamfered stair hood and its tapered strut.
    for i, (a, b) in enumerate(zip(HOOD, HOOD[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 12.8, w.length, TOP-12.8, STUCCO, 0)
        if i in (1, 3):
            sash(m, w, w.length/2, 15.0, min(1.3, w.length-.3), 1.4, i == 1)
    m.cap([*HOOD, e1, (32.9, 25.6)][::-1], 12.8, STUCCO)
    m.quad((*v1, 12.8), (*v1, TOP), (*W, TOP), (*W, 12.8), STUCCO)
    m.prism([(30.6, 27.7), (31.3, 27.1), (31.6, 27.5), (30.9, 28.1)], 8.4, 12.8, CONCRETE,
            cap=False, roof=[(30.3, 28.6), (32.2, 27.2), (32.9, 28.4), (31.2, 29.6)])

    # Quiet rear bays under the stairs and on the side walls.
    openings(m, e1, n1, 6, 5, (1,), 1.25, 2)
    w = m.wall(e1, n1)
    for i in range(3):
        sash(m, w, 2.2+i*1.5, BASE+.95+2*FLOOR, 1.25, 1.25, occupied(6, 2, i))
    openings(m, c1, v1, 7, 6, (0, 1), 1.25, 2)
    openings(m, WEST[1], WEST[2], 8, 2, range(1, 6), .9)
    openings(m, WEST[2], WEST[3], 9, 3, range(1, 6))
    openings(m, WEST[3], WEST[4], 10, 6, range(1, 6))
    openings(m, EAST[8], EAST[9], 11, 4, range(1, 6), 1.1, .8, .8)
    if m.detail:
        for j in (1, 3, 5, 7):
            openings(m, TEETH[j], TEETH[j+1], 12, 1, range(1, 6), .95)
    else:
        openings(m, TEETH[0], TEETH[-1], 12, 4, range(1, 6), .95)


def roofscape(m):
    # Laser heights: two plant rooms and a two-step stair head.
    m.prism([(-16.4, -1.0), (-9.2, 8.1), (-4.9, 9.9), (-5.3, 13.6), (-7.6, 12.6), (-19.0, 7.5),
             (-18.7, .7)], DECK, 21.66, WHITE, cap=ROOF)
    m.prism([(8.2, 5.5), (10.2, 4.1), (12.7, 2.7), (15.3, 2.2), (17.8, 2.9), (19.6, 4.3),
             (20.5, 6.1), (19.4, 7.4), (11.5, 11.8), (9.7, 12.2), (8.7, 9.5)],
            DECK, 21.65, WHITE, cap=ROOF)
    m.prism([(9.9, 6.0), (12.6, 4.5), (15.3, 9.3), (11.2, 11.3), (10.8, 10.9)], 21.65, 23.75,
            WHITE, cap=ROOF)
    m.prism([(36.4, 19.5), (45.5, 14.3), (43.7, 11.2), (46.6, 10.1), (49.0, 14.3), (48.8, 15.6),
             (36.9, 22.6), (35.6, 22.2)], DECK, 21.66, WHITE, cap=ROOF)
    m.box(-41.1, -28.7, DECK, 2.6, 4.6, 2.99, WHITE, -.58, ROOF)
    # Dark roof terrace between the plant room and stair head.
    m.prism([(-14.6, -.6), (-12.4, -2.0), (-8.3, 4.4), (-5.6, 6.6), (-2.6, 7.3), (.6, 6.4),
             (7.4, 2.3), (8.0, 5.5), (8.5, 9.6), (2.2, 13.6), (-4.6, 10.0), (-9.0, 8.0)],
            DECK, 18.78, "8d9796")
    # Steel pergola along the north edge of the deck.
    for a, b in (((-4.4, 11.0), (2.3, 13.7)), ((2.3, 13.7), (8.3, 10.2)),
                 ((-3.6, 14.1), (2.6, 16.8)), ((2.6, 16.8), (9.4, 12.9))):
        m.beam((*a, 21.2), (*b, 21.2), .13, STEEL, 4)
    for x, y in ((-4.4, 11.0), (2.3, 13.7), (8.3, 10.2), (-3.6, 14.1), (2.6, 16.8), (-.6, 15.4)):
        m.box(x, y, DECK, .18, .18, 2.55, STEEL, bottom=False, top=False)
    if not m.detail:
        return
    for a, b, c, d, n in (((-4.4, 11.0), (2.3, 13.7), (-3.6, 14.1), (2.6, 16.8), 9),
                          ((2.3, 13.7), (8.3, 10.2), (2.6, 16.8), (9.4, 12.9), 9)):
        for i in range(1, n):
            m.beam((*along(a, b, i/n), 21.36), (*along(c, d, i/n), 21.36), .07, STEEL, 3)
    for x, y in ((-2.2, 9.1), (1.2, 10.3), (4.6, 7.2), (0, 7.9)):
        cafe(m, x, y, 18.78, None, chair="b0563f")
    # Small curbs, vents and the east condenser frame.
    m.column(-13.8, 7.6, 21.66, .55, .55, STEEL, 10)
    m.column(-29.5, -11.2, DECK, .7, .7, WHITE, 8)
    m.box(-25.8, -3.8, DECK, 1.5, 1.5, .8, WHITE, .4)
    m.box(-33.7, -18.5, DECK, 1.8, 1.4, .9, WHITE, .4)
    m.box(-34.6, -22.0, DECK, 1.3, 1.7, 1.1, STEEL, .4)
    m.box(-22.0, 1.4, DECK, 1.5, 1.8, .8, WHITE, .4)
    for i in range(2):
        for j in range(3):
            x, y = 39.8+j*1.35+i*.6, 15.6-j*.78+i*1.0
            m.column(x, y, DECK, .5, 1.0, STEEL, 8, cap="58615f")
    for a, b in (((-38.4, -30.9), (-36.0, -27.4)), ((-36.0, -27.4), (-38.3, -25.8))):
        m.beam((*a, 21.5), (*b, 21.5), .09, STEEL, 4)
        m.box(*b, DECK, .14, .14, 2.8, STEEL, bottom=False, top=False)


def pavilion(m):
    """Square dining pavilion, with 24 raised round skylights."""
    ring = [(-7.6, -9.2), (3.1, -15.3), (9.7, -4.0), (-1.2, 2.1)]
    slab = [(-13.8, -8.0), (-10.2, -11.2), (3.9, -18.8), (11.9, -5.4), (8.9, -.9), (-1, 4.9),
            (-5.2, 4.3), (-7.4, 2.2)]
    m.prism(slab, -1.05, 1.93, LIME, cap="aaa79d")
    m.prism(inset(ring, .28), 1.93, 5.05, DARK, cap=False)
    m.prism(ring, 4.72, 5.66, LIME, cap=ROOF, bottom=True)
    m.prism([(.6, 1.1), (8.6, -3.4), (9.6, -1.4), (1.7, 3.6)], 1.93, 5.14, LIME, cap=ROOF)
    for w in m.walls(ring)[:2]+m.walls(ring)[3:]:
        w.panel(w.length/2, 1.93, w.length, .85, LIME, 0)
        n = 7 if m.detail else 3
        for i in range(n+1):
            w.box(.12+(w.length-.24)*i/n, 2.78, .2, .24, 1.95, FRAME, -.12)
        for i in (1, 4) if m.detail else ():
            w.panel(w.length*(i+.5)/7, 2.9, w.length/7-.35, 1.7, LIT, -.22)
    for col in range(4):
        for row in range(6):
            x, y = .6-col*1.47+row*.76, -10.7+col*.82+row*1.29
            m.column(x, y, 5.66, .6, 1.35, "c3c8c4", 10 if m.detail else 5, .5, "8fb0b8")
    if m.detail:
        m.rail([(*p, 2.85) for p in slab[1:5]], .045, STEEL, 4)
        for a, b in zip(slab[1:4], slab[2:5]):
            n = round(hypot(b[0]-a[0], b[1]-a[1])/2.4)
            for i in range(n+1):
                m.box(*along(a, b, i/n), 1.93, .07, .07, .92, STEEL, bottom=False, top=False)


def entrance(m):
    """Low lounge and canopy, reached by broad steps from the north."""
    roof = [(6.9, 16.9), (17.6, 10.8), (25.7, 21.6), (23.7, 24.6), (22.0, 26.9), (18.2, 25.3),
            (16.3, 23.5), (12.3, 25.7)]
    m.prism(roof, 3.62, 4.34, BRONZE, cap="8f9693", bottom=True)
    # Door recess, brick lounge and high strip windows below the canopy.
    walls = [(7.8, 17.1), (17.0, 12.0), (25.0, 21.8), (23.1, 24.4), (21.8, 26.2), (18.5, 24.9),
             (17.0, 23.0), (15.3, 20.2), (11.6, 22.2), (10.8, 22.3)]
    m.prism(walls, -1.05, 3.62, BRICK, cap=False)
    for a, b, lit in ((walls[3], walls[4], 0), (walls[4], walls[5], 1), (walls[5], walls[6], 0),
                      (walls[9], walls[0], 1)):
        w = m.wall(a, b)
        n = max(1, round(w.length/1.6))
        w.panel(w.length/2, 2.6, w.length-.2, .92, FRAME, .05)
        for i in range(n):
            w.panel(.1+(w.length-.2)*(i+.5)/n, 2.7, (w.length-.2)/n-.18, .72,
                    LIT if lit and i % 3 == 1 else DARK, .1)
    door = m.wall(walls[7], walls[8])
    door.panel(door.length/2, 1.08, door.length, 2.54, FRAME, .05)
    door.panel(door.length/2, 1.12, door.length-.25, 2.4, LIT, .1)
    for s in (-.55, .55):
        door.panel(door.length/2+s, 1.12, 1.02, 2.15, WOOD, .15)
    # Landing and five risers, square to the doors.
    x, y = door.xy(door.length/2, 1.3)
    m.box(x, y, -.2, 4.3, 2.7, 1.28, LIME, door.angle)
    for i in range(5):
        x, y = door.xy(door.length/2, 2.65+.17+i*.34)
        m.box(x, y, -.2, 4.3, .34, 1.1-i*.18, LIME, door.angle, bottom=False)
    x, y = door.xy(door.length/2, 1.6)
    m.light(x, y, 1.5, 2.6, "ffd8a0")
    # Slender canopy fin at the open corner.
    m.prism([(12.0, 24.0), (12.6, 23.7), (12.9, 24.2), (12.3, 24.5)], 0, 3.62, CONCRETE, cap=False,
            roof=[(11.4, 23.4), (12.6, 22.8), (13.2, 24.3), (12.3, 24.9)])


def build(m):
    shell(m)
    roofscape(m)
    pavilion(m)
    entrance(m)
