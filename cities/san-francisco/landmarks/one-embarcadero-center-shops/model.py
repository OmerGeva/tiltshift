"""One Embarcadero Center Shops: two blocks around a sunken court, wrapped in
concrete trellises, with the footbridge over Battery Street.

Local metres, 9.3 degrees off the compass. Heights start at the street, 3.8 m
in the survey. See source.json for measurements and estimates.
"""
from hashlib import blake2s
from art import glass, leaf, metal, warm, window

PLACE = {'name': 'One Embarcadero Center Shops',
 'at': [-122.3997276, 37.7948468],
 'angle': 9.3,
 'group': 'building',
 'view': [-4, 1, 7, 19.0, 55, 140],
 'detail': 54,
 'replace': [[[-65.7, -23.2], [-37.0, -23.2], [-36.6, -18.0], [-9.0, -18.2], [-5.3, -17.8],
              [-4.6, -15.8], [43.9, -15.1], [43.9, 20.2], [11.2, 20.2], [11.0, 10.3], [8.0, 10.3],
              [8.0, 16.0], [-0.2, 16.0], [-0.2, 18.8], [-2.6, 18.8], [-2.6, 11.5], [-4.9, 11.5],
              [-4.9, 14.4], [-37.7, 14.4], [-37.7, -16.5], [-65.7, -16.5]],
             [[4.9, 16.4], [7.9, 16.4], [7.9, 39.9], [4.9, 39.9]]]}

CONCRETE = 'a8a398'
SHADED = '8f8a80'
PANEL = 'd2c6bf'
JOINT = 'b3a69f'
MAUVE = '8d7b76'
ROOF = 'd8d7d1'
DECK = 'bdb6aa'
COPPER = metal('9c6b49')
PANE = glass('34444b')
FRAME = metal('4b4a47')
LOUVER = metal('747a7c')
PLANTS = [leaf('5f7a48'), leaf('6d8650'), leaf('526d43')]

SOFFIT, TERRACE, LEDGE = 3.4, 7.2, 7.95
UNDER, TRELLIS, TOP, RIM = 10.3, 11.2, 16.3, 16.65


def pick(*key):
    return blake2s(repr(key).encode(), digest_size=2).digest()[0]


def slab(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, 0, top, bottom)


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def shopfront(m, a, b, key):
    """Recessed street glazing in bays of about 3.9 m, under a copper fascia."""
    w = m.wall(a, b)
    n = max(1, round(w.length/3.9))
    step = w.length/n
    w.panel(w.length/2, 2.95, w.length, SOFFIT-2.95, COPPER, .12)
    for i in range(n):
        s = (i+.5)*step
        tone = pick(key, i)
        if tone < 85:
            w.panel(s, .3, step-.75, 2.55, warm('f0c68e') if tone < 40 else window('d9b98a'), .07)
        if m.detail:
            w.box(i*step, 0, .5, .45, 2.95, CONCRETE, .2)
            w.panel(s, .3, .08, 2.55, FRAME, .11)
            w.panel(s, .02, step-.5, .26, FRAME, .1)


def display(m, a, b, s, width=6.0):
    """One of the few large windows in the blank concrete second floor."""
    w = m.wall(a, b)
    w.panel(s, 4.1, width, 2.45, PANE, .06)
    w.panel(s-width*.31, 4.25, width*.3, 2.15, window('b99f79'), .1)
    if m.detail:
        w.box(s, 3.9, width+.3, .22, .2, CONCRETE, .11)
        for t in (-1/6, 1/6):
            w.panel(s+t*width, 4.1, .07, 2.45, FRAME, .13)


def planting(m, x0, y0, x1, y1, key):
    """Concrete ledge with uneven greenery, level with the third floor."""
    slab(m, x0, y0, x1, y1, TERRACE, LEDGE, CONCRETE)
    along_x = x1-x0 > y1-y0
    length = max(x1-x0, y1-y0)
    n = max(2, round(length/(1.55 if m.detail else 6.5)))
    for i in range(n):
        tone = pick(key, i)
        c, w = (i+.5)*length/n, length/n*(.72+.2*(tone % 3)/2)
        h = .28+.5*tone/255
        if along_x:
            m.box(x0+c, (y0+y1)/2, LEDGE, w, .95, h, PLANTS[tone % 3], bottom=False)
        else:
            m.box((x0+x1)/2, y0+c, LEDGE, .95, w, h, PLANTS[tone % 3], bottom=False)


