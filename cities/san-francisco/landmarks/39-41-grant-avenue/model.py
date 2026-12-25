"""39-41 Grant Avenue, a narrow four-storey shop and office building of 1909.

Metres in the street grid. +X runs east to Grant Avenue, +Y north to Geary.
Wall planes, sills, roof and fire escape levels follow the survey in source.json.
"""
from art import brick, glass, metal, warm, window

W, E, S, N = -11.9, 10.2, -4.6, 4.0
SITE = [(-11.4, -3.8), (10.4, -3.8), (10.4, 4.2), (-4.75, 3.95),
        (-4.7, 1.0), (-8.35, .85), (-8.4, 3.9), (-11.5, 3.95)]

PLACE = dict(name="39–41 Grant Avenue", at=[-122.4052018, 37.7873088], angle=8.7,
             group="building", view=[5, 0, 9.5, 20.15, 52, 216], detail=54, replace=[SITE])

STUCCO, BACK = "e3e4e1", brick("d5d5d0")
COPING, ROOF, PLANT = "eeeeea", "a3a5a4", "b4b6b4"
FRAME, IRON = metal("25292b"), metal("2b2e30")
PANE, SHOP = glass("50626b"), glass("46565c")

CORE = 9.9                      # window plane, behind a 0.3 m reveal
CW, CE, CS, COURT = -8.6, -5.2, .5, 13.0        # light court on the north side
BASE, DECK = -3, 16.9
L, R = -3.65, 2.9               # upper window band
DOOR = 1.5
FLOORS = ((6.35, 8.65), (10.0, 12.45), (13.95, 16.35))
LANDINGS = (5.4, 9.2, 12.97)


