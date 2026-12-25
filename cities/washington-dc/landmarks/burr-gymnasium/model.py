"""Burr Gymnasium, Howard University. White frames over a brick arena hall."""
from art import (brick, curtain, glass, metal, pavers,
                 rectangle, warm)
from architecture import steps
from details import shrub

# The hall's roof and frames are symmetric about this line.
MID = -3.35
FRAMES = [-27 + 8.36*i for i in range(8)]

PLACE = dict(
    name="Burr Gymnasium",
    at=[-77.02213927, 38.92646407],
    angle=7.4,
    group="stadium",
    order=88,
    detail=64,
    view=[1, -11, 5, 18.3, 55, -46],
    anchor=[MID, 2, 16],
    # Arena hall, practice gym, south wing, then the L-shaped lobby and east wing.
    replace=[
        [-3.35, 2.3, 41, 58],
        [-34.2, 2.1, 18.6, 55],
        [14, -53.6, 26, 10.5],
        [(1, -44), (30.6, -44), (30.6, -9.8), (41.4, -9.8), (41.4, 29.8), (18.2, 29.8),
         (18.2, -28), (1, -28)],
    ],
    # Two inventory points fall just inside the east wall. They are replanted outside.
    clear=[[40.2, 7.5, 3.2, 31]],
)

RED = brick("ad6b4c")
WHITE = "efede6"
EDGE = metal("4b4744")
ROOF = "c6c5bf"
STEEL = metal("b9c0c1")
DARK = glass("3d5361")
ROOM = warm("4b5a60")
PV = glass("26364b")


def extrude(m, points, y, y2, paint):
    """A counterclockwise x-z profile, carried north."""
    a, b = [[(x, k, z) for x, z in points] for k in (y, y2)]
    for i in range(1, len(points)-1):
        m.tri(a[0], a[i], a[i+1], paint)
        m.tri(b[0], b[i+1], b[i], paint)
    for i in range(len(points)):
        j = (i+1) % len(points)
        m.quad(a[i], b[i], b[j], a[j], paint)


def solar(m, x, x2, y, y2, z, z2=None):
    """One panel field with filtered seams. z2 follows a pitched roof."""
    z2 = z if z2 is None else z2
    m.quad((x, y, z), (x2, y, z2), (x2, y2, z2), (x, y2, z), PV)
    if not m.detail:
        return
    n, k = round((x2-x)/2.05), round((y2-y)/2.05)
    for i in range(n+1):
        t = i/n
        u, h = x+(x2-x)*t, z+(z2-z)*t+.05
        m.wire((u, y, h), (u, y2, h), .035, "8e9ba6")
    for j in range(k+1):
        v = y+(y2-y)*j/k
        m.wire((x, v, z+.05), (x2, v, z2+.05), .035, "8e9ba6")


def fans(m, x, y, z, w, d, nx, ny):
    m.box(x, y, z, w, d, 1.5, STEEL, bottom=False)
    if m.detail:
        for i in range(nx):
            for j in range(ny):
                m.column(x+w*((i+.5)/nx-.5), y+d*((j+.5)/ny-.5), z+1.5,
                         min(w/nx, d/ny)*.4, .12, "4d565b", 8)


def coping(m, plan, z):
    """Dark metal roof edge."""
    for w in m.walls(plan):
        w.box(w.length/2, z-.12, w.length+.16, .3, .36, EDGE)


def ribbon(w, a, b, z, h, n, lights, frame=STEEL):
    """Dark panes in one run, with the same occupied rooms at both scales."""
    w.panel((a+b)/2, z, b-a, h, DARK, .06)
    step = (b-a)/n
    for i in lights:
        w.panel(a+step*(i+.5), z, step, h, ROOM, .1)
    if w.model.detail:
        for i in range(n+1):
            w.panel(a+step*i, z, .11, h, frame, .15)
        for v in (z, z+h):
            w.panel((a+b)/2, v-.06, b-a, .12, frame, .18)


