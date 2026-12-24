"""Seaholm Intake East Pump House · Austin, Texas.

Levels come from 2017 survey returns, less the map's 134.34 m ground here.
The lake front has four deep bays below a band of narrow steel windows.
"""
from art import glass, metal, rectangle, warm

PLACE = {'name': 'Seaholm Intake East Pump House',
 'at': [-97.7526913, 30.2652021],
 'angle': -18.04,
 'group': 'building',
 'order': 70,
 'view': [0, -1, 3.4, 19.75, 61, 13],
 'detail': 60,
 'replace': [[0, 0, 5, 5]],
 'anchor': [0, 0, 13.4]}

W, D = 13.88, 11.57            # municipal footprint
X, Y = W/2, D/2
BASE, DECK = -5.2, -.68       # deck raised 1.86 m to clear the smoothed map bank
FLOOR, SILL, HEAD = 4.18, 5.56, 8.63
ROOF, TOP = 10.76, 11.46
BAY, PIER, DEEP = 3.36, .47, 1.12


def build(m):
    concrete = "c3bcac"
    pale = "d3ccbd"
    shade = "a59f92"
    joint = "989286"
    steel = metal("59625f")
    pane = glass("35474d")
    room = warm("51534a")
    sheet = metal("a9aca6")
    body = rectangle(0, 0, W, D)

    # Foundation, recessed lower wall and the overhanging pump hall.
    m.prism(body, BASE, DECK, concrete, shade)
    m.box(0, DEEP/2, DECK, W, D-DEEP, FLOOR-DECK, concrete, top=False, bottom=False)
    m.prism(body, FLOOR, TOP, concrete, cap=False)
    m.quad((-X, -Y+DEEP, FLOOR), (X, -Y+DEEP, FLOOR), (X, -Y, FLOOR), (-X, -Y, FLOOR), shade)
    for i in range(5):
        x = (i-2)*BAY
        wide = PIER if 0 < i < 4 else (W-4*BAY)/2+PIER/2
        if i == 0:
            x = -X+wide/2
        elif i == 4:
            x = X-wide/2
        m.box(x, -Y+DEEP/2, DECK, wide, DEEP, FLOOR-DECK, pale, top=False, bottom=False)

    # Parapet, inner upstand and the low central ridge seen in the returns.
    inner = rectangle(0, 0, W-.64, D-.64)
    m.cap(body, TOP, pale, holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF-.12, inner[::-1], TOP, shade)
    a, b = inner[0], inner[2]
    for y, s in ((a[1], 1), (b[1], -1)):
        p = [(a[0], y, ROOF-.1), (b[0], y, ROOF-.1), (b[0], 0, ROOF+.1), (a[0], 0, ROOF+.1)]
        m.quad(*(p if s > 0 else p[::-1]), "a5a4a0")
    for x in (-2.5, 3):
        m.box(x, 2.5, ROOF, 1.05, 1.05, .9, metal("d5d5cf"), bottom=False)

    south, east, north, west = m.walls(body)

    def sash(w, u, lit=False):
        """A tall steel window with a blanked upper light."""
        w.panel(u, SILL, 1.14, HEAD-SILL-.58, room if lit else pane, .035)
        w.panel(u, HEAD-.58, 1.14, .58, sheet, .035)
        if not m.detail:
            return
        w.box(u, SILL-.14, 1.32, .2, .14, pale, .06)
        for d in (-.55, 0, .55):
            w.panel(u+d, SILL, .06, HEAD-SILL-.58, steel, .07)
        for k in range(1, 5):
            w.panel(u, SILL+k*.5, 1.14, .055, steel, .075)

    # Each lake window sits just west of its vertical construction joint.
    for i in range(4):
        sash(south, 1.93+BAY*i, i == 2)
    for i, u in enumerate((2.5, 5.2, 7.9)):
        sash(east, u, i == 0)
    sash(north, 1.35)
    sash(north, W-1.9, True)

    # Loading portal and staff door on the landward side.
    u = 5.0
    north.box(u, FLOOR, 4.5, .36, 4.75, shade, .18, top=pale)
    north.panel(u, FLOOR, 3.7, 4.05, pale, .39)
    north.panel(u, FLOOR, 2.6, 3.4, metal("7f898a"), .42)
    north.panel(8.55, FLOOR, 1.05, 2.15, metal("858b89"), .05)
    if m.detail:
        for k in range(1, 9):
            north.panel(u, FLOOR+k*.38, 2.6, .045, steel, .45)
        north.box(u, FLOOR+4.12, .5, .3, .34, steel, .5)

    # The driveway stands at its surveyed grade, then falls to the map's lawn.
    x0, x1, y0, y1, y2, low = -2.45, 4.5, Y, 8.7, 14.2, 1.86
    paving = "c9c2b3"
    m.quad((x0, y0, FLOOR), (x1, y0, FLOOR), (x1, y1, FLOOR), (x0, y1, FLOOR), paving)
    m.quad((x0, y1, FLOOR), (x1, y1, FLOOR), (x1, y2, low), (x0, y2, low), paving)
    m.quad((x1, y2, 0), (x0, y2, 0), (x0, y2, low), (x1, y2, low), shade)
    for x, s in ((x1, 1), (x0, -1)):
        for p in ([(x, y0, 0), (x, y1, 0), (x, y1, FLOOR), (x, y0, FLOOR)],
                  [(x, y1, 0), (x, y2, 0), (x, y2, low), (x, y1, FLOOR)]):
            m.quad(*(p if s > 0 else p[::-1]), shade)

    # Service deck, with a guard rail along the water.
    m.box(.45, -Y-.5, DECK-.9, W+2.5, 1.0, .9, pale)
    if m.detail:
        x0, x1, y = -X-.75, X+1.65, -Y-.94
        for z in (.5, 1.02):
            m.beam((x0, y, DECK+z), (x1, y, DECK+z), .03, steel, 4)
            for x in (x0, x1):
                m.beam((x, y, DECK+z), (x, -Y, DECK+z), .03, steel, 4)
        for i in range(11):
            x = x0+(x1-x0)*i/10
            m.beam((x, y, DECK), (x, y, DECK+1.02), .03, steel, 4)
        # Gate stems and guides in the four intake bays.
        for i in range(4):
            x = -X+1.95+BAY*i
            m.beam((x, -Y+DEEP-.12, DECK), (x, -Y+DEEP-.12, FLOOR), .045, steel, 4)
            m.box(x, -Y+DEEP-.17, 2.75, .34, .3, .2, steel)
        # Board-marked lifts and panel joints, broken around the windows.
        for w, cuts in ((south, [1.93+BAY*i for i in range(4)]),
                        (east, [2.5, 5.2, 7.9]), (west, [])):
            for z in (SILL-.3, HEAD+.12, HEAD+1.45):
                w.panel(w.length/2, z, w.length, .045, joint, .02)
            for k in range(4):
                s = 2.6+BAY*k if w is south else w.length*(k+.5)/4
                if all(abs(s-c) > .62 for c in cuts):
                    w.panel(s, FLOOR, .05, TOP-FLOOR, joint, .025)
    m.light(-X+1.95+BAY*2, -Y-.4, 2.2, 4.5, "ffc27a")
    m.light(X-u, Y+1, FLOOR+3.9, 6, "ffc27a")
