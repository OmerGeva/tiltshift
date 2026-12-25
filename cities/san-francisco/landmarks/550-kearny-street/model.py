"""550 Kearny Street. Original geometry in local metres. See source.json.

+X runs along Sacramento Street towards Montgomery, +Y towards Sacramento.
Z is measured from the map terrain at the centre of the block, so the pavement
is about 1.7 m up at the south end of Kearny and 1.7 m down at Spring Street.
"""
from art import glass, metal, warm, window

W, E, N, S, S2, STEP = -18.9, 19.1, 22.1, -23.6, -22.1, -5.95
RING = [(W, S), (STEP, S), (STEP, S2), (E, S2), (E, N), (W, N)]
PLACE = dict(name='550 Kearny Street', at=[-122.4042242, 37.7933633], angle=9,
             group='building', view=[0, 0, 20, 18.45, 57, 137], detail=54,
             replace=[RING])

ROOF, PARAPET = 41.22, 42.32
MARBLE = 9.05                       # underside of the marble box
SILL, PITCH, PANE = 10.72, 3.86, 2.15
DECK, CROWN = 46.72, 47.82          # penthouse roof and its parapet
MARGIN, INSET = 1.5, .24

STONE = 'e6e6e3'
REVEAL = 'c9cac8'
PLASTER = 'd3cdc1'
GRANITE = '6d7276'
BUFF = 'd2c5b1'
DARK = glass('3c4b5d')
FRAME = metal('34373a')
GRAVEL = 'b9b8b3'


def occupied(face, floor, room):
    """A stable, uneven scatter of rooms in use, shared by both detail levels."""
    n = (face*7919 + floor*613 + room*31 + 17) & 0xffffffff
    for k in (0x45d9f3b, 0x119de1f3):
        n = ((n ^ n >> 16)*k) & 0xffffffff
    return (n ^ n >> 16) % 100 < 20


def span(w, a, b, z, top, tint, out=0.):
    w.panel((a+b)/2, z, b-a, top-z, tint, out)


def shelf(w, a, b, z, near, far, tint, up=True):
    p = [w.pt(a, z, far), w.pt(b, z, far), w.pt(b, z, near), w.pt(a, z, near)]
    w.model.quad(*(p if up else p[::-1]), tint)


def ribbons(m, w, face, count):
    """Eight continuous strips of glass set back in a flat marble wall."""
    a, b = MARGIN, w.length-MARGIN
    low = MARBLE
    step = (b-a)/count
    for k in range(8):
        z, top = SILL+k*PITCH, SILL+k*PITCH+PANE
        span(w, 0, w.length, low, z, STONE)
        span(w, 0, a, z, top, STONE)
        span(w, b, w.length, z, top, STONE)
        shelf(w, a, b, z, -INSET, 0, REVEAL)
        if m.detail:
            shelf(w, a, b, top, -INSET, 0, REVEAL, False)
            for s, sign in ((a, 1), (b, -1)):
                p = [w.pt(s, z, 0), w.pt(s, z, -INSET), w.pt(s, top, -INSET), w.pt(s, top, 0)]
                m.quad(*(p if sign > 0 else p[::-1]), REVEAL)
        # Two panes make a room. Dark neighbours merge into one face.
        start, rooms = 0, count//2
        for r in range(rooms+1):
            # Leave a dark room after two lit ones, so no floor becomes a strip.
            on = r < rooms and occupied(face, k, r) and not (
                r > 1 and occupied(face, k, r-1) and occupied(face, k, r-2))
            if on or r == rooms:
                end = count if r == rooms else r*2
                if end > start:
                    span(w, a+start*step, a+end*step, z, top, DARK, -INSET)
                if on:
                    tint = ('3c4b5e', '3e4d5f', '3a495b')[(r+k) % 3]
                    span(w, a+r*2*step, a+(r*2+2)*step, z, top, window(tint), -INSET)
                    start = r*2+2
        if m.detail:
            for i in range(1, count):
                w.model.box(*w.xy(a+i*step, -INSET+.05), z, .08, .1, PANE, FRAME, w.angle,
                            top=False, bottom=False)
        low = top
    span(w, 0, w.length, low, PARAPET, STONE)
    shelf(w, 0, w.length, MARBLE, -.15, 0, REVEAL, False)


def glazed(m, w, s, wide, z, top, panes, out, rows=(), lit=()):
    """A shallow metal framed bay, with dark panes and an occasional lit one."""
    w.box(s, (z), wide, .5, top-z, FRAME, out-.25)
    step = (wide-.24)/panes
    levels = [z+.12, *rows, top-.12]
    for j, (lo, hi) in enumerate(zip(levels, levels[1:])):
        lo, hi = lo+(.05 if j else 0), hi-(.05 if hi != levels[-1] else 0)
        if m.detail:
            for i in range(panes):
                c = window('3c4b5e') if (j, i) in lit else DARK
                span(w, s-wide/2+.12+i*step+.04, s-wide/2+.12+(i+1)*step-.04, lo, hi, c, out+.04)
        else:
            on = [i for r, i in lit if r == j]
            cuts = sorted({0, panes, *on, *(i+1 for i in on)})
            for i, k in zip(cuts, cuts[1:]):
                c = window('3c4b5e') if i in on else DARK
                span(w, s-wide/2+.12+i*step, s-wide/2+.12+k*step, lo, hi, c, out+.04)


