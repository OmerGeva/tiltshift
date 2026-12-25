"""Courtyard and Residence Inn, 300 East 4th Street · Austin, Texas.

Two joined hotel slabs wrap a motor court. Heights are written above the
municipal base elevation, then shifted by GROUND to the map's street level.
"""
from math import cos, pi, sin

from art import ashlar, glass, lit_stone, metal, pavement, pavers, window

PLACE = dict(name='Courtyard & Residence Inn Austin Downtown', at=[-97.7404435, 30.2656514],
             angle=-17.4, group="building", view=[-1, -4, 17, 18.5, 54, 24],
             detail=67, replace=[[0, 0, 3, 3]], anchor=[-1, -5, 46])

GROUND = -.9
STUCCO = "cdb997"
UMBER = "704a3f"
STONE = ashlar("dccdac")
LEDGE = ashlar("a68e70")
BELT = "8d6c55"
RAIL = "7d3f3a"
TRIM = "e6dcc6"
ROOF = "dcdcd6"
FRAME = "38423f"
DARK = [glass("3e6266"), glass("456c6d"), glass("37565c")]
ROOM = window("7f8a78")
SHOP = window("6d6350")
SHADE = glass("34494b")
SLAT = "c5a893"

WEST = [(-43.6, -21.3), (-25.7, -21.3), (-25.7, -2.4), (-6.5, -2.4),
        (-6.5, 16.4), (-33, 16.4), (-33, 18.6), (-43.6, 18.6)]
EAST = [(-12, -5.2), (20.7, -5.2), (20.7, -21.7), (41, -21.7), (41, 18.3),
        (29.3, 18.3), (29.3, 15.9), (-12, 15.9)]
# wall index: (first s, last s, bay count, has balcony bay at start, at end)
WEST_BAYS = {0: (0, 17.9, 4, 1, 1), 1: (0, 18.9, 5, 1, 0), 2: (0, 13.7, 4, 0, 0),
             4: (0, 26.5, 7, 0, 0), 6: (0, 10.6, 2, 1, 1), 7: (0, 39.9, 10, 1, 1)}
EAST_BAYS = {0: (0, 32.7, 9, 0, 0), 1: (0, 16.5, 4, 0, 1), 2: (0, 20.3, 5, 1, 1),
             3: (0, 40, 10, 1, 1), 4: (0, 11.7, 3, 1, 1), 6: (0, 35.8, 9, 0, 0)}
ARC = (-10.2, -19.3, 13.5)


def h(z):
    return z+GROUND


def arc(a, b, r, n):
    x, y, _ = ARC
    return [(x+r*cos(pi*(a+(b-a)*i/n)/180), y+r*sin(pi*(a+(b-a)*i/n)/180)) for i in range(n+1)]


def rooms(m, ring, bays, z, rise, floors, seed):
    """Punched rooms. The same bays are occupied at both levels of detail."""
    walls = m.walls(ring)
    for k, (a, b, count, first, last) in bays.items():
        w, pitch = walls[k], (b-a)/count
        for j in range(count):
            wide = (j == 0 and first) or (j == count-1 and last)
            s = a+pitch*(j+.5)
            if wide:
                s += -.55 if j == 0 else .55
            width = 2.75 if wide else 1.75
            for i in range(floors):
                level = z+i*rise+.55
                key = (i*37+j*61+k*29+seed+i*j*7) % 23
                pane = ROOM if key in (2, 7, 13, 19) else DARK[key % 3]
                w.panel(s, level, width, 1.85, pane, .05)
                if not m.detail:
                    continue
                w.panel(s+(.0 if wide else .28), level, .09, 1.85, FRAME, .085)
                if wide:
                    # Shallow guard rail in front of the corner suites.
                    w.panel(s, level-.12, width+.35, .5, RAIL, .3)
                    w.panel(s, level+.62, width+.35, .1, RAIL, .3)


def slab(m, ring, bays, base, rise, floors, roof, stone, seed):
    """Stone foot, pale stucco shaft and a dark top storey."""
    top = base+rise*(floors-1)
    m.prism(ring, -3, h(base), stone, cap=False)
    m.prism(ring, h(base), h(top), STUCCO, cap=False)
    m.prism(ring, h(top), h(roof), UMBER, ROOF)
    rooms(m, ring, bays, h(base), rise, floors, seed)
    walls = m.walls(ring)
    for k in bays:
        w = walls[k]
        w.panel(w.length/2, h(base)-.3, w.length, .5, TRIM, .12)
        for i in (3, 6, floors-1):
            w.panel(w.length/2, h(base)+i*rise-.12, w.length, .26, BELT, .1)


