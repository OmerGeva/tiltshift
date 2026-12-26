"""Princess of Wales Theatre, 300 King Street West, Toronto. King Street is on the negative Y side."""
from art import glass, metal, lit, pavers, standing_seam, warm

PLACE = dict(
    name="Princess of Wales Theatre",
    at=[-79.38924892, 43.64704999],
    angle=16.6,
    group="attraction",
    view=[0, -3, 14, 18.45, 57, -30],
    detail=62,
    replace=[[[-24.15, -28.1], [24.15, -28.1], [24.15, 8.05], [21.7, 8.05],
              [21.7, 28.15], [-21.7, 28.15], [-21.7, 8.05], [-24.15, 8.05]]],
    lot=dict(ground=[-24.4, -29, 24.3, 29], surface="plaza"),
)

STONE = "cdb898"
SMOOTH = "d6c4a6"
BAND = "a58a78"
GRANITE = "6d4a43"
PANEL = "b9ab97"
JOINT = "a39581"
ROOF = "bdb6a9"
SEAM = standing_seam("a39a90")
STEEL = metal("4a5657")
PALE = metal("b9bfbe")
UNIT = "c9cac5"
PANE = glass("486475")
PANE2 = glass("5b7a8a")
SHADE = glass("2b3840")
LAMP = warm("93a3a4")

# The same lobby rooms stay lit at both detail levels. (half, storey, column)
LOBBY = {(-1, 0, 1), (-1, 0, 2), (-1, 1, 4), (-1, 0, 6), (-1, 1, 7),
         (1, 0, 0), (1, 1, 2), (1, 0, 4), (1, 0, 5), (1, 1, 6)}


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=bottom)


def face(m, x0, x1, y, z0, z1, tint):
    """One south-facing sheet."""
    m.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), tint)


def parapet(m, x0, x1, y0, y1, z, h=.5, t=.35, tint=SMOOTH):
    block(m, x0, x1, y0, y0 + t, z, z + h, tint)
    block(m, x0, x1, y1 - t, y1, z, z + h, tint)
    block(m, x0, x0 + t, y0 + t, y1 - t, z, z + h, tint)
    block(m, x1 - t, x1, y0 + t, y1 - t, z, z + h, tint)


def lobby(m, half):
    """Two glazed lobby storeys between the sign pier and the stair tower."""
    y = -26.65
    edges = [4.5, 6.6, 8.0, 9.4, 10.8, 12.2, 13.6, 14.6, 15.8]
    a, b = sorted((half * edges[0], half * edges[-1]))
    face(m, a, b, y - .03, 6.1, 13.3, SHADE)
    # The wide central part of each half stands slightly proud of the stone.
    a, b = sorted((half * 6.6, half * 13.6))
    block(m, a, b, y - .42, y, 6.1, 13.3, PANE, STEEL, True)
    for storey, (z0, z1) in enumerate(((6.25, 9.35), (9.95, 13.15))):
        for i in range(8):
            a, b = sorted((half * edges[i], half * edges[i + 1]))
            out = y - (.45 if 1 <= i <= 5 else .06)
            on = (half, storey, i) in LOBBY
            if on or m.detail:
                tint = LAMP if on else (PANE2 if (i + storey) % 3 == 0 else PANE)
                face(m, a + .07, b - .07, out, z0, z1, tint)
            if m.detail:
                m.box(half * edges[i], out - .03, 6.1, .1, .1, 7.2, STEEL)
                for z in (z0 + 1.05, z0 + 2.1):
                    block(m, a, b, out - .06, out, z, z + .06, STEEL)
    a, b = sorted((half * 4.5, half * 15.8))
    block(m, a, b, y - .5, y - .02, 9.4, 9.9, STEEL, bottom=True)
    # Small balconies flank each wide window.
    for c in (5.55, 14.7):
        m.box(half * c, y - .55, 9.7, 2, 1.05, .16, STEEL)
        if m.detail:
            m.box(half * c, y - 1.05, 9.86, 1.95, .04, .92, PANE2)
            m.box(half * c, y - 1.05, 10.78, 2.05, .07, .07, PALE)


