"""11 Channel Street (660 Summer Street), a two-height federal warehouse.

+X runs along the long axis to the northeast, +Y faces the haul road and
-Y faces the paved yard. Metres above local ground.
"""
from art import brick, glass, lit, metal, warm

PLACE = dict(name="11 Channel Street", at=[-71.0379449, 42.3455254], angle=54.89,
             group="civic", view=[-1, -3, 3, 19.05, 54, -108], detail=60,
             replace=[[0, 0, 53, 22]])

# Survey outline and the step between the two blocks.
WEST, STEP, EAST, HALF = -27.35, -11.61, 27.35, 11.73
# Lidar levels. Roof deck, then parapet.
TALL, LOW = (8.63, 9.17), (6.27, 6.80)
PARAPET = .38
FASCIA = .62
RECESS = .16

BRICK = brick("a88070")
PIER = "cbc0b0"
COPING = "cdc6ba"
DECK = "aeaeaa"
CURB = "999a98"
DOOR = metal("7f898c")
SLAT = metal("697377")
STEEL = metal("5d676b")
PANE = glass("40525d")
ROOM = warm("f3c98c")
GUARD = "e8bd35"


def ring(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, x1, levels, joined=False):
    """Roof deck, parapet lip and coping. A joined block abuts a taller wall."""
    deck, top = levels
    x2, x3, y = x0 if joined else x0+PARAPET, x1-PARAPET, HALF-PARAPET
    if joined:
        m.cap([(x0, -HALF), (x1, -HALF), (x1, HALF), (x0, HALF),
               (x0, y), (x3, y), (x3, -y), (x0, -y)], top, COPING)
    else:
        m.cap(ring(x0, x1, -HALF, HALF), top, COPING, [ring(x2, x3, -y, y)])
    lip = [(x2, y), (x3, y), (x3, -y), (x2, -y)]
    for (a, b) in list(zip(lip, lip[1:]+lip[:1]))[:3 if joined else 4]:
        m.quad((*a, deck), (*b, deck), (*b, top), (*a, top), CURB)
    m.cap(ring(x2, x3, -y, y), deck, DECK)


def facades(m):
    # Seven structural bays along the building and three across it.
    tall = [WEST+i*(STEP-WEST)/2 for i in range(3)]
    low = [STEP+i*(EAST-STEP)/5 for i in range(6)]
    cross = [-HALF+i*2*HALF/3 for i in range(4)]
    r = RECESS
    for sign in (-1, 1):
        for x0, x1, top, marks in ((WEST, STEP, TALL[1], tall),
                                   (STEP, EAST, LOW[1], low)):
            a, b = (x0, x1) if sign < 0 else (x1, x0)
            m.wall((a, sign*(HALF-r)), (b, sign*(HALF-r))).panel(
                (x1-x0)/2, 0, x1-x0, top-FASCIA, BRICK, 0)
            face = m.wall((a, sign*HALF), (b, sign*HALF))
            face.panel((x1-x0)/2, top-FASCIA, x1-x0, FASCIA, COPING, 0)
            # Underside of the edge band.
            lo, hi = sorted((sign*HALF, sign*(HALF-r)))
            m.cap(ring(x0, x1, lo, hi)[::-1], top-FASCIA, COPING)
            for x in marks[1:-1]:
                m.box(x, sign*(HALF-r/2), 0, .56, r, top-FASCIA, PIER,
                      top=False, bottom=False)
    for x, sign, top in ((WEST, -1, TALL[1]), (EAST, 1, LOW[1])):
        a, b = (HALF, -HALF) if sign < 0 else (-HALF, HALF)
        m.wall((x-sign*r, a), (x-sign*r, b)).panel(HALF, 0, 2*HALF, top-FASCIA, BRICK, 0)
        m.wall((x, a), (x, b)).panel(HALF, top-FASCIA, 2*HALF, FASCIA, COPING, 0)
        lo, hi = sorted((x, x-sign*r))
        m.cap(ring(lo, hi, -HALF, HALF)[::-1], top-FASCIA, COPING)
        for y in cross[1:-1]:
            m.box(x-sign*r/2, y, 0, r, .56, top-FASCIA, PIER, top=False, bottom=False)
        for y in (-1, 1):
            m.box(x-sign*.28, y*(HALF-.28), 0, .56, .56, top-FASCIA, PIER,
                  top=False, bottom=False)
    # Shared pier where the roof steps down, below the low edge band.
    for y in (-1, 1):
        m.box(STEP, y*(HALF-r/2), 0, .56, r, LOW[1]-FASCIA, PIER, top=False, bottom=False)
        m.box(STEP-.14, y*(HALF-r/2), LOW[1]-FASCIA, .28, r, TALL[1]-LOW[1],
              PIER, top=False, bottom=False)
    # Upper wall of the tall block, seen across the lower roof.
    side = m.wall((STEP, -HALF), (STEP, HALF))
    side.panel(HALF, LOW[0], 2*(HALF-r), TALL[1]-FASCIA-LOW[0], BRICK, 0)
    side.panel(HALF, TALL[1]-FASCIA, 2*HALF, FASCIA, COPING, 0)
    return tall, low, cross


