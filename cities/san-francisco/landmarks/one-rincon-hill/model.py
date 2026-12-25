"""One Rincon Hill. Local measurements in metres. See source.json."""
from math import hypot
from art import curtain, edges, glass, lit, metal, turf, warm, water

PLACE = {'name': 'One Rincon Hill',
 'at': [-122.39215966, 37.78598407],
 'angle': 134.422,
 'group': 'building',
 'order': 53,
 'view': [-10, 8, 84, 16.98, 56, 72],
 'detail': 54,
 'replace': [[[13.41, -26.95], [13.55, -24.65], [38.56, -22.76], [38.29, 17.2], [41.16, 17.23],
              [40.96, 27.62], [30.63, 27.49], [30.7, 23.77], [15.6, 23.99], [15.61, 23.06], [4.06, 22.94],
              [4.07, 21.44], [-0.56, 21.46], [-0.56, 24.79], [-5.78, 24.49], [-5.25, 26.37],
              [-8.42, 27.22], [-19.77, 27.53], [-31.83, 24.48], [-35.4, 22.74], [-34.06, 22.64],
              [-34.02, 21.63], [-41.16, 21.66], [-40.63, -13.91], [1.49, -13.45], [1.68, -27.48]]]}

# Laser returns, in metres above the local ground (31 m in the survey datum).
DECK = 10.2
SHOULDER = 152.4
TIER = 172.3
CROWN = 183.5
TOP = 184.8
BASE = -10
# Residential floors are 2.9 m apart, then 3.2 m near the top.
FLOORS = [round(13.2 + 2.9 * i, 2) for i in range(43)] + [139.2, 142.4, 145.5, 148.8]
UPPER = [155.6, 158.8, 162, 165.2, 168.6]
# Six floors fill each tall bay of the curved front.
STAGES = [10.2, 27.9, 45.3, 62.7, 80.9, 98.5, 115.9, 133.3, SHOULDER]

# The curved southwest front, right to left. Each inner point is a mullion.
CURVE = [(-9.4, 28.5), (-13.5, 29), (-17.7, 29.1), (-21.7, 28.8), (-25.8, 28), (-29.8, 26.9), (-35.3, 24)]
SLOT = [(-0.3, 26.1), (-3.3, 26.1), (-4.6, 26.1), (-4.6, 27.4), (-6.2, 27.8), (-6.2, 25.4), (-9.4, 25.8)]
SHAFT = [(-35.3, -1.9), (-5.9, .4), (-6.2, 4.4), (-0.3, 5)] + SLOT + CURVE
NECK = [(-35.3, 7.9), (-30.2, 7.4), (-30.2, 2.2), (-0.3, 5)] + SLOT + CURVE
OVAL = [(-35.3, 8.2), (-32.8, 7.1), (-29, 5.9), (-25, 5.3), (-20, 5.2), (-15, 5.7), (-11, 6.8), (-7, 8.7),
        (-4.6, 10.9), (-3.2, 13.3), (-2.8, 16), (-3.3, 19), (-4.8, 21.8), (-7, 23.9), (-9.4, 25.2)]
BACK = [(x, y - .9) for x, y in CURVE]
PODIUM = [(-40.63, -13.91), (1.49, -13.45), (1.68, -27.48), (13.41, -26.95), (13.55, -24.65),
          (38.56, -22.76), (38.29, 17.2), (41.16, 17.23), (40.96, 27.62), (30.63, 27.49), (30.7, 23.77),
          (15.6, 23.99), (4.06, 22.94), (4.07, 21.44), (-2, 21.4), (-2, 19), (-40.7, 19)]


