"""Hunt Library · Carnegie Mellon University, Pittsburgh.

Local axes follow the building. +Y is the lawn front, +X runs toward Baker Hall.
Heights are above the surveyed grade at the centre (294.2 m).
"""
from art import ashlar, floodlit, glass, metal, pavers, rectangle, window
from details import hip

PLACE = dict(name="Hunt Library", at=[-79.9437342, 40.4411032], angle=-15.3,
             group="building", view=[0, 2, 8, 18.75, 60, 174], detail=62,
             replace=[], anchor=[0, 0, 24])

W, D = 59.5, 34.0            # outer edge of the roof slab
RIM = 1.75                   # slab width, and the depth of the fin zone
ROOF, SOFFIT, TOP = 15.8, 17.55, 17.87
BASE = -1.0                  # below the lower western grade
FLOORS = (.3, 4.1, 8.0, 11.9, ROOF)
CANOPY = -8.45               # centre of the entrance along the front
DOORS = -8.842               # nearest fin, so the doors sit between fins

ALUMINIUM = metal("c3c8cb")
PANEL = metal("aeb5b9")
FIN = floodlit("2c4184")     # aluminium by day, washed from below at night
# The wash fades with height, so lit rooms stay readable between the fins.
WASH = ((BASE, 2.6, floodlit("4b6cd8")), (2.6, 7.4, floodlit("30488f")),
        (7.4, 12.6, floodlit("1f3066")), (12.6, SOFFIT, floodlit("17244c")))
DARK = glass("34434d")
GRANITE = ashlar("84483f")
CURB = ashlar("b39a8c")


def occupied(side, floor, bay):
    """Rooms in use at night. The same bays are lit at both detail levels."""
    if side == "front":
        runs = ({4, 5, 9, 10, 27, 28, 33}, {12, 13, 14, 17, 18, 23, 24, 30, 31, 32},
                {19, 20, 21, 26, 27, 34, 35}, {15, 16, 22, 23, 24, 28, 29, 30, 35})
    else:
        runs = ({6, 7, 21, 30}, {3, 4, 5, 16, 17, 28}, {9, 10, 22, 23, 24, 33},
                {5, 12, 13, 26, 27})
    return bay in runs[floor]


def glazed(m, w, side):
    n = 38
    pitch = w.length/n
    w.panel(w.length/2, BASE, w.length, ROOF-BASE, DARK, 0)
    for f, (low, high) in enumerate(zip(FLOORS, FLOORS[1:])):
        # Aluminium band at each floor, with slim rails around the tall pane.
        w.panel(w.length/2, high-.45, w.length, .62 if f < 3 else .45, ALUMINIUM, .1)
        for i in range(n):
            doors = side == "front" and f == 0 and abs(w.xy((i+.5)*pitch)[0]-CANOPY) < 3
            if occupied(side, f, i) and not doors:
                w.panel((i+.5)*pitch, low+.95, pitch-.5, high-low-2.05,
                        window("6d7f86"), .05)
        if m.detail:
            for z in (low+.84, high-1.1):
                w.panel(w.length/2, z, w.length, .11, ALUMINIUM, .08)
    # The open screen above the main roof has a rail and no glass.
    w.panel(w.length/2, SOFFIT-.16, w.length, .16, ALUMINIUM, .1)
    fins(m, w, n, True)


def fins(m, w, n, open_top):
    for i in range(1, n):
        s = w.length*i/n
        a, b, c, d = (w.xy(s-.06, 1.5), w.xy(s+.06, 1.5), w.xy(s+.23), w.xy(s-.23))
        for low, high, tint in WASH:
            for p, q in ((a, b), (b, c), (d, a)):
                m.quad((*p, low), (*q, low), (*q, high), (*p, high), tint)
        if open_top:
            m.quad((*c, ROOF), (*d, ROOF), (*d, SOFFIT), (*c, SOFFIT), WASH[-1][2])


