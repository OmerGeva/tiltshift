"""Orient Building, 332 Pine Street. Local metres, Pine Street front along -Y. See source.json."""
from art import brick, glass, metal, warm, window

# Survey outline, with near-duplicate vertices dropped.
PLAN = [(-7.9, -18.5), (7.6, -18.5), (7.3, -2.75), (4.8, -2.6), (4.9, 9.7), (5, 20.15),
        (-8.05, 20.1), (-8, 9.6), (-5.9, 9.6), (-6, -4.6), (-8, -4.7)]
PLACE = dict(name="Orient Building", at=[-122.4014967, 37.7923125], angle=8.9,
             group="building", order=90, view=[0, -13, 20, 19.25, 48, 6], detail=50,
             replace=[PLAN])

BRICK, SIDE = brick("b0a48e"), "b5a790"
STONE, TRIM, SHADE = "e3dccd", "d5cab4", "b3a78f"
BUFF, COPING = "cdb08f", "d9c9ae"
ROOF, PALE, TAN = "a9a8a3", "c6c7c3", "b9ab98"
DARK, SASH, STEEL = glass("3d4c57"), "65645c", metal("838a8b")
ROOM = window("5d6460")

ROOFLINE, ATTIC, PENT = 33.8, 34.45, 37.5
BAYS = [1.75 + 3 * i for i in range(5)]
SILLS = [7.6, 10.95, 14.65, 18.5]
# Occupied rooms as (row, bay). Both detail levels light the same ones.
OCCUPIED = {(0, 1), (0, 4), (1, 2), (2, 0), (2, 3), (3, 3), (4, 1), (5, 4), (6, 2), (7, 0), (7, 3), (8, 1)}


def pane(row, bay):
    return ROOM if (row, bay) in OCCUPIED else DARK


def ground_floor(m, w):
    """Pale base. Matching arched doors flank one broad shopfront."""
    w.panel(7.75, -1, 15.5, 8.05, STONE, .06)
    for s in (1.75, 13.75):
        w.arch(s, .1, 2.3, 4.75, TRIM, .13, 8 if m.detail else 4)
        w.arch(s, .1, 1.7, 4.3, warm("76664a") if s < 5 else DARK, .2, 8 if m.detail else 4)
        if m.detail:
            w.panel(s, 2.75, 1.7, .16, SASH, .26)
            w.panel(s, .1, .1, 2.65, SASH, .26)
            w.box(s, 5.25, 1.9, .2, .34, TRIM, .12)
            for k in (-.72, 0, .72):
                w.box(s + k, 5.05, .3, .26, .62, SHADE, .15)
    for s in (.42, 3.1, 12.4, 15.08):
        w.box(s, -1, .66, .34, 6.95, STONE, .17)
        if m.detail:
            w.box(s, -1, .8, .44, 1.65, TRIM, .22)
            w.box(s, 5.35, .84, .46, .5, TRIM, .23)
    for i in range(4):
        w.panel(4.69 + 2.04 * i, .55, 1.9, 4.5, ROOM if i in (1, 2) else DARK, .16)
    w.panel(7.75, 5.2, 8.1, .72, "565b59", .16)
    if m.detail:
        w.panel(7.75, 3.75, 8.1, .13, SASH, .22)
    w.box(7.75, 6.05, 15.5, .3, .55, STONE, .15)
    w.box(7.75, 6.72, 15.5, .62, .45, TRIM, .31)
    if m.detail:
        for i in range(31):
            w.box(.25 + .5 * i, 6.58, .22, .44, .14, SHADE, .22)


def shaft(m, w):
    """Four plain storeys in framed openings between shallow brick strips."""
    for r, z in enumerate(SILLS):
        for b, s in enumerate(BAYS):
            w.panel(s, z - .14, 1.86, 2.72, TRIM, .07)
            w.panel(s, z, 1.5, 2.42, pane(r, b), .14)
            if m.detail:
                w.panel(s, z + 1.2, 1.5, .09, SASH, .19)
                w.box(s, z - .2, 2, .24, .16, TRIM, .12)
    for s in (.27, 3.25, 6.25, 9.25, 12.25, 15.23):
        w.box(s, 7.17, .5, .16, 14.73, BRICK, .08)
        w.box(s, 22.35, .5, .16, 6.85, BRICK, .08)
    w.box(7.75, 21.9, 15.5, .36, .45, TRIM, .18)


