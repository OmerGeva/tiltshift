"""2025 M Street NW: a dark glass office grid over an open, columned ground floor."""
from math import sin, pi
from art import glass, metal, window, warm, lit, edges
from details import flag, planter

PLACE = dict(
    name="2025 M Street NW",
    at=[-77.0457539, 38.9060234],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-3.5, -16, 11, 18.9, 57, 58],
)

# Survey plan, squared to the street within .25 m
W, E, S, N = -26.95, 19.65, -26.35, 38.25
WING, REAR = -.66, 7.95          # west face of the rear wing, back of the street block
BAND, SILL, ROOF, TOP = 4.15, 5.3, 26.35, 26.7
FLOORS = 7
STOREY = (ROOF - SILL) / FLOORS
TALL = 1.92                      # vision pane, below a shallower spandrel pane
RECESS = S + 2.3                 # shopfronts stand behind the street columns

BRONZE = metal("a39a8b")
FRAME = metal("81786c")
STONE = "696259"
SPANDREL = metal("766e64")
DARK = "3b3a39"
PANE = glass("34424f")
UPPER = glass("28343f")
SKY = glass("475a6b")
ROOM = [window("5b6870"), window("6c7275"), warm("5e6568")]
FROST = "a9cdc3"
ROOFING = "666a6d"
GRAVEL = "b89d76"
PAVER = "c4bcab"
STEEL = metal("a9afb1")
HOUSING = metal("777a7a")


def plan(d=0):
    """The L-shaped outline, drawn in by d metres."""
    return [(W+d, S+d), (E-d, S+d), (E-d, N-d), (WING+d, N-d), (WING+d, REAR-d), (W+d, REAR-d)]


