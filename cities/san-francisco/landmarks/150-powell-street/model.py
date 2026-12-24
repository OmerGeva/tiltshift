"""150 Powell Street, the former Elevated Shops, with its O'Farrell Street wings.

Metres. +X runs along O'Farrell toward Stockton, +Y toward O'Farrell, so
Powell Street is on the -X side. Heights are survey elevations less 16.3 m.
Plan, roof levels and rooftop boxes are measured. Facade divisions, joinery
and ornament are original estimates. See source.json.
"""
from art import (Wall, brick, edges, glass, metal, pavers,
                 standing_seam, warm, washed, window)

PLACE = dict(
    name='150 Powell Street', at=[-122.4076734, 37.7861972], angle=9.25,
    group='building', order=99, view=[-3, 6, 9, 19.15, 60, 143], detail=54,
    # Survey outline, pulled in by about 0.2 m so no neighbour can qualify.
    replace=[[[-18.8, -20.9], [23.2, -20.7], [23.2, -15.7], [16.5, -15.7],
              [16.5, 9.6], [23.7, 9.6], [23.7, 20.2], [15.9, 20.2], [15.9, 15.9],
              [8.8, 15.9], [8.8, 20.2], [0.9, 20.2], [0.9, 21.5], [-18.8, 21.5]]])

W, N, S, E = -18.1, 20.75, -21.1, 23.8     # historic wall lines, then lot lines
F = 20.3                                  # face of the 2006 wings
X1, X2, X3 = 1.1, 9.0, 15.65              # historic / buff / grey / brick
BACK = 15.7                               # upper wall behind the grey wing
CW, CN, CS = 17.0, 8.9, -15.5             # courtyard, open to the lot line at E
TERRACE, ROOF, PARAPET, DECK = 21.0, 22.6, 23.6, 10.7
BASE = -3.0

PLASTER = 'eee7d8'
GLOW = washed('f0e8d6')                   # upper storey lit by facade fixtures
SHADE = 'd6ccb8'
BUFF = 'dccfae'
GREY = '8f9080'
RED = brick('9c5a45')
IRON = '34393a'
ROOFING = 'c6c5bf'
COPING = 'e6e4dc'
PANE = glass('5d7884')
SHOP = glass('3f5058')


def grade(x, y):
    """Sidewalk slope from survey returns, raised .4 m to meet the map's ground."""
    return 1.05 + .046*(min(y, N)-N) - .012*(x-W)


def facade(m, a, b, cols, rows, z0, z1, tint, pane, depth=.38, reveal=SHADE):
    """A wall with real openings. Shared grid lines leave no cracks."""
    w = Wall(m, a, b)
    s = sorted({0, w.length, *[v for c in cols for v in c]})
    z = sorted({z0, z1, *[v for r in rows for v in r]})
    for lo, hi in zip(z, z[1:]):
        for p, q in zip(s, s[1:]):
            c = next((i for i, v in enumerate(cols) if v == (p, q)), None)
            r = next((i for i, v in enumerate(rows) if v == (lo, hi)), None)
            if c is None or r is None:
                m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, hi), w.pt(p, hi),
                       tint(lo) if callable(tint) else tint)
                continue
            d = -depth if m.detail else 0
            m.quad(w.pt(p, lo, d), w.pt(q, lo, d), w.pt(q, hi, d), w.pt(p, hi, d), pane(r, c))
            if m.detail:
                m.quad(w.pt(p, lo), w.pt(p, lo, d), w.pt(p, hi, d), w.pt(p, hi), reveal)
                m.quad(w.pt(q, lo, d), w.pt(q, lo), w.pt(q, hi), w.pt(q, hi, d), reveal)
                m.quad(w.pt(p, hi, d), w.pt(q, hi, d), w.pt(q, hi), w.pt(p, hi), reveal)
                m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, lo, d), w.pt(p, lo, d), reveal)
    return w


