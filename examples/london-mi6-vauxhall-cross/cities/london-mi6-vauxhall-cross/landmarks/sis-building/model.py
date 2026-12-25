"""SIS Building, 85 Albert Embankment. Terry Farrell's stepped river ziggurat.

Local frame: the Thames front is on -Y, Vauxhall Bridge on +X and the
Albert Embankment road on +Y. The plan is held inside the OS outline.
All heights are estimates from storey counts at about 3.7 m a floor.
"""
from math import cos, pi, sin
from zlib import crc32

from art import glass, metal, warm

OUTLINE = [[-11.9, 42.8], [-11.8, 33.5], [-46.5, 32.7], [-46.1, 16.9], [-34.9, 17.1],
           [-35.9, 13.2], [-35.3, -51.7], [-3.2, -44.1], [4.3, -46.0], [9.2, -46.0],
           [17.2, -43.8], [43.2, -54.0], [42.8, -10.7], [50.0, -10.5], [49.9, 2.8],
           [47.2, 2.8], [48.6, 8.7], [48.5, 34.8], [20.4, 34.5], [20.6, 43.3]]

GROUND = [[-12.5, 43.4], [21.2, 43.9], [21.0, 35.1], [49.1, 35.4], [49.2, 8.6],
          [48.0, 3.4], [50.5, 3.4], [50.6, -11.1], [43.4, -11.3], [43.8, -54.9],
          [17.2, -44.4], [9.3, -46.6], [4.2, -46.6], [-3.2, -44.7], [-35.9, -52.5],
          [-36.5, 13.3], [-35.7, 16.5], [-46.7, 16.3], [-47.1, 33.3], [-12.4, 34.1]]

PLACE = dict(
    name="SIS Building (MI6)",
    at=[-0.1243, 51.4873],
    angle=240,
    group="attraction",
    view=[4, -8, 14, 17.9, 60, 142],
    detail=52,
    replace=[OUTLINE],
    lot=dict(
        ground=GROUND,
        surface="plaza",
    ),
)

STONE = "dccdb0"
PLAIN = "d9c9ab"
JOINT = "bfae8e"
COPE = "e6d9bf"
ROOF = "a9a496"
GREEN = glass("17695c")
FIN = metal("0f5148")
RIB = metal("2f8a7a")
PANE = glass("23524e")
DARK = glass("1b3335")
LIT = warm("8fa79a")
RED = "8f2a2e"
STEEL = metal("b9c2c4")
CX = 4.0  # axis of the river front


def pane(key, share=17):
    """The same rooms are lit at both levels of detail."""
    return LIT if crc32(key.encode()) % 100 < share else PANE


def block(m, x0, x1, y0, y1, z0, z1, paint=STONE, roof=ROOF, cope=True):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=roof, bottom=False)
    if m.detail and paint == STONE:
        # Open joints between the big precast panels, about one per floor.
        for wall in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
            for j in range(1, int((z1-z0)/3.7)+1):
                wall.panel(wall.length/2, z1-3.7*j-.05, wall.length, .1, JOINT, .04)
    if cope and m.detail:
        w, d = x1-x0, y1-y0
        for x, y, a, b in ((0, -d/2+.2, w+.24, .64), (0, d/2-.2, w+.24, .64),
                           (-w/2+.2, 0, .64, d-.8), (w/2-.2, 0, .64, d-.8)):
            m.box((x0+x1)/2+x, (y0+y1)/2+y, z1-.12, a, b, .42, COPE, bottom=False)


def windows(m, a, b, z, n, w, h, key, margin=1.2, share=17):
    wall = m.wall(a, b)
    for i in range(n):
        s = margin+(wall.length-2*margin)*(i+.5)/n
        wall.panel(s, z, w, h, pane(f"{key}/{i}", share), .07)
        if m.detail:
            wall.box(s, z-.16, w+.3, .3, .16, COPE, out=.12)
            wall.panel(s, z+h*.62, w, .09, FIN, .11)


