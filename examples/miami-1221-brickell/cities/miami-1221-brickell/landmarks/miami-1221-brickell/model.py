"""1221 Brickell, a mirror-symmetric tower of dark glass in Miami.

The axis of symmetry runs from the street corner in the northwest to the
garage in the southeast. A flat elevator shaft with blue lines fills the
corner. Pleated wings follow both streets and step back twice near the top.
+X runs along the south side of the block, 13.4 degrees south of east.
"""
from math import hypot, pi
from art import edges, glass, lit, metal, pavers, warm, window

K = -35.35  # The axis is the line x + y = K.
FLOOR = 3.75
LOBBY = 7.4
TIERS = ((LOBBY, 82.4, 0), (82.4, 93.65, 1.5), (93.65, 104.9, 3))
SHAFT_TOP, SCREEN_TOP = 110.9, 112.4
DECK, FRAME, PODIUM = 21.85, 25.6, 25.6
SOUTH, NORTH, WEST, EAST = -30.9, 23.5, -41, 31.9
ARM_END, ARM_NORTH = 90.9, -14.4

GROUND = [(-67.5, -32), (92, -32), (92, -13.3), (33, -13.3), (33, 24.6), (-50, 24.6), (-67.5, 12)]

PLACE = dict(name="1221 Brickell", at=[-80.1911, 25.7613], angle=-13.4,
             group="building", view=[-27, -3, 48, 17.95, 60, 122],
             anchor=[-34, 0, 112], detail=110,
             replace=[[(-58.6, -26.3), (-41, -30.9), (90.9, -30.9), (90.9, -14.4), (31.9, -14.4),
                       (31.9, 23.5), (-36.5, 23.3), (-58.6, 1.2)]],
             lot=dict(ground=GROUND, surface="plaza"))

GLASS = glass("263746")
MULLION = "3a4c5a"
SHAFT = glass("17212b")
LINE = "e4e4dd"
ROOF = "c9c5ba"
SCREEN = "a9a69e"
CREAM = "ddd6c6"
CREAM_DARK = "bdb5a5"
CONCRETE = "a6a49e"
VOID = "34383b"
STEEL = metal("8f979b")
NEON = lit("4c72ff")
ROOMS = (warm("3f4c55"), window("46525a"), warm("384650"))
PALMS = [(-65.5, -27, 10), (-65.5, -21.5, 11), (-65.5, -16, 11), (-65.5, -10.5, 10.5), (-65.5, -5, 11.5), (-65.5, .5, 10.5),
         (-61.8, -24.5, 11.5), (-61.8, -18.5, 11), (-61.8, -12.8, 11), (-61.8, -7.5, 12), (-61.8, -1.8, 10.5), (-61.8, 5, 9.5),
         (-54.5, 11, 8), (-53, 15.5, 7), (-46, 18.5, 7.5), (-45.5, 22.5, 7.5), (-41.5, 20, 7.5)]


def mirror(p): return (K-p[1], K-p[0])


def outline(step):
    """The tower at one tier, counterclockwise from the southeast axis."""
    n = 23.3-step
    half = [(-22, -11.85), (-18.1, -7.95), (-18.1, -2.3), (-16.9, -2.3), (-13.7, .9), (-13.7, 5.5),
            (-12.3, 5.5), (-9.1, 8.7), (-9.1, n-1.4), (-10.5, n),
            (-17.5, n), (-19.15, n-1.65), (-20.8, n), (-26.8, n), (-28.35, n-1.55), (-29.9, n),
            (-36.5, n), (-37.95, n-1.45), (-37.95, 17.65), (-38.9, 16.7)]
    return [(-23.5, -11.85)] + half + [mirror(p) for p in reversed(half)]


def is_shaft(a, b): return abs(hypot(b[0]-a[0], b[1]-a[1])-18.6) < .3
def behind_podium(a, b):
    """Edges that meet the garage or its podium in the lower storeys."""
    back = min(a[0]-a[1], b[0]-b[1]) > -18.5 and max(a[0], b[0]) > -40.5
    return back or min(a[0], b[0]) > -9.2


