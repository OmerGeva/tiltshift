"""299 Park Avenue, with the lobby facing local west."""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="299 Park Avenue", at=[-73.97417716, 40.75603905],
             angle=-28.68, group="tower", replace=[[0, 0, 6, 6]],
             anchor=[0, 0, 181.6], detail=100, view=[0, 0, 96, 17.35, 40, 155])

PLAN = rectangle(0, 0, 44.4, 47.6)
BLACK = metal("242632")
BRONZE = metal("50494a")
ALLOY = metal("a5a29a")
SLATE = metal("606977")
RIM = 174.9


def offices(m):
    m.prism(PLAN, 8, RIM, glass("394656"), cap=False, bottom=True)
    pitch = 164 / 41
    for side, w in enumerate(m.walls(PLAN)):
        span = w.length / 6
        mid = w.length / 2
        w.panel(mid, 8, w.length, .95, BLACK)
        w.panel(mid, 173, w.length, 1.9, BLACK)
        for floor in range(41):
            z = 9 + pitch * floor
            w.panel(mid, z, w.length, 1.32, BLACK, .05)
            if m.detail:
                w.panel(mid, z + 1.27, w.length, .09, SLATE, .09)
            # Adjacent pairs of desks share a light, grouped by structural bay.
            for bay in range(6):
                seed = (floor * 127 + side * 353 + bay * 71 + 17) ** 2 % 997
                if seed >= 425:
                    continue
                pane = (span - 1) / 6
                count = 2 if seed % 3 else 4
                start = (seed // 7) % (7 - count)
                s = bay * span + .5 + (start + count / 2) * pane
                tint = warm("967d64") if seed % 4 else window("889397")
                w.panel(s, z + 1.45, count * pane - .13, 2.36, tint, .11)
        for bay in range(7):
            edge = bay in (0, 6)
            s = bay * span + (.25 if bay == 0 else -.25 if bay == 6 else 0)
            width = .5 if edge else 1
            if m.detail:
                w.box(s, 8, width, .28, RIM - 8, BRONZE, .14)
                w.panel(s, 8, width - .15, RIM - 8, BLACK, .32)
            else:
                w.panel(s, 8, width, RIM - 8, BLACK, .17)
            if bay < 6:
                for j in range(7):
                    u = bay * span + .5 + (span - 1) * j / 6
                    if m.detail:
                        w.box(u, 8.9, .105, .16, 164.1, ALLOY, .15)
                    elif j in (2, 4):
                        w.panel(u, 8.9, .14, 164.1, ALLOY, .16)


def lobby(m):
    m.box(.8, 0, 0, 42.4, 46.8, 8, glass("52626b"), top=False)
    for side, w in enumerate(m.walls(rectangle(.8, 0, 42.4, 46.8))):
        for j in range(18):
            s = (j + .5) * w.length / 18
            if side == 3 or j % 5 == 1:
                w.panel(s, .45, w.length / 18 - .18, 6.9, warm("a48766"), .06)
            if m.detail:
                w.panel(s, 3.3, w.length / 18, .12, BRONZE, .13)
    for j in range(7):
        y = (j - 3) * 7.75
        m.box(-21.45, y, 0, 1.3, .98, 8, BLACK, top=False)
        if m.detail:
            for a in (-.3, 0, .3):
                m.box(-22.13, y + a, 0, .1, .055, 8, BRONZE)
    for sign in (-1, 1):
        y = sign * 11.6
        m.column(-20.9, y, 0, 1.58, 3.4, glass("364350"), 12)
        m.column(-20.9, y, 3.4, 1.65, .22, ALLOY, 12)
        if m.detail:
            for dy in (-1.1, 0, 1.1):
                m.box(-22.55, y + dy, 0, .1, .09, 3.4, BRONZE)
    for y, length in ((0, 15), (-19, 6), (19, 6)):
        m.box(-24, y, 0, 1.55, length, .65, BRONZE)
        m.box(-24, y, .65, 1.3, length - .3, .4, "537455")


def roof(m):
    # Leave the south mechanical court open below the surrounding roof.
    for x, y, width, depth in ((0, 7.45, 44.4, 32.7), (0, -22.45, 44.4, 2.7),
                               (-20.75, -15, 2.9, 12.2), (20.75, -15, 2.9, 12.2)):
        m.cap(rectangle(x, y, width, depth), RIM, "85898d")
    well = rectangle(0, -15, 38.6, 12.2)
    m.sides(well[::-1], 162.9, well[::-1], RIM, SLATE)
    m.cap(well, 162.9, BLACK)
    m.box(-15.7, -12.1, 162.9, 7, 6.2, 4, SLATE, bottom=False)
    m.box(.4, 11.4, RIM, 30.2, 8.8, 6.7, SLATE, top="b2b4b4", bottom=False)
    if m.detail:
        for w in m.walls(rectangle(.4, 11.4, 30.2, 8.8)):
            for j in range(9):
                w.panel(w.length / 2, 175.5 + .62 * j, w.length - .9, .31, BLACK, .08)
        for x in (-8, -1, 6, 13):
            m.box(x, -15, 162.9, 6, 7, 6, SLATE, bottom=False)
            m.column(x, -15, 168.9, 2.45, .6, ALLOY, 16)
            m.column(x, -15, 169.5, 2.1, .15, BLACK, 16)


def build(m):
    lobby(m)
    offices(m)
    roof(m)