def drum(m, x, y, r, z0, z1, rows, n=11, key="drum", spread=2.7, w=1.5):
    sides = 32 if m.detail else 14
    m.column(x, y, z0, r, z1-z0, PLAIN, sides, cap=ROOF)
    if m.detail:
        m.column(x, y, z1-.35, r+.22, .5, COPE, sides)
    for j, (z, h) in enumerate(rows):
        for i in range(n):
            a = -pi/2+spread*((i+.5)/n-.5)
            face(m, x, y, r+.06, a, z, w, h, pane(f"{key}/{j}/{i}", 22))


def face(m, x, y, r, a, z, w, h, tint):
    c, s = cos(a), sin(a)
    px, py = x+r*c, y+r*s
    u, v = -s*w/2, c*w/2
    m.quad((px-u, py-v, z), (px+u, py+v, z), (px+u, py+v, z+h), (px-u, py-v, z+h), tint)


def lantern(m, x, y, r, z, h, key, flare=0):
    """A glass drum behind upright precast fins."""
    m.column(x, y, z, r, h, DARK, 20 if m.detail else 12, cap=ROOF)
    n = 20 if m.detail else 9
    for i in range(n):
        a = 2*pi*(i+.5)/n
        c, s = cos(a), sin(a)
        m.box(x+(r+.28)*c, y+(r+.28)*s, z, .85, .46, h+.55, COPE, a, bottom=False)
        if flare:
            m.beam((x+r*c, y+r*s, z+h), (x+(r+flare)*c, y+(r+flare)*s, z+h+.75), .15, PLAIN, 3)
        if crc32(f"{key}/{i}".encode()) % 100 < 24:
            face(m, x, y, r+.1, a+pi/n, z+.3, r*.18, h-.6, LIT)
    if m.detail:
        m.column(x, y, z-.05, r+.75, .3, COPE, n)


def stack(m, x0, x1, y0, y1, z0, z1, key, cradle=None):
    """Green glass service stack: ribbed walls and a taller comb of roof louvres."""
    block(m, x0, x1, y0, y1, z0, z1, GREEN, "4b6f68", cope=False)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for k, wall in enumerate(m.walls(ring)):
        bays = max(2, round(wall.length/3.4))
        step = wall.length/bays
        for i in range(bays):
            s = step*(i+.5)
            # The louvre bays break the skyline of every stack.
            if m.detail:
                wall.box(s, z1-2.6, step*.8, .5, 3.0, FIN, out=.12)
            elif i % 2 == 0:
                w = min(2, bays-i)*step
                wall.box(step*i+w/2, z1-2.6, w*.88, .5, 3.0, FIN, out=.12)
            if m.detail:
                for j in range(1, 5):
                    wall.panel(s-step*.4+step*.16*j, z1-2.45, .09, 2.6, RIB, .41)
                wall.box(s-step/2 if i else .1, z0, .16, .24, z1-z0-.2, RIB, out=.06)
        if m.detail:
            for j in range(1, int((z1-z0-2.8)/3.7)+1):
                wall.panel(wall.length/2, z1-2.7-3.7*j, wall.length, .12, RIB, .07)
        floors = int((z1-z0-3)/3.7)
        for j in range(floors):
            for i in range(bays):
                if crc32(f"{key}/{k}/{j}/{i}".encode()) % 100 < 7:
                    wall.panel(step*(i+.5), z1-6.1-3.7*j, step*.72, 2.6, LIT, .1)
    if cradle:
        # Window cleaning davits: a trolley and two raked arms.
        x, y = cradle
        m.box(x, y, z1, 3, 1.7, 1.1, STEEL, bottom=False)
        for d in (-1.05, 1.05):
            m.beam((x+d, y, z1+1), (x+d*1.25, y-1.1, z1+6.2), .15, STEEL, 4 if m.detail else 3)
        m.beam((x-1.3, y-1.1, z1+6.2), (x+1.3, y-1.1, z1+6.2), .1, STEEL, 3)


