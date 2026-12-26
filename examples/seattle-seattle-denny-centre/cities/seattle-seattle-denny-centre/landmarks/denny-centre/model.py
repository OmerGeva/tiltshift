"""Ren, first known as Denny Centre, at 2014 Fairview Avenue in Seattle.

Balcony edges swell and slip back once over the height of the tower. The two
tables hold the mean radius and that swing every ten degrees, fitted to laser
returns. Heights are metres above the pavement on Fairview Avenue.
"""
from math import cos, floor, hypot, pi, radians, sin, tau
from art import glass, metal, pavers, turf, warm

MEAN = [18.6, 18.7, 19.7, 21.2, 23.1, 23, 21.1, 19.8, 19.1, 19, 19.2, 20.2,
        22, 24, 23.2, 21.4, 19.9, 19.1, 18.8, 18.9, 19.6, 20.9, 22.2, 21.1,
        18.9, 17.6, 16.7, 16.3, 16.5, 17.1, 17.8, 19.1, 19.6, 19.3, 18.6, 18.3]
SWING = [.5, .6, 1.2, 1.4, 1.2, .5, .3, .5, .6, .75, 1, 1.2,
         1.3, .4, -.8, -1, -.8, -.65, -.5, -.3, -.1, -.1, -.5, -1.5,
         -1.2, -1, -.7, -.5, -.3, -.15, 0, 0, .1, .15, .3, .35]
CROWN = [16.4, 16.5, 17.5, 18.9, 20.8, 21.8, 20.6, 18.9, 18, 17.9, 18, 18.7,
         19.9, 20.8, 20.5, 19.3, 17.9, 16.9, 16.1, 15.4, 14.8, 14.3, 14, 14,
         14, 14.2, 14.5, 15, 15.7, 16.3, 16.9, 18.2, 18.7, 18.5, 17.7, 16.8]
CANOPY = [17.6, 17.6, 18.4, 19.6, 21.3, 22.4, 21.2, 19.1, 18, 18.1, 18.4, 19.1,
          20.6, 22.6, 23.6, 23.2, 21.5, 20.2, 19.7, 19.6, 19.9, 21, 23.1, 23.4,
          21.1, 19.1, 17.6, 17, 16.8, 17, 17.5, 18.7, 19.3, 18.8, 18, 17.6]

# Close together at the round corners, far apart along the four broad faces.
NEAR = (0, 16, 28, 37, 45, 53, 64, 80, 97, 111, 121, 129, 137, 147, 161, 180,
        199, 211, 220, 228, 238, 254, 274, 295, 308, 317, 328, 344)
FAR = (0, 26, 39, 49, 66, 104, 122, 132, 144, 180, 207, 220, 232, 258,
       300, 314, 328)
SLABS = [16.2] + [19.5+2.9*i for i in range(32)] + [112.4, 115.5, 118.6, 122.2]

PODIUM = [(-18.7, 10), (-18.6, 4), (-17.7, -4), (-17.3, -12), (-17.5, -22),
          (-18.5, -26), (-19, -30.5), (-17.5, -34), (-14, -36.5), (-10, -37),
          (-6, -35.5), (-2.5, -32.2), (1, -27.5), (5, -21), (10, -17.5),
          (13.5, -14.5), (16, -11), (19, -7), (23, -3), (26.5, .3), (29.5, 3.5),
          (31.5, 7), (32.3, 10.5), (31, 14.5), (28.5, 17.2), (24.5, 19), (20, 18.6),
          (13, 18.6), (5, 19), (-5, 19.5), (-13.5, 19.8), (-16, 18.5), (-17.5, 16)]
UPPER = [(18, -6), (22.5, -2), (26, 1.2), (28.8, 4.2), (30.6, 7.3), (31.2, 10.5),
         (30, 13.9), (27.7, 16.4), (24.2, 18), (20, 17.8), (13, 17.6), (10, 10), (10, -9)]
HOLE = [(-14.9, -7.6), (-14.9, -10), (-14.2, -11.5), (-11.5, -12.4), (-8.6, -13),
        (-7.9, -12.5), (-9.4, -11.1), (-11.1, -9.4), (-12.6, -7.9), (-13.8, -7)]

