"""447 Sutter Street, 1916. Local metres, +Y faces Sutter Street. See source.json."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

FOOTPRINT = [(6.96, 19.67), (-7.32, 19.67), (-6.99, 6.02), (-5.04, 6.03), (-5.02, -15.16),
             (-7.14, -15.17), (-7.13, -20.97), (6.75, -20.97), (6.73, -15.06), (5.48, -15.05),
             (5.42, 6.17), (6.98, 6.14)]
PLACE = dict(name='447 Sutter Street', at=[-122.40797, 37.7890465], angle=8.916,
             group='building', view=[0, 13, 21, 20.12, 49, 219], detail=48,
             replace=[[list(p) for p in FOOTPRINT]])

FRONT = 19.32                    # Wall plane behind the piers
ROOF, TOP, REAR = 33.65, 34.8, 31.1
BAYS = (2.93, 7.14, 11.35)       # Distance along the front from its east corner
FIRST, STEP = 9.95, 3.68         # Floor three, then storey height
# (bay, light) by storey. Occupied rooms stay the same at both levels of detail.
LIT = {2: {(0, 1)}, 3: {(2, 0), (2, 1)}, 4: {(0, 0)}, 5: {(1, 1)}, 6: {(2, 1)}, 7: {(0, 0), (0, 1)}, 8: {(1, 0)}}

BRICK, STUCCO = brick('a98b6b'), 'dfdacd'
CREAM, SHADE = ashlar('ebdcbb'), ashlar('d0bc95')
IRON, PANE = metal('34373a'), glass('3c4b55')
MEMBRANE, COPING = 'a3a6a5', 'c9c6bb'


def shell(m):
    front = [(6.96, 6.14), (6.96, FRONT), (-7.32, FRONT), (-7.0, 6.02)]
    rear = [(-5.04, 6.03), (-5.02, -15.16), (-7.14, -15.17), (-7.13, -20.97),
            (6.75, -20.97), (6.73, -15.06), (5.48, -15.05), (5.42, 6.1)]
    for i, (a, b) in enumerate(zip(front, front[1:]+front[:1])):
        m.quad((*a, -2), (*b, -2), (*b, ROOF), (*a, ROOF), BRICK if i == 1 else STUCCO)
    m.cap(front, ROOF, MEMBRANE)
    for a, b in zip(rear, rear[1:]):
        m.quad((*a, -2), (*b, -2), (*b, REAR), (*a, REAR), STUCCO)
    m.cap(rear, REAR, 'b0b3b1')
    # Parapets sit inside the wall line.
    for a, b, z, h in ((front[0], front[1], ROOF, 1.05), (front[2], front[3], ROOF, 1.05),
                       ((-6.75, 6.03), (6.71, 6.14), ROOF, .5),
                       ((-5.03, 6.0), (-5.02, -11.9), REAR, .85),
                       ((1.05, -20.97), (6.75, -20.97), REAR, 1.35),
                       ((6.75, -20.7), (6.73, -15.06), REAR, 1.35),
                       ((5.48, -15.05), (5.42, 6.0), REAR, .85)):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .25, h, STUCCO, -.125, top=COPING)
    # Rear penthouse
    m.prism([(-7.13, -20.97), (1, -20.97), (1, -11.9), (-5.02, -11.9), (-5.02, -15.16), (-7.14, -15.17)],
            REAR, 34.1, STUCCO, MEMBRANE)


def roof(m):
    m.box(.3, 11.6, ROOF, 6.6, 5, .75, 'b4b5b0', bottom=False)
    m.box(-5.9, 11.7, ROOF, 1.9, 4.6, 2, STUCCO, top=COPING, bottom=False)
    m.box(-3.9, 15.7, ROOF, 1.1, 1.1, .4, IRON, bottom=False)
    m.box(-3.9, 8, ROOF, 1.1, 1.1, .4, IRON, bottom=False)
    m.box(1.7, -15.8, REAR, 1.3, 2.7, 1.1, 'b8b6ad', bottom=False)
    # Planting on the back terrace
    m.box(5.9, -18, REAR, .7, 4.6, 1.15, '62734b', bottom=False)
    m.box(3.7, -20.2, REAR, 3.4, .7, 1.1, '6d7a50', bottom=False)
    # Roof flagpole, with plain colour bands
    x, y = -.4, 17.5
    m.column(x, y, ROOF, .3, .6, COPING, 8)
    m.column(x, y, ROOF+.6, .11, 48.4-ROOF-.6, metal('d5d5cf'), 6, .06)
    flag(m, (x+.1, y, 46.1), (2.6, .5), 1.7, ('b93338', '2f55a0'))
    if m.detail:
        m.dome(x, y, 48.3, .14, .16, metal('d8bd6d'), 6, 2)
        for u, v in ((2, 9.8), (-1.5, 13.3)):
            m.column(u, v, ROOF+.75, .22, .5, metal('8d9191'), 8)
        for u, v in ((-2.6, -3), (2.7, 1.5), (3.2, -7)):
            m.column(u, v, REAR, .16, .6, metal('8d9191'), 6)


def flag(m, p, run, h, colors):
    x, y, z = p
    a, b = (x, y), (x+run[0], y+run[1])
    for i, c in enumerate(colors):
        lo, hi = z+h*i/2, z+h*(i+1)/2
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), c)
        m.quad((*b, lo), (*a, lo), (*a, hi), (*b, hi), c)
    if m.detail:
        for s in (1, -1):
            q = [(x, y-.03*s, z), (x+run[0]*.38, y+run[1]*.38-.03*s, z+h/2), (x, y-.03*s, z+h)]
            m.tri(*(q if s > 0 else q[::-1]), 'ece9df')


def ring(w, s, z, inner, outer, tint, out, n):
    """A half-round face around an arched opening."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        at = lambda r, t: w.pt(s+r*cos(t), z+r*sin(t), out)
        m = w.model
        m.quad(at(inner, a), at(outer, a), at(outer, b), at(inner, b), tint)
        m.quad(at(outer, a), w.pt(s+outer*cos(a), z+outer*sin(a), 0),
               w.pt(s+outer*cos(b), z+outer*sin(b), 0), at(outer, b), tint)


