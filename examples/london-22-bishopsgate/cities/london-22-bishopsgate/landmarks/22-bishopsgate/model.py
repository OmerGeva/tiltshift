"""22 Bishopsgate, London. Three stepped tiers of folded glass.

Local X runs down Bishopsgate toward the south-west prow. The street is on -Y.
"""
from math import cos, hypot, sin
from art import edges, glass, lit, metal, warm, window

# Ground outline, counterclockwise. Short sides are the vertical folds between
# the broad planes.
LOW = [(-39.5, -16.4), (-16, -18), (-14.3, -16.4), (13.2, -18), (15, -16.4), (44.5, -18),
       (45.3, -11.5), (43.4, .4), (41.6, 1.2), (38.3, 12.6), (36.5, 13.3), (28, 23.4),
       (12, 23.9), (10, 20.6), (-6, 18.4), (-8, 16.9), (-26, 17.6), (-39.5, 17.4),
       (-44, 12.6), (-44.6, -1.5), (-43.1, -10.6)]
# The north-west strip and the south-east corner stop first.
MID = LOW[2:10] + [(30.2, 16.2), (10.4, 18.2), (-6, 17.7), (-8, 16.9), (-26, 17.6),
                   (-39.5, 17.4), (-44, 12.6), (-44.3, 7.4), (-31.4, -4.7)]
# The last floors keep the prow and run back along the core.
TOP = LOW[4:8] + [(29.5, 5.6), (5, 9.8), (-15.6, 10.9), (-20.3, 5.4), (-18.2, -1.5), (-4.6, -9.2)]

PLACE = dict(name="22 Bishopsgate", at=[-0.0829994, 51.5144453], angle=-123.05,
             group="tower", view=[0, 0, 132, 16.12, 62, 84], detail=54,
             replace=[LOW],
             lot=dict(ground=[(-39.9, -17), (-16, -18.6), (44.9, -18.6), (45.9, -11.5), (44, 1.2),
                              (38.8, 13.1), (28.3, 24), (11.6, 24.5), (9.6, 21.1), (-6.2, 18.9),
                              (-26, 18.1), (-39.8, 17.9), (-44.5, 12.8), (-45.2, -1.5), (-43.6, -10.9)],
                      surface="plaza"))

FLOOR = 4.07
SKIN = 3*FLOOR
OPEN = 6.25
T1, T2, T3 = 213, 255, 278
BLUE = glass("6796b4")
PALE = glass("86aec4")
SKY = glass("7ba6bd")
SEAM = metal("bccdd6")
SPANDREL = metal("9db3c0")
SLAT = metal("a7b3ba")
VENT = "3b474f"
LOBBY = glass("5b7583")
WHITE = "d9dcda"
DECK = "a9aeae"
PLANT = metal("858e93")


def skin(m, ring, z, top):
    """One quad for each facet. Folds are paler, as they face the sky."""
    for (a, b) in edges(ring):
        fold = hypot(b[0]-a[0], b[1]-a[1]) < 3
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), PALE if fold else BLUE)


def floors(m, ring, z, top):
    n = int(z/FLOOR)+1
    walls = m.walls(ring)
    while n*FLOOR < top-1:
        for w in walls:
            if w.length > 3:
                w.panel(w.length/2, n*FLOOR-.27, w.length, .54, SPANDREL, .07)
        n += 1
    # Every second panel joint. Glass panels are close to 2 m wide.
    for w in walls:
        bays = int(w.length/4.16)
        for i in range(1, bays):
            w.panel(w.length*i/bays, z, .17, top-z, SPANDREL, .055)


def rooms(m, ring, z, top, seed):
    """A few occupied runs of bays. The same ones light up near and far."""
    n = int(z/FLOOR)+1
    while (n+1)*FLOOR < top:
        for j, w in enumerate(m.walls(ring)):
            bays = int(w.length/2.08)
            if bays < 3:
                continue
            k = (n*n*37+n*j*53+j*101+n*17+seed) % 211
            if n in (10, 28, 44) or k > 66:
                continue
            run = min(2+k % 4, bays-1)
            start = (k*7+n*5) % (bays-run+1)
            tint = ("6f98b1", "769db4", "6790aa")[k % 3]
            w.panel((start+run/2)*2.08, n*FLOOR+.55, run*2.08-.3, 2.5,
                    warm(tint) if k % 3 else window(tint), .08)
        n += 1


def louvres(m, wall, z, h, step=2.7, out=.09):
    """Half a panel of dark vent beside half a panel of glass."""
    n = max(1, round(wall.length/step))
    if m.detail:
        for i in range(n):
            wall.panel(wall.length*(i+.5)/n, z, wall.length/n*.5, h, VENT, out)
    else:
        wall.panel(wall.length/2, z, wall.length*.98, h, "6c8391", out)


def screen(m, ring, deck, top, vents):
    """Open parapet above a sunken roof, louvred only on the plant sides."""
    m.cap(ring, deck, DECK)
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        tint = SLAT if i in vents else SKY
        m.quad((*a, deck), (*b, deck), (*b, top), (*a, top), tint)
        m.quad((*b, deck), (*a, deck), (*a, top), (*b, top), PLANT)
        if i in vents:
            louvres(m, w, deck+.3, top-deck-.7, 1.9)
        w.box(w.length/2, top-.35, w.length, .5, .35, SEAM, -.1)


def cradle(m, x, y, z, angle, reach):
    """Facade access crane at rest on the roof."""
    m.box(x, y, z, 5.4, 3, 3.3, WHITE, angle, bottom=False)
    a = (x, y, z+3.6)
    m.beam(a, (x+reach*cos(angle), y+reach*sin(angle), z+4.4), .42, WHITE, 4)


