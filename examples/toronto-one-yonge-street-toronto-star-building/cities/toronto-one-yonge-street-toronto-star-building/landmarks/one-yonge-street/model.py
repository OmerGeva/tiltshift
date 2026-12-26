"""One Yonge Street, the former Toronto Star building, at Queens Quay."""
from art import glass, metal, rectangle, standing_seam, warm

# Outlines, in metres on the building's own axes, from the City of Toronto massing.
OUTLINE = [(-19.7, -20.1), (20.5, -20.1), (20.5, -4.2), (27.2, -4.2), (27.2, -12.1), (33.1, -12.1),
           (33.1, -8.6), (94.1, -8.6), (94.1, -12.1), (99.4, -12.1), (99.4, 1.6), (102.2, 1.6),
           (102.4, 62.4), (51.4, 61.8), (51.4, 64.2), (45.2, 64.2), (45.2, 61.8), (-5.7, 62.3),
           (-5.7, 24.8), (4.2, 24.8), (4.2, 20.3), (-19.7, 20.3)]
GROUND = [(-21, -21.3), (21.7, -21.3), (21.7, -13.3), (103.5, -13.3), (103.5, 63.7), (52.6, 63.7),
          (52.6, 65.4), (44, 65.4), (44, 63.7), (-6.1, 63.7), (-6.1, 21.6), (-21, 21.6)]

