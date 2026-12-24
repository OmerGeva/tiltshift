"""Ellis-O'Farrell Garage, 123 O'Farrell Street. A split-level parking structure.

Metres. +y faces O'Farrell Street, -y faces Ellis Street. Zero is 14.0 m
NAVD88, the map ground at the centre. The site falls about 3.5 m to Ellis.
"""
from art import glass, lit, metal, window

PLACE = dict(
    name="Ellis-O’Farrell Garage", at=[-122.4071094, 37.7860593], angle=9.37,
    group="building", order=98, view=[0, -9, 11, 18.6, 52, -28], detail=54,
    replace=[[[-13.61, 3.47], [-13.42, 44.75], [19.36, 44.75], [19.28, 41.12], [18.99, -12.7],
              [5.27, -12.65], [5.22, -16.95], [19.18, -16.91], [18.26, -40.39], [-22.63, -40.35],
              [-22.61, 1.71], [-13.44, 1.71]]])

CONCRETE, PALE, SHADE = "c9c4b8", "dad6cb", "aaa69d"
DECK, LINE, WHITE = "bfb5a3", "e2dccd", "efede6"
DARK, FLOOR = "35383b", "77746d"
FOOT = -4.5
NORTH, SOUTH = 24.45, 22.85           # the two roof decks
ELLIS = [4.7, 7.72, 10.74, 13.76, 16.8, 19.82]
OFARRELL = [7.25, 10.2, 13.2, 16.1, 19.05]
COLUMNS = [-18.2, -13, -7.8, -2.6, 2.6, 7.8, 11.3, 14.8, 18.1]
LAMP = "ffd9a0"


def slab(m, u0, u1, v0, v1, z0, z1, tint, top=None, bottom=False):
    m.box((u0+u1)/2, (v0+v1)/2, z0, u1-u0, v1-v0, z1-z0, tint, top=top, bottom=bottom)


def south_face(m, u0, u1, z0, z1, v, tint):
    m.quad((u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1), tint)


def north_face(m, u0, u1, z0, z1, v, tint):
    m.quad((u1, v, z0), (u0, v, z0), (u0, v, z1), (u1, v, z1), tint)


def brace(m, a, b, v, r=.15):
    """A diagonal in the Ellis Street frame. A flat strip at a distance."""
    if m.detail:
        m.beam((a[0], v, a[1]), (b[0], v, b[1]), r, WHITE, 4)
    else:
        m.quad(*[(x+d, v, z) for x, z, d in
                 ((*a, -.2), (*a, .2), (*b, .2), (*b, -.2))][::1 if b[1] > a[1] else -1], WHITE)


def shell(m):
    # Party walls. The street fronts and the light well are drawn separately.
    for a, b, top in (((19.0, -12.7), (19.2, 43.0), NORTH), ((18.3, -41), (18.9, -16.95), SOUTH),
                      ((-13.5, 43.0), (-13.5, 1.7), NORTH), ((-13.5, 1.7), (-22.6, 1.7), NORTH),
                      ((-22.6, 1.7), (-22.6, -12.7), NORTH), ((-22.6, -24.5), (-22.6, -41), SOUTH)):
        if a[1] == 43 or b[1] == 43:     # The top storey stops short of the eave.
            low = [(a[0], 40.8) if a[1] == 43 else a, (b[0], 40.8) if b[1] == 43 else b]
            m.quad((*a, FOOT), (*b, FOOT), (*b, 21.0), (*a, 21.0), CONCRETE)
            m.quad((*low[0], 21.0), (*low[1], 21.0), (*low[1], top), (*low[0], top), CONCRETE)
        else:
            m.quad((*a, FOOT), (*b, FOOT), (*b, top), (*a, top), CONCRETE)
    m.quad((-22.6, -12.7, FOOT), (-22.6, -24.5, FOOT), (-22.6, -24.5, SOUTH),
           (-22.6, -12.7, NORTH), CONCRETE)

    if m.detail:
        # Slab edges and column lines on the walls that stand clear of neighbours.
        for z in ELLIS[1:]:
            m.quad((18.38, -40.8, z-.3), (18.98, -17.1, z-.3), (18.98, -17.1, z), (18.38, -40.8, z), SHADE)
            m.quad((-22.66, 1.5, z-.3), (-22.66, -40.8, z-.3), (-22.66, -40.8, z), (-22.66, 1.5, z), SHADE)
        for i in range(5):
            y = -38.5+i*5
            x = 18.3+(y+41)*.0249
            m.box(x+.06, y, 5, .24, .55, 17.7, PALE, bottom=False)
        for i in range(8):
            m.box(-22.66, -38.5+i*5, 8, .24, .55, 14.2, PALE, bottom=False)