def rafters(m, lo, hi, inner, outer, along_x):
    """Alternating wide and narrow trellis beams between a wall and the edge beam."""
    n = round((hi-lo)/1.55)
    for i in range(n):
        c = lo+(i+.5)*(hi-lo)/n
        w = 1.0 if i % 2 else .62
        a, b = sorted((inner, outer))
        q = (c-w/2, a, c+w/2, b) if along_x else (a, c-w/2, b, c+w/2)
        if m.detail:
            slab(m, *q, UNDER+.1, TRELLIS, CONCRETE, bottom=True)
        else:
            m.cap(ring(*q), TRELLIS, CONCRETE)


def edge_beams(m, *parts):
    for q in parts:
        slab(m, *q, UNDER, TRELLIS, CONCRETE, bottom=True)


def block(m, x0, y0, x1, y1, plant):
    """Upper floor: dark wall behind the trellis, pale panels and a low rim above."""
    plan = ring(x0, y0, x1, y1)
    m.sides(plan, TERRACE, plan, TRELLIS, MAUVE)
    m.sides(plan, TRELLIS, plan, RIM, PANEL)
    inside = ring(x0+.35, y0+.35, x1-.35, y1-.35)
    m.cap(plan, RIM, PANEL, [inside])
    m.sides(inside[::-1], TOP, inside[::-1], RIM, JOINT)
    m.cap(inside, TOP, ROOF)
    a, b, c, d = plant
    slab(m, a, b, c, d, TOP, 18.75, LOUVER, metal('868c8e'))
    if not m.detail:
        return
    for w in m.walls(plan):
        n = round(w.length/2.5)
        for i in range(1, n):
            w.panel(i*w.length/n, TRELLIS+.02, .07, RIM-TRELLIS-.06, JOINT, .04)
        for z in (13.0, 14.85):
            w.panel(w.length/2, z, w.length, .07, JOINT, .05)
    for i in range(1, 6):  # plant louvers and roof seams
        y = b+(d-b)*i/6
        slab(m, a+.25, y-.12, c-.25, y+.12, 18.75, 18.9, metal('5f6567'))
    for i in range(3):
        x = x0+8 if a > (x0+x1)/2 else x1-8
        m.column(x, y0+(y1-y0)*(i+.5)/3, TOP, .35, .4, metal('777c7d'), 8)


def steps(m, x0, x1, y0, y1, z0, z1, base):
    """Solid stair flight running along X."""
    n = 7 if m.detail else 3
    for i in range(n):
        a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        slab(m, min(a, b), y0, max(a, b), y1, base, z0+(z1-z0)*(i+1)/n, SHADED, DECK)


def court(m):
    """Sunken planted court. The two sculpture columns that stand here are left out."""
    x0, y0, x1, y1 = -1.5, -9.7, 7.6, 2.5
    m.cap(ring(x0, y0, x1, y1), .15, 'a59682')
    for a, b, c, d in ((-.9, -8.9, 2.4, -6.6), (-.9, -.6, 2.9, 1.7), (4.6, -1.8, 7.0, 1.7),
                       (5.4, -8.9, 7.0, -4.4), (-.9, -5.4, .3, -2.0)):
        slab(m, a, b, c, d, .15, .75, CONCRETE)
        slab(m, a+.2, b+.2, c-.2, d-.2, .75, 1.35, PLANTS[pick(a) % 3])
    for x, y, h in ((.7, .5, 5.6), (5.8, .1, 5.0), (6.1, -7.2, 4.6), (.5, -7.8, 5.2)):
        m.tree(x, y, .8, h, 'Ficus')
    m.light(3, -3.6, 1.6, 6, 'ffc98a')


