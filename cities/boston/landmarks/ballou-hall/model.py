"""Ballou Hall, Tufts University. +X runs along the long wall, +Y faces the academic green.

The eaves, roof deck, dormers and porch roofs follow USGS laser returns. Window
sizes, belts and columns are proportioned by eye.
"""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, shingle, window

PLACE = dict(name="Ballou Hall", at=[-71.12012897, 42.40741779], angle=-28.26,
             group="building", view=[0, 1.5, 7.2, 19.3, 56, 238], detail=60, offset=.3,
             # The survey outline sits about five metres east of the roof.
             replace=[[4.19, 2.7, 5, 5]],
             clear=[[0, 0, 34, 21.4], [0, 12.4, 10, 5], [0, -12, 10, 4]])

W, D = 31.4, 19.0          # brick walls
EAVE, ROOF, DECK = 14.6, 18.05, 18.35
EX, EY = 16.4, 10.05       # gutter line
TX, TY = 9.6, 3.55         # top of the slates

BRICK = brick("a85c4a")
DEEP = "7e3b31"
PANEL = "8b4035"
STONE = "7d6759"
WHITE = "f3eee3"
SHADE = "dcd6ca"
SLATE = shingle("6b747c")
DARK = glass("39464f")
ROOM = window("4d4a41")
NORTH = (4.4, 9.3, 13.15)
SOUTH = (5.3, 8.85, 12.6)
ENDS = (3.45, 6.9)


def occupied(side, floor, bay):
    """A few scattered rooms, identical at both levels of detail."""
    return (side*side*5+floor*floor*11+bay*bay*3+side*bay*4+floor*bay*7+2) % 13 in (0, 5, 8)


def pane(w, s, z, wide, high, fill, floor):
    """Double-hung sash. The ground floor has a shallow segmental head."""
    m = w.model
    if not m.detail:
        w.panel(s, z, wide, high, fill, .07)
        return
    f = .13
    if floor == 0:
        rise = .24
        def arc(half, base, out, tint):
            pts = [w.pt(s-half+2*half*i/6, base+rise*sin(pi*i/6)**.8, out) for i in range(7)]
            for i in range(1, 6):
                m.tri(pts[0], pts[i], pts[i+1], tint)
        w.panel(s, z-.02, wide+2*f, high-rise+f, WHITE, .06)
        arc(wide/2+f, z+high-rise+f-.02, .06, WHITE)
        w.panel(s, z+.08, wide, high-rise-.08, fill, .1)
        arc(wide/2, z+high-rise, .1, fill)
    else:
        w.panel(s, z-.02, wide+2*f, high+f, WHITE, .06)
        w.panel(s, z+.08, wide, high-.08, fill, .1)
    w.panel(s, z+high*.5, wide, .1, WHITE, .125)
    for d in (-1, 1):
        w.panel(s+d*wide/6, z+.08, .045, high-.26, WHITE, .12)
    for t in (.26, .75):
        w.panel(s, z+high*t, wide, .045, WHITE, .12)
    w.box(s, z-.2, wide+.42, .3, .18, STONE, .02)
    if floor == 1:
        w.box(s, z+high+.13, wide+.5, .22, .27, STONE, .02)
        w.box(s, z+high+.4, wide+.8, .5, .13, STONE, .02)
    elif floor == 2:
        w.box(s, z+high+.13, wide+.44, .24, .24, STONE, .02)


def entrance(w, s, side):
    """An arched light over a pair of white doors, in a deep brick reveal."""
    m = w.model
    n = 10 if m.detail else 5
    w.arch(s, .1, 2.95, 6.3, DEEP, .07, n)
    w.arch(s, .1, 2.2, 5.85, WHITE, .1, n)
    w.arch(s, 3.62, 1.84, 2.14, window("6a604a"), .13, n)
    if not m.detail:
        return
    w.box(s, 3.32, 2.46, .34, .2, WHITE, .1)
    for d in (-1, 1):
        w.panel(s+d*.47, .22, .84, 2.35, SHADE, .125)
        for z, h in ((.42, .72), (1.36, .98)):
            w.panel(s+d*.47, z, .56, h, WHITE, .14)
        w.panel(s+d*.31, 3.62, .055, 2.0, WHITE, .155)
    for z in (4.3, 4.92):
        w.panel(s, z, 1.8, .055, WHITE, .155)


