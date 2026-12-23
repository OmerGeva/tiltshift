"""Hayden, Long Island City. Local X follows Hunter Street."""
from art import glass, metal, window, warm

PLACE = dict(name="Hayden", at=[-73.9423493, 40.7476693], angle=25.2,
             group="building", view=[-18, 0, 79, 17.38, 48, 350],
             anchor=[-32, -7, 163], detail=155,
             replace=[[-10, -2, 48, 22]])

# Survey perimeter, starting at the re-entrant corner of the courtyard.
BASE = [(-22.7, 2.6), (-22.7, -4.3), (-11, -14.2), (-3, -14.1),
        (-3, -12.8), (2.1, -12.8), (2.2, -37.7), (-20, -37.8),
        (-46.5, -15.7), (-47.2, 23.9), (67.5, 24), (66.5, .8),
        (62.6, .8), (62.4, 2.3)][::-1]
WING = [(18, 3), (66, 3), (66, 23.6), (18, 23.6)]
SHAFT = [(-46, -15), (-20, -36.7), (1, -36.7), (1, -15),
         (-11, -15), (-23.3, -4.6), (-23.3, 21), (-46, 21)]
UPPER = [(-46, -15), (-20, -36.7), (-10, -36.7), (-10, -16),
         (-23.3, -4.6), (-23.3, 10), (-46, 10)]
ICE = metal("dbe3e0")
FRAME = metal("91abb6")
SLATE = metal("475a65")
DECK = "afa89b"


def facade(m, ring, base, floors, seed, low=False, stacks=()):
    top = base + floors * 3
    m.prism(ring, base, top, glass("50758a" if low else "477493"), cap=DECK)
    for side, wall in enumerate(m.walls(ring)):
        w = wall.length
        n = max(1, round(w / 3))
        step = w / n
        key = seed + side * 31
        for j in range(n):
            x = (j + .5) * step
            if m.detail:
                wall.panel(x, base, .095, top-base, FRAME, .09)
                wall.panel(j*step, base, .15, top-base, FRAME, .09)
            if low:
                for i in range(0, floors, 3):
                    k = (key + j*13 + i*7) % 11
                    if k < 6:
                        wall.panel(j*step+.45, base+i*3, .48+k*.16,
                                   3*min(floors-i, 1+k%3), ICE, .19)
            for i in range(floors):
                k = (key*17 + 37*i + 19*j + 13*i*j + i*i*7 + j*j*3) % 101
                if k < 18 or (m.detail and k < 50):
                    pane = (warm("64879a") if k < 10 else window("7ca0af")
                            if k < 18 else glass("648ba0" if k < 36 else "345972"))
                    wall.panel(x, base+i*3+.43, step-.32, 2.31, pane, .055)
        for i in range(floors):
            z = base+i*3
            wall.panel(w/2, z+2.68, w, .32, ICE, .14)
            if m.detail:
                wall.panel(w/2, z, w, .38, SLATE, .12)
        for edge, end, start in stacks:
            if side != edge:
                continue
            x = w-2 if end else 2
            for i in range(start, floors):
                z = base+i*3
                wall.panel(x, z+.22, 3.85, 1, SLATE, 1.46)
                if not m.detail:
                    m.quad(wall.pt(x-2, z+.22, 1.5), wall.pt(x+2, z+.22, 1.5),
                           wall.pt(x+2, z+.22), wall.pt(x-2, z+.22), FRAME)
                else:
                    wall.box(x, z, 4, 1.53, .22, FRAME, .74)
                    wall.box(x, z+1.19, 4, .085, .085, ICE, 1.47)
                    for s in (x-1.92, x+1.92):
                        wall.box(s, z+.22, .08, 1.45, .98, SLATE, .74)
    return top


def build(m):
    m.prism(BASE, 0, 4.8, glass("294455"), cap=False)
    for wall in m.walls(BASE):
        n = max(1, round(wall.length/5))
        wall.row(n, 0, 4.8, .48, ICE, .16, .18)
        if wall.length > 2:
            wall.row(n, .4, 3.75, wall.length/n-.8,
                     lambda i: warm("97785b") if i%4 == 1 else glass("385b6a"), out=.08)
    m.box(-3, 25.4, 3.75, 17, 4, .52, SLATE)
    m.box(-3, 27.4, 3.84, 17, .16, .27, ICE)
    deck = facade(m, BASE, 4.8, 4, 7, True)
    wing = facade(m, WING, deck, 9, 46, True)
    terrace = facade(m, SHAFT, deck, 31, 83, stacks=[(0, False, 12), (1, True, 0),
                                                    (5, True, 5), (7, False, 0)])
    roof = facade(m, UPPER, terrace, 14, 117, stacks=[(0, False, 0), (2, True, 0),
                                                       (6, False, 0)])
    # Angled mechanical enclosure and raised blade at the fold.
    m.box(-31, -13, roof, 21, 12, 8.6, SLATE, -.695, top=FRAME, bottom=False)
    m.box(-34, -23, roof, 26, .65, 11.25, metal("698693"), -.695, bottom=False)
    m.box(44, 13, wing, 23, 9, 6, SLATE, top=FRAME, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(-34, -23, roof+1+i*1.41, 26.1, .84, .15, ICE, -.695)
        for i in range(10):
            m.box(34+i*2.2, 17.6, wing, .26, .3, 6, FRAME)
        for x, y, z, w in [(-2, 17, deck, 30), (43, 6, wing, 38),
                            (-35, 17, terrace, 18)]:
            m.box(x, y, z, w, 3, .5, "798778", bottom=False)
            for j in range(int(w/4)):
                m.box(x-w/2+2+j*4, y, z+.5, 3.4, 2.6, .62+.26*(j%3), "668258")
