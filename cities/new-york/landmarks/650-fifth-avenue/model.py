"""650 Fifth Avenue. Local north faces West 52nd Street."""
from random import Random

from art import glass, metal, window

PLACE = dict(name="650 Fifth Avenue", at=[-73.976812643, 40.759774257],
             angle=-29.05, group="building", view=[-4, 0, 77, 17.56, 46, -103],
             detail=105, anchor=[-6, 0, 152], replace=[[0, 0, 5, 5]])

STONE = "c29f8b"
JOINT = "987b6e"
BRONZE = metal("393238")
STEEL = metal("66737d")
DARK = glass("282a35")
TOWER = [(-23.1, -11.83), (10, -11.83), (10, 13.3), (-23.1, 13.3)]
SHOP = [(-5.72, -16.32), (22.44, -16.32), (22.44, 13.3),
        (10, 13.3), (10, -11.83), (-5.72, -11.83)]


def offices(m):
    m.prism(TOWER, -.6, 145, STONE, cap="686369")
    for face, wall in enumerate(m.walls(TOWER)):
        w = wall.length
        bays = (22, 16)[face % 2]
        pitch = w / bays
        rng = Random(650 + face)
        for floor in range(2, 36):
            z = 9 + (floor - 2) * 3.84
            if face == 1 and z < 27:
                continue
            if face == 2 and floor in (6, 7):
                for i in range(3):
                    wall.panel(w * (i + .5) / 3, z, w / 3 - 1.8, 2.88, DARK, .08)
                continue
            band = glass(("413e47", "454653", "505363", "595f70")[floor // 9])
            wall.panel(w / 2, z, w - .16, 1.94, band, .065)
            for i in range(0, bays, 2):
                t = rng.random()
                if t < .16 or (m.detail and t > .73):
                    pane = window("82736a") if t < .16 else glass("66636a")
                    wall.panel((i + 1) * pitch, z + .08, 2 * pitch - .15, 1.77, pane, .13)
            if m.detail:
                wall.panel(w / 2, z - .12, w, .12, BRONZE, .09)
                for i in range(1, bays):
                    wall.panel(i * pitch, z, .085, 1.94, BRONZE, .19)
                    if i % 2 == 0:
                        wall.panel(i * pitch, z + 1.95, .055, 1.74, JOINT, .04)
        for i in range(2 if face % 2 else 3):
            n = 2 if face % 2 else 3
            s = w * (i + .5) / n
            wall.panel(s, 140.7, w / n - 2, 2.15, DARK, .08)
            if m.detail:
                for j in range(5):
                    wall.panel(s, 141 + .38 * j, w / n - 2, .095, BRONZE, .16)

    # Three tall recessed portals on 52nd.
    front = m.wall(TOWER[2], TOWER[3])
    for i in range(3):
        s = 6.1 + i * 10.45
        front.panel(s, 0, 8.7, 7.55, DARK, .09)
        front.panel(s, .16, 4.25, 3.45, glass("736357"), .18)
        if m.detail:
            for j in range(-2, 3):
                front.box(s + j * 1.45, 0, .14, .27, 7.55, BRONZE, .24)
            front.box(s, 3.7, 8.72, 1.35, .23, STEEL, .62)


def retail(m):
    m.prism(SHOP, -.55, 26.7, BRONZE, cap="737377")
    for face, wall in enumerate(m.walls(SHOP)):
        if face not in (1, 2):
            continue
        w = wall.length
        bays = 10 if face == 1 else 4
        step = w / bays
        for i in range(bays):
            s = (i + .5) * step
            wall.panel(s, 0, step - .15, 26.45, glass("354654"), .07)
            for level in range(5):
                if (i + 3 * level + face) % 5 == 0:
                    wall.panel(s, .35 + level * 5.27, step - .38, 4.38, window("826e58"), .14)
            if m.detail:
                wall.box(s, .1, .11, .2, 26.38, BRONZE, .23)
        for level in range(1, 6):
            wall.box(w / 2, level * 5.27, w, .45, .31, BRONZE, .25)
        # Fins rise clear of the corner entrance.
        for j in range(46 if m.detail else 14):
            z = 1 + j * (.46 if m.detail else 1.5)
            gap = max(0, 10 - z * 1.62)
            s = (w - gap) / 2 if face == 1 else (w + gap) / 2
            wall.panel(s, z, w - gap, .16 if m.detail else .36, STEEL, .55)
        wall.box(w - 3 if face == 1 else 3, 4.3, 6, 1.25, .19, BRONZE, .62)


def build(m):
    offices(m)
    retail(m)
    # Low roof well and the two parapet returns around the higher deck.
    m.prism([(-22.32, -11.04), (-5.71, -11.04), (-5.71, .57),
             (9.2, .57), (9.2, 12.52), (-22.32, 12.52)], 145, 149.1,
            JOINT, cap="a39d95")
    m.box(-12.31, -1.75, 149.1, 13.2, 6.24, 2.8, "91857c", bottom=False)
    for wall in m.walls(TOWER):
        wall.box(wall.length / 2 - .39, 145, wall.length - .78, .78, 6.7, STONE, -.39)
    if m.detail:
        for i in range(3):
            x = -16.45 + i * 4.1
            m.column(x, -1.75, 151.9, 1.59, .36, STEEL, 12)
            m.column(x, -1.75, 152.26, 1.27, .08, BRONZE, 12)
