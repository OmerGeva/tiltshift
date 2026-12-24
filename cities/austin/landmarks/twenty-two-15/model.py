"""Twenty Two 15 student residence · Austin, Texas."""
from art import (ashlar, brick, glass, leaf, lit, metal, pavers, rectangle, turf, warm)
from details import cafe, planter, shrub

PLACE = dict(name='Twenty Two 15', at=[-97.7445348, 30.2863087], angle=-4.8,
             group='building', view=[-1, 0, 9, 18.85, 48, 176], detail=60,
             replace=[[0, 0, 3, 3]], anchor=[0, -2, 29])

# Survey levels: ground, terrace over six floors, roof over eight.
W, E, S, N = -19., 16.9, -32.6, 28.
WEST, NORTH = -15.2, 24.2
FIRST, BASE, TERRACE, ROOF, PARAPET = 3.9, 10.02, 19.2, 25.65, 26.7
RISE = 3.06
LEVELS = [.75]+[FIRST+RISE*i+.72 for i in range(5)]+[TERRACE+.75, TERRACE+3.9]

BRICK = brick('965746')
STONE = ashlar('d9c7a5')
STUCCO = 'e6d7bd'
PALE = 'e9dfca'
FRAME = '3a3f42'
PANES = [glass('3d5359'), glass('465d61')]
ROOMS = [warm('4b5a58'), warm('56605a')]


def plan(west, north):
    """Building with a street court that widens behind its two wings."""
    return [(west, S), (E, S), (E, north), (west, north), (west, 3.), (-7.9, 3.),
            (-7.9, 9.3), (-.6, 9.3), (-.6, -14.6), (-7.9, -14.6), (-7.9, -8.2), (west, -8.2)]


def pane(m, w, side, bay, floor, s, z, width, height, out, frame=FRAME):
    """One sash. The same rooms are occupied at both levels of detail."""
    key = side*73856093 ^ (bay+1)*19349663 ^ (floor+1)*83492791
    key = ((key ^ key >> 13)*1274126177 & 0xffffffff) >> 7
    key %= 100
    fill = ROOMS[key % 2] if key < 21 else PANES[(bay+floor) % 2]
    if m.detail:
        w.panel(s, z-.1, width+.2, height+.2, frame, out)
        w.panel(s, z, width, height, fill, out+.03)
        w.panel(s, z+height*.5-.04, width, .08, frame, out+.055)
        if width > 1.9:
            w.panel(s, z, .1, height, frame, out+.055)
        w.panel(s, z-.24, width+.34, .15, PALE, out+.05)
    else:
        w.panel(s, z, width, height, fill, out+.03)


def grid(m, w, side, count, floors, *, wide=(), margin=.5, out=.05, skip=()):
    step = (w.length-2*margin)/count
    for j in range(count):
        for f in floors:
            if (j, f) in skip:
                continue
            pane(m, w, side, j, f, margin+(j+.5)*step, LEVELS[f],
                 2.35 if j in wide else 1.45, 1.82 if f else 2.05, out)


def street_wing(m, w, side):
    """Rio Grande front: a brick centre between pale stone and stucco bays."""
    n, step = 7, w.length/7
    ends = ((0, 2), (5, 7))
    for a, b in ends:
        c, width = (a+b)/2*step, (b-a)*step
        w.box(c, FIRST, width, .24, BASE-FIRST, STONE, .06, top=PALE)
    # Two shallow brick stacks frame the recessed middle column.
    w.box(3.5*step, BASE, 3*step, .2, TERRACE-BASE, BRICK, .1)
    for j in (2, 4):
        w.box((j+.5)*step, FIRST, step*.94, .5, TERRACE-FIRST+.45, BRICK, .27, top=PALE)
    for j in range(n):
        for f in range(6):
            grounded = f == 0
            if j in (2, 4):
                out = .57
            elif j == 3:
                out = .25 if f > 2 else .05
            else:
                out = .23 if f < 3 else .05
            pane(m, w, side, j, f, (j+.5)*step, LEVELS[f], 2.35 if j in (2, 4) else 1.4,
                 2.05 if grounded else 1.82, .06 if grounded else out)
    if m.detail:
        for f in range(1, 6):
            for j in (2, 4):
                w.panel((j+.5)*step, FIRST+RISE*f-.14, step*.94, .16, PALE, .55)


