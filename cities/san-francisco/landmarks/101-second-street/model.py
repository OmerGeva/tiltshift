"""101 Second Street. Local metres, +Y toward Mission, -X toward Second.

A limestone core between two glass office bars, a mid-rise wing and a glass
corner pavilion. See source.json for measurements and estimates.
"""
from art import clear_glass, edges, glass, lit_stone, metal, pavers, rectangle, warm, washed, window

PLACE = dict(
    name="101 Second Street", at=[-122.3991532, 37.7880842], angle=44.867,
    group="building", order=92, detail=70, view=[-6, 0, 50, 17.8, 57, 78],
    replace=[[[-33.8, -7.4], [-11.7, -6.6], [-10.2, -25.7], [-7.9, -26.4], [27.2, -26.4],
              [27.0, 21.6], [-22.8, 21.8], [-22.8, 23.0], [-33.8, 23.0]]])

STONE, STONE_CAP = "d9cab0", "cbbfa8"
WHITE = metal("dfe2dc")
GLASS, DEEP = glass("4c7680"), glass("2c4651")
SPANDREL, BAND = metal("8dacac"), "cdb7a3"
ROOF, MEMBRANE = "c9c7be", "a7a395"
LIT = window("6f8580")
MID = -2.3                 # lengthwise centre of the curved tower
SLAB, FLOOR = 1.2, 4.0     # slab returns repeat every four metres

# Uneven stations leave a narrow notch at the middle of each long face.
STATIONS = [-22.9, -18.2, -13.6, -9.0, -4.3, -1.5, 1.5, 4.3, 9.0, 13.6, 18.2, 22.7]


def core_west(y):
    return .2 + .0048*(y-MID)**2


def core_east(y):
    return 18.7 - .0045*(y-MID)**2


def bar_east(y):
    return 22.8 - .0045*(y-MID)**2


def occupied(face, floor, bay):
    """The same sparse set of rooms at every distance."""
    return (face*37 + floor*53 + bay*29 + floor*bay*7 + bay*bay*11) % 23 < 3


def office(m, wall, face, low, high, first=0, notch=False):
    """One glazed plane with slab bands, thin mullions and scattered rooms."""
    n = max(1, round(wall.length/1.55))
    step = wall.length/n
    middle = wall.length/2
    m.quad(wall.pt(0, low), wall.pt(wall.length, low), wall.pt(wall.length, high),
           wall.pt(0, high), DEEP if notch else GLASS)
    for k in range(25):
        z = SLAB + k*FLOOR
        if z < low + .3 or z + .5 > high:
            continue
        if notch:
            if k % 2 == 0:
                wall.box(middle, z-.2, wall.length, .8, .38, WHITE, .4)
            continue
        wall.panel(middle, z-.65, wall.length, 1.3, SPANDREL, .05)
        if k % 2 == 0:
            wall.panel(middle, z-.3, wall.length, .55, BAND, .1)
        elif m.detail:
            wall.panel(middle, z-.06, wall.length, .12, WHITE, .1)
        if z + FLOOR < high:
            for j in range(n):
                if occupied(face, k, first+j):
                    wall.panel((j+.5)*step, z+.85, step*.82, 2.15, LIT, .07)
    if m.detail:
        for j in range(n+1):
            wall.panel(min(max(j*step, .06), wall.length-.06), low, .12, high-low, WHITE, .15)


def parapet(m, ring, z, height, tint, width=.45):
    """A slim raised rim, open to the roof inside it."""
    for a, b in edges(ring):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, width, height, tint, -width/2)


def stone_front(m, wall, top, bays, face):
    """The low masonry frame around shopfronts and lobbies."""
    m.quad(wall.pt(0, -2), wall.pt(wall.length, -2), wall.pt(wall.length, top),
           wall.pt(0, top), STONE)
    step = wall.length/bays
    for i in range(bays):
        s, w = (i+.5)*step, step*.78
        wall.panel(s, .35, w, 8.5, DEEP, .05)
        wall.panel(s, 4.4, w, 1.0, SPANDREL, .1)
        if (i*5+face) % 3 == 0:
            wall.panel(s-w*.24, .8, w*.42, 3.1, warm("ffd3a0"), .1)
        if m.detail:
            for t in (-.5, -.25, 0, .25, .5):
                wall.panel(s+t*w, .35, .13, 8.5, WHITE, .14)
    if m.detail:
        wall.panel(wall.length/2, 10.15, wall.length, .09, "b3a488", .05)