def joinery(w, c, r, tint, mullions=(.5,), rails=(), out=-.29, t=.12):
    """Flat sash members just in front of the glass."""
    (p, q), (lo, hi) = c, r
    for f in rails:
        w.panel((p+q)/2, lo+f*(hi-lo)-t/2, q-p, t, tint, out+.012)
    for f in mullions:
        w.panel(p+f*(q-p), lo, t, hi-lo, tint, out)
    for x in (p+t/2, q-t/2):
        w.panel(x, lo, t, hi-lo, tint, out)
    for z in (lo, hi-t):
        w.panel((p+q)/2, z, q-p-2*t, t, tint, out)


def mould(m, z0, z1, o0, o1, tint, under=True, top=True):
    """One continuous moulding around the Powell and O'Farrell corner."""
    def path(o, z):
        return [(X1, N+o, z), (W-o, N+o, z), (W-o, S, z)]
    a, b = path(o0, z0), path(o1, z1)
    inner0, inner1 = path(0, z0), path(0, z1)
    for i in (0, 1):
        m.quad(a[i], a[i+1], b[i+1], b[i], tint)
        if top:
            m.quad(b[i], b[i+1], inner1[i+1], inner1[i], tint)
        if under:
            m.quad(inner0[i], inner0[i+1], a[i+1], a[i], tint)
    m.quad(inner0[0], a[0], b[0], inner1[0], tint)
    m.quad(a[2], inner0[2], inner1[2], b[2], tint)


def low_wall(m, x0, y0, x1, y1, z, top, tint=COPING):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, bottom=False)


def crest(m, w, s, z):
    """A generic palmette and paired scrolls along the parapet."""
    if m.detail:
        shape = [(-.68, 0), (.68, 0), (.7, .3), (.44, .36), (.24, .24),
                 (.23, .66), (0, .88), (-.23, .66), (-.24, .24), (-.44, .36), (-.7, .3)]
        front = [w.pt(s+u, z+v, -.3) for u, v in shape]
        back = [w.pt(s+u, z+v, -.5) for u, v in shape]
        for side, flip in ((front, False), (back, True)):
            for i, j, k in ((0, 1, 4), (0, 4, 8), (1, 2, 3), (1, 3, 4), (0, 8, 9),
                            (0, 9, 10), (8, 4, 5), (8, 5, 7), (7, 5, 6)):
                m.tri(side[i], side[k if flip else j], side[j if flip else k], PLASTER)
        for (a, b), (c, d) in zip(edges(front), edges(back)):
            m.quad(a, c, d, b, SHADE)
    else:
        a, b, c = w.pt(s-.6, z, -.4), w.pt(s+.6, z, -.4), w.pt(s, z+.72, -.4)
        m.tri(a, b, c, PLASTER)
        m.tri(b, a, c, PLASTER)


