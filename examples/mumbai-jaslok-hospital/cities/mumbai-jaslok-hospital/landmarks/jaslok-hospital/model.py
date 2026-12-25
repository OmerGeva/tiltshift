"""Jaslok Hospital, Peddar Road, Mumbai. A cream slab behind a low, awninged front block.

Local -Y faces the road (west), +X runs south. Zero is the centre of the front block.
"""
from art import glass, leaf, metal, pavers, rectangle, standing_seam, warm

PLACE = dict(name="Jaslok Hospital", at=[72.80984059, 18.97166038], angle=-84.6,
             group="attraction", view=[8, 12, 34, 18.3, 58, 112], detail=70,
             replace=[[-20, 14, 36, 32], [-13.6, -7.1, 13.6, 14]],
             lot=dict(ground=[-21, -11.5, 37, 33], surface="plaza"))

# Tower envelope (estimated): 56 by 18 m, 21 storeys, 76 m to the roof plant.
CX, CY, W, D = 8, 23, 56, 18
BASE, STOREY, FLOORS, ROOF = 4.4, 3.38, 20, 72
BLANK = 17                      # the windowless service storey near the top
BAY, FIN = 3.3, 1.96
GROUPS = (1, 3, 2, 3, 2, 3)     # window bays between the five white fins, north to south

CREAM = "eee7d3"
SHADE = "cfc3a0"
UNDER = "ddd2b4"
WHITE = "f1f2f2"
CANVAS = standing_seam("e3e4e0")
STEEL = metal("9aa3a8")
FASCIA = "7fa3b7"
PANE = glass("333c45")
BLUE = glass("4aa3bd")
DARK = glass("28323a")
LAMP = warm("8d8674")
RAIL = metal("a9adab")
ROOFING = "c4beb0"
BRICK = "b0714d"


def layout():
    """Centres of the window bays, their groups, and the fins between them."""
    bays, groups, fins, s = [], [], [], 0
    for i, n in enumerate(GROUPS):
        groups.append((s, n*BAY))
        bays += [(s+(k+.5)*BAY, k) for k in range(n)]
        s += n*BAY
        if i < len(GROUPS)-1:
            fins.append(s+FIN/2)
            s += FIN
    return bays, groups, fins


def occupied(face, floor, bay):
    n = (face*73856093 ^ (floor+1)*19349663 ^ (bay+1)*83492791) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    return (n ^ n >> 16) % 100 < 17


def facade(m, j, face):
    """The long fronts. Scalloped sunshades step across every storey."""
    bays, groups, fins = layout()
    for f in range(FLOORS):
        z = BASE+f*STOREY
        top = f == FLOORS-1
        if f != BLANK:
            tint = BLUE if top else PANE
            if not m.detail:
                for s, w in groups:
                    face.panel(s+w/2, z+1.0, w-1.0, 1.35, tint, .05)
            for i, (s, _) in enumerate(bays):
                on = occupied(j, f, i)
                if m.detail or on:
                    face.panel(s, z+1.0, 2.3, 1.45, LAMP if on else tint, .08)
                if m.detail:
                    face.panel(s-.38, z+1.0, .09, 1.45, WHITE, .12)
        for s, w in groups:
            if m.detail:
                face.box(s+w/2, z+2.92, w, 1.0, .42, SHADE, .5)
            else:
                face.panel(s+w/2, z+2.65, w, .7, SHADE, .1)
        if m.detail and not top:
            for s, _ in bays:            # shallow arch below each shade
                a, b, out = s-BAY/2, s+BAY/2, .98
                for u, v in ((a, a+.85), (b, b-.85)):
                    p = [face.pt(u, z+2.92, out), face.pt(u, z+2.5, out), face.pt(v, z+2.92, out)]
                    m.tri(*(p if u < v else p[::-1]), UNDER)
    for s in fins:
        face.box(s, BASE, FIN, 1.3, ROOF-BASE+.5, WHITE, .62)


