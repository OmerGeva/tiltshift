"""Moscone South after the 2015-2018 expansion. Local metres, +Y faces Howard
Street and +X faces Third Street. See source.json.

Heights are written as surveyed NAVD88 elevations. up() moves them to the
map ground at the anchor, so each street keeps its own level.
"""
from math import sqrt
from art import curtain, glass, rectangle

PLACE = {'name': 'Moscone South',
 'at': [-122.40049407, 37.78368276],
 'angle': 44.891,
 'group': 'attraction',
 'order': 46,
 'view': [0, 14, 8, 17.4, 54, 166],
 'detail': 54,
 'replace': [[[71.24, 72.06], [59.41, 72.13], [59.38, 70.05], [56.58, 70.04], [54.28, 71.71],
              [48.54, 73.56], [42.51, 73.55], [36.77, 71.68], [34.45, 69.98], [25.06, 70.29],
              [25.02, 65.96], [14.78, 65.98], [14.78, 76.04], [-79.82, 76.04], [-79.82, 41.7],
              [-73.47, 41.7], [-73.69, 36.56], [12.16, 36.41], [11.88, 41.69], [14.79, 41.69],
              [14.79, 42.72], [24.65, 42.7], [24.27, 25.13], [4.18, 25.16], [4.02, -75.54],
              [67.96, -75.5], [67.42, -37.23], [70.44, -37.3], [70.41, -39.58], [75.26, -33.96],
              [78.6, -27.02], [79.82, -19.77], [78.49, -10.15], [75.13, -2.95], [70.32, 2.65],
              [70.3, -0.05], [67.38, -0.02], [67.75, 38.81], [65.96, 38.67], [65.97, 43.86],
              [67.86, 43.9], [67.9, 60.71], [71.17, 60.73]]]}
GROUND = 12.44
FOOT = 7.2  # below the lowest sidewalk, on Folsom Street

# Plain paint on every roof. metal() is self-lit at night.
ROOF, DECK, PALE = 'd5d5d0', 'c3bfb5', 'cbc6ba'
UNIT, YARD = 'a9adae', 'bfc1bf'
WHITE = 'e6e6e1'
SCREEN, FOLD = 'c9cbc9', 'b9bdbc'
STONE, PIER = 'bdb6a8', 'd2ccbf'
GLASS = curtain('86a5b0')
LOBBY = curtain('58727c')
DARK = glass('41525b')
SOLAR, SEAM = '34465d', '8593a1'
MULLION = 'dfe3e2'


def up(z):
    return z-GROUND


def block(m, x0, y0, x1, y1, low, high, wall, roof=None):
    """An axis-aligned volume between two surveyed elevations. No hidden base."""
    m.box((x0+x1)/2, (y0+y1)/2, up(low), x1-x0, y1-y0, high-low, wall,
          top=roof or wall, bottom=False)


def slab(m, x0, y0, x1, y1, low, high, tint):
    m.box((x0+x1)/2, (y0+y1)/2, up(low), x1-x0, y1-y0, high-low, tint)


def fins(m, a, b, low, high, pitch, width=.22, tint=MULLION, out=.14):
    w = m.wall(a, b)
    n = max(1, round(w.length/pitch))
    for i in range(n+1):
        s = min(max(w.length*i/n, width/2), w.length-width/2)
        w.panel(s, up(low), width, high-low, tint, out)


def folded(m, a, b, low, high, pitch=3.3, rise=2.1):
    """Perforated aluminium, drawn as staggered triangular folds."""
    w = m.wall(a, b)
    n, rows = round(w.length/pitch), max(1, round((high-low)/rise))
    dx, dz = w.length/n, (high-low)/rows
    for j in range(rows):
        z = up(low)+j*dz
        for i in range(n):
            a, b, c = ((0, 0), (1, 0), (.5, 1)) if (i+j) % 2 else ((0, 1), (.5, 0), (1, 1))
            m.tri(*[w.pt((i+u)*dx, z+v*dz, .12) for u, v in (a, b, c)], FOLD)


