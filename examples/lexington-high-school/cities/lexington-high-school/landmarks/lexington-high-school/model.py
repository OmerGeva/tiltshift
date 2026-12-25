"""Lexington High School, Massachusetts. Brick wings round a quad, a domed field
house, two car parks and the school-side sports fields.

Outlines come from the state's roofprint data and roof levels from 2021 federal lidar, both set to
the quad's paving. Windows, doors, roof units and planting are judged by eye. Metres, with +X east,
+Y north and the origin on the paved circle in the middle of the quad.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
from art import brick, glass, glow, leaf, metal, shingle, window

BRICK = brick("a4584a")
PALE = "ece9e1"
CONCRETE = "c4bdb0"
ROOF = "59616a"
WHITE_ROOF = "eceeec"
FRAME = "f2f0ea"
DARK = glass("4a5866")
LIT = window("66757f")
SOLAR = metal("3d5878")
UNIT = "d9dcda"
DOOR = "2f57b0"
PAVING = "d3ccbf"
WALK = "bdb7ac"
LAWN = leaf("86a868")
KERB = "b5ad9f"
STEEL = "3f4448"
ASPHALT = "a3adb5"
LINE = "f4f4f0"
MOWN = leaf("79a05c"), leaf("88ad69")
DIRT = "c9946f"
ALLOY = "dfe2e3"
SEAT = "b4bbc1"
CARS = ["e9ebec", "c3c8cc", "555c63", "35404c", "a8433f", "4a6a94", "8b9198"]

# One turned grid carries the quad and the three 1960s blocks.
TURN = radians(55.6)
U, V = (cos(TURN), sin(TURN)), (-sin(TURN), cos(TURN))

NORTH = [(11.9, 84.8), (-57.6, 132.9), (-71.9, 112), (-2.2, 64)]
WEST = [(-3.8, 41.6), (-37, 64), (-73.8, 9.4), (-65, 3.4), (-72.2, -7.3), (-58.2, -16.8), (-51.3, -6.6), (-41.7, -13)]
EAST = [(40.8, -4.7), (88.3, 64.9), (67.5, 79.2), (19.6, 9.8)]
ANNEX = [(10.8, 53.4), (-26.8, 79.8), (-35.8, 67.4), (1.8, 41.2)]
ENTRY = [(-26.7, -10), (-38.7, -28), (-38.7, -35.3), (-30.5, -35.3), (-30.5, -40.5), (-20, -27), (-12.7, -27.4), (-9, -22.1)]
STAGE = [(-20, -27), (-30.5, -40.5), (-30.5, -58.8), (3.8, -58.8), (6.8, -45.8)]
SPINE = [(-31, -77), (19.3, -77), (19.3, -58), (8, -46.5), (6.8, -45.8), (3.8, -58.8), (-31, -58.8)]
LONG = [(-43.2, -73.5), (-46.5, -171.8), (20.7, -173), (21.2, -153.1), (-10.3, -153), (-10.5, -159.2), (-24.6, -159.2), (-22.7, -77), (-31, -77), (-31, -73.5)]
DINING = [(25.7, -13.7), (9.3, -37.8), (37, -56.5), (53.4, -32.6)]
KITCHEN = [(9.3, -37.8), (4.6, -44.6), (8, -46.5), (19.3, -58), (19.3, -77), (3.6, -77), (3.4, -84.5), (25.8, -84.5), (25.8, -75.8), (39.6, -75.8), (40, -58.5), (37, -56.5)]
MODULAR = [(23.6, -99.4), (-5.4, -98.6), (-6.7, -141.8), (-10.9, -141.7), (-11.2, -153), (-8.6, -153), (-8.4, -145.7), (27.8, -146.8), (28.4, -128.4), (22.7, -128.2)]
DOME = (-144, -33)

PLACE = dict(name="Lexington High School", at=[-71.2326, 42.4436], angle=0,
             group="attraction", view=[-34, -26, 6, 17, 56, 222], detail=170, anchor=[-18, -20, 14],
             replace=[[(40, -90), (42.3, -58), (54, -32.6), (40.8, -4.7), (88.3, 64.9), (67.5, 79.2), (22, 14), (-5, 36), (11.9, 84.8), (-57.6, 132.9), (-71.9, 112), (-36, 68),
                       (-73.8, 9.4), (-72.2, -7.3), (-58, -17), (-97, -26), (-112, -30), (-120, -10), (-144, -.7), (-167, -10.5), (-177.5, -33), (-168, -56), (-144, -66), (-120, -56), (-112, -44), (-97, -73.5), (-53, -73.5), (-45, -84), (-46.5, -171.8), (20.7, -173), (28.4, -146), (28.4, -128), (24, -99)],
                      [(-243.5, 116.3), (-180, 184.4), (-187, 190.4), (-218, 158.4), (-226, 149.6), (-249.8, 122.2)]],
             # The lot takes in both car parks and the school-side fields. No quarter of it may fall into two pieces.
             lot=dict(ground=[(31, -174), (42, -174), (48, -161), (59, -142), (62, -128), (68, -109), (77, -91), (84, -67), (100, -38), (107, -27), (160, 45), (162, 51), (149, 63), (129, 77.5), (113, 86), (104, 82), (91, 65),
                              (67.5, 82), (30, 45), (15, 85), (-34, 118.5), (-31, 126.5), (-49, 139.5), (-62, 144), (-70, 140.5),
                              (-64, 151), (-61, 172), (-48, 190), (-60, 200), (-128, 201), (-137, 187), (-150, 191), (-161, 191), (-172, 187.5), (-178.5, 184.5), (-186.5, 191.5), (-191, 188.5), (-218.5, 160.5), (-229, 150.5), (-226, 147.5),
                              (-251.5, 121), (-250, 115), (-259, 112), (-261, 104), (-253, 92), (-214, 57), (-197, 53),
                              (-176, 45), (-157, 25), (-137, 25), (-116, 49), (-107, 61), (-94, 79), (-84, 97), (-70, 97), (-52, 86.5), (-42, 79), (-38.2, 68), (-40, 66), (-76, 9.4), (-74.5, -8), (-63, -20),
                              (-97, -23), (-111, -21), (-121, -8.5), (-132, -2), (-144, -.1), (-156, -2), (-168, -9), (-175, -19), (-178.2, -33), (-175, -47), (-168, -57), (-156, -64.5), (-144, -67.2), (-132, -65),
                              (-128, -76), (-151, -76), (-160, -79), (-176, -79.5), (-177, -85), (-172, -90.5), (-172, -97), (-99, -181.5), (-92, -180), (-91, -188), (-87, -191), (-74, -186), (-59, -184.5), (-52, -177)]))


def pick(*key):
    n = 7
    for k in key:
        n = (n*7919+int(k*10)*104729+1017) % 1000003
    return n//7


def ccw(ring):
    return ring if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1])) > 0 else ring[::-1]


def grid(x, y, u, v):
    """A point u metres along the turned grid and v metres across it."""
    return x+u*U[0]+v*V[0], y+u*U[1]+v*V[1]


def panes(m, ring, rows, step=4.2, wide=3.2, skip=(), fins=False, shortest=7):
    """Rows of classroom windows on every wall long enough to hold them. A few rooms stay lit."""
    ring = ccw(ring)
    for e, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        w = m.wall(a, b)
        n = int((w.length-1.6)/step)
        if w.length < shortest or n < 1:
            continue
        gap = (w.length-n*step)/2
        for r, (z, h) in enumerate(rows):
            if not m.detail:
                # From afar each floor is one dark strip.
                keep = [i for i in range(n) if not any(hypot(w.pt(gap+(i+.5)*step, 0)[0]-x, w.pt(gap+(i+.5)*step, 0)[1]-y) < d for x, y, d in skip)]
                if keep:
                    s, t = gap+keep[0]*step+.5, gap+(keep[-1]+1)*step-.5
                    w.panel((s+t)/2, z, t-s, h, DARK, .06)
                    for i in keep[r::7]:
                        w.panel(gap+(i+.5)*step, z, wide, h, LIT, .12)
                continue
            live = [i for i in range(n) if not any(hypot(w.pt(gap+(i+.5)*step, 0)[0]-x, w.pt(gap+(i+.5)*step, 0)[1]-y) < d for x, y, d in skip)]
            for i in live:
                lit = pick(e, r, i, w.length) % 6 == 0
                w.panel(gap+(i+.5)*step, z, wide, h, LIT if lit else DARK, .06)
                s = gap+(i+.5)*step
                w.panel(s, z-.2, wide+.3, .2, FRAME, .1)
                w.panel(s, z, .1, h, FRAME, .1)
                w.panel(s, z+h*.62, wide, .09, FRAME, .1)
        if fins and m.detail:
            for i in range(n+1):
                w.box(gap+i*step, 0, .45, .4, rows[-1][0]+rows[-1][1]+.5, CONCRETE)


def block(m, ring, top, roof=ROOF, trim=PALE, band=.55, wall=BRICK, z=0):
    """A flat-roofed brick volume with a pale band at the roof edge."""
    ring = ccw(ring)
    m.prism(ring, z, top-band, wall, cap=roof)
    m.prism(ring, top-band, top, trim, cap=roof)


def panels(m, x, y, u, v, z, turned=True):
    """Rows of solar panels on a patch of roof."""
    if not m.detail:
        return
    rows = max(1, round(v/2.3))
    for r in range(rows):
        lo, hi = -v/2+r*v/rows+.15, -v/2+(r+1)*v/rows-.15
        p = [(-u/2, lo), (u/2, lo), (u/2, hi), (-u/2, hi)]
        q = [grid(x, y, *k) if turned else (x+k[0], y+k[1]) for k in p]
        m.quad((*q[0], z+.18), (*q[1], z+.18), (*q[2], z+.5), (*q[3], z+.5), SOLAR)


def duct(m, x, y, z, turned=True, size=1):
    """A white roof unit with a bent duct."""
    a = TURN if turned else 0
    m.box(x, y, z, 3.2*size, 2.4*size, 1.5, UNIT, a, bottom=False)
    if m.detail:
        for du, dv, w, d in ((4.2, 0, 5.2, .9), (6.4, 3, .9, 6.4), (3.4, 5.8, 5.4, .9)):
            p = grid(x, y, du*size, dv*size) if turned else (x+dv*size, y+du*size)
            m.box(*p, z+.3, (w if turned else d)*size, (d if turned else w)*size, .7, UNIT, a, bottom=False)


def classrooms(m):
    """The three blocks of the 1960s, framed in pale concrete."""
    for ring, top in ((NORTH, 6.3), (EAST, 6.2)):
        block(m, ring, top, trim=CONCRETE, band=.8)
        panes(m, ring, [(.9, 1.7), (3.4, 1.8)], fins=True)
    block(m, WEST, 6.9, trim=CONCRETE, band=.8)
    panes(m, WEST, [(.9, 1.8), (3.9, 1.8)], fins=True)
    for x, y in ((-29.2, 37.5), (-36.4, 26.6), (-43.6, 15.4)):
        m.box(x, y, 6.9, 10.6, 9.6, 1.6, "8b9095", TURN, top=ROOF, bottom=False)
    for x, y in ((-58, -1.6), (-60, -8)):
        m.box(x, y, 6.9, 1.4, 11.5, .7, PALE, TURN-pi/2-radians(34)+pi/2, bottom=False)
    block(m, ANNEX, 3.2, WHITE_ROOF, band=.4)
    panes(m, ANNEX, [(.9, 1.5)])
    for x, y, u, v in ((-55, 119, 20, 13), (-38, 110, 8, 14), (-18, 92, 14, 15), (0, 84, 15, 12)):
        panels(m, x, y, v, u, 6.3)
    for x, y, u, v in ((74, 64, 9, 17), (60, 46, 10, 7), (40, 17, 13, 7), (51, 21, 11, 7), (32, 8, 5, 11)):
        panels(m, x, y, u, v, 6.2)
    for x, y, u, v in ((-23, 28, 17, 8), (-60, 14, 12, 14), (-38, 2, 15, 8), (-52, 32, 13, 9)):
        panels(m, x, y, u, v, 6.9)
    for x, y, z in ((-54, 114, 6.3), (-31, 99, 6.3), (-12, 84, 6.3), (70, 57, 6.2), (51, 34, 6.2), (-22.5, 41.5, 6.9)):
        duct(m, x, y, z)


def main_building(m):
    """The brick main building: long classroom wing, hall, gymnasium and dining rooms."""
    block(m, LONG, 8.7)
    panes(m, LONG, [(1.1, 1.9), (4.9, 1.9)], skip=[(-26, -76, 9), (-24, -156, 6), (-20, -159, 9), (-37, -73.5, 9), (-44, -80, 8)])
    block(m, SPINE, 8.6)
    panes(m, SPINE, [(1.1, 1.9), (4.9, 1.9)], skip=[(14, -52, 9), (-12, -58.8, 21), (5, -52, 8), (19, -66, 10)])
    # Lower rooms wrap the gymnasium, with a taller strip to the south.
    m.box(-68.3, -49.8, 0, 56.4, 47.2, 3.8, BRICK, top=False)
    m.box(-68.3, -49.8, 3.8, 56.6, 47.4, .5, PALE, top=ROOF)
    low = [(-96.5, -73.4), (-40.1, -73.4), (-40.1, -26.2), (-96.5, -26.2)]
    panes(m, low, [(1.2, 1.6)], skip=[(-46, -73, 16), (-40, -40, 25), (-96, -39, 9)])
    block(m, [(-61.5, -74.2), (-31, -74.2), (-31, -66), (-61.5, -66)], 7.8)
    panes(m, [(-61.5, -74.2), (-44, -74.2), (-44, -66), (-61.5, -66)], [(1.1, 1.9), (4.6, 1.9)], shortest=12)
    block(m, [(-66.5, -66), (-30.5, -66), (-30.5, -35.3), (-66.5, -35.3)], 10)
    m.box(-68.3, -50, 4.3, 4.6, 4, 7.1, BRICK, top=UNIT)
    block(m, STAGE, 12.6)
    m.box(-29.6, -62, 8, 2.6, 2.6, 10.5, BRICK, top="4a3b36")
    # Dining rooms look over the quad.
    block(m, DINING, 5.3)
    panes(m, DINING, [(.7, 2.9)], step=4, wide=3.4)
    block(m, KITCHEN, 4.3)
    m.box(34, -82.8, 0, 16.4, 14, 5.1, BRICK, top=ROOF)
    # Low wing in the south court, and the white-roofed modular classrooms.
    block(m, [(-24.1, -98.2), (-25.2, -145.8), (-12.5, -146.1), (-11.3, -98.5)], 4.6)
    panes(m, [(-24.1, -98.2), (-25.2, -145.8), (-12.5, -146.1), (-11.3, -98.5)], [(1.2, 1.7)], shortest=30, skip=[(-24.6, -122, 26)])
    block(m, MODULAR, 3.7, WHITE_ROOF, wall="b9b3a5", band=.35)
    panes(m, MODULAR, [(1.1, 1.3)], step=6, wide=2)
    # Curved glass lobby in the inner corner by the car park.
    arc = [(-43.4, -73.6)]+[(-43.4+9.4*cos(a), -73.6+9.4*sin(a)) for a in (pi+pi/2*i/6 for i in range(7))]
    m.prism(ccw(arc), 0, 3.7, LIT, cap=ROOF)
    m.prism(ccw(arc), 3.7, 4.3, PALE, cap=ROOF)
    if m.detail:
        for i in range(7):
            a = pi+pi/2*i/6
            m.box(-43.4+9.45*cos(a), -73.6+9.45*sin(a), 0, .3, .3, 3.7, FRAME, a, top=False)
    for x, y, u, v in ((-40, -86, 7, 13), (-29, -92, 5, 20), (-39, -104, 6, 9), (-41, -133, 8, 30), (-29, -128, 6, 11), (-35, -152, 9, 9), (-37, -165, 16, 10), (4, -165, 31, 12), (6, -157, 23, 6), (4, -71, 29, 8)):
        panels(m, x, y, u, v, 8.7, False)
    panels(m, -90, -50, 9, 42, 4.3, False)
    panels(m, -52, -70, 16, 6, 7.8, False)
    for x, y in ((-38, -97), (-38, -118), (-31, -144), (-27, -165), (0, -163), (-10, -63)):
        duct(m, x, y, 8.7, False, .8)
    if m.detail:
        for x, y, z in ((34, -26, 5.3), (38, -28, 5.3), (16, -36, 5.3), (11, -50, 8.6), (30, -70, 4.3), (8, -118, 3.7), (9, -127, 3.7), (-72, -53, 4.3)):
            m.box(x, y, z, 3.4, 2.2, 1.1, UNIT, bottom=False)


def entrance(m):
    """White columns and tall glass where the main building meets the quad."""
    block(m, ENTRY, 8.6)
    w = m.wall((-9, -22.1), (-26.7, -10))
    # The porch is drawn standing proud of the wall. Its recess is shown by dark glass.
    s, wide = 6.3, 11.4
    w.panel(s, .1, wide, 7.3, PALE, .05)
    w.box(s, 7.35, wide+.7, 1.7, 1.25, PALE, 0)
    w.box(s, 8.6, wide+1.1, 2, .22, FRAME, 0)
    for i in range(3):
        c = s-wide/2+wide*(i+.5)/3
        w.panel(c, 2.75, 3.1, 4.4, LIT, .1)
        w.panel(c, .15, 3.1, 2.4, "8e9498", .1)
        w.panel(c, .15, 2, 2.25, DOOR, .14)
        if m.detail:
            for d in (-.95, 0, .95):
                w.panel(c+d, 2.75, .09, 4.4, FRAME, .14)
            for z in (3.6, 4.5, 5.3, 6.2):
                w.panel(c, z, 3.1, .09, FRAME, .14)
            for d in (-.5, .5):
                w.panel(c+d, .9, .6, 1.1, DARK, .18)
    for i in range(4):
        c = s-wide/2+wide*i/3
        w.box(c, 0, .95, .95, 2.6, PALE, .75)
        w.box(c, 2.6, .78, .78, 4.45, PALE, .82)
        w.box(c, 7.05, 1.02, 1, .3, FRAME, .72)
    # Plain oval where the school's emblem hangs.
    ring = [w.pt(16.8+1.05*cos(tau*i/16), 5+1.6*sin(tau*i/16), .1) for i in range(16)]
    for i in range(1, 15):
        m.tri(ring[0], ring[i], ring[i+1], "26365c")
    for d in (13.8, 16.6, 19.4):
        w.panel(d, 1, 1.5, 1.2, DARK, .06)
    # Brick stair tower with its white louvred lantern.
    m.box(-9.6, -29.9, 0, 4.4, 4.4, 8, BRICK, TURN, top=PALE)
    m.box(-9.6, -29.9, 8, 3.9, 3.9, 3, PALE, TURN)
    m.box(-9.6, -29.9, 11, 4.6, 4.6, .4, FRAME, TURN)
    if m.detail:
        for a in range(4):
            t = TURN+a*pi/2
            for z in (8.5, 9, 9.5, 10, 10.5):
                m.box(-9.6+2*cos(t), -29.9+2*sin(t), z, .08, 2.9, .2, "aeb2b2", t)
    # Low white strip under the blank hall wall, and round windows beyond it.
    h = m.wall((6.8, -45.8), (-20, -27))
    h.box(13, .2, 15, .7, 2.2, PALE)
    for i in range(3):
        h.panel(9+3.6*i, 1.1, 2.4, .9, DARK, .75)
    k = m.wall((19.3, -58), (8, -46.5))
    for d in (4, 12):
        for z in (5.6,):
            p = [k.pt(d+.85*cos(tau*i/12), z+1+.85*sin(tau*i/12), .08) for i in range(12)]
            for i in range(1, 11):
                m.tri(p[0], p[i], p[i+1], FRAME if not m.detail else LIT)
            if m.detail:
                k.panel(d, z+.15, .1, 1.7, FRAME, .12)
                k.panel(d, z+.95, 1.7, .1, FRAME, .12)


def field_house(m):
    """The domed field house, 67 m across. Its curve follows the lidar."""
    x, y = DOME
    n = 48 if m.detail else 24
    m.column(x, y, 0, 32, 2.5, CONCRETE, n)
    m.column(x, y, 2.5, 31.6, .8, "3b4146", n)
    curve = [(33.6, 3.1), (33.6, 3.4), (30, 6.2), (27, 8.3), (24, 10), (21, 11.45), (18, 12.7), (15, 13.7)]
    curve = curve if m.detail else curve[1::2]
    m.lathe(x, y, curve, "f1f2ef", n)
    m.lathe(x, y, [(15, 13.7), (9, 15.1), (4, 15.75), (.05, 15.9)] if m.detail else [(15, 13.7), (.05, 15.9)], "dfe2df", n)
    if m.detail:
        for i in range(24):
            a = tau*i/24
            m.box(x+31.9*cos(a), y+31.9*sin(a), 0, .5, .7, 3.1, "aaa396", a, top=False)
    for a in (-1.35, 2.3):
        m.box(x+32*cos(a), y+32*sin(a), 0, .9, 5, 2.9, "4f8d9c", a)
    # Covered link to the gymnasium.
    block(m, [(-113.5, -43), (-96.5, -43.6), (-96.5, -33.6), (-113.5, -33.4)], 3.8, band=.4)


def covered_walks(m):
    ends = (-7, 36.8), (23.9, 15.7)
    a = pi/2+TURN
    cx, cy = (ends[0][0]+ends[1][0])/2, (ends[0][1]+ends[1][1])/2
    m.box(cx, cy, 2.75, 37.4, 3.6, .35, WHITE_ROOF, a)
    m.box(-32.6, -18.4, 2.75, 3.2, 21, .35, WHITE_ROOF, TURN-pi/2)
    for i in range(8 if m.detail else 0):
        f = (i+.5)/8
        for side in (-1.4, 1.4):
            px, py = ends[0][0]+(ends[1][0]-ends[0][0])*f, ends[0][1]+(ends[1][1]-ends[0][1])*f
            m.box(px+side*U[0], py+side*U[1], 0, .2, .2, 2.75, STEEL, a, top=False)


def quad(m):
    """Paved quad with its round centre, raised lawns, walls and lamps."""
    m.prism(ccw([(-8.5, 34.5), (22, 13.8), (19.2, 9.6), (27, 4), (25.5, -13.5), (9.2, -37.6), (6.6, -45.9), (-14, -31.4), (-12, -22), (-26.7, -9.8), (-35.4, -5.4)]), .02, .08, WALK)
    m.prism(ccw([(18.5, -7.8), (25.6, -13.4), (9.2, -37.6), (3.5, -31)]), .08, .12, PAVING)
    m.prism(ccw([(-13, -21), (-20, -16), (-6, -3), (2, 6), (9.5, 21.5), (13.5, 19), (8, 7), (3, -5), (-5, -12)]), .08, .13, PAVING)
    m.column(-.3, -.7, .08, 6.7, .08, PAVING, 32 if m.detail else 16)
    m.column(-.3, -.7, .16, 5.4, .04, WALK, 32 if m.detail else 16)
    beds = [[(-4.5, 15.5), (1.6, 12.6), (3, 9.8), (-.6, 7.4), (-6, 5), (-8.5, 0), (-8, -4), (-10.4, -7.6), (-17.6, -3.6), (-12, 6)],
            [(9.5, 6.8), (16.3, 1), (11, -8), (5, -17), (-2.8, -13), (-3.4, -9), (3.4, -7.4), (7.6, -3), (7.6, 2.6)]]
    for bed in beds:
        bed = ccw(bed)
        m.prism(bed, .08, .6, KERB, cap=KERB)
        cx, cy = sum(p[0] for p in bed)/len(bed), sum(p[1] for p in bed)/len(bed)
        m.cap([(cx+(x-cx)*.92, cy+(y-cy)*.92) for x, y in bed], .66, LAWN)
    for x, y, h in ((-6, 11, 8), (-12, 1, 8.5), (10.5, -1, 8.5), (4, -13, 8), (-20, 6, 7), (-14, 21, 7.5), (15, 24, 8), (4, 40, 7), (13, -27, 5)):
        m.tree(x, y, .1, h, "maple")
    if m.detail:
        for x, y in ((-7.5, -10), (7, 9.5), (-13, 13), (14, -12)):
            m.column(x, y, .1, .09, 4.6, STEEL, 6)
            m.column(x, y, 4.6, .42, .3, STEEL, 8)
        for x, y, a in ((-9, 17, 0), (-19.5, 0, 1), (19, 3, 1), (10, -14, 1)):
            m.box(x, y, .5, .5, 3, .12, "8a7a66", TURN if a else TURN+pi/2)


def south_court(m):
    """The delivery path and lunch terrace behind the dining rooms."""
    m.prism(ccw([(46, -90.5), (46, -96.6), (24, -97), (-9, -96.8), (-16, -93.5), (-21.5, -87), (-22.4, -77.5), (-16, -77.5), (-14, -85), (-6, -90)]), .02, .08, ASPHALT)
    arc = [(-4+10.5*cos(pi+pi*i/12), -78+12*sin(pi+pi*i/12)) for i in range(13)]
    m.prism(ccw([(-14.5, -77.2)]+arc+[(6.5, -77.2)]), .08, .13, PAVING)
    if m.detail:
        for x, y in ((-9, -80), (-4, -80.5), (1, -80), (-6.5, -84), (-1, -84.5)):
            m.box(x, y, .13, 2, 1.7, .75, "8a7a66", bottom=False)


def row(m, a, b, sides=(1, -1), depth=5.4, wide=2.8):
    """Parking bays along a line from a to b, on its left (1), its right (-1) or both."""
    size = hypot(b[0]-a[0], b[1]-a[1])
    u = (b[0]-a[0])/size, (b[1]-a[1])/size
    n = int(size/wide)
    lo, hi = min(0, *(s*depth for s in sides)), max(0, *(s*depth for s in sides))

    def at(s, v):
        return a[0]+u[0]*s-u[1]*v, a[1]+u[1]*s+u[0]*v
    for i in range(n+1 if m.detail else 0):
        s = i*wide
        m.quad(*[(*at(*p), .13) for p in ((s-.09, lo), (s+.09, lo), (s+.09, hi), (s-.09, hi))], LINE)
    if m.detail and len(sides) == 2:
        m.quad(*[(*at(*p), .13) for p in ((0, -.09), (n*wide, -.09), (n*wide, .09), (0, .09))], LINE)
    turn = atan2(u[1], u[0])+pi/2
    for side in sides:
        for i in range(n):
            k = pick(a[0], a[1], side*3, i*.7)
            if k % 9 > 1:
                continue
            p, tint = at((i+.5)*wide, side*depth*.52), CARS[k//9 % len(CARS)]
            m.box(*p, .25, 4.4, 1.8, .75, tint, turn, bottom=False)
            if m.detail:
                m.box(*at((i+.5)*wide, side*depth*.49), 1, 2.3, 1.6, .55, "3a444e", turn, top=tint, bottom=False)


def island(m, ring):
    m.prism(ccw(ring), .05, .25, KERB, cap=LAWN)


def front_parking(m):
    """One paved car park between the main building and Worthen Road, with its drop-off loop."""
    m.prism(ccw([(-126, -70), (-97, -70), (-97, -74), (-53, -74.5), (-43, -84), (-46, -171), (-53.5, -171), (-53, -118), (-55, -108), (-62, -98), (-69, -92), (-73, -86.5), (-80, -82.5), (-90, -80.3), (-126, -79.5)]), .03, .11, PAVING)
    m.prism(ccw([(-175, -80.5), (-160, -80), (-151, -77), (-140, -79.5), (-90, -80.3), (-80, -82.5), (-73, -86.5), (-69, -92), (-62, -98), (-55, -108), (-53, -118), (-53.5, -176), (-60, -183), (-75, -184.5),
                 (-87, -189.5), (-90, -186), (-89, -178.5), (-98, -180), (-170, -96.5), (-164, -91.5), (-172, -89.5), (-176, -85)]), .02, .08, ASPHALT)
    island(m, [(-148, -92), (-144, -91), (-90, -91), (-80, -93.5), (-73, -99), (-73.5, -101.5), (-80, -98), (-90, -96), (-141.5, -96), (-141.5, -101.5), (-144, -101), (-148, -95)])
    island(m, [(-72, -103), (-68, -102.5), (-64.5, -110), (-63, -121), (-67, -122), (-68, -112)])
    for y, h in ((-135, 10.5), (-153.5, 10.5)):
        island(m, [(-68.5, y-h/2), (-63.5, y-h/2), (-63.5, y+h/2), (-68.5, y+h/2)])
    island(m, [(-82, -174), (-70, -173.5), (-69, -167), (-64, -167), (-64, -172), (-72, -179), (-79, -180)])
    island(m, [(-141, -84.2), (-141, -85), (-83, -86.8), (-83, -86)])
    row(m, (-141, -96.3), (-89, -96.3), (-1,))
    row(m, (-133, -115), (-83, -115))
    row(m, (-117, -134.8), (-69, -134.8))
    row(m, (-101, -153), (-69, -153))
    row(m, (-82, -173), (-70, -173), (1,))
    row(m, (-168.3, -96.8), (-97.5, -179), (1,))
    for x, y in ((-88, -77.5), (-77, -78), (-66, -79), (-49.5, -97), (-50, -108), (-50, -119)):
        m.tree(x, y, .1, 5.5, "maple")
    for x, y, h in ((-130, -93.5, 7), (-112, -93.5, 7), (-96, -93.5, 7), (-66, -135, 6), (-66, -153, 6), (-75, -177, 7), (-66, -112, 6)):
        m.tree(x, y, .2, h, "maple")


def east_parking(m):
    """The larger car park beside the classroom blocks, with its lower rows behind the kitchens."""
    m.prism(ccw([(64, 19), (103, 76), (112, 83.5), (128, 75.5), (148, 61), (160, 50), (158, 45.5), (105, -26.5), (98, -37), (82, -66), (75, -90), (66, -108), (60, -128), (57, -141), (46, -160), (41, -172), (32.5, -172),
                 (32.5, -94), (44, -91), (43.5, -62), (49, -50), (57, -34), (67, -28), (58, -10), (59, 3)]), .02, .08, ASPHALT)
    row(m, (64.5, 18.5), (103.5, 75.5), (-1,))
    row(m, (77, -4), (125, 66.5))
    row(m, (85, -30), (143, 55))
    row(m, (106, -26), (157, 46.5), (1,))
    row(m, (66, -63), (79, -43))
    row(m, (33, -96), (33, -138), (1,))
    row(m, (59.5, -92), (47.5, -127), (1,))
    row(m, (75, -89), (60, -128), (-1,))
    row(m, (57, -142), (46, -160), (-1,))
    m.prism(ccw([(26, 5), (24, 1.5), (44, -13), (66, -29.5), (68.5, -26.5), (47, -8.5)]), .03, .11, WALK)


def strip(m, points, wide, tint, z=.1):
    """A flat path of even width along a line of points."""
    left, right = [], []
    for i, (x, y) in enumerate(points):
        p, q = points[max(i-1, 0)], points[min(i+1, len(points)-1)]
        d = hypot(q[0]-p[0], q[1]-p[1])
        nx, ny = -(q[1]-p[1])/d*wide/2, (q[0]-p[0])/d*wide/2
        left.append((x+nx, y+ny))
        right.append((x-nx, y-ny))
    for i in range(len(points)-1):
        m.quad(*[(*p, z) for p in (right[i], right[i+1], left[i+1], left[i])], tint)


def diamond(m, home, turn, base, skin, benches):
    """A ball field: dirt infield round a grass square, with a backstop and team benches."""
    def at(u, v):
        return home[0]+u*cos(turn)-v*sin(turn), home[1]+u*sin(turn)+v*cos(turn)
    n = 14 if m.detail else 7
    arc = [at(base*.67+skin*cos(a), skin*sin(a)) for a in (radians(-104+208*i/n) for i in range(n+1))]
    m.cap(ccw([at(-3.5, -2.5)]+arc+[at(-3.5, 2.5)]), .13, DIRT)
    k = base/2**.5
    m.cap(ccw([at(3, 0), at(k, -k+3), at(2*k-3, 0), at(k, k-3)]), .16, MOWN[1])
    m.column(*at(base*.95, 0), .16, 2, .12, DIRT, 10)
    for u, v in ((0, 0), (k, -k), (2*k, 0), (k, k)) if m.detail else ():
        m.box(*at(u, v), .13, .8, .8, .1, LINE, turn+pi/4, bottom=False)
    for side in (-1, 1) if m.detail else ():
        a, b = at(.8, .8*side), at(base*1.5, base*1.5*side)
        strip(m, [a, b], .2, LINE, .19)
        for u in range(3):
            m.beam((*at(-9, side*(1.5+u*3)), 0), (*at(-9, side*(1.5+u*3)), 6), .09, STEEL, 4)
        m.beam((*at(-9, 0), 6), (*at(-9, side*7.5), 6), .07, STEEL, 4)
    for u, v, w in benches:
        x, y = at(u, v)
        a = turn+(pi/4 if v > 0 else -pi/4)
        m.box(x, y, .05, w, 3, .1, PAVING, a, bottom=False)
        m.box(x, y, .15, w*.6, .6, .5, "8f9699", a, bottom=False)


def grandstand(m):
    """The football stand: eight raked sections, end ramps, front steps and a press box."""
    a = radians(47)

    def at(u, v):
        return -214.6+u*cos(a)-v*sin(a), 152.4+u*sin(a)+v*cos(a)

    def deck(u, v, z, w, d, h, tint):
        m.box(*at(u, v), z, w, d, h, tint, a)
    rows = 8 if m.detail else 4
    d, up = 6.5/rows, 2.2/rows
    deck(-.5, -4, .95, 84, 2, .15, ALLOY)
    for i in range(rows):
        deck(-.5, -3+(i+.5)*d, 1.1+i*up, 84, d, .12, ALLOY)
        if m.detail:
            # Benches stop at each aisle.
            for k in range(8):
                deck(-37.2+k*10.5, -3+(i+.7)*d, 1.32+i*up, 9.2, .3, .16, SEAT)
    deck(-.5, 3.7, 3.2, 84, .4, .1, ALLOY)
    for z in (3.8, 4.35) if m.detail else (4.35,):
        m.beam((*at(-42.5, 3.85), z), (*at(41.5, 3.85), z), .05, ALLOY, 4)
    for z in (1.6, 2.1) if m.detail else ():
        m.beam((*at(-42.5, -5), z), (*at(41.5, -5), z), .04, ALLOY, 4)
    for k in range(9):
        u = -42.4+k*10.48
        m.beam((*at(u, 3.6), 0), (*at(u, 3.6), 4.35), .1, STEEL, 4)
        if m.detail:
            m.beam((*at(u, -4.9), 0), (*at(u, -4.9), 2.1), .06, STEEL, 4)
            m.beam((*at(u, 0), 0), (*at(u, 0), 1.9), .1, STEEL, 4)
            m.beam((*at(u, -4.9), .1), (*at(u, 3.6), 3), .07, STEEL, 4)
    # Folded ramps at both ends and the long one behind the north-east half.
    for u in (-44.6, 43.6):
        for k in (-.9, .9):
            p = [at(u+k-.75, -4.8), at(u+k+.75, -4.8), at(u+k+.75, 4.5), at(u+k-.75, 4.5)]
            z = (1.05, .55) if k*u < 0 else (.08, .5)
            m.quad((*p[0], z[0]), (*p[1], z[0]), (*p[2], z[1]), (*p[3], z[1]), ALLOY)
            for q in ((0, 3), (1, 2)) if m.detail else ():
                m.beam((*p[q[0]], z[0]+1), (*p[q[1]], z[1]+1), .04, ALLOY, 3)
    p = [at(3, 4.2), at(42.5, 4.2), at(42.5, 5.8), at(3, 5.8)]
    m.quad((*p[0], 3.2), (*p[1], .6), (*p[2], .6), (*p[3], 3.2), ALLOY)
    if m.detail:
        m.beam((*p[3], 4.2), (*p[2], 1.6), .04, ALLOY, 4)
        for u in (-29, -22, -5, 4.2, 20, 26.5):
            for k in range(4):
                deck(u, -5.3-k*.55, .15, 1.6, .55, .78-k*.2, ALLOY)
    # Press box on the back row.
    deck(-4.2, 5.6, 3.3, 12, 3.6, 3.3, "e6e4dc")
    deck(-4.2, 5.4, 6.6, 12.6, 4.3, .3, ALLOY)
    w = m.wall(at(-10.2, 3.8), at(1.8, 3.8))
    for k in range(5):
        w.panel(1.5+k*2.25, 4.5, 1.9, 1.3, LIT if k in (1, 2) else DARK, .06)
    for u in (-10, -4.2, 1.6):
        m.beam((*at(u, 7.2), 0), (*at(u, 7.2), 3.3), .14, STEEL, 4)


def fields(m):
    """The grass pitch and two ball diamonds beside the school, and the lane between."""
    m.cap(ccw([(-250, 108.5), (-206, 143), (-173, 177.5), (-160, 183.5), (-150, 184.5), (-141, 180), (-108, 154), (-92, 141), (-82, 128), (-81, 112), (-87, 99), (-96, 80), (-109, 62), (-118, 50), (-138, 27), (-156, 27), (-176, 47), (-196, 63), (-231, 91)]), .08, MOWN[0])
    m.cap(ccw([(-127, 177), (-133, 187), (-126, 199), (-61, 198), (-50, 190), (-63, 172), (-66, 151), (-76, 140), (-91, 145)]), .08, MOWN[0])
    # Goalpost to goalpost is a full 120 yards, end zones included.
    yard, ends = .9144, ((-223.5, 85.2), (-149, 165.8))
    a = atan2(ends[1][1]-ends[0][1], ends[1][0]-ends[0][0])
    mid = (ends[0][0]+ends[1][0])/2, (ends[0][1]+ends[1][1])/2

    def at(u, v):
        return mid[0]+u*yard*cos(a)-v*yard*sin(a), mid[1]+u*yard*sin(a)+v*yard*cos(a)
    half = 26.7
    for i in range(0, 12, 2):
        m.quad(*[(*at(*p), .11) for p in ((-60+10*i, -half), (-50+10*i, -half), (-50+10*i, half), (-60+10*i, half))], MOWN[1])
    for u in range(-50, 51, 5) if m.detail else (-50, 0, 50):
        strip(m, [at(u, -half), at(u, half)], .4 if u % 10 == 0 else .2, LINE, .14)
    for u in range(-49, 50) if m.detail else ():
        if u % 5:
            for v in (-8.9, 8.9):
                strip(m, [at(u, v-.5), at(u, v+.5)], .15, LINE, .14)
    for v in (-half, half):
        strip(m, [at(-60, v), at(60, v)], .5, LINE, .14)
    for u in (-60, 60):
        strip(m, [at(u, -half), at(u, half)], .5, LINE, .14)
        n, out = 5 if m.detail else 3, u*1.03
        # One curved post carries the crossbar and both uprights.
        m.beam((*at(out, 0), 0), (*at(out, 0), 2.2), .16, LINE, n)
        m.beam((*at(out, 0), 2.2), (*at(u, 0), 3.05), .14, LINE, n)
        m.beam((*at(u, -3.9), 3.05), (*at(u, 3.9), 3.05), .12, LINE, n)
        for v in (-3.9, 3.9):
            m.beam((*at(u, v), 3.05), (*at(u, v), 9.1), .1, LINE, n)
        for v in (-half, half) if m.detail else ():
            for w in (u, u*5/6):
                m.box(*at(w, v), .14, .25, .25, .45, "e8792e", a, bottom=False)
    for v in (-half-5, half+4) if m.detail else ():
        for u in (-14, -5, 5, 14):
            m.box(*at(u, v), .4, 6, .4, .1, ALLOY, a)
            m.box(*at(u, v), .1, 5, .12, .3, STEEL, a, bottom=False)
    # Plain blue scoreboard past the south-west end.
    for d in (-2.3, 2.3):
        m.beam((-241.9+d*sin(a), 92.2-d*cos(a), 0), (-241.9+d*sin(a), 92.2-d*cos(a), 6.5), .13, STEEL, 4)
    m.box(-241.9, 92.2, 3.5, .35, 6.4, 3.1, "2f57a0", a)
    strip(m, [(-256, 109.5), (-246, 110), (-237, 117.5), (-179, 178.5), (-170, 185.5), (-160, 188.5), (-149, 188), (-138, 181)], 4.6, WALK, .11)
    grandstand(m)
    diamond(m, (-147.5, 43), pi/2, 27.4, 25, [(1, 21, 16), (1, -21, 16)])
    diamond(m, (-88.5, 152), pi/2, 18.3, 17, [(2, 14, 11), (2, -14, 11)])
    strip(m, [(-140, 184), (-126, 173.5), (-106, 157.5), (-91, 143.5), (-81.5, 130)], 3, WALK, .12)
    strip(m, [(-32, 122), (-52, 135.5), (-61, 138.5), (-70, 134), (-76, 122), (-76, 111), (-68, 103), (-52, 92), (-39, 83)], 6, ASPHALT, .1)


def planting(m):
    for x, y, h, kind in ((-100, -52, 8, "maple"), (-104, -60, 7, "maple"), (-49, -171, 7, "pine"), (-68, -20, 6, "maple"), (-17, -152, 5, "maple"),
                          (25, 40, 8, "maple"), (18, 58, 8, "maple"), (32, 50, 7, "maple"), (12, 72, 7, "maple"), (47, -14, 7, "maple")):
        m.tree(x, y, 0, h, kind)


def lights(m):
    w = m.wall((-9, -22.1), (-26.7, -10))
    for s in (3, 6.3, 9.6):
        x, y, _ = w.pt(s, 0, 2.2)
        m.light(x, y, 4, 8, "ffe2b4")
    for x, y in ((-7.5, -10), (7, 9.5), (-13, 13), (14, -12)):
        m.light(x, y, 4.4, 9, "ffe6c0")
    for a in (-1.35, 2.3):
        m.light(DOME[0]+34*cos(a), DOME[1]+34*sin(a), 3, 7, "ffe2b4")
    m.light(-51, -81, 3, 9, "ffe2b4")
    for x, y in ((-120, -94), (-88, -94), (-66, -131), (-66, -157), (101, 31), (114, 12), (89, 13), (72, -52), (44, -110)):
        if m.detail:
            m.column(x, y, .05, .12, 7, STEEL, 6)
            m.box(x, y, 7, 1.2, .5, .2, STEEL, TURN)
        m.light(x, y, 6.6, 13, "ffe6c0")


def build(m):
    classrooms(m)
    main_building(m)
    entrance(m)
    field_house(m)
    covered_walks(m)
    quad(m)
    south_court(m)
    front_parking(m)
    east_parking(m)
    fields(m)
    planting(m)
    lights(m)