def decks(m):
    m.cap([(-22.6, -12.7), (19, -12.7), (19.2, 40.8), (-13.5, 40.8), (-13.5, 1.7), (-22.6, 1.7)],
          NORTH, DECK)
    m.cap([(-22.6, -41), (18.3, -41), (18.9, -16.95), (5.24, -16.95), (5.24, -24), (-4.6, -24),
           (-4.6, -17.8), (-12.7, -17.8), (-12.7, -24.5), (-22.6, -24.5)], SOUTH, DECK)
    m.cap([(-12.7, -17.8), (-4.6, -17.8), (-4.6, -12.7), (-12.7, -12.7)], NORTH, DECK)
    # West ramp joins the two roofs. The middle one drops to the storey below.
    m.quad((-22.6, -24.5, SOUTH), (-12.7, -24.5, SOUTH), (-12.7, -12.7, NORTH), (-22.6, -12.7, NORTH), "b7ad9c")
    m.quad((-4.6, -24, SOUTH), (5.24, -24, SOUTH), (5.24, -12.7, 21.6), (-4.6, -12.7, 21.6), "a89f90")
    south_face(m, -4.6, 5.24, 21.6, NORTH, -12.7, DARK)

    # Curbs also own the steps between decks.
    for box in ((-12.82, -12.58, -24.5, -17.8, 22.6, 24.5), (-4.72, -4.48, -24, -12.7, 21.4, 25.2),
                (5.12, 5.36, -24, -17.07, 21.4, 23.85), (-12.58, -4.72, -17.92, -17.68, 22.6, 24.75),
                (-4.48, 19, -12.82, -12.58, 23.9, 25.5), (5.36, 18.9, -17.07, -16.83, 22.2, 23.5)):
        slab(m, *box, PALE)
    # Parapets.
    slab(m, -13.5, 19.2, 40.5, 40.8, NORTH, 25.5, PALE)
    slab(m, 18.75, 19.05, -12.58, 40.5, NORTH, 25.5, PALE)
    slab(m, -13.5, -13.2, 1.7, 40.5, NORTH, 25.6, PALE)
    slab(m, -22.6, -13.5, 1.4, 1.7, NORTH, 25.4, PALE)
    slab(m, -22.6, -22.3, -24.5, 1.4, 22.6, 25.4, PALE)
    slab(m, -22.6, -22.3, -41, -24.5, SOUTH, 24, PALE)
    slab(m, -22.3, 18.3, -41, -40.7, SOUTH, 24, PALE)
    m.box(18.45, -28.9, SOUTH, .3, 23.8, 1.15, PALE, angle=-.0249, bottom=False)