PLACE = dict(name="Ren (Denny Centre)", at=[-122.33386, 47.618243], angle=0,
             group="attraction", view=[2, -4, 62, 17.72, 60, -52], detail=58,
             replace=[PODIUM],
             lot=dict(surface="plaza", ground=[
                 (-20.6, 10), (-20.4, -4), (-19.4, -22), (-20.8, -30.5), (-19.2, -35.4),
                 (-14.7, -38.6), (-9.7, -39), (-4.8, -37.2), (3, -28.6), (12, -18.6),
                 (18, -11.4), (28, -1), (33.4, 6), (34.4, 10.7), (32.8, 15.6),
                 (29.4, 19.2), (25, 21), (5, 21), (-14, 21.6), (-17.8, 19.8), (-19.6, 16)]))

WHITE = "eef0ec"
RAIL = "bccaca"
BLEND = "d3dcd9"
DECK = "c9ceca"
FIN = "dfe5e3"
GLASS = glass("58727f")
DARK = glass("435865")
MULLION = metal("98a5a9")
SILVER = metal("c5cacb")
PANEL = metal("b3babc")
ROOF = "83878a"
LEAF = "58754a"


def at(table, degrees):
    """A smooth closed curve through the ten degree samples."""
    k = floor(degrees/10)
    t = degrees/10-k
    a, b, c, d = (table[(k+i) % 36] for i in (-1, 0, 1, 2))
    return b+t*(c-a+t*(2*a-5*b+4*c-d+t*(3*b-3*c+d-a)))/2


def loop(table, angles, inset=0):
    return [polar(q, at(table, q)-inset) for q in angles]


def balcony(q, z):
    return at(MEAN, q)+at(SWING, q)*cos(tau*(z-87)/93.7)


def core(q):
    return at(MEAN, q)-abs(at(SWING, q))-1.55


def polar(q, r):
    """Points sit on a 10 cm grid, which keeps the repeated floors compact."""
    return round(r*cos(radians(q)), 1), round(r*sin(radians(q)), 1)


def offset(ring, d):
    """Move a counterclockwise outline out by d metres."""
    out = []
    for (a, b), (x, y), (c, e) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        dx, dy = c-a, e-b
        s = hypot(dx, dy)
        out.append((x+d*dy/s, y-d*dx/s))
    return out


def annulus(m, outer, inner, z, tint):
    for i in range(len(outer)):
        j = (i+1) % len(outer)
        m.quad((*outer[i], z), (*outer[j], z), (*inner[j], z), (*inner[i], z), tint)


def band(m, ring, z, top, tint, depth=.8, cap=None):
    m.sides(ring, z, ring, top, tint)
    annulus(m, ring, offset(ring, -depth), top, cap or tint)


