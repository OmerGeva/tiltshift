"""600 Brickell Avenue. Stepped punched panels around a dark glass core."""
from shapely.geometry import Polygon
from art import brass, edges, floodlit, glass, metal, pavers, warm

# Outer walls at grade: the garage podium and the glass bay on Brickell Avenue.
BASE = [(-33.65, -24.7), (33.6, -24.7), (33.6, -12.1), (37.6, -12.1),
        (37.6, 12.1), (33.6, 12.1), (33.6, 24.7), (-33.65, 24.7)]

PLACE = dict(name="Brickell World Plaza", at=[-80.191012707, 25.767520766],
             group="attraction", angle=-13.25, view=[0, 0, 74, 17.35, 62, 246],
             detail=80, replace=[BASE],
             lot=dict(ground=[-35.2, -26, 40.7, 26.5], surface="plaza"))

STONE = "e8e5e1"
SOFFIT = "c6c1ba"
ROSE = floodlit("b8301f")
AMBER = floodlit("a8622a")
CROWN = floodlit("c23a26")
GLASS = glass("34424d")
DARK = glass("202d38")
GARAGE = glass("8c9389")
CANOPY = "b3bfbf"
FRAME = metal("59646b")
LINE = metal("3c4951")
ROOF = "dedbd3"
WELL = metal("7b8388")
LIT = warm("6e6b64")

LOW = [(39.75, 42.3)] + [(43.2+3.93*k, 45.75+3.93*k) for k in range(15)]
HIGH = [(105.7+3.91*k, 108.25+3.91*k) for k in range(9)]
PARKING = [(10.95+3.92*k, 13.45+3.92*k) for k in range(7)]

# Plan of the bowed west wall, north to south, at the lower and upper stages.
BOW_LOW = [(-30.6, 12.3), (-30.15, 8.8), (-29.6, 5.3), (-28.9, 1.8),
           (-28.3, -1.8), (-28.25, -5.3), (-29.2, -8.8), (-30.35, -12.3)]
BOW_HIGH = [(-27.55, 12.3), (-27.15, 8.8), (-26.55, 5.3), (-26.05, 1.8),
            (-25.35, -1.8), (-25.3, -5.3), (-26.25, -8.8), (-27.25, -12.3)]

# Glass crown and the pale band inside it. Matching points, counterclockwise.
VEIL = [(-21.4, -12.3), (-21.4, -15.5), (28.8, -15.5), (31.9, -9.5), (33.3, -5),
        (33.55, -2), (33.4, 1), (32.5, 4), (27.2, 15.5), (-21.4, 15.5), (-21.4, 12.3)]
BAND = [(-18.4, -12.3), (-18.4, -14.3), (27.3, -14.3), (30.3, -8.7), (31.6, -4.6),
        (31.9, -1.8), (31.7, 1), (30.9, 3.5), (26, 14.3), (-18.4, 14.3), (-18.4, 12.3)]
TOP = 155.6


def slope(p):
    """The glass crown climbs steadily toward the bay."""
    return 150 + .0945*p[0]


