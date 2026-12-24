"""100 Stockton Street, San Francisco. Local metres, see source.json.

+X runs east along O'Farrell Street and +Y north up Stockton Street. Zero is
the city terrain at the anchor, 15.84 m on the survey datum.
"""
from art import ashlar, glass, metal, warm, window

W, E, S, N = -34.4, 32.45, -21.7, 20.3     # upper facade planes
PLACE = dict(
    name="100 Stockton Street", at=[-122.4059715, 37.7869839], angle=8.995,
    group="building", order=96, detail=58,
    view=[-10, -6, 19, 18.75, 60, 40],
    replace=[[[W, S], [E, S], [E, .7], [25.7, .7], [25.7, 9.2],
              [44.6, 9.2], [44.6, 20.6], [W, N]]])

TILE = "e9e7e1"                 # white terra cotta
SHADE = "d9d7d1"
STONE = ashlar("e4e1da")
ROOF = "e2e2de"
DECK = "c3beb5"
BLANK = "cbc6bc"
DARK = metal("363a40")
SOFFIT = metal("555a61")
PANE = glass("3d5160")
STORE = glass("2c3942")
DECKZ, ROOFZ, RIM = 10.35, 32.45, 33.1
FLOORS = [18.85, 23.2, 27.55, RIM]
INSET = 3.1                     # depth of the third-floor terrace


def between(knots, x):
    for (a, p), (b, q) in zip(knots, knots[1:]):
        if x <= b:
            return p + (q - p) * max(0, x - a) / (b - a)
    return knots[-1][1]


# Both the hanging facade and the top of the base fold along the street.
SOUTH = dict(a=(W, S), b=(E, S), bays=21,
             hem=[(0, 17.05), (44.57, 12.6), (66.85, 14.2)],
             ledge=[(0, 10.89), (31.83, 11.43), (44.57, 10.48), (99, 10.48)])
WEST = dict(a=(W, N), b=(W, S), bays=13,
            hem=[(0, 14.1), (12.92, 14.15), (42, 17.05)],
            ledge=[(0, 10.9), (9.69, 11.45), (42, 10.89)])


def cell(m, wall, a, b, lo, hi, rim, side, sill, head, depth, face, pane):
    """One framed opening. lo and hi are the levels at the left and right."""
    def ring(l, r, u, d, out):
        return [wall.pt(a+l, lo[0]+u, out), wall.pt(b-r, lo[1]+u, out),
                wall.pt(b-r, hi[1]-d, out), wall.pt(a+l, hi[0]-d, out)]
    if not m.detail:
        m.quad(*ring(0, 0, 0, 0, 0), face)
        m.quad(*ring(side, side, sill, head, .07), pane)
        return
    outer = ring(0, 0, 0, 0, 0)
    lip = ring(rim, rim, rim, rim, 0)
    back = ring(side, side, sill, head, -depth)
    for i in range(4):
        j = (i+1) % 4
        m.quad(outer[i], outer[j], lip[j], lip[i], face)
        m.quad(lip[i], lip[j], back[j], back[i], face)
    m.quad(*back, pane)


def facade(m, f, salt):
    wall = m.wall(f["a"], f["b"])
    step = wall.length / f["bays"]
    for i in range(f["bays"]):
        a, b = i*step, (i+1)*step
        lo = [between(f["hem"], a), between(f["hem"], b)]
        for k, top in enumerate(FLOORS):
            # Scattered rooms stay lit at both levels of detail.
            n = (i*37 + k*61 + salt*17 + i*i*5) % 23
            pane = window("6b6f6c") if n in (2, 11) else warm("5f676a") if n in (5, 17) else PANE
            cell(m, wall, a, b, lo, [top, top], .17, .47, .5,
                 1.25 if k == 3 else .62, .62, TILE, pane)
            lo = [top, top]
    return wall


