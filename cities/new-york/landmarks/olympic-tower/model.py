"""Olympic Tower. Local origin at the Fifth Avenue / 51st Street corner."""
from random import Random

from art import glass, metal, window

PLACE = dict(name="Olympic Tower", at=[-73.976533527, 40.75917653], angle=-29.016,
             group="building", view=[27, 13, 96, 17.22, 59, 59], detail=95,
             anchor=[27, 13, 190.1], replace=[[31.7, 22.1, 6, 6]])

FRAME = metal("302d30")
EDGE = metal("918574")
ROOF = "817f79"
GLAZING = [glass(c) for c in ("524942", "51494a", "555156", "535359", "535761")]
ROOMS = [window(c) for c in ("786957", "766559", "676469")]
BASE = [(0, 0), (53.55, 0), (53.55, 1.92), (58.39, 1.92), (58.39, 25.57),
        (54.75, 25.57), (54.75, 61.08), (40.16, 61.08), (40.16, 34.27), (0, 34.27)]
OFFICES = [(0, 0), (53.55, 0), (53.55, 25.65), (46.75, 25.65),
           (46.75, 34.27), (0, 34.27)]
HOMES = [(0, 0), (53.55, 0), (53.55, 25.65), (0, 25.65)]


def facade(m, ring, low, high, count):
    m.prism(ring, low, high, FRAME, cap=ROOF)
    step = (high - low) / count
    for face, wall in enumerate(m.walls(ring)):
        rng = Random(100 * count + face)
        width = wall.length
        bays = round(width / 1.5)
        pitch = width / bays
        for floor in range(count):
            z = low + floor * step
            tone = min(4, int(z / 45))
            wall.panel(width / 2, z + .14, width, step - .31, GLAZING[tone], .06)
            # Pairs of panes share a room. Keep the same light field at distance.
            for i in range(0, bays, 2):
                s = (i + .5 * min(2, bays - i)) * pitch
                w = min(2, bays - i) * pitch - .23
                chance = rng.random()
                if chance < (.20 if count == 19 else .135):
                    wall.panel(s, z + .53, w, step - .92, rng.choice(ROOMS), .115)
                elif m.detail and chance > .80:
                    wall.panel(s, z + .53, w, step - .92, glass("615958"), .115)
            if m.detail:
                wall.panel(width / 2, z + .44, width, .075, FRAME, .14)
        for i in range(bays + 1):
            if m.detail or i % 5 == 0:
                wall.panel(i * pitch, low, .145 if i % 5 == 0 else .075,
                           high - low, EDGE if i % 5 == 0 else FRAME, .17)


def retail(m):
    m.prism(BASE, -1, 13.4, glass("394449"), cap=ROOF)
    for i, wall in enumerate(m.walls(BASE)):
        width = wall.length
        n = max(1, round(width / 3))
        for j in range(n):
            s = (j + .5) * width / n
            if i in (0, 6, 9) and j % 3 != 1:
                wall.panel(s, .45, width / n - .32, 4.65, window("a59174"), .09)
            if m.detail:
                wall.panel(s, 6.4, width / n - .19, 5.6, glass("536061"), .09)
                wall.box(j * width / n, 0, .15, .32, 12.9, FRAME)
        wall.panel(width / 2, 5.35, width, .85, FRAME, .19)
        wall.panel(width / 2, 12.55, width, .85, FRAME, .19)
        if i in (0, 6):
            entry = 46 if i == 0 else width / 2
            wall.box(entry, 5.15, 10, 2.5, .32, EDGE, 1.1)
            wall.panel(entry, 0, 7.6, 5.15, FRAME, .22)
            wall.panel(entry, .1, 7, 4.85, glass("84968f"), .29)
            if m.detail:
                for dx in (-3, -1, 1, 3):
                    wall.box(entry + dx, 0, .18, .34, 5.15, EDGE, .43)


def build(m):
    retail(m)
    facade(m, OFFICES, 13.4, 87.9, 19)
    facade(m, HOMES, 87.9, 184.7, 30)
    # Hollow mechanical screen, central lift enclosure and lower south projection.
    screen = metal("575452")
    for y in (5.2, 20.4):
        m.box(26.45, y, 184.7, 43.6, .9, 5.4, screen, top=EDGE, bottom=False)
    for x in (5.1, 47.8):
        m.box(x, 12.8, 184.7, .9, 14.3, 5.4, screen, top=EDGE, bottom=False)
    m.box(27.1, 15.7, 184.7, 16.2, 8.5, 5.4, screen, top=ROOF, bottom=False)
    m.box(27.9, 10.15, 184.7, 7.1, 2.6, 3.7, EDGE, bottom=False)
    if m.detail:
        for x in (11, 42):
            for y in (9, 15):
                m.box(x, y, 184.7, 6, 4, 1.6, EDGE, bottom=False)
                for dx in (-1.4, 1.4):
                    m.column(x + dx, y, 186.3, 1.1, .3, FRAME, 10)
        for y in (4.68, 20.92):
            for i in range(7):
                m.box(26.45, y, 185 + .7 * i, 43.5, .15, .16, FRAME)
