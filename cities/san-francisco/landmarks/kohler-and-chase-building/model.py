"""Kohler & Chase Building, 20-26 O'Farrell Street. See source.json.

Local metres. +X runs east along the O'Farrell front, +Y north along the alley.
Ground 0 is the 2023 street surface. Levels follow ledges in the USGS returns.
"""
from art import ashlar, glass, metal, window

PLACE = {'name': 'Kohler & Chase Building',
         'at': [-122.4055402, 37.7869946],
         'angle': 9.317,
         'group': 'building',
         'view': [0, -2, 25, 19.35, 50, 303],
         'detail': 54,
         'replace': [[[-4.9, -16.2], [6.9, -16.2], [6.9, 12.2], [-11.7, 12.2], [-11.7, 5.6], [-4.9, 5.6]]]}

W, E, S, N = -5.27, 6.83, -16.42, 12.45   # main block
ARM, NOTCH = -11.97, 5.4                  # rear arm behind the light well
SEAM = 12.75                              # end of the ornamental bay on the alley
DEEP = .42                                # window plane behind the piers
DECK, PARAPET, CREST, POLE = 41.2, 42.3, 42.9, 53.0
SILL = [12.1, 15.77, 19.43, 23.08, 26.75, 30.4, 34.05]
PANE = 2.5

STONE = ashlar('e7dcc5')
TRIM = 'eee5d2'
SHADE = 'cdc1a9'
PLASTER = 'd8cfbe'
BRONZE = metal('384f45')
RIB = metal('445f53')
RED = '7a3b34'
BLACK = metal('2b2d31')
DARK = glass('4a5f6b')
SHOP = glass('3c4d57')
ROOM = window('6c7470')
ROOF = '80645b'
IRON = 'e3ded2'


def block(w, a, b, lo, hi, back, front, paint, left=True, right=True, under=False):
    """A box on a wall, without its hidden back face."""
    p, q = w.pt, w.model.quad
    q(p(a, lo, front), p(b, lo, front), p(b, hi, front), p(a, hi, front), paint)
    q(p(a, hi, front), p(b, hi, front), p(b, hi, back), p(a, hi, back), paint)
    if right:
        q(p(b, lo, front), p(b, lo, back), p(b, hi, back), p(b, hi, front), paint)
    if left:
        q(p(a, lo, back), p(a, lo, front), p(a, hi, front), p(a, hi, back), paint)
    if under:
        q(p(a, lo, back), p(b, lo, back), p(b, lo, front), p(a, lo, front), paint)


def ell(m, lo, hi, out, inner, paint, end=N, west=0):
    """One course carried round the O'Farrell and alley corner."""
    ring = [(W-west, S-out), (E+out, S-out), (E+out, end), (E-inner, end),
            (E-inner, S+inner), (W-west, S+inner)]
    m.prism(ring, lo, hi, paint, bottom=True)


def pediment(w, c, half, z, rise, front, paint):
    m, p = w.model, w.pt
    a, b, t = (c-half, z), (c+half, z), (c, z+rise)
    m.tri(p(*a, front), p(*b, front), p(*t, front), paint)
    for u, v in ((b, t), (t, a)):
        m.quad(p(*u, front), p(*u, 0), p(*v, 0), p(*v, front), paint)


def occupied(side, floor, bay):
    return (side*5 + floor*7 + bay*11 + floor*bay*3) % 9 in (0, 4)


