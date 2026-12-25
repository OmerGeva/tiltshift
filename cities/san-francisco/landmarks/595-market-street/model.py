"""595 Market Street. Local measurements in metres. See source.json.

A six-sided ribbon-windowed tower on a square podium. The west and east corners
of the square are cut off above the podium, leaving two low roof terraces.
Local axes follow the Market Street grid. Roof plant follows true north.
"""
from math import cos, hypot, radians, sin
from zlib import crc32
from art import edges, glass, metal, window

ANGLE = 45.132
PLACE = {'name': '595 Market Street',
 'at': [-122.40079569, 37.78925041],
 'angle': ANGLE,
 'group': 'building',
 'order': 87,
 'view': [0, 0, 66, 17.75, 48, 78],
 'detail': 54,
 'replace': [[[21.73, -4.98], [20.89, 20.94], [-21.36, 21.38], [-21.71, -21.4], [21.2, -21.37]]]}

# Outer face of the pale bands, fitted to laser returns from the walls.
TOWER = [(-22.45, -21.8), (-.5, -21.8), (20.4, -1.), (20.4, 20.9), (-1.61, 20.9), (-22.45, .16)]
PODIUM = [(-22.7, -22.05), (21., -22.05), (21., 21.15), (-22.7, 21.15)]
FLOOR = 3.885       # spacing of the window ledges in the survey
SILL = 1.9          # ledge n is at SILL + n * FLOOR
FIRST, LAST = 4, 30
RIBBON = 2.0        # glazed part of each storey
TERRACE, PARAPET = 13.2, 14.05
DECK, CROWN, PLANT = 125., 126.7, 131.75

STONE = 'e3dccb'
SHADE = 'c4bdad'
GLASS = glass('486078')
FRAME = metal('2c3844')
ROOMS = [window('4c6075'), window('536772'), window('495d73'), window('50667c')]


