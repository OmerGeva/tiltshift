"""555 Mission Street. Local measurements in metres. See source.json.

+X faces Mission Street, +Y the public plaza, -X Minna Street and
-Y the neighbour at 535 Mission. The survey shows floors about 4 m apart.
Bands use the 4.07 m module of the curtain material so lit rooms stay whole.
"""
from art import (clear_glass, curtain, edges, glass, metal, pavers, warm)

PLACE = {'name': '555 Mission Street',
 'at': [-122.39856159, 37.78853086],
 'angle': 134.89,
 'group': 'building',
 'order': 72,
 'view': [0, 0, 84, 17.7, 59, 80],
 'detail': 54,
 'replace': [[[11.76, -20.39], [11.75, -22.94], [24.18, -22.94], [23.87, -13.46], [23.1, -12.79],
              [24.06, -12.8], [24.17, 22.65], [-10.0, 22.94], [-10.26, 17.96], [-24.18, 17.99],
              [-24.13, -12.78], [-22.71, -12.79], [-22.63, -20.48]]]}

SOFFIT, LEDGE, WING, SHOULDER, BAY, WELL, DECK, BLADE = 8.2, 25.9, 28.5, 84, 124.2, 136.2, 142, 147.8

# All rings run counterclockwise.
GROUND = [(-24.9, -13), (-22.9, -13), (-22.9, -19.5), (11.7, -19.5), (11.7, -22.9), (23.8, -22.9),
          (23.8, 4.4), (-8, 4.4), (-8, 18.7), (-24.9, 18.7)]
BASE = [(-24.9, -13), (-22.9, -13), (-22.9, -19.5), (11.7, -19.5), (11.7, -22.9), (23.8, -22.9),
        (23.8, 4.4), (23.1, 4.4), (23.1, 7.6), (23.8, 7.6), (23.8, 23.2), (-10.7, 23.2),
        (-10.7, 18.7), (-24.9, 18.7)]
LOWWING = [(-22.9, -19.5), (11.7, -19.5), (11.7, -22.9), (23.8, -22.9), (23.8, -12.9), (19.25, -12.9),
           (19.25, -16.6), (-22.9, -16.6)]
BLOCK = [(19.25, -12.9), (23.8, -12.9), (23.8, 20.3), (-10.7, 20.3), (-10.7, 18.7), (14, 18.7),
         (14, 17.25), (19.25, 17.25)]
SHAFT = [(-24.9, -13), (-22.9, -13), (-22.9, -16.6), (19.25, -16.6), (19.25, 17.25), (14, 17.25),
         (14, 18.7), (-24.9, 18.7)]
TOP = [(-23.1, -16.6), (19.25, -16.6), (19.25, 17.25), (-23.1, 17.25)]
ROOF = [(-23.1, -10), (-18.9, -10), (-18.9, 3), (-6.3, 3), (-6.3, -5.5), (10.5, -5.5), (10.5, 12),
        (13, 12.8), (13, 17.25), (-23.1, 17.25)]
RECESS = [(-18, 5), (-7, 5), (-7, 11.8), (-18, 11.8)]
CROWN = [(-23.1, -16.6), (19.25, -16.6), (19.25, 17.25), (14.6, 13), (14.6, -12.5), (-18.6, -12.5)]


FLOORS = [9.5 + 4.07 * i for i in range(32)]


