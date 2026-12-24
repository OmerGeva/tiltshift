"""Seaholm Residences, 222 West Avenue · Austin, Texas."""
from art import clear_glass, curtain, glass, metal, pavers, rectangle, warm, water, window

PLACE = {'name': 'Seaholm Residences',
 'at': [-97.7520866, 30.2672248],
 'angle': -18.31,
 'group': 'building',
 'view': [0, -2, 50, 17.45, 58, 62],
 'detail': 67,
 'replace': [[.63, 1.28, 3, 3]],
 'anchor': [-1, 17, 108]}

DECK = 27.3          # podium terrace
FIRST, PITCH, SLABS = 31.1, 3.294, 20
SOFFIT, ROOF, RIM = 97.3, 98.4, 99.2

WHITE = "e4e7e9"
FRAME = "eceeee"
SLATE = "5c626c"
CONCRETE = "b9b3a7"
SCREEN = metal("8d8f92")
SHADOW = "33383d"
PERFORATED = metal("ccd2d5")
RAIL = metal("8fa6af")
VIEW = curtain("3b7790")
PANE = "3a6377"

# Share of each west-facing balcony guard that is perforated metal, bottom up.
WEST = (1, .74, .19, .39, .74, .19, 1, .39, .74, .19,
        1, .62, .41, .41, .62, 1, .41, .61, .41, 1)


def floors():
    """Clear height of every residential storey, from terrace to soffit."""
    levels = [DECK] + [FIRST+.3+PITCH*k for k in range(SLABS)]
    tops = [FIRST+PITCH*k for k in range(SLABS)] + [SOFFIT]
    return list(zip(levels, tops))


def inset(ring, t):
    """Shrink a rectilinear counterclockwise ring by a fixed distance."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % n])):
            ux, uy = b[0]-a[0], b[1]-a[1]
            size = abs(ux)+abs(uy)
            dx -= t*uy/size
            dy += t*ux/size
        out.append((x+dx, y+dy))
    return out


def tray(m, ring, z, rim, top, edge, cap, width=.42):
    """A flat surface behind one continuous raised edge."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, rim, edge)
    m.cap(ring, rim, edge, [inner[::-1]])
    m.sides(inner[::-1], top, inner[::-1], rim, edge)
    m.cap(inner, top, cap)


def balcony(m, wall, s, width, depth, z, solid=0, ends=True):
    """One slab with a metal guard. `solid` is its perforated share from s=0."""
    if m.detail:
        x, y = wall.xy(s, depth/2)
        m.box(x, y, z, width, depth, .3, FRAME, wall.angle, bottom=False)
    else:
        wall.panel(s, z, width, .42, FRAME, depth)
    left = s-width/2
    if solid:
        wall.panel(left+width*solid/2, z+.3, width*solid, 1.02, PERFORATED, depth)
    if solid < 1:
        wall.panel(left+width*(1+solid)/2, z+.42, width*(1-solid), .86, RAIL, depth)
    if m.detail and ends:
        for u, v in (((left, depth), (left, .02)), ((left+width, .02), (left+width, depth))):
            side = m.wall(wall.xy(*u), wall.xy(*v))
            side.panel(side.length/2, z+.42, side.length, .86, RAIL, 0)


def openings(m, wall, s, width, seed, height=2.15, sill=.62, share=4):
    """A stack of rooms. The same few are occupied at both detail levels."""
    for j, (low, top) in enumerate(floors()):
        occupied = (j*7+seed*5+j*j*3) % 17 < share
        if occupied:
            wall.panel(s, low+sill, width, min(height, top-low-sill-.25), warm("53717f"), .07)
        elif m.detail:
            wall.panel(s, low+sill, width, min(height, top-low-sill-.25), glass(PANE), .05)
    if not m.detail:
        # Alternate panes keep the stack reading as windows at a distance.
        for j, (low, top) in enumerate(floors()):
            if (j*7+seed*5+j*j*3) % 17 >= share and not j % 2:
                wall.panel(s, low+sill, width, height, glass(PANE), .05)