def penthouses(m):
    slab(m, -13.2, -7.2, 1.9, 16.9, NORTH, 31.9, CONCRETE, top="aaa496")
    for box in ((-13.45, -7.05, 1.7, 2, 31.6, 33.1), (-13.45, -7.05, 16.7, 17, 31.6, 33.1),
                (-13.45, -13.15, 2, 16.7, 31.6, 33.1), (-7.35, -7.05, 2, 16.7, 31.6, 33.1)):
        slab(m, *box, PALE, bottom=True)
    slab(m, -13.2, -9.7, 17, 18.4, NORTH, 27.7, CONCRETE, top=SHADE)
    slab(m, -11, -5.2, 32.5, 34.6, NORTH, 27.1, CONCRETE, top="8f8b83")
    slab(m, -22.3, -19.6, -38.5, -31.6, SOUTH, 25.8, CONCRETE, top=SHADE)
    # Elevator lobby and stair doors onto the roof.
    for y, tint in ((5, glass("49565c")), (7.4, window("d9b27a")), (9.8, glass("49565c"))):
        m.quad((-7.13, y-.9, 24.5), (-7.13, y+.9, 24.5), (-7.13, y+.9, 26.8), (-7.13, y-.9, 26.8), tint)
    if m.detail:
        slab(m, -7.2, -5.6, 3.6, 11.2, 27.0, 27.2, PALE, bottom=True)
        m.quad((-19.54, -36, 22.9), (-19.54, -35, 22.9), (-19.54, -35, 25), (-19.54, -36, 25), "596064")
        south_face(m, -8.7, -7.6, 24.5, 26.6, 32.45, "596064")
        slab(m, -12.4, -9.6, 4, 7, 31.9, 32.7, metal("9da19f"))
        slab(m, -11.8, -9.4, 9.5, 12.5, 31.9, 32.6, metal("8f9492"))


def light_well(m):
    """The open slot between the halves, crossed by a white truss at each deck."""
    m.cap([(5.24, -16.95), (18.9, -16.95), (18.99, -12.7), (5.24, -12.7)], 14, "8d8a82")
    south_face(m, 5.24, 19, 14, 23.9, -12.7, DARK)
    north_face(m, 5.24, 18.9, 14, 22.2, -16.95, DARK)
    m.quad((5.24, -12.7, 14), (5.24, -16.95, 14), (5.24, -16.95, 22.8), (5.24, -12.7, 21.6), SHADE)
    # The slot is open to the east above the neighbour, with a wall below.
    m.quad((18.9, -16.95, FOOT), (19, -12.7, FOOT), (19, -12.7, 14.8), (18.9, -16.95, 14.8), CONCRETE)
    for z in (22.4,) if not m.detail else (16.3, 19.45, 22.4):
        south_face(m, 5.24, 19, z-1.1, z, -12.78, PALE)
        north_face(m, 5.24, 18.9, z-1.1, z, -16.87, PALE)
        path = [(5.7, -16.7), (8.8, -13), (12, -16.7), (15.1, -13), (18.2, -16.7)]
        for a, b in zip(path, path[1:]):
            if m.detail:
                m.beam((*a, z), (*b, z), .16, WHITE, 4)
            else:
                m.quad((a[0]-.2, a[1], z), (b[0]-.2, b[1], z), (b[0]+.2, b[1], z), (a[0]+.2, a[1], z),
                       WHITE) if b[1] < a[1] else m.quad(
                    (a[0]-.2, a[1], z), (a[0]+.2, a[1], z), (b[0]+.2, b[1], z), (b[0]-.2, b[1], z), WHITE)


