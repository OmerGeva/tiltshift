"""Exploratorium, Piers 15 and 17. Local measurements in metres. See source.json.

+X runs out along the piers toward the bay, +Y toward Pier 17.
"""
from art import ashlar, edges, glass, metal, water, window

PLACE = {'name': 'Exploratorium',
 'at': [-122.397808, 37.80179295],
 'angle': 35.374,
 'group': 'attraction',
 'order': 17,
 'view': [-4, 0, 5, 17.0, 54, 22],
 'detail': 54,
 # The survey joins both piers, and its marker falls in the open court between them.
 'replace': [[(-126.6, -73), (126.6, -73), (126.6, 73), (-112.4, 73), (-112.4, -18), (-126.6, -17)]]}

STUCCO = ashlar('ddd8ca')
TRIM = 'eeeae0'
SHED = 'aaa594'
SHED17 = 'b7ae9b'
FRAME = metal('4a4d4c')
PORTAL = metal('30343a')
ROOF = 'c3c4c0'
PALE = 'd9dbd8'
RUST = 'b39b7c'
TAR = '74777b'
SOLAR = '334c72'
DECK = 'b9b5aa'
DARK = glass('4d5f69')
LIT = window('66777c')

# Open water between the piers. The city shoreline still shows the old infill.
BASIN = [(-112, 10), (-57.5, -6.5), (52, -6.5), (52, -3.8), (40, -3.8), (40, 5.7),
         (100, 14.2), (121.2, 14.2), (121.2, 23.2), (-112, 23.2)]


def pane(floor, bay, side=0):
    """A few occupied rooms, the same ones at both detail levels."""
    return LIT if (floor*5 + bay*7 + side*3 + bay*bay) % 11 < 2 else DARK


def slope(m, x0, x1, y0, z0, y1, z1, paint):
    m.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), paint)


def across(m, x0, x1, profile, paint, roof=None):
    """Extrude a (y, z) outline, south to north over the top, along X."""
    y0, y1 = profile[0][0], profile[-1][0]
    for x, flip in ((x0, True), (x1, False)):
        for (a, za), (b, zb) in zip(profile, profile[1:]):
            q = [(x, a, 0), (x, b, 0), (x, b, zb), (x, a, za)]
            m.quad(*(q[::-1] if flip else q), paint)
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, profile[0][1]), (x0, y0, profile[0][1]), paint)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, profile[-1][1]), (x1, y1, profile[-1][1]), paint)
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        slope(m, x0, x1, a, za, b, zb, roof or paint)


def monitor(m, x0, x1, y0, y1, base, eave, ridge, wall, roof, side):
    """Raised clerestory along the ridge of a shed."""
    mid = (y0+y1)/2
    for x, flip in ((x0, True), (x1, False)):
        q = [(x, y0, base), (x, y1, base), (x, y1, eave), (x, mid, ridge), (x, y0, eave)]
        for i in (1, 2, 3):
            t = (q[0], q[i], q[i+1])
            m.tri(*(t[::-1] if flip else t), wall)
    for a, b in (((x0, y0), (x1, y0)), ((x1, y1), (x0, y1))):
        w = m.wall(a, b)
        w.panel(w.length/2, base, w.length, eave-base, wall, 0)
        n = round(w.length/5.2)
        bay = w.length/n
        if m.detail:
            for i in range(n):
                w.panel((i+.5)*bay, base+.42, bay-.8, eave-base-.72, pane(2, i, side), .06)
        else:
            w.panel(w.length/2, base+.42, w.length-1, eave-base-.72, DARK, .08)
            for i in range(n):
                if pane(2, i, side) is LIT:
                    w.panel((i+.5)*bay, base+.42, bay-.8, eave-base-.72, LIT, .16)
    slope(m, x0, x1, y0-.25, eave, mid, ridge, roof)
    slope(m, x0, x1, mid, ridge, y1+.25, eave, roof)


def shed_bays(m, a, b, side, top=6.9, first=0):
    """Cargo doors below a high band of small steel sash."""
    w = m.wall(a, b)
    n = max(1, round(w.length/6.08))
    bay = w.length/n
    for i in range(n):
        s = (i+.5)*bay
        paint = pane(1, i+first, side)
        if m.detail or paint is LIT:
            w.panel(s, top-1.65, 3.4, 1.05, paint, .07)
        if not m.detail:
            continue
        if i % 2 == 0:
            w.panel(s, .1, 4.1, 4.1, pane(0, i+first, side) if i % 4 == 0 else FRAME, .07)
        w.box(i*bay, 0, .42, .3, top-.25, SHED, .08)


