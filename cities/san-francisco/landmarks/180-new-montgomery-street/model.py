"""180 New Montgomery. Original stylized model in metres. See source.json.

Local +X runs along New Montgomery Street toward Howard, +Y out over New
Montgomery. Piers stand on the measured face and panes sit 0.33 m behind it.
"""
from zlib import crc32
from art import ashlar, brick, glass, lit, metal, window

PLACE = dict(
    name='180 New Montgomery', at=[-122.3995214, 37.7862625], angle=-45.15,
    group='building', view=[2, 0, 14, 18.6, 52, 292], detail=54,
    replace=[[[-25.2, -22.4], [-2.2, -22.1], [3.8, -22.2], [3.96, -17.9],
              [25.1, -18.0], [25.1, 20.5], [-23.7, 20.5], [-23.8, -20.2], [-25.2, -20.2]]])

W, E, S, N = -23.55, 25.25, -19.1, 19.85
JOG, REAR = 4.45, -23.6        # Rear stair bay beside the service lot
RING = [(W, REAR), (JOG, REAR), (JOG, S), (E, S), (E, N), (W, N)]
ROOF, TOP = 30.2, 31.0
SILLS = (6.0, 9.7, 13.1, 16.5, 19.9, 23.3, 26.7)
HEADS = (8.0, 11.9, 15.3, 18.7, 22.1, 25.5, 28.9)
BACK = -.33
WIDE = 1.2                     # Window width

STONE = ashlar('d9cfba')
BASE = ashlar('e2dccd')
TERRA = metal('b9a48c')
CARVED = metal('9c8670')
LEDGE = metal('d8ccb5')
PLAIN = metal('bdb8ab')
SHELL = metal('33363a')
FRAME = metal('4b4a47')
DARK = metal('2b2c2e')
PANES = [glass(c) for c in ('5b6f7a', '6d828b', '4a5b66', '7c8d92')]
ROOMS = [window(c) for c in ('c9b68c', 'b9ab8a', 'c4b99d')]


def block(m, w, a, b, z, top, front, paint, back=BACK, ends=True, cap=True, under=False):
    """Raised part of a wall. Its hidden back is left out."""
    m.quad(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, top, front), w.pt(a, top, front), paint)
    if ends:
        m.quad(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, top, front), w.pt(a, top, back), paint)
        m.quad(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, front), paint)
    if cap:
        m.quad(w.pt(a, top, front), w.pt(b, top, front), w.pt(b, top, back), w.pt(a, top, back), paint)
    if under:
        m.quad(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, front), w.pt(a, z, front), paint)


def band(m, path, z, top, out, paint, inner=0, under=True):
    """A mitred ledge along the three street faces, given as an open path."""
    def shift(d):
        pts = []
        for i, (x, y) in enumerate(path):
            dx = d if x == E else -d if x == W else 0
            dy = d if y == N else 0
            pts.append((x + dx, y + dy))
        return pts
    a, b = shift(out), shift(-inner)
    for p, q, r, s in zip(a, a[1:], b[1:], b):
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)
        m.quad((*p, top), (*q, top), (*r, top), (*s, top), paint)
        if under:
            m.quad((*s, z), (*r, z), (*q, z), (*p, z), paint)
    for u, v in ((b[0], a[0]), (a[-1], b[-1])):
        m.quad((*u, z), (*v, z), (*v, top), (*u, top), paint)


