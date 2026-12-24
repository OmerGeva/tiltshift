"""The Italic. Local north looks across Jackson Avenue."""
from art import glass, metal, window

PLACE = dict(name="The Italic", at=[-73.940887, 40.747370], angle=25.35,
             group="tower", view=[0, 0, 78, 17.37, 56, 122], detail=85,
             replace=[[0, 0, 29, 29]])

STEEL = metal("354557")
RIM = metal("a4bec7")
SCREEN = metal("555966")
BLUE = glass("50859d")
SHADOW = glass("244358")


def build(m):
    # Double-height retail, 19 lower floors, transfer floor and 28 upper floors.
    m.box(0, 0, 0, 30.5, 30.5, 6, SHADOW, bottom=False)
    m.box(0, 0, 6, 30.5, 30.5, 57, glass("416e82"), bottom=False)
    m.box(0, 0, 63, 28.8, 28.8, 3, STEEL, top=False)
    m.box(0, 0, 66, 30.5, 30.5, 84, BLUE, top=metal("86959b"))
    half = 15.25
    ring = [(-half, -half), (half, -half), (half, half), (-half, half)]
    for side, wall in enumerate(m.walls(ring)):
        for j in range(10):
            s = (j + .5) * 3.05
            wall.panel(s, .25, 2.82, 4.95, glass("426776"), .06)
            if m.detail:
                wall.box(s - 1.525, 0, .16, .26, 5.8, RIM)
                wall.panel(s, 3.45, 3.05, .13, STEEL, .12)
        wall.panel(half, 5.5, 30.5, .45, STEEL, .07)
        # The transoms and deep mullions carry across both runs of apartments.
        for floor in range(48):
            z = 6 + 3 * floor
            if floor == 19:
                for j in range(16):
                    wall.box((j + .5)*30.5/16, z, .17, .32, 3, SCREEN, -.36)
                continue
            wall.panel(half, z, 30.5, .44, STEEL, .055)
            if m.detail:
                wall.panel(half, z + .48, 30.5, .12, RIM, .06)
                wall.panel(half, z + 2.43, 30.5, .11, STEEL, .13)
            for bay in range(10):
                key = (floor*97 + bay*43 + side*79 + floor*bay*7 + floor*floor*13) % 137
                if key < 23:
                    wall.panel((bay+.5)*3.05, z+.66, 2.82, 1.71,
                               window("7494a2" if key < 16 else "a3b9bd"), .08)
                elif m.detail and key > 106:
                    wall.panel((bay+.5)*3.05, z+.66, 2.82, 1.71,
                               glass("39667f"), .08)
        for z, h in [(6, 57), (66, 84)]:
            for j in range(20):
                if j % 2 == 0 or m.detail:
                    wall.panel(j*1.525+.07, z, .14 if j%2 == 0 else .08,
                               h, STEEL, .17)
            if m.detail:
                wall.panel(7.625, z, .38, h, RIM, .22)
        wall.panel(half, 149.55, 30.5, .45, RIM, .09)
    m.box(-4, 16.1, 3.84, 9, 2.5, .35, STEEL)
    m.box(-4, 15.38, 0, 5, .24, 3.8, glass("70909a"))
    # Roof terrace on the south and west, metal plant room to the northeast.
    m.box(4.5, 5, 150, 21, 20, 5.45, SCREEN, bottom=False)
    m.box(-1, 5, 155.45, 10, 18, 4.85, SCREEN, bottom=False)
    for y in [-4, 14]:
        for j in range(6):
            m.box(4.15+j*2.1, y, 155.45, .24, .24, 4.85, STEEL)
        for j in range(5 if m.detail else 2):
            m.box(9.4, y, 160.1-j*(.95 if m.detail else 4), 10.9, .24, .2, STEEL)
    for j in range(7):
        m.box(14.65, 3*j-4, 155.45, .2, .2, 4.85, STEEL)
    m.box(14.65, 5, 160.1, .25, 18, .2, STEEL)
    if m.detail:
        for w in m.walls(ring):
            w.panel(half, 150, 30.5, 1, glass("638da1"), -.18)
            w.box(half, 151, 30.5, .13, .1, RIM, -.18)
        for j in range(25):
            m.box(-5.65+.83*j, -5, 150, .09, .16, 5.45, STEEL)
        for y in (0, 5, 10):
            m.box(9, y, 155.45, 4, 3, 1.6, RIM)
            m.column(9, y, 157.05, 1.15, .15, STEEL, 12)
