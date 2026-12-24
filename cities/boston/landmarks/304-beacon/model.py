"""304 Beacon Street, the eastern half of an 1871-72 brownstone pair.

The front bay, party walls and rear garage follow Boston 3D and USGS returns.
Local x runs along Beacon Street and local y runs back towards the river.
"""
from math import pi
from art import rectangle, along, ashlar, brick, shingle, metal, glass, window, warm
from architecture import steps, pillar

PLACE = dict(
    name="304 Beacon Street", at=[-71.08241667, 42.35299324], angle=19.8,
    group="building", detail=58, view=[-.4, -6, 8.6, 20.6, 60, 8],
    # The rear part is a separate survey solid. The house is one lot inside
    # a block-wide mesh, so only its own width is clipped.
    replace=[[.25, 24.2, 5.2, 11.4]],
    buildingCut=[[.04, .35, 5.28, 20.9]],
    clear=[[-1.75, -11.8, 1.9, 3.6], [.05, 10, 5.4, 40]],
)

W, E, F, R = -2.64, 2.68, -8.6, 8.5
FRONT = [(W, F), (-2, F), (-1.05, F-.95), (1.05, F-.95), (2, F), (E, F)]
CURB = [(W, F+.45), (-1.82, F+.45), (-.9, F-.5), (.9, F-.5), (1.82, F+.45), (E, F+.45)]
REAR = [(2.4, R), (2.4, 9.3), (1.45, 10.5), (-1.45, 10.5), (-2.2, 9.3), (-2.2, R)]
CORNICE, TOP, SILL, DECK = 15.7, 19., 2.35, 3.3

STONE = ashlar("9d7d6d")
DRESS = "ab8b7b"
SHADE = "745748"
IRON = "2d3033"
WOOD = "3a3a3a"
SLATE = shingle("5d666b")
ROSE = "a3605a"
RED = brick("94655a")
SAND = "b3a596"
ROOF = "70757a"
PANE = glass("4a5c69")
# Four rooms in use. The same bays are lit at both levels of detail.
LIT = {("front", 1, 2): window("76838a"), ("front", 2, 1): warm("7c8488"),
       ("rear", 1, 1): warm("737e84"), ("rear", 3, 0): window("76838a")}


def bay_window(w, s, z, width, h, paint, trim, cap=True):
    """A one-over-one sash. Fluted jambs carry a shallow incised lintel."""
    w.panel(s, z, width, h, paint, .05)
    if not w.model.detail:
        if cap:
            w.panel(s, z+h, width+.3, .26, trim, .05)
        return
    if cap:
        for side in (-1, 1):
            w.box(s+side*(width/2+.09), z-.05, .17, .1, h+.1, trim, .05)
        w.box(s, z+h, width+.42, .16, .27, trim, .08)
        w.box(s, z+h+.27, width+.54, .24, .08, trim, .1)
        w.panel(s, z+h+.08, .2, .11, SHADE, .17)
    else:
        w.box(s, z+h, width+.2, .1, .2, trim, .05)
    w.box(s, z-.13, width+.44, .26, .13, trim, .1)
    for side in (-1, 1):
        w.panel(s+side*(width/2-.03), z, .06, h, WOOD, .08)
    w.panel(s, z+h*.49, width, .07, WOOD, .08)
    w.panel(s, z+h-.07, width, .07, WOOD, .08)


def belt(m, z, h, out, paint, points=FRONT):
    """A projecting course mitred around the front, finished at the lot lines."""
    y = lambda p: -out if p[1] > F-.01 else -out*1.12
    ring = [(max(W, min(E, x*(1+out*.32))) if abs(x) < 2.1 else x, p+y((x, p)))
            for x, p in points]
    m.prism(ring+[(E, F+.2), (W, F+.2)], z, z+h, paint, bottom=True)


def dormer(m, w, s):
    z, width, h = CORNICE+.18, .74, 1.72
    w.box(s, z, width+.34, 1.05, h+.18, WOOD, -.32)
    w.panel(s, z+.14, width, h-.12, PANE, .23)
    a, b, c = (w.pt(s-width*.78, z+h+.18, .3), w.pt(s+width*.78, z+h+.18, .3),
               w.pt(s, z+h+.62, .3))
    m.tri(a, b, c, "4c4f51")
    d, e, f = (w.pt(s-width*.78, z+h+.18, -.8), w.pt(s+width*.78, z+h+.18, -.8),
               w.pt(s, z+h+.62, -.8))
    m.quad(c, f, d, a, SLATE)
    m.quad(b, e, f, c, SLATE)
    if m.detail:
        w.panel(s, z+.96, width, .07, WOOD, .26)
        for side in (-1, 1):
            w.panel(s+side*(width/2-.02), z+.14, .06, h-.12, WOOD, .26)
        w.box(s, z+h+.1, width+.62, .18, .1, "565a5c", .28)


