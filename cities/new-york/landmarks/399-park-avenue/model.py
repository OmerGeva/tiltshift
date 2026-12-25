"""399 Park Avenue. Local west is the Park Avenue frontage."""
from math import cos, sin, tau
from art import glass, lit, metal, rectangle, warm, window

PLACE = dict(name="399 Park Avenue", at=[-73.97149544, 40.75900545],
             angle=-29.05, group="tower", detail=84, replace=[[0, 0, 8, 8]],
             anchor=[-29, 5, 163], view=[-15, 0, 77, 17.36, 42, 147])

ALUMINUM = metal("cdd3d5")
SPANDREL = metal("a3adb4")
STEEL = metal("a9adad")
CROWN = metal("8c98a1")
REVEAL = "34424b"
PANE = glass("33505f")
DARK = glass("223a46")
DECK = "cfd1cc"
ROOF = "999e9f"
HEDGE = "6d8d4c"

# Surveyed roof plan. The tower stands flush with the podium on the north.
WEST, EAST, SOUTH, NORTH = -61.5, 3.7, -8.4, 19.6
TOWER = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
WELL = [(-57.1, -4.3), (-2.3, -4.3), (-2.3, 15.7), (-57.1, 15.7)]
BASE = [(-54.4, -30.9), (59, -30.9), (59, 28.9), (-54.4, 28.9),
        (-54.4, NORTH), (WEST, NORTH), (WEST, SOUTH), (-54.4, SOUTH)]
MID = [(-48.6, -22), (51.9, -22), (51.9, NORTH), (WEST, NORTH),
       (WEST, SOUTH), (-48.6, SOUTH)]
GRID = [WEST+(EAST-WEST)*i/9 for i in range(10)]


def bays(wall):
    """Pier stations. Faces in the tower plane share its nine-bay grid."""
    (x0, y0), (x1, y1) = wall.a, wall.b
    if y0 == y1 and y0 in (SOUTH, NORTH):
        lo, hi = min(x0, x1), max(x0, x1)
        xs = [x for x in GRID if lo+1 < x < hi-1]
        if hi > EAST:
            xs += [EAST+(hi-EAST)*i/7 for i in range(1, 7)]
            xs = sorted(set(xs) | {EAST})
        return [0, *sorted(abs(x-x0) for x in xs), wall.length]
    n = max(1, round(wall.length/7.15))
    return [wall.length*i/n for i in range(n+1)]


def piers(m, wall, stops, low, high):
    for j, s in enumerate(stops):
        s += .42 if j == 0 else -.42 if j == len(stops)-1 else 0
        if m.detail:
            wall.box(s, low, 1.08, .42, high-low, ALUMINUM, .15)
        else:
            wall.panel(s, low, 1.08, high-low, ALUMINUM, .3)


def offices(m, ring, low, high, floors, first, parapet=0):
    m.prism(ring, low, high, PANE, cap=False)
    step = (high-low)/floors
    for side, wall in enumerate(m.walls(ring)):
        stops = bays(wall)
        for i in range(floors):
            wall.panel(wall.length/2, low+step*i, wall.length, step*.38, SPANDREL, .06)
        if parapet:
            wall.panel(wall.length/2, high-parapet, wall.length, parapet, SPANDREL, .12)
        for j, (a, b) in enumerate(zip(stops, stops[1:])):
            n = max(1, round((b-a)/1.8))
            pitch = (b-a)/n
            for i in range(floors):
                key = ((first+i)*71 + j*37 + side*107) % 257
                key = key*key % 257
                if key < 50:
                    # A room fills the bay, or only its left or right half.
                    half = n//2 if key % 3 else n
                    start = n-half if key % 3 == 2 else 0
                    wall.panel(a+(start+half/2)*pitch, low+step*(i+.39),
                               half*pitch-.2, step*.6,
                               window("4c6670" if key % 4 else "3f6273"), .08)
                elif m.detail and key > 196:
                    wall.panel((a+b)/2, low+step*(i+.39), b-a-.2, step*.6,
                               glass("4d7284"), .08)
            if m.detail:
                for k in range(1, n):
                    wall.panel(a+k*pitch, low, .13, high-low, ALUMINUM, .17)
                for s in (a+(1.04 if j == 0 else .64), b-(1.04 if j == len(stops)-2 else .64)):
                    wall.panel(s, low, .2, high-low, REVEAL, .14)
        piers(m, wall, stops, low, high)


