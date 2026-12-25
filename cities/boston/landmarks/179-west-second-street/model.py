"""179 West Second Street. The southeast half of a pair of 2015 townhouses.

Local +X runs southeast along the sidewalk, +Y faces West Second Street.
The party wall with 177 is on the -X side.
"""
from art import glass, warm, metal, edges

W, E, S, N = -3.64, 3.62, -5.1, 5.12
DECK, TOP, LEDGE = 10.0, 11.0, 9.55
BACK = -4.83      # the rear parapet stands in from the wall below
T = .26           # parapet thickness

PLACE = dict(name="179 West Second Street", at=[-71.0516535, 42.3415199], angle=-41.42,
             group="building", view=[0, 0, 5.2, 20.35, 57, -112], detail=52,
             replace=[[0, 0, 6.4, 9.4]])

PANEL = "c2beb4"
BASE = "5d6266"
JOINT = "a5a29a"
COPING = "b9bab6"
FRAME = metal("343b40")
DARK = glass("4b6270")
ROOM = warm("65717a")


def ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def opening(m, w, s, z, width, height, panes=1, on=()):
    """A flush, dark-framed window. The same rooms stay lit at a distance."""
    w.panel(s, z, width, height, FRAME, .05)
    rim = .07
    pane = (width-rim*(panes+1))/panes
    for i in range(panes):
        at = s-width/2+rim+pane/2+i*(pane+rim)
        w.panel(at, z+rim, pane, height-2*rim, ROOM if i in on else DARK, .09)
    if m.detail:
        w.box(s, z-.09, width+.14, .16, .08, COPING, .07)


def shell(m):
    lower, upper = ring(W, S, E, N), ring(W, BACK, E, N)
    inner = ring(W+T, BACK+T, E-T, N-T)
    m.prism(lower, -.45, LEDGE, PANEL, cap=False)
    m.quad((W, S, LEDGE), (E, S, LEDGE), (E, BACK, LEDGE), (W, BACK, LEDGE), COPING)
    m.prism(upper, LEDGE, TOP, PANEL, cap=False)
    m.cap(upper, TOP, COPING, holes=[inner[::-1]])
    for a, b in edges(inner[::-1]):
        m.quad((*a, DECK), (*b, DECK), (*b, TOP), (*a, TOP), PANEL)
    m.cap(inner, DECK, "a9adab")


def roof(m):
    # Darker service strip, then two shallow beds in a pale surround.
    m.box(0, -4.27, DECK, 6.7, .5, .05, "777d7e", bottom=False)
    m.box(-.02, -2.6, DECK, 6.5, 2.72, .10, "dcdcd4", bottom=False)
    for x in (-1.55, 1.5):
        m.box(x, -2.6, DECK+.10, 2.25, 1.82, .07, "71724f", bottom=False)
    # Glazed stair hatch beside the outside wall.
    m.box(2.2, .1, DECK, 2.2, 2.4, .22, COPING, bottom=False)
    m.box(2.2, .1, DECK+.22, 2.06, 2.26, .74, DARK, top=False, bottom=False)
    m.box(2.2, .1, DECK+.96, 2.2, 2.4, .09, COPING, bottom=False)
    m.box(2.2, .1, DECK+1.05, 1.92, 2.12, .05, DARK, bottom=False)
    # Rooftop condenser.
    m.box(2.55, 1.94, DECK+.1, 1.35, .82, 1.03, "e3e3dd")
    if m.detail:
        m.box(2.2, .1, DECK+1.10, .07, 2.12, .03, COPING, bottom=False)
        for x in (1.14, 3.26):
            for y in (-1.06, 1.26):
                m.box(x, y, DECK+.22, .1, .1, .74, COPING, top=False, bottom=False)
        m.column(2.55, 1.94, DECK+1.13, .33, .025, "6e7576", 14)
        for x in (2.0, 3.1):
            m.box(x, 1.94, DECK, .1, .74, .1, FRAME, bottom=False)
        for i in range(9):
            m.box(-1.55+3.05*(i % 2)+(-.75+.37*(i//2)), -2.6+(.52 if i % 3 else -.46),
                  DECK+.17, .34, .3, .09+.03*(i % 3), "63704a", .4*i, bottom=False)


def street(m, w):
    # s=0 is the outside corner. The door is on the party-wall side.
    w.box(w.length/2, -.45, w.length+.06, .08, 3.45, BASE, .04)
    w.panel(2.25, .06, 2.75, 2.35, FRAME, .125)
    w.panel(2.25, .06, 2.55, 2.22, "8b9294", .165)
    w.panel(5.72, .08, 1.5, 2.6, FRAME, .125)
    w.panel(5.5, .14, .92, 2.2, "76543d", .165)
    w.panel(6.2, .14, .3, 2.2, DARK, .165)
    opening(m, w, 2.45, 3.36, 3.5, 2.55, 3, (0, 1))
    opening(m, w, 5.72, 3.36, 1.5, 2.55, 1)
    opening(m, w, 2.45, 7.05, 2.5, 1.75, 2, ())
    opening(m, w, 5.72, 7.05, 1.5, 1.75, 1, (0,))
    if m.detail:
        for i in range(1, 4):
            w.panel(2.25, .06+i*.555, 2.55, .035, "5f6769", .2)
        w.box(5.82, 0, 1.45, .5, .07, "b8b3a7", .3)
        w.box(5.72, 2.74, 1.7, .55, .08, FRAME, .3)
        w.box(4.35, 1.85, .11, .12, .34, FRAME, .14)
        m.light(*w.pt(4.35, 1.95, .5), 2.6, "ffc583")
        w.box(5.89, 1.0, .04, .05, .5, COPING, .19)


def garden(m, w):
    opening(m, w, 2.1, .72, 2.4, 2.15, 2)
    opening(m, w, 5.5, 1.25, 1.2, 1.35)
    opening(m, w, 2.1, 4.05, 1.8, 1.65, 2, (1,))
    opening(m, w, 5.4, 4.05, 1.4, 1.65)
    opening(m, w, 2.1, 7.05, 1.4, 1.65)
    opening(m, w, 5.4, 7.05, 1.4, 1.65, 1, (0,))


def side(m, w):
    # A restrained layout for the open side beside the parking lot.
    opening(m, w, 7.75, 4.2, .75, 1.5)
    opening(m, w, 7.75, 7.2, .75, 1.5)
    opening(m, w, 2.6, 7.2, .75, 1.5, 1, (0,))


def joints(m, walls):
    for i, w in enumerate(walls[:3]):
        for z in (3.05, 6.35, 9.5) if i else (3.05, 6.35):
            w.panel(w.length/2, z, w.length, .055, JOINT, .035)
    rear, east, front = walls[:3]
    for w, places in ((rear, (3.9,)), (east, (2.05, 5.1, 8.35)), (front, (4.6,))):
        for s in places:
            w.panel(s, 3.1 if w is front else .1, .055, 9.3 if w is not front else 6.35, JOINT, .035)
    # A drip edge under the pale parapet cap.
    front.box(front.length/2, TOP-.11, front.length+.08, .06, .11, COPING, .03)
    east.box(east.length/2+.13, TOP-.11, east.length-.27, .06, .11, COPING, .03)
    rear.box(.18, .55, .09, .09, 8.9, COPING, .06)


def build(m):
    shell(m)
    walls = m.walls(ring(W, S, E, N))
    garden(m, walls[0])
    side(m, walls[1])
    street(m, walls[2])
    roof(m)
    if m.detail:
        joints(m, walls)
