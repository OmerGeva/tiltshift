"""200 Amsterdam, with seven east-facing terraces and paired lanterns."""
from art import glass, lit, metal, rectangle, washed, window

PLACE = dict(name="200 Amsterdam Avenue", at=[-73.98324271, 40.77698125],
             angle=-29.0, group="tower", replace=[[0, 0, 28, 34]],
             view=[-3, 0, 103, 17.04, 61, -34], detail=46)

STONE = "e5dfd3"
SILVER = metal("bdc6ca")
SLATE = metal("536272")
BLUE = glass("456682")
DARK = glass("294259")
ROOF = 668 * .3048
WEST = -11.8
PITCH = 3.6


def podium(m):
    m.box(0, 0, -.6, 29.6, 36, 10.6, DARK, top="b2b1a9", bottom=False)
    for face, wall in enumerate(m.walls(rectangle(0, 0, 29.6, 36))):
        n = (7, 9, 7, 9)[face]
        step = wall.length / n
        for i in range(n):
            s = step * (i+.5)
            wall.box(s-step/2+.22, 0, .6, .46, 9.6, STONE, .05)
            if m.detail:
                wall.panel(s+.2, .6, step-1, 7.8, glass("657d89"), .08)
                wall.panel(s+.2, .6, .12, 7.8, SILVER, .13)
                wall.panel(s+.2, 4, step-1, .24, SLATE, .14)
        wall.box(wall.length/2, 8.6, wall.length, .55, 1.25, STONE, .08)
    m.box(15, 0, 0, .55, 6.4, 6.6, SLATE)
    for i in (-2, 0, 2):
        m.box(15.3, i, .1, .15, 1.82, 4.7, window("866c53"))
    m.box(16.2, 0, 5, 3.4, 8, .48, metal("917863"))
    m.box(16.6, 0, 4.89, 2.4, 7.5, .12, washed("ffdcaa"))


def shaft(m, floor, count, east):
    x, width = (WEST+east)/2, east-WEST
    z, h = 10+PITCH*floor, count*PITCH
    m.box(x, 0, z, width, 34, h, BLUE, top="acb4b7", bottom=False)
    for side, wall in enumerate(m.walls(rectangle(x, 0, width, 34))):
        broad = side % 2
        n = 9 if broad else round(width/3.4)
        bay = wall.length/n
        mid = wall.length/2
        if broad:
            wall.panel(mid, z, bay*1.85, h, DARK, .055)
        for k in range(1, n):
            s = bay*k
            if broad and k in (4, 5):
                s += (-1 if k == 4 else 1)*bay*.37
            if m.detail:
                wall.box(s, z, .87 if broad else .56, .45, h, STONE, .18)
                wall.panel(s, z, .105, h, SILVER, .44)
            else:
                wall.panel(s, z, .84 if broad else .53, h, STONE, .16)
        for j in range(count):
            base = z+j*PITCH
            if m.detail:
                wall.panel(mid, base, wall.length, .51, SILVER, .09)
                wall.panel(mid, base+.55, wall.length, .16, SLATE, .1)
            elif j%2 == 0:
                wall.panel(mid, base, wall.length, .61, SILVER, .09)
            for k in range(n):
                s = (k+.5)*bay
                seed = (floor+j)*131 + side*71 + k*17
                if (seed*seed*37 % 997) < 157:
                    wall.panel(s, base+.82, bay*.56, 2.52, window("617d90"), .13)
                if m.detail:
                    wall.panel(s, base+.7, .105, 2.9, SILVER, .19)
        if side == 1 and floor+count < 50:
            wall.box(mid, z+h-.32, 34, .85, .32, STONE, .1)
            wall.panel(mid, z+h, 34, .88, glass("7895a6"), -.23)
            wall.box(mid, z+h+.88, 34, .13, .12, SILVER, -.23)
        if side == 3 and floor >= 38:
            for s in (8.1, 25.9):
                wall.box(s, z, 8.4, 1.65, .36, STONE, .81)
                wall.panel(s, z+.36, 8.4, 1, DARK, 1.64)


def build(m):
    podium(m)
    for i, start in enumerate((0, 22, 26, 30, 34, 38, 42, 46)):
        shaft(m, start, 22 if not i else 4, 12.7-1.65*i)

    # Recessed bridge between the two fluted mechanical screens.
    x = -5.3
    m.box(x, 0, 190, 9, 5, 10.6, SLATE, bottom=False)
    for y in (-9, 9):
        m.box(x, y, 190, 12, 13.8, 13, SLATE, top=SILVER, bottom=False)
        for wall in m.walls(rectangle(x, y, 12, 13.8)):
            for k in range(3):
                s = wall.length*(k+.5)/3
                wall.box(s, 190, .86, .72, ROOF-190, STONE, .25)
                wall.panel(s, 190, .39, ROOF-190, lit("ffda96"), .66)
            if m.detail:
                for k in range(12):
                    wall.panel((k+.5)*wall.length/12, 190, .14, 13, SILVER, .08)
