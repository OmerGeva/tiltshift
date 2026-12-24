"""Waterloo Tower · 2400 Seton Avenue, Austin, Texas.

Local +X runs east along West 24th Street, +Y north along Seton Avenue.
The podium outline is surveyed. The tower above it is an original reading of
interlocking taupe, white and charcoal blocks around a rooftop pool.
"""
from zlib import crc32
from art import brick, clear_glass, glass, metal, water, window
from architecture import mechanical

PLACE = {'name': 'Waterloo Tower',
 'at': [-97.7440977, 30.2882458],
 'angle': -4.45,
 'group': 'building',
 'view': [0, 0, 47, 18.3, 56, -40],
 'detail': 52,
 'replace': [[0, 0, 5, 5]],
 'anchor': [0, 2, 97.6]}

BASE = 17.4      # top of the brick podium
DECK = 90.0      # pool terrace, the floor of level 30
FLOORS = 24      # levels 6 to 29
RISE = (DECK-BASE)/FLOORS
ROOF = 96.4
PANE = glass("4c84a8")
ROOMS = [window("6f8c98"), window("64869a"), window("7d9298")]


def occupied(seed, i, j):
    """A fixed scatter of rooms, shared by both levels of detail."""
    return crc32(f"{seed}/{i}/{j}".encode()) % 100 < 15


def grid(m, a, b, frame, panel, bays, seed, *, z=BASE, floors=FLOORS, rise=RISE,
         crown=0, band=.72, glazed=.47, flip=False, pier=.30):
    """Window and solid panel share a bay. Floor bands cross both."""
    w = m.wall(a, b)
    step = w.length/bays
    top = z+floors*rise
    height = floors*rise+crown
    pane = (step-pier)*glazed
    solid = step-pier-pane
    for i in range(bays):
        left = i*step+pier/2
        s = left+(solid+pane/2 if not flip else pane/2)
        q = left+(solid/2 if not flip else pane+solid/2)
        w.panel(s, z, pane, height, PANE, .05)
        w.panel(q, z, solid, height, panel, .08)
        for j in range(floors):
            if occupied(seed, i, j):
                w.panel(s, z+j*rise+band/2, pane, rise-band, ROOMS[(i+j) % 3], .09)
    for j in range(floors+1):
        w.panel(w.length/2, z+j*rise-(band/2 if j else 0), w.length,
                band if j else band/2, frame, .14)
    if crown:
        w.panel(w.length/2, top+crown-.95, w.length, .95, frame, .14)
    if m.detail:
        for i in range(bays+1):
            s = min(max(i*step, pier/2), w.length-pier/2)
            w.panel(s, z, pier, height, frame, .145)