def base(m, f, ends, salt):
    """Two retail floors in a wide terra cotta frame."""
    wall = m.wall(f["a"], f["b"])
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        top = [between(f["ledge"], a), between(f["ledge"], b)]
        # The lower opening reaches below the falling street.
        for k, (lo, hi) in enumerate((([-2, -2], [6, 6]), ([6, 6], top))):
            cell(m, wall, a, b, lo, hi, .43, .43, .1 if k == 0 else .3,
                 .3 if k == 0 else .45, .5, STONE, STORE)
            third = (b-a-.86)/3
            for j in range(3 if b-a > 5 else 1):
                if (i*5 + j*7 + k*3 + salt) % 11 not in (1, 6):
                    continue
                s = a+.43+third*(j+.5) if b-a > 5 else (a+b)/2
                w = third-.16 if b-a > 5 else b-a-1.1
                h = 3.4 if k == 0 else 3.3
                wall.panel(s, (2.05 if k == 0 else 6.5), w, h, warm("76705f"),
                           -.44 if m.detail else .12)
            if m.detail and b-a > 5:
                for j in (1, 2):
                    s = a+.43+third*j
                    z = max(lo)+.3
                    wall.box(s, z, .1, .12, hi[0]+(hi[1]-hi[0])*j/3-.5-z, DARK, -.42, top=False)
    # A real thickness for the parapet around the terrace.
    knots = sorted({ends[0], ends[-1], *(s for s, _ in f["ledge"] if s < ends[-1])})
    for a, b in zip(knots, knots[1:]):
        p, q = between(f["ledge"], a), between(f["ledge"], b)
        m.quad(wall.pt(a, p), wall.pt(b, q), wall.pt(b, q, -.6), wall.pt(a, p, -.6), TILE)
        m.quad(wall.pt(b, DECKZ, -.6), wall.pt(a, DECKZ, -.6),
               wall.pt(a, p, -.6), wall.pt(b, q, -.6), SHADE)
    return wall


def terrace(m, f, start, stop, foot, salt):
    """Dark glazing under a folded metal soffit, set back from the street."""
    wall = m.wall(f["a"], f["b"])
    length = wall.length
    knots = [s for s, _ in f["hem"]]
    for a, b in zip(knots, knots[1:]):
        p, q = between(f["hem"], a), between(f["hem"], b)
        # Mitre the southwest corner, where both soffits meet.
        c, d = max(a, start), min(b, stop)
        m.quad(wall.pt(d, between(f["hem"], d), -INSET), wall.pt(c, between(f["hem"], c), -INSET),
               wall.pt(a, p), wall.pt(b, q), SOFFIT)
        m.quad(wall.pt(c, foot(c), -INSET), wall.pt(d, foot(d), -INSET),
               wall.pt(d, between(f["hem"], d), -INSET),
               wall.pt(c, between(f["hem"], c), -INSET), STORE)
    step = length / f["bays"]
    for i in range(f["bays"]):
        s = (i+.5)*step
        if not start+1 < s < stop-1:
            continue
        z = foot(s)+(.25 if foot(s) > 5 else 1.3)
        if (i*7+salt) % 9 in (1, 4, 5):
            wall.panel(s, z, step-.5, 2.3 if foot(s) > 5 else 3.1, warm("6d695e"), -INSET+.06)
        if m.detail:
            top = between(f["hem"], s-step/2) - .05
            wall.box(s-step/2, foot(s), .11, .16, top-foot(s), DARK, -INSET+.06, top=False)


def box(m, a, b, c, d, z, top, tint, cap=None):
    """A box from its west, east, south and north limits."""
    m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, tint, top=cap, bottom=False)


