"""A brick Greek Revival temple front with a recessed Doric porch."""
from math import cos, sin, tau
from art import brick, glass, leaf, metal, window

PLACE = dict(name="Wunsch Building", at=[-73.9848691, 40.6943226], angle=-2.2,
             group="building", order=160, detail=52,
             view=[-7, 0, 6.2, 20.1, 60, 80], anchor=[0, 0, 14.6],
             replace=[[0, .9, 9, 9]])

# Local x runs from the Bridge Street front to the rear, y to the north.
FRONT, PORCH, REAR, HALF = -11.45, -8.2, 11.75, 8.55
FLOOR, SPRING, EAVE = 2.2, 9.1, 10.85
RIDGE, PITCH, OVER = 13.93, .278, 9.15
OPEN = 3.55

BRICK = brick("bb7762")
SIDE = brick("b17a62")
STONE = "84625a"
WOOD = "604740"
DOOR = "49332f"
WHITE = "e6e6e1"
ROOF = "b9bab5"
DARK = glass("35434b")
LIT = window("f3bd78")


def block(m, x1, x2, y1, y2, z, top, tint, cap=None):
    m.box((x1+x2)/2, (y1+y2)/2, z, x2-x1, y2-y1, top-z, tint, top=cap)


def gable(m, x, facing, y, base, peak, tint):
    """An upright triangle. 'facing' is -1 toward Bridge Street."""
    a, b, c = (x, y, base), (x, -y, base), (x, 0, peak)
    m.tri(*((a, b, c) if facing < 0 else (b, a, c)), tint)


def roof(m):
    """Two planes with a deep white rake, on an open soffit."""
    def z(y):
        return RIDGE-PITCH*abs(y)
    a, b, t = -12.2, 12.15, .62
    for s in (-1, 1):
        y = OVER*s
        top = [(a, 0, z(0)), (a, y, z(y)), (b, y, z(y)), (b, 0, z(0))]
        low = [(p, q, r-t) for p, q, r in top]
        if s > 0:
            top, low = top[::-1], low[::-1]
        m.quad(*top, ROOF)
        m.quad(*low[::-1], WHITE)
        for i in (0, 1, 2):
            # Leave the shared ridge edge open.
            j = i if s < 0 else (3-i-1)
            u, v = (j, j+1)
            m.quad(low[u], low[v], top[v], top[u], WHITE)


def hood(m, x, y, z, width, depth, rise, tint):
    """Low triangular pediment over an opening facing the street."""
    block(m, x-depth, x, y-width/2, y+width/2, z, z+.2, tint)
    h = width/2
    a, b, c = (x-depth, y+h, z+.2), (x-depth, y-h, z+.2), (x-depth, y, z+.2+rise)
    m.tri(a, b, c, tint)
    m.quad(b, (x, y-h, z+.2), (x, y, z+.2+rise), c, tint)
    m.quad((x, y+h, z+.2), a, c, (x, y, z+.2+rise), tint)


def tall_window(m, y, rooms):
    """Double-height front sash in a stone surround, on consoles."""
    x, z, w, h = FRONT, 3.15, 1.4, 4.3
    for s in (-1, 1):
        block(m, x-.13, x, y+s*.87-.17, y+s*.87+.17, z, z+h, STONE)
    block(m, x-.13, x, y-1.04, y+1.04, z+h, z+h+.36, STONE)
    block(m, x-.24, x, y-1.22, y+1.22, z-.24, z, STONE)
    hood(m, x, y, z+h+.36, 2.62, .32, .27, STONE)
    pane = m.wall((x, y+w/2), (x, y-w/2))
    for i, tint in enumerate(rooms):
        pane.panel(w/2, z+i*h/3, w, h/3, tint, .035)
    if m.detail:
        for s in (-1, 1):
            block(m, x-.26, x, y+s*1.17-.11, y+s*1.17+.11, z+h-.28, z+h+.36, STONE)
            block(m, x-.18, x, y+s*.9-.13, y+s*.9+.13, z-.42, z-.24, STONE)
        for i in range(1, 4):
            pane.panel(i*w/4, z, .035, h, WOOD, .06)
        for i in range(1, 9):
            pane.panel(w/2, z+i*h/9-.02, w, .09 if i % 3 == 0 else .035, WOOD, .066)