def sheet(m, a, b, frame, seed, mullions, *, z=BASE, top=DECK, floors=FLOORS):
    """Full-width glazing at the southwest corner, with slim dark spandrels."""
    w = m.wall(a, b)
    rise = (top-z)/floors
    step = w.length/mullions
    w.panel(w.length/2, z, w.length, top-z, glass("3f86ad"), .05)
    for j in range(floors):
        for i in range(mullions):
            if occupied(seed, i//2, j):
                w.panel((i+.5)*step, z+j*rise+.4, step-.1, rise-.65, ROOMS[(i//2+j) % 3], .08)
        w.panel(w.length/2, z+j*rise, w.length, .36, frame, .12)
    if m.detail:
        for i in range(mullions+1):
            w.panel(min(max(i*step, .06), w.length-.06), z, .12, top-z, frame, .13)


def rail(m, a, b, z, posts=True):
    """Glass balustrade with a dark top rail."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, 1.5, clear_glass("8fc3cf"), 0)
    w.box(w.length/2, z+1.45, w.length, .13, .11, metal("33363a"))
    if m.detail and posts:
        n = max(1, round(w.length/2.1))
        for i in range(n+1):
            w.box(w.length*i/n, z, .13, .12, 1.45, metal("33363a"))


def podium(m):
    dark = brick("55504f")
    shell = "dedcd6"
    slate = "77797e"
    black = metal("2b2d31")
    white = "e4e0d9"
    south, north, split = -28.5, 29.3, 3.6
    # Brick range at the 24th Street corner, over a recessed glass storefront.
    ring = [(-13.4, south), (13.6, south), (13.6, split), (-13.4, split)]
    m.prism(ring, 7.9, BASE, dark, "b9b6af")
    m.prism([(-13.2, south+.7), (12.9, south+.7), (12.9, split), (-13.2, split)],
            -3, 7.9, black, cap=False)
    m.quad((-13.4, split, 7.9), (13.6, split, 7.9), (13.6, south, 7.9), (-13.4, south, 7.9), black)
    # A solid brick stair bay reaches the pavement at the west end.
    m.prism([(-13.4, south), (-8.7, south), (-8.7, south+2.5), (-13.4, south+2.5)],
            -3, 7.9, dark, cap=False)
    # The annex fills the narrow survey projection beside the neighbour.
    m.prism([(-16.05, -12.4), (-13.4, -12.4), (-13.4, -.4), (-16.05, -.4)], -3, 15.8, slate, "bdbbb5")
    # White garage range, one storey lower toward 24th Half Street.
    ring = [(-12.7, split), (13.6, split), (13.6, north), (-12.7, north)]
    m.prism(ring, 1.5, 15.6, shell, "c9c7c1")
    m.prism(ring, -3, 1.5, brick("56565a"), cap=False)

    s = m.wall((-13.4, south), (13.6, south))
    e = m.wall((13.6, south), (13.6, split))
    for wall, start, bays, seed in ((s, 4.9, 7, 3), (e, .7, 9, 5)):
        step = (wall.length-start-.35)/bays
        for j in range(3):
            z = 8.55+j*2.93
            for i in range(bays):
                # The brick recedes in steps along Seton Avenue.
                if wall is e and i >= 9-j:
                    continue
                left = start+i*step
                wall.panel(left+step*.21, z, step*.42, 2.2, white, .07)
                paint = ROOMS[i % 3] if occupied(seed, i, j+2) else PANE
                wall.panel(left+step*.59, z, step*.34, 2.2, paint, .05)
                if m.detail:
                    wall.panel(left+step*.40, z-.1, step*.80, .1, black, .10)
        if wall is s:
            for j in range(3):
                wall.panel(3.7, 9.7+j*2.93, .6, .65, PANE, .06)
    if m.detail:
        # Projecting headers catch light across the brick as in a woven field.
        for wall, length in ((s, s.length), (e, 28.5)):
            for z in (7.98, 10.98, 13.91, 16.88):
                n = round(length/1.25)
                for i in range(n):
                    wall.box((i+.5)*length/n, z+.12+.16*(i % 2), .42, .16, .12, "5b5658", .06)

    # Charcoal fins mediate the staggered brick and the garage.
    fins = metal("565960")
    for j, (a, b) in enumerate(((29.0, 32.1), (25.8, 32.1), (22.4, 32.1))):
        z = 7.95+j*2.93
        e.panel((a+b)/2+.6, z, b-a, 2.93 if j < 2 else 3.55, fins, .16)
        if m.detail:
            n = round((b-a)/.55)
            for i in range(n):
                e.box(a+.6+(i+.5)*(b-a)/n, z, .13, .24, 2.9, metal("41444b"), .26)

    # Two glazed storeys along the street, with occupied lobby bays.
    for wall, bays, start in ((m.wall((-8.7, south+.7), (12.9, south+.7)), 8, 0),
                              (m.wall((12.9, south+.7), (12.9, split)), 11, 0)):
        step = wall.length/bays
        for i in range(bays):
            c = start+(i+.5)*step
            glow = i in ((1, 2, 4, 5, 7) if bays == 8 else (0, 1, 3, 6))
            wall.panel(c, .25, step-.34, 3.75, window("6d7168") if glow else glass("34434c"), .06)
            wall.panel(c+step*.22, 4.75, step*.44, 2.75,
                       window("747a74") if i % 3 == 1 else glass("45616f"), .06)
            wall.panel(c-step*.22, 4.75, step*.40, 2.75, white if i % 2 else PANE, .06)
            if m.detail:
                wall.box(c-step/2+.1, 0, .2, .5, 7.85, black, .2)
        wall.box(wall.length/2, 4.1, wall.length, .3, .5, black, .16)
    wood = "b07a48"
    m.box(3.4, south-.75, 4.18, 21.6, 3.1, .34, black, bottom=False)
    m.quad((-7.4, south+.8, 4.17), (14.2, south+.8, 4.17),
           (14.2, south-2.3, 4.17), (-7.4, south-2.3, 4.17), wood)
    m.box(-1.6, south+.4, 0, 3.0, .5, 3.95, wood)
    if m.detail:
        corner = m.wall((5.4, south+.25), (13, south+.25))
        for i in range(4):
            u = .5+i*1.9
            m.beam(corner.pt(u, 0), corner.pt(u+(.9 if i % 2 else -.3), 4.15), .09, black, 4)
    for x in (-4, 3, 10):
        m.light(x, south-1.2, 3.9, 5.5, "ffc47c", m.detail)

    # Narrow garage openings, three upper decks and a dark plinth.
    for wall, n in ((m.wall((13.6, split+3.5), (13.6, north)), 9),
                    (m.wall((13.6, north), (-12.7, north)), 10)):
        step = wall.length/n
        for j in range(4):
            z = 2.45+j*3.18
            for i in range(n):
                wall.panel((i+.33)*step, z, step*.29, 2.15, glass("313940"), .05)
                wall.panel((i+.66)*step, z, step*.32, 2.15, slate, .05)
        wall.box(wall.length/2, 15.3, wall.length, .3, .5, shell, .05)
    door = m.wall((13.6, north), (-12.7, north))
    door.panel(7, -.4, 6.2, 3.4, metal("3d4146"), .12)
    # Terrace edges visible beside the tower.
    if m.detail:
        for a, b in (((13.45, -28.35), (13.45, 3.6)), ((-13.2, -28.35), (13.45, -28.35))):
            m.wall(a, b).box(m.wall(a, b).length/2, BASE, m.wall(a, b).length, .16, .75, black)
        rail(m, (13.4, 3.8), (13.4, 29.1), 15.65)


def tower(m):
    taupe = "857e7b"
    cream = "e6dfd7"
    white = "e8e8e5"
    grey = "858890"
    coal = metal("373a42")
    lead = metal("555963")
    roof = "d2d1cb"
    upper = ROOF-DECK

    # South block, including the full pool deck.
    m.prism([(-12.6, -25.2), (11.5, -25.2), (11.5, -9.7), (-2, -9.7), (-2, -19.4),
             (-12.6, -19.4)], BASE, DECK, taupe, cap="a77b52")
    sheet(m, (-12.6, -19.4), (-12.6, -25.2), coal, 11, 5)
    sheet(m, (-12.6, -25.2), (-6.4, -25.2), coal, 13, 5)
    grid(m, (-6.4, -25.2), (11.5, -25.2), taupe, cream, 5, 17)
    grid(m, (11.5, -25.2), (11.5, -9.7), taupe, cream, 5, 23, flip=True)
    grid(m, (11.5, -9.7), (6.8, -9.7), taupe, cream, 1, 29)

    # Charcoal core and the deep east recess.
    m.prism([(-12.2, -4.2), (-2, -4.2), (-2, -9.7), (6.8, -9.7), (6.8, 8.6), (-12.2, 8.6)],
            15.6, ROOF, coal, roof)
    recess = m.wall((6.8, -9.7), (6.8, -5.8))
    for j in range(FLOORS+1):
        z = BASE+j*RISE
        recess.panel(1.95, z+.55, 3.1, 2.15, ROOMS[1] if j % 7 == 3 else glass("253039"), .05)
        recess.panel(1.95, z, 3.9, .34, grey, .10)
        if m.detail:
            recess.box(1.95, z, 3.7, 1.25, .2, grey, .65)
            recess.panel(1.95, z+.2, 3.7, 1.0, metal("4a4e56"), 1.24)
    grid(m, (-12.2, 8.6), (-12.2, -4.2), coal, lead, 4, 31, crown=upper)

    # White block on the west, taller than the neighbouring charcoal roofs.
    m.prism([(-13.3, -19.4), (-2, -19.4), (-2, -4.2), (-13.3, -4.2)],
            15.6, ROOF+1, white, roof)
    grid(m, (-13.3, -4.2), (-13.3, -19.4), white, grey, 5, 37, crown=upper+1)
    # White block toward Seton Avenue. Its south return holds dark openings.
    m.prism([(6.8, -5.8), (12.6, -5.8), (12.6, 8.6), (6.8, 8.6)], 15.6, ROOF+1, white, roof)
    grid(m, (12.6, -5.8), (12.6, 8.6), white, grey, 5, 41, crown=upper+1, flip=True)
    side = m.wall((6.8, -5.8), (12.6, -5.8))
    for j in range(FLOORS+1):
        side.panel(2.9, BASE+j*RISE+.55, 4.3, 2.05,
                   ROOMS[0] if j % 9 == 4 else glass("26323b"), .06)

    # Charcoal north block, with a second white inset facing west.
    m.prism([(-3, 8.6), (11.6, 8.6), (11.6, 23.8), (-12.2, 23.8), (-12.2, 20.6), (-3, 20.6)],
            15.6, ROOF, coal, roof)
    m.prism([(-12.9, 8.6), (-3, 8.6), (-3, 20.6), (-12.9, 20.6)], 15.6, ROOF, white, roof)
    grid(m, (11.6, 8.6), (11.6, 23.8), coal, lead, 5, 43, crown=upper, flip=True)
    grid(m, (11.6, 23.8), (-12.2, 23.8), coal, lead, 7, 47, crown=upper)
    grid(m, (-12.9, 20.6), (-12.9, 8.6), white, grey, 4, 53, crown=upper)
    grid(m, (-12.2, 23.8), (-12.2, 20.6), coal, lead, 1, 59, crown=upper)


def crown(m):
    """Pool terrace in the southeast corner and quiet mechanical roofs behind."""
    steel = metal("3b3e42")
    z = DECK
    for a, b in (((-12.5, -19.4), (-12.5, -25.1)), ((-12.5, -25.1), (11.4, -25.1)),
                 ((11.4, -25.1), (11.4, -9.7)), ((11.4, -9.7), (6.8, -9.7))):
        rail(m, a, b, z)
    # L-shaped pool and separate spa. The coping is flush with the timber.
    pool = [(-1.4, -24.2), (8.6, -24.2), (8.6, -14.6), (3.4, -14.6), (3.4, -18.2), (-1.4, -18.2)]
    m.prism(pool, z, z+.22, "d8d2c4", water("3fb2c6"))
    m.box(-6.6, -22.2, z, 3.4, 3.6, .24, "d8d2c4", top=water("54bccb"), bottom=False)
    m.light(4, -20, z+1, 9, "69dbea")
    for x, y, h in ((7.2, -22.8, 3.6), (-3.2, -22.6, 2.9), (9.9, -12.2, 3.2), (-10.6, -22.8, 2.6)):
        m.box(x, y, z+.02, 1.7, 1.7, .4, "9a6f49", top="b59c72", bottom=False)
        m.tree(x, y, z+.4, h, "honey locust")
    # Shade pergola and bar at the foot of the recessed amenity floor.
    m.box(2.4, -11.4, z+3.05, 8.4, 3.0, .22, steel)
    for x in (-1.5, 6.3):
        m.box(x, -12.75, z, .18, .18, 3.05, steel, bottom=False)
    bar = m.wall((-2, -9.7), (6.8, -9.7))
    bar.panel(3.1, z+.15, 4.8, 2.5, window("77736a"), .06)
    bar.panel(7.1, z+.15, 2.4, 2.5, glass("394953"), .06)
    if m.detail:
        for i in range(9):
            m.box(2.4, -12.8+i*.35, z+3.27, 8.4, .1, .14, metal("6a6660"), bottom=False)
        for i in range(4):
            y = -17.9
            x = -1.1+i*1.2
            m.box(x, y+.75, z+.24, .65, 1.7, .28, "f3f0e8", bottom=False)
            m.box(x, y+1.45, z+.5, .65, .5, .4, "f3f0e8", bottom=False)
    # Parapets keep the same outline at both scales.
    for ring, top in (([(-13.3, -19.4), (-2, -19.4), (-2, -4.2), (-13.3, -4.2)], ROOF+1),
                      ([(6.8, -5.8), (12.6, -5.8), (12.6, 8.6), (6.8, 8.6)], ROOF+1)):
        for w in m.walls(ring):
            w.box(w.length/2, top, w.length, .3, .42, "e9e9e6", -.17)
    for a, b in (((11.6, 8.6), (11.6, 23.8)), ((11.6, 23.8), (-12.2, 23.8)),
                 ((-12.9, 20.6), (-12.9, 8.6)), ((-12.2, 8.6), (-12.2, -4.2))):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .3, .5, metal("5d6067"), -.17)
    # Recorded roof is pale, with a few grouped units below the parapet line.
    mechanical(m, -4.6, 13.8, ROOF, 7.6, 5.4, 1.15, "a9abab")
    mechanical(m, 4.6, 17.4, ROOF, 5.2, 6.2, 1.0, "b7b8b5")
    m.box(-3, 2.2, ROOF, 6.4, 6.2, 1.1, "dddcd6", bottom=False)
    m.box(3.1, 1.8, ROOF, 2.6, 7.4, .8, "8e9294", bottom=False)
    if m.detail:
        for x, y in ((-9.5, 17), (-9.5, 11.5), (8.6, 11.2), (-8.6, 1.5), (9.8, 3.5), (-8, -9)):
            top = ROOF+1 if y < 5 and x > 7 or y < -5 else ROOF
            m.box(x, y, top, 1.7, 1.3, .8, "a5a9aa", bottom=False)
            m.column(x, y, top+.8, .45, .08, "555b60", 8)


def build(m):
    podium(m)
    tower(m)
    crown(m)