def build(m):
    facade(m, SOUTH, 1)
    facade(m, WEST, 8)

    bay = (E-W)/21
    south_end = 18*bay+.45
    base(m, SOUTH, [i*bay*2 for i in range(9)]+[south_end], 2)
    up = (N-S)/13
    base(m, WEST, [0, up]+[up*(1+2*i) for i in range(1, 7)], 7)

    # Terrace floors, the open southeast entrance and the end of the base.
    x = W+south_end
    m.quad((W+.6, S+.6, DECKZ), (x, S+.6, DECKZ), (x, S+INSET, DECKZ), (W+.6, S+INSET, DECKZ), DECK)
    m.quad((W+.6, S+INSET, DECKZ), (W+INSET, S+INSET, DECKZ), (W+INSET, N, DECKZ), (W+.6, N, DECKZ), DECK)
    m.quad((x, S, -2), (x, S+INSET, -2), (x, S+INSET, 10.48), (x, S, 10.48), STONE)
    terrace(m, SOUTH, INSET, E-W, lambda s: DECKZ if s < south_end+.1 else -2, 3)
    terrace(m, WEST, 0, N-S-INSET, lambda s: DECKZ, 5)
    m.quad((W, N, DECKZ), (W+INSET, N, DECKZ), (W+INSET, N, 14.1), (W, N, 14.1), DARK)
    m.quad((E, S+INSET, -2), (E, S, -2), (E, S, 14.2), (E, S+INSET, 14.2), BLANK)

    # Party walls and the main roof. O'Farrell's neighbour fills the notch.
    ring = [(W, S), (E, S), (E, .7), (25.7, .7), (25.7, 9.2), (44.6, 9.2), (44.6, 20.6), (W, N)]
    for a, b in zip(ring[1:-1], ring[2:]):
        m.quad((*a, -2), (*b, -2), (*b, ROOFZ), (*a, ROOFZ), BLANK)
    m.cap(ring, ROOFZ, DECK)
    # Lower infill beside the department store to the north.
    m.box(-17.4, 20.72, -2, 34, .8, 27.2, BLANK, bottom=False)

    # Broad terra cotta coping on the street sides.
    m.quad((W, S, RIM), (E, S, RIM), (E, S+.9, RIM), (W+.9, S+.9, RIM), TILE)
    m.quad((W, S, RIM), (W+.9, S+.9, RIM), (W+.9, N, RIM), (W, N, RIM), TILE)
    m.quad((E, S+.9, ROOFZ), (W+.9, S+.9, ROOFZ), (W+.9, S+.9, RIM), (E, S+.9, RIM), SHADE)
    m.quad((W+.9, S+.9, ROOFZ), (W+.9, N, ROOFZ), (W+.9, N, RIM), (W+.9, S+.9, RIM), SHADE)
    box(m, W, -1, N-.35, N, ROOFZ, RIM, SHADE)
    box(m, 44.25, 44.6, 9.2, 20.6, ROOFZ, RIM, SHADE)

    # Glass restaurant pavilion with a dark fascia and white roof.
    main = [(-26, -15.6), (15, -15.6), (15, -14), (20, -14), (20, -15.6), (E-.1, -15.6),
            (E-.1, -5), (25.7, -5), (25.7, 6.7), (12, 6.7), (12, 13.6), (-6, 13.6), (-6, 5.5), (-26, 5.5)]
    m.sides(main, ROOFZ, main, 36.35, glass("3a474d"))
    m.sides(main, 36.35, main, 37.25, DARK)
    m.cap(main, 37.25, ROOF)
    # Raised volumes measured above the pavilion and along the north edge.
    box(m, 12, 25.5, 6.7, 14.8, ROOFZ, 39.75, metal("8f9698"), ROOF)
    box(m, 11.3, 31, 14.8, 20.25, ROOFZ, 37.2, metal("9aa0a1"), ROOF)
    box(m, 25.5, 31, 13, 14.8, ROOFZ, 37.2, metal("9aa0a1"), ROOF)
    box(m, 15, 29.6, -13.9, -6, 37.25, 38.1, metal("a9a89f"), ROOF)
    box(m, 34.3, 39.4, 10.2, 17.9, ROOFZ, 37.45, metal("8b9294"), metal("a7adae"))
    # West rooms of the pavilion glow a little after dark.
    west = m.wall((-26, 5.5), (-26, -15.6))
    south = m.wall((-26, -15.6), (15, -15.6))
    for wall, count, bright in ((west, 7, (1, 4)), (south, 13, (2, 3, 7, 11))):
        step = wall.length/count
        for i in range(count):
            if i in bright:
                wall.panel((i+.5)*step, ROOFZ+.25, step-.3, 3.3, warm("777468"), .05)
            if m.detail:
                wall.box(i*step, ROOFZ, .14, .16, 3.9, DARK, .04, top=False)

    # Planting beds, a round seating area and a skylight on the north terrace.
    green = "71836a"
    box(m, -21, -15.2, 16.2, 19.2, ROOFZ, 33.4, "8b8a83", green)
    box(m, -14.5, -6.8, 14.9, 17, ROOFZ, 33.2, "8b8a83", green)
    box(m, -.4, 7.9, 15.6, 18.6, ROOFZ, 32.85, metal("b9c0c0"), glass("54757a"))
    if not m.detail:
        return
    m.column(-21.8, 11, ROOFZ, 3.7, .07, "aaa59b", 24)
    m.column(-21.8, 11, ROOFZ+.07, 1.0, .4, "6d6c69", 12)
    box(m, -17, -7.2, 5.9, 13.2, ROOFZ, ROOFZ+.1, "d6d2c9")
    box(m, -31.6, -29.8, -12, -3.5, ROOFZ, 33.0, "8b8a83", green)
    box(m, -31.6, -29.8, .5, 7, ROOFZ, 33.0, "8b8a83", green)
    for x, y in ((15.3, 5.4), (19.8, 5.2), (21.6, 2)):
        m.box(x, y, 37.25, 1.9, 1.6, .75, metal("b7bcbb"), bottom=False)
    for x in (24.2, 27):
        m.box(x, -8.1, 38.1, 1.6, 1.5, .55, metal("b7bcbb"), bottom=False)
    # Louvre courses on the screened equipment.
    for z in (33.7, 35, 36.3):
        box(m, 34.24, 39.46, 10.14, 17.96, z, z+.22, metal("69737a"))
    # Small fittings on the recessed terrace, with soft pools below.
    for x in (-27, -18, -9, 0, 9):
        m.light(x, S+2.2, DECKZ+1.9, 3.2, "ffcf94", False)
    for y in (-13, -4, 5, 14):
        m.light(W+2.2, y, DECKZ+1.9, 3.2, "ffcf94", False)
