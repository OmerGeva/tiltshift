"""Miami Dade College, Wolfson Campus Building 1 (Building 1000), Downtown Miami.

Local +X runs north-east and -Y faces the south-east corner at NE 2nd Avenue.
The upper floors sit on the diagonal. The lower ledges and the terrace return
to the street grid, so their edges run at 45 degrees here.
"""
from art import glass, metal, pavers, warm

PLACE = dict(
    name="Miami Dade College Wolfson Building 1", at=[-80.1909, 25.7777],
    group="attraction", angle=46.8, view=[-5, -8, 13, 18.45, 57, -48], detail=60,
    replace=[[(-51.7, -16.4), (-35.8, -32), (-20.2, -32), (-20.2, -36.7), (-8.3, -49.2),
              (5.2, -49.2), (17.5, -36.7), (17.5, -18.6), (25.8, -18.6), (29.75, -11.3),
              (29.75, 11.9), (17.5, 22.5), (17.5, 30.4), (-27.8, 30.4), (-31.6, 15),
              (-31.6, .8), (-46, .8), (-46, -10.4)]],
)

WALL = "e8decb"
SHADE = "c9c1b0"
JOINT = "bdb4a2"
BASE = "aaa69e"
COPING = "ebe5d8"
ROOF = "c6c2b8"
SOFFIT = "a9a294"
DECK = pavers("bd9a89")
GLASS = glass("2d3740")
FRAME = metal("34383b")
WHITE = metal("eceae3")
STEEL = metal("9ba0a0")

MAIN = 29.55     # main roof
TALL = 33.9      # tall parapets and penthouses
EAST = 32.4
LEDGE = 15.8
DECK_Z = 16.4