PLACE = dict(name="One Yonge Street", at=[-79.3744479, 43.6423443], angle=20.5,
             group="attraction", view=[26, 6, 40, 17.55, 57, 14], detail=60,
             replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

CONCRETE, PALE, SHADE = "9b9182", "aaa091", "83796c"
ROOF, GRAVEL, DECK, PAVING = "857c74", "a39a8b", "aaa08f", "a8a196"
BROWN, MAROON, LOUVRE = "5c4840", standing_seam("5d3d3d"), "4c4543"
GLASS, LOBBY, FRAME = glass("35424c"), glass("475961"), metal("363636")
SKYLIGHT, STEEL, WHITE = glass("839ba5"), metal("a7abaa"), "d4d2ca"

W, S, E, N = -19.7, -20.1, 20.5, 20.3
TOP, ATTIC, CORNER = 100.6, 93.9, 2.1
FLOORS = [7.9+4.7*i for i in range(3)] + [22+3.62*i for i in range(20)]


def chamfer(w, s, e, n, c):
    return [(w+c, s), (e-c, s), (e, s+c), (e, n-c), (e-c, n), (w+c, n), (w, n-c), (w, s+c)]


def slab(m, w, s, e, n, z, top, tint, cap=None):
    m.prism([(w, s), (e, s), (e, n), (w, n)], z, top, tint, cap)


def tower(m):
    slab(m, W+2.4, S+2.4, E-2.4, N-2.4, 0, 7.5, LOBBY, False)
    m.prism(rectangle((W+E)/2, (S+N)/2, E-W-2.2, N-S-2.2), 7.4, ATTIC, GLASS, cap=False)
    c = .75
    for ring in ([(W+c, S), (W+CORNER, S), (W+CORNER, S+CORNER), (W, S+CORNER), (W, S+c)],
                 [(E-CORNER, S), (E-c, S), (E, S+c), (E, S+CORNER), (E-CORNER, S+CORNER)],
                 [(E, N-CORNER), (E, N-c), (E-c, N), (E-CORNER, N), (E-CORNER, N-CORNER)],
                 [(W+CORNER, N), (W+c, N), (W, N-c), (W, N-CORNER), (W+CORNER, N-CORNER)]):
        m.prism(ring, 0, ATTIC, CONCRETE, cap=False)

    for j, face in enumerate(m.walls([(W, S), (E, S), (E, N), (W, N)])):
        a, b = CORNER-.05, face.length-CORNER+.05
        pitch = (b-a)/5
        # Deep openings: a flat soffit, an upright beam and a sill sloped back to the glass.
        for i, z in enumerate(FLOORS):
            low, high, back = z-.5, z+.55, -2.45 if i == 0 else -1.12
            m.quad(face.pt(a, low, back), face.pt(b, low, back), face.pt(b, low, -.07), face.pt(a, low, -.07), SHADE)
            m.quad(face.pt(a, low, -.07), face.pt(b, low, -.07), face.pt(b, high, -.07), face.pt(a, high, -.07), CONCRETE)
            m.quad(face.pt(a, high, -.07), face.pt(b, high, -.07), face.pt(b, z+1, -1.12), face.pt(a, z+1, -1.12), PALE)
        m.quad(face.pt(a, ATTIC, -1.12), face.pt(b, ATTIC, -1.12), face.pt(b, ATTIC, 0), face.pt(a, ATTIC, 0), SHADE)
        for k in range(1, 5):
            s = a+pitch*k
            m.quad(face.pt(s-.5, 7.4), face.pt(s+.5, 7.4), face.pt(s+.5, ATTIC), face.pt(s-.5, ATTIC), CONCRETE)
            for d in (-1, 1):
                p, q = (s+d*.5, 0), (s+d*.85, -1.12)
                if d < 0:
                    p, q = q, p
                m.quad(face.pt(p[0], 7.4, p[1]), face.pt(q[0], 7.4, q[1]),
                       face.pt(q[0], ATTIC, q[1]), face.pt(p[0], ATTIC, p[1]), SHADE)
            face.box(s, 0, 1.25, 2.5, 7.4, CONCRETE, -1.25, top=False)
        for k in range(5):
            s, pane = a+pitch*(k+.5), (pitch-1.7)/5
            if m.detail:
                # Continuous strips pass behind the beams, one draw for every storey.
                for t in (-1.5, -.5, .5, 1.5):
                    face.panel(s+t*pane, 7.5, .1, ATTIC-7.5, FRAME, -1.05)
                for t in (-1.6, 0, 1.6):
                    face.panel(s+t, .1, .12, 7.3, FRAME, -2.35)
                face.panel(s, 3.1, pitch-1.2, .16, FRAME, -2.34)
            for i, z in enumerate(FLOORS):
                seed = (j*37+k*53+i*29+i*k*7+j*i*11) % 71
                if seed < 10:
                    n = 1+(seed*3+k+i) % 4
                    first = (seed+i+j) % (6-n)
                    top = (FLOORS+[ATTIC+.5])[i+1]-.5
                    face.panel(s+(first+n/2-2.5)*pane, z+1.04, n*pane-.12, top-z-1.1,
                               warm(("8c8574", "7d7d72", "9a8c70")[seed % 3]), -1.08)
            if (j+k) % 3 == 0 and j in (0, 3):
                face.panel(s, .3, 2.7, 2.65, warm("91866f"), -2.3)
        if j in (0, 3):
            m.light(*face.xy(face.length/2, .6), 3.2, 9, "ffd8a0")
    tower_roof(m)


def tower_roof(m):
    ring, inner = chamfer(W, S, E, N, .75), chamfer(W+.5, S+.5, E-.5, N-.5, .6)
    m.sides(ring, ATTIC, ring, TOP, CONCRETE)
    m.cap(ring, TOP, PALE, holes=[inner[::-1]])
    m.sides(inner[::-1], TOP-.9, inner[::-1], TOP, SHADE)
    m.cap(inner, TOP-.9, GRAVEL)
    base = TOP-.9
    slab(m, -11.5, -6.3, 7.3, 6.3, base, 102.9, CONCRETE, WHITE)
    slab(m, -11, -5.8, 6.8, 5.8, 102.9, 102.94, ROOF)
    # Low ridged vents along the north and east sides.
    for x, y, w, d, tint in ((-9, 13.6, 8.2, 3.6, metal("696b69")), (4.7, 13.6, 8.2, 3.6, metal("696b69")),
                             (14, 1.8, 3.6, 13.3, standing_seam("80584d"))):
        flat = rectangle(x, y, w, d)
        ridge = rectangle(x, y, w if w > d else .1, d if d > w else .1)
        m.prism(flat, base, base+1.7, tint, roof=ridge)
    for x, y in ((-1.2, -10), (1.3, -10), (-1.2, -13.2), (1.3, -13.2)):
        m.box(x, y, base, 1.1, 2.2, 1.4, WHITE, bottom=False)
    if m.detail:
        for x, y in ((-10, -9.6), (10, 10), (9.6, -8)):
            m.box(x, y, base, 1.5, 1.5, .6, STEEL, bottom=False)
        # Window-washing track set back from the parapet.
        for r in (1.7, 3):
            m.edge(chamfer(W+r, S+r, E-r, N-r, 2.1), base+.22, .06, STEEL, 3)
    # Three-legged radio mast beside the penthouse, height judged from photographs.
    legs = [(-2.45, 6.65), (-1.75, 6.65), (-2.1, 7.25)]
    for x, y in legs:
        m.beam((x, y, base), (x, y, 107), .11, STEEL, 3)
    if m.detail:
        for i in range(8):
            z = 100.4+i*.87
            for a, b in zip(legs, legs[1:]+legs[:1]):
                m.beam((*a, z), (*b, z+.43), .035, STEEL, 3)
    for x, y in ((-18.9, -19.3), (-9, -19.6)):
        m.beam((x, y, TOP), (x, y, 102.6), .09, STEEL, 3)


def framed(m, a, b, base, rows, bays, wall=CONCRETE, seed=0, skip=()):
    """Raised concrete grid over a dark window plane, 0.6 m deep."""
    face = m.wall(a, b)
    n, mid = face.length, face.length/2
    face.box(mid, 0, n, .6, base, wall, -.3, top=PALE)
    for k in range(bays+1):
        face.box(min(n-.5, max(.5, n*k/bays)), base, 1, .55, 24.9-base, CONCRETE, -.325, top=False)
    levels = [r[1] for r in rows]
    tops = [r[0] for r in rows[1:]]+[24.9]
    for low, high in zip(levels, tops):
        face.box(mid, low, n, .6, high-low, CONCRETE, -.3, top=PALE)
    for i, (low, high) in enumerate(rows):
        for k in range(bays):
            s, w = n*(k+.5)/bays, n/bays-1
            if k in skip:
                face.box(s, low, w+.2, .5, high-low, CONCRETE, -.32, top=False)
                continue
            face.panel(s, low, w, high-low, GLASS, -.56)
            lit = (seed+k*17+i*23+k*i*5) % 13 < 2
            if lit:
                face.panel(s-w*.2, low+.1, w*.4, high-low-.2, warm("878071"), -.52)
            if m.detail:
                for t in range(1, 4):
                    face.panel(s-w/2+w*t/4, low, .1, high-low, FRAME, -.49)


def ribbons(m):
    """South front on Queens Quay, long bands between the two stair towers."""
    face = m.wall((33.1, -8.6), (94.1, -8.6))
    n = face.length
    levels = [2.5+4.5*i for i in range(5)]
    face.box(n/2, 0, n, .7, 2.5, BROWN, -.35, top=False)
    for i, z in enumerate(levels):
        top = 24.9 if i == 4 else z+4.5
        face.box(n/2, z+2.75, n, .75, top-z-2.75, CONCRETE, -.375, top=PALE)
        if i == 0:
            face.box(n*.77, z, n*.46, .68, 2.75, BROWN, -.35, top=False)
    face.panel(n/2, 2.5, n, 22, GLASS, -.62)
    if m.detail:
        for k in range(1, 32):
            face.panel(n*k/32, 2.5, .1, 21, FRAME, -.55)
    for i, z in enumerate(levels):
        for k in range(16):
            if (k*19+i*31+i*k*3) % 23 < 3 and (i or k < 8):
                face.panel(n*(k+.5)/16, z+.1, n/32*(1+k % 2)-.15, 2.55, warm("8d8370"), -.58)


def shaft(m, w, s, e, n, side, top, chamfers=1.1):
    """Brown brick stair tower with a glazed slope on its outer side."""
    m.prism(chamfer(w, s, e, n, chamfers), 0, 24.6, BROWN)
    a, b, c, d = w+.35, s+.35, e-.35, n-.35
    low = [(a, b), (c, b), (c, d), (a, d)]
    if side == "s":
        cut = min(3.4, (d-b)*.55)
        high = [(a, b+cut), (c, b+cut), (c, d), (a, d)]
        i = 0
    elif side == "w":
        high, i = [(a+1.8, b), (c, b), (c, d), (a+1.8, d)], 3
    else:
        high, i = [(a, b), (c-1.8, b), (c-1.8, d), (a, d)], 1
    m.prism(low, 24.6, top, BROWN, roof=high)
    k = (i+1) % 4
    out = {"s": (0, -.09), "w": (-.09, 0), "e": (.09, 0)}[side]

    def pane(u, v):
        p = [low[i][q]+(low[k][q]-low[i][q])*u for q in (0, 1)]
        r = [high[i][q]+(high[k][q]-high[i][q])*u for q in (0, 1)]
        return tuple(p[q]+(r[q]-p[q])*v+out[q] for q in (0, 1))+(24.6+(top-24.6)*v+.05,)

    m.quad(pane(.09, .08), pane(.91, .08), pane(.91, .92), pane(.09, .92), SKYLIGHT)
    if m.detail:
        for u in (.09, .3, .5, .7, .91):
            m.beam(pane(u, .08), pane(u, .92), .055, STEEL, 3)
    for x, y in ((a+1.2, d-.4), (c-.4, d-.4)):
        m.beam((x, y, top-.2), (x, y, top+3.8), .07, WHITE, 3)
        if m.detail:
            m.box(x, y, top+1.5, .28, .28, 2, WHITE)


def podium(m):
    # Window planes sit 0.6 m behind the surveyed faces.
    body = [(20.2, -4.2), (27.6, -4.2), (27.6, -7.9), (98.6, -7.9), (98.6, 2), (101.6, 2),
            (101.6, 61.1), (-5, 61.1), (-5, 24.9), (4.2, 24.9), (4.2, 20), (20.2, 20)]
    m.prism(body, 0, 24.55, SHADE, DECK)
    ribbons(m)
    link = m.wall((20.5, -4.2), (27.2, -4.2))
    for i in range(5):
        z = .3+i*4.9
        link.panel(3.35, z, 6.5, 4.2, LOBBY if i == 0 else GLASS, .05)
        if m.detail:
            for t in (1.8, 3.35, 4.9):
                link.panel(t, z, .1, 4.2, FRAME, .1)
    if m.detail:
        link.panel(3.35, .3, 2.6, 2.6, warm("91866f"), .13)
    m.light(23.8, -5.5, 3, 6, "ffd8a0")

    rows = [(15.1, 18), (19.6, 23)]
    framed(m, (-5.6, 55), (-5.6, 24.8), 15.1, rows, 3, seed=4)
    framed(m, (45.4, 61.7), (-3, 61.7), 14.4, rows, 8, LOUVRE, seed=7, skip=(6,))
    framed(m, (99.6, 61.7), (51.2, 61.7), 14.4, rows, 8, LOUVRE, seed=2, skip=(5, 6, 7))
    framed(m, (102.2, 1.6), (102.2, 55.4), 14.4, rows, 8, seed=9, skip=(0, 7))
    m.wall((-5, 24.9), (4.2, 24.9)).box(4.4, 0, 9.8, .3, 24.9, CONCRETE, -.15, top=PALE)
    slab(m, 45.2, 61, 51.4, 64.2, 0, 25.3, BROWN)
    if m.detail:
        # Shallow joints in the blank west wall and the service openings on the lane.
        west = m.wall((-5.6, 55), (-5.6, 24.8))
        for z in (5, 10):
            west.panel(15.1, z, 30, .1, SHADE, .03)
        for t in (10.1, 20.1):
            west.panel(t, 0, .1, 15, SHADE, .03)
        for face, spots in ((m.wall((45.2, 61.7), (-2.8, 61.7)), (8, 16, 24, 32)),
                            (m.wall((99.4, 61.7), (51.4, 61.7)), (9, 20, 31))):
            for s in spots:
                face.panel(s, .1, 5.2, 4.6, metal("6f6d69"), .04)
        for z in range(6, 14):
            for a, b in (((45.2, 61.7), (-2.8, 61.7)), ((99.4, 61.7), (51.4, 61.7))):
                face = m.wall(a, b)
                face.panel(face.length/2, z, face.length, .12, "655c58", .04)

    shaft(m, 27.2, -12.1, 33.1, -3, "s", 27.4)
    shaft(m, 94.1, -12.1, 99.4, 1.6, "s", 27.6)
    shaft(m, -5.7, 54.8, -1.6, 62.3, "w", 27.3, .8)
    shaft(m, 98.6, 55.2, 102.5, 62.5, "e", 27.6, .8)

    # Sloped metal hall, the lower roof beside it and the cooling plant.
    m.prism(rectangle(63.55, 18.7, 59.1, 30.6), 24.5, 31.1, MAROON, ROOF,
            roof=[(34.3, 6), (92.3, 6), (92.3, 34), (34.3, 34)])
    slab(m, 10.2, 35.8, 34, 54.3, 24.5, 26.6, MAROON, ROOF)
    slab(m, 34, 35.8, 40.7, 54.3, 24.5, 26.6, MAROON, ROOF)
    slab(m, 71, 36.2, 89, 43.8, 24.5, 28.2, BROWN, LOUVRE)
    for x in (74, 80, 86):
        m.column(x, 40, 28.2, 2.1, .8, STEEL, 16 if m.detail else 8, cap="3d4142")
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(x, 40, 29.02, 3.7, .32, .07, WHITE, a, bottom=False)
    for x in (62.2, 65.6):
        slab(m, x, 37, x+2.2, 48, 24.5, 26.2, SHADE)
    slab(m, 93.4, 37.5, 95.8, 47.5, 24.5, 27.1, WHITE)
    for x, y, w, d, h in ((42, -3, 4, 2.4, 2.2), (48.6, -2.2, 5.4, 2.6, 2.5)):
        m.box(x, y, 24.5, w, d, h, MAROON, bottom=False)
    if m.detail:
        m.rail([(41, -1.6, 26), (41, -1.6, 28), (44.6, .4, 28), (44.6, 3, 28)], .3, STEEL, 6)
        for x, y in ((70, 14), (86, 9.5), (52, 20), (84, 27)):
            m.box(x, y, 31.1, 1.7, 1.2, .8, STEEL, bottom=False)
        for x in (88, 89.8, 91):
            m.column(x, 26, 31.1, .35, 1.4, STEEL, 6)


def build(m):
    m.prism(GROUND, -.2, .05, PAVING)
    # Planting strip under the Queens Quay ribbons.
    slab(m, 34, -12.7, 79, -9.3, .05, .5, BROWN, "6f8058")
    slab(m, 80, -12.7, 93.4, -9.3, .05, .13, "7f9362")
    for i in range(8):
        m.tree(37+i*5.4, -11+.5*(i % 2), .45, 2.3+.35*(i % 3))
    tower(m)
    podium(m)
