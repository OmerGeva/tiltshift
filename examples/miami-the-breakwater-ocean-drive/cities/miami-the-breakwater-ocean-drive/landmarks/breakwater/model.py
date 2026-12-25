"""Hotel Breakwater, 1939, 940 Ocean Drive, Miami Beach.

Ocean Drive is on the negative Y side and +X runs north along the front.
Plan, levels and pylon follow the 2024 federal lidar. Sign panels are blank.
"""
from math import cos, pi, sin

from art import clear_glass, glass, lit, metal, pavers, rectangle, warm, washed, water

SOUTH, NORTH = -13.05, 13.05      # side walls of the front block
FRONT, BACK = -19.3, 19.3
WING = -14.45                     # the rear wing steps out to the south
SETBACK = -7.8                    # front of the fourth floor
PORCH = 3.95
DECK, PARAPET = 11.95, 12.4
ROOF, COPING = 15.45, 15.85
TOP = 21.95

# Three floors, with the light court open to the south.
LOWER = [(SOUTH, SETBACK), (NORTH, SETBACK), (NORTH, BACK), (WING, BACK),
         (WING, 6.9), (-3.35, 6.9), (-3.35, -3.9), (SOUTH, -3.9)]
UPPER = [(-11.95, SETBACK), (12.05, SETBACK), (12.05, BACK), (WING, BACK),
         (WING, 7.9), (-2.45, 7.9), (-2.45, -3.9), (-11.95, -3.9)]

PLACE = dict(
    name="Hotel Breakwater", at=[-80.1310481, 25.7799649], angle=79,
    group="attraction", view=[0, -6, 8.5, 19.75, 60, -56], detail=60,
    replace=[[(SOUTH, FRONT), (NORTH, FRONT), (NORTH, BACK), (WING, BACK),
              (WING, 6.9), (-3.35, 6.9), (-3.35, -3.9), (SOUTH, -3.9)]],
    lot=dict(ground=[[-13.9, -21.9], [13.9, -21.9], [13.9, 19.35], [-15.2, 19.35], [-15.2, -4], [-13.9, -4]],
             surface="plaza"),
)

WALL = "f2efe5"
SIDE = "ebe7dc"
FLOOR = "c9c6bd"
TERRACE = "b5b1a8"
BLUE = "4877b4"
SIGN = washed("4472b5")
YELLOW = "dcc765"
FRAME = "f8f7f1"
PANE = glass("3f5560")
ROOM = warm("6c7168")
COVE = warm("eee6cc")
NEON = lit("d9ddff")
UNIT = metal("a9afb0")
STEEL = metal("e2e5e4")
GREEN = "6f9c86"
GOLD = "e2ab3b"


