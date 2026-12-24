"""12 East 48th Street. +Y faces 48th Street and the low wing runs to 47th."""
from art import (brass, clear_glass, glass, metal, warm, window)

PLACE = dict(name="The Central at 5th", at=[-73.97731066, 40.75669378],
             angle=-28.9, group="tower", view=[0, -2, 62, 18.2, 58, 148],
             detail=95, anchor=[0, 0, 117],
             replace=[[(-7.2, -13.5), (0, -13.5), (0, -42.3), (7.1, -42.3),
                       (7.2, 13.6), (-7.2, 13.6)]])

SILVER = metal("d3d9da")
FRAME = metal("333c3d")
SIDE = "b4b9b9"
JOINT = "9fa5a5"
DECK = "8a8b88"
STONE = "33363a"
GREEN = ("45655f", "3b5955", "527168", "48635f")

FRONT, BACK = 10.5, -14.05   # tower faces on the north lot
REAR = -20.9                 # south face of the narrower extension
BASE, FLOOR = 10.6, 3.3
ROOMS, ROWS = 29, 31         # two screened plant levels finish the pattern
STEP = BASE + 28*FLOOR       # extension roof
DECK_Z = BASE + ROOMS*FLOOR
SCREEN = 113.6


def bays(width, row, module):
    """Window spans. Alternate floors slide by half a module."""
    n = max(2, round(width/module))
    size = width/n
    cuts = [i*size for i in range(1, n)] if row % 2 == 0 else \
           [(i+.5)*size for i in range(n)]
    pier = .5 if module < 4.5 else .43
    lows = [.45] + [c+pier for c in cuts]
    highs = [c-pier for c in cuts] + [width-.45]
    return list(zip(lows, highs))


def ridge(spans, width):
    """Outward fold: shallow at the piers, deep on each window's centre."""
    points = [(0, .14)]
    for i, (a, b) in enumerate(spans):
        points.append(((a+b)/2, .46))
        end = width if i == len(spans)-1 else (b+spans[i+1][0])/2
        points.append((end, .14))
    return points


def depth(points, s):
    for (a, p), (b, q) in zip(points, points[1:]):
        if a <= s <= b:
            return p+(q-p)*(s-a)/(b-a)
    return points[-1][1]


def folded(m, wall, z, top, below, above):
    """One bent metal spandrel between two staggered rows of windows."""
    w = wall.length
    low, high = ridge(below, w), ridge(above, w)
    stops = sorted({round(s, 3) for s, _ in low+high} | {0, w})
    stops = [s for i, s in enumerate(stops) if i == 0 or s-stops[i-1] > .02]
    stops[-1] = w
    for a, b in zip(stops, stops[1:]):
        p, q = wall.pt(a, z, depth(low, a)), wall.pt(b, z, depth(low, b))
        r, s = wall.pt(b, top, depth(high, b)), wall.pt(a, top, depth(high, a))
        m.quad(p, q, r, s, SILVER)
        if m.detail:
            m.quad(wall.pt(a, z), wall.pt(b, z), q, p, SILVER)
            m.quad(s, r, wall.pt(b, top), wall.pt(a, top), SILVER)
    for s, flip in ((0, False), (w, True)):
        ends = [wall.pt(s, z), wall.pt(s, z, .14), wall.pt(s, top, .14), wall.pt(s, top)]
        m.quad(*(ends[::-1] if flip else ends), SILVER)


def facade(m, wall, first, last, seed):
    w = wall.length

    def spans(k):
        k = min(max(k, 0), ROWS-1)
        # Openings widen in the upper half.
        return bays(w, k, 3.9 if k < 12 else 5.15)

    for k in range(first, last):
        z = BASE + k*FLOOR
        plant = k >= ROOMS
        for i, (a, b) in enumerate(spans(k)):
            code = (k*37 + i*53 + seed*29 + k*k*7 + k*i*11) % 100
            if plant:
                pane = metal("59625f")
            elif code < 13:
                pane = warm("76695a")
            elif code < 20:
                pane = window("6b7a74")
            else:
                pane = glass(GREEN[code % 4])
            wall.panel((a+b)/2, z+.6, b-a, 2.1, pane, .04)
            if m.detail:
                for s in ((a+.06), a+(b-a)*(.36 if (i+k) % 2 else .64), b-.06):
                    wall.panel(s, z+.6, .1, 2.1, FRAME, .07)
                if plant:
                    for j in range(1, 5):
                        wall.panel((a+b)/2, z+.6+j*.42, b-a, .08, FRAME, .06)
        if (first, k) != (28, 28):  # the extension parapet covers this band
            folded(m, wall, z-.6, z+.6, spans(k-1), spans(k))
    z = BASE + last*FLOOR
    top = SCREEN if last == ROWS else z+1.1
    folded(m, wall, z-.6, top, spans(last-1), spans(last))