def doorway(m, x, y, width, height):
    """Paired panel doors with a wooden architrave and small pediment."""
    for s in (-1, 1):
        q = y+s*(width/2+.12)
        block(m, x-.14, x, q-.12, q+.12, FLOOR, FLOOR+height, WOOD)
    block(m, x-.14, x, y-width/2-.24, y+width/2+.24, FLOOR+height, FLOOR+height+.32, WOOD)
    hood(m, x, y, FLOOR+height+.32, width+.78, .28, .12*width+.14, WOOD)
    leafs = m.wall((x, y+width/2), (x, y-width/2))
    leafs.panel(width/2, FLOOR, width, height, DOOR, .04)
    if m.detail:
        leafs.panel(width/2, FLOOR, .045, height, "30211f", .06)
        for c in (.25, .75):
            for low, size in ((.08, .28), (.42, .08), (.56, .37)):
                leafs.panel(width*c, FLOOR+low*height, width*.29, size*height, "5b423b", .06)


def column(m, y):
    x, r, upper = -11.05, .47, .385
    block(m, x-.56, x+.56, y-.56, y+.56, SPRING-.2, SPRING, WOOD)
    m.column(x, y, SPRING-.44, upper, .24, WOOD, 16 if m.detail else 10, upper=.54, cap=False)
    if m.detail:
        def ring(size):
            return [(x+size*(1 if i % 2 else .9)*cos(tau*i/32),
                     y+size*(1 if i % 2 else .9)*sin(tau*i/32)) for i in range(32)]
        m.prism(ring(r), FLOOR, SPRING-.44, WOOD, cap=False, roof=ring(upper))
    else:
        m.column(x, y, FLOOR, r*.96, SPRING-.44-FLOOR, WOOD, 10, upper=upper*.96, cap=False)


def side_windows(m, wall, side):
    """Four paired bays, with an uneven pattern of occupied rooms."""
    occupied = {("s", 1, 0), ("s", 2, 2), ("n", 1, 1), ("n", 2, 3)}
    for bay in range(4):
        along = 3.85+5.15*bay
        s = along if side == "s" else wall.length-along
        for floor, z, h in ((0, .35, 1.2), (1, 3.25, 2.05), (2, 6.45, 2.15)):
            paint = LIT if (side, floor, bay) in occupied else DARK
            wall.panel(s, z, 1.12, h, paint, .045)
            if not floor:
                continue
            wall.box(s, z-.17, 1.42, .2, .17, STONE, .06)
            wall.box(s, z+h, 1.42, .12, .22, STONE, .02)
            if m.detail:
                for e in (-1, 1):
                    wall.panel(s+e*.53, z, .07, h, WOOD, .07)
                wall.panel(s, z+h*.5-.03, 1.12, .07, WOOD, .075)
                wall.panel(s, z, .035, h, WOOD, .065)


def stair(m):
    n, start = (13 if m.detail else 6), -15.75
    # Each tread owns a riser and an exposed strip, without hidden boxes.
    run = (-11.9-start)/(n-1)
    y = OPEN
    # The plaza stands about 0.25 m above the building's ground datum here.
    base, rise = .25, (FLOOR-.25)/n
    for i in range(n):
        x, z = start+i*run, base+rise*(i+1)
        old = base+rise*i if i else -.4
        end = x+run if i < n-1 else PORCH
        m.quad((x, y, old), (x, -y, old), (x, -y, z), (x, y, z), STONE)
        m.quad((x, -y, z), (end, -y, z), (end, y, z), (x, y, z), "8d6d63")
    for s in (-1, 1):
        a, b = sorted((s*OPEN, s*4.85))
        block(m, start-.12, FRONT, a, b, -.5, FLOOR-.14, STONE)
        block(m, start-.2, FRONT, a-.05, b+.05, FLOOR-.14, FLOOR+.03, STONE)
    if m.detail:
        iron = metal("80453d")
        for q in (-1.45, 1.45):
            path = [(start-.1, q, 1.2), (-11.95, q, FLOOR+.92)]
            m.beam(*path, .03, iron, 4)
            for i in range(5):
                x = start+.1+i*.92
                z = base+rise*(int((x-start)/run)+1)
                m.beam((x, q, z), (x, q, 1.2+(x-start+.1)/3.9*(FLOOR-.28)), .022, iron, 4)