def attic(m):
    """Steep slate follows the bay. The centre has a rose slate pattern, no dormer."""
    for i in range(5):
        a, b, c, d = FRONT[i], FRONT[i+1], CURB[i+1], CURB[i]
        m.quad((*a, CORNICE), (*b, CORNICE), (*c, TOP), (*d, TOP), SLATE)
    walls = [m.wall(a, b) for a, b in zip(FRONT, FRONT[1:])]
    dormer(m, walls[1], walls[1].length/2)
    dormer(m, walls[3], walls[3].length/2)
    if m.detail:
        def at(s, z):
            t = (z-CORNICE)/(TOP-CORNICE)
            y = (F-.95)*(1-t)+(F-.5)*t-.035
            return (s, y, z)
        for x, z in [(-.42, 16.75), (.42, 16.75), (0, 17.35), (-.42, 17.95), (.42, 17.95)]:
            m.quad(at(x, z-.29), at(x+.2, z), at(x, z+.29), at(x-.2, z), ROSE)
    ring = CURB+[(E, F+.75), (W, F+.75)]
    m.prism([(x, y-(.1 if i < 6 else 0)) for i, (x, y) in enumerate(ring)],
            TOP-.1, TOP+.1, WOOD, cap=ROOF)


def shell(m):
    base = -.55
    for i, (a, b) in enumerate(zip(FRONT, FRONT[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, base, w.length, CORNICE-base, STONE, 0)
    # The brownstone returns past the neighbors' fronts. Party walls are brick.
    turn = F+1.5
    for x, flip in ((E, False), (W, True)):
        for ring, paint in (
                ([(F, base), (turn, base), (turn, CORNICE), (F, CORNICE)], STONE),
                ([(F, CORNICE), (turn, CORNICE), (turn, TOP), (F+.45, TOP)], SLATE),
                ([(turn, base), (R, base), (R, TOP), (turn, TOP)], RED)):
            side = [(x, *q) for q in (ring[::-1] if flip else ring)]
            m.quad(*side, paint)
    back = m.wall((E, R), (W, R))
    back.panel(back.length/2, base, back.length, TOP-base, RED, 0)
    m.cap(CURB+[(E, R), (W, R)], TOP, ROOF)


def front(m):
    walls = {i: m.wall(FRONT[i], FRONT[i+1]) for i in (1, 2, 3)}
    for i, w in walls.items():
        k = i-1
        s, width = w.length/2, 1.12 if i == 2 else .7
        for floor, (z, h) in enumerate([(2.95, 2.55), (7.55, 2.6), (11.45, 2.35)]):
            if i == 1 and floor == 0:
                continue  # The entrance covers this side of the parlour bay.
            bay_window(w, s, z, width, h, LIT.get(("front", floor, k), PANE), DRESS)
        if i > 1:
            w.panel(s, .42, width, 1.22, PANE, .05)
            if m.detail:
                for j in range(5):
                    w.panel(s+width*(j/4-.5), .42, .035, 1.22, IRON, .1)
                n = 5 if i == 2 else 3
                w.box(s, 2.02, width+.36, .1, .72, DRESS, .03)
                for j in range(n):
                    w.panel(s+width*((j+.5)/n-.5), 2.13, .1, .48, SHADE, .1)
    belt(m, 1.8, .16, .1, DRESS)
    belt(m, 6.55, .3, .16, DRESS)
    belt(m, 10.75, .2, .1, DRESS)
    belt(m, 14.72, .38, .1, "3b3f42")
    belt(m, 15.1, .36, .28, "33373a")
    belt(m, 15.46, .28, .45, "4b4f50")
    if m.detail:
        for i in (1, 2, 3):
            w = walls[i]
            for j in range(round(w.length/.3)):
                w.box(w.length*(j+.5)/round(w.length/.3), 14.93, .12, .2, .17, "50565a", .17)
        belt(m, 7.12, .1, .08, DRESS)
        belt(m, 11, .1, .08, DRESS)


def entrance(m):
    """This house's half of the shared porch and flight."""
    left, right, face = W+.02, -.82, F-1.62
    mid, width = (left+right)/2, right-left
    m.box(mid, F-.36, -.55, width, .72, 6.5, STONE, bottom=False)
    w = m.wall((left, F-.72), (right, F-.72))
    s = w.length/2
    w.panel(s, SILL, 1.3, 3.16, WOOD, .03)
    for side in (-1, 1):
        w.panel(s+side*.29, SILL+.12, .5, 2.28, warm("4d4540") if side < 0 else PANE, .06)
    w.panel(s, SILL+2.54, 1.1, .5, PANE, .06)
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*.29, SILL+.12, .035, 2.28, IRON, .09)
            for j in range(1, 5):
                w.panel(s+side*.29, SILL+.12+j*.456, .5, .035, IRON, .09)
        w.box(s, SILL+3.18, 1.55, .12, .12, DRESS, .06)
    # Landing, columns and entablature reach just beyond the bay front.
    m.box(mid, (face+F-.72)/2, -.55, width, F-.72-face, SILL+.55, SHADE, bottom=False)
    pillar(m, left+.19, face+.24, SILL, 3.5, .17, DRESS, DRESS, n=10)
    m.box(right-.17, face+.24, SILL, .32, .32, 3.5, DRESS)
    y, d = (face+F)/2, F-face
    m.box(mid, y, 5.85, width, d, .48, STONE)
    m.box(mid+.05, y-.07, 6.33, width+.1, d+.14, .24, DRESS, top=ROOF)
    m.box(mid+.03, face+.1, 7.2, width, .2, .15, DRESS)
    m.box(right-.08, y, 7.2, .2, d, .15, DRESS)
    if m.detail:
        for j in range(7):
            m.column(left+.12+j*(width-.25)/6, face+.1, 6.57, .075, .63, DRESS, 6, .05, cap=False)
        for j in range(1, 5):
            m.column(right-.08, face+.1+j*.3, 6.57, .075, .63, DRESS, 6, .05, cap=False)
        porch = m.wall((left, face), (right, face))
        for j in range(12):
            porch.box((j+.5)*width/12, 6.17, .08, .1, .13, DRESS, .04)
    else:
        m.box(mid, face+.1, 6.57, width, .1, .63, DRESS, bottom=False)
    w = m.wall((left, face), (right, face))
    steps(w, width/2-.08, SILL, width-.16, 3.1, SILL-.2, "82685b", count=11, base=-.4)
    # One broad cheek and rail on the east side. The other half belongs to 306.
    x = right-.02
    a, b = face, face-3.15
    ring = [(b, -.4), (a, -.4), (a, SILL+.26), (b, .52)]
    for sign in (-1, 1):
        p = [(x+sign*.13, *q) for q in ring]
        if sign < 0:
            p.reverse()
        m.quad(*p, SHADE)
    m.quad((x-.13, b, .52), (x+.13, b, .52), (x+.13, a, SILL+.26), (x-.13, a, SILL+.26), DRESS)
    m.box(x, b-.13, -.4, .42, .42, 1.12, DRESS, bottom=False)
    if m.detail:
        m.beam((x, b, 1.22), (x, a, SILL+1.08), .035, IRON, 5)
        for j in range(9):
            t = (j+.5)/9
            z = .52+t*(SILL-.26)
            m.beam((x, b+t*(a-b), z), (x, b+t*(a-b), z+.74), .017, IRON, 4)
    m.light(mid, face+.5, 5.6, 3.6, "ffc78c")


def rooftop(m):
    # Party copings, brick stacks, hatch and the low timber roof terrace.
    for x in (W+.12, E-.12):
        m.box(x, .3, TOP, .24, 16.2, .24, "8c8580", bottom=False)
    m.box((W+E)/2, R-.1, TOP, E-W, .22, .24, "8c8580", bottom=False)
    m.box(E-.35, -5.35, TOP, .68, 1.7, 2.75, RED, bottom=False)
    m.box(E-.37, -5.35, TOP+2.75, .76, 1.82, .16, SAND)
    m.box(E-.35, -1.6, TOP, .62, 2.3, .95, RED, bottom=False, top=SAND)
    m.box(E-.6, 5.15, TOP, .95, 2.7, .5, RED, bottom=False, top=SAND)
    m.box(-1.25, .45, TOP, 1.25, 2.3, 1.02, "d5d9d7", bottom=False)
    m.box(.15, 3.35, TOP, 3.1, 5.2, .14, "8a6961", bottom=False)
    m.box(.9, -3.7, TOP, .95, .95, .3, "c1c5c2", bottom=False, top=glass("647b86"))
    if m.detail:
        for j in range(3):
            m.column(E-.35, -5.9+j*.55, TOP+2.91, .13, .42, "a4664f", 8, .1)
        for j in range(20):
            m.box(.15, .88+j*.26, TOP+.14, 3.06, .025, .012, "6c514b", bottom=False)
        m.box(-1.25, .45, TOP+1.02, 1.36, 2.42, .07, "eceeea")
        m.box(1.55, .2, TOP, .75, .75, .7, "a9afb0", bottom=False)
        m.column(1.55, .2, TOP+.7, .28, .05, IRON, 10)
        for x, y in [(-1.2, -4.3), (.1, -5.6), (1.35, 7.4)]:
            m.column(x, y, TOP, .07, .55, "b9bdbb", 7)


def rear(m):
    m.prism(REAR, -.6, 15.65, RED, cap=False)
    big = [(2.52, R), (2.52, 9.35), (1.51, 10.62), (-1.51, 10.62), (-2.32, 9.35), (-2.32, R)]
    m.prism(big, 15.65, 15.92, SAND, cap=ROOF, bottom=True)
    for i in (1, 2, 3):
        w = m.wall(REAR[i], REAR[i+1])
        for floor, z in enumerate((.65, 4.35, 8.35, 12.1)):
            if i == 3 and floor == 0:
                continue  # The connector meets this face.
            bay_window(w, w.length/2, z, 1.3 if i == 2 else .74, 1.75 if floor == 0 else 2.15,
                       LIT.get(("rear", floor, i-1), PANE), SAND, cap=False)
    top = m.wall((E, R), (W, R))
    for s in (1.45, 3.85):
        bay_window(top, s, 16.35, .9, 1.6, PANE, SAND, cap=False)
    if m.detail:
        for j in range(18):
            top.box((j+.5)*top.length/18, 18.6, .14, .16, .22, RED, .08)
        for z in (3.7, 7.7, 11.45):
            for i in range(1, 4):
                w = m.wall(REAR[i], REAR[i+1])
                w.panel(w.length/2, z, w.length, .12, SAND, .03)


def garage(m):
    """A low passage and four-car garage carry the terrace beside the alley."""
    m.box(-1.25, 14.2, -.8, 2.5, 7.8, DECK+.8, RED, bottom=False, top="92918c")
    x, y, w, d = .27, 24.2, 5.42, 12.3
    m.box(x, y, -.8, w, d, DECK+.8, RED, bottom=False, top="94928c")
    for px in (x-w/2+.09, x+w/2-.09):
        m.box(px, y, DECK, .18, d, .42, SAND, bottom=False)
    m.box(.02, 14.2, DECK, .12, 7.4, .35, SAND, bottom=False)
    # The alley half has pale boards and a tall timber screen on the east.
    m.box(x, 26.65, DECK, w-.36, 7.2, .1, "aa9a8b", bottom=False)
    m.box(x+w/2-.09, 26.5, DECK+.42, .1, 7, .8, "8d7867", bottom=False)
    door = m.wall((x+w/2, y+d/2), (x-w/2, y+d/2))
    door.panel(w/2, -.45, 4.75, 2.75, SAND, .03)
    door.panel(w/2, -.45, 4.4, 2.55, "555b5d", .06)
    door.box(w/2, DECK-.18, w, .3, .22, SAND, .06)
    if m.detail:
        for j in range(1, 5):
            door.panel(w/2, -.45+j*.51, 4.4, .035, "3d4244", .085)
        for j in range(18):
            m.box(x, 23.25+j*.4, DECK+.1, w-.4, .03, .012, "8a7b6d", bottom=False)
        rail = [(x-w/2+.1, y+d/2-.1, DECK+1.02), (x+w/2-.1, y+d/2-.1, DECK+1.02)]
        m.beam(*rail, .03, IRON, 5)
        for j in range(19):
            p = along(*rail, j/18)
            m.beam((p[0], p[1], DECK), p, .014, IRON, 4)
        # A small outdoor table and seats.
        m.box(.3, 26.9, DECK+.6, 1.5, .85, .08, "4d5256", angle=.2)
        m.box(.3, 26.9, DECK+.1, .3, .3, .5, "4d5256", bottom=False)
        for dx, dy in [(-.55, -.85), (.5, -.75), (-.5, .75), (.6, .9)]:
            m.box(.3+dx, 26.9+dy, DECK+.1, .5, .48, .42, "6f7476", bottom=False)
        for dy in (24.2, 29.4):
            m.box(-1.95, dy, DECK+.1, .55, .55, .5, "5f5b56", bottom=False)
            m.ellipsoid(-1.95, dy, DECK+.92, .4, .4, .46, "5d8150", 7, 4)
        m.light(x, y+d/2+.4, 2.5, 3.2, "ffc78c")


def build(m):
    shell(m)
    front(m)
    attic(m)
    entrance(m)
    rooftop(m)
    rear(m)
    garage(m)