def ionic(m, x, y, z, top):
    n = 14 if m.detail else 6
    h = top-z
    m.box(x, y, z, 1.06, 1.06, .16, WHITE, bottom=False)
    m.column(x, y, z+.16, .41, h-.6, WHITE, n, .345, cap=False)
    if m.detail:
        m.column(x, y, z+.16, .51, .2, SHADE, n, .45)
        for d in (-1, 1):
            m.beam((x+d*.39, y-.43, top-.36), (x+d*.39, y+.43, top-.36), .2, WHITE, 8)
            for e in (-1, 1):
                # Closed scroll ends facing the lawn and the wall.
                ring = [(x+d*.39+.2*cos(pi*i/4), y+e*.432, top-.36+.2*sin(pi*i/4)) for i in range(8)]
                for i in range(1, 7):
                    a, b, c = ring[0], ring[i], ring[i+1]
                    m.tri(a, c, b, SHADE) if e > 0 else m.tri(a, b, c, SHADE)
    m.box(x, y, top-.44, .84, .8, .3, WHITE, bottom=False)
    m.box(x, y, top-.14, 1.0, .98, .14, WHITE, bottom=False)


def porch(m, side, front, spots, parapet):
    """side is +1 for the green, -1 for the lawn. front is the cornice edge."""
    wall = D/2
    def slab(x0, x1, y0, y1, z, h, tint, top=None, bottom=True):
        m.box((x0+x1)/2, side*(y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=bottom)
    slab(-4.35, 4.35, wall-.1, front-.05, -1.2, 1.32, STONE, "b3aaa0", False)
    for i in (1, 2):
        slab(-4.35, 4.35, front-.05+.34*(i-1), front-.05+.34*i, -1.2, 1.32-.12*i, STONE, None, False)
    row = front-.95
    for x in spots:
        for s in (-1, 1):
            ionic(m, s*x, side*row, .12, 6.85)
    for s in (-1, 1):
        # Respond at the wall, with one column ahead of it on the deep side.
        slab(s*3.55-.38, s*3.55+.38, wall-.05, wall+.24, .12, 6.73, WHITE, None, False)
        if side > 0:
            ionic(m, s*3.55, side*(wall+.92), .12, 6.85)
    slab(-4.02, 4.02, wall-.05, front-.48, 6.85, .98, WHITE)
    slab(-4.2, 4.2, wall-.05, front-.3, 7.83, .2, SHADE)
    slab(-4.45, 4.45, wall-.05, front, 8.03, .34, WHITE, metal("a7a49c"))
    if m.detail:
        slab(-4.07, 4.07, wall-.05, front-.43, 7.2, .07, SHADE)
        count = 25
        for i in range(count):
            m.box(-3.95+7.9*i/(count-1), side*(front-.24), 7.87, .15, .13, .15, WHITE, top=False)
    m.light(0, side*(front-1.9), 3.1, 4.6, "ffcf8d", False)
    if not parapet:
        return
    x, y0, y1, z = 3.75, wall-.02, front-.62, 8.37
    runs = [((0, side*y1), 2*x, .24), ((-x, side*(y0+y1)/2), .24, y1-y0),
            ((x, side*(y0+y1)/2), .24, y1-y0)]
    for (a, b), w, d in runs:
        m.box(a, b, z, w, d, .2, WHITE, bottom=False)
        m.box(a, b, z+.78, w+.08, d+.08, .16, WHITE)
        if not m.detail:
            m.box(a, b, z+.2, w*.98, d*.98, .58, SHADE, top=False, bottom=False)
    if m.detail:
        for a in (-x, -1.45, 1.45, x):
            m.box(a, side*y1, z+.2, .5, .32, .58, WHITE, top=False, bottom=False)
        for i in range(27):
            a = -3.4+6.8*i/26
            if abs(abs(a)-1.45) > .32:
                m.column(a, side*y1, z+.2, .075, .58, WHITE, 6, cap=False)
        for s in (-1, 1):
            for i in range(8):
                m.column(s*x, side*(y0+.25+(y1-y0-.7)*i/7), z+.2, .075, .58, WHITE, 6, cap=False)


def chimney(m, x, y):
    base = ROOF-(max(0, abs(x)-TX, abs(y)-TY)*.53)-1.0
    m.box(x, y, base, .86, 1.28, 19.2-base, BRICK, top=False, bottom=False)
    m.box(x, y, 19.2, 1.04, 1.46, .26, BRICK)
    m.box(x, y, 19.46, 1.12, 1.54, .12, STONE)
    m.column(x, y, 19.58, .25, .3, metal("555b60"), 8)
    if m.detail:
        for k, w in enumerate(m.walls(rectangle(x, y, .86, 1.28))):
            for d in ((-.29, .29) if k % 2 else (0,)):
                w.arch(w.length/2+d, 16.75, .36, 2.1, PANEL, .02, 6)


def dormer(m, s, y):
    """Low white dormers on the short slopes, measured at 1.9 m wide."""
    x0, x1, z0, z1, z2, h = 14.75, 11.15, 15.2, 16.72, 17.1, .88
    def p(x, v, z):
        return (s*x, y+s*v, z)
    m.quad(p(x0, -h, z0), p(x0, h, z0), p(x0, h, z1), p(x0, -h, z1), WHITE)
    m.tri(p(x0, -h, z1), p(x0, h, z1), p(x0, 0, z2-.06), WHITE)
    m.tri(p(x0, h, z0), p(11.95, h, z1), p(x0, h, z1), SHADE)
    m.tri(p(x0, -h, z0), p(x0, -h, z1), p(11.95, -h, z1), SHADE)
    e, f = .98, x0+.16
    cap = metal("b7bcbc")
    m.quad(p(f, e, z1-.02), p(11.8, e, z1-.02), p(x1, 0, z2), p(f, 0, z2), cap)
    m.quad(p(11.8, -e, z1-.02), p(f, -e, z1-.02), p(f, 0, z2), p(x1, 0, z2), cap)
    w = m.wall(p(x0, -h, 0)[:2], p(x0, h, 0)[:2])
    w.panel(h, 15.55, 1.02, 1.12, DARK, .04)
    if m.detail:
        w.panel(h, 16.08, 1.02, .07, WHITE, .06)
        w.panel(h, 15.55, .05, 1.12, WHITE, .055)


def crown(m):
    """Bracketed cornice. Brick stays visible between the white modillions."""
    m.box(0, 0, 14.02, W+1.0, D+.75, .23, WHITE, top=False)
    m.box(0, 0, 14.25, 2*EX, 2*EY, EAVE-14.25, WHITE, top=False)
    for w in m.walls(rectangle(0, 0, W, D)):
        w.box(w.length/2, 13.12, w.length+.2, .2, .13, WHITE)
        if not m.detail:
            continue
        n = round(w.length/.92)
        for i in range(n+1):
            s = .16+(w.length-.32)*i/n
            w.box(s, 13.55, .24, .8, .48, WHITE, .02, False)
            w.box(s, 13.25, .2, .44, .3, WHITE, .02, False)


def roof(m):
    low, high = rectangle(0, 0, 2*EX, 2*EY), rectangle(0, 0, 2*TX, 2*TY)
    m.sides(low, EAVE, high, ROOF, SLATE)
    m.cap(high, DECK, "c3c1b9")
    for x, y, w, d in ((0, TY, 2*TX+.26, .26), (0, -TY, 2*TX+.26, .26),
                       (TX, 0, .26, 2*TY-.26), (-TX, 0, .26, 2*TY-.26)):
        m.box(x, y, ROOF-.15, w, d, 1.3, WHITE, bottom=False)
    if m.detail:
        # Pale ridge flashing seen along all four hips from above.
        for (a, b), (c, d) in zip(low, high):
            m.beam((a, b, EAVE+.01), (c, d, ROOF+.01), .09, "aeb4b6", 5)
    # Hatch house and the plant kept low behind the rim.
    m.box(4.9, 2.55, DECK, 3.1, 2.5, .95, "dedbd2")
    m.box(.85, 1.35, DECK, 2.4, 1.25, 1.1, metal("8f979b"))
    if m.detail:
        for x, y, w, d, h in ((-7.6, 1.9, 1.3, 1.1, .4), (-5.3, 1.7, 1.4, 1.2, .45),
                              (-2.7, 1.5, 1.6, 1.1, .5), (-4.4, -1.6, 1.2, 1.1, .4),
                              (2.6, -1.4, 1.3, 1.2, .5), (6.5, -1.7, 1.4, 1.1, .45),
                              (4.2, .1, .8, .8, .75)):
            m.box(x, y, DECK, w, d, h, metal("aeb3b2"), bottom=False)
        m.column(-6.9, -1.8, DECK, .5, .42, metal("4d5357"), 12)
        for y in (-.35, .35):
            m.beam((-1.8, y, DECK+.2), (7.8, y, DECK+.2), .07, metal("7c8588"), 4)
    for s in (-1, 1):
        for y in (-1.68, 1.8):
            dormer(m, s, y)
        for y in (-5.2, 5.2):
            chimney(m, s*14.8, y)
    for x in (-2.1, 2.5):
        chimney(m, x, 5.3)


def build(m):
    plan = rectangle(0, 0, W, D)
    m.prism(plan, -1.6, 14.1, BRICK, cap=False)
    m.box(0, 0, -1.6, W+.2, D+.2, 1.88, STONE, bottom=False)
    for z, h, out in ((3.68, .36, .16), (8.72, .26, .16)):
        m.box(0, 0, z, W+out, D+out, h, STONE)
    levels = ((.62, 1.98), (4.62, 2.76), (9.95, 2.5))
    for k, w in enumerate(m.walls(plan)):
        mid = w.length/2
        spots = (SOUTH, ENDS, NORTH, ENDS)[k]
        bays = sorted([-x for x in spots]+[0]+list(spots))
        for j, x in enumerate(bays):
            for f, (z, h) in enumerate(levels):
                # Arched doors rise through two storeys on three fronts.
                if x == 0 and f < 2 and k != 3:
                    continue
                fill = ROOM if occupied(k, f, j) else DARK
                wide = 1.26 if k != 1 and k != 3 else 1.16
                if x == 0 and f == 2 and k == 0:
                    # Three-part light above the lawn porch.
                    for d in (-1.02, 1.02):
                        pane(w, mid+d, z, .52, h, DARK, f)
                pane(w, mid+x, z, wide, h, fill, f)
        if k != 3:
            entrance(w, mid, k)
    # Projecting rusticated corners, broken by the two belts.
    for x in (-1, 1):
        for y in (-1, 1):
            if not m.detail:
                m.box(x*(W/2-.33), y*(D/2-.33), .28, .8, .8, 12.8, STONE, top=False, bottom=False)
                continue
            for z0, z1 in ((.3, 3.66), (4.06, 8.7), (9.0, 13.1)):
                n = round((z1-z0)/.5)
                step = (z1-z0)/n
                for i in range(n):
                    a = .98 if i % 2 else .7
                    m.box(x*(W/2+.07-a/2), y*(D/2+.07-a/2), z0+i*step+.03, a, a, step-.06, STONE)
    crown(m)
    roof(m)
    porch(m, 1, 14.3, (2.4, 3.55), False)
    porch(m, -1, 13.3, (1.8, 3.5), True)