def base(m):
    # Tall lobby set behind round columns on the Bishopsgate frontage.
    upper = [(-39.2, -13.2), (43.6, -13.6)] + LOW[7:-1]
    # The access road from Great St Helen's runs under the north-east side.
    ring = upper[:9] + [(-6, 18.4), (-7.5, 10.6), (-37.6, 10.6), (-38.4, -10)]
    m.sides(ring, 0, ring, OPEN, LOBBY)
    m.sides(upper, OPEN, upper, SKIN, LOBBY)
    m.cap(upper[::-1], OPEN, "8d989c")
    for x, y in ((-12, 16), (-21, 16.4), (-30, 16.4), (-39, 15.6), (-43, 6), (-43, -4)):
        m.column(x, y, 0, .62, OPEN, WHITE, 8 if m.detail else 5, cap=False)
    for x in (-15, -33):
        m.light(x, 14, 4.5, 6, "ffd6a0")
    front = m.wall(ring[0], ring[1])
    s = front.length
    for i in range(12):
        t = s*(i+.5)/12
        if i == 10:
            # Covered public passage toward Crosby Square.
            front.panel(t, 0, 5.8, 6.25, "28333a", .08)
            front.panel(t, 5.6, 5.4, .3, lit("ffd9a0"), .14)
            continue
        front.panel(t, .5, 4.7, 7.2, warm("b8a487") if i in (1, 2, 5, 8) else glass("6d8791"), .08)
        if m.detail:
            front.panel(t+3.2, 0, .3, SKIN, SEAM, .12)
            front.panel(t, 8, 6.2, .4, SEAM, .13)
    for i in range(9):
        m.column(-36.6+i*9.7, -15.7, 0, .75, SKIN, WHITE, 10 if m.detail else 5, cap=False)
    # Underside of the first office floor.
    m.cap([(x, y) for x, y in LOW[::-1]], SKIN, "8d989c")
    # Plain glass canopies at the two published heights. Artwork is left out.
    canopy = glass("7f9ea6")
    m.box(-1, -19.2, 16.7, 84, 2.6, .3, canopy)
    m.box(-45.6, -4.5, 16.7, 2.2, 21, .3, canopy)
    m.box(-34, -18.4, 8, 15, 3.6, .3, canopy)
    # Projecting glass room in the middle of the frontage.
    m.box(0, -17.2, 6.3, 9.4, 3.4, 9.5, glass("7fa2ad"))
    if m.detail:
        for i in range(15):
            m.box(-40+i*5.6, -19.2, 17, .16, 2.6, .24, SEAM, bottom=False)
        for w in m.walls(LOW)[8:19]:
            for i in range(int(w.length/4.2)):
                w.panel((i+.5)*4.2, OPEN+.2, .24, SKIN-OPEN-.5, SEAM, .1)
    for x in (-32, -11, 11, 30):
        m.light(x, -16.6, 5, 9, "ffd6a0")


def build(m):
    base(m)
    skin(m, LOW, SKIN, T1-1.6)
    skin(m, MID, T1-1.6, T2-8.2)
    skin(m, TOP, T2-1.6, T3-7.2)
    if m.detail:
        floors(m, LOW, SKIN, T1-1.6)
        floors(m, MID, T1-1.6, T2-8.2)
        floors(m, TOP, T2-1.6, T3-7.2)

    rooms(m, LOW, SKIN, T1-1.6, 11)
    rooms(m, MID, T1-1.6, T2-8.2, 47)
    rooms(m, TOP, T2-1.6, T3-7.2, 5)

    # Plant floors 7, 25 and 41, with vents on the sides seen in photographs.
    walls = m.walls(LOW)
    for i, z in ((10, 10), (28, 28), (44, 44)):
        for j in (0, 9, 11, 13, 15, 16, 18):
            louvres(m, walls[j], z*FLOOR+.45, FLOOR-.9)

    screen(m, LOW, T1-1.6, T1, ())
    # The street and prow keep glass to the top. Plant faces are louvred.
    screen(m, MID, T2-8.2, T2, (8, 9, 10, 11, 12, 13, 14, 15, 16))
    screen(m, TOP, T3-7.2, T3, (4, 5, 6, 7, 8, 9))

    # Lift overrun and cooling plant below the screens.
    m.box(4, .2, T3-7.2, 20, 8.5, 4.9, PLANT, .1, top="737c80", bottom=False)
    m.box(-29.5, 9, T2-8.2, 15, 9.5, 5.2, PLANT, top="737c80", bottom=False)
    m.box(18, 12.3, T2-8.2, 13, 4.6, 4.4, PLANT, -.16, top="737c80", bottom=False)
    cradle(m, 33.6, -9.6, T3-3.6, 2.7, 8.5)
    cradle(m, 34.4, 7.3, T2-3.4, -.7, 6.5)
    cradle(m, -30.5, -10.6, T1-1.6, .5, 7)
    if m.detail:
        for i in range(4):
            m.column(-34.4+i*3.6, 9, T2-3, 1.35, .7, "535c60", 10)
        for i in range(4):
            m.column(-1.5+i*3.7, .2, T3-2.3, 1.3, .6, "535c60", 10)
        # Open steel frame behind the glass at the prow.
        for x in (18, 24, 30, 36, 42):
            m.beam((x, -16.6, T3-.6), (x, -3, T3-.6), .16, WHITE, 4)
    for x, y in (TOP[1], TOP[3], TOP[6]):
        m.column(x*.985, y*.96, T3-.35, .28, .34, lit("ff4d3d"), 5)
