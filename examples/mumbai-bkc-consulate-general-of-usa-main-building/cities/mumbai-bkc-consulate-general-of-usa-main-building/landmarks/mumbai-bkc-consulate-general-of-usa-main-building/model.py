"""Main office building of the United States Consulate General, Bandra Kurla Complex.

The ground outline adapts one machine-inferred footprint. Every height, upper
setback and bay is an estimate made by eye. +Y is the north visitor side.
"""
from zlib import crc32

from art import ashlar, glass, metal, pavers, rectangle, warm

W, S, N = -26.9, -45.2, 45.3
E, E2 = 25.2, 27.6            # east wall, and the deeper east block
MID, BAR = 1.9, 12.4          # wing / glazed bar / east block
S2, STEP = -36.2, 9.4
OUTLINE = [(W, S), (MID, S), (MID, S2), (E2, S2), (E2, STEP), (E, STEP), (E, N), (W, N)]
Z1, Z2, Z3, Z4 = 5.4, 10.0, 13.8, 18.4

PLACE = dict(name="Consulate General of the United States", at=[72.86848081, 19.06507107],
             angle=4.8, group="attraction", view=[0, 2, 6, 18.35, 56, 142],
             detail=60, replace=[OUTLINE],
             lot=dict(ground=[(W-1, S-1), (MID+1, S-1), (MID+1, S2-1), (E2+1, S2-1), (E2+1, N+1),
                              (W-1, N+1), (W-1, 8), (W-8, 8), (W-8, -6), (W-1, -6)],
                      surface="plaza"))

STONE = ashlar("c59a78")
PLINTH = ashlar("d2ad8b")
SHADE = ashlar("a97e60")
COPING = ashlar("e6d8c2")
FASCIA = metal("ddd9d0")
ROOF = "bdb8ae"
ROOF_HI = "cbc6bc"
GLASS = glass("3f5260")
FRAME = metal("6d6a66")
LOUVRE = metal("b9b6ae")
UNIT = metal("a7aaa8")
ROOM = ("d9a866", "c9995c", "e0b678")


def pane(i, j, share=3):
    """The same occupied rooms at both detail levels, about three in eight."""
    k = crc32(f"{i}/{j}/bkc".encode()) % 97 % 8
    return warm(ROOM[(i+j) % 3]) if k < share else GLASS


def block(m, box, z, top, tint, roof=ROOF):
    w, s, e, n = box
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=roof, bottom=False)


def parapet(m, z, *runs, h=.55, t=.5):
    """Coping just inside a wall. Each run is an axis-aligned west, south, east, north."""
    for w, s, e, n in runs:
        m.box((w+e)/2, (s+n)/2, z, max(e-w, t), max(n-s, t), h, COPING, bottom=False)


def windows(m, face, n, z, h, width, floor, margin=1.6, skip=None):
    for i in range(n):
        s = margin+(face.length-2*margin)*(i+.5)/n
        x, y = face.xy(s)
        if skip and skip(x, y):
            continue
        tint = pane(i, floor)
        if m.detail:
            face.panel(s, z-.22, width+.5, h+.44, SHADE, .04)
            face.panel(s, z, width, h, tint, .09)
            face.panel(s, z, .09, h, FRAME, .13)
            face.panel(s, z+h*.68, width, .09, FRAME, .13)
            face.box(s, z-.36, width+.6, .34, .16, COPING, .14)
        else:
            face.panel(s, z, width, h, tint, .09)


def glazing(m, face, bays, z, h, floor, margin=.5, louvres=False):
    """Occupied bays in a dark window wall, with fins and thin sunshades."""
    step = (face.length-2*margin)/bays
    face.panel(face.length/2, z, face.length-2*margin, h, GLASS, .05)
    for i in range(bays):
        tint = pane(i, floor, 4)
        s = margin+step*(i+.5)
        if tint is not GLASS:
            face.panel(s, z+.1, step-.3, h-.2, tint, .1)
    if m.detail:
        for i in range(bays+1):
            face.box(margin+step*i, z, .16, .24, h, FASCIA, .16)
        for k in range(1, 5 if louvres else 2):
            q = z+h*k/(5 if louvres else 2)
            face.box(face.length/2, q, face.length-2*margin, .2, .07, LOUVRE, .2)


def plinth(m):
    m.prism(OUTLINE, 0, Z1, PLINTH, cap=ROOF)
    parapet(m, Z1, (W, N-.5, E, N), (E-.5, STEP, E, N-.5), (W, 36, W+.5, N-.5))
    north = m.wall((E, N), (W, N))
    windows(m, north, 13, 1.25, 2.7, 1.45, 0, 4.3)
    west = m.wall((W, N), (W, S))
    windows(m, west, 19, 1.25, 2.7, 1.45, 1, 1.7, lambda x, y: -5.6 < y < 7.6)
    # Shallow stone piers give the west garden front its close uplit rhythm.
    if m.detail:
        for i in range(20):
            s = 1.7+(west.length-3.4)*i/19
            if not -5.4 < west.xy(s)[1] < 7.4:
                west.box(s, 0, .62, .44, 4.85, COPING, .1)
        for face in (north, west):
            face.panel(face.length/2, 4.86, face.length, .2, COPING, .06)
    # Glazed corner at the north-east.
    east = m.wall((E, STEP), (E, N))
    glazing(m, east, 3, .5, 3.7, 6, 27)
    windows(m, east, 5, 1.7, 1.8, 1.2, 7, 5)
    for y in (39, 29, 19, -12, -22, -32, -41):
        m.light(W-.7, y, .5, 5.2, "ffd49a")
    for x in (19, 8, -3, -14, -23):
        m.light(x, N+.6, .5, 4.6, "f5dfae")