def build(m):
    green = curtain('688f97')
    spandrel = '9dbbb8'
    joint = '5f8288'
    fin = 'c3d1d0'
    rim = metal('dfe3dd')
    screen = glass('a3c4c3')
    white = 'd9dad4'
    grey = metal('9ba2a2')
    dark = metal('586569')
    stone = 'a69f95'

    def face(ring, i):
        return m.wall(ring[i], ring[(i + 1) % len(ring)])

    def bands(w, lo, hi):
        for z in FLOORS:
            if lo <= z < hi - 1:
                w.panel(w.length / 2, z, w.length, 0.95, spandrel, 0.06)

    def floors(ring, lo, hi, skip=()):
        """Pale floor bands and quiet glazing joints on the exposed faces."""
        for i, (a, b) in enumerate(edges(ring)):
            if i in skip:
                continue
            w = m.wall(a, b)
            bands(w, lo, hi)
            n = round(w.length / 3)
            for j in range(1, n):
                w.panel(w.length * j / n, lo, 0.13, hi - lo, joint, 0.1)

    def coping(ring, z, skip=(), h=0.55):
        for i, (a, b) in enumerate(edges(ring)):
            if i not in skip:
                w = m.wall(a, b)
                w.panel(w.length / 2, z - h, w.length, h, rim, 0.16)

    # Street level. The lobby stands back under the plaza corner.
    m.sides(GROUND, -3, GROUND, SOFFIT, glass('435254'))
    m.cap([(-10.7, 4.4), (23.8, 4.4), (23.8, 23.2), (-10.7, 23.2)][::-1], SOFFIT, 'c9c8c2')
    m.quad((-8, 4.4, 0.12), (23.8, 4.4, 0.12), (23.8, 23.2, 0.12), (-8, 23.2, 0.12), pavers('aaa9a4'))
    wood = m.wall((20.5, 4.4), (-8, 4.4))
    m.quad((-8, 4.4, 0.24), (20.6, 4.4, 0.24), (20.6, 19, 0.24), (-8, 19, 0.24), 'c3a27f')
    for i in range(5):
        wood.panel(2.85 + i * 5.7, 0.2, 5.1, 7.2, warm('bd8049'), 0.1)
    for x in (-6.5, 1.5, 9.5, 17.5):
        m.box(x, 17.3, 0, 1.5, 1.5, SOFFIT, stone, top=False, bottom=False)
    m.box(22.7, 21.9, 0, 1.7, 1.7, SOFFIT, stone, top=False, bottom=False)
    m.box(22.7, 6, 0, 2.2, 3.2, SOFFIT, stone, top=False, bottom=False)
    m.box(22.7, 14, 0, 1.7, 1.7, SOFFIT, stone, top=False, bottom=False)
    street = face(GROUND, 5)
    for s in (0.9, 6.6, 12.3, 18, 23.7):
        street.box(s, 0, 1.8, 0.5, SOFFIT, stone, 0.1)
    for x in (-3, 6, 15):
        m.light(x, 13, 0.4, 7, 'ffc98a')
    if m.detail:
        pane = clear_glass('b9dbd8')
        m.quad((20.6, 19, 0.2), (-8, 19, 0.2), (-8, 19, SOFFIT), (20.6, 19, SOFFIT), pane)
        m.quad((20.6, 4.4, 0.2), (20.6, 19, 0.2), (20.6, 19, SOFFIT), (20.6, 4.4, SOFFIT), pane)
        for i in range(8):
            m.box(-8 + i * 28.6 / 7, 19.02, 0.2, 0.14, 0.14, SOFFIT - 0.2, metal('78827f'), top=False, bottom=False)
        for z in (2.9, 5.5):
            m.quad((20.6, 19.1, z), (-8, 19.1, z), (-8, 19.1, z + 0.12), (20.6, 19.1, z + 0.12), metal('78827f'))
            m.quad((20.7, 4.4, z), (20.7, 19, z), (20.7, 19, z + 0.12), (20.7, 4.4, z + 0.12), metal('78827f'))
        street.panel(street.length / 2, 6.7, street.length, 1.3, stone, 0.2)
        minna = face(GROUND, 9)
        for i in range(6):
            minna.box(1 + i * (minna.length - 2) / 5, 0, 1.4, 0.4, SOFFIT, stone, 0.1)

    # Four office floors project over the street, with an occupied ledge above.
    m.sides(BASE, SOFFIT, BASE, LEDGE, green)
    m.cap(BASE, LEDGE, white)
    m.prism(LOWWING, LEDGE, WING, green, white)
    # Two stepped volumes interlock above the base.
    m.prism(BLOCK, LEDGE, SHOULDER, green, white)
    m.sides(SHAFT, LEDGE, SHAFT, BAY, green)
    m.cap(SHAFT, BAY, white)
    # The glazed screen above encloses a sunken equipment well.
    m.prism(TOP, BAY, WELL, green, metal('a9adab'))
    m.sides(ROOF, WELL, ROOF, DECK, screen)
    m.cap(ROOF, DECK, white, [RECESS[::-1]])
    m.sides(RECESS[::-1], DECK - 2, RECESS[::-1], DECK, grey)
    m.cap(RECESS, DECK - 2, white)
    # An L-shaped crown wraps two sides and tapers to a point at each end.
    m.prism(CROWN, WELL, BLADE, screen, white)
    m.box(-11.6, -7.4, WELL, 5.8, 9.4, 4.8, grey, bottom=False)
    m.box(10.3, -9, WELL, 8.2, 6.8, 2.8, metal('b7bbb8'), bottom=False)

    # The finned bays read from afar as two bright vertical fields.
    coping(BLOCK, SHOULDER, (4, 5, 6, 7))
    coping(SHAFT, BAY, (1, 2, 3, 4))
    coping(ROOF, DECK, tuple(range(8)))
    coping(CROWN, BLADE, (), 0.3)
    coping(BASE, LEDGE, (0, 1, 2, 3, 4, 12, 13), 0.6)
    if not m.detail:
        return

    floors(BASE, SOFFIT, LEDGE, (7, 12, 13))
    floors(BLOCK, 32, SHOULDER - 1, (4, 5, 6, 7))
    floors(SHAFT, 28.2, BAY - 1, (3, 4, 5, 6, 7))
    floors([(19.25, -16.6), (19.25, -12.9)], 32, SHOULDER, (1,))
    # The rest of the shaft is exposed only above the shoulder.
    floors([(19.25, -16.6), (19.25, 17.25), (14, 17.25), (14, 18.7), (-24.9, 18.7)], 84.2, BAY - 1, (2, 3, 4))
    lower = m.wall((-10.7, 18.7), (-24.9, 18.7))
    upper = m.wall((14, 18.7), (-24.9, 18.7))
    minna = face(SHAFT, 7)
    bands(lower, SOFFIT, SHOULDER)
    bands(upper, SHOULDER, BAY)
    bands(minna, SOFFIT, BAY)
    for w, lo, hi in ((lower, SOFFIT, SHOULDER), (upper, SHOULDER, BAY), (minna, SOFFIT, BAY)):
        n = round(w.length / 2)
        for j in range(n + 1):
            s = w.length * j / n
            m.quad(w.pt(s - 0.12, lo), w.pt(s - 0.12, lo, 0.5), w.pt(s - 0.12, hi, 0.5), w.pt(s - 0.12, hi), fin)
            m.quad(w.pt(s + 0.12, lo, 0.5), w.pt(s + 0.12, lo), w.pt(s + 0.12, hi), w.pt(s + 0.12, hi, 0.5), fin)
            w.panel(s, lo, 0.24, hi - lo, fin, 0.5)
    floors(TOP, BAY, WELL)
    # A recessed storey separates the base from the shoulder.
    for i, start in ((2, 0.0), (1, 17.5)):
        w = face(BLOCK, i)
        span = w.length - start
        w.panel(start + span / 2, LEDGE, span, 2.6, 'd0cabd', 0.07)
        n = round(span / 5.5)
        for j in range(n):
            w.panel(start + span * (j + 0.5) / n, LEDGE + 0.6, span / n - 1.1, 1.5, glass('344648'), 0.12)
    # Glazing joints on the translucent screens.
    for ring, top in ((ROOF, DECK), (CROWN, BLADE)):
        for a, b in edges(ring):
            w = m.wall(a, b)
            n = round(w.length / 3)
            for j in range(1, n):
                w.panel(w.length * j / n, WELL, 0.12, top - WELL - 0.3, rim, 0.07)
    # Cooling fans, a smaller plant room and the folded window-washing rig.
    for x in (-13, -10.2):
        for y in (-10.4, -7.4, -4.4):
            m.column(x, y, 141, 1.15, 0.45, dark)
    m.box(-15.5, 0.4, WELL, 6, 2.2, 1.8, grey, bottom=False)
    m.box(-12.5, 8.4, DECK - 2, 6, 2.6, 1.1, grey, bottom=False)
    m.box(5.5, 3, DECK, 3, 2.2, 1.6, grey, bottom=False)
    m.beam((5.5, 3, DECK + 1.5), (5.5, 3, 147.2), 0.35, grey, 6)
    m.beam((-4.5, 3.4, 147), (12.5, 3.4, 147), 0.25, grey, 4)

    # The grove beside the plaza follows the surveyed low canopy.
    for x, y, h in ((-27, 25.5, 5), (-21.5, 25.5, 4.3), (-16, 25.5, 4.9), (-27, 30.5, 5.8), (-21.5, 30.5, 5.5),
                    (-16, 30.5, 5.1), (-24, 34.8, 5.3)):
        m.tree(x, y, 0, h)