def howard(m):
    # Three storeys. West roof, open terrace on the garden side, tall east yard.
    block(m, -72.5, 53.8, 10, 84.5, FOOT, 39.0, GLASS, ROOF)
    block(m, -43.4, 34, 10, 53.8, FOOT, 30.9, SCREEN, DECK)
    block(m, -71.2, 39.5, -43.4, 53.8, FOOT, 30.9, SCREEN, DECK)
    block(m, -73.2, 34.5, -43.4, 39.5, FOOT, 19.6, SCREEN, DECK)
    block(m, 10, 34.5, 88, 84.5, FOOT, 38.7, SCREEN, YARD)
    # Terrace parapets.
    slab(m, -43.4, 34, 10, 34.45, 30.9, 31.9, SCREEN)
    slab(m, -71.2, 39.5, -43.4, 39.95, 30.9, 31.9, SCREEN)
    slab(m, -73.2, 34.5, -43.4, 34.9, 19.6, 20.7, SCREEN)

    # Second floor reaches over the sidewalk. Its roof is the third-floor terrace.
    block(m, -72.5, 84.5, 68.5, 91.5, 18.3, 30.1, GLASS, DECK)
    slab(m, -73.2, 84.5, 90.2, 92, 17.1, 18.35, WHITE)
    slab(m, -72.5, 91.2, 68.5, 91.5, 30.1, 31.2, WHITE)
    slab(m, 68.5, 91.65, 90.2, 92, 18.35, 20.8, SCREEN)
    slab(m, 89.85, 67, 90.2, 91.65, 18.35, 20.8, SCREEN)
    slab(m, 88, 34.5, 90.2, 84.5, 17.1, 18.35, WHITE)

    # The long roof edge wraps Howard and Third Streets.
    slab(m, -74.5, 84.5, 90.5, 90.6, 36.5, 37.6, WHITE)
    slab(m, 88, 34.5, 90.5, 84.5, 36.5, 37.6, WHITE)
    slab(m, -74.5, 53.6, -72.5, 84.5, 36.5, 37.6, WHITE)
    slab(m, -72.5, 53.3, 10, 53.8, 36.7, 37.8, WHITE)

    # Glazed east corner and the lobby below the second floor.
    corner = m.wall((88, 67), (88, 84.5))
    corner.panel(8.75, up(18.35), 17.5, 18.15, GLASS, .12)
    m.wall((88, 84.5), (68.5, 84.5)).panel(9.75, up(18.35), 19.5, 18.15, GLASS, .12)
    m.wall((68.5, 84.5), (10, 84.5)).panel(29.25, up(30.1), 58.5, 6.4, GLASS, .1)
    m.wall((88, 84.5), (-72.5, 84.5)).panel(80.25, up(FOOT), 160.5, 17.1-FOOT, LOBBY, .12)
    corner.panel(8.75, up(FOOT), 17.5, 17.1-FOOT, LOBBY, .12)
    m.wall((88, 34.5), (88, 67)).panel(16.25, up(FOOT), 32.5, 17.1-FOOT, DARK, .12)
    # Garden-side doors. The passage and garden are higher than Howard Street.
    m.wall((-73.2, 34.5), (-43.4, 34.5)).panel(14.9, up(FOOT), 28.4, 16.2-FOOT, DARK, .12)
    m.wall((-43.4, 34), (10, 34)).panel(26.7, up(FOOT), 52, 17.1-FOOT, DARK, .12)
    m.wall((10, 34.5), (88, 34.5)).panel(39, up(FOOT), 76.5, 17.1-FOOT, DARK, .12)

    # V columns on Howard, straight ones below the corner terrace.
    for x in (-60, -32, 22, 50):
        for dx in (-4.2, 4.2):
            m.beam((x, 90, up(8.6)), (x+dx, 90, up(17.2)), .5, WHITE, 4)
    for x in (70, 79, 88):
        m.beam((x, 90, up(8.6)), (x, 90, up(17.2)), .42, WHITE, 4)

    if m.detail:
        fins(m, (68.5, 91.5), (-72.5, 91.5), 18.35, 30.1, 3)
        fins(m, (68.5, 84.5), (-72.5, 84.5), 30.1, 36.5, 3)
        fins(m, (88, 84.5), (68.5, 84.5), 18.35, 36.5, 3.25, out=.24)
        fins(m, (88, 67), (88, 84.5), 18.35, 36.5, 3, out=.24)
        fins(m, (88, 84.5), (-72.5, 84.5), 9, 17.1, 6, out=.24)
        fins(m, (-72.5, 84.5), (-72.5, 53.8), 18.3, 36.5, 3)
        for z in (22.2, 26.1):
            m.wall((68.5, 91.5), (-72.5, 91.5)).panel(70.5, up(z), 141, .2, MULLION, .2)
        folded(m, (88, 34.5), (88, 67), 18.35, 36.5)
        folded(m, (-43.4, 34), (10, 34), 17.1, 31.9)
        folded(m, (-71.2, 39.5), (-43.4, 39.5), 20.7, 31.9)
        folded(m, (-73.2, 34.5), (-43.4, 34.5), 16.2, 20.7)
        fins(m, (10, 34.5), (88, 34.5), 17.1, 42.9, 6.5, .16, FOLD)
        fins(m, (-72.5, 53.8), (10, 53.8), 30.9, 36.7, 4)
        # Folded soffit below the roof edge, seen from the street.
        for i in range(55):
            x = -74+i*3
            m.tri((x, 84.7, up(36.4)), (x+3, 84.7, up(36.4)), (x+1.5, 90.4, up(36.4)), FOLD)
        for i in range(5):
            m.tree(-69+i*5.6, 37.1, up(19.6), 3.4)