def block(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def slab(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=False):
    m.prism(block(x0, y0, x1, y1), z, top, tint, cap=cap, bottom=bottom)


def parapet(m, ring, z, top, inset=.5):
    """An open screen around a sunken roof, for a rectangle."""
    (x0, y0), _, (x1, y1), _ = ring
    inner = block(x0+inset, y0+inset, x1-inset, y1-inset)
    m.sides(inner[::-1], z, inner[::-1], top, SHADE)
    m.cap(ring, top, COPING, holes=[inner[::-1]])
    return inner


def joints(m, face, z, top, pitch=3.05, levels=(), skip=()):
    """Precast panel seams. Close view only."""
    if not m.detail:
        return
    n = max(1, round(face.length/pitch))
    for i in range(1, n):
        s = face.length*i/n
        cuts = sorted((a, b) for u0, u1, a, b in skip if u0-.1 < s < u1+.1)
        low = z
        for a, b in cuts + [(top, top)]:
            if a-low > .4:
                face.panel(s, low, .075, a-low, JOINT, .03)
            low = max(low, b)
    for level in levels:
        spans = sorted((u0, u1) for u0, u1, a, b in skip if a-.05 < level < b+.05)
        start = 0
        for a, b in spans + [(face.length, face.length)]:
            if a-start > .4:
                face.panel((a+start)/2, level, a-start, .075, JOINT, .034)
            start = max(start, b)


def windows(m, face, s0, s1, z, top, bays, seed, share=5, rows=1):
    """Dark glazing with a few occupied bays. The same rooms light in both versions."""
    face.panel((s0+s1)/2, z, s1-s0, top-z, GLASS, .05)
    w, h = (s1-s0)/bays, (top-z)/rows
    for r in range(rows):
        for i in range(bays):
            if (seed*7 + i*i*3 + i*5 + r*11) % 17 < share-1:
                face.panel(s0+w*(i+.5), z+h*r+.14, w-.22, h-.28, warm("454e56"), .085)
    if m.detail:
        for i in range(bays+1):
            face.panel(s0+w*i, z, .11, top-z, FRAME, .12)
        for r in range(rows+1):
            face.panel((s0+s1)/2, z+h*r-(.1 if r == rows else 0), s1-s0, .1, FRAME, .115)


def footing(face, s0=0, s1=None):
    s1 = face.length if s1 is None else s1
    face.panel((s0+s1)/2, 0, s1-s0, 1.15, BASE, .04)


def main_block(m):
    ring = [(-46, -25.8), (14.3, -25.8), (14.3, 10.9), (-27.6, 10.9), (-27.6, 15),
            (-31.6, 15), (-31.6, .8), (-46, .8)]
    m.prism(ring, 0, MAIN, WALL, cap=ROOF)

    # South-east front, above the terrace. Set back beneath the tall box.
    front = m.wall((-46, -25.8), (14.3, -25.8))
    ribbon = (31, 53.4, 23.7, 26.8)
    low = (31.2, 50, 16.65, 19.05)
    lounge = (13.2, 19, 10.3, 12.2)
    windows(m, front, *ribbon, 11, 1)
    windows(m, front, *low, 10, 5)
    windows(m, front, *lounge, 3, 9)
    joints(m, m.wall((-15.2, -25.8), (14.3, -25.8)), DECK_Z, MAIN, levels=(22.6,),
           skip=[(.2, 22.6, 23.7, 26.8), (.4, 19.2, 16.65, 19.05)])
    joints(m, m.wall((-46, -25.8), (-42.1, -25.8)), 0, MAIN, levels=(5.4, 10.9, 16.4, 22.6))

    # South-west and plaza fronts. Openings here are estimates.
    west = m.wall((-46, .8), (-46, -25.8))
    windows(m, west, 3, 14, 23.7, 26.8, 5, 3)
    windows(m, west, 1.5, 9, 1.2, 4.4, 4, 6, 7)
    joints(m, west, 0, MAIN, levels=(5.4, 10.9, 16.4, 22.6),
           skip=[(3, 14, 23.7, 26.8), (1.5, 9, 0, 4.5)])
    plaza = m.wall((-31.6, .8), (-46, .8))
    windows(m, plaza, 1.2, 13.2, 1.2, 9.7, 5, 4, 5, 2)
    joints(m, plaza, 0, MAIN, levels=(10.9, 16.4, 22.6), skip=[(1.2, 13.2, 0, 9.8)])
    court = m.wall((-31.6, 15), (-31.6, .8))
    windows(m, court, 1.6, 12.6, 1.2, 9.7, 5, 8, 5, 2)
    joints(m, court, 0, MAIN, levels=(10.9, 16.4, 22.6), skip=[(1.6, 12.6, 0, 9.8)])
    for face in (west, plaza, court):
        footing(face)
    footing(m.wall((-46, -25.8), (-42.1, -25.8)))
    footing(m.wall((-32.4, -25.8), (-15.8, -25.8)))


def tall_box(m):
    """The overhanging south box and the screened stair bay beside it."""
    slab(m, -38.75, -29.75, -22.7, -13.75, 19.2, TALL, WALL, cap=ROOF, bottom=True)
    slab(m, -22.7, -29.75, -15.2, -25.7, 19.2, MAIN, WALL, cap=ROOF, bottom=True)
    slab(m, -22.7, -29.75, -15.2, -29.25, MAIN, TALL, WALL, cap=COPING)
    slab(m, -15.7, -29.25, -15.2, -17.5, MAIN, TALL, WALL, cap=COPING)
    front = m.wall((-38.75, -29.75), (-15.2, -29.75))
    windows(m, front, 1.1, 22.6, 21, 24, 9, 2)
    joints(m, front, 19.2, TALL, 2.6, levels=(28.2,), skip=[(1.1, 22.6, 21, 24)])
    joints(m, m.wall((-38.75, -13.75), (-38.75, -29.75)), MAIN, TALL)
    slab(m, -34.7, -13.8, -30.7, -9.6, MAIN, 32, SHADE, cap=ROOF)


def east_tower(m):
    slab(m, 12.3, -18.6, 25.8, -2.5, 0, EAST, WALL, cap=ROOF)
    face = m.wall((14.3, -18.6), (25.8, -18.6))
    skip = []
    for i, (z, top) in enumerate([(26.2, 28.2), (21.7, 23.6), (17.3, 19.1), (12.2, 14.3), (7.6, 9.7)]):
        s = 1.55 if i < 3 else 4.35
        windows(m, face, s-1.05, s+1.05, z, top, 1, i*3+1, 5)
        skip.append((s-1.05, s+1.05, z, top))
    joints(m, face, 0, EAST, 2.9, levels=(5.4, 10.9, 16.4, 25), skip=skip)
    face = m.wall((25.8, -18.6), (25.8, -3.75))
    for s0, s1, seed in ((.75, 7.2, 1), (8.1, 14.4, 5)):
        windows(m, face, s0, s1, 23.4, 30.5, 3, seed, 4, 2)
    joints(m, face, 0, EAST, 2.9, levels=(5.4, 10.9, 16.4),
           skip=[(.75, 14.4, 23.4, 30.5), (7.2, 15, 0, LEDGE)])
    footing(m.wall((14.3, -18.6), (25.8, -18.6)), 7.2)
    footing(face, 0, 7.3)
    # Low bay at the street-grid ledge.
    slab(m, 25.7, -11.3, 28.3, -3.7, 0, LEDGE, WALL, cap=ROOF)
    bay = m.wall((28.3, -11.3), (28.3, -3.75))
    windows(m, bay, 1.5, 6, 6.8, 9.7, 2, 7)
    joints(m, bay, 0, LEDGE, 2.5, levels=(5.4, 10.9), skip=[(1.5, 6, 6.8, 9.7)])
    footing(bay)


def north_wing(m):
    slab(m, 14.3, -3.75, 27.6, 11.8, 0, 15.5, WALL, cap=False)
    slab(m, 14.3, -3.75, 29.75, 11.9, 15.5, MAIN, WALL, cap=ROOF, bottom=True)
    face = m.wall((29.75, -3.75), (29.75, 11.9))
    windows(m, face, 5, 11, 17.2, 27.4, 3, 11, 4, 4)
    joints(m, face, 15.5, MAIN, 2.6, levels=(22.6,), skip=[(5, 11, 17.2, 27.4)])
    joints(m, m.wall((29.75, 11.9), (17.5, 11.9)), LEDGE, MAIN, levels=(22.6,))
    below = m.wall((27.6, -3.75), (27.6, 11.8))
    windows(m, below, 1, 14.2, 1.2, 4.5, 6, 6, 6)
    windows(m, below, 1, 14.2, 7.6, 11.2, 6, 3)
    footing(below)
    # Triangular ledge facing NE 4th Street.
    m.prism([(17.3, 11.7), (27.5, 11.7), (17.3, 22.5)], 0, LEDGE, WALL, cap=ROOF)
    face = m.wall((27.5, 11.7), (17.3, 22.5))
    windows(m, face, 1.4, 13.3, 8.2, 12.6, 6, 13)
    windows(m, face, 2.8, 12, 0, 4.4, 5, 2, 7)
    joints(m, face, 0, LEDGE, levels=(5.4,), skip=[(1.4, 13.3, 8.2, 12.6), (2.8, 12, 0, 4.4)])


def north_west_box(m):
    ring = block(-27.8, 10.6, 17.5, 30.4)
    m.sides(ring, 15.2, ring, TALL, WALL)
    inner = parapet(m, ring, MAIN, TALL)
    m.cap(inner, MAIN, ROOF)
    m.cap(ring[::-1], 15.2, SOFFIT)
    slab(m, -27.2, 10.8, 17, 28.4, 0, 15.2, WALL, cap=False)
    long = m.wall((17.5, 30.4), (-27.8, 30.4))
    joints(m, long, 15.2, TALL, levels=(22.6, 28.2))
    joints(m, m.wall((17.5, 12), (17.5, 30.4)), LEDGE, TALL, levels=(22.6, 28.2))
    joints(m, m.wall((-27.8, 30.4), (-27.8, 15)), 15.2, TALL, levels=(22.6, 28.2))
    low = m.wall((17, 28.4), (-27.2, 28.4))
    windows(m, low, 2, 41, 8.4, 13.2, 17, 4)
    windows(m, low, 2, 15.5, 1.2, 4.6, 6, 9, 6)
    windows(m, low, 29, 41, 1.2, 4.6, 5, 12, 6)
    footing(low)
    side = m.wall((-27.2, 28.4), (-27.2, 15))
    windows(m, side, 1.5, 11.5, 8.4, 13.2, 4, 7)
    footing(side)
    # Low plaza room.
    m.prism([(-10, 28.3), (1, 28.3), (1, 30.6), (-5.6, 37), (-10, 32.6)], 0, 5.7, WALL, cap=ROOF)
    # Rooftop: solid penthouse, screen fins, cooling tower and duct rack.
    slab(m, -13.1, 10.7, -1, 26.5, MAIN, TALL, SHADE, cap=ROOF)
    for x in (-23.4, -16.1, -8.9, -1.6, 5.8, 13):
        slab(m, x-.25, 26.4 if x in (-8.9, -1.6) else 25.8, x+.25, 30, MAIN, TALL-.05, SHADE, cap=COPING)
    slab(m, -27.4, 18.2, -23.2, 18.7, MAIN, TALL-.05, SHADE, cap=COPING)
    slab(m, 13, 18.2, 17.1, 18.7, MAIN, TALL-.05, SHADE, cap=COPING)
    slab(m, -21.9, 15.7, -17.9, 22.5, MAIN, 34.6, STEEL)
    for y in (17.4, 20.8):
        m.column(-19.9, y, 34.6, 1.35, .35, WHITE, 16 if m.detail else 8, cap=FRAME)
    if m.detail:
        for x in (6.3, 10):
            slab(m, x-.3, 12.5, x+.3, 25.4, MAIN, 30.5, STEEL)
        for i in range(8):
            slab(m, 6.6, 12.9+i*1.72, 9.7, 13.25+i*1.72, 29.95, 30.3, STEEL, bottom=True)


def roof_plant(m):
    """Atrium skylight of six by six pyramids, and the row of three fans."""
    x0, x1, y0, y1 = -14.2, 7.2, -12.1, 9.3
    slab(m, x0, y0, x1, y1, MAIN, 31.55, WHITE)
    step = (x1-x0-.8)/6
    for i in range(6):
        for j in range(6):
            x, y = x0+.4+step*(i+.5), y0+.4+step*(j+.5)
            r = step/2-.13
            m.prism(block(x-r, y-r, x+r, y+r), 31.57, 32.35,
                    glass("64767d"), cap=False,
                    roof=block(x-.05, y-.05, x+.05, y+.05))
            if m.detail:
                for a, b in ((-r, -r), (r, -r), (r, r), (-r, r)):
                    m.wire((x+a, y+b, 31.6), (x, y, 32.39), .05, WHITE)
    slab(m, 7.3, -4, 11, .8, MAIN, 32, SHADE, cap=ROOF)
    slab(m, -23.3, -15.3, -15, 9.8, MAIN, 30.9, STEEL, cap="b3b4b0")
    for y in (.1, -6.2, -12.3):
        n = 24 if m.detail else 12
        m.column(-18.4, y, 30.9, 3, 3.3, WHITE, n, cap=FRAME)
        if m.detail:
            for a, b in (((-2.6, 0), (2.6, 0)), ((0, -2.6), (0, 2.6))):
                m.beam((-18.4+a[0], y+a[1], 34.27), (-18.4+b[0], y+b[1], 34.27), .13, STEEL, 4)
            m.column(-18.4, y, 34.2, .55, .22, STEEL, 10)
            slab(m, -23, y-1.9, -21.7, y+1.9, 30.9, 31.9, STEEL)
    if m.detail:
        for x in (-23, -15.3):
            m.beam((x, -15, 31.6), (x, 9.6, 31.6), .12, STEEL, 4)
        for x, y in ((-40, -8.8), (-42.5, -10.6), (-36.5, -4), (2, -20), (22, 4)):
            m.column(x, y, MAIN, .3, .9, STEEL, 8)


def ledge_and_steps(m):
    # South ledge, parallel to NE 3rd Street, with two deep sheltered openings.
    m.prism([(-51.7, -16.4), (-35.8, -32), (-32.5, -28.8), (-32.5, -25.7), (-45.9, -25.7), (-45.9, -10.6)],
            0, 15.4, WALL, cap=ROOF)
    face = m.wall((-51.7, -16.4), (-35.8, -32))
    joints(m, face, 0, 15.4, levels=(5.4, 10.9), skip=[(.7, 7.3, .9, 4.2), (14.1, 21.5, .9, 4.2)])
    footing(face)
    for s, half in ((4, 3.2), (17.8, 3.5)):
        a, b = face.pt(s-half, 4.2, .055), face.pt(s+half, 4.2, .055)
        c, d = face.pt(s+half, 1.2, .055), face.pt(s-1.4, 1.2, .055)
        m.quad(d, c, b, a, GLASS)
    joints(m, m.wall((-45.9, -10.6), (-51.7, -16.4)), 0, 15.4, levels=(5.4, 10.9))
    footing(m.wall((-45.9, -10.6), (-51.7, -16.4)))

    # Stairs rise from both streets into the corners beside the terrace.
    for i in range(7):
        r = 8.6-i*.5
        m.prism([(14.2, -18.5), (14.2, -18.5-r), (14.2+r, -18.5)], i*.16, (i+1)*.16, "bcb8ae", cap="cbc7bd")
        r = 7-i*.45
        m.prism([(-15.7, -25.7), (-15.7-r, -25.7), (-15.7, -25.7-r)], i*.16, (i+1)*.16, "bcb8ae", cap="cbc7bd")
    door = m.wall((14.3, -25.8), (14.3, -18.6))
    windows(m, door, 1.9, 7, 1.15, 4.4, 4, 1, 9)
    door = m.wall((-22.4, -25.8), (-15.8, -25.8))
    windows(m, door, .6, 6, 1.15, 4.4, 4, 1, 9)
    if m.detail:
        for x, y, u, v in ((17.6, -21.5, 1.9, -1.9), (20, -19.4, 1.7, -1.7), (15.1, -23.2, 1.9, -1.9)):
            a, b = (x-u*.4, y-v*.4), (x+u*.55, y+v*.55)
            m.beam((*a, 2.05), (*b, 1.0), .045, FRAME, 4)
            m.beam((*a, 1.1), (*a, 2.05), .045, FRAME, 4)
            m.beam((*b, 0), (*b, 1.0), .045, FRAME, 4)
    m.light(17, -21.5, 4.2, 7, "ffd79c")
    m.light(-18.5, -28.5, 4.2, 6, "ffd79c")


def terrace(m):
    outer = [(-15.8, -25.7), (-17, -33), (-20.2, -36.7), (-8.3, -49.2), (5.2, -49.2),
             (17.5, -36.7), (13.8, -32.5), (14.3, -25.7)]
    # Storefront cut back beneath the street corner.
    lower = [(-15.8, -25.7), (-17, -33), (-20.2, -36.7), (-12, -45.3), (8.95, -45.3),
             (17.5, -36.7), (13.8, -32.5), (14.3, -25.7)]
    m.prism(lower, 0, 4.4, BASE, cap=False)
    m.sides(outer, 4.4, outer, 17.55, WALL)
    m.cap([(-12, -45.3), (-8.3, -49.2), (5.2, -49.2), (8.95, -45.3)][::-1], 4.4, SOFFIT)
    inner = [(-15.3, -25.7), (-16.5, -33.2), (-19.4, -36.7), (-8.05, -48.7), (4.95, -48.7),
             (16.75, -36.7), (13.3, -32.6), (13.8, -25.7)]
    m.cap(inner, DECK_Z, DECK)
    for a, b, c, d in zip(outer, outer[1:], inner, inner[1:]):
        m.quad((*a, 17.55), (*b, 17.55), (*d, 17.55), (*c, 17.55), COPING)
        m.quad((*d, DECK_Z), (*c, DECK_Z), (*c, 17.55), (*d, 17.55), SHADE)
    shop = m.wall((-12, -45.3), (8.95, -45.3))
    windows(m, shop, .7, 20.2, .35, 4.1, 10, 2, 7)
    for x in (-8.5, -3.8, .8, 5.4):
        slab(m, x-.45, -48.4, x+.45, -47.5, 0, 4.4, BASE, cap=False)
    m.light(-1.6, -47, 3.7, 8, "ffd79c")
    faces = m.walls(outer)
    for i in (2, 3, 4):
        joints(m, faces[i], 4.4, 17.55, levels=(10.9,))
    for i in (0, 1, 5, 6):
        joints(m, faces[i], 4.4, 17.55, 2.5, levels=(10.9,))
    windows(m, faces[4], 12, 15.6, .3, 4, 2, 9)
    # Angular bays hung over the two stair entrances.
    pods = [([(13.9, -33.3), (17.5, -28), (17.5, -22.2), (14.1, -20.8)], 7.4, 15.2),
            ([(-16.6, -33.6), (-15.6, -26.2), (-18.8, -26.4), (-20.2, -28), (-20.2, -31.2)], 8, 14.6)]
    for ring, z, top in pods:
        m.prism(ring, z, top, WALL, cap=ROOF, bottom=True)
        if m.detail:
            for face in m.walls(ring)[:4]:
                joints(m, face, z, top, 2.6, levels=(10.9,))
    if m.detail:
        # Planters and cafe tables around the edge of the roof terrace.
        for x, y in ((-14.6, -38.6), (-9.3, -44.6), (-2, -46.8), (5.6, -44.9), (11.6, -39)):
            m.box(x, y, DECK_Z, 1.3, 1.3, .75, "a77a5f", .785, top="5f7a48")
        for x, y in ((-11, -40), (-5.3, -44), (2.3, -43.8), (8.3, -40)):
            m.column(x, y, DECK_Z, .08, .75, FRAME, 6)
            m.column(x, y, DECK_Z+.75, .65, .06, WHITE, 12)


def build(m):
    main_block(m)
    tall_box(m)
    east_tower(m)
    north_wing(m)
    north_west_box(m)
    roof_plant(m)
    ledge_and_steps(m)
    terrace(m)
