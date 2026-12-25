"""678-692 Commercial Street, a 1909 brick rooming house that runs back to Clay Street.

Local metres. +X follows Commercial Street east, +Y faces Clay Street.
Z starts at the map terrain below the centre of the block. See source.json.
"""
from math import hypot

from art import brick, glass, lit, metal, window

# Broad block on Commercial Street with a narrow wing up to Clay Street.
PLAN = [(-12.82, -12.55), (8.04, -12.51), (7.93, 5.93), (7.75, 25.3), (2.87, 25.16),
        (3.2, 5.5), (-5.55, 5.23), (-5.74, .2), (-12.55, -.1)]
PLACE = dict(name='678 Commercial Street', at=[-122.4043895, 37.7942237], angle=9,
             group='building', view=[-1, -6, 7, 19.55, 50, 338], detail=54,
             replace=[PLAN])

BASE, DECK, TOP = -1.5, 14.15, 15.05
FLOORS = (3.95, 7.5, 11.1)
SILL, HEAD, RISE, DEEP = .75, 2.72, .24, .26
BAND = 3.05                         # underside of the shopfront fascia

BRICK = brick('b9aa95')
SIDE = brick('9a7f6e')
ARCH = '8f8272'
BUFF = 'cdb898'
STONE = '6f6a64'
CORNICE = 'c9c1b1'
FASCIA = '4a4f4b'
SASH = 'd9d4c8'
IRON = metal('3c4042')
PANE = glass('3d4a53')
SHOP = glass('36424a')
ROOM = window('4f5257')
ROOF = 'c6c5c0'
CURB = metal('b4b4ae')
RUST = '9a5a49'
PLASTER = 'b9b3a8'

# West to east along Commercial Street: a pair at each end, four single windows.
SOUTH = (1.7, 3.2, 5.85, 8.6, 12.25, 15.0, 17.65, 19.15)
SOUTH_LIT = {(0, 1), (0, 5), (1, 3), (1, 7), (2, 0), (2, 4)}
NORTH = (1.4, 3.45)
NORTH_LIT = {(0, 1), (2, 0)}


def span(w, a, b, z, top, tint, out=0.):
    w.panel((a+b)/2, z, b-a, top-z, tint, out)


def opening(m, w, s, z, wide, on):
    """One deep sash window under a shallow segmental brick arch."""
    a, b, sill, head = s-wide/2, s+wide/2, z+SILL, z+HEAD
    paint = ROOM if on else PANE
    if not m.detail:
        span(w, a, b, sill, head-.07, paint, .03)
        return
    span(w, a, b, sill, head, paint, -DEEP)
    for x, flip in ((a, False), (b, True)):
        p = [w.pt(x, sill, 0), w.pt(x, sill, -DEEP), w.pt(x, head, -DEEP), w.pt(x, head, 0)]
        m.quad(*(p[::-1] if flip else p), BUFF)
    m.quad(w.pt(a, sill, 0), w.pt(b, sill, 0), w.pt(b, sill, -DEEP), w.pt(a, sill, -DEEP), STONE)
    # Brick closes the corners above the curved head. A darker ring outlines it.
    def curve(t, lift=0.):
        return head-RISE*(2*t-1)**2+lift
    n = 4
    for i in range(n):
        t, u = i/n, (i+1)/n
        p, q = a+wide*t, a+wide*u
        m.quad(w.pt(p, curve(t)), w.pt(q, curve(u)), w.pt(q, head), w.pt(p, head), BRICK)
        m.quad(w.pt(p, curve(t), .03), w.pt(q, curve(u), .03),
               w.pt(q, curve(u, .24), .03), w.pt(p, curve(t, .24), .03), ARCH)
    w.panel(s, sill+(HEAD-SILL)*.48, wide, .09, SASH, .05-DEEP)
    for x in (a+.04, b-.04):
        w.panel(x, sill, .08, HEAD-SILL, SASH, .04-DEEP)
    w.box(s, sill-.15, wide+.26, .2, .15, STONE, .1)