def occupied(face, row, bay, rate):
    # Neighbouring bays share a room. The same rooms are lit at both scales.
    return (face*37 + row*53 + (bay+row % 2)//2*29 + row*(bay//2)*7) % 100 < rate


def grid(m, wall, z, top, rows, bays, width, paint, face, margin=0, end=None,
         back=GLASS, rate=13, skip=(), first=0):
    """Punched openings. Full strips in front of one recessed sheet of glass."""
    depth = .42
    end = wall.length-margin if end is None else end
    pitch = (end-margin)/bays
    spans = [(margin+(i+.5)*pitch-width/2, margin+(i+.5)*pitch+width/2) for i in range(bays)]

    def sheet(a, b, low, high, tint, out):
        wall.panel((a+b)/2, low, b-a, high-low, tint, out)

    sheet(spans[0][0], spans[-1][1], rows[0][0], rows[-1][1], back, -depth)
    for a, b in zip([0]+[s[1] for s in spans], [s[0] for s in spans]+[wall.length]):
        sheet(a, b, z, top, paint, 0)
    for a, b in zip([z]+[r[1] for r in rows], [r[0] for r in rows]+[top]):
        if b-a > .02:
            sheet(spans[0][0], spans[-1][1], a, b, paint, -.05)
    if m.detail:
        for a, b in spans:
            for s, near, far in ((a, 0, -depth), (b, -depth, 0)):
                m.quad(wall.pt(s, rows[0][0], near), wall.pt(s, rows[0][0], far),
                       wall.pt(s, rows[-1][1], far), wall.pt(s, rows[-1][1], near), paint)
        a, b = spans[0][0], spans[-1][1]
        for low, high in rows:
            m.quad(wall.pt(a, low, -depth), wall.pt(a, low, -.05),
                   wall.pt(b, low, -.05), wall.pt(b, low, -depth), paint)
            m.quad(wall.pt(a, high, -.05), wall.pt(a, high, -depth),
                   wall.pt(b, high, -depth), wall.pt(b, high, -.05), paint)
    for j, (low, high) in enumerate(rows):
        for i, (a, b) in enumerate(spans):
            if occupied(face, j, i+first, rate) and (j, i) not in skip:
                sheet(a, b, low, high, LIT, -depth+.05)


def curtain_wall(m, wall, z, top, face, paint=DARK):
    """Dark glass with a slim line at every slab."""
    s = wall.length
    wall.panel(s/2, z, s, top-z, paint, 0)
    floors = int((top-z)/3.92)
    for j in range(1, floors+1):
        wall.panel(s/2, z+j*3.92-.2, s, .2, LINE, .05)
    if s > 10:
        bays = 10
        if m.detail:
            for i in range(bays+1):
                wall.panel(.06+i*(s-.12)/bays, z, .12, top-z, LINE, .08)
        for j in range(floors):
            for i in range(bays):
                if occupied(face, j, i, 11):
                    wall.panel((i+.5)*s/bays, z+j*3.92+.45, s/bays-.3, 2.5, LIT, .03)


def terrace(m, ring, z, top, paint):
    """A parapet with thickness around a lower deck."""
    inner = list(Polygon(ring).buffer(-.45, join_style=2).exterior.coords)[:-1]
    if Polygon(inner).exterior.is_ccw is False:
        inner = inner[::-1]
    m.cap(ring, top, paint, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, paint)
    m.cap(inner, z, ROOF)


def podium(m):
    # Street level is set back behind square piers.
    for side in (-1, 1):
        m.box(0, side*13.4, 0, 60.4, 16.8, 9.9, GLASS, top=False, bottom=False)
        for i in range(8):
            m.box(-32.5+i*65/7, side*23.75, .1, 1.45, 1.45, 9.8, STONE, top=False, bottom=False)
        for i in range(7):
            x = -32.5+(i+.5)*65/7
            if m.detail:
                for t in (-3, 0, 3):
                    m.box(x+t, side*21.88, .1, .14, .16, 9.8, FRAME, top=False, bottom=False)
                m.box(x, side*21.9, 4.3, 8, .2, .22, FRAME)
            if i % 3 != 1:
                m.box(x+1.5, side*21.83, .5, 2.6, .1, 3.5, LIT, top=False, bottom=False)
        m.light(-14, side*24, 7, 9, "ffcf96")
        m.light(16, side*24, 7, 9, "ffcf96")
    m.box(0, 0, 0, 62, 10.2, 9.9, GLASS, top=False, bottom=False)
    m.cap(BASE[::-1], 9.9, SOFFIT)

    south, east, step, bay, back, east2, north, west = m.walls(BASE)
    # Blank dark screen in three leaves on the plaza side.
    masked = {(j, i) for j in range(1, 5) for i in range(5, 14)}
    for wall, face, a, b, skip in ((south, 1, 11.2, 65.2, ()), (north, 2, 2, 56, masked)):
        grid(m, wall, 9.9, 40.9, PARKING, 17, 2.3, STONE, face, a, b, GARAGE, 24, skip)
    pitch = 54/17
    for i in range(3):
        s = 2 + (6.5+3*i)*pitch
        north.box(s, 14.35, 3*pitch-.35, .5, 15.35, metal("4a4540"), .12)
        if m.detail:
            for k in range(1, 6):
                north.panel(s, 14.35+k*2.56, 3*pitch-.35, .16, metal("69625a"), .4)
    grid(m, west, 9.9, 40.9, PARKING, 13, 2.3, STONE, 3, 4, 45.4, GARAGE, 24)
    for wall in (east, east2):
        wall.panel(wall.length/2, 9.9, wall.length, 31, STONE, 0)
        if m.detail:
            for k in range(1, 8):
                wall.panel(wall.length/2, 9.9+k*3.92, wall.length-.1, .07, SOFFIT, .03)
    # Paler glass on the parking levels in the avenue bay.
    for wall, face in ((step, 4), (bay, 5), (back, 6)):
        curtain_wall(m, wall, .08, 9.9, face+20, GLASS)
        curtain_wall(m, wall, 9.9, 40.9, face, GARAGE)
    terrace(m, [(-33.65, -24.7), (33.6, -24.7), (33.6, 24.7), (-33.65, 24.7)], 39.6, 40.9, STONE)

    # Glass canopies along the plaza and at the avenue corners.
    for x, y, w, d in ((27, 25.75, 25.2, 2.1), (-24.2, 25.75, 21.4, 2.1),
                       (36.65, 18.4, 6, 12.5), (36.65, -16.8, 6, 9.3)):
        m.box(x, y, 3.98, w, d, .16, CANOPY)
        if m.detail:
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                m.box(x+u*(w/2-.15), y+v*(d/2-.15), .1, .16, .16, 3.88, FRAME, top=False, bottom=False)
            for v in (-1, 1):
                m.box(x, y+v*(d/2-.06), 3.8, w, .12, .18, FRAME)


def bow(m, plan, z, top, rows, paint, face):
    for i, (a, b) in enumerate(zip(plan, plan[1:])):
        grid(m, m.wall(a, b), z, top, rows, 1, 2.05, paint, face, rate=12, first=i)


def shaft(m):
    # Lower stage, 24 m either side of the centre.
    for wall, face in ((m.wall((-24, -19.1), (24, -19.1)), 7), (m.wall((24, 19.1), (-24, 19.1)), 8)):
        grid(m, wall, 39.6, 107, LOW, 15, 1.85, ROSE, face)
    for wall, face in ((m.wall((-24, 19.1), (-24, 12.3)), 9), (m.wall((-24, -12.3), (-24, -19.1)), 10)):
        grid(m, wall, 39.6, 107, LOW, 2, 1.85, STONE, face)
    for a, b in (((24, -19.1), (24, -16.1)), ((24, 16.1), (24, 19.1)),
                 ((-24, 12.3), (-30.6, 12.3)), ((-30.35, -12.3), (-24, -12.3))):
        curtain_wall(m, m.wall(a, b), 39.6, 107, 11)
    bow(m, BOW_LOW, 39.6, 107, LOW, ROSE, 12)
    terrace(m, [(-24, -19.1), (24, -19.1), (24, 19.1), (-24, 19.1), (-24, 12.3),
                *BOW_LOW, (-24, -12.3)], 105.6, 107, STONE)

    # Upper stage. Three of its bays continue down beside the lower panel.
    for wall, face in ((m.wall((24, -16.1), (33.4, -16.1)), 13), (m.wall((33.4, 16.1), (24, 16.1)), 14)):
        grid(m, wall, 39.6, 105.6, LOW, 3, 1.85, STONE, face)
    for wall, face in ((m.wall((-21.6, -16.1), (33.4, -16.1)), 15), (m.wall((33.4, 16.1), (-21.6, 16.1)), 16)):
        grid(m, wall, 105.6, 142.4, HIGH, 17, 1.85, AMBER, face, .5, 54.5)
    for wall in (m.wall((-21.6, 16.1), (-21.6, 12.3)), m.wall((-21.6, -12.3), (-21.6, -16.1))):
        grid(m, wall, 105.6, 142.4, HIGH, 1, 1.85, STONE, 17)
    for a, b in (((33.4, -16.1), (33.4, -12.1)), ((33.4, 12.1), (33.4, 16.1)),
                 ((33.4, -12.1), (37.6, -12.1)), ((37.6, 12.1), (33.4, 12.1)),
                 ((37.6, -12.1), (37.6, 12.1))):
        curtain_wall(m, m.wall(a, b), 39.6 if b[0] == a[0] == 33.4 else 40.9, 142.4, 19)
    terrace(m, [(-21.6, -16.1), (33.4, -16.1), (33.4, -12.1), (37.6, -12.1),
                (37.6, 12.1), (33.4, 12.1), (33.4, 16.1), (-21.6, 16.1)], 141, 142.4, STONE)
    # The bowed wall rises past the shoulders, with tall blank louvres on top.
    for a, b in (((-18.4, 12.3), BOW_HIGH[0]), (BOW_HIGH[-1], (-18.4, -12.3))):
        curtain_wall(m, m.wall(a, b), 105.6, TOP, 20)
    bow(m, BOW_HIGH, 105.6, TOP, HIGH+[(140.9, 143.45)], AMBER, 21)
    for a, b in zip(BOW_HIGH, BOW_HIGH[1:]):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 146.3, 2.05, 5.8, metal("8f8579"), .04)


