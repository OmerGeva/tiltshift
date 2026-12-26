"""HI San Francisco Downtown Hostel, 312 Mason Street, once the Hotel Virginia.

Local metres. X runs along O'Farrell Street, Y runs up Mason Street.
Z = 0 is 22.3 m NAVD88, the ground at the middle of the lot. See source.json
for what is measured and what is estimated.
"""
from art import brick, glass, metal, rectangle, window

# City footprint, turned into the local frame. Also the replacement mask.
SITE = [[-10.45, -19.6], [10.45, -19.6], [10.51, 19.58], [-10.4, 19.58]]
PLACE = dict(name="HI San Francisco Downtown Hostel", at=[-122.4095215, 37.7865114],
             angle=9.2, group="building", order=140,
             view=[-1, -2, 10, 19.4, 47, 42], detail=48, replace=[SITE])

W, E, S, N = -9.15, 9.1, -18.9, 18.0      # brick faces
BASE = -1.9                               # below the lowest sidewalk
FLOORS = [6.0, 9.2, 12.4, 15.6, 18.9]     # hotel floors two to six
CORNICE, ROOF, PARAPET = 22.92, 23.0, 24.1
WELLS = [(0, 8.05, 2.2, 2.5), (0, -3.75, 1.3, 1.5), (0, -9.45, 5.2, .95)]

BRICK = brick("d0b684")
REAR = brick("bda783")
QUOIN = "b99c6b"
TRIM = "e6dabd"
SHADE = "c9bb9b"
FRAME = "efe7d3"
IRON = metal("4b4a45")
GREEN = "28503f"
SHOP = "93463a"
DARK = glass("45525a")
SHADED = "b9b19c"
ROOFING = "cfd2d1"

WEST = [1.6 if i in (0, 2) else .72 if i == 5 else 1.25 for i in range(12)][::-1]
SOUTH = [1.35] * 5


def occupied(face, floor, bay):
    """A fixed scatter of rooms with the lights on, shared by both levels."""
    return (face * 31 + floor * floor * 17 + bay * 23 + floor * bay * 5) % 13 in (2, 7, 11)


def lamp(floor, bay):
    return window(("ffcf96", "ffc184", "ffdcb0")[(floor * 2 + bay) % 3])


def ground(face, t):
    """Sidewalk height at a fraction of the street wall."""
    return .8 - 1.3 * t if face == 0 else -.5 - .75 * t


def opening(m, wall, s, z, w, h, face, floor, bay):
    on = occupied(face, floor, bay)
    pane = lamp(floor, bay) if on else DARK
    if not m.detail:
        wall.panel(s, z, w, h, pane, .06)
        return
    wall.panel(s, z - .05, w + .18, h + .1, FRAME, .035)
    wall.panel(s, z + .04, w - .1, h * .5 - .07, pane, .06)
    wall.panel(s, z + h * .5 + .03, w - .1, h * .5 - .07, pane, .06)
    if not on and (floor + bay * 3 + face) % 4 == 0:
        wall.panel(s, z + h * .62, w - .1, h * .38 - .04, SHADED, .075)
    wall.box(s, z - .2, w + .36, .2, .15, QUOIN, .09)


def hotel_floors(m, wall, face, widths):
    step = wall.length / len(widths)
    for f, level in enumerate(FLOORS):
        top = f == 4
        for i, w in enumerate(widths):
            s = (i + .5) * step
            small = w < 1
            h = 1.0 if small else 1.65 if top else 1.85
            z = level + (.8 if top else .85) + (1.65 - h if top else 1.85 - h)
            if face == 0 and i == 10:          # a pair beside the corner room
                for q, side in enumerate((-.52, .52)):
                    opening(m, wall, s + side, z, .84, h, face, f, i)
            else:
                opening(m, wall, s, z, w, h, face, f, i)
        if top and face < 2 and m.detail:
            for i in range(1, len(widths)):    # framed plaster panels
                wall.panel(i * step, level + .8, .85, 1.65, SHADE, .05)
                wall.panel(i * step, level + .95, .55, 1.35, TRIM, .08)


def ring(m, outer, inner, z, top, tint, cap=None):
    """A closed band with an open middle."""
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    m.cap(outer, top, cap or tint, [inner])


def rect(d):
    return [(W - d, S - d), (E + d, S - d), (E + d, N + d), (W - d, N + d)]


