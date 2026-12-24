"""Hotel Nikko, 222 Mason Street. Local metres, +Y towards O'Farrell. See source.json."""
from art import glass, lit, metal, warm

PLACE = dict(name="Hotel Nikko San Francisco", at=[-122.4092803, 37.7858639],
             angle=8.7, group="building", order=74, detail=54,
             view=[3, 4, 42, 17.8, 58, 140],
             replace=[[(-18.7, -48), (6.4, -48), (6.4, -7), (23, -7), (23, 5.7),
                       (26.7, 5.7), (26.7, 34.7), (-18.7, 34.7)]])

STONE, TRIM, SHADE = "dad4c8", "e6e1d6", "c4beb2"
ROOF, DECK = "cfc8bb", "b7b4ac"
PANE = [glass("4b565d"), glass("56646b"), glass("8d9a9d")]
DARK, FRAME = glass("343d43"), metal("77848a")
WARM = [warm("ead6b0"), warm("e2c79a")]

W, E, S, N = -18.9, 27, -3.6, 35      # tower edges
CW, CE = -11.2, 19.6                 # taller gabled core
BASE, FLOOR = 20.9, 3.05
BAYS = [-6.5, -2.22, 2.06, 6.34, 10.62, 14.9]


def pick(floor, column, side):
    n = (floor*37 + column*61 + side*89 + floor*column*13) % 101
    return WARM[n % 2] if n < 13 else PANE[n % 3]


def shelf(wall, s, z, w, h, back, front, tint, top, ends=False, under=False):
    """Only the faces of a ledge that can be seen from the street or above."""
    m, a, b = wall.model, s-w/2, s+w/2
    wall.panel(s, z, w, h, tint, front)
    m.quad(wall.pt(a, z+h, front), wall.pt(b, z+h, front),
           wall.pt(b, z+h, back), wall.pt(a, z+h, back), top)
    if ends:
        for u, v, t in ((a, back, front), (b, front, back)):
            m.quad(wall.pt(u, z, v), wall.pt(u, z, t), wall.pt(u, z+h, t), wall.pt(u, z+h, v), tint)
    if under:
        m.quad(wall.pt(a, z, back), wall.pt(b, z, back),
               wall.pt(b, z, front), wall.pt(a, z, front), tint)


