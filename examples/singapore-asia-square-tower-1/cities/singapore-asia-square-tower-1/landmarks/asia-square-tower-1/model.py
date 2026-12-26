"""Asia Square Tower 1, 8 Marina View, Singapore.

Eight slender shafts stand around a recessed core. Local +X faces south-east
and +Y north-east, so the tallest shaft holds the corner toward Marina Bay.
"""
from math import cos, pi, sin
from random import Random
from art import curtain, glass, metal, warm

W, D = 56, 62            # tower envelope, estimated
BASE, FLOOR = 21, 4.6    # podium top and office storey, estimated
SLOT = 1.5
XS = [(-28, -13), (-11.5, 5.5), (7, 28)]
YS = [(-31, -13), (-11.5, 7.5), (9, 31)]
TOP = 229
STOREYS = 38
CORE = 197


def rounded(w, s, e, n, r, steps):
    """The two north-east facing corners curve. The end toward Tower 2 is cut square."""
    path = [(w, s), (e, s)]
    for cx, start in ((e-r, 0), (w+r, pi/2)):
        path += [(cx+r*cos(start+pi/2*i/steps), n-r+r*sin(start+pi/2*i/steps))
                 for i in range(steps+1)]
    return path


PLACE = dict(name="Asia Square Tower 1", at=[103.851333333, 1.279], angle=-33,
             group="attraction", view=[0, 0, 112, 17.3, 58, -82], detail=62,
             anchor=[0, 0, 232], replace=[rounded(-33, -36, 34, 37, 9, 4)],
             lot=dict(ground=[-34.2, -37.2, 35.2, 38.2], surface="plaza"))

BLUE = curtain("3f6684")
SLATE = curtain("35495a")
WHITE = metal("e6ebec")
SILVER = metal("b9c4ca")
GREY = metal("6d747c")
VOID = glass("1d2a35")
PIXEL = glass("456a83")
FROST = metal("cfdedf")
JOINT = metal("a9bcc0")
LOBBY = glass("33454f")
DECK = "8f9698"
PV = glass("24384f")

EAVES = BASE+STOREYS*FLOOR
# column, row, crown storeys, glass, panel. Crowns stand on the 38 office floors.
# None marks the corner, which rises to the published roof height.
SHAFTS = [
    (2, 2, None, BLUE, WHITE),
    (2, 1, 1, SLATE, GREY),
    (2, 0, 3, BLUE, WHITE),
    (1, 2, 2, BLUE, SILVER),
    (0, 2, 1, SLATE, SILVER),
    (0, 1, 2, BLUE, WHITE),
    (0, 0, 1, SLATE, GREY),
    (1, 0, 2, BLUE, SILVER),
]


def crown(m, ring, inner, top, tint):
    """Parapet with a sunk deck, so the roof reads as a shell from above."""
    m.cap(ring, top, tint, [inner[::-1]])
    m.sides(inner[::-1], top-1.6, inner[::-1], top, tint)
    m.cap(inner, top-1.6, DECK)


def bands(m, face, z0, z1, tint, rnd):
    """Broken spandrels. Neighbouring runs join, so each run is one panel."""
    n = max(4, round(face.length/2.8))
    step = face.length/n
    z = z0
    while z < z1-.1:
        i = rnd.choice((0, 0, 1, 2))
        while i < n:
            run = min(n-i, rnd.choice((2, 2, 3, 4)))
            face.panel((i+run/2)*step, z+3.1, run*step, 1.5, tint, .1)
            i += run+rnd.choice((1, 2, 2, 3))
        z += FLOOR


def pixels(m, face, z0, z1, rnd):
    """Glass breaks up the foot of the crown and thins out toward the plain top."""
    n = max(4, round(face.length/2.8))
    step = face.length/n
    rows = round((z1-z0)/2.3)
    for j in range(rows):
        chance = .62*(1-(j+.5)/rows)**1.3
        i = 0
        while i < n:
            if rnd.random() < chance:
                run = min(n-i, rnd.choice((1, 2, 2)))
                face.panel((i+run/2)*step, z0+j*2.3, run*step, 2.3, PIXEL, .1)
                i += run
            i += 1


def shaft(m, col, row, storeys, pane, panel, rnd):
    top = TOP if storeys is None else EAVES+storeys*FLOOR
    (x0, x1), (y0, y1) = XS[col], YS[row]
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+.7, y0+.7), (x1-.7, y0+.7), (x1-.7, y1-.7), (x0+.7, y1-.7)]
    split = EAVES
    m.sides(ring, BASE, ring, split, pane)
    m.sides(ring, split, ring, top, panel)
    crown(m, ring, inner, top, panel)
    outside = (row == 0, col == 2, row == 2, col == 0)
    for face, out in zip(m.walls(ring), outside):
        if out:
            bands(m, face, BASE, split, panel, rnd)
        if out or top == TOP:
            pixels(m, face, max(split, BASE), top-9.2 if top == TOP else top-2.3, rnd)
        if m.detail and not out:
            # The bands turn the corner into the narrow slots.
            x, y = face.xy(face.length)
            near = face.length-1.3 if abs(x) > 27 or abs(y) > 30 else 1.3
            for f in range(rnd.randrange(2), STOREYS, 2):
                z = BASE+f*FLOOR+3.1
                if z+1.5 < split:
                    face.panel(near, z, 2.4, 1.5, panel, .06)
    if top != TOP:
        # Low solar arrays lie below the parapet.
        n = 5 if m.detail else 1
        w, d = x1-x0-4, y1-y0-4
        for i in range(n):
            y = y0+2+d*(i+.5)/n
            m.box((x0+x1)/2, y, top-1.5, w, d/n-(.9 if n > 1 else 0), .5, PV, bottom=False)


def podium(m):
    ring = rounded(-33, -36, 34, 37, 9, 8 if m.detail else 4)
    lobby = rounded(-28, -31, 29, 32, 7, 4 if m.detail else 2)
    m.sides(lobby, 0, lobby, 5.2, LOBBY)
    m.prism(ring, 5.2, BASE, FROST, cap="bfc9c8", bottom=True)
    for face in m.walls(ring):
        if m.detail:
            face.panel(face.length/2, BASE-.55, face.length, .55, SILVER, .12)
            face.panel(face.length/2, 5.2, face.length, .4, SILVER, .12)
        if face.length < 12:
            continue
        n = round(face.length/(3.4 if m.detail else 13))
        for i in range(1, n):
            face.panel(face.length*i/n, 5.2, .2 if m.detail else .4, BASE-5.2, JOINT, .08)
        k = round(face.length/9)
        for i in range(k):
            x, y = face.xy(face.length*(i+.5)/k, -2.2)
            m.column(x, y, 0, .5, 5.2, GREY, 8 if m.detail else 4, cap=False)
            if i % 2:
                m.light(x, y, 4.2, 7, "ffdcae")
    if m.detail:
        for face in m.walls(lobby):
            if face.length > 12:
                for i in range(1, 9, 3):
                    face.panel(face.length*i/9, .3, 4.2, 4.1, warm("8b8172"), .06)


def build(m):
    podium(m)
    m.box((XS[0][0]+XS[2][1])/2, 0, BASE, W-5, D-5, CORE-BASE, VOID, top=DECK, bottom=False)
    for i, spec in enumerate(SHAFTS):
        shaft(m, *spec, Random(811+i))
    # Plant on the core stays below the surrounding crowns.
    m.box(-3, -2, CORE, 13, 14, 2.2, SILVER, bottom=False)
    m.box(-7, 1, CORE+2.2, 3.6, 5, .8, GREY, bottom=False)