def hall(m):
    m.box(MID, 2.25, -2, 40.1, 58.3, 14.8, RED, top=False, bottom=False)
    extrude(m, [(MID-21.05, 12.75), (MID+21.05, 12.75), (MID+21.05, 13.55),
                (MID, 14.55), (MID-21.05, 13.55)], -27.4, 31.9, WHITE)
    for a, b in ((MID-18.4, MID-.65), (MID+.65, MID+18.4)):
        def pitch(x):
            return 14.64-abs(x-MID)/21.05
        solar(m, a, b, -25.3, 29.8, pitch(a), pitch(b))
    for s in (-1, 1):
        # The frames widen as they rise and stand above the eaves.
        leg = [(19.95, 5), (21.3, 5), (21.95, 13.4), (19.95, 13.4)]
        head = [(17, 13.5), (21.95, 13.4), (22.1, 15.37)]
        for y in FRAMES:
            for shape in (leg, head):
                ring = [(MID+s*d, z) for d, z in shape]
                extrude(m, ring if s > 0 else ring[::-1], y-.3, y+.3, WHITE)
        side = [(MID+20.05, -27), (MID+20.05, 31.5)]
        if s < 0:
            side = [(MID-20.05, 31.5), (MID-20.05, -27)]
        w = m.wall(*side)
        for i in range(7):
            c = 8.36*(i+.5)
            k = i if s > 0 else 6-i
            ribbon(w, c-3.88, c+3.88, 7.35, 2.75, 4,
                   {1: (0, 2), 4: (1,), 5: (3,)}.get(k, ()) if s > 0 else {2: (1,), 5: (0, 2)}.get(k, ()))
            w.panel(c, 10.16, 7.76, 2.5, metal("858b8c"), .08)
            if m.detail:
                for j in range(5):
                    w.panel(c, 10.45+j*.46, 7.76, .13, "666d70", .13)
    # Pierced brick panels fill the two end walls between the frames.
    for a, b in (((MID-20.05, -26.9), (MID+20.05, -26.9)),
                 ((MID+20.05, 31.4), (MID-20.05, 31.4))):
        w = m.wall(a, b)
        w.panel(20.05, 6.5, 38.2, 5.9, brick("a26345"), .05)
        if m.detail:
            for i in range(38):
                for j in range(6):
                    w.panel(1.55+i, 7+j*.93, .34, .34, "70432f", .09)
    north = m.wall((MID+20.05, 31.4), (MID-20.05, 31.4))
    for c in (8.6, 33.6):
        north.box(c, 2.9, 5, 1.6, .28, WHITE, .8)
        north.panel(c, -.4, 3.6, 3.1, DARK, .08)
        if m.detail:
            for k in (-1.8, 0, 1.8):
                north.panel(c+k, -.4, .12, 3.1, STEEL, .13)
            m.light(*north.pt(c, 2.7, 1), 4, "ffdca8")


def practice_gym(m):
    plan = rectangle(-34.1, 2.1, 19.4, 56.2)
    m.prism(plan, -2.4, 6.3, RED, ROOF)
    coping(m, plan, 6.3)
    south, _, north, west = m.walls(plan)
    # Clerestory over solid brick. The low shop on the avenue covers its north end.
    ribbon(west, 18.2, 55.2, 4.15, 1.7, 18, (3, 4, 9, 14))
    ribbon(south, 1, 18.4, 4.15, 1.7, 9, (6,))
    ribbon(north, 1, 18.4, 4.15, 1.7, 9, (2,))
    if m.detail:
        for i in range(7):
            west.box(18.2+i*6.17, -1.4, .55, .3, 5.4, RED, .1)
    solar(m, -41.8, -32.4, -24.2, 28.6, 6.72)
    solar(m, -32.4, -29.6, -24.2, 9.4, 6.72)
    fans(m, -28.6, 17, 6.3, 2.3, 13, 2, 9)