def body(m):
    walls = rect(0)
    for k, (a, b) in enumerate(zip(walls, walls[1:] + walls[:1])):
        m.quad((*a, BASE), (*b, BASE), (*b, CORNICE - .3), (*a, CORNICE - .3),
               BRICK if k in (0, 3) else REAR)
    # Measured cornice edge. It runs round all four sides.
    edge = [(-10.5, -20.15), (10.4, -20.15), (10.4, 19.2), (-10.5, 19.2)]
    m.prism(edge, CORNICE - .42, CORNICE, TRIM, cap=False, bottom=True)
    m.cap(edge, CORNICE, SHADE, [rect(.1)])
    ring(m, rect(.1), rect(-.55), CORNICE, PARAPET, TRIM)
    wells = [rectangle(*w) for w in WELLS]
    m.cap(rect(-.55), ROOF, ROOFING, wells)
    for (x, y, w, d), hole in zip(WELLS, wells):
        m.sides(hole[::-1], 5.2, hole[::-1], ROOF, "a89d88")
        m.cap(hole, 5.2, "8b877e")
        curb = rectangle(x, y, w + .5, d + .5)
        ring(m, curb, hole, ROOF, ROOF + .95, "bfc2c1")


def street_trim(m, wall, face):
    mid, long = wall.length / 2, wall.length
    wall.box(mid, 18.95, long + .3, .3, .42, TRIM, .12)       # belt below floor six
    wall.box(mid, 21.55, long + .24, .24, .36, TRIM, .1)      # architrave
    n = round(long / 1.02)
    for i in range(n if m.detail else 0):                     # modillions
        wall.box((i + .5) * long / n, 22.1, .34, .85, .4, TRIM, .5)
    if m.detail:
        n = round(long / .5)
        for i in range(n):
            wall.panel((i + .5) * long / n, 21.93, .26, .17, SHADE, .06)


def quoins(m):
    for x, y in ((W + .32, S + .32), (E - .32, S + .32), (W + .32, N - .32)):
        for i in range(23):
            m.box(x, y, 6.15 + i * .555, .78, .78, .28, QUOIN)


def shops(m, wall, face, bays, lobby=()):
    """Glazed street storey between brick piers, under a blank sign band."""
    mid, long = wall.length / 2, wall.length
    step = long / bays
    wall.box(mid, 5.35, long + .5, .5, .36, TRIM, .2)
    wall.box(mid, 4.05, long + .24, .24, 1.3, GREEN, .1)
    for i in range(bays):
        s = (i + .5) * step
        z = ground(face, (i + .5) / bays)
        door = i in lobby
        low = z + (.05 if door else .65)
        lit = door or (face + i) % 3 == 1
        width = step - .75
        if not door:
            wall.panel(s, z - .4, width, 1.05, SHOP, .05)
        wall.panel(s, low, width, 4.05 - low, DARK, .05)
        if lit:                                # one lit pane, never the full band
            wall.panel(s - width * .17, low + .12, width * .5, 2.0, window("ffc78a"), .08)
        if m.detail:
            for q in (-.5, -.17, .17, .5):
                wall.box(s + q * (width - .1), low, .09, .1, 4.05 - low, IRON, .08)
            wall.box(s, low + 2.25, width, .1, .09, IRON, .08)
    for i in range(bays + 1):
        s = min(max(i * step, .3), long - .3)
        z = ground(face, i / bays)
        wall.box(s, z - .5, .68, .28, 4.55 - z, SHOP, .1)


def awning(m, wall, a, b):
    """Sloping canvas with closed ends."""
    p, q = wall.pt(a, 3.95, .24), wall.pt(b, 3.95, .24)
    r, t = wall.pt(b, 3.05, 1.35), wall.pt(a, 3.05, 1.35)
    m.quad(t, r, q, p, GREEN)
    m.quad(wall.pt(a, 2.8, 1.35), wall.pt(b, 2.8, 1.35), r, t, GREEN)
    m.quad(p, q, r, t, "1d3b2f")
    m.tri(p, wall.pt(a, 3.05, .24), t, GREEN)
    m.tri(q, r, wall.pt(b, 3.05, .24), GREEN)


def fire_escape(m, wall, s, wide=3.0):
    for k, level in enumerate(FLOORS):
        wall.box(s, level - .08, wide, 1.15, .12, IRON, .62)
        if m.detail:
            for z in (.5, 1.0):
                wall.box(s, level + z, wide, .05, .05, IRON, 1.17)
                for side in (-1, 1):
                    wall.box(s + side * wide / 2, level + z, .05, 1.1, .05, IRON, .62)
            for i in range(9):
                wall.box(s - wide / 2 + i * wide / 8, level, .035, .035, 1.0, IRON, 1.17)
        else:
            wall.panel(s, level + .9, wide, .12, IRON, 1.17)
        if k:
            low, d = FLOORS[k - 1], 1 if k % 2 else -1
            for out in ((.72, 1.05) if m.detail else (.9,)):
                m.beam(wall.pt(s - d * 1.1, low, out), wall.pt(s + d * 1.0, level, out),
                       .05, IRON, 4)
    # Estimated ladder from the top landing past the cornice to the roof.
    if m.detail:
        for side in (-.22, .22):
            m.beam(wall.pt(s + side, FLOORS[-1], 1.45), wall.pt(s + side, PARAPET + .5, 1.45),
                   .035, IRON, 4)