def river_front(m):
    # Two shallow curved terraces join the drums.
    lower = [(-15, -40), (-15, -46), (-9, -44.9), (-3, -44.2), (4, -44), (11, -44.2),
             (17, -44.1), (23, -46), (23, -40)]
    m.prism(lower, 0, 8.6, STONE, cap=ROOF)
    m.box(4, -41.6, 8.6, 35, 5, 3.9, STONE, top=ROOF, bottom=False)
    m.box(4, -37.6, 0, 36, 7, 15.6, STONE, top=ROOF, bottom=False)
    for a, b in zip(lower[1:7], lower[2:8]):
        windows(m, a, b, 5.4, 2, 1.25, 2, f"embank{a[0]}", .5)
        if m.detail:
            wall = m.wall(a, b)
            wall.box(wall.length/2, 8.5, wall.length+.1, .5, .35, COPE)
            wall.box(wall.length/2, 3.2, wall.length, .24, .22, COPE, out=.05)
    windows(m, (-13.4, -44.1), (21.4, -44.1), 9.5, 12, 1.4, 1.9, "terrace")
    for x0, x1, k in ((-13.6, -6.8, "a"), (15, 21.6, "b")):
        windows(m, (x0, -41.1), (x1, -41.1), 13, 3, 1.3, 1.7, "upper"+k, .4)
    if m.detail:
        for y, z in ((-43.9, 12.5), (-41, 15.6)):
            m.beam((-13.5, y, z+.95), (21.5, y, z+.95), .08, FIN, 4)
            for i in range(15):
                m.box(-13.4+i*2.49, y, z, .1, .1, .95, FIN)
    # Pavilion and flagpole on the axis.
    m.column(4, -42.4, 8.6, 2.7, 4.6, PLAIN, 16, cap=ROOF)
    for x in (1.2, 6.8):
        m.box(x, -40.2, 12.4, 1.8, 2.2, 6, STONE, bottom=False)
    m.box(4, -40.2, 18.4, 9.4, 3.4, .5, "5d5148")

    # Winged ends: a glazed stack wrapped by stone, with a drum at the front.
    for side, edge, key in ((-1, -35.1, "ne"), (1, 42.8, "sw")):
        def span(u, v):
            return sorted((edge-side*u, edge-side*v))
        a, b = span(0, 22)
        block(m, a, b, -43.9, -41.8, 0, 12.4)
        a, b = span(3.2, 21)
        block(m, a, b, -44.9, -41.2, 0, 17)
        a, b = span(1.2, 19.5)
        stack(m, a, b, -41.6, -31.5, 4.4, 21.6, key+"1", ((a+b)/2+side*4, -36))
        a, b = span(.3, 20)
        block(m, a, b, -41.7, -31.3, 0, 4.6, cope=False)
        x = edge-side*13.2
        y = -42.8
        # The tangent low wall fills the corner outside the drum.
        m.prism([(edge, -51.2), (edge, -44), (edge-side*8, -44), (edge-side*8, -49.2)][::side],
                0, 3.4, STONE, cap=ROOF)
        drum(m, x, y, 6.3, 0, 14, ((4.7, 2.9), (9.6, 2.3)), 9, key+"drum", 2.8)
        lantern(m, x, y, 4.9, 14, 3.9, key+"lamp")
        for y0, y1, z in ((-31.4, -26.4, 15), (-26.4, -17.2, 25)):
            a, b = span(.6 if z < 20 else 3.4, 20)
            block(m, a, b, y0, y1, 0, z)
        # Return wall over the river terrace.
        if m.detail:
            wx = edge-side*22.03
            q = ((wx, -41.3), (wx, -43.8)) if side > 0 else ((wx, -43.8), (wx, -41.3))
            windows(m, *q, 13.1, 2, 1, 1.5, key+"return", .3)


