"""Shoal Creek Walk · Austin, Texas. Original geometry from public survey records.

Local +X runs along West Sixth Street, +Y toward it. Bowie Street is on -X.
"""
from art import clear_glass, glass, metal, mirror, pavers, turf, warm, window

PLACE = dict(name="Shoal Creek Walk", at=[-97.7524036, 30.2705383], angle=-24.0,
             group="building", order=99, view=[-1, 0, 30, 17.95, 56, 152],
             detail=67, replace=[[0, 0, 3, 3]], anchor=[-1, 0, 65])

SOFFIT, DECK, ROOF = 6.6, 18.9, 63.2      # overhang, parking roof, roof membrane
STONE_TOP, TOP = 63.9, 64.5               # parapets of the two volumes
W, S, N, STREET = -20.3, -31.4, 25.0, 28.9
JOIN, E = 2.8, 18.5                       # stone volume | glass volume
RISE = (ROOF-DECK)/11
LEVEL = (DECK-SOFFIT)/3

STONE = "d5c5ae"
SHADE = "8f8273"
WHITE = "e6e3da"
CONCRETE = "b5b1a7"
SCREEN = metal("8c8a82")
LOUVER = metal("6a6963")
JOINT = metal("aaa89f")
FRAME = metal("bccbd0")
PANE = glass("3f6474")
ROOM = window("5b7377")
SKY_ROOM = window("9cc0d2")
COPING = "b9c4c7"