def parapet(m, ring, z, top, tint, sides, thick=.4):
    walls = m.walls(ring)
    for k, a, b in sides:
        w = walls[k]
        b = w.length if b is None else b
        w.box((a+b)/2, z, b-a, thick, top-z, tint, -thick/2, top=TRIM)


def trellis(m, path, z, reach):
    """Projecting crown of parallel slats on raking struts, lit from below."""
    for k, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        left = reach if k else 0
        right = reach if k < len(path)-2 else 0
        lanes = 5 if m.detail else 2
        for i in range(lanes):
            out = reach*(i+1)/lanes
            grow = out/reach
            u, v = -left*grow, w.length+right*grow
            w.box((u+v)/2, z, v-u, .2 if m.detail else .42, .22, SLAT, out-.1)
        n = max(2, round(w.length/4.4))
        for i in range(n+1):
            s = .3+(w.length-.6)*i/n
            if m.detail:
                m.beam(w.pt(s, z-2.1, .05), w.pt(s, z, reach-.15), .085, TRIM, 4)
                w.box(s, z-.12, .13, reach, .12, SLAT, reach/2)
                if i < n:
                    x, y = w.xy(s+(w.length-.6)/n/2, .45)
                    m.light(x, y, z-1.5, 2.6, "ffd8a0")


def shopfront(m, w, a, b, count, z, height, seed, frame=True):
    pitch = (b-a)/count
    for j in range(count):
        s = a+pitch*(j+.5)
        w.panel(s, z, pitch*.76, height, SHOP if (j*5+seed) % 3 == 0 else SHADE, .06)
        if m.detail and frame:
            w.panel(s, z, .1, height, FRAME, .1)
            w.panel(s, z+height*.7, pitch*.76, .1, FRAME, .1)


def unit(m, x, y, z, w, d, height, angle=0, fans=0):
    m.box(x, y, z, w, d, height, "c4bfae", angle, top="d3d0c4", bottom=False)
    if m.detail:
        for i in range(fans):
            t = (i+.5)/fans-.5
            m.column(x+w*t*cos(angle), y+w*t*sin(angle), z+height, min(d, w/fans)*.34, .18, "4c5558", 8)


def penthouse(m, x0, x1, y0, y1, z, top):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, z, top-.4, STUCCO, cap=False)
    m.prism(ring, top-.4, top, RAIL, ROOF)