def historic(m):
    rows = [(BASE, 5.2), (6.9, 10.2), (11.5, 14.7), (16.25, 18.6)]
    pitch = 3.45+(41.85-1.7-1.2-8*3.45)/7
    powell = [(1.7+i*pitch, 1.7+i*pitch+3.45) for i in range(8)]
    ofarrell, d = [], 1.7
    for width in (3.2, 3.7, 3.7, 2.5):
        ofarrell.append((19.2-d-width, 19.2-d))
        d += width+3.4/3
    # Only a few separate rooms are occupied. The fourth bay is the entrance.
    sides = [((W, N), (W, S), powell, {(0, 0), (0, 3), (0, 6), (1, 5), (2, 1), (3, 2), (3, 6)}),
             ((X1, N), (W, N), ofarrell, {(0, 2), (1, 1), (2, 3), (3, 1)})]
    for side, (a, b, cols, occupied) in enumerate(sides):
        def pane(r, c):
            if (r, c) in occupied:
                return warm('66777a') if r == 0 else window('70858b')
            return PANE if r else SHOP
        w = facade(m, a, b, cols, rows, BASE, TERRACE,
                   lambda z: GLOW if z >= 16.2 else PLASTER, pane)
        count = 28 if side == 0 else 12
        for i in range(count):
            crest(m, w, w.length*(i+.5)/count, 21.75)
        if side == 0:
            # Shallow entrance surround with an uninscribed panel above.
            p, q = cols[3]
            for s in (p-.28, q+.28):
                w.box(s, BASE, .56, .34, 8.2, PLASTER, .17)
            w.box((p+q)/2, 5.2, q-p+1.5, .5, 1.12, PLASTER, .25)
        if not m.detail:
            continue
        for c in cols:
            for r in rows[1:3]:
                joinery(w, c, r, 'cfc6b3', rails=(.7, .8))
                w.box(sum(c)/2, r[0]-.16, c[1]-c[0]+.24, .16, .16, PLASTER, .08)
            joinery(w, c, rows[3], 'cfc6b3', rails=(.8,))
            x, y = w.xy(sum(c)/2)
            floor = grade(x, y)
            w.panel(sum(c)/2, BASE, c[1]-c[0], floor+.45-BASE, IRON, -.27)
            joinery(w, c, (floor+.45, 5.2), IRON, mullions=(1/3, 2/3), rails=(.74,), out=-.25)
        stops = sorted([0, w.length, *[v for c in cols for v in c]])
        for p, q in zip(stops[::2], stops[1::2]):
            s, width = (p+q)/2, min(1.0, q-p-.36)
            # Framed relief panels on the upper piers. Abstract ornament only.
            w.panel(s, 16.3, width, 2.3, washed('dcd1bb'), .025)
            for j in range(4):
                z = 16.72+j*.49
                k = width*(.34 if j % 2 else .24)
                m.quad(w.pt(s, z-.2, .06), w.pt(s+k, z, .06), w.pt(s, z+.2, .06),
                       w.pt(s-k, z, .06), washed('f8f1e2'))
            w.box(s, 14.72, .22, .4, .2, IRON, .24)
        n = round(w.length/.62)
        for i in range(n):
            s = w.length*(i+.5)/n
            m.quad(w.pt(s, 15.28, .15), w.pt(s+.2, 15.54, .15), w.pt(s, 15.8, .15),
                   w.pt(s-.2, 15.54, .15), 'faf4e6')
        n = round(w.length/.5)
        for i in range(n):
            w.box(w.length*(i+.5)/n, 19.17, .26, .17, .3, GLOW, .285)
        n = round(w.length/1.02)
        for i in range(n):
            w.box(w.length*(i+.5)/n, 19.68, .38, .56, .46, GLOW, .58)
        n = 29 if side == 0 else 13
        for i in range(n):
            x, y = w.xy(.2+(w.length-.4)*i/(n-1), -.17)
            m.column(x, y, 20.9, .14, .85, PLASTER, 6)
    # The corner shows the flank of the retained facade above the newer wing.
    m.quad((X1, F, BASE), (X1, N, BASE), (X1, N, TERRACE), (X1, F, TERRACE), PLASTER)

    mould(m, 5.95, 6.25, .16, .2, PLASTER)
    mould(m, 15.15, 15.95, .12, .12, SHADE)
    mould(m, 15.95, 16.13, .24, .24, PLASTER)
    mould(m, 18.82, 19.15, .14, .2, GLOW)
    mould(m, 19.15, 19.66, .2, .3, washed('d9cfba'))
    mould(m, 20.14, 20.5, .92, 1.0, GLOW)
    mould(m, 20.5, 20.9, 1.0, .9, PLASTER, under=False)
    # Low attic parapet that carries the cresting.
    low_wall(m, W+.2, S, W+.75, N-.2, TERRACE-.1, 21.75, PLASTER)
    low_wall(m, W+.75, N-.75, X1, N-.2, TERRACE-.1, 21.75, PLASTER)