def core(m):
    ys = [STATIONS[0]-4.1, *STATIONS[1:-1], 22.4]
    west = [(core_west(y), y) for y in ys]
    east = [(core_east(y), y) for y in ys]
    ring = west[:1] + east + west[:0:-1]

    # Masonry returns and end walls. The glass bars hide the long sides.
    m.sides(ring, -2, ring, 99.2, STONE)
    ends = [m.wall(west[0], east[0]), m.wall(east[-1], west[-1])]
    for face, w in enumerate(ends):
        for k in range(24):
            z = SLAB + k*FLOOR
            for j in range(4):
                lit = occupied(face+7, k, j)
                w.panel(w.length*(.15+.235*j), z+1.0, 1.35, 2.15, LIT if lit else DEEP, .06)
        if m.detail:
            for k in range(1, 25):
                w.panel(w.length/2, SLAB+k*FLOOR-.15, w.length, .09, "bfae92", .05)

    # The tall glass veil encloses recessed plant wells.
    veil = washed("9cb9b8")
    m.sides(ring, 99.2, ring, 109.8, veil)
    wells = [[(5.7, 3.8), (14.2, 3.8), (14.2, 16.8), (5.7, 16.8)],
             [(5.6, -21.6), (13.6, -21.6), (13.6, -17.2), (5.6, -17.2)]]
    m.cap(ring, 108.5, ROOF, wells)
    m.sides(ring[::-1], 108.5, ring[::-1], 109.8, WHITE)
    for hole in wells:
        m.sides(hole[::-1], 104.3, hole[::-1], 108.5, "b5b5ae")
        m.cap(hole, 104.3, "77796f")
    m.box(10, 11.4, 104.3, 7.0, 6.8, 3.4, metal("b9beb9"), bottom=False)
    m.box(9.5, -3.7, 108.5, 7.9, 5.9, 1.8, metal("c5c8c2"), bottom=False)
    m.box(12, -12.7, 108.5, 2, 2.6, 1.6, metal("aeb3ae"), bottom=False)
    for a, b in edges(ring):
        w = m.wall(a, b)
        w.panel(w.length/2, 99.2, w.length, .4, WHITE, .1)
        w.panel(w.length/2, 109.45, w.length, .35, WHITE, .1)
        if not m.detail:
            # At a distance, keep the white corner fins above the glass veil.
            w.panel(.08, 99.2, .16, 12.1, WHITE, .29)
            continue
        for i in range(1, 6):
            w.panel(w.length/2, 99.2+i*1.72, w.length, .09, WHITE, .06)
        n = max(1, round(w.length/2.1))
        for i in range(n):
            w.box(i*w.length/n, 99.2, .16, .26, 12.1, WHITE, .16)
    if m.detail:
        for x in (8, 12):
            m.column(x, 11.4, 107.7, 1.35, .35, metal("626b6b"), 12)
        for i in range(7):
            m.box(9.6, -21+i*.62, 105, 7.2, .2, .7, metal("9da39f"), bottom=False)