def ellis_front(m):
    """Open concrete frame, inverted V braces and a blank stair bay to the west."""
    back, face = -37.8, -41
    south_face(m, -18.2, 18.2, FOOT, SOUTH, back, DARK)
    slab(m, -22.6, -18.2, face, back, FOOT, SOUTH, CONCRETE, top=False)
    m.quad((18.1, back, FOOT), (18.1, face, FOOT), (18.1, face, SOUTH), (18.1, back, SOUTH), SHADE)
    m.quad((-18.2, face, -.95), (18.1, face, -.95), (18.1, back, -.95), (-18.2, back, -.95), "4b4b49")
    for level, z in enumerate(ELLIS):
        m.quad((-18.2, face, z), (18.1, face, z), (18.1, back, z), (-18.2, back, z), FLOOR)
        slab(m, -18.2, 18.1, face, face+.3, z-.45, z+.7, CONCRETE, top=PALE, bottom=True)
    for i, u in enumerate(COLUMNS):
        w = .42 if i < 6 else .34
        slab(m, u-w, u+w, face-.28, face+.35, FOOT, SOUTH-.4, PALE, top=False)
        # The top of each column leans out under the cornice.
        if m.detail:
            m.quad((u-w, face-.28, 20.6), (u+w, face-.28, 20.6), (u+w, face-1.05, 22.4), (u-w, face-1.05, 22.4), PALE)
            for s in (-1, 1):
                p = [(u+s*w, face-.28, 20.6), (u+s*w, face-1.05, 22.4), (u+s*w, face-.28, 22.4)]
                m.tri(*(p if s > 0 else p[::-1]), SHADE)
    slab(m, -22.6, 18.3, face-1.2, face, 22.4, 22.98, PALE, bottom=True)
    slab(m, -18.2, 18.1, face-.3, face+.2, 4.25, 4.5, PALE, bottom=True)

    for bay, (a, b) in enumerate(zip(COLUMNS, COLUMNS[1:])):
        mid, inset = (a+b)/2, .5
        for level, z in enumerate(ELLIS):
            head = ELLIS[level+1]-.5 if level < 5 else 22.35
            brace(m, (a+inset, z+.75), (mid, head), face+.5)
            brace(m, (b-inset, z+.75), (mid, head), face+.5)
            # Separate ceiling fixtures. Most of the garage stays dark.
            if (bay*5+level*3) % 7 in (0, 3):
                south_face(m, mid-.75, mid+.75, z+1.55, z+1.73, face+.75, lit(LAMP))
        # Street storey. Two bays are the vehicle entry.
        if bay in (3, 4):
            south_face(m, a+.4, b-.4, 1.9, 4.25, face+.1, SHADE)
            if bay == 3:
                south_face(m, mid-.7, mid+.7, 1.55, 1.75, -39, lit(LAMP))
            continue
        south_face(m, a+.35, b-.35, -.9, 2.1, face+.3, window("857b6d") if bay in (1, 6) else glass("4b5a60"))
        south_face(m, a+.35, b-.35, 2.1, 4.25, face+.3, glass("3d484d"))
        south_face(m, a+.35, b-.35, FOOT, -.9, face+.3, SHADE)
        if m.detail:
            slab(m, a+.35, b-.35, face+.12, face+.3, 2.0, 2.2, metal("bfc0ba"), bottom=True)
            for k in (1, 2):
                x = a+(b-a)*k/3
                slab(m, x-.05, x+.05, face+.18, face+.3, -.9, 2, metal("9a9d9a"), top=False)
            brace(m, (a+.5, -.9), (mid, 4.2), face+.16)
            brace(m, (b-.5, -.9), (mid, 4.2), face+.16)
    if m.detail:
        for z in ELLIS:
            south_face(m, -22.6, -18.62, z-.06, z+.06, face-.03, SHADE)
        south_face(m, -21.2, -20.1, -1.5, .9, face-.04, "596064")