def street(m):
    # Shops sit behind the piers. The tower bridges a recessed Park Avenue lobby.
    shops = rectangle(2.3, -1, 111.4, 57.8)
    m.prism(shops, -1, 6, DARK, cap=False)
    for side, wall in enumerate(m.walls(shops)):
        n = round(wall.length/7.15)
        bay = wall.length/n
        for j in range(n):
            x, y = wall.xy((j+.5)*bay)
            if side == 3 and SOUTH < y < NORTH:
                continue
            key = (j*53+side*31) % 11
            if key < 5:
                wall.panel((j+(.31 if key % 2 else .69))*bay, .25, bay*.34, 3.5,
                           warm("b9a27c" if key < 3 else "a9b4b0"), .06)
            if m.detail:
                wall.panel((j+.5)*bay, 3.95, bay, .3, STEEL, .1)
                for k in range(1, 4):
                    wall.panel((j+k/4)*bay, -1, .1, 6.5, STEEL, .12)
    for side, wall in enumerate(m.walls(BASE)):
        if side not in (4, 5, 6):
            for s in bays(wall):
                s = min(max(s, .55), wall.length-.55)
                wall.box(s, -1, 1.1, 1, 6.6, STEEL, -.52, top=False)
            wall.box(wall.length/2, 5.45, wall.length+.5, .6, .85, ALUMINUM, .1)
    # The steel fascia spans the whole tower front above five square piers.
    m.box(-57.85, 5.6, 5.4, 8.9, 28.6, .12, "2b2d2e", top=False)
    m.box(-57.85, 5.6, 5.45, 9, 28.8, .85, ALUMINUM, bottom=False)
    for i in range(5):
        y = SOUTH+.95+(NORTH-SOUTH-1.9)*i/4
        m.box(-60.4, y, -1, 1.7, 1.7, 6.4, STEEL, top=False)
        if m.detail:
            for k in range(6):
                m.box(-61.27, y-.7+k*.28, 0, .06, .09, 5.35, ALUMINUM, top=False)
    lobby = m.wall((-53.4, NORTH), (-53.4, SOUTH))
    for i in range(4):
        lobby.panel(3.5+7*i, .15, 5.7, 4.5, warm("d3a35c"), .1)
        if m.detail:
            for k in range(5):
                lobby.panel(.8+7*i+1.35*k, 0, .13, 5.4, STEEL, .2)
            lobby.panel(3.5+7*i, 2.6, 5.7, .15, STEEL, .22)
            y = NORTH-3.5-7*i
            for dy in (-2, 2):
                m.box(-57, y+dy, 5.34, 4.2, .16, .05, lit("ffd595"), top=False)
            for dx in (-2.1, 2.1):
                m.box(-57+dx, y, 5.34, .16, 4, .05, lit("ffd595"), top=False)
    for y in (-1.5, 12.7):
        m.light(-57.5, y, .4, 8, "ffc277")


def crown(m):
    # A solid perimeter deck surrounds the sunken mechanical well.
    m.prism(TOWER, 149.6, 161.2, CROWN, cap=False)
    m.cap(TOWER, 161.2, ROOF, [WELL[::-1]])
    m.sides(WELL[::-1], 149.6, WELL[::-1], 161.2, SPANDREL)
    m.cap(WELL, 149.6, "59646b")
    for wall in m.walls(TOWER):
        stops = bays(wall)
        for a, b in zip(stops, stops[1:]):
            n = 8 if m.detail else 4
            for k in range(1, n):
                wall.panel(a+k*(b-a)/n, 149.6, .15 if m.detail else .24, 11.6, ALUMINUM, .1)
        piers(m, wall, stops, 149.6, 161.2)
        wall.box(wall.length/2, 161.2, wall.length, .42, .3, ALUMINUM, -.15)
    m.box(-30.45, 5.7, 149.6, 23.5, 20, 9.4, "7e898f")
    m.box(-30.45, 5.65, 159, 23.5, 8.9, 2.9, SPANDREL, top="868d90")
    for x in (-52.8, -6.6):
        m.box(x, 5.7, 149.6, 7.4, 19.2, 10.9, "d2d5d2")
        for y in (.95, 10.45):
            m.column(x, y, 160.5, 3.45, 1.2, STEEL, 20 if m.detail else 12, cap="d9dcda")
            m.column(x, y, 161.7, 3.1, .12, "29343a", 20 if m.detail else 12)
            m.column(x, y, 161.82, .85, .3, "d9dcda", 8)
            if m.detail:
                for k in range(8):
                    a = tau*k/8
                    r = [(.8, -.12), (2.95, -.05), (2.85, .2), (.8, .2)]
                    m.quad(*[(x+d*cos(a+t), y+d*sin(a+t), 162) for d, t in r], "7f8a8f")
    for x, y, z, w, d, h, c in [(-37, 7.4, 161.9, 3.6, 1.6, 1.1, "75838c"),
                                (-29, 5.2, 161.9, 3.4, 3, 1.3, "b8bfc0"),
                                (-22, 5.2, 161.9, 3.6, 3.2, 1.5, "747d81"),
                                (-26, 3, 161.9, 1.6, 2, 1.4, "dcdfdc"),
                                (-32, 13, 159, 14, 2.6, .8, "8d989d"),
                                (-30, -2, 159, 17, 2.2, .7, "8d989d")]:
        m.box(x, y, z, w, d, h, c)
    if m.detail:
        for x in (-46.5, -44.5, -16.5, -13.5):
            m.box(x, 5.7, 156.8, .4, 19.6, .4, STEEL)


