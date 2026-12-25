"""149 New Montgomery Street, the Greenwood Block. Metres. See source.json.

Local +X runs along New Montgomery Street toward Natoma, +Y into the block.
Minna Street is the -X end. Wall faces, ledges and roof levels follow the laser
survey. Bays share one builder, so both detail levels keep the same openings.
"""
from zlib import crc32
from art import glass, metal, warm, window

W, E, S = -24.6, 24.7, -11.8
MINNA, NATOMA = 12.95, 11.85         # back ends of the two end wings
PLACE = dict(
    name='149 New Montgomery Street', at=[-122.3995682, 37.7869687], angle=-45.31,
    group='building', view=[-2, -3, 14, 19.05, 50, 106], detail=54,
    replace=[[[-24.4, -11.8], [25.1, -11.8], [25.2, 10.5], [-24.2, 12.8]]])

RING = [(W, S), (E, S), (E, NATOMA), (17.5, NATOMA), (17.5, 9.65), (.2, 9.65),
        (.2, 10.35), (-17.4, 10.35), (-17.4, MINNA), (W, MINNA)]
DECK = 26.75
STONE = 'cfb89d'             # smooth painted stucco
SPANDREL = 'c2a88b'
PLINTH = '8a7560'
TRIM = metal('e0cfb8')
DARKTRIM = metal('7b6753')
FRAME = metal('d3c2aa')
ALUMINUM = metal('a59f92')
IRON = metal('8f877b')
MEMBRANE = metal('837b70')
PLANT = metal('b9bab6')
WHITE = metal('dddcd5')
SHADE = metal('4b463f')
AWNING = metal('b3222d')
PANES = [glass(c) for c in ('566c76', '6a7f86', '48606b', '7b8d90')]
ROOMS = [window(c) for c in ('c2b797', 'b5b39f', 'a9b0a5')]
SHOPS = [glass(c) for c in ('4c5755', '5a625d', '424e50')]

# Sill, head and crown of each upper storey. The old top floor is arched.
FLOORS = [(5.95, 8.3), (9.35, 11.85), (12.85, 15.35), (19, 21.6), (22.9, 25.55)]
SPRING, FRIEZE, CORNICE, BAND = 14.45, 17.3, 18.3, 26.2
PITCH, WIDE, NARROW = 5.31, 3.3, .85
SIDE = [(3.35, WIDE), (8.6, WIDE), (13.75, WIDE), (17.6, NARROW), (19.6, NARROW), (21.6, NARROW)]


def block(m, w, a, b, z, top, front, paint, back=-.32, ends=True, caps=False):
    """Raised part of a wall. Its hidden back is left out."""
    m.quad(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, top, front), w.pt(a, top, front), paint)
    if ends:
        m.quad(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, top, front), w.pt(a, top, back), paint)
        m.quad(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, front), paint)
    if caps:
        m.quad(w.pt(a, top, front), w.pt(b, top, front), w.pt(b, top, back), w.pt(a, top, back), paint)
        m.quad(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, front), w.pt(a, z, front), paint)


def street_path(o):
    return [(W - o, MINNA), (W - o, S - o), (E + o, S - o), (E + o, NATOMA)]


def belt(m, z, top, out, paint, under=True):
    """Moulding on the three street fronts, mitred at both corners."""
    p, q = street_path(out), street_path(-.05)
    for i in range(3):
        a, b, c, d = p[i], p[i + 1], q[i + 1], q[i]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), paint)
        if under:
            m.quad((*d, z), (*c, z), (*b, z), (*a, z), paint)
    m.quad((*q[0], z), (*p[0], z), (*p[0], top), (*q[0], top), paint)
    m.quad((*p[3], z), (*q[3], z), (*q[3], top), (*p[3], top), paint)