def bridge(m):
    """Pedestrian deck over Battery Street with parapets and eight sunshades."""
    slab(m, -65.8, -23.8, -34.5, -17.2, 5.45, 6.4, CONCRETE, DECK, True)
    for y0, y1 in ((-23.8, -23.4), (-17.6, -17.2)):
        slab(m, -65.8, y0, -38.1, y1, 6.4, 7.45, CONCRETE)
    slab(m, -36.6, -22.9, -35.4, -18.1, 0, 5.45, SHADED)
    teal = '3f8a86'
    for x in (-54.3, -51.0, -47.6, -44.2):
        for y in (-22.0, -18.9):
            m.column(x, y, 8.15, 1.5, .4, teal, 4, upper=.25, phase=.7854)
            if m.detail:
                m.column(x, y, 6.4, .05, 1.75, FRAME, 5, cap=False)
                m.column(x, y, 7.1, .45, .06, 'c9c4b8', 8)


def clay_bridge(m):
    """Narrow footbridge from the podium deck to the raised plaza across Clay Street."""
    slab(m, 4.4, 17.2, 8.1, 40.1, 6.2, TERRACE, CONCRETE, DECK, True)
    for x0, x1 in ((4.4, 5.05), (7.45, 8.1)):
        slab(m, x0, 17.2, x1, 40.1, TERRACE, 8.3, CONCRETE)


