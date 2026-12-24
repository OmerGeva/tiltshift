"""W. E. B. Du Bois Library, University of Massachusetts Amherst.

A 90 m brick tower with seven window slots between folded piers on every
face, notched corners and a recessed plant well, standing on the plaza deck
that roofs the library's lower level.
"""
from math import tau
from zlib import crc32
from art import brick, circle, glass, lit, metal, pavers, rectangle, window
from details import lamp, shrub

PLACE = dict(name="W. E. B. Du Bois Library", at=[-72.52823755, 42.38983817],
             angle=17.1, group="building", order=1,
             view=[5, -9, 41, 17.75, 60, -60], anchor=[0, 0, 99], detail=70,
             replace=[])

GRADE = 71.02          # map terrain at the origin, survey elevation in metres
PLAZA = 71.88-GRADE
BAY = 3.71             # seven bays, folded brick crests at 1.855 + 3.71 k
CREST, FLAT = 17.1, 15.93
EDGE = 3.5*BAY
STOREYS = 23


def up(z):
    return z-GRADE


def turn(k, s, d):
    """Position s along face k, d metres out from the centre. South, E, N, W."""
    return [(s, -d), (d, s), (-s, d), (-d, -s)][k]


def occupied(face, bay, floor):
    """Stack floors come in threes. Most rooms stay dark."""
    n = crc32(b"%d/%d/%d" % (face, bay, floor)) % 100
    busy = (floor+face) % 3 != 2
    return busy and n < (46 if face == 1 else 34)


def build(m):
    red = brick("b26a50")
    cream = "d8ccb2"
    concrete = "c9bda4"
    dark = glass("39444b")
    tower(m, red, cream, dark)
    roof(m, red, cream)
    pavilion(m, red, concrete, dark)
    podium(m, red, concrete, dark)


def tower(m, red, cream, dark):
    folded, plain = [], []
    for k in range(4):
        folded += [turn(k, -13.9, 13.9), turn(k, -13.9, 16.15), turn(k, -EDGE, CREST)]
        plain += folded[-3:]
        for i in range(7):
            c = (i-3)*BAY
            folded += [turn(k, c-.93, FLAT), turn(k, c+.93, FLAT), turn(k, c+BAY/2, CREST)]
        folded.append(turn(k, 13.9, 16.15))
        plain += [turn(k, EDGE, CREST), folded[-1]]
    m.prism(folded, PLAZA-.1, up(159.5), red, cap=False)
    m.prism(plain, up(159.5), up(162.4), red, cap=False)

    first, last = up(76.6), up(153.95)
    step = (last-first)/STOREYS
    for k in range(4):
        # The attic glass runs up behind the brick band's sloping underside.
        a, b, c, d = turn(k, -EDGE, FLAT-.05), turn(k, EDGE, FLAT-.05), turn(k, EDGE, CREST), turn(k, -EDGE, CREST)
        m.quad((*a, up(158.3)), (*b, up(158.3)), (*c, up(159.5)), (*d, up(159.5)), brick("96543f"))
        w = m.wall(turn(k, -EDGE, FLAT), turn(k, EDGE, FLAT))
        for i in range(7):
            s = (i+.5)*BAY
            if not (k == 0 and 2 <= i <= 4):
                w.panel(s, PLAZA, 1.8, 4.0, dark, .05)
                w.panel(s, up(75.9), 1.86, .5, cream, .07)
            w.panel(s, up(154), 1.86, .85, cream, .07)
            w.panel(s, up(154.85), 1.86, 3.6, glass("6f8280"), .05)
            if m.detail:
                for j in (1, 2):
                    w.panel(s, up(154.85)+j*1.2, 1.86, .1, "4c5958", .09)
                for f in range(STOREYS):
                    z = first+f*step
                    w.panel(s, z, 1.14, step*.34, glass("353d42"), .05)
                    w.panel(s, z+step*.34, 1.14, step*.66,
                            window("5f7680") if occupied(k, i, f) else
                            glass("8a9a9c" if (i*5+f*3+k) % 11 == 0 else "566a74"), .05)
            else:
                start = first
                for f in range(STOREYS):
                    if occupied(k, i, f):
                        z = first+(f+.34)*step
                        w.panel(s, start, 1.14, z-start, glass("4b5c65"), .05)
                        w.panel(s, z, 1.14, step*.66, window("5f7680"), .05)
                        start = first+(f+1)*step
                if last-start > .1:
                    w.panel(s, start, 1.14, last-start, glass("4b5c65"), .05)
        if m.detail:
            # Pale movement joints in the brick at every third floor.
            for f in range(3, STOREYS, 3):
                z = first+f*step
                for i in range(7):
                    for side in (-1, 1):
                        c = (i-3)*BAY
                        p, q = turn(k, c+side*.93, FLAT), turn(k, c+side*BAY/2, CREST)
                        if side < 0:
                            p, q = q, p
                        j = m.wall(p, q)
                        j.panel(j.length/2, z, j.length, .09, "bd7c62", .03)


