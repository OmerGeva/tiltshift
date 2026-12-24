"""The Copper, with perpendicular folds at the shared swimming hall."""
from art import curtain, glass, metal, water, window

PLACE = dict(name="The Copper", at=[-73.97208, 40.74446], angle=-29.2,
             group="building", view=[0, 0, 78, 17.22, 65, 96], detail=145,
             replace=[[-23.9, 15.8, 54.3, 18.3], [26.25, -14, 45.4, 20.3],
                      [10, 10, 14, 27]])

COPPER = metal("c37d55")
FRAME = metal("473d3c")
EDGE = metal("df9d70")
BLUE = glass("34576a")
PANES = (BLUE, BLUE, glass("466779"), glass("2d4758"), glass("577a87"))
DECK = metal("898985")
LOW, HIGH = 84, 94


def tower(m, west):
    if west:
        x, y, w, d, bays, roof, upper = -23.9, 15.8, 54.3, 18.3, 24, 157, 19
    else:
        x, y, w, d, bays, roof, upper = 26.25, -14, 45.4, 20.3, 20, 136, 12
    m.box(x, y, -1, w, d, 9, glass("335368"), top=False)
    if m.detail:
        for side in (-1, 1):
            for k in range(bays+1):
                m.box(x+w*(k/bays-.5), y+side*d/2, 0, .15, .24, 8, FRAME)
        entry = x + (-12 if west else 9)
        m.box(entry, y-d/2, 5.7, 10, 5, .48, COPPER)
        for dx in (-4.8, 4.8):
            m.box(entry+dx, y-d/2-2, 0, .34, .4, 5.7, EDGE)

    # Linear shear between floor plates. The three shared floors stay plumb.
    for section, (base, top, a, b, rows) in enumerate([
            (8, LOW, 0, 1, 25), (LOW, HIGH, 1, 1, 3), (HIGH, roof, 1, .12, upper)]):
        step = (top-base)/rows

        def point(u, v, z):
            t = a+(b-a)*(z-base)/(top-base)
            return (x+u+(11*t if west else 0), y+v+(0 if west else 4.5*t), z)

        for side in (-1, 1):
            def panel(l, r, lo, hi, out, paint, end=False):
                def p(s, z):
                    if end:
                        return point(side*(w/2+out), side*s, z)
                    return point(-side*s, side*(d/2+out), z)
                m.quad(p(l, lo), p(r, lo), p(r, hi), p(l, hi), paint)

            panel(-d/2, d/2, base, top, 0, curtain("477487"), True)
            panel(-w/2, w/2, base, top, 0, COPPER)
            if m.detail:
                for j in range(13):
                    u = (j/12-.5)*d
                    panel(u-.07, u+.07, base, top, .12, FRAME, True)
                for j in range(rows):
                    z = base+j*step
                    panel(-d/2, d/2, z, z+.21, .08, FRAME, True)
                    panel(-w/2, w/2, z, z+.19, .09, EDGE)
            pitch = (w-1.2)/bays
            for i in range(bays):
                c = (i+.5-bays/2)*pitch
                if m.detail:
                    panel(c-.69, c-.58, base, top, .1, FRAME)
                else:
                    panel(c-.58, c+.58, base, top, .11, BLUE)
                for j in range(rows):
                    z = base+j*step
                    seed = i*73+j*47+side*31+section*17+west*11
                    occupied = (seed*seed*13+seed*7+i*j) % 101 < 11
                    if occupied or m.detail:
                        paint = window("58778a") if occupied else PANES[(seed*seed+j*i) % len(PANES)]
                        panel(c-.58, c+.58, z+.35, z+step-.16,
                              .21 if occupied else .11, paint)

    x, y, _ = point(0, 0, roof)
    m.box(x, y, roof, w, d, .4, COPPER, top=DECK, bottom=False)
    h = (164.59 if west else 143.26)-roof-.4
    length = 27 if west else 15
    cx = x if west else x-12
    m.box(cx, y, roof+.4, length, 11, h, metal("909795"), bottom=False)
    if m.detail:
        for side in (-1, 1):
            for i in range(9):
                m.box(cx, y+side*5.5, roof+1+i*.56, length-.8, .2, .29, FRAME)
        for i in (-1, 1):
            m.box(x, y+i*(d/2-.15), roof+.4, w, .3, .74, EDGE)
    if not west:
        m.box(x+9, y, roof+.4, 19, 7, .3, "d5c9b1")
        m.box(x+9, y, roof+.7, 18, 6, .12, water("38b6bf"), bottom=False)


def build(m):
    tower(m, True)
    tower(m, False)
    link = [(3.25, 6.65), (9.6, -3.85), (20.9, -3.85), (6.5, 25), (3.25, 25)]
    m.prism(link, -1, 11.28, glass("425b65"), cap=DECK)
    # Glazed bridge between the broad faces, with a deep pool soffit.
    m.box(8.9, 3.65, LOW, 10.7, 6, 10, glass("9fcad2"))
    for z in (LOW, HIGH-.45):
        m.box(8.9, 3.65, z, 11, 5.96, .45, metal("b1c4c6"), top=False, bottom=False)
    for side in (-1, 1):
        x = 8.9+side*5.35
        for i in range(1, 5):
            m.box(x, .65+i*1.2, LOW+.45, .16, .1, 9.1, FRAME)
        for i in range(3):
            y = 1.25+1.2*((i*3+side)%5)
            m.box(x, y, LOW+.7+i*3, .12, 1, 2.45, window("8bb4ba"))
