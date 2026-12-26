"""Comcast Technology Center, 1800 Arch Street. A braced office slab, a slimmer
hotel slab above it and a stepped west shaft that ends in a glazed lantern.
+X runs along Arch Street toward 18th Street. +Y is the Arch Street side."""
from art import ceramic, clear_glass, curtain, glass, glow, metal

PLACE = dict(name="Comcast Technology Center", at=[-75.17036009, 39.95499579], angle=-9.3,
             group="tower", view=[-2, 0, 160, 16.6, 62, 128], anchor=[-32, 0, 342], detail=34,
             replace=[[(-54.7, -23.9), (54.7, -23.9), (54.7, 23.9), (-54.7, 23.9)]],
             lot=dict(ground=[-55.7, -24.9, 55.7, 24.9], surface="plaza"))

PODIUM, SOFFIT, ROOF, HOTEL = 21.3, 25, 193.5, 270
SHAFT, CORE, TOP = 280, 305.1, 341.7
WEST, EAST = -21.5, 32.5            # Ends of both slabs
WIDE, SLIM = 23.2, 16               # Half depth of the office and hotel slabs
BAY = 7.8                           # Centre line of the two east piers
MODULE = 13
LEVELS = [SOFFIT+MODULE*i for i in range(13)]
HOTEL_LEVELS = [203+MODULE*i for i in range(5)]

OFFICE = curtain("587d92")
ROOMS = curtain("66889a")
SIDE = curtain("4c7789")
CROWN = glass("7ba3b6")
STEEL = "d2d6d6"
FIN = "9fb2be"
PALE = "a9b0b2"
DARK = "626a70"
BLADE = ceramic("b8c5c2")
LANTERN = glow("c3cfc6")
JOINT = "87918f"
LOUVRE = metal("7d868b")
SHADE = "454d53"
LOBBY = curtain("4b6675")
WHITE = "d9dad5"
SEDUM = "7f8a4e"


def strip(m, wall, s, z, w, h, tint, depth=.4):
    """A projecting band up close, a flat one at a distance."""
    if m.detail:
        wall.box(s, z, w, depth, h, tint, depth/2)
    else:
        wall.panel(s, z, w, h, tint, .3)


def brace(m, wall, a, b, r=.52):
    """A flat steel diagonal between two (distance, height) points."""
    (s, z), (t, y) = a, b
    out = .46 if m.detail else .4
    ring = [wall.pt(s, z-r*1.4, out), wall.pt(t, y-r*1.4, out),
            wall.pt(t, y+r*1.4, out), wall.pt(s, z+r*1.4, out)]
    m.quad(*(ring if t > s else ring[::-1]), STEEL)


def podium(m):
    m.box(-2, 0, 5.2, 105.4, 43.6, PODIUM-5.2, SHADE, top=WHITE)
    m.box(-1, 0, 0, 101, 42, 5.2, LOBBY, top=False, bottom=False)
    # The winter garden opens toward 18th Street behind a deep steel portal.
    for y in (-21.4, 21.4):
        m.box(52.7, y, 0, 4, .8, PODIUM-1.2, LOUVRE, top=False)
    m.box(52.7, 0, PODIUM-1.2, 4, 43.6, 1.2, LOUVRE, top=WHITE)
    m.quad((50.8, -21, 0), (50.8, 21, 0), (50.8, 21, 20.1), (50.8, -21, 20.1), LOBBY)
    m.box(52.7, 0, 4.1, 3.9, 15, .45, STEEL)
    m.box(-54.2, 0, 4.4, .9, 38, .7, LOUVRE)
    for y in (-7, 7):
        m.box(53.4, y, 0, .5, .5, 4.1, STEEL, top=False, bottom=False)
    # Corrugated metal bands. A few long slits break them.
    count = 9 if m.detail else 4
    step = (PODIUM-6)/count
    for wall in (m.wall((-54.7, -21.8), (50.7, -21.8)), m.wall((50.7, 21.8), (-54.7, 21.8)),
                 m.wall((-54.7, 21.8), (-54.7, -21.8))):
        for i in range(count):
            wall.panel(wall.length/2, 5.5+step*i, wall.length, step*.66, LOUVRE, .16)
        if m.detail and wall.length > 60:
            for i, s in enumerate((9, 27, 58, 77, 94)):
                wall.panel(s, 5.5+step*(2+i*3 % 6)-.42, 9, .36, ROOMS, .2)
            wall.row(26, .3, 4.5, .16, SHADE, 0, -.6)
    # Exposed columns carry the slab past the podium.
    for x in ([-20.7+8.75*i for i in range(7)] if m.detail else [-20.7, -3.2, 14.3, 31.8]):
        for y in (-22.6, 22.6):
            m.box(x, y, 0, 1.05, 1.05, SOFFIT, PALE, top=False, bottom=False)
    m.box(5.5, 0, PODIUM, 52, 40, SOFFIT-PODIUM, SHADE, top=False, bottom=False)