def roofs(m):
    w, e = h(38), h(34.7)
    # The street corner crowns stand about two metres above the other rims.
    parapet(m, WEST, w, h(39.2), UMBER, [(2, 0, None), (3, 0, None), (4, 0, None),
                                        (5, 0, None), (6, 0, None), (7, 0, 21.6)])
    parapet(m, WEST, w, h(41.2), TRIM, [(0, 0, None), (1, 0, None), (7, 21.6, None)], .6)
    parapet(m, EAST, e, h(35.9), UMBER, [(0, 0, None), (1, 0, 5.8), (3, 14.2, None),
                                        (4, 0, None), (5, 0, None), (6, 0, 35.8)])
    parapet(m, EAST, e, h(38.2), TRIM, [(1, 5.8, None), (2, 0, None), (3, 0, 14.2)], .6)
    trellis(m, [(-43.6, -4.2), (-43.6, -21.3), (-25.7, -21.3), (-25.7, -4.6)], h(37.95), 1.25)
    trellis(m, [(20.7, -21.7), (41, -21.7), (41, -12)], h(34.9), 1.15)
    # Lift and stair rooms, matched to their survey roof levels.
    penthouse(m, -38.8, -28.2, .8, 7.8, w, h(44.2))
    penthouse(m, -12.1, -6.6, 9.1, 16, w, h(44.6))
    penthouse(m, 21.4, 32, -2.2, 7.6, e, h(40.3))
    m.box(-34.3, -18.6, w, 6.6, 3.8, 3.1, STUCCO, top=ROOF, bottom=False)
    m.box(30.8, -16.5, e, 3.5, 9, 3.35, STUCCO, top=ROOF, bottom=False)
    # Shared terrace between the two roofs, one level above the east slab.
    m.box(-3.85, 5.5, e, 5.3, 14, h(37.7)-e, STUCCO, top=pavers("a5674f"), bottom=False)
    m.box(-2, 5.5, h(37.7), 1.5, 13.6, .06, "b99a63", bottom=False)
    glasswall = m.wall((-1.2, -1.5), (-1.2, 12.5))
    shopfront(m, glasswall, .4, 13.6, 5, e+.4, 2.1, 1, False)
    m.box(4.7, 5.8, e, 6.4, 12.8, .09, "4b4d4f", bottom=False)
    # Air handlers sit diagonally in both corner wells.
    unit(m, -30.6, -9.6, w, 7, 2.1, 1.9, .55, 3)
    unit(m, -29.4, -14, w, 2.6, 2.3, 1.7, .55, 1)
    unit(m, 25.2, -14.6, e, 6.2, 1.8, 2.1, .6, 3)
    unit(m, -9.7, 4.6, w, 2, 7.4, 1.9, 0, 0)
    unit(m, 25.3, 10.6, e, 5.6, 2.6, 2, 0, 3)
    if m.detail:
        silver = metal("b7bcba")
        m.beam((-40.6, -10, w+.75), (-40.3, -17.6, w+.75), .62, silver, 8)
        m.beam((23.7, -18.2, e+.7), (27.9, -16, e+.7), .55, silver, 8)
        for i in range(6):
            m.column(-20.2+i*1.45, 4.5+(i % 2)*.7, w, .42, .8, "7e8583", 7)
        for x, y, z in ((-24, 10, w), (-18, 1.2, w), (12, 6, e), (36, 9, e), (37, -4, e), (14, 11, e)):
            m.box(x, y, z, .8, .8, .7, "b9bcb8", bottom=False)
        for i in range(5):
            m.box(-4.7, .4+i*2.5, h(37.76), 1.5, .8, .72, "5a4238", bottom=False)
        m.rail([(-1.3, -1.4, h(38.8)), (-1.3, 12.4, h(38.8))], .05, FRAME, 4)
        m.light(-3.8, 2, h(39), 5, "ffc98c")
        m.light(-3.8, 9, h(39), 5, "ffc98c")


