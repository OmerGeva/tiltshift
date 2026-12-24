"""Fairmont San Francisco. Local measurements in metres. See source.json.

+X runs along Mason Street towards Sacramento, +Y faces Mason Street.
Zero is the map ground at the light court. Mason Street is about 6 m higher
and Powell Street 9 to 15 m lower.
"""
from math import cos, pi, sin
from art import (ashlar, circle, edges, glass, leaf, metal, pavers, rectangle,
                 warm, window)

PLACE = {'name': 'Fairmont San Francisco',
 'at': [-122.41030653, 37.79241825],
 'angle': 98.732,
 'group': 'attraction',
 'order': 32,
 'view': [0, -12, 33, 17.85, 57, 47],
 'detail': 54,
 'replace': [[[43.6, -36.4], [43.38, -17.79], [41.55, -17.55], [40.78, 12.86], [42.65, 12.88],
              [42.28, 31.22], [23.7, 31.01], [23.57, 29.03], [10.48, 28.9], [10.9, 31.11], [7.28, 31.16],
              [7.11, 36.69], [-9.64, 37.17], [-9.64, 31.37], [-11.35, 31.39], [-11.34, 28.45],
              [-25.35, 28.45], [-25.54, 31.01], [-43.58, 30.87], [-43.42, 12.96], [-42.08, 13.05],
              [-41.81, -18.09], [-43.58, -18.39], [-43.47, -36.69], [-41.3, -37.0], [-41.1, -65.6],
              [-42.4, -65.6], [-42.3, -81.3], [20.7, -80.8], [37.5, -80.7], [42.2, -79.9]]]}

TERRA = ashlar('eee8dc')
GRANITE = ashlar('d3cfc6')
TRIM = 'f3eee3'
SHADE = 'b9b2a4'
PLASTER = 'e4dfd3'
ROOF = 'b3b0a9'
CONCRETE = 'cbc7bd'
TOWER = 'cfcdc5'
COPPER = '8fb3a0'
UNIT = 'a4a8a6'
LAWN = '769a58'
HEDGE = leaf('4c7045')
PANE = glass('43525c')
IRON = metal('2f3436')

# Upper wall line. Survey cornice edge less an estimated 1.2 m overhang.
WALL = [(-42.8, -36.3), (-24.7, -36.3), (-24.7, -34.6), (-19, -34.6), (-19, -36.3),
        (17.2, -36.3), (17.2, -34.6), (22, -34.6), (22, -36.3), (39.8, -36.3),
        (39.8, -18.2), (38.7, -18.2), (38.7, 10.2), (39.8, 10.2), (39.8, 28.6),
        (23.2, 28.6), (23.2, 26.7), (8.9, 26.7), (8.9, 29.1), (-12, 29.1),
        (-12, 26.7), (-26.7, 26.7), (-26.7, 28.6), (-42.8, 28.6),
        (-42.8, 10.2), (-41.5, 10.2), (-41.5, -18.2), (-42.8, -18.2)]
# The granite base runs straight past the recessed side walls.
BASE = [p for p in WALL if p[0] not in (38.7, -41.5) and
        p not in ((39.8, -18.2), (39.8, 10.2), (-42.8, 10.2), (-42.8, -18.2))]
COURT = [(-22.5, -15.7), (19.7, -15.7), (19.7, 8.2), (-22.5, 8.2)]
WELL = [(-18.7, -12.2), (16.2, -12.2), (16.2, 3.8), (-18.7, 3.8)]
LEDGE, BELT, EAVE, TOP, DECK = 15.7, 19.5, 33.4, 37.6, 35.3
GARDEN = 7.0


def grow(ring, d):
    """Offset an outline made only of right angles."""
    out = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            if abs(dx) > abs(dy):
                y -= d if dx > 0 else -d
            else:
                x += d if dy > 0 else -d
        out.append((x, y))
    return out