def arches(m, w):
    """Double-height arches with an ornamental panel between storeys."""
    n = 8 if m.detail else 4
    for b, s in enumerate(BAYS):
        w.arch(s, 22.4, 2.08, 6.72, TRIM, .07, n)
        w.panel(s, 22.5, 1.55, 2.5, pane(4, b), .14)
        w.arch(s, 26.2, 1.55, 2.66, pane(5, b), .14, n)
        w.box(s, 25.08, 1.62, .22, 1.04, TRIM, .11)
        if m.detail:
            w.panel(s, 25.38, .46, .46, "8fa6ad", .27)
            w.panel(s, 23.75, 1.55, .09, SASH, .19)
            w.panel(s, 27.35, 1.55, .09, SASH, .19)
            w.box(s, 28.95, .34, .3, .5, TRIM, .15)
    for s in (3.25, 6.25, 9.25, 12.25):
        w.box(s, 28.1, .62, .3, 1.15, TRIM, .15)


def crown(m, w):
    """Bracketed cornice, then the attic windows behind stubby paired piers."""
    w.box(7.75, 29.4, 15.5, .3, .55, TRIM, .15)
    w.box(7.75, 30.22, 15.5, .95, .45, STONE, .475, top=TRIM)
    if m.detail:
        for i in range(22):
            w.box(.35 + .705 * i, 29.92, .3, .74, .3, TRIM, .37)
    w.panel(7.75, 30.67, 15.5, .7, TRIM, .07)
    w.panel(7.75, 33.05, 15.5, .8, TRIM, .07)
    for b, s in enumerate(BAYS):
        w.panel(s, 31.37, 2.1, 1.68, pane(6, b), .07)
        if m.detail:
            w.panel(s, 31.37, .1, 1.68, SASH, .12)
    for s in (.35, 3.25, 6.25, 9.25, 12.25, 15.15):
        if m.detail:
            for k in (-.24, .24):
                w.box(s + k, 31.2, .3, .3, 1.95, STONE, .15)
            w.box(s, 30.67, .86, .42, .53, STONE, .21)
        else:
            w.box(s, 30.67, .8, .3, 2.5, STONE, .15)
    w.box(7.75, 33.15, 15.5, .44, .3, STONE, .22)
    w.box(7.75, 34.05, 15.5, .4, .4, STONE, .1)