def loggia(m):
    y = -26.65
    face(m, -17.15, 17.15, -24.3, 14.4, 17.1, SHADE)
    for half in (-1, 1):
        for x in (2.7, 6.4, 10.1, 13.8):
            for dx in (-.24, .24):
                m.column(half * x + dx, y + .55, 14.4, .15, 2.72, PALE, 8 if m.detail else 5, cap=False)
    for x in (-13.2, -5.4, 4.4, 9.2):
        face(m, x, x + 2.1, -24.34, 14.55, 16.85, LAMP)
    block(m, -17.1, 17.1, y - .02, y + .04, 14.4, 15.2, glass("93a8aa"))
    if m.detail:
        m.box(0, y, 15.2, 34.2, .09, .07, PALE)
        for i in range(-10, 11):
            m.box(i * 1.62, -24.36, 14.4, .09, .08, 2.7, STEEL)
        for x in (-15.6, -9.4, -3.1, 3.1, 9.4, 15.6):
            m.box(x, y - .6, 17.72, .26, .3, .3, STEEL)


def front(m):
    y = -26.65
    # Recessed entry wall, lobby floors, loggia and the flat overhanging roof.
    block(m, -17.15, 17.15, -25.15, -13.35, 0, 5.8, SMOOTH, False)
    block(m, -17.15, 17.15, y, -13.35, 5.8, 14.3, STONE, SMOOTH, True)
    block(m, -17.15, 17.15, -24.28, -13.35, 14.3, 17.1, SMOOTH, False)
    block(m, -17.15, 17.15, y - .35, -13.35, 17.1, 17.95, SMOOTH, ROOF, True)
    block(m, -17.15, 17.15, y - .35, y + .05, 17.95, 18.3, SMOOTH)
    block(m, -17.1, 17.1, y - .06, y, 13.62, 13.86, BAND, bottom=True)
    loggia(m)
    for half in (-1, 1):
        lobby(m, half)
        for x in (2.5, 6.9, 11.3, 15.7):
            m.column(half * x, -26.05, 0, .62, 5.8, STONE, 16 if m.detail else 8, cap=False)
            m.column(half * x, -26.05, 0, .68, .8, GRANITE, 16 if m.detail else 8)
    block(m, -17.1, 17.1, -25.22, -25.15, 0, .85, GRANITE)
    # Entrances and plain poster frames.
    for x, w, on in ((-14, 3, 0), (-4.7, 3, 1), (0, 4.2, 1), (4.7, 3, 0), (13.5, 3.2, 1)):
        face(m, x - w / 2, x + w / 2, -25.26, .05, 2.75, LAMP if on else SHADE)
        if m.detail:
            n = round(w / 1.05)
            for i in range(n + 1):
                m.box(x - w / 2 + i * w / n, -25.3, .05, .09, .09, 2.75, PALE)
            m.box(x, -25.3, 2.75, w + .1, .1, .12, PALE)
    if m.detail:
        for x in (-9.1, 9.1):
            m.box(x, -25.24, .95, 2, .1, 2.7, STEEL)
            m.box(x, -25.3, 1.05, 1.8, .05, 2.5, "c6b089")


def canopy(m):
    # Glass on steel outriggers, a rounded leading tube and slim soffit lights.
    x, back, tip = 17.5, -26.65, -30.1
    m.quad((-x, tip, 5.45), (x, tip, 5.45), (x, back, 5.75), (-x, back, 5.75), glass("6f9793"))
    m.quad((-x, back, 5.05), (x, back, 5.05), (x, tip, 5.05), (-x, tip, 5.05), "6b6358")
    m.beam((-x, tip, 5.2), (x, tip, 5.2), .3, STEEL, 8 if m.detail else 5)
    for side in (-x, x):
        m.box(side, (tip + back) / 2, 5.0, .12, back - tip, .55, STEEL)
    for i in range(16):
        c = -16.4 + i * 2.187
        m.box(c, -28.35, 4.99, .09, 2.5, .05, lit("ffd796"))
        if m.detail:
            m.beam((c, tip - .1, 5.52), (c, back, 5.92), .075, STEEL, 4)
    for i in range(-2, 3):
        m.light(i * 7, -28.3, 4.7, 5.2, "ffcf92")


def sign(m):
    """The angled two-sided sign over the entry, kept entirely blank."""
    a, b, c = (-3.9, -26.65), (0, -28.75), (3.9, -26.65)
    m.prism([a, b, c], 6, 14.35, STEEL, bottom=True)
    for (x0, y0), (x1, y1) in ((a, b), (b, c)):
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** .5
        ox, oy = dy / n * .05, -dx / n * .05
        p = lambda t, z: (x0 + dx * t + ox, y0 + dy * t + oy, z)
        for z0, z1, tint in ((6.2, 11.25, "c3b79f"), (11.5, 14.15, "596b7d")):
            m.quad(p(.045, z0), p(.955, z0), p(.955, z1), p(.045, z1), tint)