def bulkhead_wall(m, a, b, bays, side):
    """Two storeys of deep openings, taller on the ground floor."""
    w = m.wall(a, b)
    bay = w.length/bays
    for i in range(bays):
        s = (i+.5)*bay
        for floor, z, wide, high in ((0, 1.05, .62, 2.85), (1, 5.15, .44, 1.6)):
            paint = pane(floor, i, side)
            if m.detail or paint is LIT or floor == 0:
                w.panel(s, z, bay*wide, high, paint, .06)
            if m.detail:
                w.box(s, z-.2, bay*wide+.3, .22, .17, TRIM, .08)
                w.panel(s, z, .09, high, FRAME, .1)
                w.panel(s, z+high*.55, bay*wide, .08, FRAME, .11)
    w.box(w.length/2, 7.35, w.length+.3, .5, .65, TRIM, .02)
    if m.detail:
        w.box(w.length/2, 4.45, w.length, .2, .2, TRIM, .04)
        w.box(w.length/2, 0, w.length, .24, .55, TRIM, .05)


def solar(m, x0, x1, y0, z0, y1, z1):
    if not m.detail:
        slope(m, x0, x1, y0, z0+.2, y1, z1+.2, SOLAR)
        return
    n = max(1, round((y1-y0)/2.5))
    for i in range(n):
        a, b = (i+.04)/n, (i+.92)/n
        slope(m, x0, x1, y0+(y1-y0)*a, z0+(z1-z0)*a+.18,
              y0+(y1-y0)*b, z0+(z1-z0)*b+.18, SOLAR)