def tower(m):
    angles = NEAR if m.detail else FAR
    inner = [polar(q, core(q)) for q in NEAR]
    rim = inner if m.detail else [polar(q, core(q)) for q in FAR]
    m.sides(inner, 12.4, inner, 122.2, GLASS)
    for i, z in enumerate(SLABS):
        edge = [polar(q, balcony(q, z)) for q in angles]
        if m.detail:
            m.sides(edge, z-.38, edge, z, WHITE)
            m.sides(edge, z, edge, z+1.08, RAIL)
        else:
            m.sides(edge, z-.38, edge, z+.92, BLEND)
        if i == 36:
            m.cap(edge, z, DECK)
            break
        annulus(m, edge, rim, z, DECK)
        faces = m.walls(inner)
        # Occupied rooms keep the same place at both levels of detail.
        for j, face in enumerate(faces):
            if (i*i*3+j*j*17+(i+3)*(j+5)*7+i*19) % 37 < 5:
                w = min(face.length*.46, 2.5)
                face.panel(face.length*(.32 if (i+j) % 2 else .66), z+.12, w, 2.2,
                           warm(("7f8582", "878784", "8d8a80")[(i+2*j) % 3]), .07)
        if m.detail:
            # Balcony screens step sideways every few floors.
            top = SLABS[i+1]-.4
            for j in range(14):
                q = j*360/14+5+4*((i//3+j) % 3)
                a, b = polar(q, core(q)), polar(q, balcony(q, z)-.15)
                c = polar(q, core(q)+1)
                m.quad((*a, z), (*b, z), (*c, top), (*a, top), FIN)
    if m.detail:
        for face in m.walls(inner):
            n = max(1, round(face.length/2.6))
            for k in range(n):
                face.panel(face.length*k/n+.08, 16.2, .16, 105.6, MULLION, .045)


def crown(m):
    angles = NEAR if m.detail else FAR
    drum = loop(CROWN, angles)
    lining = loop(CROWN, angles, .9)
    low = loop(CROWN, angles, .35)
    m.sides(low, 122.2, low, 126.3, DARK)
    if m.detail:
        for face in m.walls(low):
            for k in range(2):
                face.panel(face.length*k/2, 122.2, .13, 4.05, SILVER, .05)
    for face in m.walls(low)[3::7]:
        face.panel(face.length/2, 122.4, min(2.2, face.length*.7), 2.7, warm("8b8981"), .09)
    m.sides(drum, 126.3, drum, 134.6, SILVER)
    annulus(m, drum, lining, 134.6, WHITE)
    m.sides(lining[::-1], 126.95, lining[::-1], 134.6, PANEL)
    m.cap(lining, 126.95, ROOF)
    if m.detail:
        for face in m.walls(drum):
            for z, h in ((126.8, 3.5), (130.9, 3.6)):
                face.panel(face.length/2, z, .07, h, PANEL, .03)
    # Two thin brims reach out over the southwest terrace, open to the sky.
    for z, trim in ((126.35, .4), (130.35, 0)):
        brim = loop(CANOPY, angles, trim)
        m.sides(brim, z, brim, z+.45, WHITE)
        if not trim or m.detail:
            m.cap(brim, z+.45, WHITE, holes=(drum, HOLE))
            m.sides(HOLE[::-1], z, HOLE[::-1], z+.45, WHITE)
        if m.detail:
            m.cap(brim, z, DECK, holes=(drum, HOLE))
    for x, y in ((-15.9, -12.2), (-16.2, -7.4), (-9.6, -14)):
        m.column(x, y, 122.2, .27, 8.2, WHITE, 8 if m.detail else 4, cap=False)
    # Lift housing, two raised roofs and the cooling plant inside the parapet.
    m.box(-.3, 1.2, 126.95, 10.6, 11.9, 7.35, PANEL, top=ROOF, bottom=False)
    m.box(9.7, .8, 126.95, 9.4, 12.6, 3.9, PANEL, top=ROOF, bottom=False)
    m.prism([(-13.6, -2.5), (-5.6, 3.5), (-2, 16.6), (-7, 16.3), (-12, 14.2),
             (-15, 10.6), (-15.5, 6), (-14.9, 1)], 126.95, 130.85, PANEL, ROOF)
    m.box(3.7, 11.6, 126.95, 3.9, 6, 4, SILVER, bottom=False)
    if m.detail:
        for y in (10.1, 13.1):
            m.column(3.7, y, 130.95, 1.27, .6, WHITE, 12, cap=metal("555d61"))
        m.box(9.6, -.6, 130.85, 1.9, 4.6, 1.2, SILVER, bottom=False)
        for x in (-2.4, -.4):
            m.box(x, -7.3, 126.95, .9, 4.8, 1.6, SILVER, bottom=False)
        for x, y in ((11.8, 3.8), (12.2, -3.2), (-9.5, 9), (-7.8, 5.4)):
            m.box(x, y, 130.85, .8, .8, .7, SILVER, bottom=False)


def strip(m, path, z, width):
    """A projecting glass canopy along part of the street wall."""
    outer = offset(path, width)
    for a, b, c, d in zip(path[1:-2], path[2:-1], outer[2:-1], outer[1:-2]):
        m.quad((*a, z+.18), (*d, z), (*c, z), (*b, z+.18), "dfe9e8")
        if m.detail:
            m.quad((*d, z-.16), (*c, z-.16), (*c, z), (*d, z), WHITE)


def podium(m):
    m.sides(PODIUM, 0, PODIUM, 12.4, DARK)
    line = offset(PODIUM, .45)
    for z, top in ((8.2, 9.15), (11.85, 12.85)):
        if m.detail or z > 10:
            band(m, line, z, top, WHITE, .9)
        else:
            m.sides(line, z, line, top, WHITE)
    m.cap(offset(PODIUM, -.4), 12.46, pavers("b9b7ae"))
    m.prism(UPPER, 12.46, 15.95, DARK, pavers("c8c5bb"))
    band(m, offset(UPPER, .4), 15.3, 16.35, WHITE, .8)
    if m.detail:
        for ring, z in ((line, 12.85), (offset(UPPER, .4), 16.35)):
            ring = offset(ring, -.12)
            m.sides(ring, z, ring, z+.75, RAIL)
    for j, face in enumerate(m.walls(PODIUM)):
        s = face.length
        service = 14 <= j <= 17
        if service:
            face.panel(s/2, 0, s, 8.2, PANEL, .06)
            if j == 16:
                face.panel(s/2, 0, 4.7, 4, metal("7d8588"), .13)
        n = max(1, round(s/2.3))
        for k in range(n):
            u = s*(k+.5)/n
            if m.detail:
                if service:
                    face.panel(s*k/n+.04, 4, .07, 4.1, MULLION, .1)
                else:
                    face.panel(s*k/n+.07, 0, .14, 8.2, SILVER, .08)
                face.panel(s*k/n+.07, 9.15, .14, 2.7, SILVER, .08)
            if not service and (j*5+k*3) % 11 < 4:
                face.panel(u, .35, s/n-.35, 3.5, warm("918c81"), .07)
            if (j*7+k*5) % 13 < 2:
                face.panel(u, 9.35, s/n-.4, 2.3, warm("878782"), .07)
    if m.detail:
        for j, face in enumerate(m.walls(UPPER)[:9]):
            for k in range(2):
                face.panel(face.length*k/2+.07, 12.8, .14, 2.5, SILVER, .08)
            if j % 4 == 1:
                face.panel(face.length*.25, 13, face.length*.4, 2.1, warm("878782"), .07)
    # Garage and loading doors interrupt the canopy on Virginia Street.
    strip(m, PODIUM[17:29], 4.35, 1.75)
    strip(m, PODIUM[5:16], 4.35, 1.75)
    for x, y in ((31.8, 5), (30.8, 17.5), (-1.5, -33.3), (-13, -37.5), (8, -20.2)):
        m.light(x, y, 3.8, 5.5, "ffd6a0")


def gardens(m):
    lawn = [(-2.5, -19.5), (-8.5, -21), (-7.5, -26), (-8.8, -31), (-5.5, -32.6),
            (-1.8, -28), (2, -22.5), (3, -19.5)]
    m.cap(lawn, 12.56, turf("799552"))
    m.prism([(-17, -20), (-16.4, -26), (-17.6, -30.6), (-15.8, -33.6), (-13.6, -34.6),
             (-14.4, -30), (-13.5, -24), (-14, -20)], 12.46, 13.2, LEAF)
    # The hedge curls around the smaller terrace beside Denny Way.
    curl = [(21, 15.6), (24, 16), (26.8, 14.6), (28.6, 12.4), (29.1, 10),
            (28.2, 7.3), (26, 4.4), (23.2, 1.8)]
    inside = [(21, 13.4), (23.6, 13.7), (25.2, 12.7), (26.2, 11.4), (26.5, 10),
              (26, 8.4), (24.2, 6), (21.6, 3.6)]
    for a, b, c, d in zip(curl, curl[1:], inside[1:], inside):
        m.quad((*a, 16.95), (*b, 16.95), (*c, 16.95), (*d, 16.95), LEAF)
        m.quad((*d, 15.95), (*c, 15.95), (*c, 16.95), (*d, 16.95), LEAF)
    if m.detail:
        for x, y, w, d in ((-10.8, -33, 2.2, 1.6), (-3, -24, 2.6, 1.8), (20, 9.5, 2.2, 1.3)):
            m.box(x, y, 12.46 if y < 0 else 15.95, w, d, .5, metal("8c7459"), bottom=False)
    for x, y, h in ((-15.4, -21.7, 3.9), (-15.6, -28, 4.4), (-15.4, -32.4, 4.1),
                    (-10.4, -27.6, 4.5), (-9.5, -32.2, 3.7), (-11, -21.6, 3.4)):
        m.tree(x, y, 12.5, h, "maple")


def build(m):
    podium(m)
    gardens(m)
    tower(m)
    crown(m)