def tower(m):
    ring = [(-1.2, -33.4), (13.4, -33.4), (13.4, -26.6), (13, -26.6), (13, -13.5),
            (10.4, -13.5), (10.4, 21.6), (14.7, 21.6), (14.7, 36.3), (-13.2, 36.3),
            (-13.2, 10), (-10.9, 10), (-10.9, -23.6), (-1.2, -23.6)]
    paints = [VIEW, VIEW, SLATE, SLATE, WHITE, VIEW, WHITE, WHITE, WHITE, WHITE,
              WHITE, VIEW, VIEW, WHITE]
    sides = m.walls(ring)
    for w, paint in zip(sides, paints):
        w.panel(w.length/2, DECK, w.length, SOFFIT-DECK, paint, 0)
    south, corner, _, slate, _, east, _, northeast, north, west, _, lake, notch, blade = sides

    # Balcony plates carry the horizontal rhythm on both broad faces.
    for k in range(SLABS):
        z = FIRST+PITCH*k
        balcony(m, lake, lake.length/2-.65, lake.length+1.3, 1.1, z, WEST[k], ends=False)
        balcony(m, notch, notch.length*.36, notch.length*.72+1.1, 1.25, z, ends=False)
        balcony(m, east, east.length/2, east.length, 1.6, z, (1, .32, .66, .5)[k*3 % 4], ends=False)
        balcony(m, south, south.length/2+.1, south.length+1.6, 1.45, z, ends=False)
        balcony(m, corner, corner.length/2-.7, corner.length+1.4, 1.55, z)
        for s, width in ((4.75, 7.7), (15.6, 6.4), (22.9, 5)):
            balcony(m, west, s, width, 1.75, z)
        balcony(m, northeast, 7.2, 5.4, 1.75, z)

    # Glazed bays, small bedroom windows and the recessed slate strip.
    west.panel(17.85, DECK, 5.9, SOFFIT-DECK-3.4, SLATE, .03)
    for s, width, seed in ((2.6, 1.9, 1), (6.6, 3.9, 2), (11.1, 1.9, 3), (13.7, 2.6, 4),
                           (17.4, 1.8, 5), (22.3, 3.1, 6)):
        openings(m, west, s, width, seed, 2.55 if width > 2 else 1.95, .12 if width > 2 else .68)
    for s, width, seed in ((2.1, 1.1, 7), (6.7, 3.9, 8), (12.4, 1.2, 9)):
        openings(m, northeast, s, width, seed, 2.5 if width > 2 else 1.85, .12 if width > 2 else .7)
    for s, seed in ((3.4, 10), (9.4, 11)):
        openings(m, slate, s, 1.5, seed, 1.9, .7)
    openings(m, blade, 4.9, .8, 12, 1.35, .95, 2)
    openings(m, north, north.length-2.4, .9, 13, 1.7, .8, 2)
    if m.detail:
        for w, count in ((lake, 12), (east, 12), (south, 6), (corner, 3), (notch, 4)):
            for j in range(1, count):
                w.panel(w.length*j/count, DECK, .11, SOFFIT-DECK, metal("a9bbc2"), .045)
        # Party screens divide the long balconies.
        for f in (.19, .39, .61, .80):
            x, y = lake.xy(f*lake.length, .5)
            m.box(x, y, DECK, .95, .12, SOFFIT-DECK, glass("2c5d70"), top=False, bottom=False)
        for f in (.25, .5, .75):
            x, y = east.xy(f*east.length, .75)
            m.box(x, y, DECK, 1.4, .12, SOFFIT-DECK, glass("2c5d70"), top=False, bottom=False)
        for w in (west, northeast, blade):
            for k in range(1, 21, 4):
                w.panel(w.length/2, FIRST+PITCH*(k-1)+.05, w.length, .09, "c6cbce", .02)

    # The white lid reaches out over the recessed balconies.
    m.box(-12.05, 9.55, DECK, 2.3, .9, SOFFIT-DECK, WHITE, top=False, bottom=False)
    m.box(12.75, -13.2, DECK, 4.2, .6, SOFFIT-DECK, WHITE, top=False, bottom=False)
    lid = [(-1.5, -35.1), (15.1, -35.1), (15.1, 36.5), (-13.5, 36.5), (-13.5, -25.1), (-1.5, -25.1)]
    tray(m, lid, SOFFIT, RIM, ROOF, FRAME, "e4e3dd")


