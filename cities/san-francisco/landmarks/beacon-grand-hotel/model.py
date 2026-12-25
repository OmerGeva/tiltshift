"""Beacon Grand, the former Sir Francis Drake Hotel, 450 Powell Street.

Local metres. +Y runs up Powell Street towards Sutter Street, -X faces Powell.
Heights are above the 30 m contour, close to the middle of the Powell frontage.
See source.json for what was measured and what was judged by eye.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brass, brick, clay, edges, glass, lit, metal, rectangle,
                 warm, window)

PLACE = {'name': 'Beacon Grand Hotel',
 'at': [-122.40825, 37.78899],
 'angle': 9.0,
 'group': 'building',
 'view': [-4, 0, 46, 18.35, 56, 128],
 'detail': 54,
 'anchor': [-8.4, 0, 98],
 'replace': [[[18.34, 8.36], [18.17, 4.11], [14.06, 4.09], [14.64, -2.83], [18.14, -3.78],
              [18.18, -20.87], [-16.98, -20.98], [-16.94, -12.3], [-17.07, -12.3],
              [-17.05, 12.5], [-17.01, 21.01], [18.03, 21.17]]]}

BRICK = brick('d6c09a')
DEEP = brick('b08f62')
STONE = ashlar('e3d7c5')
TRIM = 'e6dccb'
STUCCO = 'e2d5b6'
ROOF = 'c9c4b8'
DARK = glass('2b343d')
PANES = [glass('41505a'), glass('4c5c64'), glass('36434d')]
SHADE = 'b9b9a6'
FRAME = '6e5f50'
IRON = metal('5b4a41')
FIRST, RISE = 16.0, 3.35          # first typical guest floor and floor pitch
WING, SKY, CAP = 57.7, 74.2, 79.0  # wing roof, sky lounge floor, terrace roof


def chamfer(x0, y0, x1, y1, c):
    return [(x0+c, y0), (x1-c, y0), (x1, y0+c), (x1, y1-c),
            (x1-c, y1), (x0+c, y1), (x0, y1-c), (x0, y0+c)]


def chance(*key):
    n = 17
    for k in key:
        n = (n*131+int(k)*7919+53) % 100003
    return n % 997/997


def opening(m, w, s, z, wd, h, key, trim=True):
    """One guest room window. Occupied rooms are the same at both scales."""
    r = chance(*key)
    pane = window('57605f') if r < .13 else PANES[int(r*100) % 3]
    w.panel(s, z, wd, h, pane, .07)
    if m.detail and trim:
        if r > .55:
            w.panel(s, z+h*.52, wd, h*.48, SHADE, .1)
        w.panel(s, z+h*.48, wd, .1, FRAME, .125)
        w.panel(s, z-.24, wd+.34, .22, TRIM, .14)


def rooms(m, w, side, bays, rows, width=1.35, first=0):
    for k in range(first, rows):
        for i, s in enumerate(bays):
            opening(m, w, s, FIRST+RISE*k+.75, width, 2.0, (side, k, i))


def gothic(m, w, s, z, wd, h, tint, out, n=4):
    """A pointed head drawn as one flat shape."""
    n = n if m.detail else 1
    a, b = w.pt(s-wd/2, z, out), w.pt(s+wd/2, z, out)
    left = [w.pt(s-wd/2*(1-(t/n)**1.7), z+h*t/n, out) for t in range(n+1)]
    right = [w.pt(s+wd/2*(1-(t/n)**1.7), z+h*t/n, out) for t in range(n+1)]
    for t in range(n):
        m.quad(left[t], right[t], right[t+1], left[t+1], tint)


def crest(m, w, z, bays, half):
    """Stepped terra cotta parapet over the ends of a wing."""
    w.box(w.length/2, z-.6, w.length, .5, 1.5, TRIM, .02)
    if m.detail:
        for s in bays:
            for d in (-half, half):
                w.box(s+d, z-7.4, .42, .34, 8.8, TRIM, .1)
            w.panel(s, z-4.12, 1.35, 1.12, DARK, .08)
            gothic(m, w, s, z-1.55, 1.35, 1.15, 'cfc0a8', .3)


def base(m, w, side, bays, red=(), door=None):
    """Shops, tall public rooms and the pale terra cotta storeys above."""
    L = w.length
    w.panel(L/2, -2.6, L, 18.2, STONE, .05)
    w.box(L/2, 5.55, L, .5, .4, TRIM, .12)
    w.box(L/2, 12.05, L, .4, .3, TRIM, .1)
    for i, s in enumerate(bays):
        r = chance(side, i, 77)
        w.panel(s, 6.75, 1.95, 4.5, window('6a6558') if r < .4 else PANES[i % 3], .1)
        w.panel(s, 13.05, 1.25, 1.95, PANES[(i+1) % 3], .1)
        if m.detail:
            w.panel(s, 9.7, 1.95, .5, brass('9b7a4a'), .15)
            w.panel(s, 6.75, .09, 4.5, FRAME, .15)
            w.panel(s, 12.4, 1.35, .5, 'cdbfa9', .13)
            gothic(m, w, s, 15.02, 1.5, 1.25, TRIM, .16)
            for d in (-1.3, 1.3):
                w.box(s+d, 5.95, .3, .34, 10.1, TRIM, .14)
        if door and door[0] < s < door[1]:
            continue
        wine = i in red
        w.panel(s, -2.2, 2.45, 6.3, metal('6f2430') if wine else metal('1c1d1f'), .1)
        w.panel(s, .9, 2.05, 2.7, window('6b6250') if r > .45 else DARK, .14)
        if not wine:
            a, b = s-1.33, s+1.33
            m.quad(w.pt(a, 3.55, 1.35), w.pt(b, 3.55, 1.35), w.pt(b, 4.95, .12), w.pt(a, 4.95, .12), '26272a')
            m.quad(w.pt(b, 3.55, 1.35), w.pt(a, 3.55, 1.35), w.pt(a, 4.95, .11), w.pt(b, 4.95, .11), '26272a')
            if m.detail:
                for u in (a, b):
                    e = [w.pt(u, 3.55, .12), w.pt(u, 3.55, 1.35), w.pt(u, 4.95, .12)]
                    m.tri(*e, '26272a')
                    m.tri(*e[::-1], '26272a')
        elif m.detail:
            w.box(s, 4.1, 2.6, .4, .45, '7f2c39', .2)


def marquee(m, w):
    s, width = 21.9, 9.8
    w.panel(s, -2, 5.4, 5.8, 'b9ab96', .12)
    w.panel(s, -1, 4.2, 4.3, warm('ffd7a0'), .16)
    w.box(s, 3.95, width, 3.1, 1.55, 'eadfc9', 1.6, top='7a746a')
    w.panel(s, 4.2, 5.6, 1.0, '20232b', 3.2)
    if m.detail:
        w.panel(s, 0, .16, 3.3, brass('b48d4e'), .2)
        w.panel(s, 2.2, 4.2, .2, brass('b48d4e'), .2)
        for i in range(17):
            u = s-width/2+(i+.5)*width/17
            gothic(m, w, u, 3.42, .5, .55, 'f1e8d6', 3.17, 3)
        for d in (-4.7, -3.1, 3.1, 4.7):
            w.box(s+d, 3.7, .42, .42, 2.5, 'eee4d0', 3.12)
            x, y = w.xy(s+d, 3.12)
            m.column(x, y, 6.2, .3, .45, brass('8d7447'), 6)
        for d in (-3.3, 3.3):
            w.box(s+d, 1.7, .34, .34, 1.1, lit('ffb75e'), .5)
        for d in (-3, 0, 3):
            x, y = w.xy(s+d, 1.9)
            m.light(x, y, 3.7, 5.5, 'ffc27c')


def shaft(m):
    """The three brick volumes, cut only where another one covers them."""
    north = [(-17, 12.5), (-17, 21.05), (18.15, 21.05), (18.25, 4.15), (.9, 4.15), (.9, 12.5)]
    north = north[::-1]
    south = rectangle(-8.05, -16.65, 17.9, 8.7)
    body = rectangle(-8.05, .1, 17.9, 24.8)
    m.prism(north, -3.5, WING, BRICK, ROOF)
    m.prism(south, -3.5, WING, BRICK, ROOF)
    m.prism(body, -3.5, SKY, BRICK, ROOF)

    # Powell Street, from Sutter Street down the hill.
    west = m.wall((-17, 21.05), (-17, -21))
    ends = [1.65, 4.4, 7.15]
    far = [42.05-s for s in ends[::-1]]
    middle = [10.35] + [14.05+3.42*i for i in range(5)] + [31.6]
    rooms(m, west, 1, ends, 12)
    rooms(m, west, 1, middle, 17)
    rooms(m, west, 2, far, 12)
    base(m, west, 1, ends+middle+far, red=(9, 10, 11, 12), door=(16.4, 27))
    marquee(m, west)
    # Continuous pale ribs mark the two narrow bays beside the central five.
    for s in (middle[0], middle[-1]):
        for d in (-1.3, 1.3):
            west.box(s+d, 15.5, .36, .4, SKY-15.5, TRIM, .1)
        if m.detail:
            for k in range(16):
                west.panel(s, FIRST+RISE*k+2.98, 1.35, .85, DEEP, .09)
    for s in middle[1:-1]:
        west.panel(s, 52.75, 1.75, 1.1, TRIM, .12)
        for k in range(12, 16):
            west.panel(s, FIRST+RISE*k+2.75, 1.35, 1.35, DARK, .06)
        gothic(m, west, s, 72.45, 1.35, 1.35, TRIM, .12)
        for d in ((-1.1, 1.1) if m.detail else ()):
            west.box(s+d, 53, .28, .3, SKY-53, TRIM, .08)
    west.box(21.05, SKY-.35, 24.9, .55, .45, TRIM, .12)

    # Wings: Sutter Street, the courtyard sides, and the south end.
    sutter = m.wall((18.15, 21.05), (-17, 21.05))
    n = 11
    bays = [35.15*(i+.5)/n for i in range(n)]
    rooms(m, sutter, 3, bays, 12)
    base(m, sutter, 3, bays)
    for i in (3, 8):
        sutter.box(35.15*i/n, 15.5, .3, .28, WING-15.5, TRIM, .06)
    crest(m, sutter, WING+.4, bays, 1.2)
    crest(m, m.wall((-17, 21.05), (-17, 12.5)), WING+.4, ends, 1.1)
    crest(m, m.wall((-17, -12.3), (-17, -21)), WING+.4, [1.55, 4.3, 7.05], 1.1)
    lot = m.wall((18.25, 4.15), (18.15, 21.05))
    rooms(m, lot, 4, [2.6, 6.4, 10.4, 14.3], 12, first=6)
    court = m.wall((.9, 4.15), (18.25, 4.15))
    rooms(m, court, 5, [2, 5.3, 8.7, 12.1, 15.4], 12, first=1)
    end = m.wall((-17, -21), (.9, -21))
    rooms(m, end, 6, [2.2, 5.6, 9, 12.4, 15.7], 12, first=3)
    east = m.wall((.9, -21), (.9, 12.5))
    rooms(m, east, 7, [1.9, 5.2], 12, first=1)
    rooms(m, east, 7, [10.5+3.05*i for i in range(5)], 17, first=1)
    rooms(m, east, 8, [27.1, 31.1], 17, first=13)
    for s in [10.5+3.05*i for i in range(4)]:
        for k in range(12, 16):
            east.panel(s, FIRST+RISE*k+2.75, 1.35, 1.35, DARK, .06)
    for w, z in ((lot, WING+.4), (court, WING+.4), (end, WING+.4),
                 (m.wall((.9, -21), (.9, -12.3)), WING+.4)):
        w.box(w.length/2, z-.6, w.length, .45, 1.4, TRIM, .02)
    east.box(21.1, SKY-.35, 24.8, .5, .45, TRIM, .1)


def lounge(m):
    """The recessed glass room at the top and the terrace slab above it."""
    m.box(-8.05, 7.75, SKY, 17.9, 9.5, CAP-SKY, BRICK, top=False, bottom=False)
    room = rectangle(-8.05, -4.35, 15.2, 14.7)
    m.sides(room, SKY, room, 78.2, DARK)
    for j, w in enumerate(m.walls(room)):
        if j == 2:
            continue
        n = 4 if j == 0 else 5
        for i in range(n):
            s = w.length*(i+.5)/n
            if chance(j, i, 5) < .5:
                w.panel(s, SKY+1.0, w.length/n*.5, 1.6, window('5d5a50'), .05)
        if m.detail:
            for i in range(n+1):
                w.box(w.length*i/n, SKY, .16, .16, 4, 'c9c6bb', .05)
            w.panel(w.length/2, SKY+2.9, w.length, .13, 'c9c6bb', .1)
    m.box(-8.05, -4.65, 78.1, 18.3, 15.3, .9, STUCCO)
    for x in (-16.4, .3):
        for y in (-11.7, -4.5):
            m.column(x, y, SKY, .36, 4, STUCCO, 8, cap=False)
    # Solid northern bays carry the vertical stripes up past the lounge.
    for w in (m.wall((-17, 12.5), (-17, 3)), m.wall((.9, 3), (.9, 12.5))):
        for i, s in enumerate((2, 4.75, 7.5)):
            opening(m, w, s, SKY+.8, 1.35, 2.2, (9, i, w.a[0]+20))
    # Pierced terrace parapet with heavy corner piers.
    ring = rectangle(-8.05, .1, 18.1, 25)
    m.cap(ring, CAP, ROOF)
    for j, w in enumerate(m.walls(ring)):
        L = w.length
        w.box(L/2, CAP-.1, L, .45, 1.5, TRIM, -.22)
        for s in (.85, L-.85):
            w.box(s, CAP-.5, 1.7, 1.7, 3.1, STONE, -.8)
        if m.detail:
            for s in (2.6, L-2.6):
                for u in (-.38, .38):
                    for z in (CAP+.2, CAP+.85):
                        w.panel(s+u, z, .42, .42, 'a18f75', .035)
            n = 6 if j % 2 else 4
            for i in range(n):
                w.box(3.8+(L-7.6)*i/(n-1), CAP-.9, .8, .6, 2.9, STUCCO, -.18)


def bays(m):
    """Octagonal bays facing Union Square and Sutter Street."""
    south = [(-13.45, -12.2), (-13.45, -17), (-12, -18.5), (-4.5, -18.5), (-3, -17), (-3, -12.2)]
    north = [(-3, 12.4), (-3, 15.8), (-4.5, 17.35), (-11.75, 17.35), (-13.25, 15.8), (-13.25, 12.4)]
    for side, ring in ((11, south), (12, north)):
        top = SKY if side == 11 else SKY-.4
        m.prism(ring, WING-.1, top, BRICK, ROOF)
        for j, (a, b) in enumerate(zip(ring, ring[1:])):
            w = m.wall(a, b)
            n = 3 if j == 2 else 1
            for i in range(n):
                s = w.length*(i+.5)/n
                for k in range(13, 17):
                    opening(m, w, s, FIRST+RISE*k+.75, 1.25, 2.0, (side, k, i+4*j))
                    if k in (13, 15):
                        w.panel(s, FIRST+RISE*k+2.75, 1.25, 1.35, DARK, .06)
                w.panel(s, FIRST+RISE*15-.55, 1.6, .95, TRIM, .11)
                gothic(m, w, s, 72.5, 1.3, 1.2, TRIM, .11)
            if m.detail:
                for i in range(n+1):
                    w.box(w.length*i/n, WING, .3, .3, top-WING, TRIM, .06)
            w.box(w.length/2, top-.35, w.length+.1, .4, .45, TRIM, .1)
    # South: a glass lookout with a copper roof and a rusted service rail.
    m.prism(south, SKY, 78.5, glass('33444f'), False)
    m.cap(south, 79.2, metal('b3a884'))
    for a, b in zip(south, south[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 78.3, w.length+.3, .5, .9, metal('8a8f7a'), .05)
        n = max(1, round(w.length/1.9))
        w.panel(w.length/2, SKY+.02, w.length, .4, 'a9b2b0', .06)
        for i in range(n):
            if chance(w.a[0]+30, i, 3) < .4:
                w.panel(w.length*(i+.5)/n, SKY+.8, 1.0, 1.6, window('5d5a50'), .05)
        if m.detail:
            for i in range(n+1):
                w.box(w.length*i/n, SKY, .16, .16, 4.2, 'bcc6c5', .05)
                m.beam(w.pt(w.length*i/n, 79, .5), w.pt(w.length*i/n, 80.8, -.7), .07, IRON, 4)
            for z, d in ((79.9, -.1), (80.8, -.7)):
                m.beam(w.pt(0, z, d), w.pt(w.length, z, d), .07, IRON, 4)
    # North: a plain stucco crown with rounded shoulders on either side.
    m.prism(north, SKY-.4, 78.8, STUCCO, metal('5f6c75'))
    for x, turn in ((-13.25, pi/2), (-3, 0)):
        fan = [(x, 12.4)] + [(x+2.2*cos(turn+pi/2*i/6), 12.4+2.2*sin(turn+pi/2*i/6)) for i in range(7)]
        m.prism(fan, SKY-.6, 78.8, STUCCO, metal('5f6c75'), bottom=True)
        for a, b in list(zip(fan, fan[1:]))[1:]:
            w = m.wall(a, b)
            w.panel(w.length/2, SKY+1.1, w.length, 1.7, glass('74827f'), .03)


def crown(m):
    ring = chamfer(-16.95, -11.95, .1, 11.9, 2.85)
    inner = chamfer(-16.3, -11.3, -.55, 11.25, 2.6)
    top = 86.1
    m.sides(ring, CAP, ring, top, BRICK)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
        m.quad((*d, 83.8), (*c, 83.8), (*c, top), (*d, top), STUCCO)
    m.cap(inner, 83.8, 'aaa394')
    for j, w in enumerate(m.walls(ring)):
        L = w.length
        w.box(L/2, CAP, L, .3, 1.7, STONE, .08)
        if j % 2:                               # canted corners, one paired lancet
            lancets = [L/2]
            gables = []
        elif j in (0, 4):                       # short ends, two gables
            gables = [L/2-3.2, L/2+3.2]
            lancets = [L/2]
        else:                                   # long sides, three gables
            gables = [L/2-6, L/2, L/2+6]
            lancets = [L/2-3, L/2+3]
        for s in lancets:
            w.panel(s, 80.9, 1.75, 5.1, STONE, .1)
            for d in (-.42, .42):
                w.panel(s+d, 81.1, .6, 2.5, DARK, .15)
                gothic(m, w, s+d, 83.6, .6, .65, DARK, .15, 3)
            if m.detail:
                w.box(s, 81, .16, .2, 2.7, TRIM, .2)
        for s in gables:
            w.panel(s, 80.8, 2.1, 5.6, DEEP, .1)
            # A steep gable stands clear of the parapet, front and back.
            for out, flip in ((.18, 1), (-.5, -1)):
                p = [w.pt(s-1.35*flip, 86, out), w.pt(s+1.35*flip, 86, out), w.pt(s, 89.6, out)]
                m.tri(*p, STONE)
            for d in (-1, 1):
                e = [w.pt(s+1.35*d, 86, .18), w.pt(s+1.35*d, 86, -.5), w.pt(s, 89.6, -.5), w.pt(s, 89.6, .18)]
                m.quad(*(e if d > 0 else e[::-1]), TRIM)
            m.tri(w.pt(s-.85, 86.1, .23), w.pt(s+.85, 86.1, .23), w.pt(s, 88.4, .23), DEEP)
            if m.detail:
                c = w.pt(s, 85.6, .28)
                for i in range(8):
                    m.tri(c, w.pt(s+.6*cos(tau*i/8), 85.6+.6*sin(tau*i/8), .28),
                          w.pt(s+.6*cos(tau*(i+1)/8), 85.6+.6*sin(tau*(i+1)/8), .28), TRIM)
            for d in (-1.5, 1.5):
                w.box(s+d, 80, .72, .7, 7.1, BRICK, .1, top=TRIM)
                if m.detail:
                    w.box(s+d, 87.1, .78, .76, .45, TRIM, .1)
        # Brick piers turn every corner of the octagon.
        w.box(.35, 80, .9, .8, 6.6, BRICK, 0, top=TRIM)
        w.box(L-.35, 80, .9, .8, 6.6, BRICK, 0, top=TRIM)
    # Set back drum and shallow tiled roof.
    drum = chamfer(-13.9, -8.95, -2.95, 8.95, 2.5)
    m.sides(drum, 83.8, drum, 86.8, STUCCO)
    if m.detail:
        for w in m.walls(drum):
            for i in range(2):
                w.panel(w.length*(i+.5)/2, 85, 1.1, .8, DARK, .05)
    eave = chamfer(-14.25, -9.3, -2.6, 9.3, 2.6)
    tile = clay('93604f')
    a, b = (-8.4, -1.6, 90.4), (-8.4, 1.6, 90.4)
    for j, (p, q) in enumerate(edges(eave)):
        p, q = (*p, 86.8), (*q, 86.8)
        if j == 2:
            m.quad(p, q, b, a, tile)
        elif j == 6:
            m.quad(p, q, a, b, tile)
        else:
            m.tri(p, q, a if j in (0, 1, 7) else b, tile)
        if m.detail:
            m.beam(p, a if j in (0, 1, 2, 7) else b, .13, clay('83503f'), 4)
    m.cap(eave[::-1], 86.75, STUCCO) if m.detail else None
    # Two flues with round caps on the courtyard side of the ridge.
    for y in (2.3, -2.6):
        m.box(-6, y, 87.4, 2, 1.7, 3.2, STUCCO, bottom=False)
        m.column(-6, y, 90.6, .55, .9, metal('62605c'), 10)
    # The gold star.
    m.column(-8.4, -.4, 90, .16, 2.9, '3d3a37', 6)
    star(m, -8.4, -.4, 94.1, 2.0, pi/4)
    m.beam((-15.8, 5.6, 83.8), (-15.8, 5.6, 96), .11, '77756f', 5)
    m.beam((.2, -11.2, 83.8), (.2, -11.2, 99.3), .11, '77756f', 5)


def star(m, x, y, z, r, yaw):
    gold = brass('e2b64f')
    ux, uy = cos(yaw), sin(yaw)

    def at(u, v, d):
        return (x+u*ux+d*uy, y+u*uy-d*ux, z+v)
    pts = [((r if i % 2 == 0 else r*.42)*cos(pi/2+pi*i/5),
            (r if i % 2 == 0 else r*.42)*sin(pi/2+pi*i/5)) for i in range(10)]
    for (a, b), (c, d) in edges(pts):
        m.tri(at(0, 0, .5), at(a, b, 0), at(c, d, 0), gold)
        m.tri(at(0, 0, -.5), at(c, d, 0), at(a, b, 0), gold)


def rear(m):
    """Low roof, light well, cooling plant and the fire stair."""
    low = [(.9, -20.95), (18.15, -20.95), (18.15, -3.75), (14.4, -3.75), (14.4, 4.15), (.9, 4.15)]
    m.prism(low, -3.5, 19, STUCCO, 'bdb9ae')
    m.box(16.3, .2, -3.5, 3.75, 7.9, 16.5, STUCCO, top='aaa69c', bottom=False)
    for a, b in ((low[0], low[1]), (low[1], low[2]), (low[3], low[4])):
        w = m.wall(a, b)
        w.box(w.length/2, 18.8, w.length, .3, .9, TRIM, -.15)
    steel = metal('a9adab')
    for x, y, wd, d, h in ((7.4, -15.6, 1, 8.8, 1.9), (9.4, -14.6, .9, 9, 1.8),
                           (12.6, -20, 9, 1, 1.6), (14, -.4, .8, 6, 2.6),
                           (12.2, -10.9, 1.8, 1.8, 1.7), (5, -10.2, 1.5, 2.2, 1.4)):
        m.box(x, y, 19, wd, d, h, steel, bottom=False)
    # Plant platform and cooling tower on the Sutter Street wing.
    m.box(9.2, 12, WING, 11, 12.6, 3.3, STUCCO, top=ROOF, bottom=False)
    m.box(10.3, 13.2, 61.6, 4.5, 6, 5.4, metal('8d9ba1'), top=metal('6e787c'))
    for d in (-1.45, 1.45):
        m.column(10.3, 13.2+d, 67, 1.15, .35, metal('4d5559'), 12)
    if m.detail:
        for x in (8.02, 12.58):
            for i in range(5):
                m.box(x, 13.2, 62.2+i*.45, .08, 5.4, .2, metal('4d5559'))
        for x in (8.4, 12.2):
            for y in (10.6, 15.8):
                m.box(x, y, 61, .25, .25, .6, IRON)
        for a, b in (((3.7, 5.7), (14.7, 5.7)), ((14.7, 5.7), (14.7, 18.3)),
                     ((14.7, 18.3), (3.7, 18.3)), ((3.7, 18.3), (3.7, 5.7))):
            m.beam((*a, 62), (*b, 62), .05, steel, 4)
            for t in range(5):
                x, y = (a[0]+(b[0]-a[0])*t/4, a[1]+(b[1]-a[1])*t/4)
                m.beam((x, y, 61), (x, y, 62), .05, steel, 4)
    # Zigzag stair from the lounge down to the wing roof.
    pale = 'd9cfb2'
    levels = [WING+RISE*i for i in range(1, 6)]
    for i, z in enumerate(levels):
        y = 9.7 if i % 2 else 5.3
        m.box(2.1, y, z, 2.3, 1.8, .16, pale)
        if m.detail:
            foot = levels[i-1]+.1 if i else WING
            y2 = 5.9 if i % 2 else 9.1
            y1 = 9 if i % 2 else 6
            for x in (1.5, 2.7):
                m.beam((x, y2, foot), (x, y1, z), .09, pale, 4)
                m.beam((x, y2, foot+1), (x, y1, z+1), .05, pale, 4)
            for t in range(8):
                u = (t+.5)/8
                m.box(2.1, y2+(y1-y2)*u, foot+(z-foot)*u, 1.2, .3, .06, pale)
            m.beam((3.2, y-.9, z+1), (3.2, y+.9, z+1), .05, pale, 4)
    for y in (4.5, 10.5):
        m.beam((3.2, y, WING), (3.2, y, levels[-1]+1), .1, pale, 4)


def build(m):
    shaft(m)
    lounge(m)
    bays(m)
    crown(m)
    rear(m)