def middle(m):
    # Great recessed window with one flared red column below the canopy.
    block(m, -25.4, 33.4, -32, -8, 0, 21.4, cope=False)
    m.box(4, -32.15, 15.7, 17, .3, 4.6, DARK)
    for i in range(5):
        if i in (1, 4):
            m.box(-2.4+3.2*i, -32.32, 15.9, 2.7, .08, 4.1, LIT)
    m.column(4, -34, 15.5, .95, 2.4, RED, 14)
    m.column(4, -34, 17.9, .95, 2.4, RED, 14, upper=1.75)
    m.box(4, -33.7, 20.2, 24, 4.2, 1.7, STONE, top=ROOF)
    for x0, x1, k in ((-14.5, -6, "c"), (14, 22.5, "d")):
        windows(m, (x0, -32), (x1, -32), 16.8, 4, 1.25, 1.9, "side"+k, .3)
    # Tall piano nobile: thirteen bays along the main cornice.
    block(m, -25, 33, -31.6, -8.2, 21.4, 28)
    windows(m, (-25, -31.6), (33, -31.6), 22.6, 13, 2.1, 4, "nobile", 1, 24)
    if m.detail:
        for i in range(13):
            x = -24+56*(i+.5)/13
            if abs(x-4) < 27:
                m.box(x+2.15, -32.2, 21.4, 1.1, 1.3, 1.7, PLAIN, bottom=False)
        m.beam((-24.6, -31.2, 29.1), (32.6, -31.2, 29.1), .08, FIN, 4)
    # Flag above the canopy, on a plain pole.
    m.beam((4, -35.2, 21.9), (4, -35.2, 30.2), .11, "eeeeea", 5 if m.detail else 3)
    for w, h, t, p in ((2.7, 1.6, .06, "25386d"), (2.7, .5, .1, "eeeeea"), (.5, 1.6, .1, "eeeeea"),
                       (2.7, .26, .14, "b32a35"), (.26, 1.6, .14, "b32a35")):
        m.box(5.5, -35.2, 28.9-h/2, w, t, h, p)
    if m.detail:
        for d in (-1, 1):
            for y, o in ((-35.24, 1), (-35.16, -1)):
                q = [(4.15, y, 28.9-d*.8), (4.4, y, 28.9-d*.8), (6.85, y, 28.9+d*.8), (6.6, y, 28.9+d*.8)]
                m.quad(*(q if d*o > 0 else q[::-1]), "eeeeea")

    # Second pair of stacks and their stone shoulders.
    for side, a, b, y0, y1, key in ((-1, -35, -15, -17, -4, "ne2"), (1, 24, 49.7, -10.2, 2.5, "sw2")):
        stack(m, a, b, y0, y1, 6, 31.4, key, ((a+b)/2+side*4, (y0+y1)/2))
        block(m, a+.1, b-.1, y0-.1, y1+.1, 0, 6.4, cope=False)
        if side > 0:
            block(m, 34, 42.6, -17.4, y0+.6, 0, 24.6)
        block(m, a+(.6 if side < 0 else 4), b-(4 if side < 0 else 3), y1-.4, 15, 0, 25)
    # Set-back storeys behind the main cornice.
    block(m, -20, 28, -15, 16, 0, 33.4)
    for x0, x1, k in ((-19, -11.4, "e"), (19.4, 27, "f")):
        for z in (29.6,):
            windows(m, (x0, -15), (x1, -15), z, 3, 1.3, 2, "setback"+k, .3)


def crown(m):
    # Low louvred plant beside the towers.
    for x in (-13, 21.5):
        m.box(x, 2, 33.4, 7, 13, 2.4, FIN, top="4b6f68", bottom=False)
        if m.detail:
            for i in range(9):
                for side in (-1, 1):
                    m.box(x+side*3.55, -3.8+1.45*i, 33.4, .12, .16, 2.3, RIB, bottom=False)
    # Ziggurat steps climb to twin stone towers with a dark slot between.
    for i in range(7):
        half = 18.4-1.12*i
        z = 28+1.75*i
        m.box(4, -12.4+.32*i, z-.5, 2*half, 9.8, 2.25, STONE, top=COPE, bottom=False)
    m.box(4, -.5, 28, 21.6, 22, 13, STONE, top=ROOF, bottom=False)
    m.box(4, -11.2, 34, 5.2, 1, 8.6, DARK)
    for side in (-1, 1):
        x = CX+side*7
        m.box(x, -6, 34, 9.2, 14, 9.8, STONE, top=COPE, bottom=False)
        m.box(x-side*.25, -5.8, 43.8, 8.1, 13, 4.8, STONE, top=ROOF, bottom=False)
        outer = x+side*4.6
        y = (-11.6, -.6) if side > 0 else (-.6, -11.6)
        w = m.wall((outer, y[0]), (outer, y[1]))
        w.box(5.5, 35, 9.6, .9, 5.2, GREEN, out=.3)
        for i in range(5):
            w.box(1.5+2*i, 41.6, .9, .2, 1, DARK, out=.03)
        if m.detail:
            for i in range(8):
                w.box(1.3+1.2*i, 35.1, .14, .14, 5, RIB, out=.8)
            front = m.wall((x-side*.25-4.05, -12.3), (x-side*.25+4.05, -12.3))
            front.row(5, 47.5, .55, .3, DARK, .6, .04)
            for z in (36.4, 38.8, 41.2):
                m.box(x, -6, z, 9.32, 14.12, .12, PLAIN, top=False, bottom=False)
    # Central bow and its flared crown.
    drum(m, 4, -17.4, 6, 27.8, 35, ((29.2, 4.7),), 9, "bow", 2.9, 1.35)
    lantern(m, 4, -17.4, 4.7, 35, 2.7, "bowlamp", 1.5)


