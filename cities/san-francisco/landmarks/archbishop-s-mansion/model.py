"""Archbishop’s Mansion, 1000 Fulton Street. Local measurements in metres. See source.json.

+Y is the rear, away from Fulton Street and Alamo Square. +X faces Steiner Street.
"""
from math import cos, pi, sin

import numpy as np
import mapbox_earcut as earcut

from art import alabaster, edges, glass, leaf, metal, rectangle, shingle, window

PLACE = {'name': 'Archbishop’s Mansion',
 'at': [-122.43359026, 37.77767342],
 'angle': 9.254,
 'group': 'attraction',
 'order': 42,
 'view': [1, -1, 6, 19.75, 52, -38],
 'detail': 54,
 'replace': [[[14.4, 9.5], [1.62, 9.5], [1.62, 6.69], [-3.49, 6.69], [-3.49, 10.27], [-16.6, 10.27],
              [-16.6, -6.56], [-9.05, -6.56], [-9.05, -10.27], [6.72, -10.27], [6.72, -6.66],
              [14.4, -6.66], [14.4, -5.43], [15.14, -5.18], [16.27, -4.3], [16.6, -3.04],
              [16.33, -1.77], [15.66, -1.03], [14.94, -0.59], [14.4, -0.54]]]}

# Wall line, counterclockwise from the southwest corner.
WALLS = [(-15, -6.85), (-7.3, -6.85), (-7.3, -10.45), (7.25, -10.45), (7.25, -6.85), (14.9, -6.85),
         (14.9, 8.2), (2.3, 8.2), (2.3, 6), (-2.9, 6), (-2.9, 9.1), (-15, 9.1)]
# Rounded one-storey bay on Steiner Street, south to north. Three wide facets hold windows.
BAY = [(14.9+2*sin(pi*a/180), -3.4-2.05*cos(pi*a/180)) for a in (0, 13, 57, 68, 112, 123, 167, 180)]
EAVE, CURB, RIDGE, SILL = 10.55, 13.55, 14.6, 1.6
# Bay centres along each wall: ground floor, main floor, dormers. Dormers are surveyed.
BAYS = {0: ((1.6, 6.1), (1.6, 6.1), (2.15, 6.55)),
        1: ((1.8,), (1.8,), ()),
        2: ((1.6, 4.45, 10.1, 12.95), (1.6, 4.45, 7.275, 10.1, 12.95), (2.15, 4.65, 7.3, 9.9, 12.4)),
        3: ((1.8,), (1.8,), ()),
        4: ((1.35, 5.8), (1.35, 5.8), (1.2, 5.6)),
        5: ((7.6, 10.5, 13.4), (1.7, 4.6, 7.6, 10.5, 13.4), (3.2, 7.6, 11.95)),
        6: ((2, 4.7, 9.6), (2, 4.7, 9.6), (9.35,)),
        8: ((), (2.6,), (.9, 3.95)),
        9: ((), (), (1.6,)),
        10: ((2, 4.7, 9.7), (2, 4.7, 9.7), ()),
        11: ((1.8, 4.9, 7.9, 10.9, 14), (1.8, 4.9, 7.9, 10.9, 14), (3.7, 7.35, 10.85))}
LIT = {(0, 1, 1), (2, 0, 0), (2, 1, 3), (2, 2, 1), (3, 1, 0), (4, 0, 1), (4, 2, 0), (5, 0, 1), (5, 1, 3),
       (5, 2, 0), (6, 1, 1), (10, 0, 2), (11, 1, 1), (11, 0, 3), (11, 2, 2)}

# Plain paints. The masonry material would add its own windows.
STUCCO, BASE = 'c5c3b6', 'aeaca0'
TRIM, SLATE = 'efece2', shingle('8d867f')
DECK, TEAL = 'd9dcda', '4b9c9d'
DARK, WOOD = glass('58656d'), '9a5c35'
OCHRE, IRON = 'b98f5c', metal('8d9294')
CLIPPED = leaf('3f6a40')


