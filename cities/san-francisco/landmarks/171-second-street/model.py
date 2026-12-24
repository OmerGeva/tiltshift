"""171 Second Street, San Francisco. Metres above the sidewalk. See source.json.

Local +x runs northeast along Natoma Street and +y points across Natoma.
The Second Street front is therefore the -x face.
"""
from art import brick, glass, metal, window

PLACE = dict(name='171 Second Street', at=[-122.39850572, 37.78729435], angle=45,
             group='building', order=95, view=[0, 0, 12.5, 19.1, 44, 82], detail=58,
             replace=[[[-10.9, -6.6], [10.9, -6.4], [10.9, 6.4], [-10.9, 6.6]]])

PLAN = [(-11.46, -7.24), (11.46, -7.04), (11.53, 7.05), (-11.53, 7.24)]
DEPTH = .38                       # How far the piers stand in front of the sash
BELT = 9.05                       # Top of the terra cotta base
FLOORS = [9.05, 12.6, 16.15, 19.7]  # Third to sixth floors
ROOF = 23.55

RED = brick('a65c48')
SPANDREL = brick('94503e')
PARTY = brick('b0806a')
TRIM = '80503f'
TERRA = 'b39480'
TERRA_LIGHT = 'c4a890'
SASH = '6b4a3a'
PANE = glass('4a5d68')
SHOP = glass('3d4a50')
BLIND = 'cfc8b8'
# Lit sashes by (front, bay, floor). Front 0 faces Second Street, 1 Natoma.
ROOMS = {(0, 1, 3): (1, 2), (0, 2, 2): (0,), (0, 0, 1): (0, 1, 2), (0, 2, 0): (1, 2),
         (1, 3, 0): (0, 2), (1, 1, 2): (1, 2), (1, 4, 3): (0,), (1, 0, 1): (2,),
         (1, 0, 4): (0, 1)}
WARM = window('85745a')
IRON = metal('9a4636')
TAR = 'b5b1a6'
SCREEN = 'c2ab8c'
STEEL = metal('9aa3a6')


def occupied(face, bay, floor, sash):
    """A few separate rooms. The same rooms are lit at both detail levels."""
    return sash in ROOMS.get((face, bay, floor), ())


def sashes(m, w, face, bay, floor, s, z, width, height):
    """A Chicago window: three double hung sashes in one timber frame."""
    w.panel(s, z, width, height, SASH, .03)
    gap = .15
    each = (width - 4*gap)/3
    for k in range(3):
        u = s - width/2 + gap + each/2 + k*(each + gap)
        on = occupied(face, bay, floor, k)
        w.panel(u, z+.13, each, height-.26, WARM if on else PANE, .07)
        if m.detail:
            w.panel(u, z+height*.5, each, .09, SASH, .11)
            if not on and (bay*5 + floor*3 + k) % 7 < 2:
                w.panel(u, z+height*.56, each, height*.44-.14, BLIND, .10)