def wings(m):
    def pick(occupied, shop=True):
        return lambda r, c: (window('6d8084') if (r, c) in occupied else
                             SHOP if r == 0 and shop else PANE)
    def front(x0, x1, spans, rows, top, tint, occupied, reveal):
        # O'Farrell elevations run from east to west.
        cols = [(x1-b, x1-a) for a, b in spans]
        w = facade(m, (x1, F), (x0, F), cols, rows, BASE, top, tint, pick(occupied), .32, reveal)
        if m.detail:
            for c in cols:
                floor = grade(*w.xy(sum(c)/2))
                w.panel(sum(c)/2, BASE, c[1]-c[0], floor+.4-BASE, IRON, -.2)
                joinery(w, c, (floor+.4, rows[0][1]), IRON, rails=(.72,), out=-.22)
                for r in rows[1:]:
                    joinery(w, c, r, IRON, rails=(.36, .7), out=-.22, t=.1)
        return w

    # Buff wing: balconies and thin metal awnings.
    spans = [(1.95, 4.4), (5.7, 8.15)]
    w = front(X1, X2, spans, [(BASE, 4.9), (6.2, 9.8), (11.2, 14.4), (15.6, 19.2)],
              ROOF, BUFF, {(1, 0), (3, 1)}, 'baa983')
    w.box(w.length/2, 19.45, w.length-.3, 1.05, .16, IRON, .525)
    for a, b in spans:
        s = X2-(a+b)/2
        w.box(s, 14.6, b-a+.4, .9, .14, IRON, .45)
        w.box(s, 15.42, b-a+.3, .5, .14, IRON, .25)
        if m.detail:
            w.box(s, 16.55, b-a+.3, .06, .07, IRON, .48)
            for i in range(12):
                w.panel(s-(b-a)/2-.1+i*(b-a+.2)/11, 15.56, .045, 1.0, IRON, .48)
            for q in (s-1.1, s+1.1):
                for z in (14.6, 19.45):
                    m.beam(w.pt(q, z-.65, .04), w.pt(q, z, .75), .04, IRON, 4)

    # Three-level grey frontage with the higher buff wall behind it.
    w = front(X2, X3, [(9.85, 11.85), (12.8, 14.8)], [(BASE, 4.6), (6.1, 10.0)],
              11.7, GREY, {(1, 1)}, '6f7165')
    for z in (5.05, 11.2):
        w.box(w.length/2, z, w.length-.02, .24, .5, IRON, .12)
    m.box((X2+X3)/2, F-.4, DECK, X3-X2, .7, 1.0, GREY, bottom=False)
    m.quad((X2, BACK, DECK), (X3, BACK, DECK), (X3, F-.05, DECK), (X2, F-.05, DECK), 'b9b5a9')
    cols, rows = [(.8, 2.8), (3.85, 5.85)], [(DECK+.1, 14.1), (16.1, 19.5)]
    w = facade(m, (X3, BACK), (X2, BACK), cols, rows, DECK, ROOF, BUFF,
               pick({(1, 0)}, False), .25, 'baa983')
    if m.detail:
        for c in cols:
            for r in rows:
                joinery(w, c, r, IRON, rails=(.7,), out=-.16, t=.09)
    m.quad((X2, F, DECK), (X2, BACK, DECK), (X2, BACK, ROOF), (X2, F, ROOF), BUFF)
    m.quad((X3, BACK, DECK), (X3, F, DECK), (X3, F, ROOF), (X3, BACK, ROOF), RED)

    # Brick residential entrance, 181 O'Farrell.
    w = front(X3, E, [(17.45, 22.0)], [(BASE, 4.4), (6.5, 10.4), (12.4, 15.5), (16.7, 19.8)],
              ROOF, RED, {(2, 0)}, '7c4031')
    for z in (5.4, 11.25):
        w.box(w.length/2, z, w.length-.02, .2, .4, IRON, .1)
    s = E-(17.45+22.0)/2
    w.box(s, 4.45, 5.6, 1.3, .28, IRON, .65)
    w.box(s, 20.0, 5.0, .9, .14, IRON, .45)
    if m.detail:
        w.panel(s, 4.32, 4.4, .1, warm('d8c9a4'), .1)