def east_wing(m):
    plan = rectangle(29.3, 10.35, 24.9, 39.9)
    m.prism(plan, -2.6, 5.45, RED, ROOF)
    coping(m, plan, 5.45)
    _, east, north, _ = m.walls(plan)
    for w, n, lights in ((east, 8, (2, 6)), (north, 5, (1,))):
        step = w.length/n
        for i in range(n):
            c = step*(i+.5)
            ribbon(w, c-1.55, c+1.55, 2.95, 1.45, 2, (0,) if i in lights else ())
    solar(m, 20.4, 28, -8, 28.8, 5.9)
    solar(m, 30.5, 38.7, -8, 28.8, 5.9)
    for y in (1, 8.6, 16.6):
        m.box(29.25, y, 5.45, 1.8, 2.3, 1.35, STEEL, bottom=False)


def lobby(m):
    m.box(7.6, -37.5, -2.2, 18.8, 20.8, 7.5, RED, top=ROOF, bottom=False)
    # Glass front, set three metres behind the edge of the long canopy.
    m.box(22.6, -28.7, -2.2, 11.2, 38, 7.3, RED, top=False, bottom=False)
    front = m.wall((28.2, -47.7), (28.2, -9.7))
    front.panel(19, 1.05, 38, 3.75, curtain("5f7f8c"), .06)
    front.panel(3.9, 0, 7.6, 1.05, curtain("5f7f8c"), .06)
    front.panel(19, 3.12, 38, .16, STEEL, .13)
    if m.detail:
        for i in range(20):
            front.panel(2*i, 1.05, .13, 3.75, STEEL, .16)
        for c in (3.8, 21, 25, 29):
            for k in (-1.35, 0, 1.35):
                base = 0 if c < 6 else 1.05
                front.panel(c+k, base, .1, 3.05-base, WHITE, .2)
            front.panel(c, 2.95 if c > 6 else 2.35, 2.8, .13, WHITE, .2)
    roof = [(17, -47.7), (31.2, -47.7), (31.2, -9.7), (17, -9.7)]
    m.prism(roof, 4.8, 5.3, WHITE, ROOF, bottom=True)
    m.wall(roof[1], roof[2]).box(19, 5.05, 38, .22, .4, EDGE)
    m.wall(roof[0], roof[1]).box(7.1, 5.05, 14.2, .2, .4, EDGE)
    # Lower freestanding slab marks the way in from Sixth Street.
    m.box(32, -44.7, 3.15, 7.4, 5.8, .3, WHITE)
    m.box(33.1, -44.7, -.8, .55, 1.25, 3.95, WHITE, top=False, bottom=False)
    for y in (-34, -24.5, -15):
        m.light(30.6, y, 1.9, 2.7, "ffe0b0")
    # Plant room, water-heating collectors and chillers.
    m.box(18, -35.6, 5.2, 13.2, 9.6, 2.35, "bfbeb8", top="d2d1cb", bottom=False)
    for i in range(7 if m.detail else 1):
        x, w = (12.3+1.9*i, 1.72) if m.detail else (18, 13.2)
        a, b = x-w/2, x+w/2
        m.quad((a, -32.6, 7.75), (b, -32.6, 7.75), (b, -31, 9.6), (a, -31, 9.6), PV)
        m.quad((b, -31, 7.6), (a, -31, 7.6), (a, -31, 9.6), (b, -31, 9.6), STEEL)
    fans(m, 8.4, -39.2, 5.3, 2.7, 6, 2, 5)
    m.box(4.2, -42.6, 5.3, 3.6, 2.4, 1.7, "dadad5", bottom=False)
    solar(m, 21.6, 27.8, -25.2, -11.2, 5.75)


