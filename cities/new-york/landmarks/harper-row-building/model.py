"""Harper & Row, a steel and glass slab above the through-block arcade."""
from art import glass, window, metal, lit, leaf

PLACE = dict(name="Harper & Row Building", at=[-73.97530983, 40.75981872],
             angle=-29, group="building", view=[0, 0, 94, 17.91, 46, 95],
             detail=60, replace=[[0, 0, 12, 16]])

BASE = [(-8, -27.8), (13.4, -27.8), (13.4, 21.9), (-17.2, 21.9),
        (-17.2, 2.9), (-8, 2.9)]
SHAFT = [(-8, -20.5), (6.1, -20.5), (6.1, -17.3), (13.4, -17.3),
         (13.4, 12.9), (-8, 12.9)]
FRAME = metal("263444")
STEEL = metal("627382")
TRIM = metal("a0adb1")
DECK = "b1ada1"


def offices(m, wall, side, start, stop, count, bays):
    length = wall.length
    step = (stop-start)/count
    pitch = (length-.52)/bays
    for floor in range(count):
        z = start + floor*step
        h = step*.66
        if not m.detail:
            wall.panel(length/2, z, length-.52, h, glass("40556a"), .06)
        for bay in range(bays):
            key = (floor*157 + bay*43 + side*271 + bay*floor*11 + bay*bay*13) % 101
            occupied = key < 19
            if m.detail or occupied:
                paint = window("536578") if occupied else glass(
                    ("405469", "35495e", "485c6e", "3b5167")[key % 4])
                wall.panel(.26+(bay+.5)*pitch, z, pitch-.09, h, paint,
                           .06 if m.detail else .15)
        if m.detail:
            wall.panel(length/2, z+h, length, .13, TRIM, .09)
            wall.panel(length/2, z+h+.14, length, step-h-.27, STEEL, .06)
            wall.panel(length/2, z+.17, length-.5, .08, STEEL, .1)
    if m.detail:
        for i in range(0, bays+1, 2):
            wall.box(.26+i*pitch, start, .105, .22, stop-start, FRAME, .075)


def screen(m, wall, z, h):
    n = round(wall.length/1.5)
    wall.row(n, z+.35, h-.8, wall.length/n-.15, metal("495867"), out=.08)
    if m.detail:
        for i in range(1, int(h*3)):
            wall.panel(wall.length/2, z+.24+i*.30, wall.length-.2, .07, FRAME, .14)


def arcade(m, wall, centre):
    wall.panel(wall.length/2, .3, wall.length-.5, 5.7, glass("507181"), .08)
    wall.panel(centre, .35, 5.3, 5.45, window("89a8ae"), .18)
    wall.box(centre, 5.85, 6.4, 2.6, .37, TRIM, 1.25)
    wall.panel(centre, 5.85, 5.9, .09, lit("fff1d2"), 2.6)
    for sign in (-1, 1):
        wall.box(centre+sign*2.87, .35, .44, .76, 5.5, TRIM, .35)
        wall.box(centre+sign*4.3, 0, 2.4, 1.65, .93, "999c98", 1.05)
        wall.box(centre+sign*4.3, .93, 2.2, 1.42, .46, leaf("557642"), 1.05)
    if m.detail:
        for i in range(3):
            wall.box(centre, i*.14, 6.1, 2.2-i*.55, .14, "d4d2ca", 1.1-i*.275)
        for i in range(1, round(wall.length/1.5)):
            wall.box(i*1.5, .4, .11, .25, 5.42, STEEL, .13)
        wall.panel(centre, 3.65, 5.3, .13, TRIM, .29)


def build(m):
    m.prism(BASE, 0, 44.3, FRAME, cap=False)
    m.cap([BASE[0], BASE[1], *reversed(SHAFT[:4])], 44.3, DECK)
    north = [BASE[4], BASE[5], SHAFT[5], SHAFT[4], BASE[2], BASE[3]]
    m.prism(north, 44.3, 45.3, FRAME, cap=DECK)
    for i, wall in enumerate(m.walls(BASE)):
        if i in (0, 2):
            arcade(m, wall, wall.length*(.54 if i == 0 else .63))
        offices(m, wall, i+6, 6.5, 36.8, 8, round(wall.length/1.5))
        screen(m, wall, 36.8, 7.5)
    for y, xs, z in [(19, (-13, -6, 2, 9), 45.3), (-25, (-5, 2, 9), 44.3)]:
        for x in xs:
            m.box(x, y, z, 3.5, 1.25, .65, STEEL, bottom=False)
            m.box(x, y, z+.65, 3.25, 1.05, .58, leaf("668052"), bottom=False)

    m.prism(SHAFT, 44.3, 144.7, FRAME, cap="777f81")
    for i, wall in enumerate(m.walls(SHAFT)):
        if i not in (1, 2):
            offices(m, wall, i, 45.4, 144.7, 27, (10, 0, 0, 20, 14, 22)[i])
        else:
            screen(m, wall, 45.4, 99.3)
        screen(m, wall, 144.7, 9.4)

    # Deep open cooling well surrounded by a narrow parapet screen.
    m.prism([*SHAFT[:4], (13.4, -6), (6.4, -6), (6.4, -6.7), (-8, -6.7)],
            144.7, 154.1, FRAME, cap=DECK)
    rim = [(-8, -6.7), (-7.6, -6.7), (-7.6, 12.5), (13, 12.5),
           (13, -6), (13.4, -6), *SHAFT[4:]]
    m.prism(rim, 144.7, 154.1, FRAME)
    m.box(2.7, -3.2, 144.7, 20.55, 5.55, 4.9, STEEL, bottom=False)
    m.box(8.1, -11.8, 154.1, 3.6, 6, 2.4, STEEL, bottom=False)
    for x in (-3, 2.7, 8.4):
        m.box(x, 6, 144.7, 5.2, 9, 6.6, STEEL, top=TRIM, bottom=False)
        for y in (3.9, 8.1):
            m.column(x, y, 151.3, 1.87, .55, FRAME, 12)
            if m.detail:
                m.column(x, y, 151.85, 1.53, .09, STEEL, 12)
                m.column(x, y, 151.94, .43, .18, FRAME, 8)