def parapet(m, x0, x1, y0, y1, z, top, t=.35):
    """Upstand above a deck. Outer faces belong to the tower walls."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(inner[::-1], z, inner[::-1], top, SIDE)
    m.cap(outer, top, "e1e3e1", holes=[inner[::-1]])
    m.cap(inner, z, DECK)


def base(m):
    front = m.wall((7.77, 14.17), (-7.77, 14.17))
    w = front.length
    # Recessed dark street level below a projecting picture window.
    m.box(0, 11.45, 0, 15.54, 1.9, 4.5, STONE, top=False, bottom=False)
    for x in (-7.52, 7.52):
        m.box(x, 13.25, 0, .5, 1.84, 4.5, STONE, top=False, bottom=False)
    m.box(0, 12.32, 4.5, 15.54, 3.7, 6.1, SILVER, top="a5a6a1")
    street = m.wall((7.27, 12.4), (-7.27, 12.4))
    for i in range(4):
        street.panel(7.2+i*1.75, .12, 1.6, 3.95,
                     warm("8a705a") if i in (1, 2) else glass("4b5a5a"), .06)
    for s in (1.45, 3.95):
        street.panel(s, .5, 2.2, 3.4, glass("3a4648"), .06)
    folded(m, front, 4.5, 6, bays(w, 0, 3.9), bays(w, 0, 3.9))
    folded(m, front, 9.35, 10.75, bays(w, 0, 3.9), bays(w, 1, 3.9))
    front.panel(w/2, 6, w-1.5, 3.35, glass("394643"), .04)
    n, pitch = 12, (w-1.5)/12
    for i in (1, 4, 5, 8, 10):
        front.panel(.75+(i+.5)*pitch, 6.05, pitch-.12, 3.2, warm("6d5b49"), .07)
    rail = [(-7.6, 10.8), (-7.6, 14.0), (7.6, 14.0), (7.6, 10.8)]
    for a, b in zip(rail[::-1], rail[::-1][1:]):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 10.6, wall.length, 1.25, clear_glass("b9d4cf"), 0)
    if m.detail:
        for i in range(n+1):
            front.panel(.75+i*pitch, 6, .1, 3.35, FRAME, .1)
        m.rail([(*p, 11.87) for p in rail], .035, metal("c6cccc"), 4)
        for i in range(5):
            street.panel(6.32+i*1.75, 0, .12, 4.2, FRAME, .09)
        street.box(9.8, 2.2, .07, .07, .75, brass("c9a777"), .16)
        m.box(-5.6, 13.45, 0, 2.6, .7, .7, STONE)
        for x in (-4.4, -1.5, 1.5, 4.4):
            m.light(x, 13.2, 4.3, 3.2, "ffc78c", True)


def wing(m):
    """Low hotel wing with the secondary door on 47th Street."""
    x, w = 3.575, 8.25
    top = 11.4
    m.prism([(-.55, -42.9), (7.7, -42.9), (7.7, REAR), (-.55, REAR)],
            0, top, SIDE, cap=False)
    parapet(m, -.55, 7.7, -42.9, REAR, 10.6, top, .28)
    wall = m.wall((-.55, -42.9), (7.7, -42.9))
    wall.panel(w/2, 0, w, 4.5, STONE, .04)
    for i, s in enumerate((1.5, 4.12, 6.75)):
        wall.panel(s, .12, 2.2, 3.85, warm("7d6853") if i == 1 else glass("46555a"), .08)
        wall.panel(s, 6, 2.3, 3.3, glass(GREEN[i]) if i != 2 else window("6b7a74"), .08)
        if m.detail:
            wall.panel(s, .12, .09, 3.85, FRAME, .11)
            wall.panel(s-.35, 6, .09, 3.3, FRAME, .11)
    folded(m, wall, 4.5, 6, bays(w, 0, 3.9), bays(w, 1, 3.9))
    folded(m, wall, 9.4, top, bays(w, 1, 3.9), bays(w, 0, 3.9))
    if m.detail:
        m.light(3.57, -43.4, 4.1, 3.2, "ffc78c", True)
    m.box(4.7, -26.4, 10.6, 5.2, .25, .95, SIDE)
    m.box(5.6, -33.6, 10.6, 2.6, 4.2, 1.7, metal("9ba2a2"))
    m.box(1.7, -35.4, 10.6, 1.8, 2.8, 1.3, metal("8b9493"))


def fan(m, x, y, z):
    m.box(x, y, z, 2.7, 2.7, 3.7, metal("7c8587"))
    m.column(x, y, z+3.7, 1.18, .35, metal("4a5254"), 12)
    if m.detail:
        for i in range(3):
            m.box(x, y, z+4.07, 2.1, .24, .05, metal("dce0df"), i*1.0472)


def roof(m):
    z = DECK_Z
    parapet(m, -7.77, 7.77, BACK, FRONT, z, SCREEN)
    # The two broad timber tanks fill the western half behind the screen.
    for y in (5.6, -1.2):
        m.column(-4.25, y, z+1, 2.72, 6.35, "a98463", 20 if m.detail else 12, cap=False)
        m.column(-4.25, y, z+7.65, 2.86, 1.25, "c4a586", 20 if m.detail else 12,
                 upper=0, cap=False)
        if m.detail:
            m.box(-4.25, y, z, 4.3, 4.3, 1, "5b5650")
            for h in (1.7, 3.1, 4.6, 6.1):
                m.column(-4.25, y, z+h, 2.77, .09, metal("5f574f"), 20, cap=False)
    m.box(1.55, -7.7, z, 4.5, 11.3, 7.9, "d7d3c9", top="e4e0d6")
    m.box(5.75, -9.4, z, 2.6, 7.2, 5.8, "cfc7b8", top="ddd6c8")
    fan(m, 2.5, 7.1, z)
    fan(m, 5.65, 7.1, z)
    m.box(5.5, 1.3, z, 2.7, 4.6, 4.4, metal("a5adae"))
    m.box(-4.5, -10.4, z, 5, 4.2, 3.6, metal("4d5454"))
    # White bracket on the north-east parapet corner.
    m.box(7.3, 10.05, SCREEN, .8, .8, .7, "e8e9e6")
    m.beam((.7, -4.6, z+7.9), (.7, -4.6, 115.15), .07, metal("c0c4c4"), 4)
    if m.detail:
        m.beam((-7.3, 3, z+7), (-1.2, 3, z+7), .09, metal("c0c4c4"), 4)
        m.beam((-.95, 10.1, z+6.9), (-.95, -13.6, z+6.9), .09, metal("7a8080"), 4)
        for y in (-12.4, -9.5):
            m.beam((-6.7, y, z+3.6), (-2.3, y, z+3.6), .14, metal("b7bcbc"), 4)
        m.box(1.4, -8, z+7.9, 1.2, 1.6, .55, metal("8e8a80"))


def build(m):
    base(m)
    wing(m)
    roof(m)
    main = m.wall((7.77, FRONT), (-7.77, FRONT))
    west = m.wall((-7.77, FRONT), (-7.77, BACK))
    rear = m.wall((-7.77, BACK), (-.55, BACK))
    upper = m.wall((-.55, BACK), (7.77, BACK))
    ext = [m.wall((-.55, BACK), (-.55, REAR)), m.wall((-.55, REAR), (7.7, REAR)),
           m.wall((7.7, REAR), (7.7, BACK))]
    east = m.wall((7.77, BACK), (7.77, FRONT))
    shell = SCREEN
    main.panel(main.length/2, 10.6, main.length, shell-10.6, SILVER, 0)
    rear.panel(rear.length/2, 0, rear.length, shell, SILVER, 0)
    upper.panel(upper.length/2, STEP, upper.length, shell-STEP, SILVER, 0)
    for wall in (west, east):
        wall.panel(wall.length/2, 0, wall.length, shell, SIDE, 0)
    for i, wall in enumerate(ext):
        wall.panel(wall.length/2, 0, wall.length, STEP+1.1, SILVER if i == 1 else SIDE, 0)
    parapet(m, -.55, 7.7, REAR, BACK, STEP, STEP+1.1)
    facade(m, main, 0, ROWS, 1)
    facade(m, rear, 0, ROWS, 2)
    facade(m, ext[1], 1, 28, 3)
    facade(m, upper, 28, ROWS, 4)
    if m.detail:
        for wall in (west, east, ext[0], ext[2]):
            top = STEP if wall in (ext[0], ext[2]) else SCREEN
            for k in range(33):
                z = BASE+k*FLOOR-.6
                if z < top:
                    wall.panel(wall.length/2, z, wall.length, .12, JOINT, .03)
        for wall in (west, east):
            for i in range(1, 6):
                wall.panel(i*wall.length/6, 10, .11, SCREEN-10, JOINT, .03)