def build(m):
    # Street floor, set back below the concrete.
    west = ring(-35.9, -14.0, -6.0, 12.6)
    east = ring(12.2, -13.3, 41.6, 18.2)
    for plan in (west, east):
        m.sides(plan, -1, plan, SOFFIT, PANE)
    shopfront(m, (-35.9, 12.6), (-35.9, -14.0), 'battery')
    shopfront(m, (-6.0, 12.6), (-35.9, 12.6), 'clay west')
    shopfront(m, (41.6, 18.2), (12.2, 18.2), 'clay east')
    shopfront(m, (41.6, -13.3), (41.6, 18.2), 'front')

    # Board-marked second floor, open at the southwest corner.
    lower_west = [(-36.6, -14.7), (-34.9, -14.7), (-34.9, -15.3), (-6.0, -15.3), (-6.0, 13.3), (-36.6, 13.3)]
    lower_east = ring(12.2, -14.0, 42.3, 18.9)
    for plan in (lower_west, lower_east):
        m.sides(plan, SOFFIT, plan, TERRACE, CONCRETE)
        m.cap(plan, TERRACE, DECK)
    display(m, (-36.6, 13.3), (-36.6, -14.7), 7.2)
    display(m, (-6.0, 13.3), (-36.6, 13.3), 8.4)
    display(m, (42.3, 18.9), (12.2, 18.9), 21.6)
    display(m, (42.3, -14.0), (42.3, 18.9), 25.0)

    # Link between the blocks and the ledges stepping down into the court.
    hall, well, pit = ring(-6.0, -15.9, 12.2, 10.6), ring(-2.4, -10.3, 8.3, 3.4), ring(-1.5, -9.7, 7.6, 2.5)
    m.sides(hall, -1, hall, SOFFIT, PANE)
    m.sides(hall, SOFFIT, hall, 11.12, CONCRETE)
    m.cap(hall, 11.12, ROOF, [well])
    m.sides(well[::-1], LEDGE, well[::-1], 11.12, PANE)
    m.cap(well, LEDGE, DECK, [pit])
    m.sides(pit[::-1], SOFFIT, pit[::-1], LEDGE, CONCRETE)
    m.sides(pit[::-1], .15, pit[::-1], SOFFIT, PANE)
    for w in m.walls(well[::-1]):
        n = round(w.length/2.7)
        for i in range(n):
            s = (i+.5)*w.length/n
            if pick('well', round(w.length), i, round(w.a[0])) < 80:
                w.panel(s, 8.2, w.length/n-.3, 2.4, window('d5b688'), .05)
            if m.detail and i:
                w.panel(i*w.length/n, LEDGE, .16, 3.1, CONCRETE, .08)
    w = m.wall((8.2, 10.6), (-2.9, 10.6))  # shop glazing facing the Clay Street deck
    for i in range(4):
        s = (i+.5)*w.length/4
        w.panel(s, 7.45, w.length/4-.4, 2.8, window('d5b688') if i == 1 else PANE, .06)
    court(m)

    block(m, -34.9, -15.3, -7.8, 11.3, (-16.7, -10.7, -9.8, 6.7))
    block(m, 13.8, -12.5, 41.0, 17.3, (16.3, -7.0, 24.6, 11.7))
    slab(m, -7.8, -5.3, -3.4, -1.7, 11.12, 12.6, PANEL, ROOF)
    slab(m, 9.4, -5.3, 13.8, -1.7, 11.12, 12.6, PANEL, ROOF)
    slab(m, -8.4, -18.4, -5.1, -15.9, UNDER, 11.6, CONCRETE, bottom=True)

    planting(m, -36.6, -14.4, -34.9, 10.7, 'w')
    planting(m, -34.0, 11.6, -8.6, 13.3, 'nw')
    planting(m, 41.0, -11.7, 42.3, 16.4, 'e')
    planting(m, 13.9, 17.4, 40.2, 18.9, 'ne')

    # Trellis: continuous edge beams with open corners, rafters back to the walls.
    edge_beams(m, (-38.0, -18.4, -36.9, 14.65), (-36.9, 13.5, -4.7, 14.65), (-5.3, 10.6, -4.7, 13.5),
               (-36.9, -18.4, -8.4, -17.3),
               (42.8, -15.7, 43.95, 20.5), (10.8, 19.4, 42.8, 20.5), (10.8, 10.6, 12.1, 19.4),
               (12.2, -15.7, 42.8, -15.0))
    rafters(m, -14.5, 10.7, -34.9, -36.9, False)
    rafters(m, -34.1, -8.6, 11.3, 13.5, True)
    rafters(m, -34.1, -8.6, -15.3, -17.3, True)
    rafters(m, -11.7, 16.4, 41.0, 42.8, False)
    rafters(m, 13.9, 40.2, 17.3, 19.4, True)
    rafters(m, 13.9, 40.2, -12.5, -15.0, True)
    if m.detail:
        # Wall posts under the rafters on the three street fronts.
        for a, b, n in (((-34.9, 10.7), (-34.9, -14.5), 8), ((-8.6, 11.3), (-34.1, 11.3), 8),
                        ((41.0, -11.7), (41.0, 16.4), 9), ((40.2, 17.3), (13.9, 17.3), 8)):
            w = m.wall(a, b)
            for i in range(n+1):
                w.box(.2+i*(w.length-.4)/n, LEDGE, .3, .3, UNDER+.1-LEDGE, CONCRETE, .15)

    # Clay Street deck, its parapets, switchback stair and west stair walls.
    slab(m, -2.9, 10.6, 8.1, 17.2, 6.2, TERRACE, CONCRETE, DECK, True)
    slab(m, -2.4, 10.6, 7.6, 15.4, -1, 6.2, PANE)
    slab(m, -2.9, 16.9, 4.4, 17.2, TERRACE, 8.3, CONCRETE)
    slab(m, -2.9, 10.6, -2.6, 16.9, TERRACE, 8.3, CONCRETE)
    steps(m, 10.75, 8.1, 10.65, 12.6, 5.6, TERRACE, -1)
    steps(m, 8.3, 10.75, 13.7, 15.7, 3.9, 5.4, -1)
    slab(m, 8.1, 16.9, 10.8, 17.2, -1, 7.3, CONCRETE)
    slab(m, -3.0, 17.2, -2.7, 19.1, -1, 7.3, CONCRETE)
    slab(m, -2.7, 18.8, -.2, 19.1, -1, 7.3, CONCRETE)

    # Plain glowing drum at the Battery and Clay corner. No lettering.
    m.column(-36.4, 12.9, 0, 1.05, .35, SHADED, 12)
    m.column(-36.4, 12.9, .35, .95, 2.7, warm('f2c27a'), 12, cap=CONCRETE)
    bridge(m)
    clay_bridge(m)