def howard_roof(m):
    # Tall screen around the mechanical yard. It is the highest line on the site.
    for x0, y0, x1, y1 in ((10, 34.5, 78, 35.1), (10, 35.1, 10.6, 84.5),
                           (10.6, 83.9, 68, 84.5), (67.4, 62.5, 68, 83.9)):
        slab(m, x0, y0, x1, y1, 38.7, 42.9, YARD)
    block(m, 52, 35.1, 78, 53.5, 38.7, 42.8, YARD, ROOF)
    block(m, 64.5, 53.5, 78, 62.5, 38.7, 42.8, YARD, ROOF)
    # Air handlers in lines, from the lidar roof returns.
    for x0, y0, x1, y1, z in (
            (12.5, 37.5, 17, 50, 42), (20, 37.5, 24, 47.5, 41.8), (31.5, 37.5, 35.8, 49, 42.1),
            (45.3, 37.5, 49.8, 49, 41.8), (15, 57, 30, 63, 41.8), (16, 65, 28, 70, 40.4),
            (14.5, 73, 30, 80, 41.6), (33, 56, 44.5, 62, 41.4), (41, 62, 44.5, 74.5, 41),
            (50, 56, 62, 62, 41.3), (49, 65, 52.5, 81, 41.4), (56, 66, 64, 80, 42.1),
            (78.6, 46, 82.6, 70, 41.6)):
        block(m, x0, y0, x1, y1, 38.7, z, UNIT, 'b9bcbc')
        if m.detail:
            # Dark fan strip on each unit.
            x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
            m.quad(*[(*q, up(z)+.1) for q in rectangle(x, y, w*.62, d*.8)], '7b8285')
    # Photovoltaics. One large field, then four broken strips to the west.
    solar(m, -42.5, 56, 8.8, 81.2, 39, 40.3, 9, 3)
    for x0, x1 in ((-69, -63), (-61, -55), (-53, -51), (-49, -44.7)):
        solar(m, x0, 56, x1, 71.4, 39, 39.5, 1, 3)
        solar(m, x0, 74, x1, 81.2, 39, 39.5, 1, 1)


def solar(m, x0, y0, x1, y1, low, high, across, along):
    block(m, x0, y0, x1, y1, low, high, SOLAR)
    if m.detail:
        z = up(high)+.09
        for i in range(1, across):
            x = x0+(x1-x0)*i/across
            m.quad(*[(*q, z) for q in rectangle(x, (y0+y1)/2, .22, y1-y0)], SEAM)
        for j in range(1, along):
            y = y0+(y1-y0)*j/along
            m.quad(*[(*q, z) for q in rectangle((x0+x1)/2, y, x1-x0, .22)], SEAM)