def occupied(floor, bay, side):
    """Same rooms at both scales. Small groups on a few floors, mostly dark."""
    return (floor*7+(bay//2)*5+side*3+floor*(bay//2)) % 13 < 2


def ridge(k, j, side):
    """Depth of the folded precast at a pier and a floor line."""
    return .08+.5*((k*2+j*3+side) % 5)/4


def precast(m, wall, z, rise, floors, bays, side, *, parking=False, ribbon=0):
    """A stone grid with leaning jambs, over offices or over louvres."""
    step = wall.length/bays
    for j in range(floors):
        low = z+j*rise
        sill, head = low+.62, low+rise-.5
        if ribbon and not j:
            a, b = (0, ribbon*step) if side == 0 else (wall.length-ribbon*step, wall.length)
            wall.panel((a+b)/2, sill-.2, b-a, head-sill+.3, PANE, .05)
            if m.detail:
                for i in range(1, ribbon*3):
                    wall.panel(a+(b-a)*i/(ribbon*3), sill-.2, .1, head-sill+.3, FRAME, .09)
        for k in range(bays):
            if ribbon and not j and (k < ribbon if side == 0 else k >= bays-ribbon):
                continue
            c, half = (k+.5)*step, step*.325
            lean = ((k*3+j*5+side) % 5-2)*.24
            left, right = c-half, c+half
            room = not parking and occupied(j, k, side)
            tint = LOUVER if parking else ROOM if room else PANE
            m.quad(wall.pt(left, sill, .05), wall.pt(right, sill, .05),
                   wall.pt(right+min(lean, 0), head, .05),
                   wall.pt(left+max(lean, 0), head, .05), tint)
            if not m.detail:
                continue
            # The deep reveal shows as a dark wedge beside a leaning jamb.
            if lean > .1:
                m.tri(wall.pt(left, sill, .08), wall.pt(left+lean, head, .08),
                      wall.pt(left, head, .08), SHADE)
            elif lean < -.1:
                m.tri(wall.pt(right, sill, .08), wall.pt(right, head, .08),
                      wall.pt(right+lean, head, .08), SHADE)
            wall.panel(c, sill, .09, head-sill, JOINT if parking else FRAME, .1)
            if not parking:
                wall.panel(c, head-.72, 2*half-.32, .09, FRAME, .1)
        if m.detail:
            for k in range(1, bays):
                if ribbon and not j and (k < ribbon if side == 0 else k > bays-ribbon):
                    continue
                s, r = k*step, step*.14
                a, b = ridge(k, j, side), ridge(k, j+1, side)
                foot, top = wall.pt(s, low, a), wall.pt(s, low+rise, b)
                m.quad(wall.pt(s-r, low, .02), foot, top, wall.pt(s-r, low+rise, .02), STONE)
                m.quad(foot, wall.pt(s+r, low, .02), wall.pt(s+r, low+rise, .02), top, STONE)


def curtainwall(m, wall, side):
    """Tall vision glass between paired floor lines and narrow mullions."""
    n = max(1, round(wall.length/1.52))
    step = wall.length/n
    for j in range(11):
        low = DECK+j*RISE
        k = 0
        while k < n:
            if occupied(j, k//2, side+4):
                size = min(2, n-k)
                wall.panel((k+size/2)*step, low+.68, size*step-.12, RISE-1.0, SKY_ROOM, .04)
                k += size
            else:
                k += 1
        wall.panel(wall.length/2, low+.46, wall.length, .14 if m.detail else .24, FRAME, .1)
        if m.detail:
            wall.panel(wall.length/2, low+RISE-.3, wall.length, .1, FRAME, .1)
    if m.detail:
        for i in range(1, n):
            wall.panel(i*step, DECK, .08, TOP-DECK-.25, FRAME, .07)
    wall.panel(wall.length/2, TOP-.25, wall.length, .25, FRAME, .11)


def screens(m, wall):
    """Woven parking screens below the glass offices."""
    n = max(1, round(wall.length/3.04))
    for j in range(1, 3):
        wall.panel(wall.length/2, SOFFIT+j*LEVEL, wall.length, .12, JOINT, .06)
    if m.detail:
        for i in range(1, n):
            wall.panel(i*wall.length/n, SOFFIT+.7, .08, DECK-SOFFIT-.9, JOINT, .06)


def railing(m, points, z):
    if not m.detail:
        return
    m.rail([(*p, z+1.08) for p in points], .045, FRAME, 3)
    for a, b in zip(points, points[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z+.1, w.length, .9, clear_glass("b9ced2"), 0)
        n = max(1, round(w.length/2.6))
        for i in range(n+1):
            m.beam(w.pt(w.length*i/n, z), w.pt(w.length*i/n, z+1.08), .04, FRAME, 3)


def base(m):
    """Raised storefronts recessed below the parking tiers."""
    ring = [(-17, S+.4), (6.1, S+.4), (17.4, -19.4), (17.4, 22.2), (-15.4, 22.2), (-17, 20.6)]
    m.prism(ring, -5, SOFFIT, CONCRETE, cap=False)
    walls = m.walls(ring)
    for face, bays, lit in ((walls[3], 7, (3, 4)), (walls[5], 11, (1, 5))):
        step = face.length/bays
        for i in range(bays):
            tint = warm("a8987f") if i in lit else glass("48636b")
            face.panel((i+.5)*step, .42, step-.42, 4.9, tint, .06)
            if m.detail:
                face.panel((i+.5)*step, .42, .09, 4.9, FRAME, .1)
                face.panel((i+.5)*step, 3.55, step-.42, .1, FRAME, .1)
    # The entrance terrace is above Sixth Street, with steps to the pavement.
    m.box(-.9, 26.2, -3, 37.2, 8, 3.3, CONCRETE, top=pavers("c9c1b2"), bottom=False)
    front = m.wall((12, 30.2), (0, 30.2))
    count = 7 if m.detail else 2
    for i in range(count):
        front.box(6, -3, 10, 2.6/count, 3.3-1.35*(i+1)/count, WHITE, 2.6*(i+.5)/count)
    for x in (-19.4, -10.2, -1, 8.2, 17.2):
        m.box(x, 27.8, .3, 1.1, 1.1, SOFFIT-.3, CONCRETE, top=False, bottom=False)
    for i in range(7):
        m.box(-19.4, 20-8.06*i, -2, 1.1, 1.1, SOFFIT+2, CONCRETE, top=False, bottom=False)
    for i in range(6):
        m.tree(-23.1, 17-8.06*i, -.1, 6.4+(i*5) % 3*.6, "oak")
    m.box(-11.5, 30.9, -2, 13, 1.4, 2.45, CONCRETE, top=turf("6f8f55"), bottom=False)
    if m.detail:
        railing(m, [(17.6, 30.1), (12.2, 30.1)], .3)
        railing(m, [(-.2, 30.1), (-19.4, 30.1), (-19.4, 22.4)], .3)
        for x in (-14, -5.5, 3.5, 12.5):
            m.light(x, 25.4, SOFFIT-.3, 5, "ffc98a", True)


def pavilion(m):
    """The low restaurant wing along the driveway."""
    m.box(21.6, 9.6, -4, 7.6, 28.8, 10.8, WHITE, top="d6d4cc", bottom=False)
    face = m.wall((25.4, 24), (17.8, 24))
    face.panel(3.8, .5, 6.3, 4.7, window("7d7464"), .06)
    side = m.wall((25.4, -4.8), (25.4, 24))
    for i in range(5):
        side.panel(8.5+4.2*i, .5, 3.7, 4.7, window("7d7464") if i in (1, 4) else PANE, .06)
        if m.detail:
            side.panel(8.5+4.2*i, .5, .1, 4.7, SHADE, .1)
    # A white portal carries the roof over the outdoor tables.
    m.box(21.6, 27, 5.7, 7.6, 6, 1.1, WHITE)
    m.box(24.9, 29.5, -2, .9, .9, 7.7, WHITE, top=False, bottom=False)
    m.box(21.6, 27, -3, 7.6, 6.2, 3.3, CONCRETE, top=pavers("c9c1b2"), bottom=False)
    if m.detail:
        railing(m, [(25.2, 24.2), (25.2, 30), (18, 30)], .3)
        for y in (3, 12):
            m.box(21.4, y, 6.8, 2.6, 3.6, 1.1, "a9aaa5")


def roof(m):
    """White membrane, low parapets and the sunken equipment court."""
    outline = [(W, S), (2.5, S), (E, -13.5), (E, STREET), (JOIN, STREET), (JOIN, N), (W, N)]
    well = [(5, -12), (11.6, -12), (11.6, 13), (5, 13)]
    m.cap(outline, ROOF, "dedcd4", [well])
    floor = ROOF-3
    m.sides(well[::-1], floor, well[::-1], ROOF, "a9a9a3")
    m.cap(well, floor, "b9b8b1")
    for i, w in enumerate(m.walls(outline)):
        stone = i in (0, 5, 6)
        w.box(w.length/2, ROOF, w.length, .4, (STONE_TOP if stone else TOP)-ROOF,
              STONE if stone else COPING, -.2)
    # Curb around the court, then the plant kept below the parapet.
    for w in m.walls(well):
        w.box(w.length/2, ROOF, w.length+.4, .3, .45, "bdbdb6", .15)
    for y, d in ((-8, 5.4), (-1, 5.4), (7.4, 7)):
        m.box(8.3, y, floor, 4.6, d, 2.7, "c5c8c5", bottom=False)
        if m.detail:
            for s in (-1, 1):
                m.column(8.3, y+s*d/4, floor+2.7, 1.05, .25, "4f5a5e", 10)
    if m.detail:
        for x, y in ((-12, 14), (-12, -4), (-7, -21), (14.8, 19)):
            m.box(x, y, ROOF, 1.4, 1.4, .6, "bfc0ba", bottom=False)


def build(m):
    base(m)
    pavilion(m)
    # Parking tiers, continuous under both office volumes.
    low = [(W, S), (6.3, S), (17.8, -19.6), (17.8, STREET), (W, STREET)]
    m.prism(low, SOFFIT, DECK, STONE, cap=pavers("cdc6b8"), bottom=True)
    south, slant, east, north, west = m.walls(low)
    for wall in (slant, east):
        wall.panel(wall.length/2, SOFFIT, wall.length, DECK-SOFFIT, SCREEN, .03)
        screens(m, wall)
    dark = m.wall((17.8, STREET), (JOIN, STREET))
    dark.panel(dark.length/2, SOFFIT, dark.length, DECK-SOFFIT, SCREEN, .03)
    screens(m, dark)
    for wall in (dark, east):
        wall.panel(wall.length/2, SOFFIT, wall.length, .5, WHITE, .12)
    precast(m, m.wall((JOIN, STREET), (W, STREET)), SOFFIT, LEVEL, 3, 8, 1, parking=True)
    precast(m, west, SOFFIT, LEVEL, 3, 15, 0, parking=True)
    precast(m, m.wall((W, S), (JOIN, S)), SOFFIT, LEVEL, 3, 7, 2, parking=True)

    stone = [(W, S), (2.5, S), (JOIN, S+.34), (JOIN, N), (W, N)]
    m.sides(stone, DECK, stone, ROOF, STONE)
    precast(m, m.wall((W, N), (W, S)), DECK, RISE, 11, 14, 0, ribbon=3)
    precast(m, m.wall((JOIN, N), (W, N)), DECK, RISE, 11, 8, 1, ribbon=3)
    precast(m, m.wall((W, S), (2.5, S)), DECK, RISE, 11, 6, 2)

    tower = [(2.5, S), (E, -13.5), (E, STREET), (JOIN, STREET), (JOIN, N)]
    skin = mirror("52798a")
    for i, (a, b) in enumerate(zip(tower, tower[1:])):
        wall = m.wall(a, b)
        m.quad(wall.pt(0, DECK), wall.pt(wall.length, DECK),
               wall.pt(wall.length, TOP), wall.pt(0, TOP), skin)
        curtainwall(m, wall, i)
    # Underside where the offices oversail the parking screen.
    m.quad((17.8, -14.3, DECK), (17.8, STREET, DECK), (E, STREET, DECK), (E, -13.5, DECK), WHITE)
    railing(m, [(JOIN-.1, STREET-.25), (W+.25, STREET-.25), (W+.25, N+.1)], DECK)
    railing(m, [(6.2, S+.3), (17.5, -19.4), (17.5, -14.6)], DECK)
    roof(m)