def shell(m):
    """Party walls, roof planes and the landscaped courtyard."""
    m.quad((W, S, BASE), (E, S, BASE), (E, S, TERRACE), (W, S, TERRACE), SHADE)
    m.quad((-14.6, S, TERRACE), (E, S, TERRACE), (E, S, ROOF), (-14.6, S, ROOF), SHADE)
    for y0, y1 in ((S, CS), (CN, F)):
        m.quad((E, y0, BASE), (E, y1, BASE), (E, y1, ROOF), (E, y0, ROOF), SHADE)
    # The terrace continues behind the retained cornice on both streets.
    m.cap([(W, S), (-14.6, S), (-14.6, 15.9), (X1, 15.9), (X1, N), (W, N)],
          TERRACE, 'bdb9ae')
    m.quad((X1, N-.45, TERRACE), (X1, 15.9, TERRACE), (X1, 15.9, ROOF), (X1, N-.45, ROOF), BUFF)
    m.cap([(-14.6, S), (E, S), (E, CS), (CW, CS), (CW, CN), (E, CN), (E, F),
           (X3, F), (X3, BACK), (X2, BACK), (X2, F), (X1, F), (X1, 15.9),
           (-14.6, 15.9)], ROOF, ROOFING)
    low_wall(m, -14.6, S, -14.25, 15.9, TERRACE, PARAPET)
    low_wall(m, -14.25, 15.55, X1, 15.9, TERRACE, PARAPET)
    low_wall(m, X1, 15.55, X2, 15.9, ROOF, PARAPET)
    low_wall(m, X2, 15.35, X3, BACK, ROOF, PARAPET)
    low_wall(m, X3, 15.55, E, 15.9, ROOF, PARAPET)
    low_wall(m, -14.25, S, E, S+.4, ROOF, PARAPET)
    low_wall(m, CW-.35, CS-.35, CW, CN+.35, ROOF, PARAPET)
    low_wall(m, CW, CN, E, CN+.35, ROOF, PARAPET)
    low_wall(m, CW, CS-.35, E, CS, ROOF, PARAPET)

    m.cap([(CW, CS), (E, CS), (E, CN), (CW, CN)], DECK, pavers('8f918b'))
    cols = [(1.4+i*4.7, 4.4+i*4.7) for i in range(5)]
    rows = [(DECK+.1, 14.4), (15.4, 18.1), (19.0, 21.6)]
    lights = {(0, 3), (1, 1), (2, 4)}
    pane = lambda r, c: window('6d8084') if (r, c) in lights else PANE
    w = facade(m, (CW, CS), (CW, CN), cols, rows, DECK, ROOF, 'd8cb98', pane, .25, 'b3a678')
    for c in cols:
        for r in rows[1:]:
            w.box(sum(c)/2, r[0]-.2, 3.4, .8, .15, IRON, .4)
            if m.detail:
                w.box(sum(c)/2, r[0]+.85, 3.4, .06, .06, IRON, .76)
                for i in range(12):
                    w.panel(sum(c)/2-1.65+i*.3, r[0]-.05, .04, .9, IRON, .76)
        if m.detail:
            for r in rows:
                joinery(w, c, r, IRON, rails=(.7,), out=-.16, t=.09)
    for a, b, at in (((E, CN), (CW, CN), 4.9), ((CW, CS), (E, CS), 1.9)):
        # South end faces north, north end faces south.
        if b[0] < a[0]:
            a, b = b, a
            q = Wall(m, a, b)
        else:
            q = Wall(m, b, a)
        q.panel(q.length/2, DECK, q.length, ROOF-DECK, 'cfc79f', 0)
        if m.detail:
            # Large cladding squares on one shared grid, in quiet greys.
            for i, j, tint in ((0, 0, '8d979a'), (2, 0, 'a9aeac'), (1, 1, '69757c'),
                               (0, 2, '9ba3a3'), (2, 2, '7e898c'), (1, 3, 'a9aeac')):
                q.panel(1.13+2.27*i, DECK+1.5+2.6*j, 2.27, 2.6, tint, .025)
        for z in (12.6, 16.0, 19.3):
            q.panel(at, z, 1.5, 1.35, window('6d8084') if z == 16 else PANE, .06)
    # Weathered copper garden wall and timber planters.
    m.box(23.35, -1.1, DECK, .16, 18.6, 5.5, standing_seam('8b6b50'), bottom=False)
    m.box(22.6, -1.1, DECK, 1.1, 17.0, .75, '805640', top='687655', bottom=False)
    m.box(21.8, -13.4, DECK, 2.8, 2.4, 3.3, 'a8a99f', bottom=False)
    if m.detail:
        for i in range(16):
            y = -9.1+i*1.06
            m.ellipsoid(22.6, y, DECK+1.05, .4, .46, .62, '71835b', 6, 4)


