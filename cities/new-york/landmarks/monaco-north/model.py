"""Monaco North, the northeastern shaft of BLVD 475."""
from art import glass, metal, warm, window

PLACE = dict(name="Monaco North", at=[-74.03632157, 40.72418576],
             angle=-6.5, group="tower", anchor=[0, 0, 157], detail=94,
             view=[0, 0, 80, 17.36, 61, -46],
             replace=[[0, 0, 27, 19]])

LIME = "e2ceaf"
PIER = "f2dfc2"
BAND = "c6ac91"
SLATE = metal("68777c")
ROOF = "938f87"
PANE = glass("476273")
SEA = glass("537e8a")
ROOM = warm("587886")
COOL = window("547783")

# Each run begins at a change of plane. Capitals denote glazed bays,
# lower case punched openings, dots unpierced returns.
RUNS = [
    (-14.6, -10.9, "Ggg"), (-6.2, -10.9, "."),
    (-6.2, -11.9, "GgG"), (2.8, -11.9, "."),
    (2.8, -11.1, "ggG"), (12.1, -11.1, "Gg"),
    (12.1, -4.6, "."), (13.3, -4.6, "P"),
    (14.3, -1.6, "P"), (14.3, 1.6, "P"),
    (13.3, 4.6, "."), (12.1, 4.6, "gG"),
    (12.1, 11.7, "Ggg"), (3.6, 11.7, "."),
    (3.6, 12.4, "sss"), (-6.2, 12.4, "."),
    (-6.2, 11.9, "s..gG"), (-19.5, 11.9, "Gggg"),
    (-19.5, 1.3, "."), (-17.3, 1.3, "G"),
    (-17.3, -2.0, "."), (-15.9, -2.0, "G"),
    (-15.9, -5.1, "."), (-14.6, -5.1, "gg")
]
PLAN = [(x, y) for x, y, _ in RUNS]


def facade(m, wall, run, face):
    width = wall.length / len(run)
    for j, kind in enumerate(run):
        if kind == ".":
            continue
        s = (j + .5) * width
        glazed = kind.isupper()
        pane = width * dict(P=.99, G=.92, g=.65, s=.37)[kind]
        if glazed:
            wall.panel(s, 35, pane, 110, SLATE, .065)
        for floor in range(38):
            z = 35 + floor * 2.9
            code = (face*23 + j*17 + floor*13 + floor*floor*3 + j*floor*7) % 53
            tint = ROOM if code < 6 else COOL if code < 9 else SEA if glazed else PANE
            sill, h = (.25, 2.39) if glazed else (.52, 2.02)
            wall.panel(s, z+sill, pane, h, tint, .14)
            if m.detail:
                if kind != "s":
                    wall.panel(s+.14*pane, z+sill, .095, h, SLATE, .21)
                if glazed:
                    wall.panel(s, z+.95, pane, .09, SLATE, .22)
                    wall.panel(s, z+.03, width, .16, PIER, .19)
                else:
                    wall.panel(s, z+.35, pane+.19, .14, BAND, .115)
        if m.detail and glazed and kind != "P":
            wall.box(s-width*.48, 35, .19, .31, 110.3, PIER, .13)


def build(m):
    # The survey removes whole volumes down to grade. Keep the shaft
    # continuous within its own outline where it passes through the deck.
    m.prism(PLAN, 0, 145.15, LIME, cap=ROOF)
    for i, wall in enumerate(m.walls(PLAN)):
        facade(m, wall, RUNS[i][2], i)
        wall.panel(wall.length/2, 144.98, wall.length, .68, PIER, .27)
        # Lower openings only on the exposed street side of the shaft.
        if 4 <= i <= 12 and wall.length > 2:
            bays = max(1, round(wall.length / 3.25))
            wall.row(bays, .45, 4.1, wall.length/bays*.87, SEA, out=.16)
            for level in range(10):
                wall.row(bays, 5.4+level*2.94, 1.91, wall.length/bays*.68,
                         PANE, out=.16)
        if i in (5, 11):
            wall.box(wall.length/2, 35, .44, .52, 110, PIER, .15)
        if m.detail:
            wall.box(wall.length/2, 145.65, wall.length, .54, .19, BAND)
            wall.box(wall.length/2, 34.55, wall.length, .65, .38, PIER)

    # Cross-shaped setback around the central lift overrun.
    for x, y, w, d, h in [(-1.3, 8.38, 9.8, 7.9, 149.4),
                          (-1.7, -8.14, 9, 7.48, 148.8),
                          (11.78, 0, 4.6, 8.7, 149.8)]:
        m.box(x, y, 145.15, w, d, h-145.15, SEA, top=ROOF, bottom=False)
        m.box(x, y, h, w+.28, d+.28, .36, PIER, bottom=False)
        if m.detail:
            for k in range(-2, 3):
                m.box(x+k*w/5, y, 145.18, .12, d+.18, h-145.18, SLATE)
                m.box(x, y+k*d/5, 145.18, w+.15, .12, h-145.18, SLATE)

    m.box(-.2, 0, 145.15, 20.8, 9, 10.2, "d5bd9e", top=ROOF, bottom=False)
    m.box(-.2, 0, 155.35, 21.1, 9.26, .2, PIER, bottom=False)
    for x, y in [(-6.8, -1.35), (-.8, 1.8), (6.9, 2.1)]:
        m.box(x, y, 155.55, 2.8, 1.8, 1.03, SLATE, top="aba99d", bottom=False)
    if m.detail:
        for z in (150.6, 153.2):
            m.box(-.2, 0, z, 20.97, 9.17, .14, BAND)
        for side in (-1, 1):
            for z in (150.9, 153.5):
                m.box(-3, side*4.5, z, 1.75, .21, 1.18, SLATE)
        m.column(-1.7, -3.2, 155.55, .1, 2.6, SLATE, 6)