def pier15(m):
    # Main shed. The southwest corner follows the curve of the old rail spur.
    south = [(-97.5, -61), (-87, -64.2), (-70, -65.9), (-55, -66.3), (125, -66.3)]
    ring = south + [(125, -29), (98.4, -29), (98.4, -15.5), (-97.5, -15.5)]
    top = [7.2+(y+66.3)*.065 for _, y in south] + [7, 7, 7.3, 7.3]
    count = len(ring)
    for i in range(count):
        (x, y), (u, v), j = ring[i], ring[(i+1) % count], (i+1) % count
        m.quad((x, y, 0), (u, v, 0), (u, v, top[j]), (x, y, top[i]), SHED)
    m.tri((125, -66.3, 7.2), (125, -29, 7), (125, -54, 8), SHED)
    m.tri((125, -29, 7), (125, -41.8, 7.8), (125, -54, 8), SHED)
    for (x, y), (u, v), z, t in zip(south, south[1:], top, top[1:]):
        m.quad((x, y, z), (u, v, t), (u, -54, 8), (x, -54, 8), ROOF)
    slope(m, -97.5, 125, -41.8, 7.8, -29, 7, ROOF)
    slope(m, -97.5, 98.4, -29, 7, -15.5, 7.3, ROOF)
    shed_bays(m, (-55, -66.3), (125, -66.3), 0)
    shed_bays(m, (-87, -64.2), (-70, -65.9), 0, first=30)
    shed_bays(m, (125, -66.3), (125, -29), 1)
    shed_bays(m, (98.4, -15.5), (-97.5, -15.5), 2)
    m.box(-5.7, -13.2, 4.95, 183.4, 4.6, .28, SHED, top=PALE)
    if m.detail:
        for i in range(16):
            m.box(-96+i*12.05, -11.2, 0, .24, .24, 4.95, FRAME, top=False, bottom=False)

    # Link between the shed and the Embarcadero building.
    link = [(-115.3, -68.7), (-97.5, -68.7), (-97.5, -28), (-115.3, -20.6)]
    m.prism(link, 0, 8.1, SHED, ROOF)
    shed_bays(m, link[0], link[1], 3, 7.7)
    # Dark metal entrance portal facing the public plaza.
    w = m.wall(link[2], link[3])
    w.box(6.7, 0, 12.6, .9, 8.4, PORTAL, .3)
    w.panel(7.2, .1, 7.4, 5.5, DARK, .82)
    w.panel(5.1, .1, 2.2, 2.7, window('8d9689'), .9)
    if m.detail:
        for i in range(1, 4):
            w.panel(3.5+i*1.85, .1, .12, 5.5, FRAME, .96)
        w.panel(7.2, 2.85, 7.4, .14, FRAME, .98)

    # Historic Embarcadero bulkhead, two wings about an arched pavilion.
    head = [(-126.3, -74), (-115.3, -74), (-115.3, -18.7), (-126.3, -18.7)]
    m.prism(head, 0, 7.8, STUCCO, ROOF)
    bulkhead_wall(m, (-126.3, -55.4), (-126.3, -74), 5, 0)
    bulkhead_wall(m, (-126.3, -18.7), (-126.3, -37.1), 5, 1)
    bulkhead_wall(m, head[0], head[1], 3, 2)
    bulkhead_wall(m, head[2], head[3], 3, 3)
    front = [(-55.4, 10.7), (-52, 10.7), (-46.25, 12.9), (-40.5, 10.7), (-37.1, 10.7)]
    across(m, -127, -123.2, front, STUCCO)
    for (a, za), (b, zb) in zip(front, front[1:]):
        m.beam((-127.1, a, za-.1), (-127.1, b, zb-.1), .3, TRIM, 4)
    w = m.wall((-127, -37.1), (-127, -55.4))
    n = 16 if m.detail else 8
    w.arch(9.15, 0, 11.4, 10.3, TRIM, .1, n)
    w.arch(9.15, 0, 9.9, 9.5, 'bfb9ab', .18, n)
    w.arch(9.15, 0, 8.6, 8.8, DARK, .26, n)
    w.panel(9.15, .1, 4, 2.7, window('8f9a94'), .33)
    if m.detail:
        for x in (-2.15, 0, 2.15):
            w.panel(9.15+x, .1, .13, 8.65 if x == 0 else 8, FRAME, .4)
        for z in (2.9, 5.4):
            w.panel(9.15, z, 8.5, .22 if z < 3 else .12, FRAME, .42)
        for s in (1.7, 16.6):
            w.box(s, 0, 2.3, .7, 2.3, TRIM, .15)
            w.box(s, 2.3, 1.7, .4, 7.9, STUCCO, .1)

    # A single clerestory runs the full length of the complex.
    monitor(m, -123.2, 125, -54, -41.8, 7.75, 9.4, 10, SHED, ROOF, 4)

    # The photovoltaic roof, broken at the expansion joints.
    cuts = [-96, -78.2, -41.3, -4.6, 31.8, 68.5, 124]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        a, b = a+.7, b-.7
        solar(m, a, min(b, 96.8), -27.8, 7.05, -17.4, 7.27)
        solar(m, a, b, -40.3, 7.72, -30.6, 7.1)
        solar(m, max(a, -76), b, -64.3, 7.33, -55.4, 7.91)
        solar(m, a+4.2, b-4.2, -53, 9.5, -48.8, 9.91)
        solar(m, a+4.2, b-4.2, -47, 9.93, -42.8, 9.5)
        # Air handling between the panel fields.
        m.box(a-.7, -47.9, 9.75, 4.2, 6, .75, 'a8adad')
    for y0, y1 in ((-34.5, -20.6), (-72.2, -58)):
        solar(m, -124.6, -116.6, y0, 7.8, y1, 7.8)
    solar(m, -113.6, -99.2, -39.8, 8.1, -30.2, 8.1)
    solar(m, -113.6, -99.2, -66.8, 8.1, -56, 8.1)