def facade(m, name, w, first, pitch, count, casement=False):
    """First and last ground bays hold three windows, the others two."""
    mids = [first + i * pitch for i in range(count)]
    gaps = [(c - WIDE / 2, c + WIDE / 2) for c in mids]
    marks = [0] + [v for g in gaps for v in g] + [w.length]
    piers = list(zip(marks[::2], marks[1::2]))
    major = [0, *range(3, count - 2, 2), count]
    for i, (a, b) in enumerate(piers):
        if i in major:
            block(m, w, a, b, -1, 5.05, 0, BASE, cap=False)
        # Between the main piers the second-floor posts stand slightly back
        block(m, w, a, b, 5.05, HEADS[0], 0 if i in major else -.1, STONE, cap=False)
        block(m, w, a, b, SILLS[1], HEADS[-1], 0, STONE, cap=False)
    a, b = gaps[0][0], gaps[-1][1]
    for floor in range(1, 6):
        block(m, w, a, b, HEADS[floor], SILLS[floor + 1], -.13, TERRA, ends=False,
              under=m.detail)
    for p, q in zip(major, major[1:]):
        s, t = piers[p][1], piers[q][0]
        block(m, w, s, t, 5.05, SILLS[0], -.05, STONE, ends=False, under=True)
        if m.detail:
            block(m, w, s, t, 5.0, 5.2, .1, LEDGE, back=-.05, under=True)
            n = q - p
            for i in range(n):
                c = s + (t - s) * (i + .5) / n
                w.panel(c, 5.38, (t - s) / n - .3, .44, LEDGE, -.02)
    for j, c in enumerate(mids):
        for floor, (z, top) in enumerate(zip(SILLS, HEADS)):
            seed = crc32(f'{name}/{j}/{floor}'.encode())
            paint = ROOMS[seed // 101 % 3] if seed % 100 < 19 else PANES[seed // 101 % 4]
            w.panel(c, z, WIDE, top - z, paint, BACK + .02)
            if not m.detail:
                continue
            if casement:
                w.panel(c, z, .07, top - z, FRAME, BACK + .06)
                w.panel(c, z + (top - z) * .62, WIDE, .07, FRAME, BACK + .06)
            else:
                w.panel(c, z, WIDE, .1, FRAME, BACK + .06)
            if 0 < floor < 6:
                # Plain raised lozenges stand in for the scrolled terra cotta
                h = SILLS[floor + 1] - top
                for d in (-.33, .33):
                    m.quad(w.pt(c + d - .22, top + h * .5, -.1), w.pt(c + d, top + h * .22, -.1),
                           w.pt(c + d + .22, top + h * .5, -.1), w.pt(c + d, top + h * .78, -.1), CARVED)
    return [(piers[p][1], piers[q][0]) for p, q in zip(major, major[1:])]


def storefront(m, w, bays, skip=()):
    for i, (a, b) in enumerate(bays):
        if i in skip:
            continue
        c, n = (a + b) / 2, b - a
        w.panel(c, -1, n, 6.05, DARK, BACK)
        if m.detail:
            for s in (a + .45, b - .45):       # Narrow lights beside the infill
                w.panel(s, .2, .5, 4.6, PANES[i % 4], BACK + .04)
            w.panel(c, 3.6, n, .1, FRAME, BACK + .07)
        if i % 4 == 1:
            w.panel(b - .45, .5, .42, 2.9, ROOMS[0], BACK + .08)


def porch(m, w, a, b, depth=1.9):
    """Recessed main entrance behind the three middle bays."""
    tan, stone = metal('b9a27f'), metal('8d8578')
    w.panel((a + b) / 2, -1, b - a, 6.05, tan, -depth)
    m.quad(w.pt(a, -1, -depth), w.pt(a, -1, 0), w.pt(a, 5.05, 0), w.pt(a, 5.05, -depth), tan)
    m.quad(w.pt(b, -1, 0), w.pt(b, -1, -depth), w.pt(b, 5.05, -depth), w.pt(b, 5.05, 0), tan)
    m.quad(w.pt(a, 5.05, -depth), w.pt(b, 5.05, -depth), w.pt(b, 5.05, BACK), w.pt(a, 5.05, BACK), PLAIN)
    m.quad(w.pt(a, 0, 0), w.pt(b, 0, 0), w.pt(b, 0, -depth), w.pt(a, 0, -depth), stone)
    c = (a + b) / 2
    w.panel(c, 0, 3, 4.6, glass('4a5257'), -depth + .04)
    w.panel(c, .1, 2.8, 2.2, window('b7a27a'), -depth + .07)
    w.panel(c, 2.35, 3, .3, FRAME, -depth + .1)       # Blank door header
    if m.detail:
        for d in (-1.45, -.72, 0, .72, 1.45):
            w.panel(c + d, 0, .09, 4.6, FRAME, -depth + .11)
    m.light(*w.pt(c, 4.3, -.9), 5, 'ffd6a0')


def rear(m, w):
    """Open stair on the service lot, with a landing at each level."""
    a, b = .8, 3.7
    block(m, w, 0, a, -1, TOP, 0, PLAIN, cap=False)
    block(m, w, b, w.length, -1, TOP, 0, PLAIN, cap=False)
    levels = [5.0 + 3.4 * i for i in range(8)]
    block(m, w, a, b, -1, levels[0], 0, PLAIN, ends=False)
    for i, z in enumerate(levels[:-1]):
        w.panel((a + b) / 2, z, b - a, 2.9, metal('77746d'), BACK + .02)
        top = levels[i + 1] if i < 6 else TOP
        block(m, w, a, b, z + 2.9, top, 0, PLAIN, ends=False, under=True)
        w.panel((a + b) / 2, z + 2.2, 1.1, .12, lit('ffe3b5'), BACK + .06)
        if m.detail:
            for h in (.35, .7, 1.05):
                w.panel((a + b) / 2, z + h, b - a, .06, FRAME, -.03)


def roof(m):
    white, duct, dark = metal('c0bcb0'), metal('a4a9a8'), metal('7d8482')

    def unit(x0, x1, y0, y1, top, paint=duct, z=ROOF):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, paint, bottom=z > ROOF)

    # Tank and lift house with a sunken deck behind its parapet
    x0, x1, y0, y1 = -5.45, 7.25, 2.5, 13.1
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0 + .4, y0 + .4), (x1 - .4, y0 + .4), (x1 - .4, y1 - .4), (x0 + .4, y1 - .4)]
    m.sides(ring, ROOF, ring, 37.1, white)
    m.cap(ring, 37.1, white, [inner[::-1]])
    m.sides(inner[::-1], 36.0, inner[::-1], 37.1, white)
    m.cap(inner, 36.0, dark)
    if m.detail:
        for x, y in ((.9, 9.3), (-2.3, 5.6), (4, 5.6), (.9, 7.4)):
            m.box(x, y, 36, 1.5, 1.6, .6, duct, bottom=False)

    # Paired duct runs either side of the lift house
    for u in ((-15.75, -13.7, 6.9, 13.9, 32.8), (-13.7, -7.4, 8.75, 12.2, 32.8),
              (-7.4, -5.45, 9.2, 11.8, 31.6), (-15.3, -6, 4.1, 6.9, 33.0),
              (-17.5, -15.75, 6.9, 8.7, 32.5), (-7.8, -6.4, 12.5, 14.7, 33.3),
              (16.25, 18.25, 7.2, 15, 33.3), (9.9, 16.25, 8.9, 12.2, 33.4),
              (7.25, 9.9, 9, 12, 31.9), (13, 18, 4.3, 7.0, 33.1), (7.25, 13, 3.1, 5.4, 32),
              (18.25, 20.5, 7.2, 9.2, 33.0)):
        unit(*u)
    # Plant toward the rear stair
    for u in ((-7.2, -4.75, -11.9, -1.6, 33.25), (-4.75, 6.75, -6.9, -3.75, 33.35),
              (-2.75, 4.75, -12.2, -6.9, 34.4), (-3, 2.7, -20.9, -12.2, 33.6),
              (-7, -3, -14.9, -12, 34.1), (8.6, 12.7, -11.75, -6.9, 33.5),
              (16.4, 19.4, -12.5, -10.6, 33.0), (2.2, 10.5, 14.9, 17.8, 31.7),
              (-20.8, -19.1, -9.4, -.2, 31.6), (20.9, 22.7, -6.4, 1.6, 31.7)):
        unit(*u)
    unit(-6.75, -3, -23.2, -18.6, 33.7, white)
    unit(-3, 2.7, -23.2, -20.9, 31.5, white)
    # Small brick-colored shaft in the survey and overhead photo
    m.prism([(-2.7, -23.2), (-1.6, -23.2), (-.7, -21), (-3, -21)], 31.5, 37.4, brick('a9654c'))
    m.box(-21.3, 16.7, ROOF, .6, .6, 2.6, duct, bottom=False)
    if m.detail:
        for x, y, z in ((10.6, -9.3, 33.5), (-.1, -9.5, 34.4), (-14.7, 11.8, 32.8), (17.2, 12.8, 33.3)):
            m.column(x, y, z, .8, .3, dark, 10, cap=metal('4c5152'))
        for y in (-7.6, -4.8, -2):
            m.box(-19.95, y, 31.6, 1.1, 1.8, .12, dark, bottom=False)
        for y in (-4.6, -.8):
            m.box(21.8, y, 31.7, 1.1, 2.4, .12, dark, bottom=False)
        for x in (-10.5, 13):
            m.box(x, 10.5, 33.4 if x > 0 else 32.8, .12, 3.4, .12, dark, bottom=False)
        # Low rail behind the New Montgomery cornice
        for x in range(-13, 16, 4):
            m.box(x, N - .1, TOP, .08, .08, .75, FRAME, bottom=False)
    m.box(.8, N - .1, 31.7, 28.6, .08, .08, FRAME)

    # Corner flagpole over Howard Street
    x, y = 24.95, 19.5
    m.column(x, y, TOP - .2, .09, 4.7, metal('d9d9d2'), 6)
    for z, h, tint in ((34, .36, 'b6413f'), (34.36, .36, 'ece6da'), (34.72, .36, 'b6413f')):
        for side in (1, -1):
            a, b = (x - .1, y), (x - 1.8, y - .5)
            if side < 0:
                a, b = b, a
            m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), tint)