def road_front(m):
    # Rear wings, taller at the bridge end, with outer glazed stacks behind.
    stack(m, -46, -13, 17.6, 28.4, 8, 39.6, "ne3", (-34, 23))
    stack(m, 21, 48.3, 9.4, 28.2, 8, 41.6, "sw3", (37, 20))
    block(m, -46.1, -13, 17.3, 29, 0, 8.6, cope=False)
    block(m, 21, 48.4, 9.2, 29, 0, 10, cope=False)
    block(m, -42.6, -10, 28.2, 32, 0, 34.6)
    block(m, 19, 45, 28, 32, 0, 36.6)
    block(m, -22, 30, 15.5, 32.2, 0, 38.4)
    block(m, -9.5, 17.5, 9, 30, 38, 41.6)
    # Lower bays facing the road, finished with a row of slanted fins.
    for x0, x1, z, key in ((-40, -21.5, 23.6, "n"), (22, 42.5, 27.3, "s")):
        block(m, x0, x1, 31.9, 32.6 if x0 < 0 else 34.4, 0, z)
        y = 32.6 if x0 < 0 else 34.4
        n = 8
        for j, fz in enumerate((9.6, 13.3, 17, 20.7, 24.2)[:5 if x0 > 0 else 4]):
            if fz+2 < z:
                windows(m, (x1, y), (x0, y), fz, n, 1.25, 2.1, f"bay{key}{j}")
        windows(m, (x1, y), (x0, y), 1.9, n, 1.05, 4.6, f"base{key}", share=10)
        for i in range(12 if m.detail else 6):
            k = 12 if m.detail else 6
            m.box(x0+(x1-x0)*(i+.5)/k, y-1, z, .5, 1.5, 2.6, COPE, bottom=False)
        if m.detail:
            m.box((x0+x1)/2, y+.02, 8.1, x1-x0+.2, .3, .4, COPE)
    for j, fz in enumerate((26.4, 30.1)):
        windows(m, (-22.3, 32), (-41.6, 32), fz, 7, 1.25, 2, f"highn{j}")
    for j, fz in enumerate((30.4, 33.4)):
        windows(m, (44, 32), (30.4, 32), fz, 5, 1.25, 2, f"highs{j}")
    for j, fz in enumerate((28, 31.6, 35.1)):
        windows(m, (29.4, 32.2), (12.5, 32.2), fz, 5, 1.25, 2, f"cores{j}")
        windows(m, (-4.5, 32.2), (-21.4, 32.2), fz, 5, 1.25, 2, f"coren{j}")
    for j in range(5):
        windows(m, (-12.4, 32.2), (-21, 32.2), 9.6+3.7*j, 3, 1.25, 2, f"link{j}")
    # Outer side wall windows, one column on each flank.
    for j in range(6):
        windows(m, (45, 28.4), (45, 31.8), 11+3.7*j, 1, 1.2, 2, f"flanks{j}", .2)
        windows(m, (-42.6, 31.8), (-42.6, 28.4), 11+3.7*j, 1, 1.2, 2, f"flankn{j}", .2)

    # Entrance arms step forward around the portal, each with a curved glass prow.
    for side in (-1, 1):
        def sx(u):
            return 4.3+side*u
        a, b = sorted((sx(6.4), sx(15.8)))
        top = 24.5
        m.box((a+b)/2, 35, 0, b-a, 6, top, STONE, top=ROOF, bottom=False)
        a2, b2 = sorted((sx(7.2), sx(14.4)))
        m.box((a2+b2)/2, 39, 0, b2-a2, 5.4, top-1.8, STONE, top=ROOF, bottom=False)
        a3, b3 = sorted((sx(4.6), sx(15.4)))
        m.box((a3+b3)/2, 39.8, 0, b3-a3, 5.2, 7.6, STONE, top=COPE, bottom=False)
        for j in range(4):
            q = ((b2, 41.7), (a2, 41.7))
            windows(m, *q, 9.4+3.6*j, 2, 1.2, 2, f"arm{side}{j}", 1.6)
            wx = sx(15.8)
            q = ((wx, 32.6), (wx, 38)) if side > 0 else ((wx, 38), (wx, 32.6))
            windows(m, *q, 9.4+3.6*j, 2, 1.2, 2, f"armside{side}{j}", .4)
        gx, gy = sx(6.7), 38.6
        n = 16 if m.detail else 10
        m.column(gx, gy, 5, 2.9, 24.3, GREEN, n, cap="4b6f68")
        for i in range(n):
            t = 2*pi*i/n
            if m.detail or i % 2 == 0:
                m.box(gx+2.95*cos(t), gy+2.95*sin(t), 5, .16, .16,
                      24.2+.55*(1+cos(t)*side), RIB, t, bottom=False)
        if m.detail:
            for j in range(6):
                m.column(gx, gy, 8.6+3.6*j, 2.96, .12, RIB, n, cap=False)
        face(m, gx, gy, 2.98, pi/2+side*.5, 12.7, 1.1, 2.6, LIT)
    # Deep portal, bridge above it and the tall curved stair window.
    m.box(4.3, 36.2, 9.8, 9.5, 5.4, 6.2, STONE, top=ROOF)
    m.box(4.3, 32.6, 0, 8.4, .5, 9.6, DARK)
    m.box(4.3, 32.92, .3, 3.2, .1, 3, LIT)
    m.column(4.3, 31.4, 15.5, 4.2, 25.2, GREEN, 20 if m.detail else 12, cap="4b6f68")
    for j in range(6):
        for i in range(3):
            if (i+2*j) % 5 == 0:
                face(m, 4.3, 31.4, 4.24, pi/2+(i-1)*.45, 18.2+3.7*j, 1.5, 2.6, LIT)
    if m.detail:
        for i in range(9):
            t = pi*(i+.5)/9
            m.box(4.3+4.25*cos(t), 31.4+4.25*sin(t), 16, .14, .18, 24.6, RIB, t, bottom=False)
        for j in range(6):
            m.column(4.3, 31.4, 17.6+3.7*j, 4.27, .13, RIB, 20, cap=False)
        for i in range(5):
            m.box(.9+1.7*i, 38.95, 13.4, .3, .1, 1.1, DARK)