def tower(m):
    floors = [LOBBY+i*FLOOR for i in range(27)]
    for t, (z0, z1, step) in enumerate(TIERS):
        ring = outline(step)
        m.prism(ring, z0, z1, GLASS, cap=ROOF)
        for e, (a, b) in enumerate(edges(ring)):
            if is_shaft(a, b):
                continue
            wall, low = m.wall(a, b), behind_podium(a, b)
            for f, z in enumerate(floors):
                if z < z0-.01 or z > z1+.01 or low and z < 26:
                    continue
                crown = abs(z-z1) < .01
                if z > z0+.01 or t == 0:
                    if m.detail or crown or f % 2 == 0:
                        wall.panel(wall.length/2, z-.17 if not crown else z-.3, wall.length+.18,
                                   .34 if not crown else .62, LINE, .24)
                # A few occupied offices, at the same places in both levels of detail.
                if crown or wall.length < 4:
                    continue
                key = ((e*73856093) ^ (f*19349663) ^ ((e+f)*83492791)) // 64 % 1009
                if key % 101 < 22:
                    cells = max(2, int(wall.length/2.1))
                    n = min(cells, 1+key % 3)
                    at = (key*5+f) % (cells-n+1)
                    w = wall.length/cells
                    wall.panel((at+n/2)*w, z+.75, n*w-.22, 2.3, ROOMS[key % 3], .17)
            if m.detail and wall.length > 4:
                n = round(wall.length/1.75)
                base = max(z0, PODIUM) if low else z0
                for i in range(1, n):
                    wall.panel(wall.length*i/n, base, .09, z1-base, MULLION, .1)


def base(m):
    """A double-height lobby of pale piers under both wings."""
    ring = outline(0)
    m.prism(ring, 0, LOBBY, glass("33434d"), cap=False)
    for e, (a, b) in enumerate(edges(ring)):
        if is_shaft(a, b) or behind_podium(a, b):
            continue
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 5.5, wall.length+.18, 1.75, CREAM, .26)
        if wall.length > 4:
            wall.panel(wall.length/2, .5, wall.length*.44, 3.9, warm("6d6a5c"), .16)
            for s in (.5, wall.length-.5):
                wall.panel(s, 0, 1, 5.5, CREAM, .26)
    for x, y in ((-60, -12), (-30, 24.4)):
        m.light(x, y, 3, 11, "ffd39a")


def shaft(m):
    a, b = (-38.9, 16.7), (-52.05, 3.55)
    back = [(-47.6, -.9), (-34.45, 12.25)]
    face = m.wall(a, b)
    s = face.length/2
    # Its roof falls slightly toward the plant room.
    m.prism([a, b, *back], 104.9, SHAFT_TOP, SHAFT, cap=ROOF)
    m.quad(face.pt(0, 0, .25), face.pt(face.length, 0, .25),
           face.pt(face.length, 104.9, .25), face.pt(0, 104.9, .25), SHAFT)
    for u in (.55, face.length-.55):
        face.panel(u, 0, 1.1, 104.6, "11171d", .5)
    face.box(s, 0, 16.2, 1.2, 2.4, CREAM_DARK, .55)
    for i in range(10):
        face.panel(s+(i-4.5)*1.62, 3.2, .24 if m.detail else .34, 98.3, NEON, .65)
    face.panel(s, 104, 12, 4.6, "10161b", .45)
    face.panel(s, SHAFT_TOP-.35, face.length, .35, "59626a", .3)
    if m.detail:
        for i in range(5):
            face.panel(s, 104.5+i*.78, 11.4, .16, "3b454d", .62)
        for i in range(1, 26):
            face.panel(s, 3.2+i*3.75, 16.1, .08, "2c3843", .4)