def inset(ring, t):
    """Move every edge of a square-cornered, counterclockwise ring inward."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        for (ax, ay), (bx, by) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % n])):
            if abs(ax - bx) < 1e-6:
                x -= t if by > ay else -t
            else:
                y += t if bx > ax else -t
        out.append((x, y))
    return out


def shell(m, ring, z, deck, top, wall=WALL, floor=FLOOR, t=.28):
    """Outer walls, a coping and a sunken roof. Each surface has one face."""
    inner = inset(ring, t)
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, FRAME, holes=[inner])
    m.sides(inner[::-1], deck, inner[::-1], top, wall)
    m.cap(inner, deck, floor)


def occupied(a, b, c):
    return (a*7 + b*11 + c*5 + a*b*3) % 13 in (2, 7)


def casement(m, w, s, z, width, h, across, on, up=3, out=.05):
    """Metal casement, white muntins, one tint per window."""
    w.panel(s, z, width, h, ROOM if on else PANE, out)
    if m.detail:
        for i in range(across + 1):
            w.panel(s - width/2 + width*i/across, z, .075, h, FRAME, out + .035)
        for i in range(1, up):
            w.panel(s, z + h*i/up - .025, width, .05, FRAME, out + .025)


def sash(m, w, s, z, on, width=1.15, h=1.45):
    w.panel(s, z, width, h, ROOM if on else PANE, .05)
    if m.detail:
        w.panel(s, z + h/2 - .03, width, .06, FRAME, .08)
        w.box(s, z - .13, width + .2, .16, .1, FRAME, .06)


def body(m):
    shell(m, rectangle(0, (FRONT+SETBACK)/2, NORTH-SOUTH, SETBACK-FRONT), PORCH-.3,
          DECK, PARAPET, WALL, TERRACE)
    m.quad((SOUTH, -16.5, 3.65), (NORTH, -16.5, 3.65), (NORTH, FRONT, 3.65), (SOUTH, FRONT, 3.65), WALL)
    m.prism([(SOUTH, -16.5), (NORTH, -16.5), (NORTH, SETBACK), (SOUTH, SETBACK)], 0, 3.65, SIDE, cap=False)
    m.prism(LOWER, 0, 12.65, SIDE, cap=FRAME)
    shell(m, UPPER, 12.65, ROOF, COPING, WALL)
    # Higher side parapets by the pools.
    for x in (SOUTH + .14, NORTH - .14):
        m.box(x, -11.9, PARAPET, .28, 8.2, .4, WALL, bottom=False)


def plain_sides(m):
    north = m.wall((NORTH, FRONT), (NORTH, BACK))
    south = m.wall((SOUTH, -3.9), (SOUTH, FRONT))
    wing = m.wall((WING, BACK), (WING, 6.9))
    rear = m.wall((NORTH, BACK), (WING, BACK))
    for j, (w, bays) in enumerate(((north, [8.2+3.05*i for i in range(10)]),
                                   (south, [1.7+3.05*i for i in range(3)]),
                                   (wing, [2.1, 5.2, 8.3, 11]),
                                   (rear, [1.9+3.4*i for i in range(8)]))):
        for f, z in enumerate((1.15, 5.45, 8.5)):
            for i, s in enumerate(bays):
                sash(m, w, s, z, occupied(i, f, j+1))
    up = [(m.wall((12.05, SETBACK), (12.05, BACK)), [2+3.05*i for i in range(9)]),
          (m.wall((NORTH, BACK), (WING, BACK)), [2.4+3.4*i for i in range(8)]),
          (m.wall((WING, BACK), (WING, 7.9)), [2.1, 5.2, 8.3]),
          (m.wall((-11.95, SETBACK+3.9), (-11.95, SETBACK)), [1.95])]
    for j, (w, bays) in enumerate(up):
        for i, s in enumerate(bays):
            sash(m, w, s, 13.15, occupied(i, 4, j+2))
    court = [(m.wall((WING, 6.9), (-3.35, 6.9)), [1.6, 4.4, 7.2, 9.7]),
             (m.wall((-3.35, 6.9), (-3.35, -3.9)), [1.8, 4.3, 6.8, 9.2]),
             (m.wall((-3.35, -3.9), (SOUTH, -3.9)), [1.6, 4.6, 7.6])]
    for j, (w, bays) in enumerate(court):
        for f, z in enumerate((1.15, 5.45, 8.5)):
            for i, s in enumerate(bays):
                sash(m, w, s, z, occupied(i+1, f+2, j+3))
    # Terrace doors on the set-back floor.
    front = m.wall((-11.95, SETBACK), (12.05, SETBACK))
    for i, s in enumerate((1.9, 4.6, 7.1, 19.7, 22.2)):
        casement(m, front, s, 12.05, 1.9, 2.25, 2, i in (1, 3), 1)


def wings(m):
    w = m.wall((SOUTH, FRONT), (NORTH, FRONT))
    half = NORTH
    for side in (-1, 1):
        flank = (m.wall((NORTH, FRONT), (NORTH, -14.3)) if side > 0
                 else m.wall((SOUTH, -14.3), (SOUTH, FRONT)))
        near = (lambda t: t) if side > 0 else (lambda t: 5-t)
        for f, z in enumerate((5.42, 8.47)):
            top = z + 1.6
            for k, (a, b, n) in enumerate(((6, 8.75, 4), (9.35, 12.95, 5))):
                casement(m, w, half + side*(a+b)/2, z, b-a, 1.55, n,
                         occupied(k + 2*(side > 0), f, 3), 3)
            casement(m, flank, near(1.4), z, 2.6, 1.55, 3, occupied(1, f, side+2), 3)
            w.panel(half + side*9.05, z, .6, 1.6, BLUE, .07)
            # Eyebrows turn the corner. Blue sill bands follow below.
            x0, x1 = 5.95, 13.75
            m.box(side*(x0+x1)/2, FRONT-.36, top, x1-x0, .72, .24, BLUE)
            m.box(side*(NORTH+.35), (FRONT-14.3)/2, top, .7, 5, .24, BLUE)
            m.box(side*(x0+NORTH)/2, FRONT-.07, z-.2, NORTH-x0, .14, .17, BLUE)
            m.box(side*(NORTH+.07), (FRONT-14.3)/2-.07, z-.2, .14, 5.14, .17, BLUE)
        w.panel(half + side*9.5, 11.2, 7.1, .34, BLUE, .05)
        flank.panel(2.5, 11.2, 5, .34, BLUE, .05)
        # Amber coves wash the plain bands at night.
        for z in (PORCH + .03, 7.27, 10.32):
            w.panel(half + side*9.5, z, 7, .13, COVE, .06)

        # Louvred bay beside the shaft, rising above the parapet.
        x = side*4.6
        m.box(x, FRONT+.77, PORCH, 2.7, 1.9, 13.4-PORCH, WALL, bottom=False)
        a = x - 1.35
        bay = m.wall((a, FRONT-.18), (a+2.7, FRONT-.18))
        s = 1.35 - side*.12
        for f, z in enumerate((5.42, 8.47)):
            casement(m, bay, s, z, 1.75, 1.6, 2, occupied(side+3, f, 6), 3)
            bay.box(1.35, z+1.6, 2.7, .3, .2, BLUE, .1)
        for z, h, n in ((4.35, .85, 3), (7.35, .9, 3), (10.45, 2.6, 7)):
            bay.panel(s, z, 1.95, h, BLUE, .04)
            for i in range(n):
                if m.detail:
                    bay.box(s, z + h*(i+.55)/n, 1.95, .12, h/n*.36, YELLOW, .07)
                else:
                    bay.panel(s, z + h*(i+.55)/n, 1.95, h/n*.36, YELLOW, .08)
        # Thin canopies at the pylon and over the walk to the lift.
        m.box(side*4.1, -18.45, 14.25, 3.9, 2.5, .3, FRAME)
        m.box(side*2.9, -14.55, 14.25, 1.45, 5.3, .3, FRAME)
        m.quad(*[(px, -19.71, pz) for px, pz in
                 ((side*4.1-1.95, 14.29), (side*4.1+1.95, 14.29),
                  (side*4.1+1.95, 14.5), (side*4.1-1.95, 14.5))], BLUE)
        m.column(side*5.55, -19.05, 13.4, .09, .85, STEEL, 6, cap=False)
        for y in (-16.1, -12.5):
            m.column(side*3.4, y, DECK, .07, 14.25-DECK, STEEL, 5, cap=False)


def vee(half, back, sides, nose):
    return [(-half, sides), (0, nose), (half, sides), (half, back), (-half, back)]


def pylon(m):
    # Two piers frame the bay window. The stepped fins are measured at three heights.
    for side in (-1, 1):
        m.box(side*2.63, -18.6, PORCH, 1.24, 2.5, 15.5-PORCH, WALL, bottom=False)
        for r, lo, hi in ((2.4, 15.5, 17.0), (1.85, 15.5, 18.6)):
            # A quarter round finishes each fin.
            x = side*r
            w, rise = .75, .85
            n = 4 if m.detail else 2
            prof = [(x - side*w/2, lo), (x + side*w/2, lo)]
            prof += [(x - side*w/2 + side*w*cos(pi/2*i/n), hi + rise*sin(pi/2*i/n)) for i in range(n+1)]
            y0, y1 = (-19.35, -18) if r > 2 else (-19.5, -17.95)
            if side < 0:
                prof = prof[::-1]
            for (ax, az), (bx, bz) in zip(prof, prof[1:] + prof[:1]):
                m.quad((ax, y0, az), (ax, y1, az), (bx, y1, bz), (bx, y0, bz), WALL)
            c = prof[0]
            for p, q in zip(prof[1:], prof[2:]):
                m.tri((c[0], y0, c[1]), (p[0], y0, p[1]), (q[0], y0, q[1]), WALL)
                m.tri((c[0], y1, c[1]), (q[0], y1, q[1]), (p[0], y1, p[1]), WALL)
        # Yellow flutes and the neon line on the inside edge of each pier.
        for i in range(3 if m.detail else 1):
            m.box(side*(2.12 + .2*i), -19.89, PORCH+.3, .09, .08, 11, "e9dfae", bottom=False)
        m.box(side*2.8, -19.89, PORCH+.45, .07, .09, 10.9, NEON)
    m.prism(vee(2.01, -17.6, -19.25, -19.72), PORCH, 10.6, WALL, cap=False)
    m.prism(vee(1.62, -18.05, -19.62, -20.12), 10.6, 21.6, WALL, bottom=True)

    for side in (-1, 1):
        low = [(-2.01, -19.25), (0, -19.72), (2.01, -19.25)]
        high = [(-1.62, -19.62), (0, -20.12), (1.62, -19.62)]
        k = 0 if side < 0 else 1
        face = m.wall(low[k], low[k+1])
        mid = face.length/2
        for f, z in enumerate((5.42, 8.47)):
            casement(m, face, mid, z, 1.05, 1.65, 1, f == 0 and side > 0, 4)
        sign = m.wall(high[k], high[k+1])
        mid = sign.length/2 - side*-.08
        # Blank sign panel standing slightly above the prow.
        sign.box(mid, 10.72, 1.22, .2, TOP-10.72, SIGN, .08)
        sign.box(mid + side*-.72, 10.9, .06, .12, 10.5, NEON, .06)
    m.box(0, -20.12, 10.6, .17, .24, 11.1, FRAME)
    for z, h in ((4.95, 2.02), (7.2, 2.02), (10.4, 1.95)):
        m.prism(vee(h, -19, -19.62 if h < 2 else -19.6, -20.25 if h < 2 else -20.05), z, z+.2, BLUE, bottom=True)
    m.light(0, -21.2, 14.5, 7, "8f8cff")
    # Low rail on the porch roof, where the lettering is left out.
    m.box(0, -20.6, PORCH+.1, 6.3, .1, .5, metal("8aa3c4"))


def porch(m):
    floor = pavers("b98778")
    m.box(0, -18.7, 0, 26.1, 4.4, .75, SIDE, top=floor, bottom=False)
    for i in range(3):
        m.box(0, -20.9-.15*(3-i), 0, 3.6, .3*(3-i), .19*(i+1), "c98f80", bottom=False)
    m.box(0, -20.15, 3.65, 26.7, 1.7, .3, FRAME)
    posts = (4.1, 8.5, 12.75)
    for side in (-1, 1):
        for x in (2.05,) + posts:
            m.box(side*x, -20.6, .75, .42, .42, 2.9, WALL, top=False, bottom=False)
            if m.detail:
                m.box(side*x, -20.6, .75, .5, .5, .95, BLUE, bottom=False)
        for a, b in zip((2.05,) + posts, posts):
            x, w = side*(a+b)/2, b-a-.5
            m.box(x, -20.6, 1.52, w, .28, .16, BLUE)
            m.box(x, -20.6, .75, w, .16, .2, BLUE, bottom=False)
            if m.detail:
                n = int(w/.62)
                for i in range(n):
                    m.box(x + w*((i+.5)/n-.5), -20.6, .95, .26, .14, .57, YELLOW if i % 2 else FRAME,
                          top=False, bottom=False)
            else:
                m.box(x, -20.6, .95, w, .1, .57, YELLOW, top=False, bottom=False)
        m.box(side*12.9, -18.6, .75, .22, 3.7, .93, BLUE, bottom=False)
    w = m.wall((SOUTH, -16.5), (NORTH, -16.5))
    for i, s in enumerate((2, 5, 8, 10.6, 13.05, 15.5, 18.1, 21.1, 24.1)):
        width = 1.9 if i != 4 else 2.4
        w.panel(s, .8, width, 2.5, ROOM if i in (1, 4, 6) else PANE, .05)
        if m.detail:
            for t in (-.5, 0, .5):
                w.panel(s + t*width, .8, .09, 2.5, FRAME, .09)
    for x in (-9, 0, 9):
        m.light(x, -18.8, 2.9, 5.5, "ffc083")
    # Canvas awnings. The two halves differ in the 2026 overhead photograph.
    for x0, x1, tint in ((-12.6, -2.6, GREEN), (2.8, 13, GOLD)):
        hi, lo, back, edge = 3.55, 2.62, -21.02, -23.75
        a, b, c, d = (x0, edge, lo), (x1, edge, lo), (x1, back, hi), (x0, back, hi)
        m.quad(a, b, c, d, tint)
        m.quad(*[(x, y, z-.06) for x, y, z in (d, c, b, a)], tint)
        m.quad((x0, edge, lo-.3), (x1, edge, lo-.3), b, a, FRAME)
        m.quad((x1, edge+.03, lo-.3), (x0, edge+.03, lo-.3), (x0, edge+.03, lo), (x1, edge+.03, lo), FRAME)


def rooftop(m):
    # Stair and lift lobby running forward to the pylon.
    m.box(0, -14.9, DECK, 4.4, 6, 15.45-DECK, WALL, top=FLOOR, bottom=False)
    m.box(1.3, -9.9, DECK, 9.1, 4.2, 15.9-DECK, WALL, top=FLOOR, bottom=False)
    m.box(2.78, -8.9, 15.45, 3.03, 3.8, 19.15-15.45, WALL, top=FLOOR, bottom=False)
    front = m.wall((-3.25, -12), (5.85, -12))
    front.panel(8, 12.05, 1, 2.1, ROOM, .05)
    for side in (-1, 1):
        # Sloping sun deck up to a raised plunge pool.
        a, b = sorted((side*3.9, side*12.5))
        m.quad((a, -15.3, 12.8), (b, -15.3, 12.8), (b, -11.3, 12), (a, -11.3, 12), "bfb6a4")
        for x, flip in ((a, 1), (b, 0)):
            tri = [(x, -15.3, DECK), (x, -15.3, 12.8), (x, -11.3, 12)]
            m.tri(*(tri if flip else tri[::-1]), WALL)
        x = side*7.95
        m.box(x, -16.2, DECK, 7.3, 1.8, .75, clear_glass("9ed4dc") if m.detail else "9cc6cb",
              top=False, bottom=False)
        m.box(x, -16.2, 12.45, 6.95, 1.45, .15, water("4aa9b8"), bottom=False)
        for y in (-17, -15.4):
            m.box(x, y, 12.68, 7.3, .2, .12, FRAME)
        for t in (-3.55, 3.55):
            m.box(x+t, -16.2, 12.68, .2, 1.4, .12, FRAME)
        if m.detail:
            for i in range(6):
                q = x - 3.1 + 1.24*i
                m.quad((q-.3, -14.6, 12.86), (q+.3, -14.6, 12.86), (q+.3, -12.9, 12.52), (q-.3, -12.9, 12.52), "f7f5ee")
        # Pipe rail on the front parapet and its return.
        post = [(side*(6.2 + 1.35*i), FRONT+.14) for i in range(6)] + [(side*12.91, -16)]
        for p in post if m.detail else (post[0], post[5], post[6]):
            m.wire((*p, PARAPET), (*p, 13.3), .03, STEEL)
        for z in (12.7, 13, 13.3):
            m.wire((*post[0], z), (*post[5], z), .028, STEEL)
            m.wire((*post[5], z), (*post[6], z), .028, STEEL)
    # Air handling plant, placed from the survey.
    for x, y, w, d, top in ((5.45, 9, 2.6, 3.9, 17.3), (4.65, 2.1, 3, 2.2, 17.3),
                            (-8.35, 15.1, 4.9, 1.7, 16.5), (-3.15, 14.4, 3.2, .9, 17.05),
                            (1.05, 13.9, 1.6, 1.7, 16.8), (6.4, -2.5, 2.3, 2.7, 16.4)):
        m.box(x, y, ROOF, w, d, top-ROOF, UNIT, bottom=False)
        if m.detail and w > 2.2 and d > 1.5:
            n = max(1, int(w/1.4))
            for i in range(n):
                m.column(x + w*((i+.5)/n-.5), y, top, .48, .12, "6f7677", 10)
    for x0, x1, y0, y1 in ((2.7, 7.6, 6, 14), (2.3, 7.6, -.1, 5.4)):
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            m.wire((*a, 16.6), (*b, 16.6), .05, UNIT)
            if m.detail:
                m.wire((*a, 16.05), (*b, 16.05), .04, UNIT)
                m.wire((*a, ROOF), (*a, 16.6), .05, UNIT)


def court(m):
    m.box(-8.6, 1.5, 0, 10.4, 10.7, .12, pavers("b9aa96"), bottom=False)
    m.box(-12.3, -1.3, .12, 3.6, 3, 2.75, WALL, top=FLOOR, bottom=False)
    m.box(-4.55, 2.2, .12, 1.6, 7, .45, "8a9a6b", bottom=False)
    m.box(-9.5, 5.9, .12, 8, 1.5, .45, "8a9a6b", bottom=False)
    for x, y, h in ((-4.7, 4.6, 7.2), (-4.8, .7, 6.4), (-7.6, 5.7, 6.7), (-11.6, 5.6, 6.6)):
        m.tree(x, y, .3, h, "palm")
    m.light(-8.6, 1.6, 2.2, 4, "ffc58c")


def build(m):
    body(m)
    plain_sides(m)
    wings(m)
    pylon(m)
    porch(m)
    rooftop(m)
    court(m)