def rooftop(m):
    # Private roof decks and the rail around the central common deck.
    low_wall(m, -3.5, -9.3, -3.3, 8.2, ROOF, 23.7)
    low_wall(m, -3.3, 8.0, 6.5, 8.2, ROOF, 23.7)
    low_wall(m, -3.3, -9.3, CW-.35, -9.1, ROOF, 23.7)
    for x in (-3.4, -.7, 8.0):
        low_wall(m, x-.1, -15.9, x+.1, -9.3, ROOF, 23.7)
    m.quad((-3.3, -9.1, ROOF+.05), (6.5, -9.1, ROOF+.05), (6.5, 8.0, ROOF+.05),
           (-3.3, 8.0, ROOF+.05), 'b3b0a7')

    # Open-topped mechanical screen, with equipment visible inside.
    x0, x1, y0, y1, t = 6.5, 14.1, -7.2, 6.1, .25
    screen = 'd3d2ca'
    low_wall(m, x0, y0, x0+t, y1, ROOF, 26.7, screen)
    low_wall(m, x1-t, y0, x1, y1, ROOF, 26.7, screen)
    low_wall(m, x0+t, y0, x1-t, y0+t, ROOF, 26.7, screen)
    m.quad((x0+t, y0+t, ROOF+.04), (x1-t, y0+t, ROOF+.04), (x1-t, y1, ROOF+.04),
           (x0+t, y1, ROOF+.04), '8d9190')
    m.box(10.3, 8.7, ROOF, 7.6, 5.2, 3.3, screen, top='dcdbd5', bottom=False)
    plant = metal('a7aead')
    m.box(8.75, 2.1, ROOF+.3, 1.7, 5.6, 3.4, plant)
    m.box(11.95, 1.7, ROOF+.3, 2.0, 6.4, 2.4, plant)
    m.box(10.3, -5.0, ROOF+.2, 5.0, 2.7, 1.0, plant)
    # Stair and lift head beside the south party wall.
    m.box(1.7, -19.1, ROOF, 9.0, 3.0, 2.9, 'cdcbc1', top='dad8d0', bottom=False)
    m.box(4.4, -.7, ROOF+.05, 2.5, 4.4, .42, metal('747d80'), top=glass('66808a'), bottom=False)
    if m.detail:
        for y in (.2, 2.1, 4.0):
            m.column(8.75, y, ROOF+3.7, .62, .14, IRON, 12)
        for y in (-.4, 1.7, 3.8):
            m.column(11.95, y, ROOF+2.7, .7, .14, IRON, 12)
        for x in (8.7, 10.3, 11.9):
            m.column(x, -5.0, ROOF+1.2, .6, .14, IRON, 12)
        m.box(8.6, 9.1, 25.9, 1.4, 1.6, .9, plant, bottom=False)
        m.box(12.2, 8.4, 25.9, 1.1, 1.1, .7, plant, bottom=False)
    m.column(4.7, -19.2, 25.5, .28, 2.5, plant, 8)
    m.box(2.4, -19.3, 25.5, 1.2, 1.2, .9, plant, bottom=False)
    if m.detail:
        w = Wall(m, (6.2, -17.6), (-2.8, -17.6))
        w.panel(2.0, ROOF+.05, 1.0, 2.1, IRON, .04)
        w.panel(6.7, ROOF+.05, 1.0, 2.1, IRON, .04)
        for i in range(1, 4):
            y = -2.9+i*1.1
            m.box(4.4, y, ROOF+.47, 2.5, .07, .06, COPING, bottom=False)
        # Low vents scattered away from the walkways.
        for x, y in ((-11.8, 11.2), (-8.4, -5.8), (-11.2, -14.0), (3.2, 12.2), (13.0, -13.0), (19.6, 12.6)):
            m.box(x, y, ROOF, .7, .7, .55, plant, bottom=False)


def build(m):
    shell(m)
    historic(m)
    wings(m)
    rooftop(m)