def awning(m, w, s, z, width):
    """Raked steel shade over a ground-floor window."""
    a, b = w.pt(s-width/2, z, 1.05), w.pt(s+width/2, z, 1.05)
    c, d = w.pt(s+width/2, z+.85, .1), w.pt(s-width/2, z+.85, .1)
    m.quad(a, b, c, d, metal('59636a'))
    m.quad(d, c, b, a, metal('414a50'))


def condensers(m, x, y, cols, rows):
    """Small split-system units, visible as grids across the white roof."""
    if not m.detail:
        m.box(x, y, ROOF, cols*1.5-.6, rows*1.6-.7, .75, 'b9bcba', bottom=False)
        return
    for i in range(cols):
        for j in range(rows):
            u, v = x+(i-(cols-1)/2)*1.5, y+(j-(rows-1)/2)*1.6
            m.box(u, v, ROOF+.08, .86, .86, .82, 'a9afae', top='7c8587', bottom=False)


def court(m):
    """Paved residents' court between the wings, with a blue sail and planting."""
    with m.drape():
        m.cap([(W+.1, -8.2), (-7.9, -8.2), (-7.9, -14.6), (-.6, -14.6), (-.6, 9.3),
               (-7.9, 9.3), (-7.9, 3.), (W+.1, 3.)], .13, pavers('d8cbb6'))
        # Curving dark paving leads from the gate to the seating circle.
        path = [(W+.1, -2.1), (-16.2, -2.2), (-13.2, -2.7), (-10.3, -3.9), (-7.6, -5.8), (-5.4, -8.)]
        if m.detail:
            for (x, y), (u, v) in zip(path, path[1:]):
                m.quad((x, y-.55, .18), (u, v-.55, .18), (u, v+.55, .18), (x, y+.55, .18),
                       pavers('87898a'))
            for y in (-13.2, 7.9):
                m.cap(rectangle(-4.2, y, 6.6, 1.8), .19, turf('6d8d50'))
    for x, y in ((-13.4, .55), (-12.2, -5.9)):
        m.box(x, y, -.2, 3.7, 1.45, .82, '8d8072', top=leaf('5f8646'))
        m.tree(x, y, .5, 4.1, 'oak')
    # Four-point shade sail. Opposite corners are lifted.
    p = [(-6.7, -6.0, 3.1), (-1.5, -5.7, 4.1), (-1.6, .2, 3.1), (-6.6, .4, 4.1)]
    c = (-4.1, -2.8, 3.35)
    for a, b in zip(p, p[1:]+p[:1]):
        m.tri(a, b, c, '6f9cb9')
        m.tri(b, a, c, '587f9a')
    for x, y, z in p:
        m.column(x, y, -.2, .075, z+.2, '596267', 6)
    m.light(-4.1, -2.8, 2.8, 7, 'ffc07a', True)
    # Slatted steel screen and gate along the sidewalk.
    for a, b in ((-8.1, -3.55), (-1.55, 2.9)):
        m.box(W+.35, (a+b)/2, -.2, .14, b-a, 2.15, metal('65574a'))
    if m.detail:
        m.box(W+.35, -2.55, -.1, .08, 1.8, 1.95, metal('383d40'))
        for y in (-7.4, -5.9, -4.4, -.8, .7, 2.2):
            m.box(W+.22, y, -.2, .15, .16, 2.55, metal('4c443d'))
        # Timber outdoor lounge under open rafters.
        m.box(-11.5, 2.2, -.1, 4.6, 1.2, 2.75, 'bb8a5b')
        for i in range(8):
            m.box(-13.6+i*.6, 1.85, 2.65, .13, 2., .16, 'a77549')
        for x, y in ((-3.2, -10.7), (-5.6, 5.4)):
            cafe(m, x, y, .13, umbrella=None)
        for x, y in ((-6.4, -13.2), (-4.2, -13.2), (-2., -13.2), (-6.4, 7.9), (-4.2, 7.9), (-2., 7.9)):
            shrub(m, x, y, .15, .62, '557b45', 7)