def stair_tower(m, half):
    """A narrow stone end bay, tall window and projecting glass lantern."""
    c = half * 20.65
    x0, x1 = sorted((half * 17.15, half * 24.15))
    y = -28.1
    block(m, x0, x1, y, -13.35, 0, 14.75, STONE, SMOOTH)
    block(m, x0, x1, -26.6, -13.35, 14.75, 18.6, STONE, ROOF)
    parapet(m, x0, x1, -26.6, -13.35, 18.6, .4)
    # Flush bands stop at the window opening.
    for z, h in ((5.75, .22), (10.05, .26), (13.75, .3)):
        for u0, u1 in ((17.15, 18.75), (22.55, 24.15)) if z < 13 and z > 6 else ((17.15, 24.15),):
            a, b = sorted((half * u0, half * u1))
            block(m, a, b, y - .05, y, z, z + h, BAND, bottom=True)
    block(m, x0, x1, y - .07, y, 0, .95, GRANITE)
    if m.detail:
        # Large limestone courses, kept clear of the window.
        for z in (7.15, 8.6, 11.5, 12.7):
            for u0, u1 in ((17.15, 18.7), (22.6, 24.15)):
                a, b = sorted((half * u0, half * u1))
                face(m, a, b, y - .03, z, z + .07, JOINT)
        for z in (2.5, 4.2):
            for u0, u1 in ((17.15, 18.2), (23.1, 24.15)):
                a, b = sorted((half * u0, half * u1))
                face(m, a, b, y - .03, z, z + .07, JOINT)
    face(m, c - 1.9, c + 1.9, y - .04, 6.35, 13.4, PANE)
    for i, z in enumerate((6.35, 8.7, 11.05)):
        for j in (0, 1):
            on = (i + j * 2 + (half > 0)) % 5 == 1
            if on or m.detail:
                a = c - 1.85 + j * 1.9
                face(m, a, a + 1.8, y - .07, z + .06, z + 2.27, LAMP if on else (PANE2 if j else PANE))
    if m.detail:
        for dx in (-1.9, 0, 1.9):
            m.box(c + dx, y - .06, 6.3, .12, .14, 7.15, STEEL)
        for z in (6.3, 8.65, 11, 13.35):
            m.box(c, y - .06, z, 3.9, .14, .1, STEEL)
    # Paired service doors under a dark curved-looking lintel.
    face(m, c - 2.35, c + 2.35, y - .1, 0, 4.7, "6f6a63")
    face(m, c - 2.2, c + 2.2, y - .13, .05, 3, PALE)
    if m.detail:
        for i in range(4):
            face(m, c - 2.1 + i * 1.07, c - 1.15 + i * 1.07, y - .16, .2, 2.85, PANE2)
    # Glass lantern above the cornice, with an open screen on top.
    ly, d = -26.225, 3.75
    m.box(c, ly, 14.75, 3.8, d, .16, STEEL)
    m.box(c, ly, 14.91, 3.7, d - .1, 5.7, PANE2, top=False, bottom=False)
    m.box(c, ly, 20.61, 3.95, d + .15, .2, STEEL)
    south = ly - d / 2 + .02
    face(m, c - 1.75, c - .05, south, 15.05, 16.7, LAMP)
    face(m, c + .05, c + 1.75, south, 18.75, 20.4, LAMP)
    if m.detail:
        for z in (16.8, 18.65):
            m.box(c, ly, z, 3.8, d, .09, STEEL, top=False, bottom=False)
        for dx in (-1.85, 0, 1.85):
            for dy in (-d / 2, d / 2):
                m.box(c + dx, ly + dy, 14.91, .11, .11, 5.7, STEEL)
        for dx in (-1.85, 1.85):
            m.box(c + dx, ly, 14.91, .11, .11, 5.7, STEEL)
    m.box(c, south + .15, 22.1, 3.9, .09, .1, PALE)
    for i in range(5):
        m.box(c - 1.9 + i * .95, south + .15, 20.8, .08, .08, 1.3, PALE)
    # Rear stair housing on the front roof.
    m.box(half * 20.4, -15.6, 18.6, 5, 4, 2.7, SMOOTH, top=ROOF)


def unit(m, x, y, z, w, d, h, fans=0):
    m.box(x, y, z, w, d, h, UNIT, bottom=False)
    if m.detail:
        for i in range(fans):
            fy = y + d * ((i + .5) / fans - .5)
            m.column(x, fy, z + h, min(w, d / fans) * .36, .16, "555d5f", 10)