def sash(m, w, s, width, z, top, key):
    """Dark glass, or an occupied room. The choice does not depend on detail."""
    seed = crc32(key.encode())
    paint = ROOMS[seed // 101 % 3] if seed % 100 < 20 else PANES[seed // 101 % 4]
    h = top - z
    w.panel(s, z, width, h, FRAME, -.28)
    if width < 1:
        w.panel(s, z + .07, width - .14, h - .14, paint, -.235)
    elif not m.detail:
        w.panel(s, z + .08, width - .3, h - .14, paint, -.235)
    else:
        for off, size in ((-1.15, .72), (0, 1.36), (1.15, .72)):
            w.panel(s + off, z + .08, size, h - .16, paint, -.235)
    if m.detail:
        w.panel(s, z + h * .52, width - .1, .075, FRAME, -.2)


def header(m, w, s, width, front, top):
    """Wall above a segmental arch."""
    n, r = (8 if m.detail else 4), width / 2
    pts = [(s - r + width * i / n, 15.35 - (15.35 - SPRING) * (2 * i / n - 1) ** 2) for i in range(n + 1)]
    for (a, z), (b, y) in zip(pts, pts[1:]):
        m.quad(w.pt(a, z, front), w.pt(b, y, front), w.pt(b, top, front), w.pt(a, top, front), SPANDREL)
        if m.detail:
            m.quad(w.pt(a, z, -.28), w.pt(b, y, -.28), w.pt(b, y, front), w.pt(a, z, front), SPANDREL)
            m.quad(w.pt(a, z, front + .05), w.pt(b, y, front + .05),
                   w.pt(b, y + .15, front + .05), w.pt(a, z + .15, front + .05), STONE)


def upper(m, name, w, openings, base=5.7, floors=range(5), arched=True):
    """Piers, recessed spandrels and windows of one elevation."""
    openings = sorted(openings)
    stops = [0] + [v for s, d in openings for v in (s - d / 2, s + d / 2)] + [w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        block(m, w, a, b, base, BAND, 0, STONE)
    for j, (s, d) in enumerate(openings):
        front = -.1 if d > 1 else 0
        z = base
        for f in floors:
            sill, head = FLOORS[f]
            if d < 1:
                head -= .4
            block(m, w, s - d / 2, s + d / 2, z, sill, front, SPANDREL if d > 1 else STONE,
                  ends=False, caps=m.detail)
            sash(m, w, s, d, sill, head, f'{name}/{f}/{j}')
            z = head
            if f == 2 and arched and d > 1:
                header(m, w, s, d, front, FRIEZE)
                z = FRIEZE
            if m.detail and d > 1:
                block(m, w, s - d / 2, s + d / 2, sill - .13, sill, .02, STONE, back=-.1, ends=False, caps=True)
        block(m, w, s - d / 2, s + d / 2, z, BAND, front, SPANDREL if d > 1 else STONE, ends=False, caps=m.detail)


def parapet(m, w, profile, back=-.35):
    for (a, h), (b, k) in zip(profile, profile[1:]):
        m.quad(w.pt(a, BAND, 0), w.pt(b, BAND, 0), w.pt(b, k, 0), w.pt(a, h, 0), STONE)
        m.quad(w.pt(b, DECK, back), w.pt(a, DECK, back), w.pt(a, h, back), w.pt(b, k, back), STONE)
        lip = .09 if m.detail else 0
        m.quad(w.pt(a, h, lip), w.pt(b, k, lip), w.pt(b, k, back), w.pt(a, h, back), TRIM)
        if lip:
            m.quad(w.pt(a, h - .17, lip), w.pt(b, k - .17, lip), w.pt(b, k, lip), w.pt(a, h, lip), TRIM)
            m.quad(w.pt(a, h - .17, 0), w.pt(b, k - .17, 0), w.pt(b, k - .17, lip), w.pt(a, h - .17, lip), TRIM)


def gable(c):
    """Small stepped parapet over a corner bay, from laser heights."""
    return [(c - 2.2, 27.87), (c - 1, 28.05), (c - .75, 28.34),
            (c + .75, 28.34), (c + 1, 28.05), (c + 2.2, 27.87)]


def ornament(m, w, openings, turned):
    """Pilasters, imposts, panel lines and modillions. Close view only."""
    big = sorted(s for s, d in openings if d > 1)
    middles = [(a + b) / 2 for a, b in zip(big, big[1:])]
    last = min(big) - 2.6 if turned else max(big) + 2.6
    if len(big) < 9:
        middles.append(last)
    for s in middles:
        width = 1.0 if s != last else .8
        for z, top in ((5.75, FRIEZE), (CORNICE, BAND + .45)):
            block(m, w, s - width / 2, s + width / 2, z, top, .13, STONE, back=0, caps=True)
        block(m, w, s - width / 2 - .1, s + width / 2 + .1, SPRING - .2, SPRING, .21, STONE, back=0, caps=True)
    for s in big:
        for z in (16.25, 26.25):
            block(m, w, s - 1.95, s + 1.95, z, z + .11, .06, STONE, back=-.1, caps=True)
        block(m, w, s - .17, s + .17, 15.3, 15.85, .07, STONE, back=-.1, caps=True)
    n = round(w.length / .68)
    for i in range(n):
        s = w.length * (i + .5) / n
        block(m, w, s - .15, s + .15, 17.62, 17.98, .72, TRIM, back=.1, caps=True)


def shopfront(m, w, s, key, width=4.05):
    seed = crc32(key.encode())
    lit = seed % 3 == 0
    w.panel(s, .0, width, 4.55, ALUMINUM if m.detail else SHOPS[0], -.3)
    n = 3
    step = width / n
    for i in range(n):
        x = s - width / 2 + step * (i + .5)
        for z, h in ((.35, 2.35), (2.8, 1.65)):
            w.panel(x, z, step - .1, h, ROOMS[1] if lit and i != seed // 7 % 3 else SHOPS[(seed + i) % 3], -.25)


def ground_front(m, w, openings):
    stops = [0] + [v for s, d in openings for v in (s - 2.025, s + 2.025)] + [w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        block(m, w, a, b, -1.2, 4.55, 0, PLINTH)
    block(m, w, 0, w.length, 4.55, 5.7, -.04, PLINTH, ends=False, caps=True)
    for j, (s, _) in enumerate(openings):
        w.panel(s, -1.2, 4.05, 1.2, PLINTH, -.2)
        if j == 4:                        # Recessed office entrance
            w.panel(s, 0, 4.05, 4.55, SHADE, -.3)
            for off in (-.62, .62):
                w.panel(s + off, .05, 1.14, 2.6, warm('a98c60'), -.25)
            w.panel(s, 2.85, 2.6, 1.3, SHOPS[1], -.25)
        else:
            shopfront(m, w, s, f'shop/{j}')


def ground_side(m, w, name, turned):
    """Storefront at the corner, then a rusticated wall with high windows."""
    at = (lambda d: w.length - d) if turned else (lambda d: d)
    a, b = sorted((at(1.33), at(5.38)))
    for u, v in (sorted((at(0), at(1.33))), sorted((at(5.38), at(w.length)))):
        block(m, w, u, v, -1.2, 4.55, 0, PLINTH)
    block(m, w, 0, w.length, 4.55, 5.7, -.04, PLINTH, ends=False, caps=True)
    w.panel((a + b) / 2, -1.2, 4.05, 1.2, PLINTH, -.2)
    shopfront(m, w, (a + b) / 2, name)
    holes = [(8.6, 3.1, 2.35, 2), (13.75, 3.1, 2.35, 2), (17.6, .9, 2.35, 2),
             (19.7, 1.25, 0, 2.9), (21.9, 1.45, 0, 2.9)]
    for d, width, z, h in holes:
        w.panel(at(d), z, width, h, SHADE, .03)
        if z:
            w.panel(at(d), z + .1, width - .2, h - .2, SHOPS[2], .065)
            if m.detail and width > 2:
                for off in (-.52, .52):
                    w.panel(at(d) + off, z + .1, .09, h - .2, DARKTRIM, .1)
    if m.detail:
        for i in range(8):                # Rustication joints stop at openings
            z = .45 + .55 * i
            cuts = [5.6]
            for d, width, y, h in holes:
                if y - .1 < z < y + h + .1:
                    cuts += [d - width / 2 - .1, d + width / 2 + .1]
            cuts.append(w.length)
            for u, v in zip(cuts[::2], cuts[1::2]):
                w.panel(at((u + v) / 2), z, v - u, .055, DARKTRIM, .025)


def fire_escape(m):
    """Minna Street balconies, stairs and gooseneck ladder, placed by laser."""
    x0, x1 = W - 1, W - .06
    mid = (x0 + x1) / 2
    r = .045
    for z, a, b in ((12.15, -11.1, -5.5), (18.32, -4.6, -.1), (22.1, -5, -.1)):
        m.box(mid, (a + b) / 2, z, x1 - x0, b - a, .1, IRON)
        if m.detail:
            for h in (.5, 1):
                m.rail([(x1, a, z + h), (x0, a, z + h), (x0, b, z + h), (x1, b, z + h)], r, IRON, 3)
            n = round((b - a) / .75)
            for i in range(n + 1):
                m.beam((x0, a + (b - a) * i / n, z), (x0, a + (b - a) * i / n, z + 1), .03, IRON, 3)
        else:
            m.quad((x0, b, z + .95), (x0, a, z + .95), (x0, a, z + 1.05), (x0, b, z + 1.05), IRON)
    for a, za, b, zb in ((-6, 12.25, -2.7, 18.4), (-4.4, 18.4, -2, 22.2)):
        for x in (x0 + .12, x1 - .2):
            m.beam((x, a, za), (x, b, zb), .07, IRON, 4 if m.detail else 3)
        if m.detail:
            n = round((zb - za) / .3)
            for i in range(1, n):
                t = i / n
                m.box(mid, a + (b - a) * t, za + (zb - za) * t, .68, .22, .04, IRON)
            m.beam((x0 + .1, a, za + .95), (x0 + .1, b, zb + .95), r, IRON, 3)
    for y in (-4.7, -4.25):
        m.rail([(x0 + .3, y, 22.2), (x0 + .3, y, 28.4), (W + .1, y, 28.6), (W + .5, y, 27.9)], .045, IRON, 3)
    if m.detail:
        for i in range(17):
            m.beam((x0 + .3, -4.7, 22.6 + .35 * i), (x0 + .3, -4.25, 22.6 + .35 * i), .025, IRON, 3)
        m.beam((W - .12, -5.75, 5.8), (W - .12, -5.75, 17.3), .07, STONE, 5)


def roof(m):
    m.cap(RING, DECK, MEMBRANE)
    # Stair house over the Minna wing, with a raised sloping hatch.
    m.prism([(W + .35, 9.7), (-17.4, 9.7), (-17.4, MINNA), (W + .35, MINNA)], DECK, 28.35, STONE, MEMBRANE)
    a, b, y, v = -24.1, -20.5, 6.6, 10.3
    m.quad((a, y, DECK), (b, y, DECK), (b, y, 28.95), (a, y, 28.95), STONE)
    m.quad((b, y, DECK), (b, v, DECK), (b, v, 29.75), (b, y, 28.95), STONE)
    m.quad((a, v, DECK), (a, y, DECK), (a, y, 28.95), (a, v, 29.75), STONE)
    m.quad((b, v, 28), (a, v, 28), (a, v, 29.75), (b, v, 29.75), STONE)
    m.quad((a, y, 28.95), (b, y, 28.95), (b, v, 29.75), (a, v, 29.75), MEMBRANE)
    # Central plant house, its white roof half, and the lift tower.
    m.prism([(-7.1, -5.6), (.6, -5.6), (.6, -2.6), (3, -2.6), (3, 2.8), (-2.6, 2.8), (-2.6, .2), (-7.1, .2)],
            DECK, 29.82, STONE, metal('7f7f7b'))
    m.quad((-2.5, -5.45, 29.88), (.45, -5.45, 29.88), (.45, -2.6, 29.88), (-2.5, -2.6, 29.88), WHITE)
    m.box(5.85, 2.5, DECK, 2.9, 4.8, 5.5, STONE, top=PLANT)
    # Ducts and packaged units.
    m.box(-7.4, 1.6, 27, 8.6, 1.5, 1.05, PLANT)
    m.box(-3.5, 4.6, 27, 1.7, 5, 1.08, PLANT)
    m.box(-1.2, 7.9, 27, 3.4, 1.4, 1.08, PLANT)
    m.box(-3.4, -7, DECK, 1.6, 2.2, 1.15, WHITE)
    m.box(2.9, -6.9, DECK, .9, 2.4, 2, WHITE)
    m.box(5.6, -7.2, DECK, 4.3, 1.5, 1.45, WHITE)
    m.box(-20, 2.1, DECK, 1.5, 1.3, 1.35, PLANT)
    m.box(2.4, 4.2, DECK, 1.3, 1.3, 1.75, PLANT)
    for x in (-15.8, 16.2):                # Low framed skylights
        m.box(x, -1, DECK, 3.7, 1.8, .42, PLANT, top=glass('5d6d72'))
        if m.detail:
            for i in range(5):
                m.box(x - 1.7 + .85 * i, -1, 27.17, .14, 1.8, .06, WHITE, bottom=False)
            m.box(x, -1, 27.17, 3.7, .14, .07, WHITE, bottom=False)
    if m.detail:
        for i in range(4):
            m.box(4 + i * 1.05, -7.2, 28.2, .75, 1, .07, SHADE, bottom=False)
        for x, y in ((-12, -7), (-17, 5.5), (11, 5), (12.5, -7), (20.5, 6), (-9.5, 6.5)):
            m.column(x, y, DECK, .12, .75, PLANT, 6)


def build(m):
    front, natoma, minna = m.wall((W, S), (E, S)), m.wall((E, S), (E, NATOMA)), m.wall((W, MINNA), (W, S))
    mid = front.length / 2
    nine = [(mid + s, WIDE) for s in (-21.1, -3 * PITCH, -2 * PITCH, -PITCH, 0, PITCH, 2 * PITCH, 3 * PITCH, 21.1)]
    natoma_bays = [(d, w) for d, w in SIDE]
    minna_bays = [(minna.length - d - (.6 if w < 1 else 0), w) for d, w in SIDE]
    for name, w, bays in (('front', front, nine), ('natoma', natoma, natoma_bays), ('minna', minna, minna_bays)):
        upper(m, name, w, bays)
        if m.detail:
            ornament(m, w, bays, name == 'minna')
    ground_front(m, front, nine)
    ground_side(m, natoma, 'natoma', False)
    ground_side(m, minna, 'minna', True)

    roof(m)
    fire_escape(m)

    # Street mouldings. The upper one is the original 1907 roofline.
    belt(m, 5.05, 5.42, .12, DARKTRIM)
    belt(m, 5.42, 5.76, .42, DARKTRIM)
    belt(m, 17.3, 17.62, .16, STONE)
    belt(m, 17.96, CORNICE, .92, TRIM)
    belt(m, 17.62, 17.96, .1 if m.detail else .5, SPANDREL, under=False)

    length = natoma.length
    parapet(m, front, [(0, 27.68), *gable(mid - 21.1), (6.3, 27.73),
                       (front.length - 6.3, 27.73), *gable(mid + 21.1), (front.length, 27.68)])
    parapet(m, natoma, [(0, 27.68), *gable(3.35), (6.3, 27.84), (length, 27.94)])
    length = minna.length
    parapet(m, minna, [(0, 28.35), (length - 18.4, 28.35), (length - 18.35, 27.86), (length - 6.3, 27.82),
                       *gable(length - 3.35), (length, 27.68)])
    for w, a, b in ((front, 0, 6.2), (front, front.length - 6.2, front.length),
                    (natoma, 0, 6.2), (minna, length - 6.2, length)):
        block(m, w, a, b, 27.02, 27.17, .3, TRIM, back=0, caps=True)

    # Rear. Laser returns show window bays opening on the light court.
    for i, (name, bays) in enumerate((('rear-a', (15.93, 10.62, 5.31)), ('rear-b', (-5.31, -10.62, -15.6)))):
        a, b = ((17.5, 9.65), (.2, 9.65)) if not i else ((.2, 10.35), (-17.4, 10.35))
        w = m.wall(a, b)
        upper(m, name, w, [(a[0] - x, 2.9 if x > -15 else 2.7) for x in bays], 5, (2, 3, 4), False)
        parapet(m, w, [(0, 27.5), (w.length, 27.5)])
    for a, b, top in (((E, NATOMA), (17.5, NATOMA), 27.65), ((17.5, NATOMA), (17.5, 9.65), 27.65),
                      ((.2, 9.65), (.2, 10.35), 27.5),
                      ((-17.4, 10.35), (-17.4, MINNA), 28.35), ((-17.4, MINNA), (W, MINNA), 28.35)):
        w = m.wall(a, b)
        block(m, w, 0, w.length, -1.2 if abs(a[0]) > 17.4 and a[1] == b[1] else 5, BAND, 0, STONE, ends=False)
        parapet(m, w, [(0, top), (w.length, top)])
    court = [(-17.4, 10.35), (.2, 10.35), (.2, 9.65), (17.5, 9.65), (17.5, 11.05), (-17.4, 12.68)]
    m.cap(court, 5.5, MEMBRANE)

    # Two-bay awning, entrance canopy and a blank blade sign.
    a, b, y = -12.7, -3.3, S - 1.45
    m.quad((a, y, 3.35), (b, y, 3.35), (b, S - .02, 4.75), (a, S - .02, 4.75), AWNING)
    m.quad((a, y, 3.02), (b, y, 3.02), (b, y, 3.35), (a, y, 3.35), AWNING)
    m.quad((a, S - .02, 4.75), (b, S - .02, 4.75), (b, y, 3.3), (a, y, 3.3), SHADE)
    m.tri((a, S - .02, 3.35), (a, y, 3.35), (a, S - .02, 4.75), AWNING)
    m.tri((b, y, 3.35), (b, S - .02, 3.35), (b, S - .02, 4.75), AWNING)
    m.box(.05, S - .55, 5.36, 5.2, 1.1, .42, DARKTRIM)
    m.box(W + .5, S - .5, 3.2, .16, .75, 1.75, SHADE)
    m.light(.05, S - 1, 4.4, 5, 'ffc98c')
