"""300 California Street. Local measurements in metres. See source.json.

+X runs along California Street towards Battery Street, +Y towards Halleck
Street. The two street fronts are a dark glass plane behind real piers, so the
vertical rhythm holds its depth at both detail levels.
"""
from art import ashlar, glass, metal, warm, window

W, E, S, N = -18.55, 18.4, -19.65, 17.9
PLACE = dict(name='300 California Street', at=[-122.4003484, 37.7934601], angle=9.44,
             group='building', view=[0, 0, 19, 18.9, 38, 326], detail=62,
             replace=[[[W, S], [E, S], [E, N], [W, N]]])

BASE, HEAD, ROOF, TOP = 6.9, 32.3, 33.2, 34.45
DEEP = .38                      # window plane behind the piers
FLOOR = 3.86                    # step between the surveyed fire escape landings
SLAB = 6.04                     # second floor. Seven office floors above the shops

STONE = 'a99f94'
SHADE = '9a9186'
GRANITE = ashlar('b7a097')
BRONZE = metal('4a423d')
PANE = glass('323a42')
SHOP = glass('46565f')
STEEL = metal('b9bdbd')
DARK = metal('57514f')
PLANT = 'd3d0c5'
ROOM = [window('75695a'), window('6f6a60'), window('7a6b56')]


def rhythm(length):
    """2 + 3 + 3 + 3 + 3 + 2 window strips. Returns strip and pier spans."""
    strip, slim, pier, wide = 1.25, .45, 1.1, 2.3
    used = 16*strip + 10*slim + 3*pier + 2*wide
    s = (length - used)/2
    strips, groups = [], []
    for i, count in enumerate((2, 3, 3, 3, 3, 2)):
        start = s
        for j in range(count):
            strips.append((s, s+strip))
            s += strip + (slim if j < count-1 else 0)
        groups.append((start, s))
        s += wide if i in (0, 4) else pier
    piers, s = [], 0
    for a, b in strips:
        piers.append((s, a))
        s = b
    return strips, piers + [(s, length)], groups


def occupied(face, floor, bay):
    """Sparse, repeatable room lights. The same rooms at both scales."""
    n = (bay*bay*31 + floor*floor*47 + face*71 + bay*floor*23 + floor*59 + bay*13) % 97
    return ROOM[n % 3] if n < 17 else None


def pier(m, w, a, b, z, top, out, paint, start=True, end=True):
    """Front and two returns. No hidden faces against the wall."""
    def face(p, q, u, v):
        m.quad(w.pt(p, z, u), w.pt(q, z, v), w.pt(q, top, v), w.pt(p, top, u), paint)
    face(a, b, out, out)
    if start:
        face(a, a, 0, out)
    if end:
        face(b, b, out, 0)


