"""Phillips House, its music-room wing, the Goh Annex and the Sant Building.

The survey joins the house to the chancery next door on Q Street, so that
neighbor is drawn here too, as quieter massing.
"""
from math import cos, sin, pi
from art import rectangle, brick, warm, ashlar, glass, shingle, standing_seam
from architecture import mechanical
from details import shrub, hip, pediment

PLACE = dict(
    name='The Phillips Collection',
    at=[-77.04701478, 38.91145462],
    angle=0,
    group='museum',
    order=37,
    detail=62,
    # Survey buildings 9943, 23754 and 29913, by centroid.
    replace=[[1.94, -5.63, 4, 4], [5.5, 34.2, 4, 4], [10.2, 52.3, 4, 4]],
    view=[7, 14, 6, 18.74, 52, -62],
)

RED = brick("9b4a3d")
ROUGH = ashlar("99604f")
STONE = "ad6b57"
TERRA = "a4574a"
COPPER = "648a7b"
PALE = standing_seam("bccab0")
SLATE = shingle("77818a")
WHITE = "c3c5bf"
GRAVEL = "b9ac97"
SAND = ashlar("dcbd84")
CREAM = "e5dac5"
LIME = "ddd4c0"
DARK = glass("405560")
ROOM = warm("5d625c")


def pane(m, w, s, z, wide, high, key, trim=STONE, hood=False, out=.05):
    """A dark sash or an occupied room, the same at either distance."""
    w.panel(s, z, wide, high, ROOM if key % 7 == 0 else DARK, out+.04)
    if not m.detail:
        return
    w.panel(s, z-.14, wide+.3, high+.28, trim, out)
    w.box(s, z-.2, wide+.44, .26, .16, trim, .1)
    w.panel(s, z+high*.5-.04, wide, .08, "5d8076", out+.07)
    if hood:
        w.box(s, z+high+.16, wide+.8, .56, .26, trim, .2)
        for side in (-1, 1):
            w.box(s+side*(wide/2+.2), z+high-.32, .22, .4, .48, trim, .16)


def dormer(m, w, s, z, trim, key, wide=1.25):
    """Narrow attic window under a segmental hood, set into the slate."""
    w.box(s, z, wide+.34, 1.5, 1.5, trim, -.95)
    w.panel(s, z+.22, wide-.12, 1.16, ROOM if key % 7 == 0 else DARK, -.14)
    if m.detail:
        w.panel(s, z+.76, wide-.12, .07, trim, -.11)
        for j in range(4):
            a, b = pi*j/4, pi*(j+1)/4
            r = wide/2+.3
            p = [(s+r*cos(t), z+1.5+.42*sin(t)) for t in (a, b)]
            m.tri(w.pt(s, z+1.5, -.12), w.pt(*p[0], -.12), w.pt(*p[1], -.12), trim)
            m.quad(w.pt(*p[0], -.12), w.pt(*p[0], -1.7), w.pt(*p[1], -1.7), w.pt(*p[1], -.12), trim)


def chimney(m, x, y, w, d, z, top):
    m.box(x, y, z, w, d, top-z, RED, bottom=False)
    m.box(x, y, top, w+.24, d+.24, .28, STONE)


def bow(x, y, wide, out, south=False, n=7):
    """Half ellipse on the east side, or on the south side, counterclockwise."""
    ring = []
    for j in range(n+1):
        t = pi*j/n
        u, v = -wide*cos(t), out*sin(t)
        ring.append((x+u, y-v) if south else (x+v, y+u))
    return ring


