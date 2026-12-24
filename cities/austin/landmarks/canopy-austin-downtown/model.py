"""Canopy Austin Downtown · brick hotel blocks around a court on West Sixth."""
from zlib import crc32
from art import brick, curtain, glass, metal, pavers, turf, water, window

PLACE = dict(name="Canopy Austin Downtown", at=[-97.7488501, 30.2700625],
             angle=-17.75, group="building", order=96,
             view=[0, -3, 9, 18.95, 57, -36], detail=60,
             replace=[[0, 0, 3, 3]], anchor=[0, 2, 24])

TAN = brick("d0a981")
RED = brick("b06d53")
STUCCO = "aaa8a5"
SLATE = "5d6067"
CONCRETE = "bdb8ab"
BOARD = "a39b8c"
STEEL = metal("34383b")
TIMBER = "b47c49"
ROOF = "dcdcd6"
PANE = glass("48636b")
ROOMS = [window("e0b272"), window("d9bd8d"), window("c9a46f")]

DECK = 5.4                       # second-level terrace
FLOOR = 3.2                      # upper storey rise
SILL, PANEH = .62, 2.1


def pane(face, floor, bay):
    """The same few occupied rooms are lit in both versions."""
    k = crc32(bytes((face, floor, bay, 11)))
    return ROOMS[k % 3] if (k >> 8) % 100 < 19 else PANE


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def inset(ring, d):
    """Shrink an outline made only of right angles."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % n])):
            size = abs(bx-ax)+abs(by-ay)
            dx -= (by-ay)/size*d
            dy += (bx-ax)/size*d
        out.append((x+dx, y+dy))
    return out


def roof(m, ring, top, rim, drop=.75):
    """Pale membrane behind a narrow parapet."""
    if not m.detail:
        m.cap(ring, top, ROOF)
        return
    inner = inset(ring, .34)
    n = len(ring)
    for i in range(n):
        j = (i+1) % n
        m.quad((*ring[i], top), (*ring[j], top), (*inner[j], top), (*inner[i], top), rim)
        m.quad((*inner[j], top-drop), (*inner[i], top-drop), (*inner[i], top), (*inner[j], top), rim)
    m.cap(inner, top-drop, ROOF)


def punched(m, a, b, z, top, paint, columns, rows, seed, reveal=.34):
    """One wall plane with real window recesses.

    Columns are (centre, width), rows are (sill height, opening height).
    """
    w = m.wall(a, b)
    if not m.detail:
        w.panel(w.length/2, z, w.length, top-z, paint, 0)
        for j, (s, h) in enumerate(rows):
            for i, (c, size) in enumerate(columns):
                w.panel(c, s, size, h, pane(seed, j, i), .06)
        return
    low = z
    for j, (s, h) in enumerate(rows):
        w.panel(w.length/2, low, w.length, s-low, paint, 0)
        left = 0
        for i, (c, size) in enumerate(columns):
            p, q = c-size/2, c+size/2
            w.panel((left+p)/2, s, p-left, h, paint, 0)
            left = q
            t = s+h
            m.quad(w.pt(p, s), w.pt(q, s), w.pt(q, s, -reveal), w.pt(p, s, -reveal), paint)
            m.quad(w.pt(p, t, -reveal), w.pt(q, t, -reveal), w.pt(q, t), w.pt(p, t), paint)
            m.quad(w.pt(p, s), w.pt(p, s, -reveal), w.pt(p, t, -reveal), w.pt(p, t), paint)
            m.quad(w.pt(q, s, -reveal), w.pt(q, s), w.pt(q, t), w.pt(q, t, -reveal), paint)
            w.panel(c, s, size, h, pane(seed, j, i), -reveal)
            w.panel(c-size*.17, s, .1, h, STEEL, -reveal+.06)
        w.panel((left+w.length)/2, s, w.length-left, h, paint, 0)
        low = s+h
    w.panel(w.length/2, low, w.length, top-low, paint, 0)


def even(length, count, size, margin=.8, shift=0):
    step = (length-2*margin)/count
    return [(margin+step*(i+.5)+shift, size) for i in range(count)]


def levels(first=0, last=5):
    return [(DECK+FLOOR*i+SILL, PANEH) for i in range(first, last)]


def balcony(m, w, s, z, width, deep=1.45):
    """Dark steel tray with an open rail."""
    w.box(s, z-.2, width, deep, .24, STEEL, deep/2)
    if not m.detail:
        w.panel(s, z+.04, width, .95, STEEL, deep)
        return
    for h in (.42, .74, 1.06):
        w.box(s, z+h, width, .07, .07, STEEL, deep-.04)
        for side in (-1, 1):
            w.box(s+side*(width/2-.035), z+h, .07, deep-.08, .07, STEEL, deep/2)
    n = max(2, round(width/1.2))
    for i in range(n+1):
        w.box(s+(width-.08)*(i/n-.5), z+.04, .08, .08, 1.05, STEEL, deep-.04)


def balcony_stack(m, w, s, seed, widths, shifts=None):
    """Tall doors behind each tray, with the pattern of longer decks."""
    for i, width in enumerate(widths):
        if not width:
            continue
        z = DECK+FLOOR*(i+1)
        u = s+(shifts[i] if shifts else 0)
        w.panel(s, z+.05, 1.95, 2.5, pane(seed, i, 3), .07)
        if m.detail:
            w.panel(s, z+.05, .1, 2.5, STEEL, .12)
        balcony(m, w, u, z, width)


def louvre(m, w, s, z, width, height, paint):
    """Projecting courses in the otherwise blind brick panel."""
    w.panel(s, z, width, height, paint, .05)
    if m.detail:
        for i in range(round(height/.55)):
            w.box(s, z+.55*i+.1, width, .16, .2, paint, .1)


def tan_block(m):
    a, b, c, d, top = -23.47, 0, -18.37, -9.2, 22.1
    ring = rect(a, b, c, d)
    columns = even(23.47, 6, 1.6, .9)
    # Tall shop windows sit below five hotel floors.
    shops = [(0.55, 3.75)]
    punched(m, ring[0], ring[1], -2, DECK, TAN, even(23.47, 6, 2.95, .9), shops, 1, .5)
    punched(m, ring[0], ring[1], DECK, top, TAN, columns, levels(), 2, .42)
    east = m.wall(ring[1], ring[2])
    east.panel(east.length/2, DECK, east.length, top-DECK, TAN, 0)
    balcony_stack(m, east, 2.15, 3, [4.1, 5.0, 3.5, 3.5], [0, .25, 0, 0])
    louvre(m, east, 6.55, DECK+7.1, 3.1, 8.0, brick("ba9069"))
    west = m.wall(ring[3], ring[0])
    west.panel(west.length/2, -2, west.length, top+2, TAN, 0)
    north = m.wall(ring[2], ring[3])
    north.panel(north.length/2, 21, north.length, top-21, TAN, 0)
    roof(m, ring, top, TAN)
    # Projecting entrance canopy measured in the municipal outline.
    front = m.wall(ring[0], ring[1])
    front.box(13.8, 4.65, 9.87, 2.75, .24, STEEL, 1.375)
    if m.detail:
        for i in range(4):
            u = 9.4+i*2.93
            m.beam(front.pt(u, 4.8, 2.5), front.pt(u, 6.0, .02), .05, STEEL, 4)
        for u in (10.4, 13.8, 17.2):
            m.light(*front.xy(u, 1.5), 4.45, 4.2, "ffc27d", True)
        front.panel(front.length/2, 0, front.length, .48, "6fa3a8", .05)
        # Unmarked orange blade.
    front.box(22.5, 12.0, .9, .22, 3.4, "dc6335", .3)


def slate_west(m):
    """Darker end bay and its street balconies."""
    a, b, c, d, top = -26.75, -23.47, -17.42, -3.17, 20.9
    ring = rect(a, b, c, d)
    m.sides(ring, -2, ring, top, SLATE)
    roof(m, ring, top, SLATE)
    w = m.wall(ring[0], ring[1])
    for i in range(5):
        z = DECK+FLOOR*i
        w.panel(1.6, z+.05, 1.9, 2.5, pane(4, i, 2), .06)
        if i:
            balcony(m, w, 1.64, z, 3.1, 1.2)
    w.panel(1.6, .5, 2.2, 3.7, PANE, .06)
    w.box(1.64, top-.2, 3.4, 1.7, .22, STEEL, .85)
    side = m.wall(ring[3], ring[0])
    for i in range(5):
        for j in range(3):
            side.panel(2.6+j*4.4, DECK+FLOOR*i+SILL, 1.15, PANEH, pane(5, i, j), .06)


def stucco_wings(m):
    top = 21.5
    ring = [(-23.84, -9.2), (-13.7, -9.2), (-13.7, .1), (12, .1), (12, 19.87), (-23.84, 19.87)]
    ground = [(.5, 3.8)]
    # Court elevations.
    punched(m, ring[1], ring[2], -2, DECK, STUCCO, [(4.7, 7.2)], ground, 6)
    punched(m, ring[1], ring[2], DECK, top, STUCCO, even(9.3, 2, 1.75), levels(), 7)
    punched(m, ring[2], (8.6, .1), -2, DECK, STUCCO, even(22.3, 5, 3.5), ground, 8)
    punched(m, ring[2], (8.6, .1), DECK, top, STUCCO, even(22.3, 6, 1.75), levels(), 9)
    # Larger north openings and narrow vertical bays to the west.
    north = m.wall(ring[4], ring[5])
    north.panel(north.length/2, -2, north.length, DECK+2, STUCCO, 0)
    if m.detail:
        north.row(5, .1, 3.1, 3.4, metal("686d70"), 2)
    punched(m, ring[4], ring[5], DECK, top, STUCCO, even(35.84, 9, 2.15), levels(), 10, .2)
    west = m.wall(ring[5], (-23.84, -3.17))
    west.panel(west.length/2, -2, west.length, DECK+2, STUCCO, 0)
    punched(m, ring[5], (-23.84, -3.17), DECK, top, STUCCO, even(23.04, 7, 1.2), levels(), 11, .2)
    roof(m, ring, top, STUCCO)
    # Slate return beside the tan block and the narrow bay beside red brick.
    link = rect(-13.7, -.45, -9.2, -7.75)
    m.sides(link, -2, link, 21.1, SLATE)
    court_face = m.walls(link)[2]
    for i in range(5):
        for j in range(4):
            court_face.panel(1.8+3.2*j, DECK+FLOOR*i+SILL, 1.6, PANEH, pane(19, i, j), .06)
    m.cap(link, 21.1, ROOF)
    bay = rect(8.6, 12, -1.6, .1)
    m.sides(bay, -2, bay, 21.9, SLATE)
    m.cap(bay, 21.9, ROOF)
    for ring, seed, s in ((link, 12, .72), (bay, 13, 1.7)):
        w = m.walls(ring)[1 if seed == 12 else 0]
        for i in range(1, 5):
            w.panel(s, DECK+FLOOR*i+.35, .85 if seed == 12 else 1.35, 2.6, pane(seed, i, 1), .06)


def red_block(m):
    a, b, c, d, top = 12, 23.08, -4.2, 15.2, 22.7
    ring = rect(a, b, c, d)
    south = m.wall(ring[0], ring[1])
    small = [(1.55, .72)]
    punched(m, ring[0], ring[1], DECK, top, RED, small, levels(), 14)
    louvre(m, south, 4.4, DECK+3.6, 3.3, 11.8, brick("9b5a43"))
    balcony_stack(m, south, 8.75, 15, [3.1, 3.1, 3.1, 4.6], [0, 0, 0, .65])
    m.wall(ring[1], ring[2]).panel(9.7, -2, 19.4, DECK+2, STUCCO, 0)
    punched(m, ring[1], ring[2], DECK, top, RED, even(19.4, 5, 2.2, 1), levels(), 16, .42)
    m.wall(ring[3], ring[0]).panel(9.7, DECK, 19.4, top-DECK, RED, 0)
    m.wall(ring[2], ring[3]).panel(5.54, 21, 11.08, top-21, RED, 0)
    roof(m, ring, top, RED)
    # Slate northeast corner, stepped back behind its balconies.
    end = rect(12, 22.45, 15.2, 19.87)
    m.sides(end, -2, end, 21.5, SLATE)
    roof(m, end, 21.5, SLATE)
    walls = m.walls(end)
    for i in range(5):
        z = DECK+FLOOR*i
        walls[1].panel(2.3, z+.05, 2.2, 2.5, pane(17, i, 1), .06)
        if i:
            balcony(m, walls[1], 2.33, z, 3.7, 1.25)
        for j in range(3):
            walls[2].panel(1.9+3.3*j, z+SILL, 1.9, PANEH, pane(18, i, j), .06)
    walls[1].box(2.33, 21.0, 4.1, 1.7, .22, STEEL, .85)


def terrace(m):
    """Drive, bar, pavilion and pool in front of the open court."""
    # Slab in non-overlapping rectangles around the brick tower.
    soffit = 4.65
    for a, b, c, d in ((0, 25.5, -18.3, -7.8), (6.45, 12, -7.8, -1.6),
                       (12, 25.5, -7.8, -4.2), (23.08, 25.5, -4.2, 2.5)):
        ring = rect(a, b, c, d)
        m.sides(ring, soffit, ring, DECK, CONCRETE)
        m.cap(ring, DECK, pavers("c7b497"))
        m.quad((a, d, soffit), (b, d, soffit), (b, c, soffit), (a, c, soffit), TIMBER)
    # Street bar: concrete frame and tall dark sashes.
    shop = rect(.3, 10.3, -17.9, -8.1)
    m.sides(shop, -2, shop, soffit, "759fa1")
    for i, w in enumerate(m.walls(shop)):
        if i == 3:
            continue
        n = 3
        step = (w.length-.5)/n
        for j in range(n):
            u = .25+step*(j+.5)
            w.panel(u, .75, step-.45, 3.7, curtain("65777a") if i != 1 else "72a5a8", .06)
            if m.detail and i != 1:
                for q in (-.25, 0, .25):
                    w.panel(u+q*step, .75, .08, 3.7, STEEL, .1)
                w.panel(u, 3.15, step-.45, .1, STEEL, .11)
    # Drive entry, solid back wall and brick pier.
    m.box(18, -5.2, -2, 15, .5, soffit+2, "7b5638", top=False)
    m.box(25.2, -11.2, -2, .6, 13.8, soffit+2, STUCCO, top=False)
    m.box(24.45, -17.8, -2, .9, .9, soffit+2, RED, top=False)
    for x in (11.1, 17.8):
        m.box(x, -17.7, -2, .62, .95, soffit+2, CONCRETE, top=False)
    for x in (.45, 5.4, 10.0):
        m.box(x, -18.05, -2, .5, .5, soffit+2, CONCRETE, top=False)
    for x in (13.8, 17.8, 21.8):
        m.light(x, -14, 4.35, 4.8, "ffbd78", m.detail)
    # Rough board-formed planters protect the pool deck.
    m.box(17.7, -17.75, DECK, 14.6, 1.1, 1.65, BOARD, top=turf("71805a"), bottom=False)
    m.box(25.05, -7.9, DECK, .9, 18.6, 1.65, STUCCO, top=turf("71805a"), bottom=False)
    if m.detail:
        front = m.wall((10.4, -18.3), (25, -18.3))
        for j in range(1, 5):
            front.panel(7.3, DECK+.33*j, 14.6, .05, "857e72", .04)
        for i in range(9):
            m.ellipsoid(11.3+i*1.62, -17.75, 7.15, .55, .42, .32+(i*3 % 4)*.11,
                        ("7f9360", "95885c", "6b8455")[i % 3], 6, 3, i)
    # Pool and loungers.
    m.box(17.7, -13.7, DECK, 8.7, 5.0, .14, "e5ddc9", bottom=False)
    m.box(17.7, -13.7, DECK+.14, 8.0, 4.3, .06, water("3a9d9f"), bottom=False)
    m.light(17.7, -13.7, DECK+.4, 6, "55d6d2")
    if m.detail:
        for i in range(4):
            x = 14.7+i*2
            m.box(x, -9.95, DECK+.28, .72, 1.6, .16, "e07b3d")
            m.box(x, -9.05, DECK+.44, .72, .3, .55, "e07b3d", bottom=False)
    # Open pavilion with a pale roof slab and wide dark awnings.
    room = rect(1.4, 9.5, -17.3, -10.5)
    for w in m.walls(room):
        w.panel(w.length/2, DECK, w.length, 3.35, curtain("596b6e"), 0)
        if m.detail:
            n = round(w.length/1.35)
            for j in range(n+1):
                w.panel(.05+(w.length-.1)*j/n, DECK, .1, 3.35, STEEL, .05)
    for x in (1.2, 9.7):
        for y in (-17.5, -10.3):
            m.box(x, y, DECK, .6, .6, 3.35, CONCRETE, top=False)
    m.box(5.45, -14, 8.75, 11.4, 11.0, .2, STEEL)
    m.box(5.45, -13.9, 8.95, 9.1, 7.9, .62, CONCRETE, top="c8c7bd", bottom=False)
    face = m.wall((.22, -18.3), (10.17, -18.3))
    balcony(m, face, face.length/2, DECK, face.length, 2.4)
    m.light(5.4, -18.6, 8.3, 4.5, "ffc483")
    # Small shade against the red facade.
    m.box(17.2, -5.75, 8.3, 8.4, 3.0, .2, STEEL)
    for x in (13.3, 21.1):
        m.box(x, -7.05, DECK, .16, .16, 2.9, STEEL, top=False)


def court(m):
    """Brick paving, planted water table and the freestanding hearth."""
    m.box(-3.6, -3.85, -.5, 20.1, 7.8, .56, pavers("95695a"), bottom=False)
    m.box(-9.9, -3.7, 0, 1.5, 2.8, 7.3, RED)
    m.box(-4.0, -3.8, 0, 4.4, 1.0, .85, metal("30393b"), top=water("55777a"), bottom=False)
    m.box(1.8, -3.8, 0, 5.0, 1.8, .6, BOARD, top=turf("6d8752"), bottom=False)
    m.tree(2.2, -3.8, .55, 7.2, "elm")
    m.light(-4, -3.8, 3.6, 7, "ffbd78")
    if m.detail:
        m.box(-9.1, -3.7, .5, .12, 1.2, .65, window("ff9d4f"))
        for k in range(3):
            y = -6.6+2.6*k
            old = (-13.6, y, 5.0)
            for i in range(1, 9):
                t = i/8
                new = (-13.6+19.5*t, y, 5.0-4*.8*t*(1-t))
                m.wire(old, new, .018, "454036")
                m.light(*new, .42, "ffd08a", True)
                old = new


def rooftop(m):
    """Condensers in short ranks and the slightly higher stair housings."""
    m.box(-17.8, 9.3, 20.75, 4.3, 3.7, 2.2, STUCCO, top=ROOF, bottom=False)
    m.box(8.4, 11.6, 20.75, 5.2, 3.8, 2.28, STUCCO, top=ROOF, bottom=False)
    metalwork = metal("aeb3b1")
    if not m.detail:
        for x, y, w, d in ((-6, 14.8, 18, 1.2), (-6, 6.2, 18, 1.2)):
            m.box(x, y, 21.5, w, d, .35, "b5b9b6", bottom=False)
        return
    ranks = [(-14+i*2.45, y, 20.75) for y in (6.2, 14.8) for i in range(8)]
    ranks += [(-19+i*2.4, -13.8, 21.35) for i in range(7)]
    ranks += [(15+(i % 3)*2.6, 1+(i//3)*4.2, 21.95) for i in range(9)]
    ranks += [(-19.2, -6+i*3, 20.75) for i in range(4)]
    for x, y, z in ranks:
        m.box(x, y, z, 1.05, 1.05, .9, metalwork, top="7d8584", bottom=False)
        m.column(x, y, z+.92, .36, .05, "4d5658", 8)
    m.box(1.5, 10.6, 20.75, 3.5, 2.2, 1.05, metalwork, bottom=False)


def build(m):
    tan_block(m)
    slate_west(m)
    stucco_wings(m)
    red_block(m)
    terrace(m)
    court(m)
    rooftop(m)