def roof(m):
    # A freestanding concrete core climbs the north wall past the roof.
    m.box(5.1, 35.1, -1.5, 19, 3.8, 103.6, CONCRETE, top="d5d1c6", bottom=False)
    m.box(9.5, 34.8, 102.1, 9.6, 2.7, 1.4, metal("a4aaab"), top="8f9698", bottom=False)
    face = m.wall((14.6, 37), (-4.4, 37))
    face.panel(14.1, DECK, .9, 71, glass("477486"), .05)
    m.box(-1.2, 17.7, ROOF, 7.3, 10.9, 6.5, "c9c8c1", top="e9e7e0", bottom=False)
    # Screened cooling yard and the lower mechanical runs.
    m.box(8.2, 21.6, ROOF, 11.4, .3, 3.2, PERFORATED, bottom=False)
    m.box(13.8, 27.2, ROOF, .3, 11.5, 3.2, PERFORATED, bottom=False)
    m.box(7.6, 25.4, ROOF, 8.4, 3.9, 2.3, metal("a9aca9"), top="8b918f", bottom=False)
    m.box(7.7, 30.6, ROOF, 5.2, 1.8, 3.9, metal("b9bdbb"), top="737c7f", bottom=False)
    m.box(3.1, -9.8, ROOF, 2.2, 5.1, 1.9, metal("b7bab7"), bottom=False)
    if not m.detail:
        return
    m.box(-2.2, 19.5, 104.9, 1.5, 1.5, .25, glass("6d8d98"), bottom=False)
    for x in (5, 7.6, 10.2):
        m.column(x, 25.4, 100.7, 1.05, .28, "566066", 10)
    for j in range(5):
        m.box(5.6+j*1.05, 30.6, 102.3, .16, 1.7, .25, "dadcd9", bottom=False)
    for x, y, w, d, h in ((5.4, 14.6, 5.6, 5.8, .32), (10.9, 16.4, 3.5, 4.1, .4), (3.4, 7.6, 1.9, 3.1, 1.1),
                          (4.7, 3.2, 1.2, 1.2, .9), (12.2, 9, 1.5, 2, 1.2), (-7.2, -13.4, .9, .9, .7),
                          (5.6, -21.7, .9, .9, .7)):
        m.box(x, y, ROOF, w, d, h, "cbccc7", bottom=False)
    for j in range(17):
        m.box(2.2, 6.4-j*1.25, ROOF, .85, .8, .07, "aeada6", bottom=False)
    for x in (-3.2, -1.9, 12.9):
        m.column(x, 34.9, 102.1, .07, 1.7, metal("8a9294"), 5)
    m.rail([(3.6, 11.5, ROOF+.9), (3.6, -7, ROOF+.9)], .09, "9ea3a2", 4)


def podium(m):
    body = rectangle(0, 0, 39.6, 73.8)
    m.sides(body, -1.5, body, 25.4, SCREEN)
    south, east, north, west = sides = m.walls(body)
    for i, w in enumerate(sides):
        n = w.length
        # Shopfronts, the pale street canopy and a dark reveal above it.
        w.panel(n/2, -1.5, n, 6.6, "aca89f", .03)
        count = round(n/6.15)
        for j in range(count):
            if i == 2 and j < 3:
                continue
            u = n*(j+.5)/count
            dark = i == 1 and j in (5, 6)
            w.panel(u, .12, n/count-.85, 4.2, SHADOW if dark else window("5b6a6c") if (j+i) % 3 else glass("405861"), .08)
            if m.detail and not dark:
                w.panel(u, .12, .1, 4.2, SLATE, .11)
                w.panel(u, 3.2, n/count-.85, .1, SLATE, .11)
        if i != 2:
            w.box(n/2, 5.05, n-.6, 1.7 if i == 3 else .9, .55, FRAME, .85 if i == 3 else .45)
        if m.detail:
            for j in range(17):
                w.panel(n/2, 6.35+j*1.1, n-.3, .3, metal("a4a7a9"), .05)
    # Tall slots at the north end give way to scattered slits by the pool.
    for s, width in ((7.9, 2.5), (12.7, 1.7), (17.8, .8), (21.2, 1.9), (25.8, .9), (31.3, 1.5)):
        for w, u in ((west, s), (east, east.length-s)):
            w.panel(u, 6.3, width, 19.1, SHADOW, .08)
            if m.detail:
                for j in range(1, 6):
                    w.panel(u, 6.3+j*3.18, width, .62, "a7a9aa", .1)
    for w, start, end, seed in ((west, 34.5, 61, 0), (east, 13, 39.5, 5), (south, 4, 29, 9)):
        for j in range(24 if m.detail else 9):
            u = start+((j*11+seed) % 25)*(end-start)/25+1.2
            z = 7.45+((j*5+seed) % 16)*1.1
            w.panel(min(u, end-.5), z, 2.7+(j*7 % 5)*.55, .42, SHADOW, .09)
    # White stair bays turn the south corners.
    for w, u, width in ((west, west.length-4.6, 9.2), (south, 2.1, 4.2),
                        (south, south.length-2.6, 5.2), (east, 2.9, 5.8)):
        w.panel(u, 5.6, width, 19.9, WHITE, .12)
        for j in range(6):
            w.panel(u+.4, 7.1+j*3.05, .95, 1.35, warm("4b5b62") if (j*5+round(u)) % 7 == 0 else glass("3e525b"), .16)
    west.panel(.8, 5.6, 1.6, 19.9, WHITE, .12)
    north.panel(north.length-.8, 5.6, 1.6, 19.9, WHITE, .12)
    tray(m, rectangle(0, 0, 40.7, 74.8), 25.4, 27.75, DECK, FRAME, pavers("cfcac0"), .5)
    if m.detail:
        for w in m.walls(rectangle(0, 0, 40.2, 74.3)):
            w.panel(w.length/2, 27.75, w.length, .75, clear_glass("9fc4cf"), 0)
        for j in range(7):
            m.light(*west.xy(6+j*10.2, 1.5), 4.75, 4.2, "ffc98a", True)