def house(m):
    walls = [(8.7, -21.5), (19.5, -21.5), (19.5, 1.2), (17.2, 1.2), (17.2, 19.6), (8.7, 19.6)]
    eaves = [(8.7, -22), (20, -22), (20, 1.7), (17.7, 1.7), (17.7, 20.1), (8.7, 20.1)]
    belt = [(8.7, -21.8), (19.8, -21.8), (19.8, 1.5), (17.5, 1.5), (17.5, 19.9), (8.7, 19.9)]
    knee = [(8.7, -20.3), (18.3, -20.3), (18.3, 0), (16, 0), (16, 18.4), (8.7, 18.4)]
    crown = [(8.7, -19.5), (17.5, -19.5), (17.5, -.8), (15.2, -.8), (15.2, 17.6), (8.7, 17.6)]

    m.prism(walls, -3, 1.9, ROUGH, cap=False)
    m.prism(walls, 1.9, 9.2, RED, cap=False)
    m.prism(walls, 9.2, 11.3, TERRA, cap=False)
    m.prism(belt, 9.05, 9.42, STONE, bottom=True)
    m.prism(eaves, 11.3, 11.62, COPPER, bottom=True)
    # The brick parapet stands over the eaves, outside the slate.
    rim = [(8.7, -21.85), (19.85, -21.85), (19.85, 1.55), (17.55, 1.55), (17.55, 19.95), (8.7, 19.95)]
    m.prism(rim, 11.62, 12.1, RED)
    # Gray slate below, then the pale upper slope and the flat white deck.
    m.prism(walls, 12.1, 14.5, SLATE, cap=False, roof=knee)
    m.prism(knee, 14.5, 16.6, PALE, cap=WHITE, roof=crown)
    if m.detail:
        for ring, z in ((knee, 14.5), (crown, 16.62)):
            m.rail([(*p, z) for p in ring], .09, "d3d4b8", 4)

    # The three-storey bow on Q Street.
    ring = bow(11.7, -21.5, 2.5, 1.8, True)
    m.prism(ring, -3, 1.9, ROUGH, cap=False)
    m.prism(ring, 1.9, 9.2, RED, cap=False)
    m.prism(ring, 9.2, 11.3, TERRA, cap=False)
    m.prism(bow(11.7, -21.5, 2.7, 2, True), 9.05, 9.42, STONE, bottom=True)
    m.prism(bow(11.7, -21.5, 2.9, 2.25, True), 11.3, 11.62, COPPER, bottom=True)
    m.prism(bow(11.7, -21.5, 2.75, 2.1, True), 11.62, 12.09, RED)
    for k in (1, 3, 5):
        w = m.wall(ring[k], ring[k+1])
        for z, high in ((2.9, 2.35), (6.35, 2.05), (9.72, 1.0)):
            pane(m, w, w.length/2, z, .85, high, 3*k+int(z)+4)
    south = m.wall((8.7, -21.5), (19.5, -21.5))
    for j, (z, high) in enumerate(((2.9, 2.35), (6.35, 2.05), (9.72, 1.0))):
        pane(m, south, 8.2, z, 1.2, high, j+5)
    for j, s in enumerate((3, 8.2)):
        dormer(m, south, s, 12.2, COPPER, j+3)

    # Twenty-first Street. Two bays, the entrance bow, then two more.
    east = m.wall((19.5, -21.5), (19.5, 1.2))
    for k, s in enumerate((1.7, 6.35, 16, 20.4)):
        for j, (z, high) in enumerate(((2.9, 2.35), (6.35, 2.05), (9.72, 1.0))):
            if k == 3 and j == 0:
                # Palladian window beside the gallery door.
                east.arch(s, z, 1.35, 2.75, STONE, .06, 6)
                east.arch(s, z+.1, 1.05, 2.5, ROOM, .1, 6)
                for side in (-1, 1):
                    east.panel(s+side*1.1, z+.1, .62, 1.85, DARK, .09)
            else:
                pane(m, east, s, z, 1.2, high, 2*k+3*j+4)
    for k, s in enumerate((6.4, 11, 15.8, 20.3)):
        dormer(m, east, s, 12.2, COPPER, k*3+1)
    chimney(m, 19.35, -17.5, 1.25, 2.3, 1.9, 17.7)
    chimney(m, 9.3, -18.2, 1.1, 2.2, 12.1, 17.7)
    if m.detail:
        east.panel(4, 12.7, 1.3, 1.6, STONE, .53)
        for s in (9, 13, 18.2):
            for j in range(8):
                a, b = pi*j/4, pi*(j+1)/4
                m.tri(east.pt(s, 10.35, .07), east.pt(s+.42*cos(a), 10.35+.42*sin(a), .07),
                      east.pt(s+.42*cos(b), 10.35+.42*sin(b), .07), STONE)

    # An open round porch carries the second-floor bow.
    ring = bow(19.5, -10.5, 3.1, 1.75)
    m.prism(ring, -3, 1.9, ROUGH, STONE)
    m.prism(bow(19.5, -10.5, 3.25, 1.95), 5, 5.95, STONE, bottom=True)
    m.prism(ring, 5.95, 9.2, RED, cap=False)
    m.prism(bow(19.5, -10.5, 3.3, 2), 9.05, 9.9, STONE, bottom=True)
    for k in (1, 3, 5):
        w = m.wall(ring[k], ring[k+1])
        pane(m, w, w.length/2, 6.35, .95, 2.05, 5*k+4)
    east.panel(11, 1.95, 2.3, 2.75, "8b5a37", .06)
    east.panel(11, 2.2, 1.6, 2.35, ROOM, .1)
    for k in (.8, 2.25, 3.75, 5.2):
        t = pi*k/6
        m.box(19.5+1.6*sin(t), -10.5-2.9*cos(t), 1.9, .48, .48, 3.1, STONE, top=False, bottom=False)
    for side in (-1, 1):
        for j in range(6 if m.detail else 2):
            q = j if m.detail else j*3+1
            m.box(21.35+.3*q, -10.5+side*(.85+.34*q), -1.5, 1.1, 1.5, 3.15-.27*q, STONE, side*.65, bottom=False)
        if m.detail:
            m.rail([(21.3, -10.5+side*2.1, 2.75), (22.8, -10.5+side*3.4, 1.35)], .05, "30383a", 4)
    m.light(22.2, -10.5, 3.3, 5, "ffcf88")

    # Music-room wing: gallery door, tall windows and leaded projection.
    wing = m.wall((17.2, 1.2), (17.2, 19.6))
    m.box(18.4, 3, -2, 2.4, 2.9, 7.6, ROUGH)
    m.box(18.45, 3, 5.6, 2.75, 3.2, .35, STONE)
    door = m.wall((19.6, 1.55), (19.6, 4.45))
    door.panel(1.45, 1.45, 1.75, 3.5, STONE, .05)
    door.panel(1.45, 1.5, 1.2, 2.9, "4a3830", .09)
    if m.detail:
        pediment(door, 1.45, 4.95, 2.3, .62, STONE, STONE, .2)
    for j in range(6 if m.detail else 2):
        q = j if m.detail else j*3+1
        door.box(1.45, -1.5, 2.3, .42, 2.85-.24*q, STONE, .21+.4*q)
    for k, s in enumerate((5, 7.8, 10.6)):
        pane(m, wing, s, 2.7, 1.35, 2.9, k*2+5, hood=True)
        if m.detail:
            wing.panel(s, 6.7, 1.9, 1.2, STONE, .06)
            wing.box(s, 2.3, 1.9, .7, .12, "30383a", .38)
        dormer(m, wing, s, 12.2, "5b5049", k+2)
    if m.detail:
        for s in (2.2, 5.6, 9, 12.4, 15.8):
            wing.panel(s, 9.75, 2.7, 1.15, "8f4a40", .05)
    m.box(18.5, 16.8, -3, 2.6, 5.4, 8.7, ROUGH)
    m.box(18.55, 16.8, 5.7, 2.9, 5.8, .4, STONE)
    leaded = m.wall((19.8, 14.1), (19.8, 19.5))
    for j in range(4):
        leaded.panel(1.05+j*1.1, 2.3, .92, 2.9, ROOM if j == 2 else glass("7b8b83"), .06)
    if m.detail:
        leaded.panel(2.7, 4.2, 4.3, .13, STONE, .1)
        for w, n in ((leaded, 9), (m.wall((19.8, 19.5), (17.2, 19.5)), 4)):
            for j in range(n):
                w.box(w.length*(j+.5)/n, 6.1, .2, .2, .55, STONE, -.08)
            w.box(w.length/2, 6.65, w.length+.1, .3, .16, STONE, -.08)
    chimney(m, 14.3, 19.75, 2, 1.05, 5.4, 17.4)

    # Stair and plant tower at the rear, then the glazed bridge.
    m.prism(rectangle(6.15, 16.4, 5.1, 7), -3, 14.7, RED, WHITE)
    mechanical(m, 6.15, 16.4, 14.7, 3.9, 2.8, 1.1, "aeb4ad", vents=2)
    m.box(2.65, 15.7, -3, 1.9, 5.9, 6.2, RED, top=COPPER)
    m.box(6.7, 22, 5, 3.6, 4.6, 6.4, glass("66858a"), top=COPPER)
    if m.detail:
        for x in (4.86, 8.54):
            for y in (20.3, 21.4, 22.6, 23.7):
                m.box(x, y, 5, .12, .14, 6.4, COPPER, top=False)
            m.box(x, 22, 8, .14, 4.2, .35, COPPER)