def garden(m):
    for s in (-1, 1):
        y = s*6.75
        block(m, -15.3, -12.2, y-1.75, y+1.75, -.4, .72, leaf("456444"))
        m.ellipsoid(-13.75, s*6.55, .75, 1.3, 1.55, 1.75, leaf("58794b"),
                    11 if m.detail else 7, 6 if m.detail else 4)


def build(m):
    block(m, PORCH, REAR, -HALF, HALF, -1.4, 10.95, SIDE, ROOF)
    for s in (-1, 1):
        a, b = sorted((s*OPEN, s*HALF))
        block(m, FRONT, PORCH, a, b, -1.4, SPRING, BRICK)
        # Brownstone base, coupled antae and their moulded caps.
        block(m, FRONT-.31, FRONT+.9, a if s > 0 else a-.08, b+.08 if s > 0 else b,
              -1.4, FLOOR, STONE)
        for lo, hi in ((OPEN, 4.82), (7.28, HALF+.05)):
            p, q = sorted((s*lo, s*hi))
            block(m, FRONT-.23, FRONT+1.1, p, q, FLOOR, SPRING-.38, BRICK)
            block(m, FRONT-.31, FRONT+1.18, p-.07, q+.07, SPRING-.38, SPRING-.16, STONE)
            block(m, FRONT-.4, FRONT+1.27, p-.15, q+.15, SPRING-.16, SPRING, STONE)
    tall_window(m, 6.05, [LIT, DARK, DARK])
    tall_window(m, -6.05, [DARK, LIT, DARK])

    # Entablature, one continuous dark timber beam over the open porch.
    block(m, FRONT-.27, PORCH, -HALF-.08, HALF+.08, SPRING, 9.72, WOOD)
    block(m, FRONT-.36, PORCH, -HALF-.16, HALF+.16, 9.72, 9.84, WOOD)
    block(m, FRONT-.22, PORCH, -HALF-.04, HALF+.04, 9.84, 10.48, "655049")
    block(m, FRONT-.5, PORCH, -HALF-.3, HALF+.3, 10.48, 10.66, WOOD)
    block(m, FRONT-.68, PORCH, -HALF-.42, HALF+.42, 10.66, EAVE, WOOD)
    peak = RIDGE-.62
    gable(m, FRONT-.1, -1, (peak-EAVE)/PITCH, EAVE, peak, BRICK)
    gable(m, REAR, 1, (peak-10.95)/PITCH, 10.95, peak, SIDE)
    roof(m)

    # The central bay of the porch steps forward around the main doors.
    block(m, -8.9, PORCH, -1.72, 1.72, FLOOR, SPRING, BRICK)
    doorway(m, -8.9, 0, 1.95, 3.75)
    for y in (-2.68, 2.68):
        doorway(m, PORCH, y, 1.02, 2.55)
    if m.detail:
        block(m, -8.96, -8.9, -.52, .52, 7.02, 7.72, "a79b8b")
    for y in (-1.45, 1.45):
        column(m, y)
    for y in (-2.45, 2.45):
        m.light(-9.9, y, SPRING-.25, 4.2, "ffc27d", True)

    south = m.wall((FRONT, -HALF), (REAR, -HALF))
    north = m.wall((REAR, HALF), (FRONT, HALF))
    for wall, side in ((south, "s"), (north, "n")):
        side_windows(m, wall, side)
        wall.box(wall.length/2, 9.02, wall.length, .16, .16, SIDE, .06)
        wall.box(wall.length/2, FLOOR-.12, wall.length, .1, .12, STONE, .04)
        # White gutter board tucks under the eaves.
        wall.box(wall.length/2, 10.55, wall.length, .22, .36, WHITE, .1)
    stair(m)
    garden(m)