def ornamental(m, w, side, first, last, corner_left):
    """Three metal and glass bays between stone piers, as on both street faces."""
    size = w.length
    width = (size-first-last)/3
    cols = [first+width*i for i in range(4)]
    # Stone piers. The two walls share the corner without duplicate faces.
    block(w, 0, first, 7.5, 36.9, -DEEP, 0, STONE, left=not corner_left)
    block(w, size-last, size, 7.5, 36.9, -DEEP, 0, STONE, right=corner_left)
    # Second storey, with a small pediment at each tall window.
    for i in range(3):
        a, b = cols[i], cols[i+1]
        w.panel((a+b)/2, 7.5, width, 3.6, DARK, .04-DEEP)
        if occupied(side, 0, i):
            w.panel((a+b)/2, 8, width-1.0, 2.6, ROOM, .08-DEEP)
        pediment(w, (a+b)/2, width*.48, 11.08, .66, .3, TRIM)
        if m.detail:
            for s in (a+.42, (a+b)/2, b-.42):
                block(w, s-.05, s+.05, 7.9, 10.8, .04-DEEP, .14-DEEP, RED)
            block(w, a+.38, b-.38, 9.8, 9.9, .04-DEEP, .12-DEEP, RED)
    for i, s in enumerate(cols):
        a, b = max(first, s-.34), min(size-last, s+.34)
        block(w, a, b, 7.5, 10.75, -DEEP, .02, TRIM)
    block(w, first, size-last, 7.5, 7.92, -DEEP, 0, TRIM, False, False)
    block(w, first, size-last, 10.75, 11.08, -DEEP, .3, TRIM, under=True)
    block(w, first, size-last, 11.08, 11.68, -DEEP, 0, SHADE, False, False)
    # Seven office floors. One dark pane per bay, crossed by metal spandrels.
    for i in range(3):
        c = (cols[i]+cols[i+1])/2
        w.panel(c, 11.68, width, 25.22, DARK, .04-DEEP)
        for f, z in enumerate(SILL):
            if occupied(side, f+1, i):
                third = (width-.5)/3
                n = 1+(f+i+side) % 3
                shift = ((f+side) % 2*2-1)*(3-n)*third/2
                w.panel(c+shift, z+.06, third*n-.08, PANE-.12, ROOM, .075-DEEP)
    for f, z in enumerate(SILL):
        low = 11.68 if not f else SILL[f-1]+PANE
        block(w, first, size-last, low, z, .04-DEEP, .2-DEEP, BRONZE, False, False, m.detail)
        if m.detail:
            block(w, first, size-last, z-.13, z, .2-DEEP, .3-DEEP, RIB, False, False, True)
            for i in range(3):
                a, b = cols[i], cols[i+1]
                c = (a+b)/2
                if f:
                    block(w, a+.42, b-.42, low+.28, z-.34, .2-DEEP, .26-DEEP, RIB)
                block(w, a+.18, b-.18, z+PANE-.09, z+PANE, .04-DEEP, .16-DEEP, RED, False, False, True)
                for s in (a+.22, b-.22):
                    block(w, s-.05, s+.05, z, z+PANE, .04-DEEP, .15-DEEP, RED)
                for s in (c-(width-.5)/6, c+(width-.5)/6):
                    block(w, s-.055, s+.055, z, z+PANE, .04-DEEP, .17-DEEP, BRONZE)
    block(w, first, size-last, SILL[-1]+PANE, 36.9, .04-DEEP, .2-DEEP, BRONZE, False, False)
    for s in cols:
        a, b = max(first, s-.17), min(size-last, s+.17)
        block(w, a, b, 11.68, 36.9, .04-DEEP, .33-DEEP, RIB)
    # Attic openings, garlanded ledge and the scrolls simplified to consoles.
    opening = (size-first-last)
    if side == 0:
        slots = [(.07, 1.0), (.235, 1.0), (.5, 2.3), (.765, 1.0), (.93, 1.0)]
    else:
        slots = [(.08, 1.15), (.29, 1.15), (.5, 1.15), (.71, 1.15), (.92, 1.15)]
    for i, (t, wide) in enumerate(slots):
        s = first+opening*t
        if wide > 2:
            w.arch(s, 38.1, wide, 2.2, DARK, .04, 8 if m.detail else 4)
        else:
            w.panel(s, 38.35, wide, 1.6, DARK, .04)
        if i in (1, 4) and side == 0 or i == 2 and side:
            w.panel(s, 38.45, wide-.2, 1.35, ROOM, .07)
        if m.detail:
            block(w, s-wide/2-.24, s-wide/2, 38.0, 40.1, 0, .14, TRIM)
            block(w, s+wide/2, s+wide/2+.24, 38.0, 40.1, 0, .14, TRIM)
            block(w, s-wide/2, s+wide/2, 38.0, 38.14, 0, .1, TRIM, False, False)
            block(w, s-.05, s+.05, 38.35, 39.9, .04, .1, RED)
    for s in (first/2, size/2, size-last/2):
        block(w, s-.36, s+.36, 36.3, 37.5, 0, .3, TRIM, under=True)
        if m.detail:
            block(w, s-.24, s+.24, 35.7, 36.3, 0, .17, TRIM, under=True)
            if s != size/2:
                block(w, s-.3, s+.3, 39.1, 40.4, 0, .24, TRIM, under=True)