def gable(m, j, face):
    """Narrow ends. Short ribbons between plain piers."""
    for f in range(FLOORS):
        z = BASE+f*STOREY
        if f == BLANK:
            continue
        for i, s in enumerate((4.8, 13.2)):
            on = occupied(j, f, i)
            face.panel(s, z+1.0, 5.0, 1.3, BLUE if f == FLOORS-1 else PANE, .05)
            if on:
                face.panel(s-1.2, z+1.0, 2.1, 1.3, LAMP, .09)
            if m.detail:
                face.box(s, z+2.45, 5.5, .5, .28, SHADE, .25)
                face.panel(s, z+1.0, .22, 1.3, CREAM, .12)


def tower(m):
    ring = rectangle(CX, CY, W, D)
    m.prism(ring, 0, ROOF, CREAM, cap=ROOFING)
    for j, face in enumerate(m.walls(ring)):
        (gable if j % 2 else facade)(m, j, face)
        # Parapet and roof edge band
        face.box(face.length/2, ROOF-.35, face.length+(1.1 if j % 2 == 0 else 0), .55, 1.0, SHADE, .05)
        if m.detail:
            n = 14 if j % 2 == 0 else 5
            for z in (1.2, 1.75):
                m.beam(face.pt(.2, ROOF+z, -.1), face.pt(face.length-.2, ROOF+z, -.1), .045, RAIL, 4)
            for i in range(n+1):
                m.beam(face.pt(.2+(face.length-.4)*i/n, ROOF+.6, -.1),
                       face.pt(.2+(face.length-.4)*i/n, ROOF+1.75, -.1), .045, RAIL, 4)
    # Ground storey in shadow behind the front block, and the exposed north corner
    front = m.wall((CX-W/2, CY-D/2), (CX+W/2, CY-D/2))
    front.panel(43, .4, 20, 3.2, DARK, .06)
    front.panel(3, .3, 5, 3.6, BRICK, .06)
    front.box(43, 3.75, 22, 2.2, .4, SHADE, 1.0)


def roof(m):
    m.box(-9, 22.5, ROOF, 9, 8, 3.1, "7196b1", top=metal("8099a8"), bottom=False)
    m.box(4, 24, ROOF, 15, 9, 2.7, UNDER, top=ROOFING, bottom=False)
    m.box(16, 21.5, ROOF, 8.5, 6.5, 4.0, WHITE, top=metal("b9bfc0"), bottom=False)
    m.box(28, 25, ROOF, 6, 5, 2.4, CREAM, top=ROOFING, bottom=False)
    if m.detail:
        louvre = m.wall((11.75, 18.25), (20.25, 18.25))
        for k in range(6):
            louvre.panel(4.25, ROOF+.6+k*.52, 7.9, .2, STEEL, .05)
        for x in (14, 18):
            m.column(x, 21.5, ROOF+3.98, 1.35, .02, DARK, 14)
        for x in (24, 32):
            m.column(x, 18, ROOF, .9, 1.7, "d8d8d2", 12)


