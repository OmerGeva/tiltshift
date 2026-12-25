"""Perry–Castañeda Library · Austin, Texas.

The plan is square to the campus grid with chamfered corners. Zero is the map's
terrain at the centre of the site, 163.5 m above sea level.
"""
from math import atan2, pi
from art import brick, curtain, glass, metal, pavers, rectangle, turf, warm
from details import bench, lamp

PLACE = {'name': 'Perry–Castañeda Library',
 'at': [-97.73838, 30.28286],
 'angle': -4.8,
 'group': 'building',
 'order': 78,
 'view': [6, 8, 8, 17.72, 56, 218],
 'detail': 67,
 'replace': [[0, 0, 4, 4]],
 'clear': [[(-61, 60), (-61, -15), (-37, -29), (-27, -32), (-7, -52), (18, -52),
            (22, -74), (62, -33), (64, 16), (29, 19), (-10, 55)],
           [(29, 19), (62, 19), (62, 41), (33, 41), (24, 35), (18, 31)]],
 'anchor': [10, -8, 29]}

STONE = "d9d0bf"
EDGE = "e6decd"
JOINT = "c3b9a6"
REVEAL = "cbc2b0"
ROOF = "a89c8b"
WHITE = "e9e8e2"
DARK = metal("30363a")
PANE = glass("2c3a43")
ROOM = warm("394750")
BRICK = brick("b98f69")

PLAZA = 1.7                      # second-floor entrance level
EAST, WEST = 24.4, 23.4          # the two main roof decks
RIM = 26.0                       # parapet of the eastern block
FIN = 27.9                       # tops of the four freestanding wall planes
FLOOR = 4.62
LOW = -6                         # below the lowest grade around the site


def joints(w, a, b, z, top, step=5.2):
    """Thin courses at each storey and widely spaced panel joints."""
    if not w.model.detail:
        return
    for k in range(6):
        h = PLAZA-.35+k*FLOOR
        if z < h < top:
            w.panel((a+b)/2, h, b-a, .09, JOINT, .03)
    n = max(1, round((b-a)/step))
    for i in range(1, n):
        w.panel(a+(b-a)*i/n, z, .06, top-z, JOINT, .025)


def grid(m, a, b, first, last, bays, *, splay, seed, sill=PLAZA, rows=5, deck=EAST, roof=ROOF, rim=RIM):
    """A chamfered face with rows of deep window cells.

    The body behind has a niche, so the piers and floor bands stand clear of
    the panes. Returns the plan vertices between a and b.
    """
    w = m.wall(a, b)
    deep = 1.35
    pitch = (last-first)/bays
    pier = .62
    top = PLAZA+rows*FLOOR-.95
    # Solid ends and the deep beam above the top row.
    w.box((first+last)/2, top, last-first, deep, deck-top, STONE, -deep/2, top=roof)
    # Spandrels between floors, and the wall under the first row.
    w.box((first+last)/2, LOW, last-first, deep, sill-LOW, STONE, -deep/2)
    for k in range(1, rows):
        w.box((first+last)/2, PLAZA+k*FLOOR-.95, last-first, deep, 1.2, STONE, -deep/2)
    for i in range(bays+1):
        s = min(last-pier/2, max(first+pier/2, first+i*pitch))
        w.box(s, sill, pier, deep-.03, top-sill, STONE, -deep/2-.015)
    for k in range(rows):
        z = max(sill, PLAZA+k*FLOOR+.25)
        h = PLAZA+(k+1)*FLOOR-.95-z
        w.panel((first+last)/2, z, last-first, h, PANE, -deep+.04)
        for i in range(bays):
            u0, u1 = first+i*pitch+pier/2, first+(i+1)*pitch-pier/2
            wide = u1-u0
            occupied = (i*7+k*5+seed+(i*k) % 3) % 11 < 3
            if splay:
                # The glass fills one side. A pale plane slants to the next pier.
                g = wide*.46
                m.quad(w.pt(u0+g, z, -deep+.07), w.pt(u1, z, -.12),
                       w.pt(u1, z+h, -.12), w.pt(u0+g, z+h, -deep+.07), REVEAL)
                c = u0+g/2
            else:
                # A sloping stone hood shades a wide pane.
                g, c = wide, (u0+u1)/2
                m.quad(w.pt(u0, z+h-1.05, -deep+.07), w.pt(u1, z+h-1.05, -deep+.07),
                       w.pt(u1, z+h, -.3), w.pt(u0, z+h, -.3), REVEAL)
            if occupied:
                w.panel(c, z+.05, g-.12, h-(.1 if splay else 1.15), ROOM, -deep+.1)
            if m.detail:
                w.panel(c, z+.78, g, .09, DARK, -deep+.13)
    joints(w, .3, first, sill-3, rim)
    joints(w, last, w.length-.3, sill-3, rim)
    return [a, w.xy(first), w.xy(first, -deep), w.xy(last, -deep), w.xy(last), b]