def crown(m):
    """An open screen around the rooftop plant."""
    ring = [(-22, 5.4), (-22.3, 11.9), (-34.6, 11.9), (-47, -.6), (-47, -13), (-40.75, -13.35)]
    for wall in m.walls(ring):
        wall.box(wall.length/2, 104.9, wall.length+.3, .45, SCREEN_TOP-104.9, SCREEN, -.2)
        if m.detail:
            for i in range(1, round(wall.length/3)):
                wall.panel(wall.length*i/round(wall.length/3), 105.1, .1, 7, "8b8981", .06)
    m.box(-36.4, -1.8, 104.9, 7.2, 7.2, 7, "b9b8b2", pi/4, bottom=False)
    m.box(-27.5, 8.4, 104.9, 5.4, 4.8, 5.9, "aaa9a3", bottom=False)
    m.box(-43.7, -8, 104.9, 3.8, 6.4, 3, STEEL, bottom=False)
    if m.detail:
        for x, y in ((-38.1, -1.8), (-34.7, -1.8)):
            m.column(x, y, 111.9, 1.25, .35, "5e6669", 10)
        m.box(-29.5, 2.6, 104.9, 3.2, 2.2, 2.6, STEEL, pi/4, bottom=False)
        for i in range(4):
            m.box(-43.7, -10.2+i*1.5, 107.9, 2.9, .7, .25, "5e6669", bottom=False)