def upper(m, w, stations, lights, wide):
    """Three floors of rooms cut into one brick wall."""
    L = w.length
    if not m.detail:
        span(w, 0, L, FLOORS[0], TOP, BRICK)
    else:
        low = FLOORS[0]
        for z in FLOORS:
            span(w, 0, L, low, z+SILL, BRICK)
            at = 0
            for s in stations:
                span(w, at, s-wide/2, z+SILL, z+HEAD, BRICK)
                at = s+wide/2
            span(w, at, L, z+SILL, z+HEAD, BRICK)
            low = z+HEAD
        span(w, 0, L, low, TOP, BRICK)
    for f, z in enumerate(FLOORS):
        for i, s in enumerate(stations):
            opening(m, w, s, z, wide, (f, i) in lights)


def cornice(m, w, reach):
    L = w.length
    w.box(L/2, TOP-.3, L, reach, .3, CORNICE, reach/2)
    if m.detail:
        w.box(L/2, TOP-.62, L, reach*.55, .32, CORNICE, reach*.275)
        w.box(L/2, TOP-.86, L, .1, .12, CORNICE, .05)


def shops(m, w, bays, glow):
    """Dark fascia over brick piers. Each bay is (start, end, kind)."""
    L, at = w.length, 0
    for a, b, kind in bays:
        span(w, at, a, BASE, BAND, BRICK)
        at = b
        back = .3
        if m.detail:
            for x, flip in ((a, False), (b, True)):
                p = [w.pt(x, BASE, 0), w.pt(x, BASE, -back), w.pt(x, BAND, -back), w.pt(x, BAND, 0)]
                m.quad(*(p[::-1] if flip else p), BUFF)
        if kind == 'door':
            span(w, a, b, BASE, BAND-.65, '51382f', -back)
            span(w, a, b, BAND-.65, BAND, ROOM, -back)
            if m.detail:
                w.box((a+b)/2, BAND-.72, b-a, .14, .1, IRON, -back+.07)
                w.box((a+b)/2, BASE, .07, .12, BAND-.72-BASE, IRON, -back+.06)
            continue
        n = max(2, round((b-a)/1.15))
        step = (b-a)/n
        span(w, a, b, BASE, .62, FASCIA, -back)
        for i in range(n):
            tint = ROOM if (kind, i) in glow else SHOP
            span(w, a+i*step, a+(i+1)*step, .62, BAND, tint, -back)
            if m.detail and i:
                w.box(a+i*step, .62, .08, .12, BAND-.62, IRON, -back+.06)
        if m.detail:
            w.box((a+b)/2, 2.3, b-a, .12, .1, IRON, -back+.06)
    span(w, at, L, BASE, BAND, BRICK)
    w.box(L/2, BAND, L, .12, FLOORS[0]-BAND, FASCIA, .06)       # blank sign band
    if m.detail:
        w.box(L/2, FLOORS[0]-.12, L, .3, .12, '686c66', .15)
        w.box(L/2, BAND, L, .2, .1, '686c66', .1)


def awning(m, w, a, b, reach, tint):
    """Plain sloping canvas with closed ends and a short valance."""
    hi, lo = 3.45, 2.65
    m.quad(w.pt(a, lo, reach), w.pt(b, lo, reach), w.pt(b, hi, .14), w.pt(a, hi, .14), tint)
    m.quad(w.pt(a, lo-.22, reach), w.pt(b, lo-.22, reach), w.pt(b, lo, reach), w.pt(a, lo, reach), tint)
    m.tri(w.pt(a, lo, .14), w.pt(a, lo, reach), w.pt(a, hi, .14), tint)
    m.tri(w.pt(b, lo, reach), w.pt(b, lo, .14), w.pt(b, hi, .14), tint)
    m.quad(w.pt(a, hi, .14), w.pt(b, hi, .14), w.pt(b, lo, reach), w.pt(a, lo, reach), tint)