def crown(m):
    for i in range(10):
        a, b, c, d = VEIL[i], VEIL[i+1], BAND[i+1], BAND[i]
        za, zb, zc, zd = map(slope, (a, b, c, d))
        m.quad((*a, 141), (*b, 141), (*b, zb), (*a, za), DARK)
        m.quad((*a, za), (*b, zb), (*c, zc), (*d, zd), STONE)
        m.quad((*d, zd), (*c, zc), (*c, TOP), (*d, TOP), CROWN)
        if m.detail:
            wall = m.wall(a, b)
            if wall.length > 20:
                for j in range(1, 17):
                    s = j*wall.length/17
                    wall.panel(s, 142.4, .12, slope(wall.xy(s))-142.4, LINE, .06)
            wall.panel(wall.length/2, 145.2, wall.length, .16, LINE, .06)

    ring = BAND + BOW_HIGH
    inner = list(Polygon(ring).buffer(-.6, join_style=2).exterior.coords)[:-1]
    if Polygon(inner).exterior.is_ccw:
        inner = inner[::-1]
    m.cap(ring, TOP, STONE, [inner])
    m.sides(inner, 154, inner, TOP, STONE)
    # Open wells for the cooling plant and two roof shafts.
    wells = [(-23.3, -9.8, -14.6, 10.1, 150.5), (4.8, 4.7, 11.2, 11.3, 152.1), (-4.2, -11.1, 4.4, -4.7, 152.1)]
    holes = []
    for w, s, e, n, z in wells:
        hole = [(w, s), (w, n), (e, n), (e, s)]
        holes.append(hole)
        m.sides(hole, z, hole, 154, WELL)
        m.cap(hole[::-1], z, WELL)
        if m.detail:
            for a, b in edges(hole[::-1]):
                m.wall(a, b).box(m.wall(a, b).length/2, 154, m.wall(a, b).length+.2, .2, 1.15, STONE)
    m.cap(inner[::-1], 154, ROOF, holes)
    for y in (7.05, .1, -6.8):
        m.box(-19.35, y, 150.5, 4.6, 5.9, 4.7, metal("9da3a2"), bottom=False)
        for v in (-1.42, 1.42):
            m.column(-19.35, y+v, 155.2, 1.24, .18, STONE, 16 if m.detail else 8, cap=DARK)
            if m.detail:
                m.box(-19.35, y+v, 155.39, 2.2, .17, .06, WELL, .5, bottom=False)
                m.box(-19.35, y+v, 155.46, .17, 2.2, .06, WELL, .5, bottom=False)
    m.box(-12.7, .35, 154, 3.4, 8.7, 3.2, STONE, bottom=False)
    m.column(.2, .2, 154, .12, 3.8, FRAME, 5)
    for x, y in ((25.5, 13.8), (-27.1, 11.9), (-26.8, -11.9)):
        m.box(x, y, TOP, .3, .3, .6, brass("8d5148"), bottom=False)
        m.light(x, y, TOP+.8, 1.5, "ff4c3c", True)


def build(m):
    m.box(2.75, .25, 0, 75.7, 52.3, .08, pavers("cfc8bc"), bottom=False)
    podium(m)
    shaft(m)
    crown(m)