def terrace(m):
    # An L-shaped pool wraps the southwest corner around a shallow shelf.
    blue = water("3fa9b8")
    for x, y, w, d, paint in ((-16.2, -24.7, 2.9, 21.2, blue), (-10.85, -33.85, 7.8, 2.9, blue),
                              (-10.85, -30.3, 7.8, 4.2, water("83c5c0"))):
        m.box(x, y, DECK, w, d, .22, "dcdcd4", top=paint, bottom=False)
    m.light(-14.5, -31.5, 28.2, 8, "69d5dc")
    # Slatted shade structure north of the water.
    m.box(-16.1, -9.9, 30.55, 5.6, 12.4, .32, metal("565a5d"), bottom=False)
    for x in (-18.5, -13.7):
        for y in (-15.6, -9.9, -4.2):
            m.box(x, y, DECK, .22, .22, 3.25, metal("565a5d"), top=False, bottom=False)
    # Private gardens step along West Avenue.
    for y, h in ((-29.2, 3.1), (-25.1, 3.7), (-18.3, 4), (-16.7, 3.3), (8.6, 3.4), (12.3, 4), (17.2, 3.2)):
        m.tree(18, y, DECK+.4, h, "oak")
    if not m.detail:
        return
    for y in (-26.6, -13.5, -5, 3.6, 12.8, 21.6, 31.5):
        x = 13.1 if y < -13 else 12 if y < 21 else 14.8
        m.box((x+19.7)/2, y, DECK, 19.7-x, .14, 1.9, glass("7fa9ad"), bottom=False)
    for y in (-2.2, 5.1, 10.4, 17.4, 25.7):
        x = -11.2 if y < 10 else -13.3
        m.box((x-19.7)/2, y, DECK, x+19.7, .14, 1.9, glass("7fa9ad"), bottom=False)
    for y, d in ((-28.6, 7), (-17.6, 5.6), (12.4, 11)):
        m.box(19.1, y, DECK, 1, d, .55, "aaa79d", top="6f8a51", bottom=False)
    for j in range(6):
        m.box(-13.4, -18.1-j*1.25, DECK, 1.8, .62, .36, "f3efe2", bottom=False)
    for j in range(3):
        m.box(-12.9+j*2, -30.3, DECK+.24, .62, 1.7, .22, "f6f3e9", bottom=False)
    for x, y in ((16.6, -31.5), (17, -8.7), (16.4, 27), (-16.8, 14), (-16.7, 21.5)):
        m.column(x, y, DECK, .75, .7, "8b8278", 8)


def build(m):
    podium(m)
    tower(m)
    roof(m)
    terrace(m)
