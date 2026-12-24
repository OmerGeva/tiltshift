"""15 William Street, Manhattan. Local origin at the survey anchor."""
from art import glass, metal, window

PLACE = dict(name="15 William", at=[-74.01037336, 40.70539786], angle=0,
             group="building", view=[3, 0, 89, 17.7, 52, -32],
             detail=50, replace=[[0, 0, 7, 7]])

# The two street walls change alignment at the corner.
TOWER = [(-19.7,-6.5), (-17.9,-19.5), (-2.4,-19.3), (15.1,-15.9),
         (18,-7.8), (22.4,12.2), (22,14.9), (17.8,19.9),
         (5.8,19.3), (7.2,9.8), (9.9,9.6), (8.6,3.2),
         (-3.1,.6), (-4,-3), (-15.6,-3.8), (-15.3,-5.8)]
BASE = [(-24.6,-19.6), (-15.8,-19.5), (-15.2,-25.7), (3,-23),
        (7.1,-22.3), (6,-16.9), (14.1,-15.1), (19.4,-19.1),
        (24.9,-2.3), (31.4,21.4), (-1,19.9), (-25,17.5),
        (-22.4,3.6), (-28.7,2.4)]
GOLD = "ffce35"
SLATE = "53535c"
INK = metal("302f38")
ROOF = "afa99f"
PANE = glass("7191a8")
ROOM = window("9aaabb")


def apartments(m, wall, face):
    n = max(1, round(wall.length/4.35))
    step = wall.length/n
    rise = (149-8.6)/41
    for floor in range(41):
        z = 8.6 + floor*rise
        if not m.detail:
            wall.panel(wall.length/2, z+.48, wall.length-.15, 2.38, PANE, .08)
        for bay in range(n):
            # Stagger the glazed brick piers in short runs up each elevation.
            key = 17*face + 31*bay
            phase = (floor + key%3)//2
            yellow = ((key*139 + phase*79 + floor*11) * 15731 % 65537) % 101 < 8 + floor*floor/26
            lit = hash((face, bay, floor)) % 31 < 4
            gap = step*(.42 if yellow else .29)
            start = bay*step
            width = step-gap
            centre = start+gap+width/2
            if yellow:
                wall.panel(start+gap/2, z, gap, rise, GOLD, .13)
            if m.detail or lit:
                wall.panel(centre, z+.48, width, 2.38, ROOM if lit else PANE, .15)
            if m.detail:
                wall.panel(centre, z+.31, width+.15, .17, metal("9c9ba0"), .2)
                for side in (-1, 1):
                    wall.panel(centre+side*width/6, z+.48, .085, 2.38, INK, .23)
                wall.panel(centre, z+2.86, width+.14, .22, INK, .19)


def build(m):
    m.prism(BASE, 0, 8.6, "41404a", ROOF)
    # Raised street pavilions at the two ends of the site.
    m.prism([BASE[1], BASE[2], BASE[3], (2.4,-18)], 8.6, 16.8, SLATE, ROOF)
    m.prism([(15.1,-15.9), *BASE[7:10], (17.65,19.8), (21.85,14.8),
             (22.25,12.2), (17.85,-7.8)], 8.6, 17.6, "464750", ROOF)
    for i, wall in enumerate(m.walls(BASE)):
        count = max(1, round(wall.length/3))
        wall.row(count, .35, 4.65, wall.length/count-.34, glass("476278"), out=.1)
        if i in (7,8,2):
            wall.box(wall.length/2, 5, wall.length, 1.05, .32, INK, .46)
            wall.row(count, 6, 2.15, wall.length/count-.6, PANE, out=.1)
        if i == 8:
            wall.box(8, 4.5, 7, 2.7, .34, GOLD, 1.22)
            wall.panel(8, .1, 4.1, 4.35, ROOM, .22)
            if m.detail:
                for s in (6,8,10):
                    wall.box(s, 0, .15, .32, 4.5, INK, .27)
        if i in (2,7,8):
            for z in (9.1,13.2):
                wall.row(count, z, 3, wall.length/count-.53, PANE, out=.12)
                if m.detail:
                    wall.box(wall.length/2, z+3, wall.length, .65, .3, INK, .2)

    m.prism(TOWER, 8.6, 149, SLATE, False)
    m.prism(TOWER, 149, 150, GOLD, ROOF)
    for face, wall in enumerate(m.walls(TOWER)):
        if wall.length > 3:
            apartments(m, wall, face)

    # Recessed top floor leaves terraces on the west and north ends.
    crown = [(-15.6,-3.8), (-13.2,-19.3), (-2.4,-19.1), (13.9,-14.9),
             (15.2,-15.6), (17.8,-7.8), (22.1,12.2), (21.7,14.8),
             (17.7,19.6), (11.5,16.5), (9.9,9.6), (8.6,3.2),
             (-3.1,.6), (-4,-3)]
    m.prism(crown, 150, 153.65, SLATE, False)
    m.prism(crown, 153.65, 154.6, GOLD, ROOF)
    for wall in m.walls(crown):
        if wall.length > 3:
            wall.row(round(wall.length/3), 150.2, 3.1, 2.25, PANE, out=.12)
    core = [(-4,-2.8), (-3,-9.5), (6.6,-8.1), (9.1,3.1), (7.4,3.5), (-3.1,.6)]
    m.prism(core, 154.6, 161.6, GOLD, "cec6b6")
    m.box(11, 6.3, 154.6, 3.5, 6, 2.2, metal("81838a"), -.21)
    if m.detail:
        m.column(17, 10, 154.6, 2.45, 3.6, "887760", 16, cap="c5a47e")
        for i in range(4):
            m.box(14-i*.7, 4-i*3, 154.6, 4, 2.45, 2, metal("929ba0"), -.22)
            m.column(14-i*.7, 4-i*3, 156.6, .91, .18, INK, 10)
        for wall in m.walls(core):
            wall.box(wall.length/2, 161.55, wall.length, .38, .22, INK)