def tower_bars(m):
    # West bar follows Second Street, with a small step near the older neighbor.
    outline = [(-9.8, 20.2), (-9.8, -7.5), (-9.0, -7.5), (-9.0, -25.2)]
    inner = [(core_west(y)+.05, y) for y in (-25.2, -18.2, -9, 0, 9, 14.5, 20.2)]
    plan = outline + inner
    m.cap(plan, 99, MEMBRANE)
    base = 0
    for i, (a, b, low, notch) in enumerate((
            ((-9.8, 20.2), (-9.8, 5.2), 47, False), ((-9.8, 5.2), (-9.8, 2.4), 47, True),
            ((-9.8, 2.4), (-9.8, -7.5), 47, False), ((-9.0, -7.5), (-9.0, -25.2), -2, False),
            ((-9.0, -25.2), (inner[0][0], -25.2), -2, False),
            ((inner[-1][0], 20.2), (-8.5, 20.2), -2, False))):
        wall = m.wall(a, b)
        office(m, wall, i % 4, low, 100, base, notch)
        base += round(wall.length/1.55)
    m.wall((-9.8, -7.5), (-9.0, -7.5)).panel(.4, 28, .8, 72, WHITE, 0)
    # Stop at the core instead of closing the rim across the roof.
    rim = [inner[-1], *outline, inner[0]]
    for a, b in zip(rim, rim[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 99, w.length, .45, 1.0, WHITE, -.225)
    # The upper storeys on the Mission end carry a pale projecting frame.
    front = m.wall((-9.8, 20.2), (-9.8, 5.2))
    front.box(front.length/2, 99.55, front.length+.7, .9, .55, WHITE, .3)
    for s in (.25, 5, 10, 14.75):
        front.box(s, 91.2, .42, .45, 8.4, WHITE, .3)

    # The east bar bows toward the park. Its middle bay is a shadowed notch.
    ys = [-24.7, *STATIONS[1:-2], 14.6, 20.4]
    curve = [(bar_east(y), y) for y in ys]
    back = [(core_east(y)-.05, y) for y in ys]
    m.cap(curve + back[::-1], 99, MEMBRANE)
    base = 0
    for a, b in zip(curve, curve[1:]):
        wall = m.wall(a, b)
        notch = a[1] == -4.3
        office(m, wall, 5, -2, 100, base, notch)
        base += round(wall.length/1.55)
        wall.box(wall.length/2, 99, wall.length, .45, 1.0, WHITE, -.225)
    for a, b in ((back[0], curve[0]), (curve[-1], back[-1])):
        w = m.wall(a, b)
        office(m, w, 6, -2, 100)


def wing(m):
    x, a, b = -18.4, -7.5, 20.2
    m.cap([(x, a), (-9.8, a), (-9.8, b), (x, b)], 46.7, ROOF)
    m.box(-14.6, 9.5, 46.7, 4.6, 14, .25, MEMBRANE, bottom=False)
    office(m, m.wall((x, b), (x, a)), 2, 19.2, 47.5, 3)
    office(m, m.wall((-10.1, b), (x, b)), 3, -2, 47.5)
    office(m, m.wall((x, a), (-9.0, a)), 1, 19.2, 47.5)
    # Dark reveal between the wing and the tall bar.
    m.box(-9.3, 19.6, -2, 1.6, .8, 101, DEEP, bottom=False)
    for start, end in (((x, b), (x, a)), ((x, a), (-9.8, a)), ((-9.8, b), (x, b))):
        w = m.wall(start, end)
        w.box(w.length/2, 47.2, w.length+.6, .8, .5, WHITE, -.1)


def podium(m):
    # Mission Street base, then the two corner blocks and lower link east.
    m.cap([(-19.9, 20.2), (3.1, 20.2), (3.1, 22.2), (-19.9, 22.2)], 11.9, STONE_CAP)
    stone_front(m, m.wall((3.1, 22.2), (-19.9, 22.2)), 11.9, 4, 0)
    entry = m.wall((3.1, 22.2), (-19.9, 22.2))
    entry.box(14.4, 4.9, 4.6, 1.8, .28, WHITE, .9)

    for n, (y0, y1, z) in enumerate(((-26.7, -16.2, 11.4), (-16.2, 15.2, 7.3), (15.2, 21.8, 11.4))):
        x0 = 16.0
        m.cap([(x0, y0), (27.2, y0), (27.2, y1), (x0, y1)], z, STONE_CAP)
        w = m.wall((27.2, y0), (27.2, y1))
        if n == 1:
            m.quad(w.pt(0, -2), w.pt(w.length, -2), w.pt(w.length, z), w.pt(0, z), STONE)
            for i in range(6):
                s = w.length*(i+.5)/6
                w.panel(s, .4, 4.2, 5.5, DEEP, .05)
                if m.detail:
                    for d in (-1.4, 0, 1.4):
                        w.panel(s+d, .4, .12, 5.5, WHITE, .11)
        else:
            stone_front(m, w, z, 2 if n == 0 else 1, n)
            face = m.wall((x0, y0), (27.2, y0)) if n == 0 else m.wall((27.2, y1), (x0, y1))
            stone_front(m, face, z, 2, n)
    for y, sign in ((-16.2, 1), (15.2, -1)):
        w = m.wall((27.2, y), (20, y)) if sign > 0 else m.wall((20, y), (27.2, y))
        w.panel(3.6, 7.3, 7.2, 4.1, STONE, 0)

    # A seven-storey shoulder on the lane at the south end.
    m.cap([(-8, -27.3), (2.7, -27.3), (2.7, -25.2), (-8, -25.2)], 28, ROOF)
    office(m, m.wall((-8, -27.3), (2.7, -27.3)), 4, -2, 28.3)
    m.wall((-8, -25.2), (-8, -27.3)).panel(1.05, -2, 2.1, 30.3, STONE, 0)


def pavilion(m):
    """An open, five-storey glass room at Second and Mission."""
    x0, x1, y0, y1 = -33.3, -18.5, -7.8, 22.5
    m.quad((x0, y0, .16), (x1, y0, .16), (x1, y1, .16), (x0, y1, .16), pavers("aaa79e"))
    back = m.wall((x1, y1-2.3), (x1, y0))
    back.panel(back.length/2, .16, back.length, 19.1, lit_stone("d8c6a8"), .05)
    side = m.wall((x1, y0), (x0, y0))
    side.panel(side.length/2, .16, side.length, 19.1, lit_stone("d8c6a8"), .05)
    # A slender stone pier separates the room from the lobby.
    m.box(-20.0, 21.75, -1, 1.5, 1.7, 19.9, STONE, bottom=False)
    for w, bays in ((m.wall((x0, y1), (x0, y0)), 7), (m.wall((-20.8, y1), (x0, y1)), 3)):
        m.quad(w.pt(0, .1), w.pt(w.length, .1), w.pt(w.length, 19.1),
               w.pt(0, 19.1), clear_glass("a9cbd0"))
        w.box(w.length/2, -1, w.length, .5, 1.35, "9b9789")
        for i in range(bays+1):
            w.box(min(max(i*w.length/bays, .2), w.length-.2), .3, .3, .42, 18.8, WHITE)
        for z in (5.2, 10, 14.7, 17.9):
            w.box(w.length/2, z, w.length, .5, .3, WHITE, .1)
        if m.detail:
            for i in range(12):
                z = 6.2 + i*1.04
                w.panel(w.length/2, z, w.length, .1, WHITE, .08)
            w.panel(w.length/2, 2.8, w.length, .1, WHITE, .08)
    # White roof plate, raised inner field and long north-south skylight.
    m.box(-26.25, 7.6, 18.9, 15.7, 31.2, .75, WHITE)
    m.box(-29.5, 7.6, 19.65, 7.1, 29.6, .06, MEMBRANE, bottom=False)
    m.box(-24.3, 7.6, 19.65, 1.5, 27.4, .3, DEEP, bottom=False)
    parapet(m, rectangle(-26.25, 7.6, 15.7, 31.2), 19.65, .4, WHITE, .35)
    if m.detail:
        for i in range(18):
            m.box(-24.3, -5.3+i*1.52, 19.95, 1.5, .14, .12, WHITE, bottom=False)
    for y in (-1.5, 6.2, 14):
        m.tree(-28.2, y, .16, 8.5)
    m.light(-26, 7, 6, 13, "ffdcae")


def build(m):
    core(m)
    tower_bars(m)
    wing(m)
    podium(m)
    pavilion(m)
