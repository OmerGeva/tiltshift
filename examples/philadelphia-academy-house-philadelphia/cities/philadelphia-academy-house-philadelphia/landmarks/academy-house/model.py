"""Academy House, 1420 Locust Street, Philadelphia. A 37-storey brick condominium bent around a raised court."""
from math import cos, hypot, pi, sin, tau
from art import ashlar, brick, glass, metal, pavers, warm

# The plan in metres on the building's own axes. Counterclockwise from the southwest corner.
CURVE = [(15.5, -16.82), (10.9, -15.1), (7.4, -13.2), (4.9, -10.9), (3.4, -8.6), (2.72, -6.2)]
TOWER = [(-10.1, -35.24), (27.09, -35.24), (27.09, -16.82), *CURVE, (2.72, 6.75),
         (21.24, 25.5), (21.24, 35.14), (-8.58, 35.14), (-8.58, 2.71),
         (-27.14, 2.71), (-27.14, -16.6), (-10.1, -16.6)]
SITE = [(-10.1, -41.4), (10.7, -41.4), (10.7, -35.24), (27.09, -35.24), (27.09, -16.82),
        (21.24, -16.82), (21.24, 35.14), (-8.58, 35.14), (-8.58, 2.71), (-27.14, 2.71),
        (-27.14, -16.6), (-10.1, -16.6)]
GROUND = [(-10.9, -42.2), (11.5, -42.2), (11.5, -36.04), (27.89, -36.04), (27.89, -16.02),
          (22.04, -16.02), (22.04, 35.94), (-9.38, 35.94), (-9.38, 3.51), (-27.94, 3.51),
          (-27.94, -17.4), (-10.9, -17.4)]

PLACE = dict(name="Academy House", at=[-75.1658775, 39.9479852], angle=-9.305,
             group="building", view=[2, -2, 50, 17.75, 57, -52], detail=95,
             replace=[SITE], lot=dict(ground=GROUND, surface="plaza"))

BASE, STOREY, STOREYS, ROOF, PARAPET = 20.3, 2.606, 32, 103.7, 104.75
COURT = 14.65

BRICK = brick("876352")
FAR_BRICK = brick("896656")
BAND = ashlar("d9ccb7")
PANEL = ashlar("93867c")
STONE = ashlar("bfb094")
PIER = ashlar("cabc9f")
DECK = metal("b4aea1")
GLASS = glass("50636f")
DOOR = glass("3d4a53")
SHADE = metal("35322f")
MULLION = metal("a89f90")
RAIL = metal("4a4440")
FAR_RAIL = metal("6d625a")
STEEL = metal("c3c5c2")
LAMP = warm("8f8a7d")

# Bays on each wall, as (middle, width) along the wall from its left end seen from outside.
S_BAYS = [(3.35, 6.5), (11.15, 6.3), (18.35, 6.5), (26.1, 6.0), (32.7, 4.2)]
BAYS = {
    1: [(9.4, 1.3), (15.3, 1.3)],                              # south wing, east end
    2: [(3.0, 2.8), (8.4, 2.8)],
    3: [(2.45, 3.7)], 4: [(2.0, 2.9)], 5: [(1.7, 2.4)], 6: [(1.4, 1.9)],
    8: [(3.4, 3.8), (9.4, 3.8)],                               # straight court wall
    9: [(2.3, 3.0), (6.3, 3.0), (10.4, 2.3), (15.7, 5.6), (23.9, 4.3)],
    10: [(1.7, 2.9), (7.0, 2.7)],
    11: [(2.9, 4.8), (7.8, 4.3), (11.6, 2.6), (18.9, 4.9), (26.0, 4.7)],  # Locust Street
    12: [(4, 3.2), (10, 3.2), (16.5, 3.2), (23, 3.2), (29, 3.2)],
    13: [(5, 3.0), (13, 3.0)],
    14: [(2.9, 3.2), (8.0, 3.3), (11.7, 3.3), (16.5, 3.2)],     # 15th Street
    15: [(4, 3.0), (11, 3.0)],
    16: [(9.4, 1.1)],
}
LOGGIAS = {(9, 0), (9, 1)}


