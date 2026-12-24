"""Merchants Exchange Building, 465 California Street. Metres. See source.json.

Local +Y faces California Street and +X faces Leidesdorff Street.
"""
from art import ashlar, brass, brick, glass, lit, metal, window

PLACE = dict(name='Merchants Exchange Building', at=[-122.4021555, 37.7926172], angle=8.5,
             group='building', order=101, view=[4, 14, 48, 19.2, 45, 236], detail=54,
             replace=[[(-18.9, -22.1), (18.2, -22.1), (17.9, 21.9), (-18.9, 21.9)]])

W, E, SE, S, N = -19.3, 18.2, 18.75, -23.3, 21.95   # wall planes
CW, CE, CS, CN = -10.25, 2.25, -9.7, 4.8            # light court
RET = 14.9                                         # south end of the dressed corner on Leidesdorff
MID = (W + E) / 2
LONG = E - W
BASE, THIRD, ORDER, FRIEZE, CORNICE = 11.7, 15.6, 46.6, 54.0, 57.6
STOREY = (ORDER - THIRD) / 8

STONE = ashlar('cbc9c0')
TRIM = 'd8d5cb'
BRICK = brick('ceb48a')
TERRA = 'd3bd96'
TERRA_LIGHT = 'dcc9a5'
PLAIN = brick('cbbd9f')
COURT = brick('d6d0c0')
DARK = '3d4a52'
ROOF = '88939a'
ROOF_LIGHT = 'aeb3b2'
PLANT = 'b7bcbc'
COPING = 'cfc8b7'