def kearny(m, w):
    """West front. Shops below, a band of windows above, and the long canopy."""
    ribbons(m, w, 0, 30)
    span(w, MARGIN, w.length-MARGIN, -3, MARBLE, GRANITE, -.15)
    for s in (MARGIN/2, w.length-MARGIN/2):
        span(w, s-MARGIN/2, s+MARGIN/2, 2.2, MARBLE, STONE)
        span(w, s-MARGIN/2, s+MARGIN/2, -3, 2.2, GRANITE)
    bay = (w.length-2*MARGIN)/6
    upper = {1: [(0, 2)], 4: [(0, 1)]}
    for i in range(6):
        s = MARGIN+(i+.5)*bay
        glazed(m, w, s, bay-.75, 6.4, 8.95, 4, .3, lit=upper.get(i, ()))
        ground = 1.25+i*.14
        if i == 3:
            # Recessed entrance below the canopy.
            span(w, s-bay/2+.4, s+bay/2-.4, ground, 5.1, '34383c', -.08)
            span(w, s-1.9, s+1.9, ground+.05, 4.3, warm('6b5a45'), -.02)
            if m.detail:
                for x in (-1.9, -.65, .65, 1.9):
                    w.box(s+x, ground, .1, .12, 3.1, FRAME, .05)
        else:
            glazed(m, w, s, bay-.95, ground+.45, 5.05, 3, .02,
                   lit={0: [(0, 1)], 4: [(0, 0), (0, 1)], 5: [(0, 2)]}.get(i, ()))
        if i < 2:
            w.box(s, 5.2, bay-1.1, .3, 1.05, '3b3f43', .08)
    # The survey shows a flat roof from the south corner to just past the middle.
    a, b = w.length-25.2, w.length
    w.box((a+b)/2, 5.87, b-a, 3.25, .4, metal('a9aca9'), 1.6, top='8f928f')
    if m.detail:
        for i in range(1, 13):
            w.box(a+i*(b-a)/13, 6.27, .1, 3.05, .1, metal('c3c5c2'), 1.6)
        for i in range(4):
            m.light(*w.pt(a+3+i*6.4, 5.6, 1.8), 4.2, 'ffc58c')


def sacramento(m, w):
    """North front. Tall glazed bays stand on a granite plinth."""
    ribbons(m, w, 1, 24)
    span(w, MARGIN, w.length-MARGIN, -4, MARBLE, GRANITE, -.15)
    for s in (MARGIN/2, w.length-MARGIN/2):
        span(w, s-MARGIN/2, s+MARGIN/2, 2.3, MARBLE, STONE)
        span(w, s-MARGIN/2, s+MARGIN/2, -4, 2.3, GRANITE)
    bay = (w.length-2*MARGIN)/5
    some = {0: [(1, 1)], 2: [(0, 3), (1, 3)], 3: [(1, 0)]}
    for i in range(5):
        s = MARGIN+(i+.5)*bay
        glazed(m, w, s, bay-.6, 2.65, 8.95, 4, .3, rows=(5.75,), lit=some.get(i, ()))
        if m.detail and i:
            w.box(s, 1.35, bay-1.4, .14, .95, FRAME, -.06)
            span(w, s-bay/2+.85, s+bay/2-.85, 1.47, 2.18, glass('30383f'), .04)
    # Car entrance beside Spring Street.
    s = MARGIN+bay/2
    span(w, s-2.9, s+2.9, -1.9, 1.7, '191b1d', -.09)
    span(w, s-2.4, s+2.4, 1.1, 1.4, warm('4a4438'), -.03)
    if m.detail:
        w.box(s, 1.7, 6.1, .35, .25, FRAME, 0)


def spring(m, w):
    """East side. Painted wall, two groups of punched windows and a blank shaft."""
    span(w, 0, w.length, -4, PARAPET, PLASTER)
    # Positions along the wall start at the south corner.
    columns = [2.4+3.35*i for i in range(6)] + [33.3+2.85*i for i in range(4)]
    for k in range(-2, 8):
        z = SILL+k*PITCH
        for i, s in enumerate(columns):
            on = k >= 0 and occupied(2, k, i)
            tint = window('44566a') if on else glass('465b70' if k > 3 else '3b444c')
            span(w, s-1.05, s+1.05, z, z+1.95, tint, .07)
            if m.detail:
                w.box(s, z-.12, 2.3, .16, .12, REVEAL, .08)
                w.box(s, z, .07, .08, 1.95, FRAME, .1, top=False)
                w.box(s, z+.95, 2.1, .08, .07, FRAME, .1)