def garden(m):
    """Narrow southern lawn beside the neighbouring property."""
    with m.drape():
        m.cap(rectangle(-6.5, -34.15, 25, 2.7), .14, turf('719b4c'))
    if m.detail:
        for x in (-13, -4.6):
            cafe(m, x, -34.1, .15, umbrella='c96450', chair='454b4e')
    m.wire((-19, -35.45, 1.25), (6, -35.45, 1.25), .05, '383d40')
    m.wire((-19, -35.45, .55), (6, -35.45, .55), .04, '383d40')


def entrance(m, w):
    """Recess and steel canopy near the west end of the 23rd Street front."""
    s = w.length-5.4
    w.panel(s, .05, 4.5, 3.05, '4a3b33', .07)
    w.panel(s, .12, 2.5, 2.6, lit('ffc075'), .1)
    if m.detail:
        for d in (-1.25, 0, 1.25):
            w.panel(s+d, .1, .12, 2.7, FRAME, .13)
        w.panel(s, 2.15, 2.5, .1, FRAME, .13)
    for d in (-2.7, 2.7):
        w.box(s+d, -1, .95, .7, 4.75, BRICK, .3, top=PALE)
    w.box(s, 3.3, 6.7, 2.1, .62, metal('a2a6a4'), 1.1, top='777f80')
    m.light(*w.pt(s, 2.9, 1.2), 7, 'ffb969', True)
    if m.detail:
        for d in (-2.5, 2.5):
            m.beam(w.pt(s+d, 3.9, 1.9), w.pt(s+d, 5.6, .1), .05, metal('8b9192'), 4)
        for d in (4.5, 6.4):
            x, y = w.xy(s-d, 1.25)
            planter(m, x, y, 0, .62, 'aaa398', '668755')