def ribbed(m, x, y0, y1, z=LOW, top=FIN, thick=1.05):
    """A freestanding stone plane that slides past the corner of the block."""
    m.box(x, (y0+y1)/2, z, thick, y1-y0, top-z, STONE, top=EDGE)
    if m.detail:
        for a, b in (((x+thick/2, y0), (x+thick/2, y1)), ((x-thick/2, y1), (x-thick/2, y0))):
            w = m.wall(a, b)
            joints(w, .2, w.length-.2, -1.5, top)


def parapet(m, path, z, top, thick=.55):
    """Inner face and cap of a roof edge. The outer face belongs to the wall."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        m.quad(w.pt(0, z, -thick), w.pt(0, top, -thick), w.pt(w.length, top, -thick),
               w.pt(w.length, z, -thick), REVEAL)
        m.quad(w.pt(0, top), w.pt(w.length, top), w.pt(w.length, top, -thick),
               w.pt(0, top, -thick), EDGE)


def build(m):
    # Eastern block. Three long chamfers carry the window grids.
    ne = grid(m, (28.97, 19.4), (-9.6, 55.6), 8.2, 41.8, 12, splay=True, seed=1)
    sw = grid(m, (-27.0, -33.4), (-6.4, -53.7), 2.9, 26.1, 8, splay=True, seed=4)
    se = grid(m, (20.4, -75.2), (63.5, -33.7), 13.2, 54.6, 14, splay=False, seed=2)
    door0, door1, inner = 37.4, 60.4, 13.6
    ring = [(-10.1, 10.1), (-27.5, 10.1), (-27.5, -33.4)] + sw[1:] + [(18.2, -53.7),
            (18.2, -75.2)] + se + [(64.6, -33.7), (64.6, 17.5), (door1, 17.5), (35.9, 17.5),
            (35.9, 19.4)] + ne[0:5] + [(-10.1, 55.6)]
    m.prism(ring, 5.35, EAST, STONE, cap=ROOF, bottom=True)
    # At the entrance level the north wall is cut back behind two square columns.
    base = [p for p in ring if p not in ((door1, 17.5), (35.9, 17.5))]
    at = base.index((64.6, 17.5))+1
    base[at:at] = [(door1, 17.5), (door1, inner), (door0, inner), (door0, 17.5), (35.9, 17.5)]
    m.prism(base, LOW, 5.35, STONE, cap=False)
    doors = m.wall((door1, inner), (door0, inner))
    doors.panel(doors.length/2, PLAZA, doors.length, 3.65, curtain("4a5a60"), .05)
    n = 14 if m.detail else 4
    for i in range(n+1):
        doors.box(.1+(doors.length-.2)*i/n, PLAZA, .13, .16, 3.65, DARK, .12)
    if m.detail:
        doors.box(doors.length/2, PLAZA+2.5, doors.length, .14, .14, DARK, .12)
    for x in (45.2, 53.1):
        m.box(x, 16.7, PLAZA, 1.15, 1.15, 3.65, STONE, top=False, bottom=False)
    for x in (41.3, 49.1, 57):
        m.light(x, 16.8, 4.9, 6.5, "ffd99a")

    # Outer walls rise past the roof deck to the parapet.
    edges = [[(64.6, 17.5), (35.9, 17.5), (35.9, 19.4), (28.97, 19.4), (-9.6, 55.6)],
             [(-27.0, -33.4), (-6.4, -53.7), (18.2, -53.7)],
             [(20.4, -75.2), (63.5, -33.7)], [(-10.1, 10.1), (-27.5, 10.1)]]
    for path in edges:
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, EAST, w.length, RIM-EAST, STONE, 0)
        parapet(m, path, EAST, RIM)
    north = m.wall((64.6, 17.5), (35.9, 17.5))
    joints(north, .8, 28.4, 5.4, RIM)
    joints(m.wall((-6.4, -53.7), (18.2, -53.7)), .3, 23.8, 0, RIM)
    joints(m.wall((-10.1, 10.1), (-27.5, 10.1)), .5, 17, 4, RIM)

    # Four wall planes run past the corners. Tall strips of dark glass part them from the stone.
    ribbed(m, 65.1, -36.1, 23.6)
    ribbed(m, 18.2, -83, -46.2)
    ribbed(m, -28.0, -36.2, 18.6)
    ribbed(m, -10.4, 3.2, 63.4)
    for a, b, s, wide in (((20.4, -75.2), (63.5, -33.7), .95, 1.5),
                          ((20.4, -75.2), (63.5, -33.7), 58.9, 1.3),
                          ((-27.0, -33.4), (-6.4, -53.7), .8, 1.1),
                          ((64.6, 17.5), (35.9, 17.5), 27.7, 1.7)):
        w = m.wall(a, b)
        w.panel(s, PLAZA-2.5, wide, RIM-PLAZA+.6, PANE, .06)
        for k in range(5):
            if m.detail:
                w.panel(s, PLAZA+k*FLOOR-.3, wide, .22, DARK, .1)
            if k in (1, 3):
                w.panel(s, PLAZA+k*FLOOR+.1, wide-.2, 2.9, ROOM, .09)

    # Penthouse, turned to the chamfers.
    turn = atan2(-12.98, 11.62)
    m.box(27.2, -24.3, EAST, 17.4, 11.0, 4.0, STONE, turn, top="b9ae9d")
    if m.detail:
        for w in m.walls(rectangle(27.2, -24.3, 17.4, 11.0, turn)):
            w.panel(w.length/2, 27.75, w.length+.3, .65, EDGE, .14)
            w.panel(w.length/2, EAST+.6, 2.6, 1.9, metal("8b8c86"), .05)

    # Lower western block with a pale roof, wrapped around a planted court.
    wing = grid(m, (-52.8, -16.5), (-36.3, -31.6), 2.4, 19.8, 6, splay=True, seed=3,
                rows=4, deck=WEST, roof=WHITE, rim=WEST+.55)
    west = [(-62.85, 61.4), (-62.85, -16.5)] + wing + [(-33.6, -28.6),
            (-33.6, -19.15), (-28.53, -19.15), (-28.53, 21.2), (-25.2, 21.9), (-25.2, 29.0),
            (-22.0, 31.8), (-22.0, 42.3), (-10.93, 42.3), (-10.93, 56.6), (-16.2, 61.4)]
    m.prism(west, LOW, WEST, STONE, cap=WHITE)
    outside = [[(-10.93, 56.6), (-16.2, 61.4), (-62.85, 61.4), (-62.85, -16.5), (-52.8, -16.5),
                (-36.3, -31.6), (-33.6, -28.6), (-33.6, -19.15)],
               [(-28.53, 21.2), (-25.2, 21.9), (-25.2, 29.0), (-22.0, 31.8), (-22.0, 42.3),
                (-10.93, 42.3)]]
    for path in outside:
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, WEST, w.length, .55, STONE, 0)
            joints(w, .2, w.length-.2, 2, WEST+.5)
        parapet(m, path, WEST, WEST+.55, .45)
    # Stair and service recesses break the long wall over the alley.
    alley = m.wall((-62.85, 61.4), (-62.85, -16.5))
    for y, wide in ((54.9, 3.4), (34.2, 1.5), (25.4, 1.6), (-.7, 1.7)):
        alley.panel(61.4-y, PLAZA+FLOOR-.6, wide, 13.2, PANE, .05)
        if m.detail:
            for k in range(1, 5):
                alley.panel(61.4-y, PLAZA+k*FLOOR-.6, wide, .22, DARK, .09)
    if m.detail:
        for y in (45, 29, 13, -3):
            m.box(-45.7, y, WEST, 33, .14, .07, "d2d0c8", bottom=False)
        for x, y, w, d in ((-58, -13.4, 7.6, 3.2), (-35.6, -24, 2.8, 5), (-36.1, 57.4, 3, 5)):
            m.box(x, y, WEST, w, d, .9, "c8c4b8", top="b3b0a6", bottom=False)

    # Court between the two blocks.
    m.cap([(-28.5, 10.1), (-10.9, 10.1), (-10.9, 42.3), (-22, 42.3), (-22, 31.8),
           (-25.2, 29), (-25.2, 21.9), (-28.5, 21.2)], 3.9, pavers("b9ab94"))
    m.box(-16.8, 25.6, 3.9, 7.2, 23, .5, BRICK, top=turf("6d8750"), bottom=False)
    for x, y, h in ((-18.6, 17.5, 6.8), (-15.4, 23, 7.6), (-18, 28.6, 7.1), (-15.2, 34, 6.4)):
        m.tree(x, y, 4.4, h, "oak")

    footbridge(m)
    terrace(m)


def terrace(m):
    """The raised brick forecourt, the planted areaway and the ramp to 21st Street."""
    paving = pavers("9b8072")
    slab = [(64.4, 17.55), (64.4, 40.5), (33.2, 40.5), (24.6, 32.6), (32.9, 24.9), (32.9, 19.4),
            (35.9, 19.4), (35.9, 17.55)]
    m.prism(slab, -3, PLAZA, BRICK, cap=paving)
    # The covered floor continues to the doors.
    m.cap([(60.4, 13.6), (60.4, 17.55), (37.4, 17.55), (37.4, 13.6)], PLAZA, paving)
    # A gentle slope meets the lower street terrain to the north.
    m.quad((33.2, 40.5, PLAZA), (54.5, 40.5, PLAZA), (54.5, 44.6, .1), (35.5, 44.6, .1),
           pavers("b8aa95"))
    m.tri((33.2, 40.5, PLAZA), (35.5, 44.6, .1), (33.2, 40.5, -3), BRICK)
    m.tri((54.5, 40.5, PLAZA), (54.5, 40.5, -3), (54.5, 44.6, .1), BRICK)
    # Brick seat walls hold the forecourt edges.
    for (a, b) in (((64.1, 23.8), (64.1, 40.5)), ((64.4, 40.2), (54.6, 40.2)),
                   ((33.2, 40.3), (24.8, 32.6)), ((24.8, 32.6), (33.1, 24.9)),
                   ((33.1, 24.9), (33.1, 19.5))):
        w = m.wall(a, b)
        w.box(w.length/2, PLAZA, w.length, .5, .8, BRICK, 0, top="cdb18e")
    m.box(60.2, 32.5, PLAZA, 5.2, 9.5, .55, BRICK, top=turf("6f8b52"), bottom=False)
    for x, y, h in ((60.3, 29.9, 5.8), (60, 35, 6.3)):
        m.tree(x, y, PLAZA+.55, h, "oak")
    for x, y in ((38.5, 25.5), (38.5, 37), (53.5, 25.5), (53.5, 37)):
        if m.detail:
            lamp(m, x, y, PLAZA, 4.2)
        m.light(x, y, PLAZA+4.2, 6, "ffdca4")
    if m.detail:
        for x, y in ((43.5, 21.8), (48.5, 22.3), (57.2, 21.8)):
            m.column(x, y, PLAZA, .62, .74, metal("9aa09e"), 10)
            m.column(x, y, PLAZA+.74, .05, 1.75, DARK, 5, cap=False)
            m.box(x, y, PLAZA+2.45, 2.3, 2.3, .09, metal("c3c8c6"), .4)
        for y in (29, 33):
            bench(m, 35.6, y, PLAZA, 2.4, pi/2)


def footbridge(m):
    """Walkway over 21st Street, stopping at the slanted wall across the road."""
    left, right, start = -24.6, -18.0, 61.4
    far0, far1 = 102.7, 109.2
    deck = [(left, start), (right, start), (right, far1), (left, far0)]
    m.prism(deck, 8.5, 9.7, STONE, cap=pavers("c5baa6"), bottom=True)
    for x, end in ((left+.18, far0), (right-.18, far1-.2)):
        m.box(x, (start+end)/2, 9.7, .36, end-start, 1.2, STONE, top=EDGE, bottom=False)
    m.box((left+right)/2, 91.5, 2, 4.2, 1.1, 6.5, STONE, top=False, bottom=False)
    door = m.wall((right, start), (left, start))
    door.panel(door.length/2, 9.7, 4.6, 2.9, curtain("4a5a60"), .06)
    if m.detail:
        for u in (1, 3.3, 5.6):
            door.box(u, 9.7, .13, .14, 2.9, DARK, .1)
    m.light((left+right)/2, 63.5, 12.4, 5, "ffd99a")
