"""1234 Market Street, the dark glass SEPTA headquarters beside the PSFS tower.

Local frame: Market Street lies on -Y, 13th Street on +X, the PSFS tower on -X.
"""
from zlib import crc32

from art import glass, metal, rectangle, warm

HX, HY = 34.85, 22.05          # tower half sizes
WX = -43.5                     # east end of the one-bay wing
PLACE = dict(name="1234 Market Street", at=[-75.161003, 39.951718],
             group="attraction", angle=170.8, view=[-3, 0, 37, 17.95, 58, 148],
             detail=70, replace=[[WX, -HY, HX, HY]],
             lot=dict(ground=[WX-.1, -HY-1, HX+1, HY+1], surface="plaza"))

FRAME = metal("6b7075")
PIER = metal("5a5f65")
SEAM = metal("30343a")
MULLION = metal("8a8f93")
PANE = glass("39536b")
ROOM = warm("4d6072")
STONE = "aca598"
SASH = metal("c0c3b4")
SHOP = glass("64757a")
LOBBY = warm("7d8580")
ROOF = "7c8079"
DECK = "8c9087"
PENT = metal("626769")
STEEL = metal("a9afb0")
WHITE = metal("d3d6d2")
DARK = metal("34393c")

STOREY = 3.645
BASE = 9.9                     # underside of the dark facade
SILL = 11.93                   # first office sill
WINDOW = 2.1
ROOF_Z, TOP = 76.5, 77.35
WING_ROOF, WING_TOP = 36.95, 37.3
SKIN = .16                     # projection of the frame beyond the glass


def scatter(*key):
    """A steady pseudo-random byte without diagonal runs."""
    return crc32("/".join(map(str, key)).encode()) * 2654435761 >> 21 & 255


def occupied(face, floor, bay, pane):
    """A few separate rooms, the same at both detail levels."""
    return scatter("office", face, floor, bay, pane) < 24


def offices(m, wall, face, bays, floors, top, first=0, shift=0):
    """Flush windows, three panes to a bay, between horizontal metal bands."""
    n, width = floors-first, wall.length/bays
    # Bands between windows. Boxes near, single faces far.
    edges = [BASE if not first else SILL+(first-1)*STOREY+WINDOW]
    for f in range(first, floors):
        edges += [SILL+f*STOREY, SILL+f*STOREY+WINDOW]
    edges.append(top)
    mid = wall.length/2
    for lo, hi in zip(edges[::2], edges[1::2]):
        if m.detail:
            wall.box(mid, lo, wall.length+2*SKIN, SKIN, hi-lo, FRAME, SKIN/2)
        else:
            wall.panel(mid, lo, wall.length+2*SKIN, hi-lo, FRAME, SKIN)
    base = edges[0]
    for i in range(bays+1):
        w = .5 if i in (0, bays) else .9
        s = min(max(i*width, .25-SKIN), wall.length-.25+SKIN)
        wall.panel(s, base, w, top-base, PIER, SKIN+.03)
        if m.detail and 0 < i < bays:
            wall.panel(s, base, .15, top-base, SEAM, SKIN+.06)
    clear = width-.9
    for b in range(bays):
        s = (b+.5)*width
        if m.detail:
            for d in (-clear/6, clear/6):
                wall.panel(s+d, base, .09, top-base, MULLION, SKIN+.02)
        for f in range(first, floors):
            for p in range(3):
                if occupied(face, f, b+shift, p):
                    wall.panel(s+(p-1)*clear/3, SILL+f*STOREY+.06, clear/3-.14, WINDOW-.12, ROOM, .05)