def front_block(m):
    x0, x1, y0, y1 = -13.56, 13.56, -7.06, 14
    m.box(0, 3.47, 0, 27.12, 21.06, 5.0, CREAM, top=pavers("b7a993"), bottom=False)
    face = m.wall((x0, y0), (x1, y0))
    face.panel(13.56, .3, 26.4, 3.5, DARK, .06)
    for s in (3.4, 12.2, 16.9):
        face.panel(s, .7, 2.3, 2.2, LAMP, .1)
    # Blank fascia, returning along the south side
    face.box(13.56, 3.95, 27.5, .5, 1.55, FASCIA, .2)
    side = m.wall((x1, y0), (x1, y1))
    side.box(10.5, 3.95, 21, .4, 1.55, FASCIA, .15)
    side.panel(7, .4, 11, 3.3, glass("2f6f94"), .06)
    # Three canvas awnings; the entrance one reaches furthest
    for a, b, reach, z in ((-13.4, -4.4, 2.6, 3.9), (-4.2, 5.0, 4.1, 4.1), (5.2, 12.4, 2.6, 3.9)):
        q = [(a, y0-reach, z-1.15), (b, y0-reach, z-1.15), (b, y0-.5, z), (a, y0-.5, z)]
        m.quad(*q, CANVAS)
        m.quad(*[(x, y, z-.05) for x, y, z in q[::-1]], UNDER)
        m.quad((a, y0-reach, z-1.65), (b, y0-reach, z-1.65), q[1], q[0], WHITE)
        if m.detail:
            for x in (a+.15, b-.15):
                m.beam((x, y0-reach+.1, 0), (x, y0-reach+.1, z-1.15), .06, STEEL, 5)
    # Roof terrace beneath a broad white sheet roof
    eave, ridge = 8.0, 10.4
    q = [(-12.7, -4.6, eave), (10.6, -4.6, eave), (9.6, 13.4, ridge), (-11.7, 13.4, ridge)]
    m.quad(*q, CANVAS)
    m.quad(*[(x, y, z-.12) for x, y, z in q[::-1]], UNDER)
    m.quad((-12.7, -4.6, eave-.35), (10.6, -4.6, eave-.35), q[1], q[0], WHITE)
    m.box(-1, 11.5, 5, 19, 4, 3.2, "87927c", bottom=False)
    m.box(0, -6.3, 5, 26.2, .8, .75, "a6673f", top=leaf("5f8748"), bottom=False)
    m.box(12.9, 3.5, 5, .7, 18, .8, "a6673f", top=leaf("5f8748"), bottom=False)
    if m.detail:
        for x in (-12.2, -6.5, -.9, 4.7, 10.2):
            m.beam((x, -4.4, 5), (x, -4.4, eave), .09, STEEL, 5)
        for i in range(11):
            m.ellipsoid(-12+i*2.4, -6.3, 6.0, .75, .45, .5+.12*(i % 3), leaf("67904c"), 6, 4)
        for i in range(6):
            m.ellipsoid(12.9, -4+i*2.9, 6.05, .42, .75, .55, leaf("587f43"), 6, 4)
        for z in (6.3, 6.75):
            m.beam((-13.3, -5.75, z), (13.3, -5.75, z), .04, RAIL, 4)


def service_yard(m):
    """Fenced yard south of the front block with the white oxygen tank."""
    m.box(25, 3.2, 0, 20, 19.5, .1, "cdbca9", bottom=False)
    x, y = 19, 5
    n = 16 if m.detail else 8
    m.column(x, y, .9, 1.35, 6.2, WHITE, n, cap=False)
    m.lathe(x, y, [(1.35, 7.1), (1.0, 7.6), (0, 7.85)], WHITE, n)
    m.box(24, 8.5, .1, 4.2, 3, 4.2, metal("83898a"), bottom=False)
    m.box(30, 9, .1, 4.5, 2.6, 2.8, UNDER, bottom=False)
    if m.detail:
        for a, b in ((-.9, -.9), (.9, -.9), (.9, .9), (-.9, .9)):
            m.beam((x+a, y+b, .1), (x+a, y+b, 1.1), .14, STEEL, 5)
        unit = m.wall((21.9, 7), (26.1, 7))
        for k in range(7):
            unit.panel(2.1, .6+k*.5, 3.8, .16, DARK, .05)
        for p, q in (((15, -6.4), (34.8, -6.4)), ((34.8, -6.4), (34.8, 12.8))):
            for z in (.9, 1.9):
                m.beam((*p, z), (*q, z), .045, STEEL, 4)
            for i in range(9):
                t = i/8
                a = (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t)
                m.beam((*a, .1), (*a, 2.0), .055, STEEL, 4)


def build(m):
    tower(m)
    roof(m)
    front_block(m)
    service_yard(m)
    m.light(0, -9, 2.6, 9, "ffd9a0")