def roof(m):
    pent = [(-7.9, -17.95), (1.9, -17.95), (1.9, -12.7), (3.75, -12.7), (3.75, -2.95), (-.55, -3.85),
            (-5.95, -3.85), (-6, -4.6), (-7.95, -4.7)]
    m.prism(pent, ROOFLINE, PENT, BUFF, PALE)
    front = m.wall(pent[0], pent[1])
    for b, s in enumerate((1.75, 4.75, 7.75)):
        front.arch(s, 34.75, 1.42, 2.1, pane(7, b), .07, 8 if m.detail else 4)
        if m.detail:
            front.panel(s, 35.75, 1.42, .09, SASH, .12)
    front.box(front.length / 2, PENT - .12, front.length, .22, .2, COPING, .04)
    # Long mechanical floor, stair head and rear plant seen in the laser returns.
    m.box(-3.22, .72, ROOFLINE, 5.35, 9.1, 3.2, SIDE, top=PALE, bottom=False)
    m.box(-3.22, 7.69, ROOFLINE, 5.35, 4.8, 2.85, SIDE, top=PALE, bottom=False)
    m.box(-6.45, 11.75, ROOFLINE, 2.7, 2.9, 4.2, BUFF, top=PALE, bottom=False)
    m.box(-3.6, 16.8, ROOFLINE, 1.9, 1.3, 1.9, STEEL, bottom=False)
    m.box(-1.7, -9.1, PENT, 1.4, 1, 1.4, STEEL, bottom=False)
    m.box(-4.3, -8.3, PENT, 1, .8, 1, STEEL, bottom=False)
    m.box(-5.7, -10.7, PENT, 1.3, 1.6, .75, STEEL, bottom=False)
    m.box(-7.35, -5.25, PENT, .7, .5, 1.75, STEEL, bottom=False)
    m.box(-.55, 6.2, 36.6, 1, .9, 2.6, STEEL, bottom=False)
    m.column(-.55, 6.2, 39.2, .15, 11.3, metal("d7d9d6"), 6 if m.detail else 4, .09)
    # Coloured roof membranes sit just above the shared structural cap.
    m.box(-1.5, 15.1, ROOFLINE, 12.4, 9.2, .05, TAN, bottom=False)
    m.box(2.2, 9.9, ROOFLINE, 5, .3, .65, COPING, bottom=False)
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)):
        w = m.wall(PLAN[a], PLAN[b])
        w.box(w.length / 2, ROOFLINE, w.length, .25, .5, COPING, -.125)
    if m.detail:
        # Guard rail around the penthouse deck.
        path = [(-7.7, -5), (-7.7, -17.7), (1.7, -17.7), (1.7, -12.9)]
        for a, b in zip(path, path[1:]):
            m.wire((*a, 38.4), (*b, 38.4), .035, "565a5a")
            m.wire((*a, 37.95), (*b, 37.95), .025, "565a5a")
            for i in range(6):
                x, y = (p + (q - p) * i / 5 for p, q in zip(a, b))
                m.wire((x, y, PENT), (x, y, 38.4), .03, "565a5a")


def flags(m, w):
    for s, blue in ((3.1, False), (12.4, True)):
        m.beam(w.pt(s, 4.7, .3), w.pt(s, 6.6, 2.7), .045, metal("d9d4c4"), 3)

        def cloth(t0, t1, d0, d1, c):
            def at(t, d):
                return w.pt(s, 4.7 + 1.9 * t - d, .3 + 2.4 * t)
            m.quad(at(t0, d0), at(t1, d0), at(t1, d1), at(t0, d1), c)
            m.quad(at(t0, d1), at(t1, d1), at(t1, d0), at(t0, d0), c)
        if blue:
            cloth(.45, .97, .05, 1.5, "4b86b4")
        elif m.detail:
            cloth(.75, .97, .05, .8, "33466f")
            for i in range(5):
                cloth(.45, .75, .05 + .29 * i, .34 + .29 * i, "eee9df" if i % 2 else "b3443f")
            cloth(.75, .97, .8, 1.5, "b3443f")
        else:
            cloth(.75, .97, .05, .8, "33466f")
            cloth(.45, .75, .05, 1.5, "c98983")
            cloth(.75, .97, .8, 1.5, "b3443f")


def hidden_sides(m):
    """Plain punched windows facing the light courts and the rear lane."""
    for i, bays in ((3, 4), (5, 4), (8, 5)):
        w = m.wall(PLAN[i], PLAN[i + 1])
        for b in range(bays):
            for r in range(3, 8):
                w.panel(w.length * (b + .5) / bays, 4 + r * 3.7, 1.2, 1.9,
                        ROOM if (r * 5 + b * 3 + i) % 11 == 0 else DARK, .07)


def build(m):
    for i, w in enumerate(m.walls(PLAN)):
        m.quad(w.pt(0, -3), w.pt(w.length, -3), w.pt(w.length, ROOFLINE), w.pt(0, ROOFLINE),
               BRICK if i == 0 else SIDE)
    m.cap(PLAN, ROOFLINE, ROOF)
    # Lower service bay in the eastern light court.
    m.box(5.5, 13.8, -3, 1, 3.8, 28.8, SIDE, top=ROOF, bottom=False)
    front = m.wall(PLAN[0], PLAN[1])
    ground_floor(m, front)
    shaft(m, front)
    arches(m, front)
    crown(m, front)
    roof(m)
    flags(m, front)
    hidden_sides(m)