def ground_floor(m, wall, face, bays, solid=(), entrance=None):
    """Tall glazing in four rows between pale stone piers."""
    width = wall.length/bays
    wall.panel(wall.length/2, 9.45, wall.length+2*SKIN, BASE-9.45, STONE, .14)
    for i in range(bays+1):
        s = min(max(i*width, .65-SKIN), wall.length-.65+SKIN)
        if m.detail:
            wall.box(s, 0, 1.3, .3, 9.45, STONE, 0)
        else:
            wall.panel(s, 0, 1.3, 9.45, STONE, .15)
    clear = width-1.3
    for b in range(bays):
        s = (b+.5)*width
        for p in range(3):
            for row, z in ((1, 2.75), (2, 5.0)):
                if scatter("lobby", face, b, p, row) < 72 and b not in solid:
                    wall.panel(s+(p-1)*clear/3, z+.12, clear/3-.2, 1.98, LOBBY, .04)
        if b in solid:
            wall.panel(s, 3.7, clear, 1.5, STONE, .1)
        if b == entrance:
            wall.box(s, 2.75, clear, 1.9, .42, STEEL, .95)
            wall.panel(s, 0, 4.4, 2.6, DARK, .06)
            for p in (-1.1, 1.1):
                wall.panel(s+p, .08, 1.7, 2.35, LOBBY, .1)
            m.light(*wall.xy(s, 1.8), 2.4, 7, "ffd59a")
        if m.detail:
            for d in (-clear/2+.06, -clear/6, clear/6, clear/2-.06):
                wall.panel(s+d, 0 if b != entrance else 2.75, .13, 9.45 if b != entrance else 6.7, SASH, .12)
            for z in (2.62, 4.87, 7.12, 9.3):
                if b not in solid or z != 4.87:
                    wall.panel(s, z, clear, .13, SASH, .13)