def build(m):
    walls = m.walls(RING)
    back, stair, side, howard, front, natoma = walls

    # Dark backing sits behind every pier and window
    d = -BACK
    shell = [(W + d, REAR + d), (JOG - d, REAR + d), (JOG - d, S + d), (E - d, S + d), (E - d, N - d), (W + d, N - d)]
    m.sides(shell, 5.05, shell, ROOF, SHELL)
    m.cap([(W, REAR), (JOG, REAR), (JOG, S), (E, S), (E, N), (W, N)], ROOF, metal('b9b5a9'))

    hb = facade(m, 'howard', howard, 2.35, 2.015, 18)
    nb = facade(m, 'montgomery', front, 2.14, 1.935, 24)
    tb = facade(m, 'natoma', natoma, 2.21, 2.013, 20, casement=True)
    storefront(m, howard, hb)
    storefront(m, front, nb, skip=(4, 5, 6))
    storefront(m, natoma, tb)
    porch(m, front, nb[4][0], nb[6][1])

    # Frieze over the second floor, then the scrolled belt and main cornice
    path = [(E, S), (E, N), (W, N), (W, REAR)]
    band(m, path, 8.0, 9.1, .02, STONE, -BACK)
    band(m, path, 9.1, 9.7, .16, TERRA, -BACK)
    band(m, path, 28.9, 29.5, .02, STONE, -BACK, under=True)
    band(m, path, 29.5, 30.75, .2, TERRA, .1)
    band(m, path, 30.75, TOP, .42, LEDGE, .35)
    if m.detail:
        band(m, path, 8.0, 8.16, .14, LEDGE)
        band(m, path, 29.3, 29.5, .3, LEDGE)
        for w, n in ((howard, 18), (front, 24), (natoma, 20)):
            for i in range(n):
                s = w.length * (i + .5) / n
                w.panel(s, 29.75, .95, .7, CARVED, .23)
                w.panel(s, 9.24, 1.1, .3, CARVED, .19)
    # Inner face of the parapet, seen from above
    inner = [(W + .35, REAR + .35), (JOG - .35, REAR + .35), (JOG - .35, S + .35),
             (E - .35, S + .35), (E - .35, N - .35), (W + .35, N - .35)][::-1]
    m.sides(inner, ROOF, inner, TOP, PLAIN)

    # Blank party walls and the added stair
    for w in (back, side):
        block(m, w, 0, w.length, -1, TOP, 0, PLAIN, back=-.35, ends=False)
    rear(m, stair)
    a, b = stair.pt(0, TOP), stair.pt(stair.length, TOP)
    m.quad(a, b, (b[0] - .35, b[1], TOP), (a[0] - .35, a[1], TOP), PLAIN)
    m.box(19.6, S - 1, -.5, 2.7, 2, 10.1, metal('c9c9c3'), bottom=False)
    if m.detail:
        for z in (3, 4.4, 5.8, 7.2, 8.6):
            m.box(19.6, S - 1.02, z, 2.8, 2.06, .1, metal('8f918d'))

    # Blank blade signs at the two ends
    panel = metal('5a5d60')
    m.box(-23.4, N + 1.7, 6.8, .3, 2.2, 1.95, panel)
    m.box(E + 1.7, -18.95, 6.6, 2.2, .3, 2.1, panel)
    for z in (7.0, 8.4):
        m.box(-23.4, N + .4, z, .1, .8, .1, FRAME)
        m.box(E + .4, -18.95, z, .8, .1, .1, FRAME)
    roof(m)
