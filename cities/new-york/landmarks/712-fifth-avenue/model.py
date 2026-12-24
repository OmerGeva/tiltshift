"""712 Fifth Avenue. Street-grid axes, with Fifth on the east."""
from art import ashlar, glass, metal, rectangle, window

PLACE = dict(name="712 Fifth Avenue", at=[-73.97511023, 40.76230427],
             angle=-28.94, group="tower", detail=84, replace=[[0, 0, 6, 6]],
             view=[0, 0, 108, 17.34, 46, -26], anchor=[1, -2, 197.1])

STONE = "c3b9ab"
MARBLE = "eee9dc"
TRIM = metal("41514e")
DARK = glass("384c5a")
PLAN = rectangle(1.2, -2.6, 34.2, 21.7)


def podium(m):
    site = [(-28.15, -13.45), (32.65, -13.45), (32.65, 9.1),
            (.85, 9.1), (.85, 16.95), (-28.15, 16.95)]
    m.prism(site, 0, 20.3, ashlar("d1c6b4"), cap="898683")
    # Three shop houses. The centre glazing is abstract, without relief art.
    for i, (y, width, bays, top) in enumerate([
            (-13.45, 7.65, 3, 24.4), (-5.8, 7.5, 5, 23.7), (1.7, 7.4, 2, 22.1)]):
        m.box(25.5, y+width/2, 20.3, 14.3, width, top-20.3,
              STONE, top="898785", bottom=False)
        wall = m.wall((32.65, y), (32.65, y+width))
        wall.panel(width/2, .25, width-1, 5, DARK, .09)
        wall.box(width/2, 5.3, width, .52, .45, MARBLE, .17)
        wall.box(width/2, 19.6, width, .72, .7, MARBLE, .2)
        if i == 1:
            wall.row(5, 6, 13.45, 1.31, glass("57717a"), .28, .1)
            for z in (10.4, 15):
                wall.panel(width/2, z, width-.45, .42, MARBLE, .16)
            if m.detail:
                for k in range(1, 18):
                    wall.panel(width/2, 6+k*.74, width-.55, .065, TRIM, .13)
        else:
            step = (width-.5)/bays
            for j in range(bays):
                s = .25+(j+.5)*step
                wall.arch(s, 6.3, step*.68, 4.45, DARK, .1, 6)
                for z in (11.9, 16.2):
                    wall.panel(s, z, step*.55, 2.9, DARK, .1)
                if m.detail:
                    wall.box(s, 11, step*.8, .36, .25, MARBLE, .18)
                    wall.panel(s, 6.3, .1, 3.95, STONE, .15)
                    wall.arch(s, 20.5, 1.25, 1.5, DARK, .1, 6)
        if m.detail:
            for j in range(1,4):
                wall.panel(width*j/4, .25, .14, 5, TRIM, .18)
            for s in (.17, width-.17):
                wall.box(s, 5.75, .3, .42, 13.85, MARBLE, .12)

    # West 56th Street loggia and side returns.
    north = m.wall((.85, 16.95), (-28.15, 16.95))
    north.panel(14.5, .25, 13, 9.6, DARK, .1)
    for j in range(5):
        north.box(8.1+j*3.2, 0, .62, 1, 10, MARBLE, .25)
    north.box(14.5, 10, 14.5, 1.3, .6, STONE, .32)
    for wall, count in [(north, 9), (m.wall((32.65, 9.1), (.85, 9.1)), 10)]:
        for z in (11.5, 15.9):
            wall.row(count, z, 2.7, 1.52, DARK, 0, .1)
        wall.box(wall.length/2, 19.85, wall.length, .64, .45, MARBLE, .15)
        if m.detail:
            for j in range(count):
                s = (j+.5)*wall.length/count
                if wall is not north or abs(s-14.5)>7:
                    wall.panel(s, .4, 1.85, 4.6, DARK, .1)
                    wall.panel(s, 6.3, 1.52, 2.8, DARK, .1)

    m.box(-22.025, -3.475, 20.3, 12.25, 19.95, 28.8, STONE, top="928f87", bottom=False)
    m.box(-22.025, -3.3, 49.1, 12.25, 11.2, 8.9, STONE, top="86847e", bottom=False)
    if m.detail:
        for j in range(7):
            for wall in (m.wall((-15.9, 6.5), (-28.15, 6.5)),
                         m.wall((-28.15, -13.45), (-15.9, -13.45))):
                wall.row(4, 21.5+3.9*j, 2.1, 1.45, DARK, 0, .1)