def escape(m, w, a, b):
    """Fire balconies near the west end, at the levels returned by lidar."""
    reach = .95
    for k, z in enumerate(FLOORS):
        z += .06
        w.box((a+b)/2, z, b-a, reach, .1, IRON, reach/2+.02)
        if not m.detail:
            span(w, a, b, z+.88, z+.95, IRON, reach)
            continue
        for h in (.5, .95):
            m.rail([w.pt(a, z+h, .03), w.pt(a, z+h, reach), w.pt(b, z+h, reach), w.pt(b, z+h, .03)],
                   .025, IRON, 3)
        n = 9
        for i in range(n):
            s = a+(b-a)*i/(n-1)
            m.beam(w.pt(s, z+.1, reach), w.pt(s, z+.95, reach), .016, IRON, 3)
        for s in (a+.15, b-.15):
            m.beam(w.pt(s, z-.75, .02), w.pt(s, z, reach-.1), .03, IRON, 3)
        if k < 2:                                       # sloping stair to the next floor
            top = FLOORS[k+1]+.06
            for out in (.35, .8):
                m.beam(w.pt(a+.5, z+.1, out), w.pt(b-1.1, top, out), .035, IRON, 3)
            for i in range(1, 10):
                t = i/10
                s, h = a+.5+(b-a-1.6)*t, z+.1+(top-z-.1)*t
                m.beam(w.pt(s, h, .35), w.pt(s, h, .8), .025, IRON, 3)
    # Gooseneck ladder from the top balcony over the cornice.
    if m.detail:
        for s in (b-.65, b-.2):
            m.rail([w.pt(s, FLOORS[2]+.1, .82), w.pt(s, TOP+.85, .82), w.pt(s, TOP+.85, -.3),
                    w.pt(s, TOP, -.3)], .028, IRON, 3)
        for i in range(12):
            h = FLOORS[2]+.45+i*.37
            m.beam(w.pt(b-.65, h, .82), w.pt(b-.2, h, .82), .018, IRON, 3)