def build(m):
    low, high = plan(W, N), plan(WEST, NORTH)
    m.prism(low, -2.2, BASE, BRICK, cap=False)
    m.prism(low, BASE, TERRACE, STUCCO, cap=False)
    m.prism(high, TERRACE, ROOF, STUCCO, cap='d6d8d3')
    # Uncovered terrace strip follows the street sides of the sixth-floor roof.
    m.cap([(W, 3.), (WEST, 3.), (WEST, NORTH), (E, NORTH), (E, N), (W, N)], TERRACE, 'd3d1c9')
    m.cap([(W, S), (WEST, S), (WEST, -8.2), (W, -8.2)], TERRACE, 'd3d1c9')

    walls, upper = m.walls(low), m.walls(high)
    for i, w in enumerate(upper):
        w.box(w.length/2, ROOF, w.length, .3, PARAPET-ROOF, STUCCO, -.15, top='f0ede4')
    for i in (2, 3, 11):
        w = walls[i]
        w.box(w.length/2, TERRACE, w.length, .3, .36, PALE, -.15)

    # Rio Grande wings, then the longer dressed and quieter rear walls.
    street_wing(m, walls[3], 3)
    street_wing(m, walls[11], 11)
    for i in (3, 11):
        grid(m, upper[i], i+20, 5, (6, 7), wide=(0, 2, 4))
    north, south, east = walls[2], walls[0], walls[1]
    count = 10
    step = (north.length-1)/count
    for j in (1, 4, 7):
        north.box(.5+(j+.5)*step, BASE, step*1.02, .3, TERRACE-BASE+.36, BRICK, .15, top=PALE)
    for j in range(count):
        for f in range(6):
            if f == 0 and j in (0, 1, 8, 9):
                continue
            stack = j in (1, 4, 7)
            pane(m, north, 2, j, f, .5+(j+.5)*step, LEVELS[f], 2.2 if stack else 1.45,
                 1.82 if f else 2.05, .33 if stack and f > 2 else .05)
    # Garage portal at the low east end.
    north.panel(.5+step, -.4, 5.5, 3.2, '353b3f', .07)
    if m.detail:
        north.panel(.5+step, 2.8, 5.9, .3, PALE, .1)
        for j in range(2, 8):
            awning(m, north, .5+(j+.5)*step, 2.95, 2.)
    grid(m, upper[2], 22, 9, (6, 7), wide=(1, 4, 7))
    entrance(m, north)

    n = 9
    step = (south.length-1)/n
    for j in (1, 4, 7):
        south.box(.5+(j+.5)*step, -1, step, .2, BASE+1, STONE, .08)
    for j in range(n):
        for f in range(6):
            pane(m, south, 0, j, f, .5+(j+.5)*step, LEVELS[f], 1.45, 1.82,
                 .23 if j in (1, 4, 7) and f < 3 else .05)
    grid(m, upper[0], 0, 8, (6, 7))
    grid(m, east, 1, 15, range(6), wide=(2, 7, 12))
    grid(m, upper[1], 1, 14, (6, 7), wide=(2, 7, 12))
    # Court walls remain flush for all eight floors.
    grid(m, walls[4], 4, 2, range(6))
    grid(m, walls[10], 10, 2, range(6))
    grid(m, upper[4], 4, 2, (6, 7))
    grid(m, upper[10], 10, 2, (6, 7))
    for i in (5, 6, 8, 9):
        grid(m, walls[i], i, 2, range(8), margin=.3)
    grid(m, walls[7], 7, 6, range(8), wide=(2, 3), skip=((2, 0), (3, 0)))
    walls[7].panel(walls[7].length/2, .1, 5.7, 2.75, warm('77684f'), .07)
    walls[7].box(walls[7].length/2, 3.05, 6.4, 1.3, .25, metal('8d9594'), .65)

    # Horizontal courses tie the brick, stone and stucco pieces together.
    for i, w in enumerate(walls):
        if i not in (3, 11):
            w.panel(w.length/2, BASE-.16, w.length, .32, PALE, .045)
        if m.detail:
            w.panel(w.length/2, -.5, w.length, 1.05, 'cfc0a5', .04)
            w.panel(w.length/2, FIRST-.2, w.length, .2, PALE, .045)
            w.panel(w.length/2, FIRST+RISE-.12, w.length, .14, 'd0b699', .04)
    for w in upper:
        w.panel(w.length/2, PARAPET-.3, w.length, .3, 'f4eee1', .06)

    # Lift housing and the surveyed clusters of small rooftop units.
    m.box(13.35, 2.6, ROOF, 6.2, 4.5, 2.45, 'd5d2c7', top='e2e2dc', bottom=False)
    if m.detail:
        m.box(10.2, 2.6, ROOF, .1, 1., 2.05, '6d7473')
    for x, y, c, r in ((-5.5, 16.2, 2, 2), (-1.5, 15.3, 2, 2), (4., 16.7, 3, 3), (11.4, 17., 3, 3),
                       (5., 10.8, 3, 2), (10.4, 7.6, 2, 3), (3.8, -10.2, 2, 4), (11.6, -9.6, 2, 4),
                       (4.2, -16., 3, 2), (-7.6, -17.2, 2, 2), (-7.2, -25.8, 3, 4),
                       (2.8, -26., 2, 4), (11., -28.2, 3, 3)):
        condensers(m, x, y, c, r)
    court(m)
    garden(m)
    # Young street trees at the positions of low laser returns.
    for i, y in enumerate((23.5, 16.2, 9.8, -.6, -6.4, -14.2, -20.4, -28.4)):
        m.tree(-21.6, y, 0, 4.4+(i*5 % 4)*.35, 'oak')
    for i, x in enumerate((-8., .8, 9.8)):
        m.tree(x, 33.7, 0, 4.7+i*.3, 'oak')
