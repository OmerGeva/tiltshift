"""5 Franklin Place / 371 Broadway. Local +x faces Broadway, -x Franklin Place."""
from art import brick, glass, metal, warm, water, window

PLACE = dict(name="5 Franklin Place", at=[-74.0036547, 40.7178361], angle=-30.8,
             group="building", view=[0, 0, 35, 18.35, 57, -112],
             anchor=[0, 0, 76], detail=60,
             replace=[[0, 0, 30, 10]])

BRICK = brick("6d6563")
SMOOTH = brick("7d7674")     # basketweave party walls catch more light
PIER = "7b7371"
LEDGE = "5c5452"
SOFFIT = "4a4342"
METAL = metal("4f4a4a")
FRAME = metal("393637")
DECK = "a39d94"
COPING = "8a8480"

W, E, S, N, C = -19.25, 19.25, -7.8, 7.8, 10.1   # C is the cantilever line
Y1, Y2, Y3 = -2.7, 1.9, 7.6                      # Broadway bay lines
A, B, D = -17.2, -14.2, -11.2                    # Franklin Place setbacks
R0, R1, NW = -3.6, 1.8, 6.4                      # open slot and the north wing edge
FLOOR = 3.42


def bay(m, wall, s0, s1, z0, z1, side, left=True, right=True, solid=0):
    """A brick frame holding one or two floors of glass. False ends turn the corner.

    solid is a plain brick band above the glass, used on the crown."""
    a, b = s0 + (.32 if left else .03), s1 - (.32 if right else .03)
    mid, width = (a+b)/2, b-a
    top = z1 - solid
    n = max(1, round((top-z0)/FLOOR))
    step = (top-z0)/n
    if m.detail:
        wall.panel(mid, z0+.12, width, top-z0-.12, METAL, .05)
    for k in range(n):
        z = z0 + k*step
        # Seed on position so both detail levels light the same rooms.
        x, y = wall.xy(mid)
        q = int(abs(x*31+y*17)*7 + z*53 + side*131)
        q = (q*q + 29*q) % 97
        paint = (warm("a99a84") if q < 11 else window("8a9aa0") if q < 17
                 else glass(("5e7480", "6b828d", "526772", "758b94")[q % 4]))
        lo = z + (.3 if k == 0 else .78)
        h = z + step - lo - (.4 if k == n-1 else .12)
        wall.panel(mid, lo, width-.12, h, paint, .1)
        if m.detail:
            lights = max(2, round(width/1.3))
            for i in range(1, lights):
                wall.panel(a+width*i/lights, lo, .09, h, FRAME, .15)
        elif k:
            wall.panel(mid, z-.12, width, .9, METAL, .08)


def pier(m, wall, s, z0, z1):
    # Deep at the foot, thin at the head, so every module reads as a sawtooth.
    p, q, r = .31, .5, .2
    a, b = wall.pt(s-p, z0, q), wall.pt(s+p, z0, q)
    c, d = wall.pt(s+p, z1, r), wall.pt(s-p, z1, r)
    m.quad(a, b, c, d, PIER)
    m.quad(wall.pt(s-p, z0, 0), a, d, wall.pt(s-p, z1, 0), BRICK)
    m.quad(b, wall.pt(s+p, z0, 0), wall.pt(s+p, z1, 0), c, BRICK)


def ledge(m, wall, s0, s1, z):
    q = .62
    face = [wall.pt(s0, z-.1, q), wall.pt(s1, z-.1, q),
            wall.pt(s1, z+.12, q), wall.pt(s0, z+.12, q)]
    m.quad(*face, LEDGE)
    m.quad(face[3], face[2], wall.pt(s1, z+.12, 0), wall.pt(s0, z+.12, 0), COPING)
    if m.detail:
        m.quad(wall.pt(s0, z-.5, .1), wall.pt(s1, z-.5, .1), face[1], face[0], SOFFIT)
        for s, i, j in ((s0, 0, 3), (s1, 1, 2)):
            ring = [wall.pt(s, z-.5, .1), face[i], face[j], wall.pt(s, z+.12, .1)]
            m.quad(*(ring[::-1] if i else ring), LEDGE)