def parapet(m, path, z, h):
    for a, b in zip(path, path[1:]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, z, wall.length, .4, h, ALUMINUM, -.2)


def terraces(m):
    m.cap(BASE, 26.3, DECK)
    m.cap(MID, 49.5, DECK)
    parapet(m, [(-54.4, SOUTH), *BASE[:4], (-54.4, NORTH)], 26.3, .65)
    parapet(m, [(-48.6, SOUTH), *MID[:3], (EAST, NORTH)], 49.5, .65)
    # Plain raised roofs beside 53rd and 54th streets.
    m.box(1.2, -24.65, 26.3, 87.4, 5.3, 3.9, SPANDREL, top="b3b8b7")
    m.box(1.45, 22.5, 26.3, 87.3, 5.8, 4.8, SPANDREL, top="b3b8b7")
    for x in (33.5, 40.5):
        m.box(x, -24.4, 30.2, 2.8, 2.9, .35, ALUMINUM, top=glass("34505d"))
    # Corner planting, with open white paving along the rest of the setback.
    for x, y, w, d in [(52.5, -29.7, 11, 1.1), (57.8, -25.6, 1.1, 7),
                       (52.5, 27.7, 11, 1.1), (57.8, 23.6, 1.1, 7)]:
        m.box(x, y, 26.3, w, d, 1.15, HEDGE)
    m.tree(-51, -27.4, 26.3, 4.6)

    # Pavilion and the lower link to the tower at the surveyed roof height.
    room, link = rectangle(24.9, -.9, 34, 32.2), rectangle(5.8, 2.1, 4.2, 21)
    m.prism(room, 49.5, 54.6, glass("355766"), cap=False)
    m.prism(link, 49.5, 54.6, glass("355766"), cap=False)
    m.box(24.9, -.9, 54.6, 35.2, 33.4, .4, ALUMINUM, top="dfe0da")
    m.box(5.5, 2.1, 54.6, 3.6, 21, .4, ALUMINUM, top="dfe0da")
    m.box(24.9, -.9, 55, 32, 30.2, .12, "7d8f4c")
    for side, wall in enumerate(m.walls(room)):
        wall.row(12, 49.5, 5.1, .16, ALUMINUM)
        for j in range(12):
            if (j*7+side*5) % 12 < 3:
                wall.panel(wall.length*(j+1)/12, 49.8, wall.length/12-.3, 4.4,
                           window("547280"), .03)
    # A sheltered garden south of the tower and trees above Lexington Avenue.
    m.box(-36, -13.2, 49.5, 12.5, 7.6, .3, "78884f")
    m.box(-21, -13.2, 49.5, 16, 7.6, .14, "9a8f82")
    m.box(47.2, -.9, 49.5, .35, 30, .85, DECK)
    for y in (-12, -5, 3.5, 10.5):
        m.box(45, y, 49.5, 1.5, 1.5, .7, "a4a49b")
        m.tree(45, y, 50.2, 3.8)
    if m.detail:
        m.box(-23, -10.7, 49.64, 6, 1.6, .7, HEDGE)
        for x in (-26, -20, -16):
            m.box(x, -14.2, 49.64, 1.7, 1, .75, "66594d")
            m.box(x, -15.8, 49.64, 1.7, .6, .45, "c9c3b6")


def build(m):
    street(m)
    m.cap(BASE[::-1], 6, "555b5e")
    offices(m, BASE, 6, 26.3, 5, 0, .9)
    offices(m, MID, 26.3, 49.5, 6, 5, .9)
    offices(m, TOWER, 49.5, 149.6, 26, 11)
    crown(m)
    terraces(m)