def inset(ring, d):
    """Move every side of a convex counterclockwise ring inward."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        a, b = (y-v)/n, (u-x)/n
        lines.append((a, b, a*x+b*y+d))
    out = []
    for (a, b, c), (e, f, g) in zip(lines[-1:]+lines[:-1], lines):
        k = a*f-b*e
        out.append(((c*f-b*g)/k, (a*g-c*e)/k))
    return out


def ledge(m, outer, inner, z, tint):
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def north(e, n):
    """True east and north to the street grid."""
    a = radians(ANGLE)
    return e*cos(a)+n*sin(a), n*cos(a)-e*sin(a)


def plant(m, e, n, z, w, d, h, tint, top=None):
    m.box(*north(e, n), z, w, d, h, tint, -radians(ANGLE), top, bottom=False)


def build(m):
    core = inset(TOWER, .28)
    # Podium: a deep pale fascia over set-back shopfronts and piers.
    shops = inset(PODIUM, 1.5)
    m.sides(shops, -3, shops, 9.9, glass('374653'))
    m.sides(PODIUM, 9.8, PODIUM, PARAPET, STONE)
    m.cap(PODIUM, TERRACE, 'b9b1a2')
    lip = inset(PODIUM, .55)
    m.sides(lip[::-1], TERRACE, lip[::-1], PARAPET, SHADE)
    ledge(m, PODIUM, lip, PARAPET, STONE)
    for f, wall in enumerate(m.walls(inset(PODIUM, .55))):
        n = 6
        for i in range(n+1):
            if i < n:   # one shared pier at each corner
                wall.box(wall.length*i/n, -3, 1., 1., 12.9, STONE, top=False)
        inner = m.wall(*list(edges(shops))[f])
        for i in range(n):
            if crc32(b'shop%d/%d' % (f, i)) % 5 < 2:
                inner.panel(inner.length*(i+.5)/n, .6, 4.2, 3.1, window('3b4b59'), .08)
        if m.detail:
            inner.panel(inner.length/2, 4.6, inner.length, .45, FRAME, .12)

    # Continuous glass, then the projecting bands that turn it into ribbons.
    m.sides(core, TERRACE, core, CROWN-3, GLASS)
    for n in range(FIRST, LAST+1):
        z = SILL+n*FLOOR
        m.sides(TOWER, z-FLOOR+RIBBON, TOWER, z, STONE)
        ledge(m, TOWER, core, z, SHADE)
    louvres = SILL+LAST*FLOOR+RIBBON
    m.sides(TOWER, louvres, TOWER, CROWN, STONE)

    # The same rooms are lit in both levels of detail.
    for f, wall in enumerate(m.walls(core)):
        panes = round(wall.length/1.5)
        pitch = wall.length/panes
        for n in range(FIRST-1, LAST+1):
            z = SILL+n*FLOOR
            i = crc32(b'%d-%d' % (f, n)) % 3
            while i < panes:
                key = crc32(b'%d/%d/%d' % (f, n, i))
                run = min(2+key % 4, panes-i)
                if (key >> 8) % 100 < 21:
                    wall.panel((i+run/2)*pitch, max(z, PARAPET)+.06, run*pitch-.1,
                               z+RIBBON-max(z, PARAPET)-.08, ROOMS[(key >> 16) % 4], .05)
                i += run
        if m.detail:
            # Full-height mullions pass behind the bands.
            for i in range(1, panes):
                wall.panel(i*pitch, TERRACE, .1, louvres-TERRACE, FRAME, .11)
    if m.detail:
        for f, wall in enumerate(m.walls(TOWER)):
            if f == 4:  # the broad face above Market and Second has a louvred crown
                for i in range(7):
                    wall.panel(wall.length/2, louvres+.75+i*.7, wall.length-.7, .22, SHADE, .05)
            n = round(wall.length/7.3)
            for i in range(1, n):
                wall.panel(wall.length*i/n, louvres, .1, CROWN-louvres, SHADE, .08)

    # Broad parapet, sunken deck and the long plant room.
    rim = inset(TOWER, 1.8)
    ledge(m, TOWER, rim, CROWN, 'e9e4d7')
    m.sides(rim[::-1], DECK, rim[::-1], CROWN, SHADE)
    m.cap(rim, DECK, 'a79f91')
    plant(m, -.3, -1., DECK, 9.6, 30.4, PLANT-DECK, 'cbc4b5', 'aaa394')
    plant(m, -9.55, 10., DECK, 3.8, 8., 1.7, 'd9d4c8', glass('6b8794'))
    plant(m, -11.2, -.8, DECK, 4.6, 3.8, 4.3, metal('b9bdb9'))
    plant(m, 1.7, -21., DECK, 9.6, 3., 1.7, metal('a5aaa8'))
    if m.detail:
        plant(m, -7., -1.9, DECK, 3.9, .8, 1.5, metal('d0d1cb'))
        for e in (-.9, 5.2):
            plant(m, e, -21., DECK+1.7, 1.5, 2.6, 2.6, metal('c7cbc8'))
        # Triangular skylights at the north and south points.
        for s in (1, -1):
            for size, z, tint in ((3.1, .14, 'd9d4c8'), (2.5, .28, glass('8aa5b2'))):
                tip = 28.1-(3.1-size)*1.4 if s > 0 else 28.6-(3.1-size)*1.4
                ring = [north(-s*size, s*(tip-size)), north(s*size, s*(tip-size)), north(0, s*tip)]
                m.cap(ring, DECK+z, tint)

    # Planting on the terrace above the corner of Market and Second.
    m.prism([(-21.6, 5.), (-19.9, 6.7), (-19.9, 18.3), (-8.1, 18.3), (-6.4, 20.), (-21.6, 20.)],
            TERRACE, TERRACE+.6, SHADE, '6f8a55')
    for x, y, h in ((-20.7, 8.6, 2.6), (-20.8, 12.6, 3.3), (-20.7, 16.3, 2.7),
                    (-17.4, 19.2, 3.4), (-13.6, 19.2, 2.8), (-10., 19.2, 3.2)):
        m.tree(x, y, TERRACE+.6, h)
