"""165 O'Farrell Street. A narrow 1908 loft with paired canted bays. Metres.

+Y faces O'Farrell Street. Z is measured from the map's ground at the middle
of the lot, about 1 m below the sidewalk. See source.json for the evidence.
"""
from art import brass, brick, glass, masonry, metal, warm, window

PLACE = dict(name="165 O'Farrell Street", at=[-122.4073563, 37.7862434], angle=9.12,
             group="building", order=99, view=[0, 17, 13, 20.15, 55, 106], detail=60,
             replace=[[0, 0, 8.2, 38]])

EAST, WEST, FRONT, REAR = 4.56, -4.56, 19.5, -20.12
ROOF = 24.0
FLOORS = (7.0, 10.5, 13.8, 17.1, 20.4)  # floors 2-6, from the escape landings
CREAM, NAVY, BLACK = masonry("e7dfcf"), metal("354157"), metal("333743")
GOLD, PANE = metal("d2b36c"), glass("4b6577")
SIDE, ROOFING = brick("c2ad98"), "a9b0aa"
STEEL, UNIT = "9ba1a1", "8a9192"
ROOM = window("5f6f78")

# Occupied rooms, identical at both detail levels: (floor, bay, pane).
LIT = {(1, 0, 1), (2, 1, 0), (2, 1, 1), (4, 0, 0)}
LIT_REAR = {(1, 2), (3, 0)}
LIT_WELL = {(2, 1), (3, 4)}


def shell(m):
    ring = [(WEST, REAR), (EAST, REAR), (EAST, FRONT), (WEST, FRONT)]
    for i, tint in enumerate((SIDE, SIDE, CREAM, SIDE)):
        a, b = ring[i], ring[(i+1) % 4]
        m.quad((*a, -3), (*b, -3), (*b, ROOF), (*a, ROOF), tint)
    m.cap(ring, ROOF, ROOFING)
    # Parapets: the returns show 40.5 m on the sides, 40.7 m at the front.
    t, depth = .32, FRONT-REAR
    for x in (WEST+t/2, EAST-t/2):
        m.box(x, (FRONT+REAR-.5)/2, ROOF, t, depth-.5, 1.45, "d9d5ca", bottom=False)
    m.box(0, REAR+t/2, ROOF, EAST-WEST-2*t, t, 1.1, "d9d5ca", bottom=False)
    m.box(0, FRONT-.25, ROOF, EAST-WEST, .5, 1.7, "d9d5ca", bottom=False)


def bay(m, f, k):
    """One three-storey canted bay, then the paired top-floor windows."""
    c = (2.98, -2.98)[k]
    out = FRONT+.7
    plan = [(c+1.44, FRONT), (c+.93, out), (c-.93, out), (c-1.44, FRONT)]
    lo, hi = FLOORS[1]+.1, 20.45
    for a, b in zip(plan, plan[1:]):
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), NAVY)
    m.cap(plan, hi, NAVY)
    m.box(c, FRONT+.41, hi-.02, 3.1, .82, .3, NAVY)
    for j, (a, b) in enumerate(zip(plan, plan[1:])):
        w = m.wall(a, b)
        s, width = w.length/2, w.length-(.34 if j == 1 else .28)
        for n in (1, 2, 3):
            z = FLOORS[n]
            pane = ROOM if (n, k, j) in LIT else PANE
            w.panel(s, z+.72, width, 2.02, pane, .04)
            if n > 1:
                w.panel(s, z-.24, width, .56, GOLD, .05)
            if m.detail:
                w.box(s, z+1.72, width, .07, .08, NAVY, .05)
                w.box(s, z+.55, w.length, .1, .12, NAVY, .05)
    # Sixth floor: a flat navy surround, two sashes and a small gilt boss.
    s = EAST-c
    f.box(s, FLOORS[4]+.36, 2.95, .14, 2.12, NAVY, .07)
    for j, d in enumerate((-.7, .7)):
        f.panel(s+d, FLOORS[4]+.74, .98, 1.42, ROOM if (4, k, j) in LIT else PANE, .17)
        if m.detail:
            f.box(s+d, FLOORS[4]+1.42, .98, .06, .07, NAVY, .19)
    if m.detail:
        f.box(s, FLOORS[4]+.38, .72, .12, .22, GOLD, .2)


def street_front(m):
    f = m.wall((EAST, FRONT), (WEST, FRONT))
    middle = f.length/2
    # Shop glazing below, then a wide second-floor window group.
    f.box(middle, -3, f.length, .22, 9.75, NAVY, .11)
    for s, w in ((1.72, 2.75), (f.length-1.72, 2.75)):
        f.panel(s, 1.45, w, 3.35, warm("8d8a84"), .25)
        f.panel(s, 5.0, w, .95, PANE, .25)
    f.panel(middle, 1.1, 1.85, 3.7, PANE, .25)
    f.panel(middle, 5.0, 1.85, .95, PANE, .25)
    for k, (s, w) in enumerate(((1.6, 2.7), (middle, 1.3), (f.length-1.6, 2.7))):
        f.box(s, 7.1, w+.3, .14, 2.8, NAVY, .07)
        f.panel(s, 7.45, w, 2.15, PANE, .17)
        if m.detail and k != 1:
            for d in (-w/6, w/6):
                f.box(s+d, 7.45, .1, .06, 2.15, NAVY, .19)
    f.box(middle, 6.55, f.length, .42, .3, NAVY, .21)
    # The belt course returned a continuous line at 25.5 m.
    f.box(middle, 10.24, f.length, .92, .32, NAVY, .46)
    for k in (0, 1):
        bay(m, f, k)
    # Small windows on the cream strip behind the escape.
    for z in FLOORS[1:]:
        f.panel(middle, z+.72, 1.02, 1.42 if z == FLOORS[-1] else 1.85, PANE, .05)
    # Grooved frieze, gilt moulding and black bracketed cornice.
    if m.detail:
        for i in range(3):
            f.box(middle, 22.62+i*.2, f.length, .08, .07, "c9c1b2", .04)
    half, gap = f.length/2, .42
    for side in (-1, 1):
        s = middle+side*(half+gap)/2
        w = half-gap
        f.box(s, 23.28, w, .2, .24, GOLD, .1)
        f.box(s, 23.52, w, .34, 1.02, BLACK, .17)
        f.box(s, 24.54, w, 1.42, .5, BLACK, .71)
        for i in range(6 if m.detail else 3):
            d = gap+.18+i*(w-.36)/(5 if m.detail else 2)
            large = i in (0, 5 if m.detail else 2)
            f.box(middle+side*d, 23.3 if large else 23.75, .34 if large else .24,
                  1.12 if large else .86, 1.24 if large else .79, BLACK,
                  .56 if large else .43)