def offset(ring, d):
    """Move an axis-aligned counterclockwise outline outwards by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        nx = ny = 0
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            nx += (e > b) - (e < b)
            ny += (c < a) - (c > a)
        out.append((x+d*nx, y+d*ny))
    return out


def band(m, ring, inner, outer, z, top, paint):
    """A low upstand with an open middle."""
    a, b = offset(ring, outer), offset(ring, inner)
    m.sides(a, z, a, top, paint)
    m.sides(b[::-1], z, b[::-1], top, paint)
    for (p, q), (r, s) in zip(edges(a), edges(b)):
        m.quad((*p, top), (*q, top), (*s, top), (*r, top), paint)


def surface(m, points, height, paint):
    """A sloped roof plane over an arbitrary counterclockwise outline."""
    xy = np.array(points, dtype=np.float64)
    for cell in earcut.triangulate_float64(xy, np.array([len(points)], dtype=np.uint32)).reshape(-1, 3):
        m.tri(*[(*points[i], height(*points[i])) for i in cell], paint)


def extrude(m, wall, profile, front, back, paint):
    """Push an (along, height) outline, counterclockwise from outside, back from the facade."""
    for (s, z), (t, h) in edges(profile):
        m.quad(wall.pt(s, z, front), wall.pt(s, z, back), wall.pt(t, h, back), wall.pt(t, h, front), paint)
    for i in range(1, len(profile)-1):
        m.tri(*[wall.pt(*profile[j], front) for j in (0, i, i+1)], paint)


def dormer(m, wall, s, pane):
    n = 6 if m.detail else 3
    def arc(half, spring, rise):
        return [(s+half*cos(pi*i/n), spring+rise*sin(pi*i/n)) for i in range(n+1)]
    extrude(m, wall, [(s-.72, EAVE), (s+.72, EAVE)] + arc(.72, 12.65, .4), .0, -1, TRIM)
    extrude(m, wall, arc(1, 12.68, .55), .26, -1, TRIM)
    m.quad(*[wall.pt(s+u, z, .08) for u, z in ((-.46, 11.05), (.46, 11.05), (.46, 12.5), (-.46, 12.5))], pane)
    if m.detail:
        wall.box(s, 11.72, .92, .06, .07, TRIM, .11)
        for side in (-.61, .61):
            wall.box(s+side, 11, .16, .16, 1.6, TRIM, .08)


def chimney(m, x, y, w, d, base, top):
    """Panelled stack. w and d include the projecting cap."""
    m.box(x, y, base, w-.3, d-.3, top-base-.4, STUCCO, top=False, bottom=False)
    m.box(x, y, top-.4, w, d, .4, TRIM)
    if m.detail:
        m.box(x, y, top-.62, w-.14, d-.14, .22, TRIM, top=False)
        m.box(x, y, top, w*.5, d*.45, .16, metal('4d4f50'), bottom=False)
        for k, wall in enumerate(m.walls(rectangle(x, y, w-.3, d-.3))):
            height = top-1-max(base, CURB if k in (1, 3) else base+.4)
            if height > .5:
                wall.panel(wall.length/2, top-.85-height, wall.length*.6, height, TRIM, .03)


def roof(m):
    inner = offset(WALLS, -.75)
    m.sides(offset(WALLS, .02), EAVE, inner, CURB, SLATE)
    band(m, WALLS, -.98, -.6, CURB-.2, CURB+.14, TRIM)
    w, s, e, n = -14.25, -6.1, 14.15, 8.35
    pw, pe, ps = -6.55, 6.5, -9.7
    a, b, c = (-9, .3), (9, .3), (0, .3)
    back = lambda x, y: RIDGE-(y-.3)*(RIDGE-CURB)/(n-.3)
    front = lambda x, y: RIDGE if y > 0 else CURB
    surface(m, [a, b, (e, 7.45), (3.05, 7.45), (3.05, 5.25), (-3.65, 5.25), (-3.65, n), (w, n)], back, DECK)
    surface(m, [(w, s), (pw, s), c, a], front, DECK)
    surface(m, [(pe, s), (e, s), b, c], front, DECK)
    surface(m, [(pw, ps), (pe, ps), c], front, DECK)
    surface(m, [(pw, s), (pw, ps), c], front, DECK)
    surface(m, [(pe, ps), (pe, s), c], front, DECK)
    m.tri((w, n, CURB), (w, s, CURB), (*a, RIDGE), DECK)
    m.tri((e, s, CURB), (e, 7.45, back(e, 7.45)), (*b, RIDGE), DECK)
    # Short upstands where the rear plane stops at the light well and east wing.
    for p, q in (((e, 7.45), (3.05, 7.45)), ((3.05, 7.45), (3.05, 5.25)), ((3.05, 5.25), (-3.65, 5.25)),
                 ((-3.65, 5.25), (-3.65, n))):
        m.quad((*p, CURB-.1), (*q, CURB-.1), (*q, back(*q)), (*p, back(*p)), TRIM)

    # The stair-hall skylight sits just behind the ridge.
    m.box(.5, 2.4, 14, 3.9, 2.5, .95, TRIM, top=False, bottom=False)
    m.prism(rectangle(.5, 2.4, 3.9, 2.5), 14.95, 15.4, glass('a9b9bb'), roof=rectangle(.5, 2.4, 2, .3))
    for x, y, width, depth, base, top in ((-14.4, -4.3, 1.6, 1.7, EAVE, 15.2), (6.8, -7.15, 1.6, 1.8, EAVE, 15.1),
                                         (10.75, -6.35, 2.1, 1.65, EAVE, 15.1)):
        chimney(m, x, y, width, depth, base, top)
    # The two rear stacks rise in steps.
    for x, y, top in ((-9.5, 7.4, 16.5), (8, 7.55, 17.05)):
        m.box(x, y, EAVE, 2.1, 1.75, 15.25-EAVE, TRIM, bottom=False)
        chimney(m, x, y, 1.15, 1.15, 15.25, top)
    m.column(-2.7, -3.4, 14, .2, 2.4, IRON, 6)
    # Low boxes on the deck.
    for x, y, width, depth, top in ((-9.2, 5, 1.6, 1.6, 15.35), (-8.1, 2, 1.5, 2, 15.15),
                                    (12.1, 3.8, 1.7, 1.2, 14.95), (13.4, -1.2, .8, 1.4, 14.9)):
        m.box(x, y, 13.4, width, depth, top-13.4, DECK, bottom=False)
    if m.detail:
        m.column(-2.7, -3.4, 16.4, .34, .16, IRON, 6)
        m.column(-13.3, -4.55, 13.4, .16, 2.1, IRON, 6)
        for x, y, width, depth, top in ((-6.2, 3.1, 1.2, 1.1, 14.95), (-6.3, 1.3, 1.4, .9, 14.95),
                                        (11, 4.75, .8, .7, 15.05), (6.2, 2.9, 1.1, .9, 14.7)):
            m.box(x, y, 13.4, width, depth, top-13.4, DECK, bottom=False)


def cornice(m):
    band(m, WALLS, -.05, .16, 9.35, 9.62, OCHRE)
    outer = offset(WALLS, .8)
    m.prism(outer, 10.05, EAVE, TRIM, bottom=True)
    band(m, WALLS, .5, .74, EAVE, 10.88, TEAL)
    band(m, WALLS, .44, .8, 10.88, 10.98, TRIM)
    if not m.detail:
        return
    for wall in m.walls(offset(WALLS, .0)):
        count = max(2, round(wall.length/.62))
        for i in range(count):
            wall.box(wall.length*(i+.5)/count, 9.78, .24, .56, .27, TRIM, .28)
    for wall in m.walls(outer):
        # Pale swags over the teal cresting.
        count = max(2, round(wall.length/.9))
        step = wall.length/count
        for i in range(count):
            s = step*(i+.5)
            top, low = 10.86, 10.64
            for u, v, p, q in ((-.5, -.17, top, low), (-.17, .17, low, low), (.17, .5, low, top)):
                m.quad(wall.pt(s+u*step, p-.09, -.02), wall.pt(s+v*step, q-.09, -.02),
                       wall.pt(s+v*step, q, -.02), wall.pt(s+u*step, p, -.02), TRIM)


def entrance(m, wall):
    s = 7.275
    for side in (-1, 1):
        for distance in (1.35, 1.95):
            wall.box(s+side*distance, SILL, .36, .4, 3.85, TRIM, .2)
    wall.box(s, 5.45, 4.9, .85, .42, TRIM, .35)
    wall.arch(s, SILL, 2.2, 3.5, TRIM, .1, 8 if m.detail else 4)
    wall.arch(s, SILL, 1.8, 3.25, WOOD, .18, 8 if m.detail else 4)
    if m.detail:
        for side in (-.42, .42):
            wall.panel(s+side, SILL+.5, .44, 1.55, window('5b4a3c'), .24)
    # Broad front steps down to the Fulton Street pavement.
    count = 9 if m.detail else 4
    x, y = wall.xy(s)
    run, drop = 2.7, SILL+.1
    stone = 'b5b3aa'
    m.box(x, y-.45, -3, 3.5, .9, SILL+3, stone, bottom=False)
    for i in range(count):
        m.box(x, y-.9-run*(i+.5)/count, -3, 3, run/count, 3+SILL-drop*(i+1)/(count+1), stone, bottom=False)
    for side in (-1.65, 1.65):
        a, b = x+side-.17, x+side+.17
        top, end = y-.9, y-.9-run
        high, low = SILL+.42, .42
        m.quad((a, end, low), (b, end, low), (b, top, high), (a, top, high), TRIM)
        m.quad((a, end, -3), (b, end, -3), (b, end, low), (a, end, low), STUCCO)
        m.quad((b, end, -3), (b, top, -3), (b, top, high), (b, end, low), STUCCO)
        m.quad((a, top, -3), (a, end, -3), (a, end, low), (a, top, high), STUCCO)
        if m.detail:
            lx = x+side*1.28
            m.column(lx, end+.25, -.6, .08, 3.65, metal('2f3536'), 5)
            m.box(lx, end+.25, 2.95, .85, .07, .07, metal('2f3536'))
            for dx, z in ((-.38, 3.2), (0, 3.42), (.38, 3.2)):
                m.ellipsoid(lx+dx, end+.25, z, .19, .19, .2, alabaster('f4f0e4'), 6, 4)
            m.light(lx, end+.25, 3.45, 3.2, 'ffcf96', True)


def round_bay(m):
    """Three arched windows under a balustraded balcony."""
    def ring(d):
        return [(14.9+(x-14.9)*(2+d)/2, -3.4+(y+3.4)*(2.05+d)/2.05) for x, y in BAY]
    m.prism(BAY, -4, 5.5, STUCCO, cap=False)
    m.sides(ring(.1), -4, ring(.1), 1.45, BASE)
    m.prism(ring(.22), 5.5, 6.02, TRIM, bottom=True)
    n = 8 if m.detail else 4
    for i in (1, 3, 5):
        a, b = BAY[i], BAY[i+1]
        side = m.wall(a, b)
        s = side.length/2
        side.arch(s, 1.95, 1.46, 3.3, TRIM, .06, n)
        side.arch(s, 2.12, 1.12, 2.96, window('66727a') if i == 3 else DARK, .12, n)
    outer, inner = ring(.12), ring(-.02)
    if m.detail:
        m.sides(outer, 6.5, outer, 6.64, TRIM)
        m.sides(inner[::-1], 6.5, inner[::-1], 6.64, TRIM)
        for (a, b), (c, d) in list(zip(edges(outer), edges(inner)))[:-1]:
            m.quad((*a, 6.64), (*b, 6.64), (*d, 6.64), (*c, 6.64), TRIM)
            for t in (0, .33, .66):
                x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.box(14.9+(x-14.9)*.97, -3.4+(y+3.4)*.97, 6.02, .13, .13, .48, TRIM, top=False, bottom=False)
    else:
        m.prism(outer, 6.02, 6.6, TRIM)


def fire_escape(m):
    """Landing north of the balcony, with a ladder to the cornice."""
    m.box(15.65, .5, 6.3, 1.45, 3.4, .1, IRON)
    a, b, c, d = (14.95, -1.2), (16.35, -1.2), (16.35, 2.2), (14.95, 2.2)
    for z in (6.85, 7.3):
        m.rail([(*p, z) for p in (a, b, c, d)], .03, IRON, 3)
    for x, y in (b, (16.35, .5), c):
        m.beam((x, y, 6.4), (x, y, 7.3), .03, IRON, 3)
    for y in (-.75, -.3):
        m.beam((15.8, y, 6.4), (15.8, y, 12), .035, IRON, 3)
    for i in range(12):
        z = 6.8+i*.44
        m.beam((15.8, -.75, z), (15.8, -.3, z), .025, IRON, 3)


def build(m):
    m.prism(WALLS, -4, EAVE, STUCCO, cap=False)
    band(m, WALLS, 0, .12, -4, 1.45, BASE)
    round_bay(m)
    walls = m.walls(WALLS)
    for k, floors in BAYS.items():
        wall = walls[k]
        for floor, bays in enumerate(floors):
            for i, s in enumerate(bays):
                pane = window('66727a') if (k, floor, i) in LIT else DARK
                if floor == 2:
                    dormer(m, wall, s, pane)
                elif floor == 1:
                    wall.panel(s, 6.35, 1.5, 2.45, TRIM, .07)
                    wall.panel(s, 6.55, 1.06, 2.05, pane, .14)
                    if m.detail:
                        wall.box(s, 6.25, 1.62, .24, .14, TRIM, .12)
                        wall.box(s, 7.55, 1.06, .06, .08, TRIM, .17)
                else:
                    n = 8 if m.detail else 4
                    wall.arch(s, 2.2, 1.6, 2.95, TRIM, .07, n)
                    wall.arch(s, 2.4, 1.16, 2.53, pane, .14, n)
                    if m.detail:
                        wall.box(s, 2.1, 1.72, .24, .14, TRIM, .12)
                        wall.box(s, 3.6, 1.16, .06, .08, TRIM, .17)
    # Barred basement lights appear as the street falls away toward Steiner.
    if m.detail:
        for k, bays in ((4, (2.2, 5.6)), (5, (8.5, 11.5))):
            for s in bays:
                walls[k].panel(s, .15, 1.2, .85, TRIM, .17)
                walls[k].panel(s, .24, 1.02, .67, DARK, .22)
    cornice(m)
    roof(m)
    entrance(m, walls[2])
    if m.detail:
        fire_escape(m)
    # Low garden wall and clipped hedge along Fulton Street.
    with m.drape():
        for x, width in ((-8.75, 12.2), (8.7, 12.2)):
            m.box(x, -13.75, 0, width, .3, .65, STUCCO, top=TRIM, bottom=False)
            m.box(x, -13.05, 0, width, .8, 1.0, leaf('5f8f56'), bottom=False)
        # Tall clipped blocks between the lower windows.
        for x in (-8.3, -3.6, 3.6, 8.6):
            m.box(x, -11.9, 0, 1.7, 1.2, 2.7, CLIPPED, bottom=False)