def storefront(m, front, alley):
    size = front.length
    # Stone entrance at the west end, then dark shopfront round the corner.
    block(front, 0, .55, -1, 5.6, -DEEP, 0, STONE)
    block(front, 2.75, 3.4, -1, 5.6, -DEEP, 0, STONE)
    block(front, .55, 2.75, 4.0, 5.6, -DEEP, 0, STONE, False, False, True)
    front.panel(1.65, 0, 2.2, 4, glass('343b40'), .04-DEEP)
    for s in (.28, 3.08):
        block(front, s-.13, s+.13, 2.35, 3.35, 0, .16, window('b99768'))
    spans = ((front, 3.4, size, (3.4, 6.2, 9.0), 11.35, 0),
             (alley, 0, SEAM, (.75, 3.55, 6.35, 9.15), 11.95, 1))
    for w, a, b, starts, stop, side in spans:
        w.panel((a+b)/2, 0, b-a, 5.6, SHOP, .04-DEEP)
        block(w, a, b, -1, .55, .04-DEEP, .18-DEEP, BLACK, False, False)
        block(w, a, b, 3.55, 3.8, .04-DEEP, .18-DEEP, BLACK, False, False, True)
        block(w, a, b, 5.25, 5.6, .04-DEEP, .18-DEEP, BLACK, False, False)
        for s in starts:
            if s > a:
                block(w, s-.09, s+.09, .55, 5.25, .04-DEEP, .22-DEEP, BLACK)
        ends = list(starts[1:])+[stop]
        for i, (s, e) in enumerate(zip(starts, ends)):
            if (i+side) % 2:
                w.panel((s+e)/2, .8, 1.9, 2.5, window('a8906b'), .08-DEEP)
            if m.detail:
                c = (s+e)/2
                block(w, c-.04, c+.04, 3.8, 5.25, .04-DEEP, .15-DEEP, BLACK)
    block(front, size-.75, size, -1, 5.6, -DEEP, 0, BLACK, right=False)
    block(alley, 0, .75, -1, 5.6, -DEEP, 0, BLACK, left=False)
    block(alley, SEAM-.8, SEAM, -1, 5.6, -DEEP, 0, BLACK, right=False)


def plain_bays(m, w):
    """The simpler rear half of the alley face and its iron fire escape."""
    size = w.length
    pitch = (size-.8)/4
    rows = [8.3]+SILL+[38.1]
    for f, z in enumerate(rows):
        high = 2.3 if f < 8 else 1.75
        for i in range(4):
            s = .4+pitch*(i+.5)
            w.panel(s, z, 2.35, high, DARK, .04)
            if occupied(2, f, i):
                w.panel(s+(.58 if (f+i) % 2 else -.58), z+.08, 1.02, high-.16, ROOM, .075)
            if m.detail:
                block(w, s-1.29, s+1.29, z-.16, z, 0, .14, TRIM, under=True)
                for t in (-1.13, 0, 1.13):
                    block(w, s+t-.06, s+t+.06, z, z+high, .04, .1, RED)
                block(w, s-1.17, s+1.17, z+high*.52, z+high*.52+.08, .04, .1, RED, False, False)
    for i in range(4):
        s = .4+pitch*(i+.5)
        w.panel(s, 4.2, 2.2, 1.0, DARK, .04)
        if i % 2:
            w.panel(s, 0, 1.8, 2.7, metal('8f8b82'), .04)
    block(w, 0, size, 6.9, 7.2, 0, .14, TRIM, False)
    # Fire escape: a landing at each floor and alternating flights.
    a, b = .55, 4.1
    for f, z in enumerate(rows[:8]):
        z -= .25
        block(w, a, b, z, z+.09, .02, 1.05, IRON, under=True)
        up = rows[f+1]-.25
        if f < 7:
            s, e = (a+.5, b-.5) if f % 2 else (b-.5, a+.5)
            m.beam(w.pt(s, z+.1, .72), w.pt(e, up, .72), .09, IRON, 4 if m.detail else 3)
        if m.detail:
            for h in (.5, 1.0):
                m.rail([w.pt(a, z+h, .03), w.pt(a, z+h, 1.02), w.pt(b, z+h, 1.02), w.pt(b, z+h, .03)],
                       .025, IRON, 3)
            for i in range(6):
                s = a+(b-a)*i/5
                m.beam(w.pt(s, z+.05, 1.02), w.pt(s, z+1.0, 1.02), .022, IRON, 3)