def shopfront(m, w):
    w.box(w.length/2, -2, w.length, .3, 2.45, SHADE, .15)
    for s, wide, light in ((2.75, 4.1, True), (11.53, 4.1, False)):
        w.panel(s, .45, wide, 3.2, warm('c99a62') if light else PANE, .05)
        w.panel(s, 3.85, wide, 1.5, PANE, .05)
        w.box(s, 3.62, wide, .24, .26, IRON, .12)
        if m.detail:
            for i in range(4):
                w.box(s+wide*(i/3-.5), .45, .1, .16, 4.9, IRON, .13)
    # The arched iron entrance in the middle bay
    c = 7.14
    w.panel(c, .45, 3.3, 4.9, IRON, .05)
    w.panel(c, .45, 1.9, 2.55, warm('d6a567'), .1)
    n = 12 if m.detail else 6
    ring(w, c, 3.55, 1.25, 1.58, metal('45494b'), .26, n)
    w.arch(c, 3.55, 1.6, .8, PANE, .1, n)
    w.box(c, 3.1, 3.3, .3, .35, metal('45494b'), .15)
    for s in (.4, 5.12, 9.16, 13.88):
        w.box(s, .45, .5 if 1 < s < 13 else .75, .4, 4.95, IRON if 1 < s < 13 else CREAM, .2)
    if m.detail:
        for i in range(5):
            t = pi*(i+.5)/5
            w.box(c+1.03*cos(t), 3.55+1.03*sin(t)-.13, .26, .1, .26, metal('5a5e5f'), .13)
    w.box(w.length/2, 5.4, w.length, .4, .75, CREAM, .2)
    w.box(w.length/2, 6.15, w.length+.1, .62, .2, CREAM, .31)