def build(m):
    def pane(wall, s, z, w, h, key, out=.04, blind=True):
        """Dark sash with a stable minority of occupied rooms."""
        n = (key * 7919 + int(z * 10) * 104729 + int(s * 10) * 1299709) % 1009
        on = n % 100 < 17
        wall.panel(s, z, w, h, window('6a6a5c') if on else glass(DARK), out)
        if m.detail and blind and not on and n % 3 == 0:
            wall.panel(s, z + h * .56, w * .88, h * .38, 'aaa798', out + .025)
        elif m.detail and blind:
            wall.panel(s, z + h * .49, w, .07, '2d3435', out + .025)

    def slab(wall, a, b, z, top, out, paint, ends=False, back=0.):
        """Front, sill, soffit and optional returns. The hidden back is left open."""
        p = wall.pt
        wall.panel((a + b) / 2, z, b - a, top - z, paint, out)
        m.quad(p(a, top, out), p(b, top, out), p(b, top, back), p(a, top, back), paint)
        m.quad(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), paint)
        if ends:
            jambs(wall, a, b, z, top, out, paint, back)

    def jambs(wall, a, b, z, top, out, paint, back=0.):
        p = wall.pt
        m.quad(p(b, z, out), p(b, z, back), p(b, top, back), p(b, top, out), paint)
        m.quad(p(a, z, back), p(a, z, out), p(a, top, out), p(a, top, back), paint)

    def pier(wall, a, b, z, top, out, paint, back=0.):
        wall.panel((a + b) / 2, z, b - a, top - z, paint, out)
        if m.detail:
            jambs(wall, a, b, z, top, out, paint, back)

    def corner_band(z, top, north, east, paint):
        """A projecting course along California that turns the Leidesdorff corner."""
        m.box((W + E + east) / 2, N + (north - .1) / 2, z, LONG + east, north + .1, top - z, paint)
        m.box(E + east / 2, (RET + N - .1) / 2, z, east, N - .1 - RET, top - z, paint)

    # Walls. Each wall runs with its outside on the right.
    north = m.wall((E, N), (W, N))
    south = m.wall((W, S), (SE, S))
    east = m.wall((SE, S), (E, N))
    west = m.wall((W, N), (W, S))
    north.panel(LONG / 2, 9.9, LONG, THIRD - 9.9, STONE, 0)
    north.panel(LONG / 2, THIRD, LONG, CORNICE - THIRD, BRICK, 0)
    for wall in (south, east, west):
        wall.panel(wall.length / 2, -1.5, wall.length, CORNICE + 1.5, PLAIN, 0)

    # Light court with a sloping glass roof over the exchange hall.
    court = [m.wall((CW, CS), (CW, CN)), m.wall((CE, CS), (CW, CS)),
             m.wall((CW, CN), (CE, CN)), m.wall((CE, CN), (CE, CS))]
    for wall in court:
        wall.panel(wall.length / 2, 6, wall.length, CORNICE - 6, COURT, 0)
    glazing = glass('6f8b90')
    m.quad((CW, CS, 6.9), (0, CS, 9.6), (0, CN, 9.6), (CW, CN, 6.9), glazing)
    m.quad((0, CS, 9.6), (CE, CS, 9.0), (CE, CN, 9.0), (0, CN, 9.6), glazing)

    # Granite base. A recessed porch occupies the middle three of nine bays.
    middle = LONG / 2
    gate = 5.55
    centres = [middle + 4 * i for i in range(-3, 4)]
    ends = [middle - 16.35, middle + 16.35]
    for a, b in ((0, middle - gate), (middle + gate, LONG)):
        north.panel((a + b) / 2, -1.5, b - a, 11.4, STONE, 0)
    x0, x1, back = MID - gate, MID + gate, N - 3.1
    porch = m.wall((x1, back), (x0, back))
    porch.panel(gate, -1.5, 2 * gate, 11.4, STONE, 0)
    m.quad((x1, N, -1.5), (x1, back, -1.5), (x1, back, 9.9), (x1, N, 9.9), STONE)
    m.quad((x0, back, -1.5), (x0, N, -1.5), (x0, N, 9.9), (x0, back, 9.9), STONE)
    m.quad((x0, N, 9.9), (x1, N, 9.9), (x1, back, 9.9), (x0, back, 9.9), TRIM)
    m.box(MID, N - 1.4, -1.5, 2 * gate, 3.4, 1.62, STONE)
    for i in (-1, 0, 1):
        s = gate + i * 3.6
        porch.panel(s, .15, 2.7, 4.9, glass('2f3b3e'), .05)
        porch.panel(s, 6.6, 2.7, 2.8, glass(DARK), .05)
        if m.detail:
            porch.panel(s, 3.5, 2.7, .12, '25292a', .08)
            porch.panel(s, .15, .1, 3.35, '25292a', .08)
            porch.panel(s, 6.6, .16, 2.8, '25292a', .08)
            porch.panel(s, 5.35, 3.1, .22, TRIM, .1)
    porch.panel(gate, 4.35, 1.7, .5, lit('ffd291'), .1)
    for i in (-1, 1):
        x = MID + i * 2
        n = 16 if m.detail else 8
        m.column(x, N - .45, .12, .78, .45, TRIM, n)
        m.column(x, N - .45, .57, .62, 8.55, 'd2d0c7', n, .53, cap=False)
        m.box(x, N - .45, 9.12, 1.75, 1.05, .5, TRIM)
        m.box(x, N - .45, 9.62, 1.35, 1.3, .28, TRIM)
        if m.detail:
            for k in (-1, 1):
                m.beam((x + k * .72, N - 1.05, 9.2), (x + k * .72, N + .15, 9.2), .27, TRIM, 8)

    # Eight solid piers, with paired sashes above glazed shop bays.
    shops = []
    for side in (-1, 1):
        edges_ = [18.75, 17.55, 14.95, 13.45, 10.75, 9.35, 6.85, gate]
        for k in range(0, 8, 2):
            a, b = sorted((middle + side * edges_[k], middle + side * edges_[k + 1]))
            pier(north, a, b, -1.5, 9.9, .32, STONE)
            if m.detail:
                slab(north, a - .06, b + .06, 9.35, 9.8, .42, TRIM, True)
                slab(north, a - .05, b + .05, 0, .55, .4, STONE, True)
        for k in range(1, 7, 2):
            a, b = sorted((middle + side * edges_[k], middle + side * edges_[k + 1]))
            shops.append(((a + b) / 2, b - a))
    for i, (s, w) in enumerate(shops):
        north.panel(s, .65, w, 4.35, window('5b5a4c') if i in (1, 4) else glass('33413f'), .05)
        pane(north, s - w / 4, 6.6, w / 2 - .1, 2.65, i, .05, False)
        pane(north, s + w / 4, 6.6, w / 2 - .1, 2.65, i + 9, .05, False)
        if m.detail:
            slab(north, s - w / 2, s + w / 2, 5.0, 5.35, .16, TRIM)
            slab(north, s - w / 2, s + w / 2, 6.1, 6.5, .2, TRIM)
            north.panel(s, 3.65, w, .13, '262b2b', .08)
            north.panel(s, .65, .1, 3, '262b2b', .08)
            north.panel(s, 6.6, .18, 2.65, '262b2b', .08)
    m.box(E + .1, (RET + N) / 2, -1.5, .3, N - RET, 11.4, STONE)
    dressed = m.wall((E + .25, RET), (E + .25, N))
    returns = [2.0, 5.15]
    for s in returns:
        dressed.panel(s, .65, 1.7, 4.35, glass('33413f'), .04)
        pane(dressed, s, 6.6, 1.7, 2.65, int(s), .04)
    corner_band(9.9, 10.95, .38, .45, STONE)
    corner_band(10.95, 11.3, .62, .62, TRIM)
    corner_band(11.3, BASE, .95, .85, TRIM)

    # Dressed corner returns above the base.
    m.box(E + .1, (RET + N) / 2, BASE, .3, N - RET, THIRD - BASE, STONE)
    m.box(E + .1, (RET + N) / 2, THIRD, .3, N - RET, CORNICE - THIRD, BRICK)

    openings = [(s, 1.8) for s in ends]
    for s in centres:
        openings += [(s - .82, 1.14), (s + .82, 1.14)]
    openings.sort()
    solid = [0] + [v for s, w in openings for v in (s - w / 2, s + w / 2)] + [LONG]

    def grid(z, top, sill, h, paint, key):
        """A floor of recessed openings between real piers. Flat at a distance."""
        if m.detail:
            slab(north, 0, LONG, z, sill, .25, paint)
            slab(north, 0, LONG, sill + h, top, .25, paint)
            for a, b in zip(solid[::2], solid[1::2]):
                pier(north, a, b, sill, sill + h, .25, paint)
        for s, w in openings:
            pane(north, s, sill, w, h, key, .05 if m.detail else .28)
        for s in returns:
            pane(dressed, s, sill, 1.45, h, key + 31)

    if not m.detail:
        north.panel(middle, BASE, LONG, THIRD - BASE, STONE, .25)
        north.panel(middle, THIRD, LONG, ORDER - THIRD, BRICK, .25)
    grid(BASE, THIRD - .5, 12.35, 2.2, STONE, 2)
    for k in range(8):
        z = THIRD + k * STOREY
        grid(z, z + STOREY, z + .98, 2.12, BRICK, k + 3)
        if m.detail:
            # Broad recessed joints give the brickwork its horizontal banding.
            for dz in (.45, .92, 3.16, 3.62):
                north.panel(middle, z + dz, LONG, .07, 'ab926c', .268)
                dressed.panel(dressed.length / 2, z + dz, dressed.length, .07, 'ab926c', .025)
            for dz in (1.6, 2.25, 2.85):
                for a, b in zip(solid[::2], solid[1::2]):
                    if b - a > .8:
                        north.panel((a + b) / 2, z + dz, b - a, .06, 'ab926c', .268)
    corner_band(THIRD - .5, THIRD - .2, .5, .5, TRIM)
    corner_band(THIRD - .2, THIRD, .7, .65, TRIM)
    corner_band(ORDER - .45, ORDER, .55, .5, TERRA_LIGHT)

    # Two-storey order. The outer bays stay solid, seven pairs sit behind columns.
    outer = 14.55
    for a, b in ((0, middle - outer), (middle + outer, LONG)):
        slab(north, a, b, ORDER, FRIEZE, .25, TERRA, True)
    for floor, z in enumerate((47.45, 50.95)):
        for s in ends:
            if m.detail:
                slab(north, s - 1.2, s + 1.2, z - .25, z + 2.45, .34, TERRA_LIGHT, True, .25)
            pane(north, s, z, 1.75, 2.1, floor + 12, .38)
        for s in centres:
            for d in (-.68, .68):
                pane(north, s + d, z, 1.1, 2.1, floor + 14)
            if m.detail:
                slab(north, s - 1.4, s + 1.4, z - .42, z - .08, .16, TERRA_LIGHT)
                pier(north, s - .13, s + .13, z, z + 2.1, .14, TERRA)
        for s in returns:
            pane(dressed, s, z, 1.45, 2.1, floor + 45)
    for i in range(8):
        s = middle - 14 + 4 * i
        x, y = north.xy(s, .18)
        n = 12 if m.detail else 6
        m.box(x, y, ORDER, 1.35, .95, .5, TERRA_LIGHT)
        m.column(x, y, ORDER + .5, .52, 5.7, TERRA_LIGHT, n, .45, cap=False)
        m.column(x, y, ORDER + 6.2, .46, .85, TERRA_LIGHT, n if m.detail else 4, .72,
                 phase=0 if m.detail else .785)
        m.box(x, y, ORDER + 7.05, 1.4, 1.05, .35, TERRA_LIGHT)
    if m.detail:
        for s in (.75, LONG - .75):
            slab(north, s - .62, s + .62, 52.8, FRIEZE, .42, TERRA_LIGHT, True, .25)
        for a, b in ((.1, 1.0), (6.05, 6.95)):
            pier(dressed, a, b, ORDER, 52.8, .12, TERRA)
            slab(dressed, a - .08, b + .08, 52.8, FRIEZE, .2, TERRA_LIGHT, True)

    # Entablature with attic lights in the frieze and a deep bracketed cornice.
    corner_band(FRIEZE, FRIEZE + .75, .5, .42, TERRA_LIGHT)
    corner_band(FRIEZE + .75, 56.15, .38, .32, TERRA)
    for i, s in enumerate(centres + ends):
        pane(north, s, 54.95, 2.1, .88, i + 60, .42, False)
    corner_band(56.15, 56.45, .72, .6, TERRA_LIGHT)
    corner_band(56.45, 56.95, .8, .66, TERRA)
    corner_band(56.95, CORNICE, 1.85, 1.15, TERRA_LIGHT)
    if m.detail:
        for i in range(37):
            north.box(.5 + i * (LONG - 1) / 36, 56.5, .42, .85, .44, TERRA_LIGHT, 1.2)
        for i in range(7):
            m.box(E + .86, RET + .5 + i * 1.02, 56.5, .4, .42, .44, TERRA_LIGHT)

    # Leidesdorff Street, with grouped sashes and one projecting service flue.
    def east_s(v):
        return (v - S) / (N - S) * east.length
    lanes = [10.9, 9.1, 7.3, 3.3, 1.5, -.3, -4.2, -6.0, -9.9, -11.7, -15.4, -18.3, -21.3]
    floors = [6.9, 12.35] + [THIRD + k * STOREY + .98 for k in range(8)] + [47.45, 50.95, 54.6]
    for j, z in enumerate(floors):
        for i, v in enumerate(lanes):
            pane(east, east_s(v), z, 1.2, 1.95 if z > 54 else 2.1, j * 17 + i)
            if m.detail:
                east.box(east_s(v), z - .16, 1.4, .14, .14, TERRA_LIGHT, .07)
    for i, v in enumerate((9.1, 1.5, -5.1, -10.8, -16.8)):
        east.panel(east_s(v), .7, 3.7, 3.7, window('5b5a4c') if i == 2 else glass('33413f'), .05)
        if m.detail:
            for d in (-.95, .95):
                east.panel(east_s(v) + d, .7, .1, 3.7, '262b2b', .08)
            east.panel(east_s(v), 3.3, 3.7, .12, '262b2b', .08)
    flat = east_s(RET - 1.1)
    east.box(flat / 2, 5.15, flat, .24, .45, TERRA_LIGHT, .12)
    east.box(flat / 2, 46.1, flat, .2, .35, TERRA_LIGHT, .1)
    east.box(east_s(14.2), 0, .9, .55, 61.8, PLAIN, .27)

    # Rear, party wall and court windows.
    for j, z in enumerate(floors[2:]):
        for i, s in enumerate((2.2, 4.6, 8.2, 11.8, 15.4, 19, 21.4, 25.3, 28.2, 31.1, 34.8)):
            pane(south, s, z, 1.2, 2.1 if z < 54 else 1.9, j * 13 + i + 200)
        if z > 19:
            for i, v in enumerate((5.5, 1.8, -1.9, -5.6, -9.3, -13, -16.7, -20.4)):
                pane(west, N - v, z, 1.2, 2.1 if z < 54 else 1.9, j * 11 + i + 400)
    for k, wall in enumerate(court):
        count = 5 if k in (0, 3) else 4
        for j, z in enumerate(floors[2:]):
            for i in range(count):
                s = wall.length * (i + .5) / count
                pane(wall, s, z, 1.25, 1.9, k * 97 + j * 19 + i + 500, blind=False)

    # Rear fire escape.
    rail = '4d5250'
    for k in range(11):
        z = 15.35 + k * STOREY
        south.box(27.7, z, 7.2, 1.15, .12, metal(rail), .62)
        if m.detail:
            for dz in (.55, 1.05):
                m.wire(south.pt(24.1, z + dz, 1.17), south.pt(31.3, z + dz, 1.17), .025, rail)
            for s in (24.1, 27.7, 31.3):
                m.wire(south.pt(s, z + .1, 1.17), south.pt(s, z + 1.05, 1.17), .025, rail)
            if k:
                m.beam(south.pt(25.3, z - STOREY + .12, .75), south.pt(30, z, .75), .09, rail, 4)

    # Roof plates and parapets at the surveyed levels.
    def block(x0, x1, y0, y1, top, wall=PLAIN, roof=ROOF, z=CORNICE):
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, wall, roof)

    block(W, E, 12, N - .8, 61.55)
    block(CW + 2.6, E, CN, 12, 61.55)
    block(-18, CW + 2.6, CN, 12, 60.6)
    block(-18, CW, -8, CN, 60.6)
    block(W, -18, -8, 12, 58.05)
    block(W, CW, S, -8, 61.6)
    block(CW, CE, S, CS, 58, roof=ROOF_LIGHT)
    m.prism([(CE, S), (SE, S), (18.3, CN), (CE, CN)], CORNICE, 60.8, PLAIN, ROOF)
    for a, b, z, top in (((SE - .22, S), (18.08, CN), 60.8, 61.7), ((E - .22, CN), (E - .22, N - .8), 61.55, 62)):
        wall = m.wall(a, b)
        wall.box(wall.length / 2, z, wall.length, .4, top - z, COPING)
    m.box((CE + SE) / 2, S + .2, 60.8, SE - CE - .5, .4, .9, COPING)
    m.box((CW + CE) / 2, S + .2, 58, CE - CW, .4, .3, COPING)
    m.box((W + CW) / 2, S + .2, 61.6, CW - W, .4, .42, COPING)
    m.box(CE + .2, (CS + CN) / 2, 60.8, .4, CN - CS, .5, COPING)
    m.box(CW - .2, (-8 + CN) / 2, 60.6, .4, CN + 8, .35, COPING)
    m.box((CW + CE) / 2, CS - .2, 58, CE - CW, .4, .28, COPING)

    # Attic above the cornice, stepped forward at the street corner.
    m.box((W + 12.6) / 2, N - .1, CORNICE, 12.6 - W, 1.4, 4.45, TERRA, top=COPING)
    m.box(15.1, N + .1, CORNICE, 5, 1.8, 4.65, TERRA_LIGHT, top=COPING)
    m.box(17.92, 21.55, CORNICE - .3, .64, .9, .36, TERRA_LIGHT)
    if m.detail:
        m.box(15.1, N + 1.06, CORNICE + .5, 4.2, .1, 2.9, TERRA)
        m.box(15.1, N + 1.05, CORNICE + 3.7, 5.2, .16, .3, TERRA_LIGHT)
        m.box((W + 12.6) / 2, N + .66, CORNICE + 3.55, 12.6 - W, .16, .3, TERRA_LIGHT)
        for i in range(8):
            m.box(MID - 14 + i * 4 - .8, N + .85, CORNICE, .7, .5, 1.1, TERRA_LIGHT)

    # Ballroom roof, a stepped pavilion below a square glazed lantern.
    curb = '949196'
    m.box(-1.2, 11.95, 61.55, 13.9, 14.1, 1.4, curb)
    low = [(-7.7, 5.5), (5.3, 5.5), (5.3, 18.4), (-7.7, 18.4)]
    high = [(-6.1, 7.0), (3.7, 7.0), (3.7, 16.9), (-6.1, 16.9)]
    m.prism(low, 62.95, 65.5, 'aea59d', cap=False)
    m.prism(low, 65.5, 66.7, curb, roof=high)
    lantern = [(-4.4, 8.4), (2.6, 8.4), (2.6, 15.4), (-4.4, 15.4)]
    m.prism(lantern, 66.7, 71.3, 'cfcdc5', cap=False)
    peak = (-.9, 11.9, 72.75)
    for a, b in zip(lantern, lantern[1:] + lantern[:1]):
        m.tri((*a, 71.3), (*b, 71.3), peak, glass('b9c7c6'))
        side = m.wall(a, b)
        for i in range(3):
            side.panel(7 * (i + .5) / 3, 67.4, 1.9, 3.1, glass('70848a'), .05)
        if m.detail:
            m.beam((*a, 71.34), peak, .1, 'e3e1d9', 4)
            m.beam((*a, 71.34), (*b, 71.34), .14, 'e3e1d9', 4)
            for t in (.25, .5, .75):
                p = tuple(u + (v - u) * t for u, v in zip((*a, 71.34), (*b, 71.34)))
                m.beam(p, peak, .05, 'e3e1d9', 4)
    m.box(6.45, 11.8, 61.55, 2.2, 4.4, 2.4, PLANT)
    m.column(-.9, 11.9, 72.6, .09, 9.5, 'd9d9d3', 6, .05)

    # Surveyed plant positions. Small fittings are simplified to boxes.
    m.column(-15.5, -6.5, 60.6, 1.12, 9.4, brick('b7a68d'), 14, 1.05, cap='3b3d3c')
    plant = [(6.5, -19.2, 4.9, 6.4, 60.8, 2.65), (5.4, -10.5, 2.6, 2.0, 60.8, 2.7), (6.6, -3.4, 2.4, 3.6, 60.8, 1.8),
             (8.9, 7.2, 1.6, 3.4, 61.55, 1.7), (-16.9, 12.6, 3.0, 4.0, 61.55, 2.2), (-17, 19, 2.2, 1.5, 61.55, 1.8),
             (.4, -15.6, 3.2, 4.2, 58, 2.6), (-7.6, -18.4, 3.2, 1.9, 58, 2.8), (-6.8, -13.4, 4.6, 1.5, 58, 1.5),
             (-3.9, -14.4, 2.4, .7, 58, 1.5), (-5.2, -16.5, 1.7, 1.0, 58, 1.7)]
    for x, y, w, d, z, h in plant:
        m.box(x, y, z, w, d, h, PLANT, bottom=False)
        if m.detail and h > 1.6:
            m.box(x, y + d / 2 + .03, z + h * .25, w * .8, .06, h * .5, '6d7573')
    if m.detail:
        m.box(13.7, -6.1, 60.8, 8.1, .3, .9, COPING)
        m.box(-17.2, -9.6, 61.6, 2.6, 1.6, 1.1, PLANT)
        m.box(-12.2, -10.1, 61.6, 1.3, 1.3, 1.6, PLANT)
        m.beam((-14.6, 1.5, 61), (-14.6, -4.8, 61.3), .28, metal('a5aaa8'), 6)

    # Small paired sconces mark the granite piers. Original figures are omitted.
    for d in (-14.2, -10.05, 10.05, 14.2):
        x, y = north.xy(middle + d, .55)
        m.light(x, y, 3.2, 3.4, 'ffc27c', True)
        if m.detail:
            m.box(x, y - .08, 2.55, .24, .3, .55, brass('c79b45'))
            m.column(x, y, 3.1, .16, .32, lit('ffe0a6'), 8)