def block(m, x0, x1, y0, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def pane(*key):
    """A few occupied rooms, the same ones at every distance."""
    n = 7
    for k in key:
        n = (n*31 + int(k)*17 + 11) % 9973
    return window('43525c') if n % 100 < 17 else PANE


def rooms(m, w, side, bays, dressed=False):
    """Second to sixth floors. Each bay is (centre, width)."""
    for row, (z, h) in enumerate(((16.7, 2.0), (20.5, 2.3), (24.0, 2.2), (27.4, 2.2), (30.7, 2.0))):
        for i, (s, width) in enumerate(bays):
            if m.detail and width > 1:
                w.panel(s, z-.28, width+.6, h+.62, TRIM, .08)
                w.box(s, z-.42, width+.9, .34, .2, TRIM, .17)
            w.panel(s, z, width, h, pane(side, row, i), .15)
            if m.detail and dressed and row == 1:
                a, b, c = (w.pt(s-1.25, z+h+.3, .4), w.pt(s+1.25, z+h+.3, .4), w.pt(s, z+h+1.05, .4))
                m.tri(a, b, c, SHADE)
                w.box(s, z+h+.12, 2.5, .42, .2, TRIM, .2)


def giant_order(m, w, places, round_=False):
    for s in places:
        if round_:
            x, y = w.xy(s, .5)
            n = 10 if m.detail else 6
            m.column(x, y, BELT+.4, .78, EAVE-BELT-1.7, TRIM, n, upper=.68, cap=False)
            m.column(x, y, EAVE-1.3, .7, 1.3, SHADE, n, upper=1.05, cap=False)
        elif not m.detail:
            w.panel(s, BELT+.4, 1.3, EAVE-BELT-.4, TRIM, .4)
        else:
            w.box(s, BELT+.4, 1.25, .5, EAVE-BELT-1.6, TRIM, .2)
            w.box(s, EAVE-1.2, 1.65, .8, 1.2, SHADE, .3)


def arcade(m, w, side, n, sill, margin):
    for i in range(n):
        s = margin + (w.length-2*margin)*(i+.5)/n
        if m.detail:
            w.arch(s, sill-.2, 3.1, 14.1-sill, SHADE, .14, 6)
        w.arch(s, sill, 2.1, 13.2-sill, pane(side, 9, i), .22, 6 if m.detail else 3)


def main_block(m):
    base = grow(BASE, .5)
    m.sides(base, -10, base, LEDGE, GRANITE)
    m.cap(base, LEDGE, TRIM, [WALL])
    m.sides(WALL, LEDGE, WALL, EAVE+.6, TERRA)

    # Entablature, projecting cornice, parapet and roof around the light court.
    soffit, lip, inner = grow(WALL, .3), grow(WALL, 1.2), grow(WALL, -.5)
    if m.detail:
        m.sides(grow(WALL, .12), EAVE, grow(WALL, .12), EAVE+.7, TRIM)
    m.sides(soffit, EAVE+.7, lip, EAVE+2.1, SHADE)
    m.sides(lip, EAVE+2.1, lip, EAVE+2.8, TRIM)
    m.sides(lip, EAVE+2.8, soffit, TOP, TRIM)
    m.cap(soffit, TOP, TRIM, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, PLASTER)
    m.cap(inner, DECK, ROOF, [COURT])
    if m.detail:
        # Anthemion crest seen against the sky from the street.
        for a, b in edges(grow(WALL, .75)):
            w = m.wall(a, b)
            n = round(w.length/1.9)
            for i in range(n if n > 1 else 0):
                s = w.length*(i+.5)/n
                p, q, r = w.pt(s-.45, TOP-.5, .1), w.pt(s+.45, TOP-.5, .1), w.pt(s, TOP+.75, -.1)
                m.tri(p, q, r, TRIM)
                m.tri(q, p, r, TRIM)
        # Rustication in the granite, then the two belt courses.
        for a, b in edges(grow(base, .06)):
            for z in (6.2, 7.7, 9.2, 10.7, 12.2, 13.7):
                m.quad((*a, z), (*b, z), (*b, z+.2), (*a, z+.2), SHADE)
    for ring, z, h, d in ((base, LEDGE-.7, .72, .35), (WALL, BELT-.1, .5, .35)):
        belt = grow(ring, d)
        m.sides(belt, z, belt, z+h, TRIM)
        if m.detail:
            m.sides(ring, z-.3, belt, z, SHADE)
            m.cap(belt, z+h, TRIM, [ring])

    def even(w, n, width=1.35):
        return [(w.length*(i+.5)/n, width) for i in range(n)]

    side = 0
    # Mason Street: three bays, recess, colonnade, recess, three bays.
    for a, b, kind in (((39.8, 28.6), (23.2, 28.6), 'end'), ((23.2, 26.7), (8.9, 26.7), 'recess'),
                       ((8.9, 29.1), (-12, 29.1), 'centre'), ((-12, 26.7), (-26.7, 26.7), 'recess'),
                       ((-26.7, 28.6), (-42.8, 28.6), 'end'),
                       # California Street, then Powell Street, then Sacramento Street.
                       ((-42.8, 28.6), (-42.8, 10.2), 'end'), ((-41.5, 10.2), (-41.5, -18.2), 'long'),
                       ((-42.8, -18.2), (-42.8, -36.3), 'end'), ((-42.8, -36.3), (-24.7, -36.3), 'end'),
                       ((-24.7, -34.6), (-19, -34.6), 'porch'), ((-19, -36.3), (17.2, -36.3), 'court'),
                       ((17.2, -34.6), (22, -34.6), 'porch'), ((22, -36.3), (39.8, -36.3), 'end'),
                       ((39.8, -36.3), (39.8, -18.2), 'end'), ((38.7, -18.2), (38.7, 10.2), 'long'),
                       ((39.8, 10.2), (39.8, 28.6), 'end')):
        w = m.wall(a, b)
        side += 1
        mason = side < 6
        if kind == 'end':
            step = (w.length-1.5)/3
            rooms(m, w, side, [(.75+step*(i+.5), 1.4) for i in range(3)], True)
            giant_order(m, w, [.75+step*i for i in range(4)])
        elif kind == 'recess':
            q = w.length
            rooms(m, w, side, [(1.1, .7), (q*.27, 1.35), (q*.5, 1.35), (q*.73, 1.35), (q-1.1, .7)])
        elif kind == 'centre':
            rooms(m, w, side, [(w.length*t, 1.5) for t in (.27, .5, .73)], True)
            giant_order(m, w, [.95, 3.1, 8.05, 12.85, 17.8, 19.95], True)
        elif kind == 'long':
            rooms(m, w, side, even(w, 8))
        elif kind == 'court':
            rooms(m, w, side, even(w, 9))
            giant_order(m, w, [.8+(w.length-1.6)*i/9 for i in range(10)])
        else:
            for row, z in enumerate((16.4, 20.2, 23.7, 27.1, 30.4)):
                w.panel(w.length/2, z, w.length-.8, 2.5, PANE, .1)
                if pane(side, row, 0) != PANE:
                    w.panel(w.length*.3, z+.8, 1.1, 1.6, pane(side, row, 0), .16)
                if m.detail:
                    w.box(w.length/2, z-.4, w.length, 1.5, .25, TRIM, .75)
                    w.panel(w.length/2, z-.1, w.length, .9, IRON, 1.55)
        # Tall arched windows of the public rooms.
        if kind in ('end', 'recess', 'long', 'court'):
            shift = {'long': 1.8 if side < 10 else 1.6}.get(kind, .5)
            (ax, ay), (bx, by) = w.xy(0, shift), w.xy(w.length, shift)
            low = m.wall((ax, ay), (bx, by))
            arcade(m, low, side, {'end': 3, 'recess': 3, 'long': 8, 'court': 9}[kind],
                   7.6 if mason else 8.4, .9)
    # Exposed plinth below the granite on the two steep side streets.
    for a, b, n in (((-43.3, 14), (-43.3, -35), 9), ((40.3, -35), (40.3, 8), 8)):
        w = m.wall(a, b)
        for i in range(n if m.detail else 0):
            w.panel(w.length*(i+.5)/n, 3.0, 2.9, 2.4, pane(41, a[0] > 0, i), .1)


def portico(m):
    x0, x1, y0, y1 = -12.6, 9.4, 29.5, 38.3
    block(m, -8.8, 5.6, y0, 35.6, 3, 13.4, GRANITE, False)
    for x in (x0, 5.4):                       # rusticated corner piers
        block(m, x, x+4, 34.3, y1, 3, 13.4, GRANITE, False)
        block(m, x+.5, x+3.5, y0, 34.3, 3, 13.4, GRANITE, False)
        side = m.wall((x+.5, 34.3), (x+.5, y0)) if x < 0 else m.wall((x+3.5, y0), (x+3.5, 34.3))
        if m.detail:
            side.arch(2.4, 4.4, 2.9, 7.4, SHADE, .05, 6)
        side.arch(2.4, 4.4, 2.2, 6.9, PANE, .1, 6 if m.detail else 3)
        if m.detail:
            for z in (6.3, 7.7, 9.1, 10.5, 11.9):
                block(m, x-.18, x+4.18, 34.2, y1+.18, z, z+.95, GRANITE)
    block(m, x0-.1, x1+.1, y0, y1+.1, 13.4, 15.0, GRANITE, False)
    # Projecting cornice with a balustraded terrace behind it.
    ring = [(x0-.1, y0), (x1+.1, y0), (x1+.1, y1+.1), (x0-.1, y1+.1)]
    lip = [(x0-.8, y0), (x1+.8, y0), (x1+.8, y1+.8), (x0-.8, y1+.8)]
    m.sides(ring, 14.9, lip, 15.5, SHADE)
    m.sides(lip, 15.5, lip, 16.1, TRIM)
    m.cap(lip, 16.1, GRANITE)
    for x in (x0, x1-3.6):
        block(m, x, x+3.6, y1-1.2, y1, 16.1, 18.2, GRANITE)
    for x in (x0, x1-.6):
        block(m, x, x+.6, y0+.4, y1-1.2, 16.1, 17.7, GRANITE)
    block(m, x0+3.6, x1-3.6, y1-.7, y1-.1, 17.3, 17.7, TRIM)
    if m.detail:
        for i in range(24):
            block(m, -8.8+i*.62, -8.55+i*.62, y1-.55, y1-.25, 16.1, 17.3, TRIM)
    else:
        block(m, x0+3.6, x1-3.6, y1-.6, y1-.3, 16.1, 17.3, SHADE)
    front = m.wall((5.6, 35.6), (-8.8, 35.6))
    front.arch(7.2, 4.4, 4.6, 8.4, SHADE, .06, 8)
    front.arch(7.2, 4.4, 3.8, 7.9, glass('3a3f40'), .12, 8)
    front.panel(7.2, 5.0, 2.6, 2.9, warm('ffcf8f'), .2)
    for s in (2.6, 11.8):
        front.panel(s, 4.4, 2.3, 5.4, glass('3a3f40'), .1)
        front.panel(s, 6.0, 1.2, 1.9, warm('f2b974'), .18)
    for s in (.95, 4.4, 5.9-.2, 8.9-.2, 10.0, 13.45):
        x, y = front.xy(s, 1.5)
        n = 10 if m.detail else 5
        if m.detail:
            m.column(x, y, 3, .75, 3.4, GRANITE, 4, cap=False, phase=pi/4)
            m.box(x, y, 12.6, 1.4, 1.3, .8, SHADE, top=False)
        m.column(x, y, 6.4 if m.detail else 3, .55, 6.2 if m.detail else 10.4, TRIM, n, upper=.48, cap=False)

    # Arched black canopy across the drive. It carries no lettering.
    cloth, y2, y3 = '24272a', 37.9, 44.9
    n = 6 if m.detail else 3
    arc = [(-4.8+6.4*i/n, 9.7+1.25*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((a, y2, za), (b, y2, zb), (b, y3, zb), (a, y3, za), cloth)
        m.quad((b, y3, 9.0+zb-9.7), (a, y3, 9.0+za-9.7), (a, y3, za), (b, y3, zb), cloth)
        m.quad((a, y3-.1, za-.12), (b, y3-.1, zb-.12), (b, y2, zb-.12), (a, y2, za-.12), 'd9cfba')
        if m.detail:
            for drop in (0, .7):
                m.beam((a, y3+.03, za-drop), (b, y3+.03, zb-drop), .07, 'e9e5da', 4)
    for x, flip in ((-4.8, 1), (1.6, 0)):
        p = [(x, y2, 9.0), (x, y3, 9.0), (x, y3, 9.7), (x, y2, 9.7)]
        m.quad(*(p[::-1] if flip else p), cloth)
        if m.detail:
            m.beam((x, y3-.2, 3), (x, y3-.2, 10.1), .13, metal('8f7443'), 5)
            block(m, x-.35, x+.35, y3-.55, y3+.15, 3, 6.2, GRANITE)
    if m.detail:
        for y in (39.5, 41.5, 43.5):
            m.light(-1.6, y, 9.0, 5, 'ffc27a', True)
        # A row of angled flags, simplified to plain colours.
        tints = ('b5333a', 'f0efe8', '2f5b93', 'e4b63c', '3f7f55', 'c8553a')
        for i in range(16):
            x = -11.6+i*1.33
            a, b = (x, y1-.4, 17.7), (x, y1+1.7, 20.9)
            m.wire(a, b, .05, 'b9b6ad')
            q = (x, b[1]-.2, b[2]-1.5)       # hangs almost upright, facing Mason Street
            c, d = (x+1.2, q[1]+.15, q[2]-.35), (x+1.2, b[1]+.15, b[2]-.35)
            tint = tints[(i*5) % 6]
            m.quad(q, c, d, b, tint)
            m.quad(b, d, c, q, tint)
        for x in (-10.3, 6.3):               # two poles found in the laser survey
            m.wire((x, 24.7, DECK), (x, 24.7, 48), .1, 'e8e6df')
            for s in (1, -1):
                p = [(x, 24.7, 46), (x+2.6, 24.3, 45.8), (x+2.6, 24.3, 47.5), (x, 24.7, 47.7)]
                m.quad(*p[::s], 'c4484a' if x < 0 else 'eeeae0')


def court_and_roof(m):
    m.sides(COURT[::-1], 14.9, COURT[::-1], DECK, PLASTER)
    m.cap(COURT, 14.9, ROOF, [WELL])
    m.sides(WELL[::-1], 12.4, WELL[::-1], 14.9, PLASTER)
    m.cap(WELL, 12.4, 'c9c6bd')
    for x in (-12.5, -1.25, 10.1):            # Laurel Court domes
        m.dome(x, -4.3, 12.4, 5.5, 3.3, 'e9e6dd', 20 if m.detail else 10, 4 if m.detail else 2)
    if m.detail:
        for k, (a, b) in enumerate(edges(COURT[::-1])):
            w = m.wall(a, b)
            n = round(w.length/3.6)
            for row in range(5):
                w.row(n, 16.4+row*3.7, 1.9, 1.2, lambda i, r=row: pane(50+k, r, i), .6, .06)

    def rect(x0, x1, y0, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    def attic(ring, z, top, rows, key):
        m.prism(ring, z, top, PLASTER, cap=ROOF)
        if m.detail:
            band = grow(ring, .15)
            m.sides(band, top-.4, band, top+.1, TRIM)
            m.cap(band, top+.1, TRIM, [grow(ring, -.3)])
        for k, (a, b) in enumerate(edges(ring)):
            w = m.wall(a, b)
            n = max(1, round(w.length/3.7))
            for r, sill in enumerate(rows):
                if not m.detail and r < len(rows)-1:
                    continue
                w.row(n, sill, 1.6, 1.3, lambda i, r=r: pane(key, k, r, i), .5, .07)

    # Seventh floor, then the taller southeast penthouse and its copper roofs.
    attic(rect(-40.6, -26.4, -5.5, 26), DECK, 38.7, (36.4,), 60)
    attic(rect(-40.4, -23.0, -34.5, -5.5), DECK, 44.2, (37.0, 40.8), 61)
    attic([(-17.6, -34.4), (5.8, -34.4), (5.8, -26.8), (1.3, -26.8), (1.3, -16.8), (-17.6, -16.8)],
          DECK, 44.2, (37.0, 40.8), 62)
    block(m, -23, -17.6, -33.8, -28, DECK, 40, PLASTER, ROOF)
    block(m, -39.3, -30.3, -25.6, -17, 44, 47, PLASTER)
    a, b = rectangle(-34.8, -21.3, 9.4, 9), rectangle(-34.8, -21.3, 6, 5)
    m.prism(a, 47, 48.5, COPPER, roof=b)
    n = 20 if m.detail else 10
    m.column(-21.7, -24.1, DECK, 4.2, 11.4, PLASTER, n, cap=False)
    m.lathe(-21.7, -24.1, [(4.5, 46.7), (3.9, 47.5), (2.3, 48.1), (0, 48.4)], COPPER, n)
    # Plant rooms and lift heads placed from laser returns.
    for x0, x1, y0, y1, top in ((23.7, 29.8, -11.5, -4.6, 41), (30.4, 37, -11.5, -4.6, 41),
                               (23.7, 30.5, -2.2, 9.4, 39.4), (12.7, 17, 8.8, 16.4, 39),
                               (17, 21, 8.8, 14.7, 43.5), (-38.4, -31.4, 6.1, 14.2, 43.9),
                               (13.7, 21.4, -24.4, -17.8, 43.2), (24.5, 28.7, -24, -14.3, 38.9)):
        block(m, x0, x1, y0, y1, DECK if top < 43.8 else 38.6, top, 'cfcac0', 'a9a7a1')
    if m.detail:
        for x, y, w, d, h in ((31, 17, 2.8, 2.6, 1.8), (32, -25.2, 3.6, 3, 2.1), (13.4, -26, 14.2, 2, 3.5),
                              (33, 1.8, 2.2, 2, 3.2), (-22, 11.8, 4, 2, 1.9)):
            m.box(x, y, DECK, w, d, h, UNIT, bottom=False)


def podium(m):
    # Terrace over the former Plunge, bounded by California and Powell streets.
    ring = [(-42.6, -81.3), (20.1, -81.3), (20.1, -50.2), (25, -50.2), (25, -36.8), (-42.6, -36.8)]
    m.sides(ring, -18, ring, GARDEN+.9, CONCRETE)
    inner = grow(ring, -.4)
    m.cap(ring, GARDEN+.9, TRIM, [inner])
    m.sides(inner[::-1], GARDEN, inner[::-1], GARDEN+.9, CONCRETE)
    well = [(-26, -57.2), (-17.2, -57.2), (-17.2, -52.4), (-26, -52.4)]
    m.cap(inner, GARDEN, 'bab6ad', [well])
    m.sides(well[::-1], 3.8, well[::-1], GARDEN, CONCRETE)
    m.cap(well, 3.8, ROOF)
    block(m, 25, 40, -42.6, -36.8, -14, 15.1, TOWER, ROOF)
    for a, b, n, rows, key in ((ring[5], ring[0], 9, ((-2.6, 2.6), (2.4, 2.4)), 71),
                               (ring[0], ring[1], 12, ((-6.2, 2.8), (-1.4, 2.4), (3.0, 2.4)), 72)):
        w = m.wall(a, b)
        for r, (z, h) in enumerate(rows):
            w.row(n, z, h, 3.4, lambda i: pane(key, r, i), .6, .1)
        if m.detail:
            for z in (.9, 5.9):
                w.box(w.length/2, z, w.length, .3, .35, TRIM, .1)
    block(m, -32.6, -26, -62, -36.8, GARDEN, 9.8, PLASTER, ROOF)
    block(m, -5.8, 3.8, -38.8, -36.5, GARDEN, 14.7, TERRA, TRIM)
    if m.detail:
        w = m.wall((-5.8, -38.8), (3.8, -38.8))
        for i in range(3):
            w.arch(1.8+3*i, 8.2, 2.1, 5.2, pane(76, i, 0), .1, 6)
        w.box(4.8, 14.1, 10.2, .7, .6, TRIM, .2)
    # Corner event pavilion with its low, pale pyramid roof.
    c = [(-42.8, -81.5), (-24.2, -81.5), (-24.2, -65.6), (-42.8, -65.6)]
    m.sides(c, GARDEN, c, 11.1, PLASTER)
    for k, (a, b) in enumerate(edges(c)):
        w = m.wall(a, b)
        w.row(5, 8.0, 2.4, 2.5, lambda i: pane(75, k, i), .7, .08)
        m.tri((*a, 11.1), (*b, 11.1), (-33.5, -73.5, 12.7), 'efede6')

    # Roof garden: quartered lawn, round pool and the trees the laser recorded.
    m.quad(*[(*p, GARDEN+.06) for p in rectangle(-2, -70, 38, 20)], pavers('cdbfa9'))
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = -2, -70
            path = [(x+sx*2, y+sy*5), (x+sx*5.4, y+sy*1.4), (x+sx*16.5, y+sy*1.4),
                    (x+sx*16.5, y+sy*9), (x+sx*2, y+sy*9)]
            if sx*sy < 0:
                path.reverse()
            m.prism(path, GARDEN, GARDEN+.3, LAWN)
    n = 16 if m.detail else 8
    m.column(-2, -70, GARDEN, 2.7, .75, TRIM, n)
    m.cap(circle(-2, -70, 2.25, n), GARDEN+.85, glass('58b4cf'))
    for x, y, h in ((-14, -67.6, 15), (-11.8, -74.4, 13.5), (2.2, -68.2, 12.5),
                    (14, -60.6, 6), (13.4, -73, 7), (14.6, -66, 5.5)):
        m.tree(x, y, GARDEN+.3, h)
    if m.detail:
        for i in range(6):                    # row of white terrace parasols
            x, y = -21.8, -78.5+i*2.9
            m.column(x, y, 9.3, 1.25, .6, 'f4f2ec', 6, upper=0)
            m.beam((x, y, GARDEN), (x, y, 9.4), .05, 'd8d5cc', 3)
        for x in (-15.4, -7.4, -.8, 7.4):     # shrubs along the planter
            m.ellipsoid(x, -59.4, 8.2, 1.5, 1.3, 1.3, HEDGE, 7, 4)
        m.box(-20, -44, GARDEN, 3.6, 4, 1.1, UNIT, bottom=False)
    # Low roofs, stepped deck and long planter at their surveyed positions.
    block(m, -4, 2, -42.3, -38.8, GARDEN, 9.2, PLASTER, ROOF)
    block(m, 2, 15, -42, -40, GARDEN, 8.5, PLASTER, ROOF)
    block(m, -16.4, 19.6, -55.8, -52.4, GARDEN, 7.5, TRIM, ROOF)
    block(m, -14.6, 11, -58, -55.8, GARDEN, 8.8, TRIM, HEDGE)


def tower(m):
    # Lower guest-room slab, taller lift core facing the old hotel.
    x0, x1, y0, y1, crown = 20.4, 41.1, -80.0, -56.3, 80.9
    block(m, x0, x1, y0, -50.2, -18, crown, TOWER, ROOF)
    core = [(23.4, -56.3), (40.6, -56.3), (40.6, -42.6), (23.4, -42.6)]
    m.prism(core, -14, 87, TOWER, cap=ROOF)
    for ring, z in (([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], crown), (core, 87)):
        m.sides(ring, z, ring, z+1.1, TOWER)
        inside = grow(ring, -.35)
        m.sides(inside[::-1], z, inside[::-1], z+1.1, TOWER)
        m.cap(ring, z+1.1, TRIM, [inside])
    if m.detail:
        rail = grow(core, -.2)
        for a, b in edges(rail):
            m.wire((*a, 89.6), (*b, 89.6), .06, 'd9d9d3')
            m.wire((*a, 88), (*a, 89.6), .05, 'd9d9d3')
    floors, step = 24, 2.95
    for k, (a, b) in enumerate((((x0, -50.6), (x0, y0+.3)), ((x1, y0+.3), (x1, -50.6)))):
        w = m.wall(a, b)
        bays = 9
        pitch = w.length/bays
        for r in range(floors):
            z = 8.2+r*step
            if m.detail:
                w.panel(w.length/2, z-.62, w.length, .42, SHADE, .06)
            else:                             # one dark strip behind the piers
                w.panel(w.length/2, z, w.length, 1.85, PANE, .1)
            for i in range(bays):
                paint = pane(80+k, r, i)
                if m.detail or paint != PANE:
                    w.panel(pitch*(i+.5), z, pitch*.62, 1.85, paint, .1 if m.detail else .2)
        for i in range(bays+1):
            s = min(max(pitch*i, .25), w.length-.25)
            if m.detail:
                w.box(s, 6.6, .42, .9, crown-7.6, TRIM, .4)
            else:
                w.panel(s, 6.6, pitch*.38, crown-7.6, TRIM, .6)
        w.box(w.length/2, crown-1, w.length, 1.1, 1, TRIM, .35)
        w.row(5, -4, 3, 3.6, PANE, 1, .1)
    # Powell Street end: glazed outside lift between two columns of rooms.
    w = m.wall((x0, y0), (x1, y0))
    for r in range(floors):
        for i, s in enumerate((3.2, 17.5)):
            w.panel(s, 8.2+r*step, 2.2, 1.7, pane(83, r, i), .08)
    block(m, 28.2, 33.4, -81.2, -79.8, -18, 87, glass('6f8a96'), TOWER)
    for s in (7.65, 10.4, 13.15):
        w.box(s, -15, .35, .5, 101.8, TRIM, 1.25)
    m.column(30.8, -77.4, crown, 3, 6.2, TOWER, 16 if m.detail else 8, cap=ROOF)
    m.wire((30.8, -77.4, 87), (30.8, -77.4, 92), .12, 'd9d9d3')
    # Core end: nearly blank, with one file of windows and a high balcony.
    w = m.wall((40.6, -42.6), (23.4, -42.6))
    for r in range(16):
        w.panel(11.2, 32+r*step, 1.9, 1.25, pane(84, r, 0), .08)
    w.panel(11.2, 79.8, 3.4, 2.2, PANE, .08)
    w.box(11.2, 79.1, 4.2, 1.5, 1.0, IRON, .7)


def forecourt(m):
    """Raised beds, clipped trees and corner awning on the Mason Street drive."""
    with m.drape():
        for x0, x1, y0, y1 in ((-35, -22.2, 30.2, 43.6), (20.2, 27.8, 30.2, 43.6), (34.2, 38.4, 30.2, 43.6)):
            m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .3, LAWN)
    n = 14 if m.detail else 8
    for x, y, top in ((-25.6, 41.1, 16.4), (22.8, 41, 15.3)):
        m.lathe(x, y, [(2.3, 5.6), (3, 8), (3.1, 10.5), (2.6, top-2.5), (1.5, top-.7), (0, top)], HEDGE, n)
    # Shrub masses against the granite, then the hedge towards Sacramento Street.
    for x, y, rx, ry, top in ((-32.6, 33.6, 3, 1.9, 13.6), (-27.4, 32.2, 3.2, 1.8, 11.6), (-23.8, 34.2, 2, 2.4, 13.6),
                              (15.6, 31.8, 2.4, 1.6, 11.8), (20, 33.2, 3, 2.6, 11.8), (24.6, 33.2, 2.3, 2.8, 10.6)):
        m.ellipsoid(x, y, (top+5.4)/2, rx, ry, (top-5.4)/2, HEDGE, 10 if m.detail else 6, 5 if m.detail else 3)
    block(m, 38.6, 41, 30.2, 43.6, 4, 8.6, HEDGE)
    # Dark awning over the diagonal path to the California Street corner.
    (ax, ay), (bx, by), half = (-36.7, 29.6), (-40.2, 42.6), 1.4
    a0, a1, am = (ax-half, ay), (ax+half, ay), (ax, ay)
    b0, b1, bm = (bx-half, by), (bx+half, by), (bx, by)
    cloth, low, eave, ridge = '24272a', 8.6, 9.3, 10.3
    m.quad((*b0, eave), (*a0, eave), (*am, ridge), (*bm, ridge), cloth)
    m.quad((*a1, eave), (*b1, eave), (*bm, ridge), (*am, ridge), cloth)
    m.quad((*a0, low), (*a0, eave), (*b0, eave), (*b0, low), cloth)
    m.quad((*b1, low), (*b1, eave), (*a1, eave), (*a1, low), cloth)
    m.quad((*b1, low), (*b0, low), (*b0, eave), (*b1, eave), cloth)
    m.tri((*b1, eave), (*b0, eave), (*bm, ridge), cloth)
    if m.detail:
        for t in (.02, .5, .97):
            for side in (-half+.1, half-.1):
                x, y = ax+(bx-ax)*t+side, ay+(by-ay)*t
                m.beam((x, y, 5), (x, y, 9.3), .07, IRON, 4)


def build(m):
    main_block(m)
    portico(m)
    court_and_roof(m)
    podium(m)
    tower(m)
    forecourt(m)