def rim(m):
    outer, inner = rectangle(0, 0, W, D), rectangle(0, 0, W-2*RIM, D-2*RIM)
    for i in range(4):
        a, b, c, d = outer[i], outer[(i+1) % 4], inner[(i+1) % 4], inner[i]
        m.quad((*a, TOP), (*b, TOP), (*c, TOP), (*d, TOP), "e6e8e6")
        m.quad((*d, SOFFIT), (*c, SOFFIT), (*b, SOFFIT), (*a, SOFFIT), FIN)
        m.quad((*a, SOFFIT), (*b, SOFFIT), (*b, TOP), (*a, TOP), ALUMINIUM)
        m.quad((*c, SOFFIT), (*d, SOFFIT), (*d, TOP), (*c, TOP), ALUMINIUM)


def penthouse(m):
    body = rectangle(0, 0, 49.6, 21.6)
    m.prism(body, ROOF, 19.35, glass("3b444a"), cap=False)
    for k, w in enumerate(m.walls(body)):
        n = 17 if k % 2 == 0 else 7
        for i in range(n+1):
            w.box(min(max(w.length*i/n, .25), w.length-.25), ROOF, .5, .3, 3.55, PANEL, .15, top=False)
        if m.detail:
            for z in (16.9, 18.0, 19.0):
                w.panel(w.length/2, z, w.length, .1, PANEL, .06)
    m.box(0, 0, 19.35, 52.1, 24.1, .6, ALUMINIUM, top="b9b3a8")
    m.prism(rectangle(0, 0, 50.2, 22.2), 19.95, 20.15, "a29c92", cap=False)
    hip(m, 0, 0, 20.15, 50.2, 22.2, 1.9, "c2b9ab")
    m.box(.4, 0, 21.8, 1.7, .8, .9, "dfe0dc", bottom=False)


def entrance(m):
    # A thin canopy whose underside folds down to one red granite pier.
    y, w, d = 22.45, 6.1, 10.9
    top = rectangle(CANOPY, y, w, d)
    foot = rectangle(CANOPY, y, .9, 3.0)
    m.prism(foot, 2.75, 3.68, "a9695a", cap=False, roof=top)
    m.prism(top, 3.68, 3.9, ALUMINIUM, "cfd1ce")
    m.box(CANOPY, y, -.2, .62, 2.6, 2.98, GRANITE, top=False, bottom=False)
    m.box(CANOPY, 22.6, -.3, 8.6, 11.2, .68, pavers("c9bfae"), bottom=False)
    for side in (-1, 1):
        m.box(CANOPY+side*5.1, 23.2, -.3, .8, 7.4, .95, CURB, bottom=False)
    # Bright doors behind the pier.
    for i in range(4):
        x = DOORS + (i-1.5)*1.4737
        m.quad((x+.5, 15.32, .38), (x-.5, 15.32, .38), (x-.5, 15.32, 2.95),
               (x+.5, 15.32, 2.95), window("b9b39f"))
    m.light(CANOPY, 19, 2.4, 6.5, "ffb27a")


def build(m):
    core = rectangle(0, 0, W-2*RIM, D-2*RIM)
    south, east, north, west = m.walls(core)
    glazed(m, north, "front")
    glazed(m, south, "back")
    for w in (east, west):
        # The short ends are closed by aluminium panels between the fins.
        w.panel(w.length/2, BASE, w.length, SOFFIT-BASE, PANEL, 0)
        m.quad(w.pt(w.length, ROOF), w.pt(0, ROOF), w.pt(0, SOFFIT), w.pt(w.length, SOFFIT), PANEL)
        fins(m, w, 21, False)
    m.cap(core, ROOF, "8d857c")
    for x in (-1, 1):
        for y in (-1, 1):
            for low, high, tint in WASH:
                m.box(x*(W/2-.95), y*(D/2-.95), low, 1.6, 1.6, high-low, tint,
                      top=False, bottom=False)
    rim(m)
    penthouse(m)
    entrance(m)
    # Pools from the row of fixtures at the feet of the fins.
    for x in range(-27, 28, 9):
        for y in (-18, 18):
            m.light(x, y, .5, 5, "5f83ff")
    for y in (-12, -4, 4, 12):
        for x in (-30.8, 30.8):
            m.light(x, y, .5, 5, "5f83ff")