def roof(m, red, cream):
    plan = []
    for k in range(4):
        plan += [turn(k, *p) for p in ((-13.9, 13.9), (-13.9, 16.15), (-EDGE, CREST), (EDGE, CREST), (13.9, 16.15))]
    south = [(-16.55, 4.1), (-16.55, -12.7), (-15.9, -13.35), (-13.35, -13.35), (-13.35, -15.9),
             (-12.7, -16.55), (12.7, -16.55), (13.35, -15.9), (13.35, -13.35), (15.9, -13.35),
             (16.55, -12.7), (16.55, 4.1)]
    # The well parapet is thick enough to cover the backs of the folded piers.
    well = [(15.8, 4.7), (15.8, 12.7), (13.3, 12.7), (13.3, 15.8), (-13.3, 15.8), (-13.3, 12.7),
            (-15.8, 12.7), (-15.8, 4.7)]
    top = up(162.4)
    m.cap(plan, top, cream, [south, well])
    for ring, z, paint in ((south, up(162.15), "b9a680"), (well, up(158.7), "8d877c")):
        back = ring[::-1]
        m.sides(back, z, back, top, red)
        m.cap(ring, z, paint)
    # Two cooling units in the north well, their fans above the parapet.
    base = up(158.7)
    for x in (-6.8, 6.65):
        m.box(x, 7.15, base, 7, 4.5, up(165.1)-base, metal("c3c6c2"), bottom=False)
        for dx in (-1.72, 1.72):
            m.column(x+dx, 7.15, up(165.1), 1.42, 1, metal("dadcd6"), 14 if m.detail else 8, cap="3f484b")
        if m.detail:
            for z in (159.4, 161.1, 162.8):
                for w in m.walls(rectangle(x, 7.15, 7, 4.5)):
                    w.panel(w.length/2, up(z), w.length-.5, 1.15, "7e8787", .04)
    m.box(0, 9.95, base, 15, .9, up(160.6)-base, metal("a9aca6"), bottom=False)
    m.box(11.15, -8, up(162.15), 3.1, 4.2, .5, "d9d6cb", bottom=False)
    m.box(9.7, 2.5, up(162.15), .9, .9, 1.45, "d9d6cb", bottom=False)
    # Two masts, with the beacon on the tall one, and the east camera arm.
    for x, y, tip, r in ((15.65, 4.35, 170.67, .13), (-10.45, 4.35, 168.8, .11)):
        m.beam((x, y, up(162.2)), (x, y, up(tip)-.3), r, metal("b9bfc0"), 6, .06)
        m.column(x, y, up(tip)-.42, .17, .42, lit("ff4a36") if x > 0 else metal("b9bfc0"), 6)
    m.beam((15.65, 4.35, up(167.4)), (13.5, 4.2, up(167.6)), .07, metal("b9bfc0"), 4)
    m.beam((16.8, 10.35, up(162.5)), (20.7, 10.35, up(162.6)), .11, "555c5e", 5)
    m.box(20.5, 10.35, up(162.4), .4, .35, .35, "394144")