def garage(m):
    ring = [(WEST, SOUTH), (ARM_END, SOUTH), (ARM_END, ARM_NORTH), (EAST, ARM_NORTH), (EAST, NORTH),
            (-9.05, NORTH), (-9.05, 5), (-14, 0), (-19, -9), (-24, -14), (-34, -19), (WEST, -23.5)]
    hole = [(-1.1, -12.8), (-1.1, 5), (7.8, 5), (7.8, -12.8)]
    inner = [(WEST+.6, SOUTH+.6), (ARM_END-.6, SOUTH+.6), (ARM_END-.6, ARM_NORTH-.6),
             (EAST-.6, ARM_NORTH-.6), (EAST-.6, NORTH-.6), (-9.05, NORTH-.6)] + ring[6:11] + [(WEST+.6, -23.5)]
    m.sides(inner, 0, inner, DECK-.3, VOID)
    m.cap(ring, DECK, CONCRETE, holes=[hole])
    # The ramp drops from the roof to the level below.
    m.quad((-1.1, -12.8, 19.6), (7.8, -12.8, 19.6), (7.8, 5, 20.6), (-1.1, 5, 20.6), "77777a")
    for a, b in edges(hole):
        m.quad((*a, 19.4), (*b, 19.4), (*b, DECK), (*a, DECK), CREAM_DARK)
    walls = [m.wall(a, b) for a, b in edges(ring[:6])][:5]
    for w, wall in enumerate(walls):
        n = max(2, round(wall.length/9))
        for f in range(7):
            z = 3.4+f*3.075
            wall.panel(wall.length/2, z-.35, wall.length, 1.4, CREAM, 0)
            if m.detail:
                a, b = wall.pt(0, z+1.05, 0), wall.pt(wall.length, z+1.05, 0)
                c, d = wall.pt(wall.length, z+1.05, -.5), wall.pt(0, z+1.05, -.5)
                m.quad(a, b, c, d, CREAM_DARK)
                # Dim, scattered lamps inside the parking levels.
                for i in range(n):
                    if f < 6 and (i*5+f*7+w*3) % 4 == 0:
                        wall.panel(wall.length*(i+.5)/n, z+2.0, 1.5, .16, warm("8d8878"), -.52)
        for i in range(n+1):
            wall.panel(min(max(wall.length*i/n, .4), wall.length-.4), 0, .8, FRAME-.7, CREAM, .2)
    # Pale stair tower at the Brickell end.
    end = m.wall((WEST, -23.5), (WEST, SOUTH))
    end.panel(end.length/2, 0, end.length, FRAME, CREAM, .22)
    m.box(WEST+2.2, -27.3, DECK, 4.4, 7.1, FRAME-DECK, CREAM, top=ROOF, bottom=False)
    # The open frame above the roof parking.
    x0, x1 = -8.6, EAST-.3
    def bar(a, b, c, d):
        m.box((a+c)/2, (b+d)/2, FRAME-.7, max(c-a, .55), max(d-b, .55), .7, CREAM)
    for y in (NORTH-.3, 5.6, -13, -18.9):
        bar(x0, y, x1, y)
    bar(WEST+4.4, SOUTH+.3, ARM_END, SOUTH+.3)
    for x in (-.9, 8.1, 17.4, 26.9, x1):
        bar(x, SOUTH+.6, x, NORTH-.6)
    bar(x1, ARM_NORTH-.3, ARM_END, ARM_NORTH-.3)
    bar(x1, -20.8, ARM_END, -20.8)
    for x in (42.2, 52.2, 62, 72, 82.2, ARM_END-.3):
        bar(x, SOUTH+.6, x, ARM_NORTH-.6)
    if m.detail:
        posts = [(x, y) for x in (-.9, 8.1, 17.4, 26.9) for y in (5.6, -13, -18.9)]
        posts += [(x, -20.8) for x in (42.2, 52.2, 62, 72, 82.2)]
        for x, y in posts:
            m.box(x, y, DECK, .5, .5, FRAME-.7-DECK, CREAM, top=False, bottom=False)
        tints = ("e8e9e7", "3b444c", "8e979c", "6d2f2d", "2f4a63", "d2d3cf")
        for i, (x, y) in enumerate([(11, 19), (14, 19), (22, 15), (22, 9.6), (29.3, 12), (29.3, 2), (20, -4), (20, -9.5), (11, -8), (29.3, -8),
                                    (3, -25), (12, -25), (22, -26), (37, -26), (46, -26), (49, -26), (57, -26), (66, -26), (78, -26), (87, -17.6), (-15, -25)]):
            across = x in (22, 29.3, 20)
            w, d = (4.5, 1.8) if across else (1.8, 4.5)
            m.box(x, y, DECK+.25, w, d, .75, tints[i % 6], bottom=False)
            m.box(x, y, DECK+1, w*.82 if not across else 2.3, d*.82 if across else 2.3, .5, "2b343b", bottom=False)
    # Mechanical podium against the tower, and the elevator lobby to the deck.
    m.prism([(-8.8, -12.8), (-8.8, 9), (-14, 9), (-40, -17), (-40, -26.55), (-22.55, -26.55)],
            DECK, PODIUM, CREAM, cap=ROOF)
    m.box(-4.6, 8.3, DECK, 6.8, 6, 29.5-DECK, CREAM, top=ROOF, bottom=False)
    for x, y in ((12, -5), (22, 14), (57, -23), (-14, -28)):
        m.light(x, y, DECK+2.5, 9, "ffd7a3")


def plaza(m):
    stone, dark = pavers("cdc7ba"), pavers("8f8b84")
    m.cap(GROUND, .04, stone)
    if m.detail:
        # Alternating bands run out from the lobby toward the avenue.
        for i in range(15):
            y = -29+i*2.8
            if y < 11:
                m.quad((-67.2, y, .08), (-58.8, y, .08), (-58.8, y+1.1, .08), (-67.2, y+1.1, .08), dark)
    bed = [(-55.8, 8), (-44, 19.8), (-44, 23.6), (-50, 23.6), (-57, 16.5)]
    m.prism(bed, .04, .75, CREAM_DARK, cap="6f8a56")
    for x, y, h in PALMS:
        m.tree(x, y, .1, h, "palm")
        if m.detail:
            m.box(x, y, .04, 1.5, 1.5, .3, "6f8a56", bottom=False)


def build(m):
    plaza(m)
    base(m)
    tower(m)
    shaft(m)
    crown(m)
    garage(m)