def curtain_wall(m, wall, side):
    """Bronze mullions over tinted panes. The same rooms are lit at both scales."""
    bays = max(1, round(wall.length / 1.664))
    step = wall.length / bays
    for floor in range(FLOORS):
        z = SILL + floor * STOREY
        # The spandrel pane is its own surface, just proud of the glass shell.
        wall.panel(wall.length/2, z+TALL, wall.length, STOREY-TALL, UPPER, .04)
        if m.detail:
            wall.panel(wall.length/2, z+TALL-.04, wall.length, .08, FRAME, .085)
            wall.panel(wall.length/2, z-.05, wall.length, .1, FRAME, .085)
        for bay in range(bays):
            # Rooms are mostly two bays wide. Blinds hang at different heights.
            key = ((floor*379 + side*719 + (bay + floor) // 2 * 97 + 41) ** 3) % 997
            x = (bay + .5) * step
            if key < 125 and (bay*5 + floor*3) % 7:
                wall.panel(x, z+.07, step-.34, (TALL-.13)*(1, .62, .8)[(key+bay) % 3], ROOM[key % 3], .05)
            elif m.detail and (key + bay*29) % 9 == 0:
                wall.panel(x, z+.07, step-.2, TALL-.13, SKY, .05)
    for i in range(bays+1):
        x = min(max(i*step, .09), wall.length-.09)
        if m.detail:
            # Three visible faces of a slim fin.
            h = ROOF-SILL
            a, b = wall.xy(x-.065), wall.xy(x+.065)
            c, d = wall.xy(x+.065, .2), wall.xy(x-.065, .2)
            for p, q in ((a, d), (d, c), (c, b)):
                m.quad((*p, SILL), (*q, SILL), (*q, SILL+h), (*p, SILL+h), BRONZE)
        elif i % 2 == 0:
            wall.panel(x, SILL, .2, ROOF-SILL, BRONZE, .1)


def soffit(m, x0, x1, y0, y1, z, tint):
    m.quad((x0, y1, z), (x1, y1, z), (x1, y0, z), (x0, y0, z), tint)


def street(m):
    """Seven column bays: garage, one shop, the portal, then three shopfronts."""
    front = m.wall((W, S), (E, S))
    step = front.length / 7
    # Rear and alley walls, returning around the recessed shopfront.
    base = [(W, RECESS), (E, RECESS), (E, N), (WING, N), (WING, REAR), (W, REAR)]
    m.prism(base, -2, BAND, STONE, cap=False)
    soffit(m, W, E, S, RECESS, BAND, "d5cebf")
    shop = m.wall((W, RECESS), (E, RECESS))
    for j in range(7):
        x = (j+.5)*step
        if j < 2:
            # Garage mouth, with a few ceiling fixtures and a yellow barrier.
            shop.panel(x, .05, step, BAND-.05, "292a2b", .04)
            if m.detail:
                shop.panel(x, .05, step-1.2, 2.65, "393a3a", .07)
                for i in (-1, 1):
                    shop.panel(x+i*1.35, 3.05, 1.25, .13, lit("ffe7bd"), .08)
                with m.drape():
                    shop.box(x, 0, 2.3, .2, .65, "ddb731", .5)
        elif j == 3:
            shop.panel(x, .05, step, BAND-.05, warm("665344"), .04)
            m.column(*shop.xy(x, .35), 0, 1.15, 2.75, glass("3c3936"), 12 if m.detail else 6,
                     cap=metal("8b553b"))
            m.column(*shop.xy(x, .35), 2.75, 1.22, .55, metal("8b553b"), 12 if m.detail else 6)
        else:
            shop.panel(x, .05, step, BAND-.05, window("5c625f") if j in (2, 5) else glass("384248"), .04)
        if j > 1 and m.detail:
            for i in range(5):
                shop.box(x+(i-2)*step/4.4, 0, .1, .12, BAND, metal("654c3d"), .09)
            shop.panel(x, 2.9, step, .12, metal("654c3d"), .12)
            shop.panel(x, .05, step, .28, DARK, .1)
        if j != 3:
            # Blank frosted signs hang between the columns.
            front.box(x, 3.27, step-.9, .1, .62, FROST, -.18)
            if m.detail:
                for z in (3.19, 3.89):
                    front.box(x, z, step-.9, .2, .09, BRONZE, -.16)
    # Sloped bronze apron below the curtain wall. The portal interrupts it.
    for a, b in ((0, 3), (4, 7)):
        c, width = (a+b)*step/2, (b-a)*step
        front.box(c, BAND, width, .34, SILL-BAND, SPANDREL, .17)
        if m.detail:
            for z in (BAND, SILL-.1):
                front.box(c, z, width, .46, .11, BRONZE, .23)
            n = round(width/.832)
            for i in range(n+1):
                front.panel(a*step+min(max(i*width/n, .05), width-.05), BAND+.1, .07, SILL-BAND-.2, BRONZE, .375)
    for j in range(8):
        if j in (3, 4):
            continue
        x = min(max(j*step, .5), front.length-.5)
        front.box(x, -2, 1, 1, BAND+2, STONE, -.5)
        if m.detail:
            with m.drape():
                front.box(x, 0, 1.08, 1.08, .42, DARK, -.5)
            for s in (-.43, .43):
                front.panel(x+s, .05, .08, BAND-.05, BRONZE, .03)
    portal(m, front, 3.5*step, step)


def portal(m, front, c, step):
    """Two-storey surround, transom window, and a shallow curved glass canopy."""
    half = step/2
    for s in (-1, 1):
        x = c+s*(half+.12)
        front.box(x, -2, 1.05, 1.35, 10.35, STONE, -.23)
        if m.detail:
            with m.drape():
                front.box(x, 0, 1.13, 1.43, .45, DARK, -.23)
            front.box(x, 8, 1.2, 1.5, .28, BRONZE, -.23)
            front.panel(x-s*.45, .05, .08, 7.95, BRONZE, .48)
            # Pale vertical sconce with a cylindrical lamp.
            front.box(x, 5.4, .16, .16, 2.15, "ddd9cd", .55)
            front.box(x, 6.95, .38, .12, .4, "ddd9cd", .55)
        m.column(*front.xy(x, .66), 4.65, .18, .85, lit("ffe0ae"), 7 if m.detail else 4)
    front.box(c, 8.35, step+1.45, .75, 1.05, SPANDREL, .2)
    front.box(c, 4.3, step-.8, .6, .5, metal("704b39"), .1)
    front.panel(c, 4.8, step-.8, 3.55, PANE, .09)
    if m.detail:
        for z in (8.35, 9.31):
            front.box(c, z, step+1.6, .9, .11, BRONZE, .22)
        for i in range(9):
            front.panel(c+(i-4)*(step+1.2)/8, 8.46, .07, .85, BRONZE, .61)
        for i in range(1, 5):
            front.box(c-half+.4+(step-.8)*i/5, 6.1, .1, .12, 2.25, BRONZE, .13)
        front.box(c, 7.45, step-.8, .12, .1, BRONZE, .13)
    n = 8 if m.detail else 4
    span = step-.35
    path = [(c+span*(i/n-.5), .55+.75*sin(pi*i/n)) for i in range(n+1)]
    for (a, u), (b, v) in zip(path, path[1:]):
        p, q = front.xy(a, u), front.xy(b, v)
        r, t = front.xy(a, .1), front.xy(b, .1)
        m.quad((*p, 4.9), (*q, 4.9), (*q, 6), (*p, 6), FROST)
        m.quad((*p, 6), (*q, 6), (*t, 6.12), (*r, 6.12), "c1d9cf")
        m.quad((*r, 4.9), (*t, 4.9), (*q, 4.9), (*p, 4.9), "ded8c3")
        if m.detail:
            for z in (4.88, 6.02):
                m.beam((*p, z), (*q, z), .075, BRONZE, 4)
            m.beam((*p, 4.9), (*p, 6), .045, BRONZE, 4)
            m.beam((*r, 4.84), (*p, 4.84), .045, BRONZE, 4)
    for i in (0, n):
        s, u = path[i]
        p, r = front.xy(s, u), front.xy(s, .1)
        ends = (r, p) if i == 0 else (p, r)
        m.quad((*ends[0], 4.9), (*ends[1], 4.9), (*ends[1], 6), (*ends[0], 6), FROST)
    m.light(*front.xy(c, .4), 4.2, 6, "ffcd91")
    if m.detail:
        with m.drape():
            for s in (-1, 1):
                planter(m, *front.xy(c+s*(half+.15), 1.3), 0, .62, "56544f", "648f48")


def fan(m, x, y, z, r):
    """Vertical exhaust fan with a dark throat and simple blades."""
    m.column(x, y, z, r, .38, STEEL, 14 if m.detail else 6, cap="353c40")
    if m.detail:
        for a in (0, pi/2):
            m.box(x, y, z+.39, r*1.7, .16, .04, "8b9293", a+.4, bottom=False)
        m.column(x, y, z+.4, r*.2, .1, STEEL, 7)


def well(m, x0, y0, x1, y1, z, top):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(ring, z, "50575a")
    m.sides(ring[::-1], z, ring[::-1], top, HOUSING)
    return ring


def roof(m):
    outer, inner = plan(), plan(.35)
    m.sides(outer, ROOF, outer, TOP, FRAME)
    m.cap(outer, TOP, STEEL, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "8b8c89")
    m.cap(inner, ROOF, ROOFING)

    # Penthouse, one structural bay back from the street, with open plant wells.
    x0, x1, y0, y1, top = -20.2, 13.1, -19.8, .8, 30.6
    house = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(house, ROOF, top, "837d73", cap=False)
    a = well(m, x0+.35, y0+.35, -13.7, -11, 29.1, top)
    b = well(m, x0+.35, -3.3, -13.7, y1-.35, 29.1, top)
    m.cap(house, top, PAVER, [a, b])
    m.box(.05, -9.5, top, 24.2, 18.4, .05, GRAVEL, bottom=False)
    m.box(-16.8, -7.1, top, 5.7, 5.6, .05, GRAVEL, bottom=False)
    for y in (-17.3, -13.3):
        m.box(-16.8, y, 29.1, 4.3, 3.7, 1.1, HOUSING, bottom=False)
        fan(m, -16.8, y, 30.2, 1.65)
    m.box(-17.2, -1.4, 29.1, 3.7, 2.9, .9, HOUSING, bottom=False)
    fan(m, -17.7, -1.4, 30, 1.15)

    # Lift overrun, condenser row and ducts.
    m.box(-3.4, -7.9, top, 9.1, 7.1, 3.3, "8d867a", top=PAVER)
    m.box(-3.4, -7.9, 33.9, 6.2, 4.3, .05, GRAVEL, bottom=False)
    m.box(-1.2, -13.9, top+.2, 4.8, 1.2, 1.1, STEEL)
    m.box(-6.1, -14.2, top, 1.5, 2.6, 1.3, HOUSING)
    m.column(2.8, -8.4, top, .55, 1.7, STEEL, 9 if m.detail else 5)
    # Plant along the west edge of the main roof.
    m.box(-25.3, -9.2, ROOF+.2, 1.6, 5.3, 1.7, STEEL)
    m.box(-21.8, -10.9, ROOF, 1.7, 2.2, 1.6, HOUSING)
    m.box(-22.7, -1.2, ROOF, 2.2, 3.1, 1.3, HOUSING)

    # Pale roof terrace over the wing, with a return beside the penthouse.
    deck = [(-5, 1.4), (17.5, 1.4), (17.5, 24.7), (2, 24.7), (2, 5.8), (-5, 5.8)]
    m.prism(deck, ROOF, ROOF+.16, PAVER, "ddd6c5")
    if m.detail:
        for i in range(5):
            m.column(-3.1+.95*i, -13.9, top+1.3, .36, .09, DARK, 8)
        for i in range(4):
            m.column(-25.3, -11.1+1.27*i, ROOF+1.9, .46, .09, DARK, 8)
        for z in (27.7, 29):
            for w in m.walls(house):
                w.panel(w.length/2, z, w.length, .1, "6c675f", .05)
        m.box(x1+.05, -3.1, ROOF, .15, 1.1, 2.15, DARK)
        z = ROOF+.16
        for (p, q) in ((deck[1], deck[2]), (deck[2], deck[3]), (deck[3], deck[4]), (deck[4], deck[5])):
            w = m.wall(p, q)
            n = max(1, round(w.length/2.4))
            for i in range(n+1):
                w.box(min(max(w.length*i/n, .05), w.length-.05), z, .07, .07, 1.05, FRAME, -.08)
            for h in (.55, 1.02):
                w.box(w.length/2, z+h, w.length, .06, .06, FRAME, -.08)
        for x, y in ((5.8, 20.1), (11.7, 20), (9.4, 16.2), (5.8, 11.8), (9.6, 10.9)):
            m.column(x, y, z, .08, .7, DARK, 5)
            m.column(x, y, z+.7, .62, .07, "555b59", 10)
            for u, v in ((1, .3), (-.3, 1), (-1, -.3), (.3, -1)):
                m.box(x+u, y+v, z, .46, .46, .48, "494f4e", .3)
        for x, y in ((3, 19.4), (16, 19.5), (16.2, 2.6)):
            planter(m, x, y, z, .5, "50473e", "7a7c43")

    # The survey maximum is assigned to the centre flagpole.
    flag(m, -3.7, -24.9, ROOF, 8.2, .9)
    if not m.detail:
        m.quad((-3.7, -24.9, 32.5), (-.1, -24.6, 32.2), (-.1, -24.6, 34), (-3.7, -24.9, 34.3), "bb8c8c")


def build(m):
    shell = plan()
    # Blank party wall at the west, five glazed faces elsewhere.
    for i, (a, b) in enumerate(edges(shell)):
        z = BAND if i else SILL-.02
        m.quad((*a, z), (*b, z), (*b, ROOF), (*a, ROOF), STONE if i == 5 else PANE)
    for i, wall in enumerate(m.walls(shell)):
        if i == 5:
            continue
        curtain_wall(m, wall, i)
        if i:
            wall.panel(wall.length/2, BAND, wall.length, SILL-BAND, SPANDREL, .1)
            wall.panel(wall.length/2, ROOF-.02, wall.length, .37, FRAME, .1)
            if m.detail:
                n = round(wall.length/6.65)
                for j in range(n):
                    x = wall.length*(j+.5)/n
                    wall.panel(x, 1, wall.length/n-1.4, 2.4, glass("38434a") if j % 3 else DARK, .05)
        else:
            wall.panel(wall.length/2, ROOF-.02, wall.length, .37, BRONZE, .1)
    street(m)
    # Low rear projections shown in the survey outline.
    m.box(2.92, 39.3, -2, 4.6, 2.05, 5.2, STONE)
    m.box(-1.25, 34.55, -2, 1.15, 4.7, 5.2, STONE)
    roof(m)