def tower(m):
    # The notches at three corners hold glass bays. Two broad faces are recessed.
    a, b, r = BAYS[0], BAYS[-1], .85
    full = [(-15, S), (a, S), (a, S+r), (b, S+r), (b, S), (23.2, S), (23.2, 5.3), (E, 5.3),
            (E, 31), (23.2, 31), (23.2, N), (b, N), (b, N-r), (a, N-r), (a, N),
            (-15, N), (-15, 31), (W, 31), (W, 1), (-15, 1)]
    m.prism(full, 20.5, 66, STONE, DECK)
    cross = [(CW, S), (a, S), (a, S+r), (b, S+r), (b, S), (CE, S), (CE, 5.3), (E, 5.3),
             (E, 27), (CE, 27), (CE, N), (b, N), (b, N-r), (a, N-r), (a, N),
             (CW, N), (CW, 27), (W, 27), (W, 5.3), (CW, 5.3)]
    m.prism(cross, 66, 75.7, STONE, ROOF)
    for x0, x1, y0, y1 in ((-15, CW, 27, 31), (-15, CW, 1, 5.3), (CE, 23.2, 27, 31)):
        m.box((x0+x1)/2, (y0+y1)/2, 66, x1-x0, y1-y0, 3, STONE, top=DECK, bottom=False)

    # Lower side wings, with clipped shoulders.
    for x0, x1, inner, slope in ((W, CW, CW, -14), (CE, E, CE, 22.4)):
        p = [(5.3, 75.7), (27, 75.7), (23.6, 78.7), (8.7, 78.7)]
        for x, order in ((x1, p), (x0, p[::-1])):
            m.quad(*[(x, y, z) for y, z in order], STONE)
        for (y, z), (v, h) in ((p[1], p[2]), (p[2], p[3]), (p[3], p[0])):
            m.quad((x0, y, z), (x1, y, z), (x1, v, h), (x0, v, h), ROOF)
        left, right = sorted((inner, slope))
        zl, zr = (78.7, 81) if inner == CW else (81, 78.7)
        m.quad((left, 8.7, zl), (right, 8.7, zr), (right, 23.6, zr), (left, 23.6, zl), ROOF)
        for y, flip in ((8.7, False), (23.6, True)):
            t = [(left, y, 78.7), (right, y, 78.7), (inner, y, 81)]
            m.tri(*(t[::-1] if flip else t), STONE)

    # Twin roof planes rise to ridges on either side of an equipment valley.
    def slab(y0, z0, y1, z1, x0, x1, tint):
        m.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), tint)
    slab(S, 75.7, 13.5, 89.3, CW, CE, ROOF)
    slab(18.2, 89.3, N, 75.7, CW, CE, ROOF)
    for x, flip in ((CW, True), (CE, False)):
        for p in ([(S, 75.7), (13.5, 75.7), (13.5, 89.3)],
                  [(18.2, 75.7), (N, 75.7), (18.2, 89.3)],
                  [(13.5, 75.7), (18.2, 75.7), (18.2, 81), (13.5, 81)]):
            q = [(x, y, z) for y, z in (p[::-1] if flip else p)]
            (m.quad if len(q) == 4 else m.tri)(*q, STONE)
    valley = [(CW, 81), (-4.5, 87), (12.3, 87), (CE, 81)]
    for (x, z), (u, h) in zip(valley, valley[1:]):
        m.quad((x, 13.5, z), (u, 13.5, h), (u, 18.2, h), (x, 18.2, z), DECK)
        m.quad((u, 13.5, h), (x, 13.5, z), (x, 13.5, 89.3), (u, 13.5, 89.3), STONE)
        m.quad((x, 18.2, z), (u, 18.2, h), (u, 18.2, 89.3), (x, 18.2, 89.3), STONE)
    m.box(4.3, 17, 87, 3.5, 2, 4.2, metal("d5d7d3"), bottom=False)
    m.box(10, 16.4, 87, 4.5, 2.6, 3, metal("b7bcba"), bottom=False)

    # Stepped mechanical decks cut into both slopes, with open plant wells.
    for sign, wells in ((1, [(-.7, 1.3, 28.3, 31), (7.6, 9.7, 28.3, 31)]),
                        (-1, [(-1.9, 1.4, -1.3, 4), (3, 5.5, -1.3, 4), (6.9, 10, -1.3, 4)])):
        outer, inner = (N-r, 26.6) if sign > 0 else (S+r, 5)
        y0, y1 = sorted((outer, inner))
        plan = [(BAYS[1], y0), (BAYS[4], y0), (BAYS[4], y1), (BAYS[1], y1)]
        holes = [[(x0, v0), (x0, v1), (x1, v1), (x1, v0)] for x0, x1, v0, v1 in wells]
        m.sides(plan, 75, plan, 81, STONE)
        m.cap(plan, 81, DECK, holes)
        for hole in holes:
            m.sides(hole, 78.2, hole, 81, SHADE)
            m.cap(hole[::-1], 78.2, "777a78")
            if m.detail:
                xs, ys = [p[0] for p in hole], [p[1] for p in hole]
                for k in (.27, .73):
                    m.column(sum(xs)/4, min(ys)+(max(ys)-min(ys))*k, 78.2, .75, 1.3,
                             metal("9ba19f"), 10, cap=metal("4e565a"))
        for i in (0, 4):
            u = (outer + sign*-3.2)
            m.box((BAYS[i]+BAYS[i+1])/2, (outer+u)/2, 75, BAYS[i+1]-BAYS[i], 3.2, 3.5,
                  STONE, top=DECK, bottom=False)
        y = 25.4 if sign > 0 else 6.2
        m.box(4.3, y, 80.5, 9.8, 2.5, 3.5, STONE, top=DECK, bottom=False)

    # Room bays: punched windows at the sides, a deep concrete grid in the centre.
    def windows(wall, column, side, s, top, width=1.9, out=.05):
        for f in range(20):
            z = BASE + FLOOR*f + .75
            if z + 2 > top:
                break
            wall.panel(s, z, width, 1.75, pick(f, column, side), out)

    for side, (wall, at) in enumerate((
            (m.wall((W, S), (E, S)), lambda x: x-W),
            (m.wall((E, N), (W, N)), lambda x: E-x))):
        plain = [(-13.1, 65.4), (-8.9, 75.4), (17.2, 75.4), (21.4, 65.4)]
        for c, (x, top) in enumerate(plain):
            windows(wall, c, side, at(x), top)
        for c in range(5):
            x = (BAYS[c]+BAYS[c+1])/2
            top = 78.3 if c in (0, 4) else 81
            windows(wall, c+5, side, at(x), top, 3.35, -r+.05)
            for f in range(20):
                z = BASE + FLOOR*f - .45
                if z + .5 > top - .5:
                    break
                shelf(wall, at(x), z, 3.7, 1.05, -r, 0, STONE, TRIM, under=m.detail)
            shelf(wall, at(x), top-.65, 4.28, .7, -r, .02, TRIM, TRIM, under=True)
        for i, x in enumerate(BAYS):
            top = 78.5 if i in (0, 5) else 81
            wall.box(at(x), 20.5, .62, r+.12, top-20.5, STONE, -r/2+.06, top=TRIM)
    for side, wall in ((2, m.wall((W, N), (W, S))), (3, m.wall((E, S), (E, N)))):
        ys = [7.2, 10.8, 14.4, 18, 21.6, 25.2]
        for c, y in enumerate(ys):
            windows(wall, c, side, N-y if side == 2 else y-S,
                    75.4 if c in (0, 5) else 78.5, 1.65)
        for c, y in enumerate([29] + ([3.1] if side == 2 else [])):
            windows(wall, c+6, side, N-y if side == 2 else y-S, 65.4, 1.65)

    # Glazed corner bays stop well below the neighbouring concrete shoulders.
    for k, (x0, x1, y0, y1, faces) in enumerate((
            (W, -15, 31, N, "wn"), (23.2, E, 31, N, "en"), (W, -15, S, 1, "ws"))):
        m.box((x0+x1)/2, (y0+y1)/2, 20.5, x1-x0, y1-y0, 40, glass("93a5aa"),
              top=DECK, bottom=False)
        for face in faces:
            wall = m.wall(*{"w": ((x0, y1), (x0, y0)), "e": ((x1, y0), (x1, y1)),
                            "s": ((x0, y0), (x1, y0)), "n": ((x1, y1), (x0, y1))}[face])
            half = wall.length/2
            for f in range(14):
                z = 20.6 + FLOOR*f
                if z > 60:
                    break
                wall.panel(half, z, wall.length, .85, FRAME, .06)
                if (f*7 + k*5) % 9 < 2 and z < 57:
                    wall.panel(half, z+.95, wall.length*.86, 1.9, WARM[f % 2], .05)
            if m.detail:
                for s in (.08, half, wall.length-.08):
                    wall.box(s, 20.5, .14, .14, 39.9, FRAME, .07)
        m.edge([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 60.5, .14, FRAME, 4)


def podium(m):
    top = [(W, -48.4), (6.7, -48.2), (6.7, -7.2), (23.2, -7.2),
           (23.2, 5.3), (E, 5.3), (E, N), (W, N)]
    # Sidewalks drop from O'Farrell and Mason towards Ellis, so walls go below zero.
    low = [(W, -48.4), (6.7, -48.2), (6.7, -7.2), (23.2, -7.2), (23.2, 5.3), (E, 5.3),
           (E, 31), (-15.2, 31), (-15.2, -12), (W, -12)]
    m.prism(low, -6, 9.6, SHADE, cap=False)
    m.prism(top, 9.6, 20.5, STONE, DECK, bottom=True)
    for ring, z, h, out in ((top, 20, .75, .28), (top, 9.7, .55, .22)):
        for wall in m.walls(ring):
            wall.box(wall.length/2, z, wall.length+out*2, .5, h, TRIM, out-.25)

    west, north = m.wall((W, N), (W, -48.4)), m.wall((E, N), (W, N))
    east, south = m.wall((E, 5.3), (E, N)), m.wall((W, -48.4), (6.7, -48.2))

    def bay(wall, s, k):
        wall.panel(s, 12.3, 2.7, 7.2, DARK, .05)
        shelf(wall, s, 12.2, 2.3, 3.6, .03, .98, metal("a9b1ae"), TRIM, True, m.detail)
        wall.panel(s, 12.6, 1.95, 2.8, WARM[0] if k % 7 == 2 else glass("83969a"), 1.02)
        if m.detail:
            wall.box(s, 11.75, 1.8, .7, .45, TRIM, .36)
    for i in range(17):
        bay(west, 2.7+4.16*i, i)
    for i in range(11):
        bay(north, 2.3+4.13*i, i+3)
    for i in range(7):
        bay(east, 2.4+4.13*i, i+5)
        east.panel(2.4+4.13*i, .3, 2.8, 8.4, DARK)
    for i in range(3):
        bay(south, 11.3+4*i, i)
    south.panel(15.3, 4.6, 11.2, 4.5, DARK)
    south.panel(15.3, -5, 8, 6.8, glass("2b3033"))
    if m.detail:
        for i in range(6):
            south.box(9.8+2.2*i, 4.6, .16, .16, 4.5, FRAME, .1)
        south.box(15.3, 6.7, 11.2, .16, .25, FRAME, .1)

    # Paired-street arcade. Lobby light sits between, rather than across, its bays.
    for i in range(12):
        if i:
            west.box(.75+4.16*i, -4, 1.5, 1.5, 13.6, STONE, -.8, top=False)
        north.box(.8+4.04*i-(.1 if i == 11 else 0), -4, 1.5, 1.5, 13.6, STONE, -.8, top=False)
    inner_w, inner_n = m.wall((-15.2, 31), (-15.2, -12)), m.wall((E, 31), (-15.2, 31))
    for wall, count in ((inner_w, 10), (inner_n, 10)):
        for i in range(count):
            if m.detail or i in (3, 5):
                wall.panel(wall.length*(i+.5)/count, 1.2, 2.9, 5.6,
                           WARM[1] if i in (3, 5) else DARK, .06)
    for i in range(5):
        west.panel(50.4+4.16*i, .2, 2.7, 8.2, DARK)
    for wall, s in ((west, 21.5), (north, 23)):
        wall.box(s, 6.1, 5.4, 3.2, .3, metal("687c76"), 1.3)
        if m.detail:
            wall.panel(s, 6.12, 5, .2, lit("ffd59a"), 2.94)

    # Glass pool atrium on the terrace, with a raised central gutter.
    y0, y1, z0, z1 = -39.4, -13.9, 23, 30.5
    m.box(-4.8, (y0+y1)/2, 20.5, 21, y1-y0, z0-20.5, metal("c9cbc5"), bottom=False)
    pool = glass("4d6373")
    m.quad((-15.3, y0, z0), (-5.4, y0, z1), (-5.4, y1, z1), (-15.3, y1, z0), pool)
    m.quad((-4.2, y0, z1), (5.7, y0, z0), (5.7, y1, z0), (-4.2, y1, z1), pool)
    m.box(-4.8, (y0+y1)/2, z1-.7, 1.2, y1-y0, .6, metal("d5d7d1"), bottom=False)
    end = [(-15.3, z0), (5.7, z0), (-4.2, z1), (-5.4, z1)]
    m.quad(*[(x, y0, z) for x, z in end], pool)
    m.quad(*[(x, y1, z) for x, z in end[::-1]], pool)
    rail = metal("d9dbd5")
    for i in range(9 if m.detail else 2):
        y = y0 + (y1-y0)*i/(8 if m.detail else 1)
        m.beam((-15.3, y, z0+.05), (-5.4, y, z1+.05), .12, rail, 4)
        m.beam((-4.2, y, z1+.05), (5.7, y, z0+.05), .12, rail, 4)
    # Lower sloped ends either side of the atrium.
    for y, v, a, b in ((-45.2, y0, 21, 24.5), (y1, -9.5, 25, 23)):
        plan = [(-10.4, y), (.7, y), (.7, v), (-10.4, v)]
        for (p, h), (q, k) in zip(zip(plan, (a, a, b, b)), zip(plan[1:]+plan[:1], (a, b, b, a))):
            m.quad((*p, 20.5), (*q, 20.5), (*q, k), (*p, h), "d2cec3")
        m.quad(*[(*p, h) for p, h in zip(plan, (a, a, b, b))], metal("c4c8c4"))
    m.box(-4.8, -6.6, 20.5, 4.6, 5.8, 2.6, STONE, top=DECK, bottom=False)


def build(m):
    podium(m)
    tower(m)