def south_wing(m):
    plan = rectangle(14.35, -53.7, 28.3, 11.9)
    m.prism(plan, -2.6, 8.15, RED, ROOF)
    m.box(5.4, -46.2, -2.2, 13.2, 3.2, 10.35, RED, top=ROOF, bottom=False)
    coping(m, plan, 8.15)
    south, east, _, west = m.walls(plan)
    east.panel(5.95, 3.95, 11.9, .09, "c79477", .05)
    # Two bands of classroom windows below open metal sunshades.
    for z, lights in ((1.2, (2, 8, 9)), (4.95, (4, 5, 11))):
        ribbon(south, 1.6, 26.9, z, 2.25, 14, lights)
        south.box(14.25, z+2.5, 25.9, .1, .14, STEEL, 1.35)
        if m.detail:
            for d in (.28, .64, 1):
                south.box(14.25, z+2.52, 25.9, .07, .08, STEEL, d)
            for i in range(15):
                south.box(1.6+25.3*i/14, z+2.5, .08, 1.4, .1, STEEL, .7)
    if m.detail:
        for i in range(0, 15, 2):
            south.box(1.6+25.3*i/14, .3, .09, .1, 7, STEEL, .3)
    ribbon(west, 2, 9.8, 4.95, 2, 4, (1,))
    solar(m, 7.6, 26.8, -57.8, -52.8, 8.6)
    solar(m, 3.4, 26.8, -52.8, -50.6, 8.6)


def grounds(m):
    # Red-tiled terrace beside the glass front, one flight above the plaza.
    tile, pale = pavers("b98274"), "ddd6c8"
    m.box(36.2, -19.8, -1.9, 10, 19.9, 2.95, RED, top=tile, bottom=False)
    m.box(29.7, -25.2, -1.9, 3, 30.8, 2.95, RED, top=pale, bottom=False)
    m.box(33.6, -35.2, -1.9, 4.8, 10.9, 2.95, RED, top=pale, bottom=False)
    flight = m.wall((28.2, -40.6), (36, -40.6))
    steps(flight, 3.9, 1.05, 7.8, 2.1, 1.05, "cf8f86", count=7, base=-1.6)
    # Cheek wall beside the flight.
    m.box(36.2, -40.7, -1.6, .45, 5, 3.3, RED, top="cbbfae", bottom=False)
    m.box(41.05, -19.8, 1, .4, 19.9, .5, RED, top="cbbfae", bottom=False)
    # Brick planter and hedge under the blank east wall.
    m.box(29.7, -53.6, -1.8, 2.3, 10.6, 2.5, RED, top="6b5842", bottom=False)
    m.box(29.6, -51.4, .7, 1.6, 5.8, 1.15, "4f7a45", bottom=False)
    if m.detail:
        for i in range(5):
            shrub(m, 29.9, -58.1+.85*i, .7, .52, "b9b341", 7)
        for x in (30.2, 34):
            m.rail([(x, -42.8, .95), (x, -40.6, 2), (x, -39.9, 2)], .04, STEEL, 4)
            m.beam((x, -42.6, 0), (x, -42.6, 1.05), .04, STEEL, 4)
            m.beam((x, -40.2, 1.05), (x, -40.2, 2), .04, STEEL, 4)
        m.rail([(35.85, -30, 2), (35.85, -40.2, 2)], .04, STEEL, 4)
        for i in range(7):
            m.beam((35.85, -30-1.7*i, 1.05), (35.85, -30-1.7*i, 2), .035, STEEL, 4)
        with m.drape():
            for i in range(9):
                m.column(32+2.1*i, -61.3, .05, .15, .95, "8f9594", 6)
    with m.drape():
        m.tree(44.6, -5, 0, 7.5, "Prunus serrulata")
        m.tree(44.3, 21.5, 0, 8.5, "Acer rubrum")


def build(m):
    hall(m)
    practice_gym(m)
    east_wing(m)
    lobby(m)
    south_wing(m)
    grounds(m)