def storeys(m, w):
    L = w.length

    def pair(s, z, h, floor, bay, wide=1.32):
        for k in (0, 1):
            on = (bay, k) in LIT[floor]
            w.panel(s+(k-.5)*1.52, z, wide, h, window('687177') if on else PANE, .05)
            if m.detail:
                w.box(s+(k-.5)*1.52, z+h*.5, wide, .06, .07, IRON, .08)
        if m.detail:
            for u in (-1.52, 0, 1.52):
                m.column(*w.xy(s+u, .13), z, .1, h-.2, CREAM, 6, cap=False)
                w.box(s+u, z+h-.22, .3, .26, .22, CREAM, .13)
        else:
            w.panel(s, z, .2, h, CREAM, .07)

    # Second storey between two belts
    for b, s in enumerate(BAYS):
        pair(s, 6.55, 2.5, 2, b)
    w.box(L/2, 9.15, L, .36, .42, CREAM, .18)
    w.box(L/2, 9.57, L+.1, .56, .2, CREAM, .28)
    # Five storeys of paired windows with ornamental spandrels
    top = FIRST+5*STEP
    for row in range(5):
        z = FIRST+row*STEP
        for b, s in enumerate(BAYS):
            pair(s, z+.95, 2.4, row+3, b)
            w.box(s, z-.1, 3.2, .16, .93, SHADE, .08)
            if m.detail:
                w.box(s, z+.83, 3.24, .3, .11, CREAM, .15)
                for u in (-1.05, -.35, .35, 1.05):
                    w.box(s+u, z+.16, .42, .07, .42, CREAM, .19)
    # Terracotta strips frame the bays, with brick exposed between them
    for s in (.36, L-.36):
        w.box(s, 6.35, .72, .3, 2.8, BRICK, .15)
        w.box(s, 9.77, .72, .3, top-9.77, BRICK, .15)
    for s in BAYS:
        for u in (-1.75, 1.75):
            w.box(s+u, 6.35, .3, .32, 2.8, CREAM, .16)
            w.box(s+u, 9.77, .3, .32, top-9.77, CREAM, .16)
    w.box(L/2, top, L, .38, .4, CREAM, .19)
    w.box(L/2, top+.4, L+.1, .6, .18, CREAM, .3)
    # Three arches, each with two smaller lights and a roundel
    z = top+.6
    n = 14 if m.detail else 8
    for b, s in enumerate(BAYS):
        w.arch(s, z, 2.8, 3.55, SHADE, .05, n)
        ring(w, s, z+2.15, 1.4, 1.72, CREAM, .22, n)
        for u in (-1.56, 1.56):
            w.box(s+u, z, .32, .22, 2.15, CREAM, .11)
        for k in (0, 1):
            on = (b, k) in LIT[8]
            w.arch(s+(k-.5)*1.34, z+.1, 1.1, 2.55, window('687177') if on else PANE, .09, 8 if m.detail else 4)
        if m.detail:
            for u in (-1.31, 0, 1.31):
                m.column(*w.xy(s+u, .15), z, .09, 1.95, CREAM, 6, cap=False)
                w.box(s+u, z+1.95, .26, .24, .16, CREAM, .14)
            disc(w, s, z+2.98, .3, CREAM, .13, 10)
            disc(w, s, z+2.98, .16, PANE, .16, 8)
    # Bracketed cornice
    w.box(L/2, 32.55, L, .24, .3, CREAM, .12)
    w.box(L/2, 33.75, L+.3, .85, .42, CREAM, .425)
    w.box(L/2, 34.17, L+.5, 1.0, .25, SHADE, .5)
    w.box(L/2, 34.42, L, .5, TOP-34.42, CREAM, .1, top=COPING)
    count = 21 if m.detail else 11
    for i in range(count):
        s = .3+(L-.6)*i/(count-1)
        w.box(s, 32.85, .27 if m.detail else .4, .5, .9, CREAM, .25)
    # Two angled flagstaffs above the second storey
    for s, colors in ((5.0, ('2f55a0', '2f55a0')), (9.25, ('b93338', '2f55a0'))):
        a, e = w.pt(s, 9.8, .2), w.pt(s, 12.4, 1.75)
        m.beam(a, e, .05, metal('d5d5cf'), 4)
        p, q = w.xy(s, .75), w.xy(s, 1.7)
        for lo, hi, c in ((8.9, 10.3, colors[0]), (10.3, 11.7, colors[1])):
            u, v = (*p, lo), (*q, lo)
            k = [u, v, (*q, hi), (*p, hi-(.95 if lo > 9 else 0))]
            m.quad(*k, c)
            m.quad(*k[::-1], c)


def disc(w, s, z, r, tint, out, n):
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        w.model.tri(c, w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def courts(m):
    """Plain windows on the exposed upper side walls and light wells."""
    def bank(a, b, stops, floors, lights, wide=1.25, high=1.75):
        w = m.wall(a, b)
        for i, s in enumerate(stops):
            for z in floors:
                on = (i, z) in lights
                if m.detail or on or z > 20:
                    w.panel(s, z, wide, high, window('687177') if on else PANE, .04)
                    if m.detail:
                        w.box(s, z-.1, wide+.2, .12, .1, COPING, .06)
    # East end wall, clear of the lower neighbour
    bank((6.96, 6.14), (6.96, FRONT), (8.9, 10.4), (29.6,), set())
    bank((6.96, 6.14), (6.96, FRONT), (3.2,), (29.6,), {(0, 29.6)})
    rows = tuple(4.6+3.68*i for i in range(7))
    stops = (2.6, 5.8, 9, 12.2, 15.4, 18.6)
    bank((5.48, -15.05), (5.42, 6.1), stops, rows, {(1, rows[5]), (4, rows[3]), (2, rows[6])})
    bank((-5.04, 6.03), (-5.02, -15.16), stops, rows, {(3, rows[6]), (0, rows[4])})
    bank((-7.13, -20.97), (6.75, -20.97), (2.4, 5.5, 8.6, 11.6), rows[4:], {(2, rows[5])})
    bank((1, -20.97), (1, -11.9), (6.9,), (31.6,), set())


def build(m):
    shell(m)
    roof(m)
    w = m.wall((6.96, FRONT), (-7.32, FRONT))
    shopfront(m, w)
    storeys(m, w)
    courts(m)
    m.light(*w.pt(7.14, 2.6, 1.2), 5, 'ffc78a')