def court(m):
    # Single-storey blocks fill the inner corners of the drive.
    lobby = [(-17, -6.8), (-7.4, -6.8), (-7.4, -2.4), (-17, -2.4)]
    m.prism(lobby, -3, h(10), STONE, ROOF)
    front = m.walls(lobby)[0]
    front.panel(front.length/2, h(9.4), front.length, .45, TRIM, .16)
    shopfront(m, front, .4, 9.2, 3, h(1.2), 7.2, 0)
    # The west porch is a cantilevered deck with a curved red edge.
    edge = arc(151, 119, ARC[2], 7)
    deck = [(-25.7, -4.6), (-25.7, -14.2)]+edge+[(-17, -4.6)]
    m.prism(deck, h(5.7), h(6.5), RAIL, ROOF, bottom=False)
    m.cap(deck[::-1], h(5.69), lit_stone("d9cdb4"))
    back = [(-25.7, -4.6), (-17, -4.6), (-17, -2.4), (-25.7, -2.4)]
    m.prism(back, -3, h(9.6), STONE, ROOF)
    shopfront(m, m.walls(back)[0], .5, 8.2, 3, h(1), 3.6, 1)
    # The east entry has a low glazed lobby and a raised curving canopy.
    curve = arc(18, 70, ARC[2]+1.6, 8)
    porch = [(5.4, -15)]+[p for p in curve if p[0] < 5.3]+[(-5.6, -5.2), (5.4, -5.2)]
    m.prism(porch, -3, h(5.9), STONE, ROOF)
    for j, w in enumerate(m.walls(porch)[1:-3]):
        w.panel(w.length/2, h(1), w.length*.82, 3.9, SHOP if j % 3 == 1 else SHADE, .06)
    outer, inner = arc(12, 74, ARC[2]+2.5, 9), arc(12, 74, ARC[2]-.1, 9)
    band = outer+inner[::-1]
    m.prism(band, h(6.35), h(7.1), RAIL, ROOF)
    for i in (1, 5, 8):
        x, y = inner[i]
        m.column(x+.4, y+.3, -2, .24, h(6.35)+2, STONE, 8)
    # Two-storey restaurant and meeting wing.
    wing = [(5.3, -22), (20.9, -22), (20.9, -5.1), (5.3, -5.1)]
    m.prism(wing, -3, h(9.9), STONE, ROOF)
    parapet(m, wing, h(9.9), h(10.5), TRIM, [(0, 0, None), (3, 0, None)], .45)
    south, west = m.walls(wing)[0], m.walls(wing)[3]
    shopfront(m, south, .5, 15.1, 4, h(.9), 3.4, 2)
    shopfront(m, south, .5, 15.1, 4, h(5.8), 2.3, 0)
    shopfront(m, west, 1.2, 16, 4, h(6.3), 2.2, 1)
    south.box(7.8, h(8.75), 15.6, .9, .22, RAIL, .45)
    if m.detail:
        for x, y in ((11.5, -12), (15.8, -9.5), (17.6, -9.5)):
            m.column(x, y, h(9.9), .55, 1, "aeb2ae", 8)
    # Service strip on the alley.
    alley = [(-33, 15.8), (29.4, 15.8), (29.4, 18.3), (-33, 18.3)]
    m.prism(alley, -3, h(10), STONE, ROOF)
    if m.detail:
        w = m.walls(alley)[2]
        for s in (6, 17, 29, 41, 53):
            w.panel(s, h(2.6), 3.2, 3.1, "8d8c84", .06)
    # Drive, planted island and flagpole.
    with m.drape():
        ring = [(4.3, -23.2)]+arc(4, 160, ARC[2]-.4, 14)+[(-24.6, -23.2)]
        m.cap(ring, .06, pavement("6b6663"))
    isle = [(-17, -22.6), (-2.6, -22.6), (-4.3, -19.9), (-9.8, -18.6), (-15.3, -19.9)]
    m.prism(isle, -2, h(1.35), LEDGE, "667a4b")
    m.column(-9.8, -21, -1, .11, h(11.6)+1, "d9dcda", 6)
    for i in range(3):
        color = ("b2473f", "ece8df", "b2473f")[i]
        flag = m.wall((-9.7, -21), (-7.4, -20.5))
        for turn in (flag, m.wall(flag.b, flag.a)):
            turn.panel(1.18, h(9.9)+i*.5, 2.35, .5, color, .02)
    for w, side in ((flag, .5), (m.wall(flag.b, flag.a), flag.length-.5)):
        w.panel(side, h(10.55), 1, .85, "3c4f7c", .05)
    if m.detail:
        for x, y in ((-14.8, -21.2), (-12.4, -20.6), (-6.8, -20.7), (-4.8, -21.6)):
            m.tree(x, y, h(1.35), 2.6, "palm")
        for x, y in ((-22, -8), (-19, -6.8), (-12.2, -8.6), (0, -9.3), (3, -14)):
            m.light(x, y, h(5.2), 5.4, "ffc98a", True)


def street(m):
    west, east = m.walls(WEST), m.walls(EAST)
    for w, n, seed in ((west[0], 4, 0), (west[1], 4, 1), (west[7], 9, 2), (east[2], 4, 0), (east[3], 9, 1)):
        shopfront(m, w, .7, w.length-.7, n, h(1.7 if w is west[7] else .9), 3.3, seed)
        shopfront(m, w, .7, w.length-.7, n, h(5.9), 2.1, seed+1)
    # Slatted street awning along Trinity.
    w = east[3]
    w.box(23.5, h(5.35), 30, 1.3, .2, RAIL, .65)
    w = east[2]
    w.box(w.length/2, h(5.2), w.length, 1, .28, BELT, .5)
    if m.detail:
        for w, count in ((east[2], 5), (east[3], 9), (west[0], 4), (west[7], 8)):
            for i in range(count):
                x, y = w.xy(w.length*(i+.02 if i == 0 else i)/count+.25, .3)
                m.light(x, y, h(3.7), 3, "ffc47d", True)


def build(m):
    slab(m, WEST, WEST_BAYS, 9.5, 2.85, 10, 38, STONE, 3)
    slab(m, EAST, EAST_BAYS, 9.1, 2.844, 9, 34.7, LEDGE, 11)
    roofs(m)
    court(m)
    street(m)