def signs(m):
    # Blade sign and canopies. Every face stays blank.
    for x, w, z, h in ((-10.45, 1.9, 6.6, 11.55), (-11.05, 3.6, 18.15, 1.2)):
        m.box(x, -.5, z, w, .42, h, metal("30353a"))
        if m.detail:
            for y in (-.735, -.265):
                m.box(x, y, z + .14, w - .28, .05, h - .28, "434a50")
    for y, long, out, top in ((-.4, 7.0, 3.45, 4.55), (15.3, 3.4, 3.9, 3.9)):
        m.box(W - out / 2, y, top - .5, out, long, .5, TRIM, top="d9d7cf")
        if m.detail:
            m.box(W - out / 2, y, top - .42, out + .08, long + .08, .1, IRON)
            for dy in (-long * .3, long * .3):
                m.beam((W, y + dy, top + 1.35), (W - out + .4, y + dy, top), .035, IRON, 4)


def rooftop(m):
    m.box(0, .3, ROOF, 3.8, 3.0, 4.6, "d8d2c4", top="dfe0dd")       # lift house
    a, b = (-1.4, 1.8), (1.1, 2.75)                                 # stair with a sloping roof
    tall, low = 25.95, 25.0
    m.quad((a[0], b[1], ROOF), (a[0], a[1], ROOF), (a[0], a[1], tall), (a[0], b[1], tall), SHADE)
    m.quad((b[0], a[1], ROOF), (b[0], b[1], ROOF), (b[0], b[1], low), (b[0], a[1], low), SHADE)
    m.quad((b[0], b[1], ROOF), (a[0], b[1], ROOF), (a[0], b[1], tall), (b[0], b[1], low), SHADE)
    m.quad((a[0], a[1], tall), (b[0], a[1], low), (b[0], b[1], low), (a[0], b[1], tall), "b9bcbb")
    # Brick flues on the east parapet, with ducts out over the cornice.
    for y, top, x in ((-3.3, 25.2, 8.6), (5.2, 25.6, 8.7), (11.0, 25.1, 8.3)):
        m.box(x, y, ROOF, 1.9, 1.15, top - ROOF, REAR, top="8d8478")
        m.box(10.1, y, 24.15, 1.7, .8, .75, metal("a9aaa6"))
        if m.detail:
            m.box(x, y, top, .7, .5, .22, "8c5c49")
    m.box(8.2, 13.6, ROOF, .95, 1.1, 1.8, "c8c6be")
    m.box(8.35, -6.0, ROOF, .7, .5, 1.45, "c8c6be")
    m.column(0, 15.7, ROOF, .5, 1.5, metal("b8bbba"), 10 if m.detail else 6)
    if m.detail:
        m.box(.6, -1.23, ROOF, .85, .08, 2.0, "77695b")
        for x, y in ((-8.0, -8.7), (-2, -13.7), (4.5, -14.5), (-5.2, 3.6), (5.2, 9.5), (-4.6, 13.2)):
            m.column(x, y, ROOF, .13, .8, metal("8d9090"), 6)


def build(m):
    body(m)
    west, south = m.wall((W, N), (W, S)), m.wall((W, S), (E, S))
    east, north = m.wall((E, S), (E, N)), m.wall((E, N), (W, N))
    for face, wall, widths in ((0, west, WEST), (1, south, SOUTH),
                               (2, east, [1.1] * 9), (3, north, [1.1] * 4)):
        hotel_floors(m, wall, face, widths)
    for face, wall in ((0, west), (1, south)):
        street_trim(m, wall, face)
    if m.detail:
        quoins(m)
    shops(m, west, 0, 9, (4,))
    shops(m, south, 1, 4)
    step = west.length / 9
    for i in (6, 7, 8):
        awning(m, west, i * step + .4, (i + 1) * step - .4)
    step = south.length / 4
    for i in range(4):
        awning(m, south, i * step + .4, (i + 1) * step - .4)
    fire_escape(m, west, 25.6)
    fire_escape(m, east, 11.3)
    signs(m)
    rooftop(m)
    if m.detail:
        m.light(-11, -.4, 3.4, 6, "ffca8c")