def west_wing(m):
    box = (W, S, MID, 36)
    block(m, box, Z1, Z2, STONE)
    parapet(m, Z2, (W, 35.5, MID, 36), (W, S+.5, W+.5, 35.5), (W, S, MID, S+.5),
            (MID-.5, 17, MID, 35.5))
    windows(m, m.wall((MID, 36), (W, 36)), 9, 6.35, 2.35, 1.5, 2, 1)
    windows(m, m.wall((W, 36), (W, S)), 21, 6.35, 2.35, 1.4, 3, 1.2)
    south = m.wall((W, S), (MID, S))
    windows(m, south, 8, 6.35, 2.35, 1.4, 4, 1.4)
    windows(m, south, 8, 1.25, 2.5, 1.4, 5, 1.4)
    # The plain third-level block fills the angle between wing and bar.
    block(m, (-15, -41, MID, 10), Z2, Z3, STONE, ROOF_HI)
    parapet(m, Z3, (-15, 9.5, MID, 10), (-15, -40.5, -14.5, 9.5), (-15, -41, MID, -40.5))
    if m.detail:
        for face in m.walls(rectangle(-6.55, -15.5, 16.9, 51)):
            face.panel(face.length/2, 12.9, face.length, .14, SHADE, .05)


def bar(m):
    """Four storeys of glass seen end-on, under a pale oversailing roof."""
    block(m, (MID, STEP, BAR, 17), Z1, 17.9, FASCIA)
    m.box((MID+BAR)/2, (S2+STEP)/2, Z1, BAR-MID, STEP-S2, Z3-Z1, STONE, top=False, bottom=False)
    block(m, (MID, S2, BAR, STEP), Z3, 17.9, FASCIA)
    block(m, (BAR, S2, 17.6, 6), Z3, 17.9, FASCIA)
    m.prism([(MID-.7, S2-.6), (18.2, S2-.6), (18.2, 6.6), (BAR+.7, 6.6), (BAR+.7, 17.8), (MID-.7, 17.8)],
            17.9, Z4, FASCIA, cap=ROOF_HI, bottom=True)
    north = m.wall((BAR, 17), (MID, 17))
    for floor, z in enumerate((6.05, 10.2, 14.45)):
        glazing(m, north, 5, z, 2.95, 8+floor, .55)
    front = m.wall((MID, 17), (MID, 10))
    glazing(m, front, 3, 10.75, 2.4, 9, .4, True)
    clerestory = m.wall((MID, 17), (MID, S2))
    glazing(m, clerestory, 16, 14.55, 2.85, 10, .4, True)
    side = m.wall((17.6, S2), (17.6, 6))
    glazing(m, side, 12, 14.75, 2.5, 11, .8)
    south = m.wall((MID, S2), (17.6, S2))
    glazing(m, south, 5, 14.75, 2.5, 12, .8)
    m.box(8.4, -28, Z4, 7.2, 8, 2.8, STONE, top=ROOF, bottom=False)
    parapet(m, Z4+2.8, (4.8, -32, 12, -31.6), (4.8, -24.4, 12, -24), (4.8, -31.6, 5.2, -24.4),
            (11.6, -31.6, 12, -24.4), h=.3, t=.4)


def east_block(m):
    block(m, (BAR, S2, E2, STEP), Z1, Z3, STONE)
    parapet(m, Z3, (BAR, STEP-.5, E2, STEP), (E2-.5, S2+.5, E2, STEP-.5), (17.6, S2, E2, S2+.5))
    east = m.wall((E2, S2), (E2, STEP))
    south = m.wall((MID, S2), (E2, S2))
    for floor, z in enumerate((1.25, 6.35, 10.7)):
        windows(m, east, 10, z, 2.1, 1.3, 13+floor, 1.5)
        windows(m, south, 6, z, 2.1, 1.3, 16+floor, 1.5)


def porch(m):
    """Low garden entrance on the west front."""
    m.box(W-3.1, 1, 0, 5.4, 9.6, 3.9, PLINTH, top=False, bottom=False)
    m.box(W-3.45, 1, 3.9, 6.9, 11.6, .5, FASCIA, top=ROOF)
    face = m.wall((W-5.8, 5.8), (W-5.8, -3.8))
    glazing(m, face, 4, .3, 3.05, 19, 1.1)
    m.light(W-6.4, 1, 1.2, 5.5, "ffd49a")


def plant(m):
    for x, y, w, d, h in ((-9.5, -2, 3.4, 2.4, 1.25), (-9.5, -12, 3.4, 2.4, 1.25),
                          (-6, -27, 4.2, 2.8, 1.45), (22.6, -16, 3.2, 4.6, 1.35)):
        m.box(x, y, Z3, w, d, h, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, Z3+h, .72, .18, FRAME, 10)
    if m.detail:
        for x, y in ((-20, 20), (-20, 2), (-20, -18), (-20, -34)):
            m.box(x, y, Z2, 1.2, 1.2, .55, UNIT, bottom=False)


def build(m):
    # A narrow paved margin. The public streets and gardens belong to the map.
    ground = PLACE["lot"]["ground"]
    m.prism(ground, -.3, .06, pavers("c4b8a6"))
    plinth(m)
    west_wing(m)
    bar(m)
    east_block(m)
    porch(m)
    plant(m)