def house(m):
    """Auditorium, taller stage house and lower service wings."""
    block(m, -14.9, 14.9, -20.45, 9.25, 14, 23.1, PANEL, False)
    m.quad((-15.1, -20.6, 23.1), (0, -20.6, 23.9), (0, 9.25, 23.9), (-15.1, 9.25, 23.1), SEAM)
    m.quad((0, -20.6, 23.9), (15.1, -20.6, 23.1), (15.1, 9.25, 23.1), (0, 9.25, 23.9), SEAM)
    m.tri((-15.1, -20.6, 23.1), (15.1, -20.6, 23.1), (0, -20.6, 23.9), PANEL)
    for x in (-15.05, 15.05):
        m.box(x, -5.7, 22.85, .3, 29.9, .28, BAND)
    m.box(0, -20.55, 22.85, 30.2, .25, .28, BAND)
    # Stage house. Its parapet carries the 32.2 m record height.
    block(m, -14.9, 14.9, 9.25, 26.15, 0, 31.4, PANEL, ROOF)
    parapet(m, -14.9, 14.9, 9.25, 26.15, 31.4, .8)
    for x in (-4.6, 4.6):
        m.column(x, 17.7, 31.4, .55, .42, UNIT, 12 if m.detail else 6)
        m.column(x, 17.7, 31.82, .9, .3, PALE, 12 if m.detail else 6, .45)
    m.box(-12.7, 7.6, 23.1, 3.4, 3.3, 3.4, SMOOTH, top=ROOF)
    for half in (-1, 1):
        a, b = sorted((half * 14.9, half * 24.15))
        block(m, a, b, -13.35, 8.05, 0, 15.4, PANEL, ROOF)
        parapet(m, a, b, -13.35, 8.05, 15.4, .55)
        a, b = sorted((half * 14.9, half * 21.7))
        block(m, a, b, 8.05, 28.15, 0, 12.4, PANEL, ROOF)
        parapet(m, a, b, 8.05, 28.15, 12.4, .5)
    block(m, -14.9, 14.9, 26.15, 28.15, 0, 7.4, SMOOTH, ROOF)
    if m.detail:
        for z in (17, 20):
            block(m, -14.94, 14.94, -20.49, 9.25, z, z + .09, JOINT, False)
        for z in (16.5, 20.2, 23.9, 27.6):
            block(m, -14.94, 14.94, 9.21, 26.19, z, z + .09, JOINT, False)
        for x in (-9.9, -5, 0, 5, 9.9):
            m.box(x, 26.17, 7.4, .09, .06, 24, JOINT)
    # Rear service doors, all plain.
    for x, w, h in ((-17.8, 3, 3.2), (-8, 4.4, 4.5), (-2.4, 4.4, 4.5), (7.5, 2, 2.6), (17.8, 3, 3.2)):
        m.quad((x + w / 2, 28.2, .05), (x - w / 2, 28.2, .05), (x - w / 2, 28.2, h), (x + w / 2, 28.2, h), "77736b")
    for x in (-5.2, 14):
        m.light(x, 28.7, 4.6, 3, "ffd29a")


def plant(m):
    z = 15.4
    unit(m, -19.8, 2.2, z, 4.8, 5, 2, 3)
    unit(m, -20, -4.8, z, 4, 4.5, 1.8, 2)
    unit(m, -18.7, -10, z, 2.4, 2.6, 1.4, 1)
    unit(m, 19, 2.8, z, 2.8, 6, 2.2, 4)
    unit(m, 19.6, -4.6, z, 2.2, 4, 1.7, 2)
    unit(m, 20, -9.6, z, 4.6, 3.2, 1.5, 1)
    unit(m, 19, 13, 12.4, 2, 2.4, 1.5, 1)
    unit(m, 18.6, 17, 12.4, 1.8, 2.6, 1.5, 1)
    unit(m, -18.6, 20, 12.4, 3, 5, 1.5, 0)
    if m.detail:
        m.box(-16.2, 3.6, 16.1, 2.4, 1, .9, PALE)
        for a, b in (((16, 23.4, 13.2), (18.6, 23.4, 13.2)), ((18.6, 23.4, 13.2), (18.6, 18.3, 13.2))):
            m.beam(a, b, .42, PALE, 8)


def build(m):
    m.cap([(-24.4, -29), (24.3, -29), (24.3, 29), (-24.4, 29)], .03, pavers("b7b1a6"))
    house(m)
    front(m)
    for half in (-1, 1):
        stair_tower(m, half)
    canopy(m)
    sign(m)
    plant(m)