def annex(m):
    front = rectangle(13.6, 34.5, 7.8, 20.8)
    rear = rectangle(1.9, 34.5, 15.6, 20.8)
    # The front takes a third of the surveyed depth. Rooftop plant is spaced by eye.
    m.prism(front, -3, 13.1, RED, cap=False)
    m.prism(rear, -3, 15.1, RED, cap=False)
    m.box(13.75, 34.5, 12.45, 8.3, 21, .38, COPPER)
    # Slate slope, then the band of sloping studio glass.
    a = [(9.7, 24.1), (17.5, 24.1), (17.5, 44.9), (9.7, 44.9)]
    b = [(9.7, 25.7), (15.8, 25.7), (15.8, 43.3), (9.7, 43.3)]
    c = [(9.7, 26.2), (15.2, 26.2), (15.2, 42.8), (9.7, 42.8)]
    m.prism(a, 13.1, 15.4, shingle("7f9690"), cap=False, roof=b)
    m.prism(b, 15.4, 16.4, glass("7b9ba0"), cap=False, roof=c)
    m.box(12.5, 34.5, 16.4, 5.8, 17.2, .26, COPPER, top=GRAVEL)
    if m.detail:
        for j in range(11):
            y = 26.1+j*1.68
            m.beam((15.85, y, 15.42), (15.25, y, 16.4), .055, COPPER, 4)
    m.box(1.9, 34.5, 14.7, 16.1, 21.2, .4, COPPER)
    deck = rectangle(1.9, 34.5, 12, 17)
    m.prism(rear, 15.1, 17.5, standing_seam("6f9585"), cap=GRAVEL, roof=deck)
    m.box(-.1, 34.5, 17.5, 4, 12, .3, "56605f")
    for j in range(4):
        m.box(-.1, 30.08+j*2.95, 17.8, 3.2, 2.6, 1.5, "a5acab")
        if m.detail:
            for dx in (-.75, .75):
                m.column(-.1+dx, 30.08+j*2.95, 19.3, .58, .12, "3f494d", 10)
    if m.detail:
        for x, y in ((5, 28.5), (5, 32.5), (5, 36.5), (5, 40.5)):
            m.column(x, y, 17.5, .32, .7, "d3d7d3", 8)

    # Rear tower and its lower neighbors above the parking court.
    m.prism(rectangle(-8.65, 27.55, 5.5, 6.1), -3, 14.8, RED, cap=False)
    m.box(-8.65, 27.55, 14.6, 5.9, 6.5, .35, COPPER)
    m.prism(rectangle(-8.65, 27.55, 5.5, 6.1), 14.95, 16.9, COPPER, cap=GRAVEL, roof=rectangle(-8.65, 27.55, 3, 3.4))
    m.box(-8.5, 32.75, -3, 5.2, 4.4, 14, RED, top="7d7a73")
    m.box(-8.7, 38.9, -3, 5.6, 8, 15.6, RED, top="7d7a73")
    m.box(-8.7, 38.9, 12.3, 5.85, 8.2, .35, COPPER, top="7d7a73")
    chimney(m, -6, 42, 1.6, 1.5, 12, 19.4)
    west = m.wall((-11.5, 42.9), (-11.5, 34.9))
    for j in range(3):
        for k in range(2):
            pane(m, west, 2.4+k*3.2, 2.2+j*3.5, 1.1, 1.5, j*4+k*2+5)

    # Honey-colored street wall, open between the entrance piers.
    for y, d in ((26.7, 5.6), (42.25, 5.5)):
        m.box(18.5, y, -3, 2, d, 7.9, SAND)
        m.box(18.5, y, 4.9, 2.2, d+.1, .34, STONE)
        shop = m.wall((19.5, y-d/2), (19.5, y+d/2))
        shop.panel(d/2, 2.2, 2.4, 1.25, "8e8580", .04)
    porch = bow(19.4, 34.5, 5.25, 2.25, n=12 if m.detail else 6)
    m.prism([(17.5, 39.75), (17.5, 29.25)]+porch, 4.75, 5.4, STONE, "beb5aa", bottom=True)
    m.box(18.5, 34.5, -2, 2, 10, 2.5, "a99c8e")
    glazed = m.wall((17.5, 29.6), (17.5, 39.4))
    for j in range(7):
        glazed.panel(.7+1.4*j, .55, 1.26, 4.1, ROOM if j in (2, 3, 4) else DARK, .08)
    for y in (30.1, 32, 37, 38.9):
        m.box(19.6, y, -2, .8, .7, 6.75, STONE, top=False)
    m.light(21, 34.5, 3.5, 6, "ffd49a")

    face = m.wall((17.5, 24.1), (17.5, 44.9))
    face.box(face.length/2, 9.75, face.length+.1, .3, .32, STONE, .08)
    for k, s in enumerate((2.6, 10.4, 18.2)):
        pane(m, face, s, 6.35, .95, 2.6, 4*k+3, hood=True)
        pane(m, face, s, 10.65, 1.15, 1.15, 3*k+4)
    if m.detail:
        for s in (.45, 4.8, 8.2, 12.6, 16, 20.35):
            face.box(s, 5.4, .72, .2, 4.35, RED, .04)
        for s in (6.5, 14.3):
            face.panel(s, 10.45, 4.8, 1.5, "8e4438", .05)
    alley = m.wall((-5.9, 24.1), (17.5, 24.1))
    alley.box(alley.length/2, 9.75, alley.length, .3, .32, STONE, .06)
    for k, s in enumerate((3, 7.2, 21)):
        pane(m, alley, s, 6.35, .95, 2.4, 3*k+4)
        pane(m, alley, s, 10.65, 1.1, 1.15, 2*k+5)