def ofarrell_front(m):
    """Horizontal deck edges behind a slim upright screen, below a deep eave."""
    face, back = 43.35, 41.4
    north_face(m, -13.5, 19.2, FOOT, 21, back, DARK)
    for x, sign in ((-13.5, 1), (19.2, -1)):
        q = [(x, back, FOOT), (x, 43, FOOT), (x, 43, 21), (x, back, 21)]
        m.quad(*(q[::-1] if sign > 0 else q), SHADE)
    for z in OFARRELL:
        slab(m, -13.4, 19.2, 42.7, 43.05, z-1.15, z, CONCRETE, top=PALE, bottom=True)
        m.quad((19.2, 42.7, z-.9), (-13.4, 42.7, z-.9), (-13.4, back, z-.9), (19.2, back, z-.9), FLOOR)
    m.quad((19.2, back, 2.1), (19.2, 43.3, 2.1), (-13.4, 43.3, 2.1), (-13.4, back, 2.1), "4b4b49")
    pitch = 32.7/9
    for i in range(10):
        x = -13.4+i*pitch
        x = min(18.95, max(-13.15, x))
        slab(m, x-.2, x+.2, 43.05, face+.12, FOOT, 21, PALE, top=False)
    for i in range(9):
        a, b = -13.4+i*pitch, -13.4+(i+1)*pitch
        mid = (a+b)/2
        if m.detail:
            for k in range(1, 5):
                x = a+(b-a)*k/5
                north_face(m, x-.05, x+.05, 6.2, 21, 43.3, metal("d3d0c6"))
                south_face(m, x-.05, x+.05, 6.2, 21, 43.3, metal("b5b2a9"))
        for level, z in enumerate(OFARRELL):
            if level < 4 and (i*4+level*5) % 9 in (1, 6):
                north_face(m, mid-.7, mid+.7, z+.75, z+.9, 42.68, lit(LAMP))
        # Shops flank the central vehicle entry.
        if i in (4, 5):
            north_face(m, a+.2, b-.2, 4.9, 5.9, 42.95, SHADE)
            continue
        north_face(m, a+.2, b-.2, 2.2, 5.0, 42.9, window("857b6d") if i in (1, 7) else glass("4b5a60"))
        north_face(m, a+.2, b-.2, 5.0, 5.95, 42.9, glass("3d484d"))
        north_face(m, a+.2, b-.2, FOOT, 2.2, 42.9, SHADE)
        if m.detail:
            slab(m, mid-.05, mid+.05, 42.9, 43, 2.2, 5.0, metal("9a9d9a"), top=False)
            slab(m, a+.2, b-.2, 42.9, 43, 4.93, 5.07, metal("bfc0ba"))
    slab(m, -13.4, 19.2, 42.6, 44.7, 5.9, 6.2, PALE, bottom=True)
    # Eave, its upstand and the set-back wall of the top storey.
    slab(m, -13.4, 19.2, 40.8, 44.65, 20.95, 21.3, PALE, top="b3ada1", bottom=True)
    slab(m, -13.4, 19.2, 43.05, 43.4, 21.3, 22.6, PALE)
    north_face(m, -13.5, 19.2, 21.3, NORTH, 40.8, CONCRETE)
    if m.detail:
        for i in range(9):
            x = -13.4+(i+.5)*pitch
            north_face(m, x-1.45, x+1.45, 22.2, 23.7, 40.84, "55595a")


def markings(m):
    """Pale stall lines, following the rows visible from above."""
    n, s = NORTH+.05, SOUTH+.05

    def across(v, u0, u1, z):
        m.quad((u0, v-.08, z), (u1, v-.08, z), (u1, v+.08, z), (u0, v+.08, z), LINE)

    def along(u, v0, v1, z):
        m.quad((u-.08, v0, z), (u+.08, v0, z), (u+.08, v1, z), (u-.08, v1, z), LINE)
    for i in range(18):
        across(-4.5+i*2.6, 13.8, 18.6, n)
    for v in (20.5, 23.1, 25.7, 28.3, 30.9, 36.2, 38.8):
        across(v, -13, -8.4, n)
    for i in range(6):
        along(-11.8+i*2.6, -12.2, -7.6, n)
    for i in range(15):
        along(-18.6+i*2.6, -40.5, -35.8, s)
    for i in range(5):
        along(6.6+i*2.6, -21.6, -17.2, s)
    for i in range(3):
        along(-11.2+i*2.6, -22.4, -18.1, s)


def lamps(m):
    for u, v, z, top in ((5, 20.2, NORTH, 33.5), (5.24, -17.6, 22, 32.1), (-12.7, -17.6, 23, 33.7)):
        if m.detail:
            m.column(u, v, z, .11, top-z, metal("a8aaa5"), 6)
            for s in (-1, 1):
                m.box(u+s*.55, v, top, .8, .4, .16, metal("a8aaa5"))
        m.light(u, v, top-.05, 9, "ffd19a", True)


def build(m):
    shell(m)
    decks(m)
    penthouses(m)
    light_well(m)
    ellis_front(m)
    ofarrell_front(m)
    lamps(m)
    if m.detail:
        markings(m)