def grid(m, a, b, cuts, rows, side, first=True, last=True, crown=0):
    """cuts are distances along the wall. rows are the frame lines."""
    wall = m.wall(a, b)
    for j, (z0, z1) in enumerate(zip(rows, rows[1:])):
        final = j == len(rows)-2
        for i, (s0, s1) in enumerate(zip(cuts, cuts[1:])):
            bay(m, wall, s0, s1, z0, z1, side, i > 0 or first,
                i < len(cuts)-2 or last, crown if final else 0)
        for i, s in enumerate(cuts):
            if (i == 0 and not first) or (i == len(cuts)-1 and not last):
                if m.detail:     # slim post at a glazed corner
                    wall.panel(s+(.07 if i == 0 else -.07), z0, .14,
                               z1-z0-(crown if final else 0), FRAME, .16)
                continue
            pier(m, wall, s+(.31 if i == 0 else -.31 if i == len(cuts)-1 else 0), z0, z1)
        over0, over1 = (0 if first else .62), (0 if last else .62)
        ledge(m, wall, cuts[0]-over0, cuts[-1]+over1, z0)
    if not crown:
        ledge(m, wall, cuts[0]-(0 if first else .62), cuts[-1]+(0 if last else .62), rows[-1])


def parapet(m, path, z, h=1.1, tint=BRICK):
    """Low wall set inside a clockwise or counterclockwise terrace edge."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        m.box(*w.xy(w.length/2, -.17), z, w.length, .3, h, tint, w.angle,
              top=COPING, bottom=False)


def massing(m):
    # Survey terraces. Toward Franklin Place two wings flank a slot that is open
    # down to the entrance roof. Upper floors reach over the low north neighbor.
    slot = [(W, R1), (A, R1), (A, R0), (W, R0)]
    wing = [(A, NW), (W, NW), *slot]
    m.prism([(W, S), (E, S), (E, N), (W, N)], -.5, 5.7, SMOOTH, cap=DECK)
    m.prism([(W, S), (E, S), (E, N), (W, N), *slot], 5.7, 25.3, SMOOTH, cap=COPING)
    m.prism([(W, S), (E, S), (E, N), (14.6, N), (14.6, 9), (A, 9), *wing],
            25.3, 28.9, SMOOTH, cap=False)
    m.prism([(W, S), (E, S), (E, N), (17.2, N), (17.2, C), (A, C), *wing],
            28.9, 32.3, SMOOTH, cap=False)
    m.prism([(W, S), (E, S), (E, C), (A, C), *wing], 32.3, 42.5, SMOOTH, cap=DECK)
    m.prism([(A, S), (E, S), (E, C), (A, C)], 42.5, 46, SMOOTH, cap=DECK)
    east = [(17.2, S), (17.2, Y2), (E, Y2), (E, Y3), (17.2, Y3), (17.2, C)]
    m.prism([(A, S), *east, (B, C), (B, NW), (A, NW), (A, R1), (B, R1), (B, R0), (A, R0)],
            46, 49.3, SMOOTH, cap=DECK)
    m.prism([(B, S), *east, (B, C)], 49.3, 52.8, SMOOTH, cap=DECK)
    m.prism([(D, S), (17.2, S), (17.2, C), (D, C)], 52.8, 59.6, SMOOTH, cap=DECK)
    m.prism([(D, S), (17.2, S), (17.2, Y1), (14.6, Y1), (14.6, C),
             (-7.4, C), (-7.4, 2.2), (D, 2.2)], 59.6, 64.4, BRICK, cap=DECK)
    for x0, x1, y0, y1, z in ((A, 14.6, N, 9, 25.3), (A, 14.6, 9, C, 28.9),
                              (14.6, 17.2, N, C, 28.9), (17.2, E, N, C, 32.3)):
        m.quad((x0, y1, z), (x1, y1, z), (x1, y0, z), (x0, y0, z), SOFFIT)


def broadway(m):
    y = lambda *v: [q-S for q in v]
    rows = [5, 11.8, 18.6, 25.5, 32.3, 39.1, 46]
    grid(m, (E, S), (E, C), y(S, Y1, Y2, Y3), rows, 1)
    grid(m, (E, S), (E, C), y(Y3, C), rows[4:], 1, last=False)
    grid(m, (E, S), (E, Y3), y(Y2, Y3), [46, 52.8], 1, last=False)
    grid(m, (17.2, S), (17.2, C), y(S, Y1), [46, 52.8, 59.6, 65.5], 1, crown=1.9)
    grid(m, (17.2, S), (17.2, C), y(Y1, Y2), [46, 52.8, 59.6], 1)
    grid(m, (17.2, S), (17.2, C), y(Y2, Y3), [52.8, 59.6], 1)
    grid(m, (17.2, S), (17.2, C), y(Y3, C), [46, 52.8, 59.6], 1, last=False)
    grid(m, (14.6, S), (14.6, C), y(Y1, Y2, Y3, C), [59.6, 65.5], 1, last=False, crown=1.9)
    # Shop floor, divided by the same three bays.
    wall = m.wall((E, S), (E, N))
    for i, (p, q) in enumerate(((S, Y1), (Y1, Y2), (Y2, N))):
        mid, wd = (p+q)/2-S, q-p-.7
        wall.panel(mid, .35, wd, 3.75, warm("b7a68c") if i == 1 else glass("4d606a"), .1)
        wall.panel(mid, 4.1, wd, .55, METAL, .14)
        if m.detail:
            for t in (-1, 0, 1):
                wall.panel(mid+t*wd/4, .35, .09, 3.75, FRAME, .16)
    for q in (S+.31, Y1, Y2, N-.31):
        pier(m, wall, q-S, 0, 5)


def north(m):
    e = lambda *v: [E-q for q in v]
    a, b = (E, C), (W, C)
    line = (17.2, 14.6, 9.6, 6.6, 1.6, -1.6, -7.4, D, B, A)
    grid(m, a, b, e(E, *line), [32.3, 39.1, 46], 2, first=False, last=False)
    grid(m, a, b, e(*line), [28.9, 32.3], 2)
    grid(m, a, b, e(*line[:9]), [46, 52.8], 2, first=False, last=False)
    grid(m, a, b, e(*line[:8]), [52.8, 59.6], 2, first=False, last=False)
    grid(m, a, b, e(*line[1:7]), [59.6, 65.5], 2, first=False, last=False, crown=1.9)
    # Glazed return of the projecting Broadway box.
    grid(m, (E, Y3), (17.2, Y3), [0, 2.05], [46, 52.8], 2, first=False)
    # Low strip windows in the blind ledge just above the neighbor's roof.
    wall = m.wall((E, 9), (W, 9))
    for i in range(12):
        x = 12.6-i*2.5
        wall.panel(E-x, 26.6, 1.25, 1.25, warm("a99a84") if i in (3, 8) else glass("566b76"), .06)


def west(m):
    # These frame lines sit one floor off the Broadway grid.
    y = lambda *v: [C-q for q in v]
    a, b = (W, C), (W, S)
    for cuts in ((NW, R1), (R0, S)):
        grid(m, a, b, y(*cuts), [8.4, 15.2, 22.1, 28.9, 35.7, 42.5], 3)
        grid(m, (A, C), (A, S), y(*cuts), [42.5, 49.3], 3)
        grid(m, (B, C), (B, S), y(*cuts), [49.3, 52.8], 3)
    # The slot and the overhanging north strip keep the Broadway frame lines.
    grid(m, (A, C), (A, S), y(R1, R0), [5.7, 11.8, 18.6, 25.5, 32.3, 39.1, 46], 3)
    grid(m, (A, C), (A, S), y(C, NW), [32.3, 39.1, 46], 3, first=False)
    grid(m, (B, C), (B, S), y(R1, R0), [46, 52.8], 3)
    grid(m, (B, C), (B, S), y(C, NW), [46, 52.8], 3, first=False)
    grid(m, (D, C), (D, S), y(C, NW, R1, R0, S), [52.8, 59.6], 3, first=False)
    grid(m, (D, C), (D, S), y(2.2, R0, S), [59.6, 65.5], 3, crown=1.9)
    grid(m, (-7.4, C), (-7.4, 2.2), y(C, NW, 2.2), [59.6, 65.5], 3, first=False, crown=1.9)
    # Entrance block on the setback plaza.
    m.box(-20.05, -.5, -.5, 1.6, 13.8, 10.1, BRICK, top=DECK, bottom=False)
    wall = m.wall((-20.85, 6.4), (-20.85, -7.4))
    for i in range(3):
        s = 2.5+i*4.4
        wall.panel(s, .2, 3.3, 3.5, warm("bda684") if i == 1 else glass("4d606a"), .06)
        wall.panel(s, 4.6, 3.3, 3.5, glass("60757f"), .06)
        if m.detail:
            for t in (-.55, .55):
                wall.panel(s+t, .2, .08, 3.5, FRAME, .11)
                wall.panel(s+t, 4.6, .08, 3.5, FRAME, .11)
    ledge(m, wall, 0, 13.8, 4.2)


def south(m):
    # Mostly blank party wall with a few punched openings above the neighbor.
    wall = m.wall((W, S), (E, S))
    for col, (x, width, floors) in enumerate((
            (17.3, 2.3, (10, 11, 12)), (12.2, 3.8, (12, 13, 14, 15, 16, 17)),
            (3.2, 2.6, (12, 13, 14, 15, 16)), (-4.6, 2.6, (12, 13, 14, 15, 16)),
            (-9.3, 1.8, (12, 13, 14, 15, 16)))):
        for f in floors:
            z = 5 + (f-1)*FLOOR + .75
            q = (f*37 + col*53) % 11
            wall.panel(x-W, z, width, 2.05, warm("a99a84") if q == 3 else glass("566a75"), .06)
            if m.detail:
                wall.panel(x-W, z, .1, 2.05, FRAME, .1)
                wall.panel(x-W, z-.14, width+.24, .14, COPING, .1)


def roofs(m):
    # Parapet heights follow the survey. Planting and furniture are not modelled.
    for x0, x1, z in ((W, A, 42.5), (A, B, 49.3)):
        parapet(m, [(x1, NW), (x0, NW), (x0, R1), (x1, R1)], z, .45)
        parapet(m, [(x1, R0), (x0, R0), (x0, S)], z, .45)
    parapet(m, [(A, R1), (A, R0)], 46, .9)
    parapet(m, [(B, C), (A, C), (A, NW)], 46, .9)
    parapet(m, [(D, C), (B, C), (B, S)], 52.8)
    parapet(m, [(-7.4, C), (D, C), (D, 2.2)], 59.6)
    parapet(m, [(E, Y2), (E, Y3), (17.2, Y3)], 52.8, .5)
    parapet(m, [(17.2, Y1), (17.2, C), (14.6, C)], 59.6)
    parapet(m, [(D, S), (17.2, S), (17.2, Y1), (14.6, Y1), (14.6, C),
                (-7.4, C), (-7.4, 2.2), (D, 2.2), (D, S)], 64.4)
    # Stair and plant enclosure, then the lower room beside the pool deck.
    m.box(-1.35, -3.1, 64.4, 13.1, 9.3, 8.9, SMOOTH, top="77726e", bottom=False)
    parapet(m, [(-7.9, -7.75), (5.2, -7.75), (5.2, 1.55), (-7.9, 1.55), (-7.9, -7.75)],
            73.3, 1, SMOOTH)
    m.box(7.2, -3, 64.4, 4, 9, 2.6, METAL, top="8d8882", bottom=False)
    m.box(-5.1, 5.1, 64.4, 4.2, 5.8, 2.5, BRICK, top="8d8882", bottom=False)
    for i in range(6):
        for y in (-5.2, -2.6):
            m.box(-6+i*1.85, y, 73.3, 1.35, 1.9, .85, "c9c8c3", bottom=False)
            if m.detail:
                m.column(-6+i*1.85, y, 74.15, .5, .12, "4d5052", 8)
    # Raised pool with a pale surround.
    m.box(4.8, 5.9, 64.4, 8.2, 4.4, .42, "dedbd2", bottom=False)
    m.box(4.8, 5.9, 64.7, 6.6, 2.9, .18, water("6fb3bd"), bottom=False)
    if m.detail:
        for x in (-5, -1.4, 2.2):
            m.box(x, 1.75, 67, 1.7, .12, 2, METAL, bottom=False)
        for y in (-6, -3.6, -1.2, 1):
            m.box(18.35, y, 46, .8, 1.6, .55, "66715a", bottom=False)
        for y in (0, 3, 6):
            m.box(16.2, y, 59.6, .8, 1.9, .55, "66715a", bottom=False)


def build(m):
    massing(m)
    broadway(m)
    north(m)
    west(m)
    south(m)
    roofs(m)