def build(m):
    podium(m)
    m.prism(PLAN, 20.3, 167, STONE, cap="858683")
    # Notch all four upper corners, leaving a dark recessed return.
    crown = [(-12.48,-13.45), (14.88,-13.45), (14.88,-10.74), (18.3,-10.74),
             (18.3,5.54), (14.88,5.54), (14.88,8.25), (-12.48,8.25),
             (-12.48,5.54), (-15.9,5.54), (-15.9,-10.74), (-12.48,-10.74)]
    m.prism(crown, 167, 193.85, TRIM, cap="92928d")
    m.box(1.2, -2.6, 193.85, 20, 11, 3.25, metal("888b87"), bottom=False)
    if m.detail:
        for j in range(4):
            m.box(-5.4+j*4.4, -2.6, 197.1, 3.7, 6, .17, TRIM, bottom=False)

    for face, wall in enumerate(m.walls(PLAN)):
        n = 10 if face%2 == 0 else 8
        mid = wall.length/2
        bay = wall.length/n
        field = (n-4)*bay
        wall.panel(mid, 167, (n-2)*bay, 26.85, STONE, .075)
        wall.panel(mid, 59, field, 100, MARBLE, .075)
        wall.panel(mid, 168, field, 21.85, MARBLE, .14)
        for z in (51, 159):
            wall.panel(mid, z, wall.length, 8, "a39889", .08)
            for k in range(n-4):
                wall.panel(mid+(k-(n-5)/2)*bay, z+.75, bay*.56, 6.5, TRIM, .16)
            if m.detail:
                for k in range(9):
                    wall.panel(mid, z+k*.93, wall.length, .13, "746f67", .21)
                wall.box(mid, z+7.7, wall.length, .55, .3, MARBLE, .2)
        if m.detail:
            for s in (mid-field/2, mid+field/2):
                wall.box(s, 59, .42, .54, 100, STONE, .17)
            wall.panel(mid, 178.5, field, .93, TRIM, .23)
            wall.panel(mid, 168, .82, 21.85, TRIM, .23)
            wall.box(mid, 193.42, (n-2)*bay, .52, .43, MARBLE, .17)
        for start, end, rows in [(20.3, 51, 8), (59, 159, 27), (167, 190, 6)]:
            pitch = (end-start)/rows
            for row in range(rows):
                z = start+pitch*row
                for k in range(n):
                    edge = min(k, n-1-k)
                    if start == 167 and edge == 0:
                        continue
                    if face == 3 and start < 51 and k > 0:
                        continue
                    s = (k+.5)*bay
                    inner = edge >= 2 and start >= 59
                    width = bay*(.69 if inner else .49)
                    key = (face*41 + k*23 + row*17 + row*k*7 + int(start)) % 101
                    pane = window("607585") if key < 18 else glass("476075")
                    wall.panel(s, z+.8, width, 2.17, pane, .32)
                    if m.detail:
                        if inner:
                            wall.panel(s, z+.59, width+.24, 2.57, "373f43", .24)
                            wall.panel(s, z+.8, .09, 2.17, "aba99f", .39)
                        elif edge == 0 and start == 59:
                            side = 1 if k == 0 else -1
                            wall.panel(s+side*bay*.34, z+.8, .3, 2.17, TRIM, .22)
                            wall.panel(s, z+.12, bay, .19, TRIM, .2)