def inset(ring, d):
    """Move every wall inward by d metres and join the corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        qx, qy = ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(qx-x, qy-y)
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (qx-x)/b, (qy-y)/b
        k = d/(1+ux*vx+uy*vy)
        out.append((x-k*(uy+vy), y+k*(ux+vx)))
    return out


def crown(m, ring, low, high, deck, width=.38):
    """A roof behind its parapet."""
    inner = inset(ring, width)
    m.cap(ring, high, BAND, [inner])
    m.sides(inner[::-1], deck, inner[::-1], high, BRICK)
    m.cap(inner, deck, low)


def occupied(face, bay, floor):
    """The same scattered rooms at both levels of detail."""
    return (face*37 + bay*53 + floor*29 + face*floor*7 + bay*floor*floor*11) % 97 < 15


def disc(m, wall, s, z, r, paint, out, n):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(wall.pt(s, z, out), wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), paint)


def facade(m, index, wall):
    south = index == 0
    bays = S_BAYS if south else BAYS.get(index, [])
    top = ROOF-BASE-.25
    for b, (s, w) in enumerate(bays):
        loggia = south or (index, b) in LOGGIAS
        wide = w-1.1 if south else w
        wall.panel(s, BASE, wide, top, DOOR if loggia else GLASS, .05)
        if m.detail and w > 2.5:
            for t in ((-.5+k/(3 if w > 4 else 2)) for k in range(1, 3 if w > 4 else 2)):
                wall.panel(s+t*wide, BASE, .16, top, MULLION, .09)
        for f in range(STOREYS):
            z = BASE+f*STOREY
            if occupied(index, b, f):
                n = 3 if w > 4 else 2 if w > 2.5 else 1
                pane = (f*5+b) % n
                wall.panel(s+((pane+.5)/n-.5)*wide, z+(.2 if loggia else .98),
                           wide/n-.22, 2.05 if loggia else 1.34, LAMP, .13)
            if m.detail and not loggia:
                wall.panel(s, z, wide+.06, .95, BRICK, .17)
                if w > 2:
                    wall.panel(s+(w*.17 if w > 4 else 0), z+.55, 1.15, .32, SHADE, .21)
    for f in range(STOREYS):
        z = BASE+f*STOREY
        if not m.detail and not south and bays:
            wall.panel(wall.length/2, z, wall.length, .95, FAR_BRICK, .2)
        if m.detail or not south and index not in range(3, 8):
            wall.panel(wall.length/2, z+2.36, wall.length, .24, BAND, .24)
    wall.panel(wall.length/2, ROOF+.1, wall.length, .24, BAND, .24)
    if south:
        balconies(m, wall)


def balconies(m, wall):
    """Five stacks a metre deep between brick fins, on the Latimer Street side."""
    height = STOREYS*STOREY-2.2
    for s, w in S_BAYS:
        for side in (-1, 1):
            wall.box(s+side*(w/2-.13), BASE+2.3, .26, 1.0, height, BRICK, .5)
        for f in range(1, STOREYS):
            z = BASE+f*STOREY
            if m.detail:
                wall.box(s, z-.2, w-.5, .98, .2, BAND, .49)
                wall.panel(s, z+.16, w-.5, .74, RAIL, .93)
            else:
                wall.panel(s, z-.2, w-.5, 1.1, FAR_RAIL, .98)


def locust(m, wall):
    """The open entrance hall, its round columns and the two portholes."""
    n = 20 if m.detail else 10
    # Stacked dark bay and pale concrete on the left of the hall.
    wall.panel(1.6, .5, 2.6, 12.6, GLASS, .08)
    wall.panel(5.0, 0, 3.6, 13.4, STONE, .08)
    wall.box(6.6, 13.5, 13.2, .5, 6.75, PANEL, .25)
    for k, s in enumerate((3.6, 9.2)):
        disc(m, wall, s, 16.5, 1.95, STONE, .54, n)
        disc(m, wall, s-.25, 16.5, 1.5, LAMP if k == 0 else GLASS, .6, n)
    # A glazed storey under the brick, then the solid panel at the right.
    wall.panel(21.5, 17.5, 16.6, 2.75, PANEL, .3)
    wall.panel(19.9, 13.8, 13.2, 3.5, GLASS, .1)
    wall.panel(26.4, 7.6, 5.4, 6.0, GLASS, .1)
    wall.box(26.5, 4.7, 6.4, .5, 3.0, PANEL, .25)
    wall.panel(26.4, .4, 5.2, 4.1, DOOR, .1)
    wall.panel(28.9, 7.7, 1.75, 9.8, PANEL, .3)
    for s in (10.4, 14.6, 18.8, 23.0):
        m.column(*wall.xy(s, .1), 0, .62, 13.5 if s < 11 else 17.5, PIER, 12 if m.detail else 6, cap=False)
    # Folded concrete canopy. Its face stays blank.
    a, b = 6.7, 16.2
    fold = [wall.xy(s, out) for s, out in ((a, 0), (a, 1.5), (a+1.7, 2.7), (b-3, 2.7), (b, 0))]
    fold = fold if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(fold, fold[1:]+fold[:1])) > 0 else fold[::-1]
    m.prism(fold, 6.2, 8.0, PANEL, cap=STONE, bottom=True)
    if m.detail:
        for s in (3.2, 6.8):
            for z in (4.4, 8.8):
                wall.panel(5.0 if s > 5 else 1.6, z, 3.6 if s > 5 else 2.6, .14, SHADE, .13)
        for s in (12.8, 17.0, 21.2):
            wall.panel(s, 13.8, .2, 3.5, SHADE, .16)
        wall.panel(26.4, 10.5, 5.4, .18, SHADE, .16)
        for s in (24.7, 26.4, 28.1):
            wall.panel(s, 7.6, .14, 6.0, SHADE, .16)
        for s in (8.6, 11.0, 13.2):
            m.light(*wall.xy(s, 1.2), 5.9, 2.6, "ffc27e", True)
    m.light(*wall.xy(16.5, -3), 5.5, 9, "ffbd78")


def fifteenth(m, wall):
    """Three portholes over the garage and loading doors."""
    n = 20 if m.detail else 10
    wall.panel(wall.length/2, 0, wall.length, 13.3, STONE, .06)
    wall.box(wall.length/2, 13.3, wall.length, .5, 6.95, PANEL, .25)
    for k, s in enumerate((3.4, 9.7, 16.0)):
        disc(m, wall, s, 16.6, 1.95, STONE, .54, n)
        disc(m, wall, s+.2, 16.6, 1.5, LAMP if k == 1 else GLASS, .6, n)
        wall.panel(s, 6.6, 4.3, 4.6, GLASS, .1)
    for s in (6.0, 13.2):
        wall.panel(s, 0, 4.0, 3.7, SHADE, .12)
        steps = 6 if m.detail else 3
        arc = [(-1.7*cos(pi*i/steps), 3.6+1.1*sin(pi*i/steps)) for i in range(steps+1)]
        for (u, z), (v, h) in zip(arc, arc[1:]):
            m.quad(wall.pt(s+u, z, 2.6), wall.pt(s+v, h, 2.6), wall.pt(s+v, h, .1), wall.pt(s+u, z, .1), STONE)
            # The soffit sits a hand's width inside the shell.
            p, q, i, j = u*.92, v*.92, max(3.6, z-.12), max(3.6, h-.12)
            m.quad(wall.pt(s+p, i, .1), wall.pt(s+q, j, .1), wall.pt(s+q, j, 2.55), wall.pt(s+p, i, 2.55), SHADE)
            m.tri(wall.pt(s, 3.6, 2.6), wall.pt(s+v, h, 2.6), wall.pt(s+u, z, 2.6), PIER)
    if m.detail:
        for s in (3.4, 9.7, 16.0):
            for t in (-.7, .7):
                wall.panel(s+t, 6.6, .15, 4.6, SHADE, .15)
        for z in (5.2, 12.2):
            wall.panel(wall.length/2, z, wall.length, .12, SHADE, .1)


def podium(m):
    # The hall is a real recess, seven metres deep, below the glazed storey.
    west, east, back, soffit = -1.8, 10.9, 28.1, 13.5
    low = TOWER[:12]+[(east, 35.14), (east, back), (west, back), (west, 35.14)]+TOWER[12:]
    m.prism(low, 0, soffit, STONE, cap=False)
    m.prism(TOWER, soffit, BASE, STONE, cap=False)
    m.quad((west, 35.14, soffit), (east, 35.14, soffit), (east, back, soffit), (west, back, soffit), SHADE)
    m.quad((west, back, .06), (east, back, .06), (east, 35.14, .06), (west, 35.14, .06), pavers("a5978a"))
    hall = m.wall((east, back), (west, back))
    hall.panel(hall.length/2, 0, hall.length-.3, soffit-.3, DOOR, .1)
    for k, (s, z) in enumerate(((2.2, 4.6), (6.2, .4), (6.2, 8.8), (10.3, 4.6))):
        hall.panel(s, z, 3.3, 3.4, warm("b78556"), .16)
    if m.detail:
        for z in (4.1, 8.3, 12.5):
            hall.panel(hall.length/2, z, hall.length-.3, .35, PANEL, .22)
        for x, y in ((1.5, 31), (6.8, 30.6)):
            m.column(x, y, 0, .5, soffit, PIER, 10, cap=False)
    walls = m.walls(TOWER)
    locust(m, walls[11])
    fifteenth(m, walls[14])
    south = walls[0]
    south.panel(28.5, 0, 15.5, 13.0, STONE, .1)
    south.panel(28.5, .2, 13.5, 3.6, SHADE, .16)
    south.panel(28.5, 8.2, 13.5, 3.4, GLASS, .16)
    south.panel(south.length/2, 13.5, south.length, 6.7, PANEL, .2)
    # Service block and the low garage roof on Latimer Street.
    m.box(-4.95, -38.32, 0, 10.2, 6.16, 19.25, PANEL, top=DECK, bottom=False)
    m.box(5.45, -38.32, 0, 10.5, 6.16, 4.6, STONE, top=metal("cdbfa8"), bottom=False)
    block = m.wall((-10.05, -41.4), (.15, -41.4))
    block.panel(5.1, 0, 7.6, 4.1, SHADE, .1)
    block.panel(5.1, 14.3, 8.6, 1.9, SHADE, .1)
    garage = m.wall((.2, -41.4), (10.7, -41.4))
    garage.panel(5.2, .1, 8.4, 3.5, SHADE, .1)


def court(m):
    ring = [(27.09-5.85, -16.82), (21.24, 25.5), (2.72, 6.75), *CURVE[::-1]]
    # Raised decks avoid pavers, which the live map fades like street paving.
    m.cap(ring, COURT, metal("b7ab98"))
    m.quad((21.24, -16.82, 0), (21.24, 25.5, 0), (21.24, 25.5, COURT), (21.24, -16.82, COURT), STONE)
    m.box(12.6, -2.5, COURT, 5.4, 11.5, .18, metal("8c9a72"), bottom=False)
    for x, y, h in ((18.6, -11, 5.2), (18.2, -5, 5.8), (6.0, -4.5, 4.6), (7.6, -9.6, 4.2),
                    (7.0, 5.4, 4.7), (18.4, 5.6, 4.3), (18.6, 12.5, 5.3), (15.2, 15.2, 4.0)):
        if m.detail:
            m.box(x, y, COURT, 2, 2, .55, STONE, bottom=False)
        if m.detail or h > 4.4:
            m.tree(x, y, COURT+.3, h)


def fans(m, x, y, z, across, along, r, gap):
    for i in range(across):
        for j in range(along):
            m.column(x+(i-(across-1)/2)*gap, y+(j-(along-1)/2)*gap, z, r, .18, SHADE, 8)


def roof(m):
    m.sides(TOWER, BASE, TOWER, PARAPET, BRICK)
    crown(m, TOWER, DECK, PARAPET, ROOF)
    # Brick mechanical storeys over the elevators, open to the sky inside.
    core = [(-21.4, -12.8), (-6.8, -12.8), (-6.8, -1.1), (-21.4, -1.1)]
    m.sides(core, ROOF, core, 113.6, BRICK)
    crown(m, core, DECK, 113.6, 109.9, .6)
    for wall in m.walls(core):
        for z in (106.7, 110.1):
            wall.panel(wall.length/2, z, wall.length, .3, BAND, .1)
    for x, y, dx, dy in ((-20.8, -12.2, 1, 1), (-7.4, -12.2, -1, 1), (-7.4, -1.7, -1, -1), (-20.8, -1.7, 1, -1)):
        m.beam((x+3.4*dx, y, 113.3), (x, y+3.4*dy, 113.3), .22, STEEL, 4)
    m.box(-17.9, -7.8, 110.9, 2.9, 7.8, 4.0, STEEL, bottom=False)
    m.box(-1, -8.65, 104.1, 2.6, 4.0, 2.45, STEEL, bottom=False)
    m.box(-4.6, -9.5, 104.1, 4.6, 1.8, 1.25, STEEL, bottom=False)
    # Stair head with a sloping hatch down to the east parapet.
    m.box(21.4, -24.3, ROOF, 2.6, 3.2, 2.9, BRICK, top=DECK, bottom=False)
    a, b = -25.8, -22.8
    m.quad((22.7, a, 106.6), (26.6, a, 104.8), (26.6, b, 104.8), (22.7, b, 106.6), metal("dcd8cc"))
    m.quad((22.7, a, ROOF), (26.6, a, ROOF), (26.6, a, 104.8), (22.7, a, 106.6), BRICK)
    m.quad((26.6, b, ROOF), (22.7, b, ROOF), (22.7, b, 106.6), (26.6, b, 104.8), BRICK)
    if m.detail:
        for x, y in ((-6.5, -18.8), (-5, -28), (-.7, -27.9), (9.7, -27.9), (14.1, -28), (21.5, -31),
                     (-1.4, -20.9), (-5.7, 3.4), (-3.5, 20), (-1, 23)):
            m.column(x, y, ROOF, .48, .9, STEEL, 8)
        for x, y in ((-3.3, 28.4), (2.2, 28.6), (14.1, 29.8), (7.2, 20.5), (13.5, -22), (-3.4, -24.6)):
            m.box(x, y, ROOF, 1.1, 1.1, .8, metal("e2dfd6"), bottom=False)
        fans(m, -17.9, -7.8, 114.9, 2, 4, .62, 1.45)
        fans(m, -1, -8.65, 106.55, 2, 3, .45, 1.15)
        walk = [(-6, -17.6), (-.6, -17.4), (13.5, -26.2), (18.5, -26.4)]
        for (x, y), (u, v) in zip(walk, walk[1:]):
            d = hypot(u-x, v-y)
            p, q = -(v-y)/d*.45, (u-x)/d*.45
            m.quad((x-p, y-q, ROOF+.05), (u-p, v-q, ROOF+.05), (u+p, v+q, ROOF+.05), (x+p, y+q, ROOF+.05),
                   metal("9a7758"))


def build(m):
    podium(m)
    court(m)
    roof(m)
    for i, wall in enumerate(m.walls(TOWER)):
        facade(m, i, wall)