def street_front(m, w, side):
    L = w.length
    strips, piers, groups = rhythm(L)
    w.panel(L/2, BASE, L, HEAD-BASE, PANE, 0)
    # One spandrel band per floor passes behind all the piers.
    for f in range(1, 7):
        w.panel(L/2, SLAB + f*FLOOR - .4, L, 1.1, BRONZE, .05)
    for i, (a, b) in enumerate(piers):
        pier(m, w, a, b, BASE, HEAD, DEEP, STONE, i > 0, side == 0 or i < len(piers)-1)
    m.quad(w.pt(0, HEAD, DEEP), w.pt(L, HEAD, DEEP), w.pt(L, HEAD, 0), w.pt(0, HEAD, 0), SHADE)
    last = 7
    if side:
        # The eighth-floor louvre above the pair nearest Halleck Street.
        a, b = groups[-1]
        z = SLAB + 6*FLOOR - .4
        w.panel((a+b)/2, z, b-a, HEAD-z, STONE, DEEP)
        w.panel((a+b)/2, z+.8, b-a-.2, 2.1, DARK, DEEP+.04)
        if m.detail:
            for j in range(6):
                w.panel((a+b)/2, z+.95+j*.33, b-a-.3, .1, STEEL, DEEP+.07)
    for i, (a, b) in enumerate(strips):
        for f in range(last - (side and i > 13)):
            z = SLAB + f*FLOOR
            light = occupied(side, f, i)
            if light:
                w.panel((a+b)/2, z+.9, b-a-.1, 2.3, light, .05)
            if m.detail:
                w.panel((a+b)/2, z+2.45, b-a, .07, BRONZE, .08)
        if m.detail:
            w.panel((a+b)/2, BASE, .07, (SLAB+6*FLOOR-.4 if side and i > 13 else HEAD)-BASE, BRONZE, .1)
    # Granite ground floor. Openings follow the window groups above.
    glazed = .12
    face = DEEP + .1
    w.panel(L/2, 0, L, BASE, SHOP, glazed)
    lintel = 4.75
    end = L + (.05 if side else .1)  # close the granite at both Battery corners
    edges = [0] + [s for a, b in groups for s in (a-.25, b+.25)] + [end]
    for i in range(0, len(edges), 2):
        pier(m, w, edges[i], edges[i+1], -1, lintel, face, GRANITE,
             i > 0, side == 0 or i < len(edges)-2)
    pier(m, w, 0, end, lintel, BASE, face, GRANITE, False, side == 0)
    m.quad(w.pt(0, lintel, face), w.pt(0, lintel, 0), w.pt(L, lintel, 0), w.pt(end, lintel, face), GRANITE)
    m.quad(w.pt(0, BASE, face), w.pt(end, BASE, face), w.pt(L, BASE, 0), w.pt(0, BASE, 0), GRANITE)
    for i, (a, b) in enumerate(groups):
        a, b = a-.25, b+.25
        w.panel((a+b)/2, -1, b-a, 1.4, GRANITE, glazed+.06)
        # A few shop and lobby panes stay lit, with dark glass between them.
        for j in range(4):
            if (i*5 + j*3 + side*2) % 7 < 2:
                w.panel(a+(b-a)*(j+.5)/4, .55, (b-a)/4-.16, 2.95, warm('8a7659'), glazed+.05)
        if m.detail:
            w.panel((a+b)/2, 3.65, b-a, .12, STEEL, glazed+.09)
            for j in range(1, 4):
                w.panel(a+(b-a)*j/4, .4, .09, lintel-.4, STEEL, glazed+.1)
    return groups


def halleck(m):
    """Plain service front with punched windows. Walks from Battery west."""
    w = m.wall((E, N), (W, N))
    L = w.length
    w.panel(L/2, -1, L, HEAD+1, SHADE, 0)
    # The Battery Street treatment turns the corner for one bay.
    w.panel(2.8, -1, 5.8, BASE+1, GRANITE, .05)
    for s in (2.2, 3.9):
        w.panel(s, BASE, 1.25, SLAB+6*FLOOR-.4-BASE, PANE, .04)
    bays = [(7.4, 1.35), (9.1, 1.35), (12.9, 1.35), (14.6, 1.35), (18.1, .8),
            (21.3, 1.35), (23.0, 1.35), (26.2, 1.35), (27.9, 1.35), (30.5, .8),
            (33.6, 1.35), (35.2, 1.1)]
    for f in range(7):
        z = SLAB + f*FLOOR
        if 0 < f < 6:
            w.panel(3.05, z-.4, 2.95, 1.1, BRONZE, .08)
        elif f == 6:
            w.panel(3.05, z+.95, 2.95, 1.9, PANE, .04)
        for i, (s, width) in enumerate(bays):
            light = occupied(3, f, i)
            w.panel(s, z+.95, width, 1.95, light or PANE, .04)
            if m.detail:
                w.panel(s, z+1.88, width, .08, STONE, .07)
                w.panel(s, z+.82, width+.2, .13, STONE, .09)
        if m.detail:
            w.panel(L/2+2.85, z-.05, L-5.7, .1, STONE, .03) if f else None
    w.panel(3.0, .5, 2.7, 2.7, SHOP, .1)
    w.panel(33.9, 0, 4.4, 3.3, DARK, .05)
    if m.detail:
        for j in range(7):
            w.panel(33.9, .35+j*.42, 4.2, .05, SHADE, .08)
        for s in (14.2, 26.6):
            w.panel(s, 4.4, 3.2, .8, DARK, .05)