def observatory(m):
    """The detached glass Bay Observatory and its link back to the shed."""
    ring = [(97.3, -11), (122.4, -11), (122.4, 9.2), (97.3, 9.2)]
    m.prism(ring, 0, 8.7, glass('5d8390'), cap=False)
    m.box(109.85, -.9, 8.7, 26.3, 21.4, .55, 'dcdfdd')
    m.box(109.85, -.9, 4.2, 25.7, 20.8, .4, PALE)
    for side, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        n = round(w.length/2.5)
        for i in range(n):
            s = (i+.5)*w.length/n
            for floor, z in ((0, .25), (1, 4.75)):
                if pane(floor, i, side) is LIT:
                    w.panel(s, z, w.length/n-.25, 3.7, window('88a6aa'), .06)
            if m.detail:
                w.box(i*w.length/n, 0, .13, .2, 8.7, FRAME, .08)
    solar(m, 99, 121, -9.9, 9.25, -2, 9.25)
    m.box(109.5, 4.2, 9.25, 11.5, 5, 1, 'a5abab')
    m.prism([(98.6, -29), (121, -29), (121, -11), (98.6, -11)], 0, 4.3, SHED, DECK)
    m.box(104.6, -20, 4.3, 3.9, 18, 4.7, glass('5d8390'), top=PALE, bottom=False)
    if m.detail:
        for a, b in (((121, -29), (121, -11)), ((106.6, -11.1), (121, -11.1))):
            m.wire((*a, 5.35), (*b, 5.35), .05, FRAME)


def pier17(m):
    # Tall gabled shed on the north apron. Its roofing changes at mid-pier.
    gable = [(41, 6.2), (53, 10), (56.4, 11.1), (59.8, 10), (71.6, 6.5)]
    across(m, -112, 125.8, gable, SHED17, PALE)
    slope(m, -112, -6, 41, 6.24, 53, 10.04, TAR)
    slope(m, -6, 125.8, 59.8, 10.04, 71.6, 6.54, RUST)
    monitor(m, -106.5, 125, 53, 59.8, 9.95, 12.4, 13.35, SHED17, ROOF, 5)
    # Lower shed facing the water court.
    across(m, -112, 120.3, [(27.8, 7), (41, 6.2)], SHED17, PALE)
    slope(m, -112, -6, 27.8, 7.04, 41, 6.24, 'a8a49b')
    m.box(-7, 25.5, 4.95, 210, 4.6, .28, SHED17, top=PALE)
    shed_bays(m, (125.8, 71.6), (-112, 71.6), 6, 6.2)
    w = m.wall((120.3, 27.8), (-112, 27.8))
    for i in range(38):
        s = (i+.5)*w.length/38
        paint = pane(0, i, 7)
        if m.detail or paint is LIT:
            w.panel(s, .3, 3.9, 3.8, paint if i % 2 == 0 or paint is LIT else FRAME, .07)
            w.panel(s, 5.5, 3.4, .95, pane(1, i, 7), .07)
    for x, side in ((-112, 8), (125.8, 9)):
        a, b = ((x, 71.6), (x, 41)) if x < 0 else ((x, 41), (x, 71.6))
        w = m.wall(a, b)
        mid = 15.2 if x < 0 else 15.4
        w.panel(mid, .1, 5.2, 5.4, FRAME, .08)
        for i, s in enumerate((-10, -5.6, 5.6, 10)):
            if m.detail or pane(1, i, side) is LIT:
                w.panel(mid+s, 3.6, 2.7, 1.5, pane(1, i, side), .08)
    w = m.wall((-112, 41), (-112, 27.8))
    w.panel(6.6, .1, 5, 4.6, FRAME, .08)


def court(m):
    """Restored water, its deck edge and the two pedestrian crossings."""
    # The mapped ground tilts slightly here, so the whole court follows it.
    with m.drape():
        m.cap(BASIN, .16, water('2f86b4'))
        for a, b in edges(BASIN):
            w = m.wall(a, b)
            w.box(w.length/2, 0, w.length+.7, .7, .55, DECK, .1)
        for a, b, wide in (((-40.5, -6.9), (-12, 23.6), 4.2), ((103.8, 13.8), (94.8, 23.6), 2.6)):
            w = m.wall(a, b)
            w.box(w.length/2, .5, w.length, wide, .4, '8b7768')
            if m.detail:
                for side in (-1, 1):
                    w.box(w.length/2, .9, w.length, .1, .9, FRAME, side*wide/2)
        if m.detail:
            # Stumps of the cleared deck still stand in rows along Pier 17.
            for i in range(34):
                x = -107+i*4.7
                if not -21 < x < -7:
                    m.column(x, 20.4, .1, .24, .75, '6f6558', 5)
            for i in range(13):
                m.column(-10+i*3.9, -2.9, .1, .24, .7, '6f6558', 5)


def build(m):
    pier15(m)
    observatory(m)
    pier17(m)
    court(m)