def street_front(m, a, b, face, bays, dressed):
    """Brick piers and recessed spandrels. `dressed` bays carry the terra cotta base."""
    w = m.wall(a, b)
    step = w.length/bays
    pier = 1.02
    clear = step - pier
    # w lies on the recessed plane. Every box grows outward from it.
    for j in range(bays + 1):
        s = min(max(j*step, pier/2), w.length - pier/2)
        base = j in dressed or j-1 in dressed
        low = BELT if base else -.6
        w.box(s, low, pier, DEPTH, 24.9-low, RED, DEPTH/2)
        if base:
            w.box(s, -.6, pier+.1, DEPTH+.07, BELT+.6, TERRA, (DEPTH+.07)/2)
            if m.detail:
                w.box(s, -.6, pier+.24, DEPTH+.17, 1.15, TERRA_LIGHT, (DEPTH+.17)/2)
    for i in range(bays):
        s = (i+.5)*step
        # The parapet drops slightly between the piers.
        w.box(s, 22.55, clear, DEPTH-.1, 2.13, RED, (DEPTH-.1)/2)
        for f, z in enumerate(FLOORS):
            w.box(s, z, clear, DEPTH-.14, .86, SPANDREL, (DEPTH-.14)/2)
            sashes(m, w, face, i, f, s, z+.86, clear, 2.02 if f < 3 else 1.99)
            if f < 3:
                w.box(s, z+2.88, clear, DEPTH-.14, .67, SPANDREL, (DEPTH-.14)/2)
            if m.detail:
                w.box(s, z+.78, clear, .12, .14, TRIM, DEPTH-.1)
                w.box(s, z+2.84, clear, .1, .24, TRIM, DEPTH-.11)
                for side in (-1, 1):
                    w.panel(s+side*(clear/2-.07), z+.92, .14, 1.94, TRIM, DEPTH-.1)
        if i in dressed:
            w.box(s, 7.95, clear, DEPTH-.04, 1.1, TERRA, (DEPTH-.04)/2)
            w.panel(s, 5.15, clear, 2.8, SASH, .03)
            w.panel(s, 5.27, clear-.24, 2.56, PANE, .07)
            w.box(s, 4.05, clear, DEPTH-.04, 1.1, TERRA, (DEPTH-.04)/2)
            entry = face == 0 and i == 0
            if entry:
                w.panel(s, -.6, clear, 4.65, '4b403a', .03)
                w.panel(s, .1, clear*.52, 2.6, WARM, .07)
                w.panel(s, 2.95, clear-.3, .85, SHOP, .07)
            else:
                w.box(s, -.6, clear, .2, 1.05, TRIM, .1)
                w.panel(s, .45, clear, 3.6, SASH, .03)
                for k in range(3):
                    each = (clear-.4)/3
                    on = (i + k + face) % 4 == 1
                    u = s + (k-1)*(each+.1)
                    w.panel(u, .53, each, 2.4, WARM if on else SHOP, .07)
                    if m.detail:
                        w.panel(u, 3.05, each, .9, SHOP, .07)
            if m.detail:
                w.box(s, 5.03, clear, .16, .14, TERRA_LIGHT, DEPTH)
                w.panel(s, 8.12, clear-.5, .45, TERRA_LIGHT, DEPTH+.01)
        else:
            # Plain brick service bays below the third floor.
            w.box(s, 7.98, clear, DEPTH-.14, 1.07, SPANDREL, (DEPTH-.14)/2)
            sashes(m, w, face, i, 4, s, 5.7, clear, 2.28)
            w.box(s, 4.15, clear, DEPTH-.14, 1.55, SPANDREL, (DEPTH-.14)/2)
            w.panel(s, -.6, clear, 4.75, '594139', .03)
            w.panel(s, .25, clear-.4, 2.45, SHOP, .07)
            if m.detail:
                for q in range(5):
                    w.panel(s, 2.95+q*.23, clear-.4, .11, TRIM, .09)
    # The belt cornice wraps the corner and stops with the dressed bays.
    first, last = min(dressed), max(dressed)+1
    lo = first*step - (pier/2 if first else 0)
    hi = last*step + (pier/2 if last < bays else 0)
    w.box((lo+hi)/2, 8.8, hi-lo, .72, .3, TERRA_LIGHT, .36)
    if m.detail:
        w.box((lo+hi)/2, 8.58, hi-lo, .56, .22, TERRA, .28)
        w.box((lo+hi)/2, 4.62, hi-lo, .5, .2, TERRA_LIGHT, .25)


def fire_escape(m, w, s):
    """Five balconies, joined by stairs, and a ladder hooked over the parapet."""
    width, reach = 4.0, 1.25
    out = DEPTH + reach/2
    levels = [5.6] + FLOORS
    for n, z in enumerate(levels):
        w.box(s, z, width, reach, .13, IRON, out)
        rim = DEPTH + reach
        path = [w.pt(s-width/2, z+.95, DEPTH), w.pt(s-width/2, z+.95, rim),
                w.pt(s+width/2, z+.95, rim), w.pt(s+width/2, z+.95, DEPTH)]
        m.rail(path, .045, IRON, 4)
        if m.detail:
            m.rail([(x, y, z+.52) for x, y, _ in path], .025, IRON, 3)
            for k in range(9):
                u = s + width*(k/8-.5)
                m.beam(w.pt(u, z, rim), w.pt(u, z+.95, rim), .022, IRON, 3)
        if n+1 < len(levels):
            way = 1 if n % 2 else -1
            for off in (.35, .85):
                m.beam(w.pt(s-way*1.45, z+.1, DEPTH+off),
                       w.pt(s+way*1.45, levels[n+1], DEPTH+off), .055, IRON, 4)
            if m.detail:
                for k in range(1, 12):
                    t = k/12
                    u = s + way*1.45*(2*t-1)
                    h = z+.1+(levels[n+1]-z-.1)*t
                    w.box(u, h, .24, .5, .04, IRON, DEPTH+.6)
    for side in (-.24, .24):
        u = s + 1.5 + side
        m.rail([w.pt(u, 19.7, DEPTH+.3), w.pt(u, 25.6, DEPTH+.3),
                w.pt(u, 25.6, -.35), w.pt(u, 23.7, -.35)], .04, IRON, 4)
    if m.detail:
        for k in range(14):
            m.beam(w.pt(s+1.26, 20.2+k*.36, DEPTH+.3),
                   w.pt(s+1.74, 20.2+k*.36, DEPTH+.3), .022, IRON, 3)


