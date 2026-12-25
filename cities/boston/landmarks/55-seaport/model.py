"""55 Seaport Boulevard. Four floors of dark metal panels and long windows.

Lidar gives the outer walls, roof, parapet and rooftop units. Local +Y faces
Seaport Boulevard and +X faces Farnsworth Street. Zero is the front sidewalk.
"""
from art import glass, metal, warm, window

PLACE = dict(name="55 Seaport", at=[-71.04785895, 42.3525833], angle=-31.84,
             group="tower", view=[0, 0, 8, 19.2, 38, 243], detail=40,
             replace=[[0, 0, 14, 8]])

X, Y = 13.05, 7.6
ROOF, TOP = 16.75, 17.57
PIER = 1.15
SKIN = metal("6a6d70")
PANEL = metal("777a7d")
TRIM = metal("3d3f42")
JOINT = "55585b"
STONE = "3c3d3f"
PANE = glass("5f6b70")
ROOM = window("8d9385")
CAFE = warm("978a74")
MEMBRANE = "a3a6a5"

# Bottom, height. The second floor belongs to the cafe and is the tallest.
FLOORS = ((5.2, 3.15), (9.3, 2.75), (13.1, 2.75))
# One mark per pane, seen from the street and read left to right.
SEAPORT = ("cc.c-.ccc.cc.cc.", ".cc....cc......c", "..r......rr.....", "rr......r....r..")
FARNSWORTH = ("ccc..-cc", "..c..cc.", ".rr.....", ".....rr.")


def panes(m, wall, start, width, z, h, marks):
    """Four panes. Equal neighbours share one face, at both levels."""
    step, i = width/4, 0
    paint = {".": PANE, "c": CAFE, "r": ROOM, "-": glass("2c3a42")}
    while i < 4:
        j = i+1
        while j < 4 and marks[j] == marks[i]:
            j += 1
        wall.panel(start+step*(i+j)/2, z, step*(j-i), h, paint[marks[i]], .03)
        i = j


def front(m, wall, first, last, bays, rows):
    pitch = (last-first)/bays
    gap = .36
    for b in range(bays):
        s, w = first+b*pitch+gap/2, pitch-gap
        mid = s+w/2
        for (z, h), row in zip(((.62, 2.83),)+FLOORS, rows):
            panes(m, wall, s, w, z, h, row[4*b:4*b+4])
            if not m.detail:
                continue
            street = z < 1
            for i in range(5):
                wall.box(s+w*i/4, z, .1, .13, h, TRIM, .065)
            wall.box(mid, z-.06, w+.1, .16, .1, TRIM, .08)
            wall.box(mid, z+h-.04, w+.1, .14, .1, TRIM, .07)
            # A sunshade divides each window from its shallow transom.
            wall.box(mid, z+h*(1 if street else .78), w+.1, .56, .1, TRIM, .28)
        if m.detail:
            for z, h in ((3.66, 1.42), (8.45, .73), (12.15, .83), (16.0, TOP-16.05)):
                for side in (-1, 1):
                    wall.panel(mid+side*w/4, z, w/2-.07, h, PANEL, .03)
            wall.panel(mid, 4.34, w, .07, JOINT, .05)
        else:
            # The shades read as one dark line per floor from far away.
            for z, h in FLOORS:
                wall.panel(mid, z+h*.76, w, .16, TRIM, .09)
    for b in range(bays+1):
        s = min(max(first+b*pitch, .15), wall.length-.15)
        if b in (0, bays) and (s < .5 or s > wall.length-.5):
            wall.box(s, 0, .3, .1, TOP, TRIM, .05)
        else:
            wall.box(s, 0, .26, .26, TOP+.03, TRIM, .11)


def plain(m, wall):
    """The alley and party walls. Panel seams only, since no view shows more."""
    if not m.detail:
        return
    for z in (4.4, 8.7, 12.5, 16.1):
        wall.panel(wall.length/2, z, wall.length, .07, JOINT, .03)
    n = round(wall.length/6.4)
    for i in range(1, n):
        wall.panel(wall.length*i/n, 0, .07, TOP, JOINT, .045)


def duct(m, path):
    for (x, y), (u, v) in zip(path, path[1:]):
        m.box((x+u)/2, (y+v)/2, ROOF+.62, abs(u-x)+.72, abs(v-y)+.72, .95,
              metal("9fa4a5"), bottom=False)


def roof(m, ring):
    t = .4
    inner = [(x-(t if x > 0 else -t), y-(t if y > 0 else -t)) for x, y in ring]
    m.cap(inner, ROOF, MEMBRANE)
    m.cap(ring, TOP, metal("7b8085"), holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "b0b2b0")
    # Long air handler and the darker plant beside it.
    m.box(-5.4, -1.35, ROOF, 8.7, 3.45, 2.15, metal("979c9e"), top="acafae", bottom=False)
    m.box(1.2, -1.0, ROOF, 3.7, 3.9, 1.65, metal("6d7479"), top="858b8e", bottom=False)
    m.box(-4.9, 2.7, ROOF, 2.0, 2.5, 1.7, metal("8f9699"), bottom=False)
    m.box(6.7, 2.4, ROOF, 1.9, 2.1, 1.7, metal("858c90"), bottom=False)
    if not m.detail:
        return
    m.box(-5.4, -1.35, ROOF+2.15, 8.2, .12, .06, "959999", bottom=False)
    for i in range(4):
        m.box(-8.6+2.1*i, .43, ROOF+.35, 1.6, .1, 1.45, "8f9699")
    duct(m, [(-5.4, -3.2), (-5.4, -5.9)])
    duct(m, [(-3.5, -3.2), (-3.5, -4.35), (-3.5, -6.1), (-1.6, -6.1)])
    duct(m, [(-1.3, -3.2), (-1.3, -4.9), (.1, -4.9), (.1, -3.1)])
    for x, y in ((1.6, .4), (2.5, .4), (1.6, -.5), (2.5, -.5)):
        m.column(x, y, ROOF+1.65, .38, .1, "454b4f", 12)
    for x, y, w, d, h in ((-2.0, 3.0, 1.0, .9, 1.1), (-.4, 2.8, 1.0, .9, 1.1),
                          (1.3, 2.9, 1.0, .9, 1.1), (5.1, 2.0, .7, 1.2, 1.3),
                          (6.9, 4.0, 1.1, .7, 1.2)):
        m.box(x, y, ROOF, w, d, h, metal("9aa1a3"), bottom=False)


def build(m):
    ring = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    m.prism(ring, -1.3, TOP, SKIN, cap=False)
    south, east, north, west = m.walls(ring)
    front(m, north, PIER, north.length-.15, 4, SEAPORT)
    front(m, east, .15, east.length-PIER, 2, FARNSWORTH)
    plain(m, south)
    plain(m, west)
    roof(m, ring)
    for wall, s in ((north, PIER/2), (east, east.length-PIER/2)):
        if m.detail:
            for z in (3.6, 8.4, 12.15, 16.0):
                wall.panel(s, z, PIER-.2, .07, JOINT, .03)
    if m.detail:
        for wall in (north, east):
            wall.box(wall.length/2, -1.3, wall.length, .16, 1.75, STONE, .06)
        # Low warm pools from the cafe windows and the two doors.
        for x in (9.6, 3.2, -4.5):
            m.light(x, Y+1.0, 3.2, 4.2, "ffc98a")
        m.light(X+1.0, 3.6, 3.2, 4.2, "ffc98a")