def build(m):
    fine = m.detail

    def block(x0, y0, x1, y1, z0, z1, paint, top=None):
        m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)

    # --- body, light court and a roof that drains to a valley
    m.prism([(W, S), (CORE, S), (CORE, N), (CE, N), (CE, CS), (CW, CS), (CW, N), (W, N)],
            BASE, DECK, BACK, cap=False)
    block(CW, CS, CE, N, BASE, COURT, BACK, ROOF)

    def slope(x0, x1, y0, y1, z0, z1):
        m.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), ROOF)

    def north(y):
        return 17.08+(y+2)*.122
    slope(W+.6, 9.4, S+.7, -2, 17.32, 17.08)
    slope(W+.6, CW-.25, -2, N-.7, 17.08, north(N-.7))
    slope(CW-.25, CE+.5, -2, CS-.45, 17.08, north(CS-.45))
    slope(CE+.5, 9.4, -2, N-.7, 17.08, north(N-.7))

    # Parapets carry on the outer walls, with the taller front plane last.
    block(W, S, -5, S+.7, DECK, 17.8, BACK, COPING)
    block(-5, S, 9.4, S+.7, DECK, 18.35, BACK, COPING)
    block(W, S+.7, W+.6, -.6, DECK, 17.8, BACK, COPING)
    block(W, -.6, W+.6, N, DECK, 18.33, BACK, COPING)
    block(W+.6, N-.7, CW, N, DECK, 18.33, BACK, COPING)
    block(CE, N-.7, 9.4, N, DECK, 18.35, BACK, COPING)
    block(CW-.25, CS-.45, CE+.5, CS, DECK, 18.2, BACK, COPING)
    block(CW-.25, CS, CW, N-.7, DECK, 18.2, BACK, COPING)
    block(CE, CS, CE+.5, N-.7, DECK, 18.2, BACK, COPING)
    block(9.4, S, CORE, N, DECK, 18.83, STUCCO, COPING)

    # Hipped roof house beside the north parapet, and one tall vent.
    x0, x1, y0, y1, peak = 1.6, 4.15, 1.4, 3.5, (2.95, 2.4, 20.9)
    block(x0, y0, x1, y1, 17.2, 19.9, PLANT, False)
    ring = [(x0, y0, 19.9), (x1, y0, 19.9), (x1, y1, 19.9), (x0, y1, 19.9)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri(a, b, peak, metal("8e9493"))
    m.column(3.9, -.35, 17.1, .2, 2.7, metal("8a8f8f"), 10 if fine else 6)
    if fine:
        m.box(2.3, y0-.03, 17.45, .85, .06, 2, FRAME)
        m.column(3.9, -.35, 19.8, .3, .12, metal("777d7d"), 10)

    # --- Grant Avenue front: stucco piers and bands around recessed openings
    def face(y0, y1, z0, z1, top=None):
        block(CORE, y0, E, y1, z0, z1, STUCCO, top)
    face(S, L, BASE, 18.83, COPING)
    face(R, N, BASE, 18.83, COPING)
    face(L, R, BASE, .06)
    face(DOOR+.02, R, 3.15, 4.65, False)
    for z0, z1 in ((4.65, 6.35), (8.65, 10.0), (12.45, 13.95), (16.35, 18.83)):
        m.box((CORE+E)/2, (L+R)/2, z0, E-CORE, R-L, z1-z0, STUCCO, top=COPING)

    front = m.wall((CORE, S), (CORE, N))

    def at(y):
        return y-S

    # Four panes and a transom on each office floor. A few rooms are in use.
    rooms = {(0, 0): warm("8a8272"), (1, 2): window("7f8684"),
             (1, 3): window("7f8684"), (2, 1): warm("8a8272")}
    cuts = (L, -2.25, -.4, 1.35, R)
    for f, (z0, z1) in enumerate(FLOORS):
        front.panel(at((L+R)/2), z0, R-L, z1-z0, PANE, .03)
        head = z1-.62
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            if (f, i) in rooms:
                front.panel(at((a+b)/2), z0+.12, b-a-.2, head-z0-.16, rooms[f, i], .05)
        for i, y in enumerate(cuts):
            y += .08 if i == 0 else -.08 if i == 4 else 0
            front.box(at(y), z0, .16, .1, z1-z0, FRAME, .08)
        if fine:
            for z, h in ((z0, .13), (head, .09), (z1-.12, .12)):
                front.box(at((L+R)/2), z, R-L, .08, h, FRAME, .075)

    # Tall shopfront with a central pair of doors. The office door is to its right.
    mid = (L+DOOR)/2
    front.panel(at(mid), .06, DOOR-L, 4.59, SHOP, .03)
    bays = (L, -2.05, -.05, DOOR)
    for i, (a, b) in enumerate(zip(bays, bays[1:])):
        if i != 1:
            front.panel(at((a+b)/2), .4, b-a-.24, 2.7, warm("857d6d"), .05)
        elif fine:
            front.panel(at((a+b)/2), 3.35, b-a-.24, 1.15, warm("6f6b62"), .05)
    for i, y in enumerate(bays):
        y += .08 if i == 0 else -.08 if i == 3 else 0
        front.box(at(y), .06, .16, .12, 4.59, FRAME, .09)
    front.box(at(mid), 3.18, DOOR-L, .1, .14, FRAME, .08)
    front.box(at(mid), 4.5, DOOR-L, .1, .15, FRAME, .08)
    front.panel(at((DOOR+R)/2), .06, R-DOOR, 3.09, FRAME, .035)
    front.panel(at(2.2), .3, .85, 2.35, glass("566970"), .06)
    if fine:
        front.box(at(mid), .06, DOOR-L, .1, .26, FRAME, .085)
        front.box(at(-1.05), .06, .14, .1, 3.12, FRAME, .085)
        for y in (-1.2, -.9, 1.92):
            front.box(at(y), .95, .05, .06, .75, metal("9b9f9f"), .17)
        front.box(at(2.2), 2.75, .95, .08, .1, metal("6d7475"), .08)
        for y, z in ((3.45, 3.0), (3.45, 7.2), (3.45, 11.0), (3.45, 14.9)):
            m.box(E+.1, y, z, .2, .16, .22, metal("9fa3a3"))

    # --- iron fire escape: three landings, two flights and a roof ladder
    a, b, out = -.25, 3.15, 11.35
    for z in LANDINGS:
        m.box((E+out)/2, (a+b)/2, z-.06, out-E, b-a, .06, IRON)
        for h in (.88, .45) if fine else (.88,):
            m.box(out, (a+b)/2, z+h, .05, b-a, .05, IRON)
            for y in (a, b):
                m.box((E+out)/2, y, z+h, out-E, .05, .05, IRON)
        for y in (a, b):
            m.box(out, y, z, .06, .06, .9, IRON)
        if fine:
            for i in range(1, 17):
                y = a+(b-a)*i/17
                m.wire((out, y, z), (out, y, z+.9), .011, IRON)
            for y in (a, b):
                for i in range(1, 6):
                    x = E+(out-E)*i/6
                    m.wire((x, y, z), (x, y, z+.9), .011, IRON)
                m.beam((E, y, z-.75), (out-.1, y, z-.06), .028, IRON, 4)
    for lo, hi in zip(LANDINGS, LANDINGS[1:]):
        for x in (10.65, 11.15):
            m.beam((x, 2.4, lo), (x, .7, hi), .045, IRON, 4)
            if fine:
                m.beam((x, 2.4, lo+.85), (x, .85, hi+.5), .02, IRON, 4)
        if fine:
            for i in range(1, 15):
                t = i/15
                m.box(10.9, 2.4-1.7*t, lo+(hi-lo)*t, .5, .17, .03, IRON)
    for y in (-.1, .35):
        m.beam((10.5, y, LANDINGS[-1]), (10.5, y, 19.8), .025, IRON, 4)
        m.beam((10.5, y, 19.8), (9.5, y, 19.55), .025, IRON, 4)
        m.beam((9.5, y, 19.55), (9.5, y, 18.83), .025, IRON, 4)
    for i in range(18 if fine else 0):
        z = LANDINGS[-1]+.35*(i+1)
        m.wire((10.5, -.1, z), (10.5, .35, z), .013, IRON)

    # --- rear wall: two window groups on each office floor
    rear = m.wall((W, N), (W, S))
    for f, (z0, z1) in enumerate(((6.9, 8.8), (10.7, 12.5), (14.6, 16.4))):
        for i, y in enumerate((1.55, -2.0)):
            on = (f, i) in ((0, 1), (2, 0))
            rear.panel(N-y, z0, 2.2, z1-z0, window("7d857f") if on else PANE, .03)
            if fine:
                rear.box(N-y, z0-.12, 2.4, .16, .12, COPING, .08)
                for k in (-1.06, 0, 1.06):
                    rear.box(N-y+k, z0, .08, .06, z1-z0, FRAME, .05)
                rear.box(N-y, (z0+z1)/2, 2.2, .06, .07, FRAME, .05)