def masts(m):
    """Two braced telecom frames with plain dishes on the rear roof."""
    for x, y in ((-3.6, 25), (9.4, 26)):
        r, z, h = .95, 41.6, 7
        legs = [(x-r, y-r), (x+r, y-r), (x+r, y+r), (x-r, y+r)]
        for p in legs:
            m.beam((*p, z), (*p, z+h), .11, "e6e9e8", 4 if m.detail else 3)
        for k in range(4 if m.detail else 2):
            a = z+h*(k+1)/(4 if m.detail else 2)
            for p, q in zip(legs, legs[1:]+legs[:1]):
                m.beam((*p, a), (*q, a), .08, "e6e9e8", 3)
                if m.detail:
                    m.beam((*p, a-h/4), (*q, a), .055, "e6e9e8", 3)
        for t, a in ((.6, 4), (2.6, 5.4), (4.6, 2.6)):
            c, s = cos(t), sin(t)
            m.beam((x+1.1*c, y+1.1*s, z+a), (x+1.7*c, y+1.7*s, z+a), .3,
                   "f0f1ed", 10 if m.detail else 6, .75)
            m.beam((x+1.7*c, y+1.7*s, z+a), (x+1.74*c, y+1.74*s, z+a), .75,
                   "f0f1ed", 10 if m.detail else 6, .02)


def build(m):
    river_front(m)
    middle(m)
    crown(m)
    road_front(m)
    masts(m)