def pavilion(m, red, concrete, dark):
    """Canopied entry on the south side, a faceted concrete slab on brick piers."""
    top = up(75.86)
    slab = [(-6.65, -15.9), (-6.65, -27.4), (-5.4, -28.7), (5.4, -28.7), (6.65, -27.4), (6.65, -15.9)]
    m.prism(slab, top-.95, top, concrete, cap="b4aa97", bottom=True)
    room = [(-5.7, -15.9), (-5.7, -26.2), (5.7, -26.2), (5.7, -15.9)]
    m.prism(room, PLAZA, top-.95, dark, cap=False)
    front = m.wall((-5.7, -26.2), (5.7, -26.2))
    for s in (1.9, 5.7, 9.5):
        front.panel(s, PLAZA+.1, 2.3, 2.6, window("6d6f69"), .05)
        if m.detail:
            front.panel(s, PLAZA+.1, .08, 2.6, "2d3336", .08)
            front.panel(s, PLAZA+2.2, 2.3, .08, "2d3336", .08)
    for x in (-5.6, -1.9, 1.9, 5.6):
        m.box(x, -27.55, PLAZA, .95, .95, top-.95-PLAZA, red, bottom=False, top=False)
    for x in (-6.1, 6.1):
        for y in (-23.8, -20.2):
            m.box(x, y, PLAZA, .8, .95, top-.95-PLAZA, red, bottom=False, top=False)
    if m.detail:
        for a, b in zip(slab, slab[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, top-.15, w.length, .15, "e0d5be", .06)
            w.panel(w.length/2, top-.95, w.length, .12, "ab9f89", .06)
    m.light(0, -27.2, top-1.1, 9, "ffcf95")


def podium(m, red, concrete, dark):
    """The deck over the lower level, its courtyard and the pond-side wall."""
    west, east, southern, north = -23.5, 34.9, -70.5, 24.5
    deck = [(west, southern), (east, southern), (east, north), (west, north)]
    hole = [(-16.7, -60.5), (16.7, -60.5), (16.7, -27.7), (-16.7, -27.7)]
    void = [(-14.5, -58.4), (14.3, -58.4), (14.3, -29.7), (-14.5, -29.7)]
    floor, ledge = .30, up(71.65)
    m.prism(deck, -4, PLAZA, concrete, cap=False)
    m.cap(deck, PLAZA, pavers("bd9078" if m.detail else "bf967e"), [hole])
    # Planted ledge and curb around the opening.
    m.cap(hole, ledge, "5f7f4c", [void])
    m.sides(void[::-1], floor, void[::-1], ledge, concrete)
    m.cap(void, floor, "b3aa9a")
    for x, y, w, d in ((0, -60.2, 33.4, .6), (-16.4, -44.1, .6, 31.6), (16.4, -44.1, .6, 31.6),
                       (-11.7, -28, 10, .6), (11.7, -28, 10, .6)):
        m.box(x, y, ledge, w, d, up(72.4)-ledge, concrete, bottom=False, top="dbd0b9")
    for x, y, w, d in ((-6.2, -37.4, 5.4, 6.4), (6.2, -37.4, 5.4, 6.4), (-6.2, -50, 5.4, 6.4), (6.2, -50, 5.4, 6.4)):
        m.box(x, y, floor, w, d, .38, "c4b9a2", bottom=False, top="6d8d54")
    if m.detail:
        for i, (x, y, r) in enumerate(((-7.2, -36.2, .95), (-5, -38.6, .7), (6.8, -36.6, 1.0), (5.2, -39.2, .7),
                                       (-7.4, -48.4, .9), (-5, -51.6, 1.0), (7.3, -48.6, .95), (4.9, -51.4, .8))):
            shrub(m, x, y, floor+.35, r, ("5c874d", "77975a", "85604f")[i % 3], 7)
        # Buff bands between the terracotta paving fields, broken at the hole.
        band = pavers("dccdb0")
        xs = [west+5.84*i for i in range(1, 10)]
        ys = [southern+5.94*i for i in range(1, 16)]
        z = PLAZA+.035
        def strip(x0, y0, x1, y1):
            m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), band)
        for x in xs:
            for y0, y1 in (((southern, -60.5), (-27.7, north)) if abs(x) < 17.2 else ((southern, north),)):
                strip(x-.3, y0, x+.3, y1)
        for y in ys:
            for x0, x1 in (((west, -16.7), (16.7, east)) if -61 < y < -27 else ((west, east),)):
                strip(x0, y-.3, x1, y+.3)
        # Black guard rails at the courtyard and along the pond side.
        rail = "30383b"
        def guard(a, b, base, height, posts):
            m.beam((*a, base+height), (*b, base+height), .05, rail, 4)
            m.beam((*a, base+height*.5), (*b, base+height*.5), .03, rail, 4)
            for i in range(posts+1):
                p = [q+(r-q)*i/posts for q, r in zip(a, b)]
                m.beam((*p, base), (*p, base+height), .04, rail, 4)
        for a, b in zip(void, void[1:]+void[:1]):
            guard(a, b, ledge, 1.05, 9)
        guard((34.6, southern), (34.6, north), PLAZA, 1.05, 26)
    # Concrete fascia, planter ledge and brick bays of the lower level.
    m.box(35.65, -23, up(70.6)-.7, 1.5, 95, .7, concrete, top="66854f")
    wall = m.wall((34.95, southern), (34.95, north))
    wall.panel(wall.length/2, -4, wall.length, 4+up(69.9), red, .04)
    for i in range(19):
        lights = i in (2, 3, 7, 11, 12, 16)
        wall.panel(2.5+i*5, -2.8, 3.4, up(69.9)+2.7, window("56666b") if lights else dark, .09)
    # Surveyed planter positions across the plaza.
    spots = [(-21.6, y) for y in (15, 7.5, -7.5, -15, -37.5, -50, -57.5)]
    spots += [(22.2, y) for y in (15, 7.5, -7.5, -15)]
    spots += [(28, y) for y in (-37, -50.5, -57.5)]
    spots += [(-8, 22.5), (8, 22.5), (-12.6, -22.5), (12.6, -22.5)]
    for i, (x, y) in enumerate(spots):
        ring = circle(x, y, 1.35, 8, tau/16)
        m.prism(ring, PLAZA, PLAZA+.8, concrete, cap="66854f")
        if m.detail:
            shrub(m, x, y, PLAZA+.75, .8, "5b8449" if i % 3 else "82584c", 7)
    for x, y in ((-19, 21), (31, 21), (31, -11), (31, -43), (31, -67), (-20, -29), (-20, -67)):
        if m.detail:
            lamp(m, x, y, PLAZA, 4)
        else:
            m.light(x, y, PLAZA+3.8, 8.2, "ffba63", True)