def parapet(m):
    outer = [(W, S), (E, S), (E, N), (W, N)]
    t = .42
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (W+t, N-t)]
    m.sides(outer, HEAD, outer, TOP-.16, STONE)
    m.sides(outer, TOP-.16, outer, TOP, DARK)
    m.cap(outer, TOP, '8b8580', [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, '77726d')
    m.cap(inner, ROOF, '55565a')


# x0, x1, y0, y1, bottom, top, paint. Extents and tops from lidar returns.
PLANTS = [
    (-14.5, -10.8, 14.75, 17.0, 33.4, 36.6, PLANT),
    (-14.5, -10.8, 13.0, 14.75, 33.4, 34.65, 'b8bbb8'),
    (-10.8, -9.5, 13.9, 16.9, 33.7, 37.4, 'b3b8b8'),
    (-9.5, -.5, 13.0, 17.4, 33.4, 38.0, PLANT),
    (-4.1, -1.5, 9.8, 12.5, 33.4, 35.0, 'b8bbb8'),
    (-1.5, .2, 6.35, 13.0, 34.0, 36.85, 'c2c5c2'),
    (-18.1, -11.8, 6.5, 9.2, 33.4, 38.4, 'c7c5bb'),
    (-11.2, -5.5, 7.0, 9.75, 34.0, 36.15, 'b7b9b4'),
    (-5.75, -.75, 3.1, 5.75, 33.4, 35.7, PLANT),
    (5.5, 11.9, 9.5, 12.3, 33.7, 36.7, PLANT),
    (5.7, 12.4, -5.0, -2.55, 33.7, 36.55, PLANT),
    (4.0, 6.7, 15.0, 16.25, 33.4, 35.9, 'b8bbb8'),
    (-11.2, -7.75, -13.0, -4.6, 33.4, 35.95, PLANT),
    (-7.75, -5.0, -12.2, -6.1, 33.4, 35.85, 'c9c7bd'),
    (-5.0, -3.0, -11.5, -9.2, 33.4, 35.6, 'b7bab8'),
    (-3.0, .2, -13.5, -10.75, 33.6, 36.05, 'b7b9b4'),
    (-11.2, -5.8, -16.0, -13.0, 33.4, 35.15, 'c2c5c2'),
    (-5.8, -1.5, -16.0, -13.0, 33.4, 34.6, 'b7bab8'),
]


def roofscape(m):
    house = '655c5d'
    for x0, x1, y0, y1, top in ((-18.5, -11.5, -13.75, -4.0, 40.2),
                                (-18.5, -11.4, -4.0, -.05, 37.2),
                                (-18.5, -14.2, -.05, 6.0, 35.45)):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, house, top='6f6a69', bottom=False)
    for x0, x1, y0, y1, low, top, paint in PLANTS:
        x, y = (x0+x1)/2, (y0+y1)/2
        m.box(x, y, low, x1-x0, y1-y0, top-low, paint, bottom=False)
        if m.detail and low > 33.5:
            for q in (y0+.35, y1-.35):
                m.box(x, q, ROOF, x1-x0-.3, .2, low-ROOF, DARK, bottom=False, top=False)
    if not m.detail:
        return
    # Cooling fans, two units of four by two and three by two.
    for cx, cy, nx, pitch, z in ((-8.35, 8.38, 4, 1.32, 36.15), (-1.4, -12.12, 3, 1.0, 36.05)):
        for i in range(nx):
            for j in (-.62, .62):
                x = cx+(i-(nx-1)/2)*pitch
                m.column(x, cy+j, z, .46, .1, DARK, 10)
    # Louvres and a door on the machine rooms, facing the open roof.
    e = m.wall((-11.5, -13.75), (-11.5, -4.0))
    e.panel(1.6, 37.7, 1.6, 1.3, '39383a', .04)
    e.panel(4.6, 37.6, 1.7, 1.4, PANE, .04)
    e.panel(7.9, 37.25, 1.05, 2.2, '9c9890', .04)
    e = m.wall((-14.2, -.05), (-14.2, 6.0))
    e.panel(3.0, 33.9, 1.8, 1.0, '39383a', .04)
    # Seams and access doors on the pale air handlers.
    for x0, x1, y0, y1, low, top, paint in PLANTS:
        if top > 35.5 and x1-x0 > 3.3:
            w = m.wall((x0, y0), (x1, y0))
            for i in range(1, 4):
                w.panel(w.length*i/4, low+.15, .07, top-low-.3, '8d8d86', .03)
    # Worn timber walkways.
    m.box(1.6, 3.0, ROOF, .85, 17.6, .1, '6d5647', bottom=False)
    m.box(-6.4, .9, ROOF, 15.1, .85, .1, '6d5647', bottom=False)
    # Pale flashing around capped column stubs. Spacing is interpreted.
    for x, y in ((4.2, 6.0), (4.2, 0.0), (4.2, -7.6), (9.2, 3.0), (9.2, -8.5),
                 (-1.8, -2.2), (-1.8, -8.8), (14.2, 6.2), (14.2, -8.6)):
        m.box(x, y, ROOF, 1.25, 1.25, .16, 'dcdcd6', bottom=False)
        m.box(x, y, ROOF+.16, .45, .45, .25, '86857f', bottom=False)
    for path in ([(.1, 6.9), (9.0, 6.9), (9.0, 9.6)], [(-5.1, -6.6), (9.0, -6.6), (9.0, -4.9)]):
        m.rail([(x, y, 33.62) for x, y in path], .11, STEEL, 5)