def ballroom(m):
    # The older, lower half steps up from its walkways to a broad flat roof.
    block(m, 3.5, -76, 67.3, 26.5, FOOT, 18.5, STONE, DECK)
    block(m, 4.6, -72.8, 66.2, -70.5, 18.5, 21.3, STONE, DECK)
    m.prism([(3.5, -70.5), (67.3, -70.5), (67.3, 26.5), (29, 26.5), (29, 15.5), (3.5, 15.5)],
            up(18.5), up(24), STONE, PALE)
    m.prism([(10.6, -63.5), (59.8, -63.5), (59.8, 26.5), (29, 26.5), (29, 15.5), (10.6, 15.5)],
            up(24), up(28), PIER, PALE)
    # Rounded bay on Folsom Street.
    bay = [(35-6.8*c, -70.5-4.6*s) for c, s in
           ((1, 0), (.924, .383), (.707, .707), (.383, .924), (0, 1),
            (-.383, .924), (-.707, .707), (-.924, .383), (-1, 0))]
    m.prism(bay, up(18.5), up(24), STONE, PALE)

    # Curved lobby facing Third Street, clear of the higher roof.
    arc = [(50.9+sqrt(29*29-h*h), -18.7+h) for h in range(-20, 21, 5)]
    m.prism([(67.3, -38.7)]+arc+[(67.3, 1.3)], up(FOOT), up(18), LOBBY, False)
    m.prism([(67.3, -38.7)]+arc+[(67.3, 1.3)], up(18), up(18.6), PIER, DECK)

    # Cross frames project beyond the upper roof on both long sides.
    for y in (-42, 5, 23):
        slab(m, 59.8, y-.45, 66.8, y+.45, 26.4, 27.5, PIER)
        slab(m, 65.9, y-.45, 66.8, y+.45, 24, 26.4, PIER)
        if y < 20:
            slab(m, 4, y-.45, 10.6, y+.45, 26.4, 27.5, PIER)
            slab(m, 4, y-.45, 4.9, y+.45, 24, 26.4, PIER)
    # Open frame above the northwest terrace.
    slab(m, 3.8, 24.6, 29, 26.3, 26.2, 27.4, PIER)
    slab(m, 3.8, 24.6, 5, 26.3, 18.5, 26.2, PIER)
    for x in (4.4, 11.5, 16.7, 21.2, 25.7):
        slab(m, x-.4, 15.5, x+.4, 24.6, 26.4, 27.4, PIER)

    # Four solar quarters separated by service aisles.
    for x0, x1 in ((14.5, 34), (36.2, 55.8)):
        for y0, y1 in ((-60.5, -31.5), (-29.3, -.5)):
            solar(m, x0, y0, x1, y1, 28, 28.35, 3, 4)
    # Screened plant and the small stair house.
    for x0, y0, x1, y1 in ((35.5, 4.4, 54.5, 4.9), (35.5, 22.7, 54.5, 23.2),
                           (35.5, 4.9, 36, 22.7), (54, 4.9, 54.5, 22.7)):
        slab(m, x0, y0, x1, y1, 28, 31.1, YARD)
    block(m, 38.5, 7.5, 43.5, 20, 28, 31.5, UNIT)
    block(m, 48, 8.5, 52, 20.5, 28, 31.2, UNIT)
    block(m, 17.5, 3.8, 22.5, 10, 28, 30.1, YARD, ROOF)

    # Broad window bays between stone piers. The same bays stay in the overview.
    runs = (((3.5, 26.5), (3.5, -76), 13), ((3.5, -76), (67.3, -76), 8),
            ((67.3, -76), (67.3, -38.7), 5), ((67.3, 1.3), (67.3, 26.5), 3),
            ((67.3, 26.5), (3.5, 26.5), 8))
    for a, b, n in runs:
        w = m.wall(a, b)
        bay = w.length/n
        for i in range(n):
            w.panel(bay*(i+.5), up(9.2), bay-1.5, 7, LOBBY, .12)
        if m.detail:
            w.panel(w.length/2, up(17.6), w.length, .7, PIER, .2)


def links(m):
    # Second-floor links over the public passage.
    for x0, x1 in ((29.6, 40.6), (61.4, 65.2)):
        slab(m, x0, 26.5, x1, 34.5, 14.3, 18.5, GLASS)
        block(m, x0-.2, 26.5, x1+.2, 34.5, 18.5, 18.9, WHITE)
    # Enclosed East Bridge over Howard Street, with its north support.
    x0, x1 = -10.6, -2.2
    slab(m, x0, 91.5, x1, 129, 19.4, 20.3, WHITE)
    block(m, x0+.15, 91.5, x1-.15, 128.8, 20.3, 24.6, GLASS)
    slab(m, x0, 91.5, x1, 129, 24.6, 25.2, WHITE)
    for x in (x0+.6, x1-.6):
        for y in (122.6, 128):
            m.beam((x, 125.3, up(8.6)), (x, y, up(19.5)), .4, WHITE, 4)
    if m.detail:
        fins(m, (x1-.15, 91.5), (x1-.15, 128.8), 20.3, 24.6, 3)
        fins(m, (x0+.15, 128.8), (x0+.15, 91.5), 20.3, 24.6, 3)


def build(m):
    howard(m)
    howard_roof(m)
    ballroom(m)
    links(m)