def inset(ring, d):
    """Mitred offset to the inside of a counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        n = []
        for (p, q), (r, s) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            k = hypot(r-p, s-q)
            n.append((-(s-q)/k, (r-p)/k))
        (a, b), (c, e) = n
        k = d/(1+a*c+b*e)
        out.append((x+(a+c)*k, y+(b+e)*k))
    return out


def lump(m, x0, x1, y0, y1, top, tint, cap=CURB):
    m.box((x0+x1)/2, (y0+y1)/2, DECK, x1-x0, y1-y0, top-DECK, tint, top=cap, bottom=False)


def roof(m):
    inner = inset(PLAN, .38)
    m.cap(PLAN, TOP, CORNICE, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, PLASTER)
    m.cap(inner, DECK, ROOF)

    # The long raised monitor over the main corridor, with a pale roof light.
    lump(m, 2.2, 4.1, -7.8, 5.0, 15.6, PLASTER, 'a9a08f')
    m.box(3.15, -4.6, 15.6, 1.3, 5.2, .07, glass('b9ab84'), bottom=False)
    # Stair head, open light shaft and the two small boxes by the west wall.
    lump(m, -2.75, .75, -6.7, -3.6, 15.75, PLASTER, 'd8d3bd')
    lump(m, -11.95, -9.95, -4.3, -2.0, 15.5, PLASTER)
    lump(m, -12.05, -10.1, -9.5, -7.6, 15.6, PLASTER)
    x0, x1, y0, y1 = -7.95, -6.75, -6.3, -3.2
    lump(m, x0, x1, y0, y1, 14.85, CURB)
    m.box((x0+x1)/2, (y0+y1)/2, 14.85, .7, 2.5, .05, glass('3f484c'), bottom=False)
    # Clay Street wing: two low heads, and the tall sloping bulkhead on the east wall.
    lump(m, 3.45, 5.9, 16.6, 19.2, 15.75, RUST)
    lump(m, 3.6, 7.35, 10.6, 12.4, 15.75, PLASTER)
    x0, x1, y0, y1, lo, hi = 5.95, 7.6, 14.4, 19.9, 16.5, 17.85
    m.quad((x0, y0, DECK), (x1, y0, DECK), (x1, y0, lo), (x0, y0, lo), RUST)
    m.quad((x1, y0, DECK), (x1, y1, DECK), (x1, y1, hi), (x1, y0, lo), RUST)
    m.quad((x1, y1, DECK), (x0, y1, DECK), (x0, y1, hi), (x1, y1, hi), RUST)
    m.quad((x0, y1, DECK), (x0, y0, DECK), (x0, y0, lo), (x0, y1, hi), RUST)
    m.quad((x0, y0, lo), (x1, y0, lo), (x1, y1, hi), (x0, y1, hi), '8b5c4e')
    # Thin standing frame near the south-west corner, up to the surveyed return.
    if m.detail:
        for x in (-12.0, -10.4, -8.9):
            m.beam((x, -9.75, DECK), (x, -9.75, 17.2), .045, IRON, 4)
        for z in (15.4, 16.3, 17.15):
            m.beam((-12.0, -9.75, z), (-8.9, -9.75, z), .035, IRON, 4)
        # Regular low strips beside the monitor, seen in both overhead photos.
        for i in range(17):
            m.box(5.15, -7.2+i*.85, DECK+.03, 1.3, .12, .09, '77787a', bottom=False)
        m.quad((4.14, 3.9, DECK+.1), (4.14, 4.7, DECK+.1), (4.14, 4.7, 15.5), (4.14, 3.9, 15.5), IRON)
        for x, y, h in ((-4.3, 2.8, .7), (-9.3, -11, .6), (1.2, -10.6, .8), (6.6, 8.6, .7),
                        (4.6, 21.9, .8), (-1.4, 1.2, .6)):
            m.column(x, y, DECK, .11, h, CURB, 7)
    else:
        m.box(-10.45, -9.75, 17.08, 3.1, .08, .12, IRON)
        for x in (-12.0, -8.9):
            m.box(x, -9.75, DECK, .09, .09, 3.0, IRON, top=False, bottom=False)


def plain(m, w, stations, floors, lights=()):
    """Unadorned sash windows on walls that look over lower roofs."""
    for f in floors:
        for i, s in enumerate(stations):
            z = FLOORS[f]+.85
            w.panel(s, z, .95, 1.75, ROOM if (f, i) in lights else PANE, .03)
            if m.detail:
                w.panel(s, z+.83, .95, .09, SASH, .06)
                w.box(s, z-.12, 1.15, .14, .12, STONE, .07)


def build(m):
    walls = m.walls(PLAN)
    south, north = walls[0], walls[3]
    for i, w in enumerate(walls):
        if i not in (0, 3):
            span(w, 0, w.length, BASE, TOP, SIDE)

    upper(m, south, SOUTH, SOUTH_LIT, 1.02)
    shops(m, south, [(.55, 4.15, 'florist'), (4.7, 7.7, 'store'), (8.3, 9.9, 'door'),
                     (10.5, 14.9, 'bar'), (15.5, 19.2, 'east')],
          {('florist', 1), ('bar', 0), ('bar', 2)})
    cornice(m, south, .65)
    escape(m, south, .95, 4.75)
    awning(m, south, .5, 4.2, 1.1, '8d4a42')
    awning(m, south, 14.95, 16.9, .9, 'b19d7e')
    if m.detail:
        for s in (11.2, 12.7, 14.2):                       # swan-neck shop lamps
            m.rail([south.pt(s, 3.72, .1), south.pt(s, 3.82, .75), south.pt(s, 3.6, .9)], .025, IRON, 4)
            m.column(*south.pt(s, 3.47, .9), .16, .14, IRON, 8, upper=.05)
            m.column(*south.pt(s, 3.42, .9), .11, .04, lit('ffd3a0'), 8)
        m.light(*south.pt(12.7, 3.2, 1.1), 3, 'ffc27c')
        L = south.length
        m.beam(south.pt(L-.12, -.5, .1), south.pt(L-.12, TOP-.9, .1), .06, '4d625a', 6)

    upper(m, north, NORTH, NORTH_LIT, 1.1)
    shops(m, north, [(.45, 3.1, 'clay'), (3.5, 4.5, 'door')], {('clay', 0)})
    cornice(m, north, .2)

    plain(m, walls[1], (5.0, 9.5, 14.0, 17.4), (2,), {(2, 1)})
    plain(m, walls[4], (3.5, 8.0, 12.5, 17.0), (2,), {(2, 1)})
    plain(m, walls[5], (1.9, 4.4), (1, 2), {(1, 1)})
    roof(m)