def slab(m, half, z, levels, top, paint):
    """Glass faces, a clear crown and one steel line at every third floor."""
    crown = levels[-1]
    x, w = (WEST+EAST)/2, EAST-WEST
    m.box(x, 0, z, w, half*2, crown-z, paint, top=False)
    m.box(x, 0, crown, w, half*2, top-crown, CROWN, top=WHITE, bottom=False)
    long = [m.wall((WEST, -half), (EAST, -half)), m.wall((EAST, half), (WEST, half))]
    for wall in long:
        for y in levels:
            strip(m, wall, w/2, y-.35, w, .7, STEEL)
        if m.detail:
            wall.row(18, z, crown-z, .3, FIN, 0, .16)
            wall.row(9, crown+.4, top-crown-.4, .12, FIN, 0, .08)
            wall.panel(w/2, (crown+top)/2, w, .16, FIN, .09)
    return long


def tower(m):
    office = slab(m, WIDE, SOFFIT, LEVELS, ROOF, OFFICE)
    hotel = slab(m, SLIM, ROOF, HOTEL_LEVELS, HOTEL, ROOMS)
    # Dark mechanical floors, one set low in the offices and one below the hotel.
    for wall, s, z, w, h in ((office[0], 29, 142.8, 34, 3), (office[1], 25, 129.8, 34, 3),
                             (hotel[0], 27, 196, 46, 5), (hotel[1], 27, 196, 46, 5)):
        wall.panel(s, z, w, h, DARK, .14)

    east = m.wall((EAST, -WIDE), (EAST, WIDE))
    west = [m.wall((WEST, WIDE), (WEST, 14.5)), m.wall((WEST, -14.5), (WEST, -WIDE))]
    for i, z in enumerate(LEVELS):
        for s in ((WIDE-BAY)/2, WIDE*2-(WIDE-BAY)/2):
            strip(m, east, s, z-.4, WIDE-BAY, .8, STEEL)
        for wall in west:
            strip(m, wall, wall.length/2, z-.4, wall.length, .8, STEEL)
        if i < 12:
            brace(m, east, (0, z), (WIDE-BAY, z+MODULE))
            brace(m, east, (WIDE*2, z), (WIDE+BAY, z+MODULE))
            brace(m, west[0], (0, z), (8.7, z+MODULE))
            brace(m, west[1], (8.7, z), (0, z+MODULE))
    for z in LEVELS+HOTEL_LEVELS:
        strip(m, east, WIDE, z-.35, BAY*2, .7, FIN, .25)
    for y in (-BAY, BAY):
        m.box(EAST+.45, y, PODIUM, .9, 1.1, HOTEL+1.4-PODIUM, STEEL)
    if m.detail:
        east.row(5, SOFFIT, HOTEL-SOFFIT, .14, FIN, WIDE-BAY, .08)