def sant(m):
    """The 1884 apartment front with its new brick galleries behind."""
    shell = brick("aa6248")
    m.prism(rectangle(15.75, 52.45, 9.7, 14.7), -3, 13.9, CREAM, cap=False)
    m.box(15.9, 52.45, 13.75, 10.2, 14.8, .45, "6d5a53")
    low = [(10.9, 45.1), (20.6, 45.1), (20.6, 59.8), (10.9, 59.8)]
    high = [(10.9, 45.1), (18.4, 45.1), (18.4, 59.8), (10.9, 59.8)]
    m.prism(low, 14.2, 17, shingle("8e766e"), cap="9c948a", roof=high)
    m.box(17.6, 52.45, 17, 1.5, 14.7, .22, "545a5d")
    base = m.wall((20.6, 45.1), (20.6, 59.8))
    base.panel(7.35, -2, 14.7, 3.8, "a37a77", .05)
    # Canted window bay and its small gable.
    bay = [(20.6, 46.8), (21.65, 47.8), (21.65, 51.2), (20.6, 52.2)]
    m.prism(bay, -3, 1.8, "a37a77", cap=False)
    m.prism(bay, 1.8, 13.9, CREAM, cap=False)
    m.prism([(20.6, 46.5), (21.95, 47.7), (21.95, 51.3), (20.6, 52.5)], 13.75, 14.2, "6d5a53", bottom=True)
    roof = shingle("8e766e")
    peak, back = (20.5, 49.5, 17.3), (18.2, 49.5, 17.3)
    m.tri((21.75, 47.4, 14.2), (21.75, 51.6, 14.2), peak, roof)
    m.quad((21.75, 51.6, 14.2), (19.5, 52, 14.2), back, peak, roof)
    m.quad((19.5, 47, 14.2), (21.75, 47.4, 14.2), peak, back, roof)
    levels = ((2.4, 1.95), (5.4, 1.95), (8.4, 1.85), (11.3, 1.6))
    for j, (z, high) in enumerate(levels):
        for k, w in enumerate(m.walls(bay)[:3]):
            if k == 1:
                pane(m, w, .9, z, .95, high, 5*j+2, "c9b999")
                pane(m, w, 2.5, z, .95, high, 5*j+6, "c9b999")
            else:
                pane(m, w, w.length/2, z, .72, high, 3*j+k+1, "c9b999")
        for k, s in enumerate((9.4, 12.7)):
            if j or not k:
                pane(m, base, s, z, 1.15, high, 2*j+5*k+3, "c9b999")
        if m.detail and j:
            base.panel(7.35, z-.75, 14.6, .16, "cdbfa3", .055)
    base.panel(12.7, 1.4, 1.9, 2.9, "c9b999", .07)
    base.panel(12.7, 1.4, 1.35, 2.5, "73472e", .11)
    for j in range(5 if m.detail else 2):
        q = j if m.detail else j*2+1
        base.box(12.7, -1.5, 2, .4, 2.8-.26*q, "a37a77", .2+.38*q)
    dormer(m, base, 11, 14.3, "6d5a53", 5, 1.5)

    # Stepped rear galleries, the skylight and tall courtyard glazing.
    m.box(6.8, 52.4, -3, 8.2, 14.6, 16.4, shell, top=GRAVEL)
    m.box(-.35, 48.3, -3, 6.1, 6.4, 15.6, shell, top=GRAVEL)
    m.box(-.35, 48.3, 12.6, 3.4, 1.9, .5, "d4d9d5", top=glass("8aa9ae"))
    court = m.wall((2.7, 59.7), (2.7, 51.5))
    for s, width in ((2, 2.4), (6, 1.2)):
        court.panel(s, 1, width, 10.8, DARK, .06)
        court.panel(s, 4.4, width*.8, 2.1, ROOM, .1)
        if m.detail:
            for z in (2.8, 4.2, 6.7, 8.2, 9.7, 11.2):
                court.panel(s, z, width, .08, "b9c0bd", .13)
    stair = m.wall((-3.4, 51.5), (-3.4, 45.1))
    stair.panel(3.2, 1, 1.2, 10.5, DARK, .06)
    stair.panel(3.2, 1, 1.2, 2.3, ROOM, .1)
    if m.detail:
        court.panel(4.1, -1, 8.2, 4, SAND, .03)
        stair.panel(3.2, -1, 6.4, 4, SAND, .03)

    # Garden wall and cafe canopies in the courtyard.
    m.box(-18.5, 52.4, -2, .35, 14.4, 4.4, CREAM)
    m.box(-7.95, 59.6, -2, 21.1, .3, 4.4, CREAM)
    if m.detail:
        for x, y in ((-14, 49), (-14, 55), (-8, 49), (-8, 55)):
            m.column(x, y, -.5, .07, 3.2, "8c918c", 5)
            hip(m, x, y, 2.5, 2.5, 2.5, .55, "87a765", 0)
        for x, y in ((-16.8, 50.4), (-16.5, 57.5), (-14.8, 58.2)):
            shrub(m, x, y, .2, 1)