def fire_escape(m):
    """Landings at the surveyed levels, with one flight between each pair."""
    w, out, rail = 1.6, 20.92, .95
    y0 = FRONT+.03
    for i, z in enumerate(FLOORS):
        m.box(0, (y0+out)/2, z-.05, 2*w, out-y0, .09, BLACK)
        m.box(0, out-.04, z+rail, 2*w, .08, .08, BLACK)
        for x in (-w+.04, w-.04):
            m.box(x, (y0+out)/2, z+rail, .08, out-y0-.1, .08, BLACK)
            m.box(x, out-.04, z, .08, .08, rail, BLACK)
        if m.detail:
            for j in range(1, 11):
                m.box(-w+j*2*w/11, out-.04, z+.04, .045, .045, rail-.04, BLACK,
                      top=False, bottom=False)
            for x in (-w+.04, w-.04):
                for y in (y0+.35, y0+.7, y0+1.05):
                    m.box(x, y, z+.04, .045, .045, rail-.04, BLACK, top=False, bottom=False)
    for z, top in zip(FLOORS, FLOORS[1:]):
        for y in (20.2, 20.7) if m.detail else (20.45,):
            m.beam((1.05, y, z+.04), (-1.05, y, top), .055, BLACK, 4)
        if m.detail:
            for j in range(1, 9):
                t = j/9
                m.box(1.05-2.1*t, 20.45, z+(top-z)*t, .24, .5, .035, BLACK)
    # Roof ladder through the break in the cornice.
    for x in (-.22, .22):
        m.box(x, 20.05, FLOORS[-1], .06, .06, 5.9, BLACK)
        m.box(x, 19.55, 26.24, .06, 1.06, .06, BLACK)
    if m.detail:
        for j in range(14):
            m.box(0, 20.05, FLOORS[-1]+.35+j*.4, .4, .04, .04, BLACK)


def other_walls(m):
    rear = m.wall((WEST, REAR), (EAST, REAR))
    for n, z in enumerate((3.6, *FLOORS)):
        for j in range(3):
            tint = ROOM if (n, j) in LIT_REAR else PANE
            rear.panel(1.65+j*2.91, z+.85, 1.35, 1.85, tint, .05)
    # Only the part above the neighbouring light well is visible.
    well = m.wall((WEST, 7.0), (WEST, -14.8))
    for n, z in enumerate(FLOORS[1:], 1):
        if n == 1:
            continue
        for j in range(6):
            tint = ROOM if (n, j) in LIT_WELL else PANE
            well.panel(1.8+j*3.64, z+.9, 1.3, 1.65, tint, .05)


def rooftop(m):
    # Stair and lift housing, stepped in at its south end, then a lower room.
    m.box(-2.36, 12.1, ROOF, 4.32, 7.8, 3.9, "c9cbc3", top="b3bab3", bottom=False)
    m.box(-2.76, 6.4, ROOF, 3.52, 3.6, 3.9, "c9cbc3", top="b3bab3", bottom=False)
    m.box(1.38, 5.45, ROOF, 2.6, 5.7, 1.7, UNIT, bottom=False)
    # Mechanical units and duct at positions seen in the returns.
    m.box(1.45, -1.35, ROOF, 1.7, 1.5, 2.3, STEEL, bottom=False)
    m.box(.5, -13.35, ROOF, 4.1, 1.2, 2.2, STEEL, bottom=False)
    m.box(-.3, -16.0, ROOF, 5.2, 1.15, 2.2, UNIT, bottom=False)
    m.box(-.2, -18.5, ROOF, 4.9, 1.2, 1.4, STEEL, bottom=False)
    m.box(-1.75, -4.1, ROOF+.75, .8, 16.6, .75, STEEL)
    if m.detail:
        for y in (2.5, -2, -6.5, -11):
            m.box(-1.75, y, ROOF, .6, .16, .75, UNIT, top=False, bottom=False)
        for x in (-.6, .5, 1.6):
            m.column(x, -13.35, ROOF+2.2, .38, .1, "596267", 10)
        for x in (-1.9, -.3, 1.3):
            m.column(x, -16.0, ROOF+2.2, .38, .1, "596267", 10)
        for y in (4.0, 6.6):
            m.column(1.38, y, ROOF+1.7, .5, .12, "596267", 10)
        # Door from the housing to the roof.
        m.quad((-.18, 12.1, ROOF+.1), (-.18, 13.0, ROOF+.1),
               (-.18, 13.0, ROOF+2.2), (-.18, 12.1, ROOF+2.2), NAVY)


def build(m):
    shell(m)
    street_front(m)
    fire_escape(m)
    other_walls(m)
    rooftop(m)