def overhead(m, wall, s, w, h, lamp):
    """A sectional loading door with a steel frame and small wall light."""
    wall.panel(s, .02, w, h, DOOR, .03)
    for q in (s-w/2-.09, s+w/2+.09):
        wall.box(q, 0, .18, .16, h+.18, STEEL, .06)
    wall.box(s, h, w, .16, .18, STEEL, .06)
    if m.detail:
        for i in range(1, 6):
            wall.panel(s, h*i/6, w, .07, SLAT, .045)
        for k in (-1, 1):
            x, y = wall.xy(s+k*(w/2+.42), .75)
            m.column(x, y, 0, .11, 1.05, GUARD, 8)
    wall.box(s, h+.42, .46, .24, .2, lit("ffd9a0") if lamp else STEEL, .12)
    if lamp:
        x, y = wall.xy(s, 1.5)
        m.light(x, y, .15, 5.5, "ffc98a")


def entry(m, wall, s):
    wall.panel(s, .02, 1.05, 2.2, STEEL, .03)
    wall.box(s, 2.45, 1.7, .7, .12, STEEL, .35)


def windows(m, wall, s, z, occupied):
    """Four small high panes. Only named rooms are lit."""
    for i in range(4):
        q = s+(i-1.5)*1.42
        wall.panel(q, z, 1.22, .92, ROOM if i in occupied else PANE, .03)
        if m.detail:
            wall.box(q, z-.1, 1.32, .14, .1, PIER, .05)


def openings(m, tall, low, cross):
    yard = m.wall((WEST, -HALF+RECESS), (EAST, -HALF+RECESS))
    at = lambda xs, i: (xs[i]+xs[i+1])/2-WEST
    overhead(m, yard, at(tall, 1), 4.2, 4.6, True)
    windows(m, yard, at(tall, 0), 5.35, (2,))
    entry(m, yard, at(tall, 0)+2)
    for i, lamp in ((0, False), (1, True), (3, False)):
        overhead(m, yard, at(low, i), 3.9, 4.2, lamp)
    entry(m, yard, at(low, 2))
    # The southwest front has a concrete drive at its yard-side bay.
    front = m.wall((WEST+RECESS, HALF), (WEST+RECESS, -HALF))
    mid = [HALF-(cross[i]+cross[i+1])/2 for i in range(3)]
    overhead(m, front, mid[0], 3.7, 4.3, True)
    windows(m, front, mid[1], 5.35, (0,))
    windows(m, front, mid[2], 5.35, (3,))
    entry(m, front, mid[1]+1.8)


def rooftop(m):
    # Four covered skylight curbs and one access hatch, placed from lidar.
    for x, y in ((-22.5, -5.6), (-22.4, 5.5), (-16.3, -5.6), (-16.3, 5.4)):
        m.box(x, y, TALL[0], 1.45, 1.45, .28, "9b9c9a", bottom=False)
        if m.detail:
            m.box(x, y, TALL[0]+.28, 1.2, 1.2, .04, "bcbcb8", bottom=False)
    m.box(23.55, 3, LOW[0], 1.0, 1.15, .38, "8c6158", bottom=False)
    for x, y in ((-3.9, -10.2), (10.4, -10.2), (-2.4, 10.1), (12.4, 10.1), (26.2, 10.7)):
        m.column(x, y, LOW[0], .1, 1.15, STEEL, 8 if m.detail else 5)
        if m.detail:
            m.column(x, y, LOW[0], .24, .16, CURB, 8)
    if m.detail:
        # Rainwater outlets through the upper wall.
        for y in (-7.8, 0, 7.8):
            m.box(STEP+.08, y, TALL[0]-.28, .16, .4, .22, STEEL)


def build(m):
    block(m, WEST, STEP, TALL)
    block(m, STEP, EAST, LOW, True)
    bays = facades(m)
    openings(m, *bays)
    rooftop(m)