def chancery(m):
    """The joined limestone neighbor. Broad storeys and attic only."""
    tan = "c9b9a0"
    west = [(-21.3, -20.6), (-19.7, -22.4), (-7.6, -22.4), (-7.6, -7.3), (-13.2, -7.3),
            (-13.2, -4.4), (-10.9, -4.4), (-10.9, 4.7), (-21.3, 4.7)]
    m.prism(west, -3, 13.2, tan, cap=WHITE)
    m.box(.55, -14.7, -3, 16.3, 13.4, 16.2, tan, top=WHITE)
    m.box(3.2, -3.4, -3, 10.9, 9.2, 15.7, tan, top=WHITE)
    for a, b, count, offset in (((-19.7, -22.4), (-7.6, -22.4), 4, 0), ((-7.6, -21.4), (8.7, -21.4), 5, 3)):
        w = m.wall(a, b)
        w.panel(w.length/2, -3, w.length, 16.2, LIME, .03)
        w.box(w.length/2, 12.9, w.length, .7, .42, LIME, .15)
        w.box(w.length/2, 5.35, w.length, .3, .28, LIME, .08)
        # A shallow slate front, flush with the white roof behind it.
        p, q = w.pt(0, 13.32, 0), w.pt(w.length, 13.32, 0)
        r, s = w.pt(w.length, 16, -1.7), w.pt(0, 16, -1.7)
        m.quad(p, q, r, s, SLATE)
        m.box((a[0]+b[0])/2, a[1]+5.7, 13.2, w.length, 8, 2.8, tan, top=WHITE)
        for end, back in ((p, s), (q, r)):
            rear = (back[0], back[1], 13.2)
            m.tri(*((end, back, rear) if end is p else (end, rear, back)), tan)
        for k in range(count):
            x = w.length*(k+.5)/count
            for j, (z, high) in enumerate(((1.7, 2.7), (6.1, 2.7), (10, 1.9))):
                pane(m, w, x, z, 1.25, high, 3*k+2*j+offset+1, LIME, out=.06)
            dormer(m, w, x, 13.4, LIME, 2*k+offset)
    side = m.wall((-21.3, 4.7), (-21.3, -20.6))
    for k in range(7):
        for j in range(3):
            pane(m, side, 2+k*3.5, 1.9+j*3.9, 1.1, 2, 4*k+j*2+3, LIME)
    back = m.wall((8.7, 1.2), (-2.25, 1.2))
    for k in range(3):
        for j in range(3):
            pane(m, back, 2+k*3.4, 1.9+j*3.7, 1.1, 1.9, 3*k+j*5+4, LIME)
    if m.detail:
        # Two pyramidal skylights over the central stair.
        for x, y, size in ((4.6, -14.7, 2.6), (-3.5, -14.7, 2)):
            hip(m, x, y, 16.02, size, size, 1, glass("71858a"), 0)


def build(m):
    house(m)
    annex(m)
    sant(m)
    chancery(m)
    if m.detail:
        for y in (24.6, 26.4, 28.2, 41.4, 43.4):
            shrub(m, 22.1, y, .2, .85)
        for y in (-19.5, -16.6, 7, 10):
            shrub(m, 21.6, y, .3, .9)