def fire_escape(m):
    """Battery Street. Landing heights and extent from lidar."""
    x, y0, y1 = E+.58, -8.2, -3.2
    iron = 'c0b7aa'
    levels = [BASE+.15] + [SLAB+f*FLOOR+.15 for f in range(1, 7)]
    rod = m.wire
    for i, z in enumerate(levels):
        m.box(x, (y0+y1)/2, z, 1.1, y1-y0, .1, iron)
        for q in (.55, 1.05):
            pts = [(E, y0, z+q), (x+.53, y0, z+q), (x+.53, y1, z+q), (E, y1, z+q)]
            for a, b in zip(pts, pts[1:]):
                rod(a, b, .035, iron)
        if m.detail:
            for j in range(6):
                y = y0+(y1-y0)*j/5
                rod((x+.53, y, z), (x+.53, y, z+1.05), .025, iron)
        if i:
            low = levels[i-1]+.1
            a, b = (y0+.7, y1-.9) if i % 2 else (y1-.7, y0+.9)
            for u in (-.05, .42):
                m.beam((x+u, a, low), (x+u, b, z), .06, iron, 4)
            if m.detail:
                for j in range(1, 9):
                    y, h = a+(b-a)*j/9, low+(z-low)*j/9
                    m.box(x+.18, y, h, .46, .24, .04, iron)
    # Gooseneck ladder over the parapet.
    for y in (y0+.4, y0+.85):
        rod((E+.25, y, 29.4), (E+.25, y, 35.3), .04, iron)
        rod((E+.25, y, 35.3), (E-.6, y, 35.3), .04, iron)


def entrance(m):
    # The flat metal canopy is a clear shelf in the lidar at 5.15 m.
    m.box(-10.25, S-.62, 4.93, 8.3, 1.06, .22, STEEL)
    if m.detail:
        w = m.wall((W, S+DEEP), (E, S+DEEP))
        s = -8.7-W
        w.panel(s, .4, 2.0, 2.6, glass('62747b'), .24)
        for d in (-1.02, 0, 1.02):
            w.panel(s+d, .4, .1, 2.7, STEEL, .27)


def build(m):
    street_front(m, m.wall((W, S+DEEP), (E, S+DEEP)), 0)
    street_front(m, m.wall((E-DEEP, S+DEEP), (E-DEEP, N)), 1)
    halleck(m)
    m.wall((W, N), (W, S)).panel((N-S)/2, -1, N-S, HEAD+1, SHADE, 0)
    parapet(m)
    roofscape(m)
    entrance(m)
    fire_escape(m)