def roof(m):
    k = .75
    inner = [(W+k, S+k), (STEP-k, S+k), (STEP-k, S2+k), (E-k, S2+k), (E-k, N-k), (W+k, N-k)]
    m.cap(RING, PARAPET, STONE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, REVEAL)
    m.cap(inner, ROOF, GRAVEL)

    # Penthouse, with an open well for the cooling plant in its south-east corner.
    a, b, c, d = -11.7, 13.75, -11.1, 11.45
    x, y, t = 6.9, -1.0, .65
    shell = [(a, c), (b, c), (b, d), (a, d)]
    deck = [(a+t, c+t), (x, c+t), (x, y), (b-t, y), (b-t, d-t), (a+t, d-t)]
    well = [(x+t, c+t), (b-t, c+t), (b-t, y-t), (x+t, y-t)]
    m.sides(shell, ROOF, shell, CROWN, BUFF)
    m.cap(shell, CROWN, 'dfd6c6', [deck[::-1], well[::-1]])
    m.sides(deck[::-1], DECK, deck[::-1], CROWN, BUFF)
    m.cap(deck, DECK, 'cfc4b2')
    m.sides(well[::-1], 43.6, well[::-1], CROWN, 'a89f91')
    m.cap(well, 43.6, '77756f')
    # Twin-fan cooling tower.
    m.box(10.25, -6.5, 43.6, 3.9, 6.3, 3.05, metal('9da2a2'))
    for v in (-8.05, -4.95):
        m.column(10.25, v, 46.65, 1.38, .28, metal('7e8485'), 16 if m.detail else 8, cap='303538')
        if m.detail:
            for turn in range(3):
                m.box(10.25, v, 46.94, 2.5, .15, .05, metal('a9aeae'), turn*1.0472)

    # Lift overrun, stair head and the sloping stair between the two roofs.
    m.box(-2.8, 3.45, DECK, 7.6, 3.3, 2.7, metal('c9beac'), top='a29a8d')
    m.box(17.5, 5.2, ROOF, 3., 8., 2.95, PLASTER, top='bdb8ae')
    lo, hi = .5, 8.7
    for u, side in ((13.8, -1), (15.1, 1)):
        p = [(u, lo, 43.1), (u, hi, 47.3), (u, hi, 47.65), (u, lo, 43.55)]
        m.quad(*(p[::-1] if side > 0 else p), metal('8f9493'))
    m.quad((13.8, lo, 43.55), (15.1, lo, 43.55), (15.1, hi, 47.65), (13.8, hi, 47.65), metal('a8adac'))
    m.quad((13.8, lo, 43.1), (13.8, hi, 47.3), (15.1, hi, 47.3), (15.1, lo, 43.1), metal('777c7b'))
    m.quad((13.8, lo, 43.1), (15.1, lo, 43.1), (15.1, lo, 43.55), (13.8, lo, 43.55), metal('8f9493'))
    m.box(14.45, .6, ROOF, 1.2, .2, 1.95, metal('8f9493'))
    m.box(14.45, 8.5, ROOF, 1.2, .2, 6.1, metal('8f9493'))

    # Air handling unit, flue crossing the south parapet, low hatch.
    m.box(5.4, -17.4, ROOF, 3.6, 2.2, 1.6, metal('a5aaa9'))
    m.box(11.4, -21.1, 42.4, 1.55, 4.2, .85, metal('b2b6b4'))
    m.box(11.4, -19.4, ROOF, 1.2, .6, 1.2, metal('8f9493'))
    m.box(.45, 15.45, ROOF, 4.1, 3.1, .32, metal('a7a9a6'))

    # Highest survey returns: an aerial on the south-west corner of the penthouse.
    m.beam((-8.1, -10.75, 46.8), (-8.1, -10.75, 52.0), .11, metal('8b9192'), 6 if m.detail else 4)
    m.beam((-9.0, -10.1, 50.0), (-7.2, -11.4, 50.0), .09, metal('8b9192'), 4)
    for u, v in ((-9.0, -10.1), (-7.2, -11.4)):
        m.box(u, v, 49.2, .32, .22, 1.7, 'dcdedb', -.62)
    if m.detail:
        for u, v, z, h in ((-9.1, -7.7, DECK, .95), (-5.7, -7.3, DECK, 1.0), (8.3, 4.5, DECK, 1.2),
                           (-1.1, -4.1, DECK, .7), (4., 1.4, DECK, .5), (-15.4, 17.9, ROOF, .45),
                           (15.3, 18.4, ROOF, .8), (13.2, -18.7, ROOF, .7), (4.4, -12.3, ROOF, 1.6)):
            m.column(u, v, z, .32, h, metal('8c9292'), 8)
        # Louvres on the two street sides of the penthouse.
        for v in (-6.5, 0, 6.5):
            m.box(a-.04, v, 42.7, .1, 3.2, 2.2, metal('8f887b'))
        for u in (-6.5, 1, 8.5):
            m.box(u, d+.04, 42.7, 3.2, .1, 2.2, metal('8f887b'))


def build(m):
    sw, corner, notch, se, ne, nw = RING
    for p, q in ((sw, corner), (corner, notch), (notch, se)):
        span(m.wall(p, q), 0, m.wall(p, q).length, -3, PARAPET, PLASTER)
    spring(m, m.wall(se, ne))
    sacramento(m, m.wall(ne, nw))
    kearny(m, m.wall(nw, sw))
    roof(m)