def rooftop(m):
    # Lidar shows three joined volumes on the southeast side and one low block.
    m.box(4.45, .92, 23.3, 9.1, 3.15, 2.6, 'cbc7bb', top='c4b8a2', bottom=False)
    m.box(.05, -4.5, 23.3, 5.9, 4.9, 3.8, PARTY, top='dddcd6', bottom=False)
    m.box(5.45, -5.5, 23.3, 4.86, 2.9, 3.9, SCREEN, top='8f9592', bottom=False)
    # An open antenna screen: four thin walls around a lower deck.
    x0, x1, y0, y1 = -4.9, -2.92, -6.95, -3.8
    m.box((x0+x1)/2, (y0+y1)/2, 23.3, x1-x0-.1, y1-y0-.1, 2, STEEL, bottom=False)
    for y in (y0, y1):
        m.box((x0+x1)/2, y, 23.3, x1-x0, .12, 3.9, SCREEN, bottom=False)
    m.box(x0, (y0+y1)/2, 23.3, .12, y1-y0-.12, 3.9, SCREEN, bottom=False)
    # Antenna frame near Natoma, and the short masts above the penthouse.
    for x in (-7.9, -6.35, -4.8):
        m.beam((x, 3.35, 23.5), (x, 3.35, 27.7), .055, STEEL, 4)
        m.box(x, 3.35, 26.1, .3, .22, 1.45, 'd8d6cf')
    m.beam((-7.9, 3.35, 26), (-4.8, 3.35, 26), .05, STEEL, 4)
    m.beam((9.3, 5.6, 23.3), (9.3, 5.6, 27.7), .05, STEEL, 4)
    for x, y, h in ((1.2, -3.1, 28.7), (0, -3.7, 28.6), (1.2, -5.9, 28)):
        m.beam((x, y, 27.1), (x, y, h), .06, STEEL, 4)
    if m.detail:
        m.box(.05, -4.5, 27.1, 6.06, 5.06, .12, 'dddcd6')
        m.box(4.45, .92, 25.9, 9.24, 3.29, .1, 'c4b8a2')
        m.box(-1.6, -2.02, 23.5, .95, .08, 2.1, metal('66706f'), bottom=False)
        for x, y, a, b in ((-8.6, -1.2, 1.5, 1.1), (4.8, -2.4, 1.3, .9), (-2.4, 4.9, 1.2, .9)):
            m.box(x, y, 23.45, a, b, .75, STEEL)
        for x, y in ((-9.3, 2.1), (-6.2, .6), (1.4, 4.4), (9.6, -3.2)):
            m.column(x, y, 23.4, .13, 1.0, STEEL, 6)
        # Duct from the fan boxes to the low block.
        m.beam((-7.8, -1.2, 23.95), (-.15, .2, 23.95), .22, STEEL, 6)


def build(m):
    sw, se, ne, nw = PLAN
    d = DEPTH
    # Sash plane. Street sides are recessed so that the piers meet the survey line.
    a, b = (sw[0]+d, sw[1]), (nw[0]+d, nw[1]-d)
    c = (ne[0], ne[1]-d)
    core = [a, se, c, b]
    south, east, north, west = m.walls(core)
    for w, paint, top in ((south, PARTY, 24.4), (east, RED, 24.12),
                          (north, SPANDREL, 23.7), (west, SPANDREL, 23.7)):
        w.panel(w.length/2, -.6, w.length, top+.6, paint, 0)
    # Roof falls about half a metre toward the rear.
    m.quad((*a, 23.8), (*se, 23.3), (*c, 23.3), (*b, 23.8), TAR)
    # Inner face and coping of the parapet.
    south.box(south.length/2, 23.2, south.length, .32, 1.2, PARTY, -.17, top=TERRA)
    east.box(east.length/2, 23.2, east.length-.68, .32, .92, RED, -.17, top=TERRA)
    for w in (north, west):
        w.box(w.length/2, 23.2, w.length-.68, .3, 1.46, RED, -.16, top=TERRA)
    # Solid brick return at the street corner.
    m.box(nw[0]+.52, nw[1]-.52, BELT, 1.0, 1.0, 24.88-BELT, RED, bottom=False)

    street_front(m, (nw[0]+d, nw[1]), a, 0, 3, {0, 1, 2})
    street_front(m, c, (nw[0], nw[1]-d), 1, 5, {3, 4})
    fire_escape(m, north, m.wall(c, (nw[0], nw[1]-d)).length/2)

    # Later rear windows. The bay count here is an estimate.
    for f, z in enumerate(FLOORS):
        for j in range(3):
            s = east.length*(j+.5)/3
            on = (j*3 + f*5) % 11 == 6
            east.panel(s, z+.95, 2.1, 1.85, SASH, .04)
            for side in (-1, 1):
                east.panel(s+side*.5, z+1.05, .88, 1.65, WARM if on and side > 0 else PANE, .08)
            if m.detail:
                east.box(s, z+.8, 2.35, .16, .13, TERRA, .08)
    rooftop(m)