def build(m):
    fine = m.detail
    # The distant tint includes the pale floor edges that are left out there.
    wall = curtain('5b9ca3' if fine else '78adb1')
    bay = curtain('568f9b')
    white = 'e9e9e4'
    stone = 'd8d5cc'
    slot = glass('34474f')
    silver = metal('93a9b5')
    louver = metal('c3d0d6')
    deck = 'b9b4a8'
    roof = 'c9c8c2'
    plant = metal('8a9294')

    def strip(a, b, s0, s1, z0, z1, out, paint, ends=True, top=True):
        """A raised band on the face from a to b. Distances run along the face."""
        w = m.wall(a, b)
        m.quad(w.pt(s0, z0, out), w.pt(s1, z0, out), w.pt(s1, z1, out), w.pt(s0, z1, out), paint)
        if not fine:
            return
        if ends:
            m.quad(w.pt(s0, z0), w.pt(s0, z0, out), w.pt(s0, z1, out), w.pt(s0, z1), paint)
            m.quad(w.pt(s1, z0, out), w.pt(s1, z0), w.pt(s1, z1), w.pt(s1, z1, out), paint)
        if top:
            m.quad(w.pt(s0, z1, out), w.pt(s1, z1, out), w.pt(s1, z1), w.pt(s0, z1), paint)

    def tower(plan, lo, hi):
        for a, b in edges(plan):
            if a in CURVE and b in CURVE:
                paint = bay
            elif a in SLOT and b in SLOT:
                paint = white if a[0] == -4.6 else wall if a[0] == -0.3 else slot
            else:
                paint = wall
            m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), paint)

    # Main shaft, the low northeast shoulder, then the narrower upper floors.
    tower(SHAFT, BASE, SHOULDER)
    m.cap(SHAFT, SHOULDER, roof)
    tower(NECK, SHOULDER, TIER)
    m.cap(NECK, TIER, roof)

    # White frame of the curved front: seven mullions and six-storey stages.
    curve = list(zip(CURVE, CURVE[1:]))
    for i, (a, b) in enumerate(curve):
        length = hypot(b[0] - a[0], b[1] - a[1])
        first = .9 if i == 0 else .5
        last = 1.9 if i == 5 else .5
        strip(a, b, 0, first, BASE, TIER, .3, white, top=False)
        strip(a, b, length - last, length, BASE, TIER, .3, white, top=False)
        for z in STAGES:
            strip(a, b, first, length - last, z - .45, z + .45, .3, white, ends=False)
        strip(a, b, first, length - last, TIER - 1, TIER, .3, white, ends=False, top=False)
        if fine:
            for z in FLOORS + UPPER:
                if min(abs(z - s) for s in STAGES) > 1:
                    strip(a, b, first, length - last, z - .09, z + .09, .1, metal('4a6970'), False, False)
            strip(a, b, (first + length - last) / 2 - .06, (first + length - last) / 2 + .06,
                  STAGES[0], TIER - 1, .12, metal('4a6970'), False, False)

    # The free-standing top of that front rises past the crown.
    screen = [(x, y + .3) for x, y in CURVE] + BACK[::-1]
    m.prism(screen, TIER, TOP, white)
    m.prism([(-4.6, 26.1), (-4.6, 27.4), (-6.2, 27.8), (-6.2, 26.3)], TIER, TOP, white)

    # Oval crown, flat along the southeast end. Its wide rim surrounds a sunken roof.
    crown = OVAL + BACK
    rim = [(-19 + (x + 19) * .89, 16.5 + (y - 16.5) * .84) for x, y in crown]
    well = [(-25.2, 20.2), (-11.7, 20.2), (-11.7, 25.6), (-25.2, 25.6)]
    m.sides(crown, TIER, crown, CROWN, silver)
    m.cap(crown, CROWN, metal('a4afb3'), [rim[::-1]])
    m.sides(rim[::-1], 181.2, rim[::-1], CROWN, silver)
    m.cap(rim, 181.2, roof, [well[::-1]])
    m.sides(well[::-1], 175.2, well[::-1], 181.2, plant)
    m.cap(well, 175.2, metal('6d7679'))
    # Dark reveal between the white screen and the crown's flat end.
    m.quad((-35.38, 23.1, TIER), (-35.38, 21.2, TIER), (-35.38, 21.2, CROWN), (-35.38, 23.1, CROWN), slot)
    # The weather beacon is a restrained line of light around the crown.
    for a, b in edges(crown):
        if a in OVAL and b in OVAL:
            length = hypot(b[0] - a[0], b[1] - a[1])
            strip(a, b, 0, length, TIER + .5, TIER + .95, .16, lit('ffc27a'), False, False)
            if fine:
                for z in (175, 177, 179, 181, 183):
                    strip(a, b, 0, length, z, z + .4, .28, louver, False)

    # Roof plant and the window-washing boom, all below the screen.
    m.box(-15.2, 23, 175.2, 5.4, 4.6, 6.2, louver, bottom=False)
    m.box(-21.6, 23, 175.2, 5.6, 4.2, 2.3, louver, bottom=False)
    m.box(-15, 17.1, 181.2, 16.5, .9, 1.1, plant, .16, bottom=False)
    m.box(-17.5, 12.6, 181.2, 2, 3.3, 1.3, plant, bottom=False)
    m.box(-22.4, 8.9, 181.2, 5.2, 1.5, 1, plant, bottom=False)
    if fine:
        for x in (-23.1, -20.2):
            m.column(x, 23, 177.5, 1.05, .5, metal('586569'), 10)
        for x, y in ((-29, 18), (-29, 21), (-26.5, 12), (-9, 13)):
            m.box(x, y, 181.2, 1.2, 1.2, .8, plant, bottom=False)

    # Recessed balcony bays on both ends.
    def recess(x, y0, y1, side, lo, hi, reach, levels):
        q = x + side * .08
        ys = (y0, y1) if side > 0 else (y1, y0)
        m.quad((q, ys[0], lo), (q, ys[1], lo), (q, ys[1], hi), (q, ys[0], hi), slot)
        if fine and reach:
            for z in levels:
                if lo < z < hi:
                    m.box(x + side * reach / 2, (y0 + y1) / 2, z - .25, reach, y1 - y0, .3, white)
                    e = x + side * reach
                    m.quad((e, ys[0], z + .05), (e, ys[1], z + .05), (e, ys[1], z + 1.05),
                           (e, ys[0], z + 1.05), glass('7fa9ad'))

    levels = FLOORS + [SHOULDER] + UPPER
    recess(-35.3, 5, 7.9, -1, DECK, SHOULDER, 1.1, levels)
    recess(-35.3, 21.2, 23.7, -1, DECK, TIER, 0, levels)
    recess(-0.3, 9.1, 12.3, 1, DECK, TIER, 1.1, levels)
    if fine:
        for z in FLOORS:
            m.box(-4.7, 2.5, z - .25, 2.4, 3.6, .3, white)
        for z in UPPER:
            m.box(-32.4, 5.6, z - .25, 4.2, 3.6, .3, white)
        for z in levels:
            m.box(-7.8, 26.7, z - .25, 3.2, 1.6, .3, white)

    # Pale floor edges. The long glass faces and each end have separate runs.
    if fine:
        runs = [((-35.3, -1.9), (-5.9, .4), FLOORS), ((-0.3, 5), (-0.3, 9.1), levels),
                ((-0.3, 12.3), (-0.3, 26.1), levels), ((-0.3, 26.1), (-3.3, 26.1), levels),
                ((-35.3, 23.7), (-35.3, 21.2), levels), ((-35.3, 21.2), (-35.3, 7.9), levels),
                ((-35.3, 5), (-35.3, -1.9), FLOORS), ((-30.2, 2.2), (-0.3, 5), UPPER)]
        for a, b, heights in runs:
            length = hypot(b[0] - a[0], b[1] - a[1])
            for i, z in enumerate(heights):
                # Half of each long run has a deeper edge, alternating by floor.
                strip(a, b, 0, length, z - .22, z + .22, .16, white, ends=False)
                if length > 12:
                    half = length * .52
                    s = 0 if i % 2 else length - half
                    strip(a, b, s, s + half, z - .42, z - .22, .16, white, False, False)
    for a, b, z in (((-35.3, -1.9), (-5.9, .4), SHOULDER), ((-35.3, 5), (-35.3, -1.9), SHOULDER),
                    ((-30.2, 2.2), (-0.3, 5), TIER), ((-0.3, 5), (-0.3, 26.1), TIER),
                    ((-35.3, 21.2), (-35.3, 7.9), TIER)):
        strip(a, b, 0, hypot(b[0] - a[0], b[1] - a[1]), z - .8, z, .2, white, False)

    # Garage podium and terraced townhouses, about half as tall as the old block.
    m.prism(PODIUM, BASE, DECK, stone, cap=deck)
    blocks = [([(-40.7, -4), (-35.3, -4), (-35.3, 19), (-40.7, 19)], 12.3),
              ([(27, -23.64), (38.56, -22.76), (38.29, 17.2), (27, 17.2)], 12.9),
              ([(15.6, 10.5), (27, 10.5), (27, 17.2), (30.7, 17.2), (30.7, 23.77), (15.6, 23.99)], 13.4),
              ([(30.7, 17.2), (41.16, 17.23), (40.96, 27.62), (30.63, 27.49)], 16.3)]
    for ring, top in blocks:
        m.prism(ring, DECK, top, stone, cap=roof)
    for y in (4, -3.7, -11.3, -19):
        m.box(23.3, y, DECK, 3.6, 6.4, 2.1, stone, top=roof, bottom=False)
    m.box(-4.2, -7.8, DECK, 8, 4.4, 2, stone, top=roof, bottom=False)
    # Lap pool, and a second still water court inferred from missing returns.
    m.box(11.2, 13, DECK, 6.6, 18.4, .12, white, bottom=False)
    m.box(11.2, 13, DECK + .12, 5.4, 17.2, .1, water('62b6c2'), bottom=False)
    for x, w in ((1.6, 2.6), (15.4, 8.6)):
        m.box(x, -5.4, DECK, w, 8.6, .16, water('5f929b'), bottom=False)
    for x, y, w, d in ((-20, -11.8, 26, 2), (-20, -6.4, 22, 1.6), (17.6, -14, 3, 15), (5.6, -20, 4, 9)):
        m.box(x, y, DECK, w, d, .7, turf('7d9a63'), bottom=False)

    # Individual rooms along the townhouse and garage frontages.
    n = 0
    for a, b in edges(PODIUM):
        length = hypot(b[0] - a[0], b[1] - a[1])
        if length < 6 or (a[1] == 19 and b[1] == 19):
            continue
        w = m.wall(a, b)
        count = max(2, round(length / 3.7))
        step = length / count
        for z in (-6.2, -2.9, .4, 3.7, 7):
            for i in range(count):
                n += 1
                on = (n * 37 + int(z * 10) * 11) % 23 < 4
                w.panel(step * (i + .5), z, step * .68, 2.35, warm('71898a') if on else glass('5a7f88'), .08)
        strip(a, b, 0, length, DECK - .5, DECK, .2, white, False)