def rim(m, x0, y0, x1, y1, z, top, t, tint, roof):
    """Roof deck behind a real parapet with an inner face."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.cap(outer, top, tint, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    m.cap(inner, z, roof)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .16 if r < 1 else .3, STEEL, 14 if r > 1 else 6, cap=DARK)
    if m.detail and r > 1:
        for w, d in ((r*1.6, .36), (.36, r*1.6)):
            m.box(x, y, z+.3, w, d, .06 if w > d else .1, STEEL, bottom=False)


def penthouse(m):
    x0, y0, x1, y1, z = -28.85, -16.05, 28.75, 16.0, 86.25
    # The open cooling-tower well in the corner by Market Street and the wing.
    a, b, c, d = -28.35, -15.55, -18.55, 3.55
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    well = [(a, b), (c, b), (c, d), (a, d)]
    m.prism(outer, ROOF_Z, z, PENT, cap=False)
    m.cap(outer, z, DECK, [well[::-1]])
    m.sides(well[::-1], ROOF_Z, well[::-1], z, PENT)
    m.cap(well, ROOF_Z+.05, DARK)
    if m.detail:
        # Ribs and a base line give the plain screen wall its scale.
        for wall in m.walls(outer):
            n = round(wall.length/2.9)
            for i in range(1, n):
                wall.panel(wall.length*i/n, ROOF_Z+.3, .13, z-ROOF_Z-.7, FRAME, .05)
            wall.panel(wall.length/2, z-.32, wall.length, .32, STEEL, .07)
    # Five-cell cooling tower and two smaller units, below the rim.
    m.box(-24.0, -7.6, 77.2, 5.9, 14.9, 8.05, STEEL, bottom=False)
    for i in range(5):
        fan(m, -24.0, -1.75-i*2.93, 85.25, 1.2)
    for x in (-21.2, -26.0):
        m.box(x, 1.95, 77.2, 3.9, 2.4, 8.25, STEEL, bottom=False)
        if m.detail:
            fan(m, x-.95, 1.95, 85.45, .8)
            fan(m, x+.95, 1.95, 85.45, .8)
    # Hut and three tall flues near 13th Street.
    m.box(23.2, 11.45, z, 4.8, 3.3, 1.45, STEEL, top=WHITE, bottom=False)
    for x in (25.0, 22.2, 19.6):
        m.column(x, 8.7, z, .32, 4.79, STEEL, 8 if m.detail else 5)
    # Condensers in the middle of the roof on open steel dunnage.
    for x, y, w, dd in ((-7.0, -2.35, 3.8, 4.8), (-7.0, 3.0, 3.8, 2.8), (-1.5, 0, 3.6, 2.9), (-1.5, 2.9, 3.6, 1.5)):
        m.box(x, y, z+.4, w, dd, .95, WHITE, bottom=False)
        if m.detail:
            rows = max(1, round(dd/1.4))
            for i in range(3):
                for j in range(rows):
                    fan(m, x+(i-1)*1.2, y+(j-(rows-1)/2)*1.35, z+1.35, .46)
    for x in (-8.9, 8.6):
        m.box(x, 0, z, .3, 10.2, 1.2, STEEL, bottom=False)
    for y in (-5.05, 4.95):
        m.box(-.15, y, z, 17.2, .3, 1.2, STEEL, bottom=False)
    if m.detail:
        m.box(1.6, -1.4, z+.75, 13.5, .25, .3, STEEL)
        m.box(4.6, 1.5, z+.75, 7.7, .25, .3, STEEL)
        m.box(2.3, 0, z+.75, .25, 9.8, .3, STEEL)
        m.beam((8.6, -4.6, z+.6), (12.9, -5.1, z+.6), .28, STEEL, 6)
        m.beam((12.9, -5.1, z+.6), (14.6, -7.6, z+.6), .28, STEEL, 6)
        for x, y in ((2.8, -10.9), (4.3, -8.6), (-1.9, -7.7), (6.4, 5.9), (13.1, 5.2), (4.6, 12.3)):
            m.column(x, y, z, .42, .85, STEEL, 8)
    m.box(-12.5, -4.3, z, 1.9, 4.0, 1.95, WHITE, bottom=False)
    for x in (-12.2, -18.2, -24.4):
        m.box(x, 10.0, z+.5, 2.5, 2.5, 2.12, WHITE, bottom=False)
        if m.detail:
            for i in (-.6, .6):
                for j in (-.6, .6):
                    fan(m, x+i, 10+j, z+2.62, .48)
            m.box(x+1.9, 10, z+.5, .5, 3.4, .75, STEEL)


def build(m):
    k = SKIN
    tower = rectangle(0, 0, 2*(HX-k), 2*(HY-k))
    # Glass cores. Metal frames stand just in front of them.
    m.prism(tower, BASE, ROOF_Z, PANE, cap=False)
    m.prism(tower, 0, BASE, SHOP, cap=False)
    x0, x1 = WX+k, -HX+k
    wing = [(x0, -HY+k), (x1, -HY+k), (x1, HY-k), (x0, HY-k)]
    m.prism(wing, BASE, WING_ROOF, PANE, cap=False)
    m.prism(wing, 0, BASE, SHOP, cap=False)

    # Counterclockwise from the Market Street front: front, 13th, alley, east.
    front, west, rear, east = m.walls(tower)
    offices(m, front, 0, 8, 18, TOP)
    offices(m, west, 1, 5, 18, TOP)
    offices(m, rear, 2, 8, 18, TOP)
    offices(m, east, 3, 5, 18, TOP, first=7)
    # Bays count from the east here. Shops stand second and third from 13th Street.
    ground_floor(m, front, 0, 8, solid=(5, 6), entrance=2)
    ground_floor(m, west, 1, 5)
    ground_floor(m, rear, 2, 8, solid=(1, 2, 5))
    wing_front, _, wing_rear, wing_east = m.walls(wing)
    for face, wall in ((4, wing_front), (5, wing_rear)):
        offices(m, wall, face, 1, 7, WING_TOP, shift=face)
        ground_floor(m, wall, face, 1)
    # Party wall. The neighbour covers nearly all of it.
    wing_east.panel(wing_east.length/2, 0, wing_east.length, WING_TOP, FRAME, k)

    rim(m, -HX, -HY, HX, HY, ROOF_Z, TOP, .45, FRAME, ROOF)
    rim(m, WX, -HY, -HX-.01, HY, WING_ROOF, WING_TOP, .4, FRAME, DECK)
    m.box(-37.7, 8.6, WING_ROOF, 1.9, 7.0, 1.65, WHITE, bottom=False)
    if m.detail:
        for j in range(4):
            fan(m, -37.7, 6.1+j*1.65, WING_ROOF+1.65, .55)
    penthouse(m)