def roof(m):
    t = .45
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (ARM+t, N-t), (ARM+t, NOTCH+t), (W+t, NOTCH+t)]
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, SHADE)
    m.cap(inner, DECK, ROOF)
    # Lift overrun and stair house measured in the 2023 returns.
    m.box(-2.17, -8.67, DECK, 5.8, 8.0, 3.7, 'bba99b', top='8d7065', bottom=False)
    m.box(-2.9, -2.67, DECK, 3.6, 3.95, 2.5, 'b5a598', top='a18c80', bottom=False)
    m.box(1.25, -9.2, DECK, .9, 5.2, .55, metal('a9aaa6'), bottom=False)
    m.box(2.55, -8.4, DECK, .65, 6.2, .45, metal('c5c5bf'), bottom=False)
    m.box(-5.6, 8.5, DECK, 2.2, .9, .8, metal('7e8080'), bottom=False)
    m.quad((-3.8, 4.0, DECK+.06), (3.3, 4.0, DECK+.06), (3.3, 7.2, DECK+.06), (-3.8, 7.2, DECK+.06), 'b7a48f')
    for x, y, top in ((-3.4, -9.6, 46.4), (-2.35, -11.3, 46.4)):
        m.column(x, y, 44.9, .16, top-44.9, metal('8f908c'), 8 if m.detail else 5)
    if m.detail:
        block(m.wall((-5, -4.7), (1, -4.7)), 4.35, 5.25, DECK, DECK+2.1, 0, .05, metal('6c6b67'))
        for i in range(4):
            m.box(2.55, -10.7+i*1.55, DECK+.45, .85, .5, .25, metal('8d8f8c'), bottom=False)
        for x, y in ((3.9, 1.5), (4.4, 9.4), (-8.6, 9.6), (.5, 10.2)):
            m.column(x, y, DECK, .14, .75, metal('9b9b96'), 6)
    # Bare flagpole at the middle of the O'Farrell front.
    m.column(.97, -15.85, DECK, .11, POLE-DECK-.2, 'd8d4c8', 6 if m.detail else 5, upper=.06)
    m.box(.97, -15.85, POLE-.2, .22, .22, .2, metal('c9a45a'))
    if m.detail:
        m.box(.97, -15.85, DECK, .6, .6, .5, metal('8f908c'), bottom=False)


def build(m):
    seam = S+SEAM
    core = [(W, S+DEEP), (E-DEEP, S+DEEP), (E-DEEP, seam), (E, seam),
            (E, N), (ARM, N), (ARM, NOTCH), (W, NOTCH)]
    full = [(W, S), (E, S), (E, N), (ARM, N), (ARM, NOTCH), (W, NOTCH)]
    # Party walls are plain. The attic storey stands forward over the glazed bays.
    m.sides(core, -1, core, 36.9, PLASTER)
    m.sides(full, 36.9, full, PARAPET, PLASTER)
    t = .45
    hole = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (ARM+t, N-t), (ARM+t, NOTCH+t), (W+t, NOTCH+t)]
    m.cap(full, PARAPET, TRIM, [hole])
    front, alley = m.wall((W, S), (E, S)), m.wall((E, S), (E, seam))
    rear = m.wall((E, seam), (E, N))
    storefront(m, front, alley)
    ornamental(m, front, 0, 1.5, 1.6, False)
    ornamental(m, alley, 1, 1.6, 1.2, True)
    plain_bays(m, rear)
    # Courses at the shop cornice, attic ledge and roof cornice.
    ell(m, 5.6, 6.9, .1, DEEP, STONE, seam)
    ell(m, 6.9, 7.5, .42, DEEP, TRIM, seam)
    ell(m, 37.5, 37.88, .4, .02, TRIM, seam)
    ell(m, 40.4, 40.85, .3, .02, TRIM)
    ell(m, 40.85, 41.45, .75, .02, STONE, west=.15)
    ell(m, 41.45, 41.9, 1.08, .02, TRIM, west=.3)
    ring = [(W, S), (E, S), (E, seam), (E-t, seam), (E-t, S+t), (W, S+t)]
    m.prism(ring, PARAPET, CREST, TRIM)
    if m.detail:
        for w in (front, alley, rear):
            n = round(w.length/.95)
            for i in range(n):
                s = w.length*(i+.5)/n
                block(w, s-.16, s+.16, 40.5, 40.85, .3, .66, TRIM, under=True)
        for w in (front, alley):
            n = round(w.length/.55)
            for i in range(n):
                s = w.length*(i+.5)/n
                block(w, s-.13, s+.13, 37.22, 37.5, 0, .22, TRIM, under=True)
                block(w, s-.12, s+.12, 7.5, 7.68, .02, .36, SHADE)
    # Two estimated windows a floor where the court rises above its neighbour.
    court = m.wall((W, NOTCH), (W, .4))
    for s in (1.4, 3.6):
        court.panel(s, 34.65, 1.1, 1.7, DARK, .04)
        court.panel(s, 38.1, 1.1, 1.7, DARK, .04)
    roof(m)