def shaft(m):
    """Lift shaft, dark louvred vents and the lantern, one inside the other."""
    m.box(-27.5, 0, PODIUM, 12, 29, SHAFT-PODIUM, SIDE, top="7d8588", bottom=False)
    m.box(-29.8, 0, PODIUM, 11.4, 18, 250-PODIUM, PALE, top=False, bottom=False)
    m.box(-29.8, 0, 250, 11.4, 18, CORE-250, DARK, top="70787b", bottom=False)
    m.box(-32.3, 0, PODIUM, 9.4, 5.8, CORE-PODIUM, BLADE, top=False, bottom=False)
    m.box(-32.3, 0, CORE, 9.4, 5.8, TOP-1.6-CORE, LANTERN, top=JOINT, bottom=False)
    # An open glass parapet crowns the lantern.
    for wall in m.walls([(-37, -2.9), (-27.6, -2.9), (-27.6, 2.9), (-37, 2.9)]):
        wall.panel(wall.length/2, TOP-.3, wall.length, .3, STEEL, 0)
        wall.panel(wall.length/2, TOP-1.6, wall.length, 1.3, clear_glass("b9d4d8"), 0)
        for s in (.15, wall.length-.15):
            wall.panel(s, TOP-1.6, .3, 1.3, STEEL, .02)
    if not m.detail:
        return
    front = m.wall((-37, 2.9), (-37, -2.9))
    for i in range(24):
        z = SOFFIT+MODULE*i
        front.panel(2.9, z, 5.8, .26, JOINT, .16)
        if z < CORE-3:
            front.panel(2.9, z+3, 2.1, 5.2, CROWN, .16)
    for wall in (m.wall((-37, -2.9), (-27.6, -2.9)), m.wall((-27.6, 2.9), (-37, 2.9))):
        for i in range(8):
            wall.panel(4.7, CORE+4.4*(i+1)-.6, 9.4, .24, JOINT, .16)
        wall.panel(4.7, CORE, .24, TOP-1.6-CORE, JOINT, .2)
    for y in (-14.5, 14.5):
        side = m.wall((-33.5, y), (-21.5, y)) if y < 0 else m.wall((-21.5, y), (-33.5, y))
        for i in range(20):
            side.panel(6, SOFFIT+MODULE*i, 12, .24, FIN, .14)
        side.row(3, PODIUM, SHAFT-PODIUM, .16, FIN, 0, .18)
    for a, b in ((9, 2.9), (-2.9, -9)):
        face = m.wall((-35.5, a), (-35.5, b))
        face.row(2, PODIUM, CORE-PODIUM, .16, JOINT, 0, .14)
        for i in range(21):
            face.panel(face.length/2, SOFFIT+MODULE*i, face.length, .2, JOINT, .18)


def roofs(m):
    # South terrace planting and glazed rooflight, dark north terrace.
    z = ROOF
    m.box(-10, -19.6, z, 17, 4.6, .3, SEDUM, bottom=False)
    m.box(20, -19.6, z, 17, 4.6, .3, SEDUM, bottom=False)
    m.box(5.5, -19.6, z, 10, 4.4, 1.1, CROWN, bottom=False)
    m.box(5.5, 19.6, z, 48, 4.6, .3, "5c6266", bottom=False)
    # Hotel roof, with its sedum square and equipment against the shaft.
    z = HOTEL
    m.box(14, 1, z, 13, 10, .3, SEDUM, bottom=False)
    m.box(-15.5, 0, z, 9, 19, 4.2, PALE, bottom=False)
    m.box(-7, -5, z, 5, 7, 2.6, DARK, bottom=False)
    m.box(-28, 11.7, SHAFT, 5, 2.6, 1.5, DARK, bottom=False)
    m.box(-28, -11.7, SHAFT, 5, 2.6, 1.5, DARK, bottom=False)
    # Window washing arms on the vent block.
    for y in (-6, 6):
        m.box(-31, y, CORE, 1.6, 1.6, 1.4, JOINT, bottom=False)
        m.box(-33.5, y, CORE+1.4, 6, .45, .45, JOINT)
    if not m.detail:
        return
    for half, top in ((WIDE, ROOF), (SLIM, HOTEL)):
        for wall in m.walls([(WEST, -half), (EAST, -half), (EAST, half), (WEST, half)]):
            wall.box(wall.length/2, top, wall.length, .3, .7, FIN, -.15)
    m.edge([(-5, -12.6), (26, -12.6), (29.4, -9), (29.4, 9), (26, 12.6), (-5, 12.6)], HOTEL+.25, .22, PALE, 4)
    # Low units on the podium roof at each end.
    for x, y, w, d in ((41, 10, 8, 6), (43, -9, 5, 10), (-46, 9, 7, 8), (-44, -11, 5, 5)):
        m.box(x, y, PODIUM, w, d, 1.6, PALE, bottom=False)


def build(m):
    m.box(0, 0, 0, 109.4, 47.8, .06, "c3c1ba", bottom=False)
    podium(m)
    tower(m)
    shaft(m)
    roofs(m)
