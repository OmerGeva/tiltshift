"""156 Second Street, San Francisco. Metres above the sidewalk. See source.json.

Local +x runs northeast to the Second Street front and -y faces Natoma Street.
"""
from math import cos, pi, sin
from art import brick, glass, lit, metal, warm, window

X0, X1, Y0, Y1 = -15.7, 15.3, -7.5, 7.45

PLACE = dict(name='156 Second Street', at=[-122.3991064, 37.787114], angle=44.65,
             group='building', view=[0, 0, 12, 19.3, 50, -108], detail=56,
             replace=[[[-14.6, -6.6], [14.4, -6.6], [14.4, 6.4], [-14.6, 6.4]]])

TAN = brick('bb906a')
PIER = brick('c49a73')
SIDE = brick('ad826a')
BELT = 'b38560'
FRIEZE = 'a27252'
MEDAL = 'c79a6a'
CORNICE = 'e2d7bf'
CORNICE_SHADE = 'cdbfa3'
SASH = '70574f'
SILL = '9a6a47'
PANE = glass('44545e')
SHOP = glass('2f3c43')
BLACK = metal('2c2e30')
BLIND = 'c3c2ba'
IRON = metal('a5784e')
ROOF = 'dad8d2'
HOUSE = 'cdae92'
STEEL = metal('a5abab')

RELIEF = .14                                  # Piers in front of the spandrels
SILLS = [6.0, 10.0, 13.85, 17.65, 21.35]      # Second to sixth floors
HIGH = 2.12
STREET = [(3.15, 2.55), (7.35, 2.55), (11.55, 2.55)]
NATOMA = [(x-X0, w) for x, w in ((-12.3, 1.95), (-8, 1.95), (-3.7, 1.95), (.6, 1.95),
                                 (4.9, 1.95), (9.2, 1.95), (12.85, 2.45))]
# Occupied sashes: (front, floor, bay): sash numbers. Shared by both detail levels.
ROOMS = {(0, 0, 1): (0, 1), (0, 1, 2): (1,), (0, 2, 0): (0, 1), (0, 4, 1): (0,),
         (1, 0, 3): (0,), (1, 0, 6): (0, 1), (1, 1, 1): (0, 1), (1, 1, 4): (1,),
         (1, 2, 6): (0,), (1, 3, 2): (0, 1), (1, 3, 5): (1,), (1, 4, 0): (1,),
         (1, 4, 3): (0, 1)}


def band(m, z0, z1, out0, out1, paint, top=None):
    """A molding along both street fronts, mitred at the corner."""
    def path(o, z):
        return [(X0, Y0-o, z), (X1+o, Y0-o, z), (X1+o, Y1, z)]
    a, b, r = path(out0, z0), path(out1, z1), path(-.2, z1)
    for i in (0, 1):
        m.quad(a[i], a[i+1], b[i+1], b[i], paint)
        if top:
            m.quad(b[i], b[i+1], r[i+1], r[i], top)
    # Close the two party wall ends.
    m.quad((X0, Y0, z0), a[0], b[0], (X0, Y0, z1), paint)
    m.quad(a[2], (X1, Y1, z0), (X1, Y1, z1), b[2], paint)


def under(m, z, out0, out1, paint):
    """The underside of a projecting course."""
    for a, b in (((X0, Y0), (X1, Y0)), ((X1, Y0), (X1, Y1))):
        w = m.wall(a, b)
        x0, x1 = (0, w.length+out1) if a[0] < b[0] else (-out1, w.length)
        m.quad(w.pt(x0, z, out1), w.pt(x0, z, out0), w.pt(x1, z, out0), w.pt(x1, z, out1), paint)


def pierced(m, w, z0, z1, holes, out, depth, paint):
    """Wall strip with recessed openings (start, end, low, high)."""
    s = 0
    for a, b, lo, hi in holes:
        m.quad(w.pt(s, z0, out), w.pt(a, z0, out), w.pt(a, z1, out), w.pt(s, z1, out), paint)
        if lo > z0:
            m.quad(w.pt(a, z0, out), w.pt(b, z0, out), w.pt(b, lo, out), w.pt(a, lo, out), paint)
        m.quad(w.pt(a, hi, out), w.pt(b, hi, out), w.pt(b, z1, out), w.pt(a, z1, out), paint)
        i = out-depth
        m.quad(w.pt(a, lo, out), w.pt(b, lo, out), w.pt(b, lo, i), w.pt(a, lo, i), SILL)
        m.quad(w.pt(a, hi, i), w.pt(b, hi, i), w.pt(b, hi, out), w.pt(a, hi, out), SILL)
        m.quad(w.pt(a, lo, out), w.pt(a, lo, i), w.pt(a, hi, i), w.pt(a, hi, out), SILL)
        m.quad(w.pt(b, lo, i), w.pt(b, lo, out), w.pt(b, hi, out), w.pt(b, hi, i), SILL)
        s = b
    m.quad(w.pt(s, z0, out), w.pt(w.length, z0, out), w.pt(w.length, z1, out), w.pt(s, z1, out), paint)


def sashes(m, w, face, floor, bay, s, width):
    """A pair of double hung windows in a heavy painted frame."""
    z = SILLS[floor]
    back = -RELIEF-(.2 if m.detail else -.02)
    w.panel(s, z, width, HIGH, SASH, back)
    each = (width-.42)/2
    for k in (0, 1):
        u = s+(k-.5)*(each+.16)
        on = k in ROOMS.get((face, floor, bay), ())
        tint = (warm('c0a27c') if (bay+floor) % 2 else window('b7a284')) if on else PANE
        w.panel(u, z+.12, each, HIGH-.24, tint, back+.035)
        if m.detail:
            drop = (0, .42, 0, .85, .3)[(bay*3+floor*7+k*2+face) % 5]
            if drop and not on:
                w.panel(u, z+HIGH-.12-(HIGH-.24)*drop, each, (HIGH-.24)*drop, BLIND, back+.055)
            w.panel(u, z+HIGH*.5-.04, each, .09, SASH, back+.08)


def upper(m, w, face, bays):
    L = w.length
    for f, z in enumerate(SILLS):
        lo = 5.0 if f == 0 else SILLS[f-1]+HIGH+.6
        hi = 23.95 if f == 4 else z+HIGH+.6
        if m.detail:
            pierced(m, w, lo, hi, [(s-q/2, s+q/2, z, z+HIGH) for s, q in bays], -RELIEF, .2, TAN)
        for i, (s, q) in enumerate(bays):
            sashes(m, w, face, f, i, s, q)
            if m.detail:
                w.box(s, z-.16, q+.24, .16, .16, SILL, -RELIEF+.08)
    if not m.detail:
        w.panel(L/2, 5, L, 18.95, TAN, -RELIEF)
    # Broad brick piers stand between the window bays, and at both ends.
    stops = [0]
    for s, q in bays:
        stops += [s-q/2-.2, s+q/2+.2]
    stops.append(L)
    for a, b in zip(stops[::2], stops[1::2]):
        w.panel((a+b)/2, 5, b-a, 18.95, PIER, 0)
        if m.detail:
            for s, flip in ((a, 1), (b, -1)):
                if 0 < s < L:
                    p = [w.pt(s, 5, -RELIEF), w.pt(s, 5), w.pt(s, 23.95), w.pt(s, 23.95, -RELIEF)]
                    m.quad(*p[::-flip], PIER)


def shop(m, w, a, b, lo, posts, bright=()):
    """Dark metal storefront with a tall transom."""
    out = -.24 if m.detail else .02
    w.panel((a+b)/2, lo, b-a, 4.45-lo, BLACK, out)
    stops = [a, *posts, b]
    for i, (p, q) in enumerate(zip(stops, stops[1:])):
        tint = warm('b0926c') if i in bright else SHOP
        w.panel((p+q)/2, lo+.1, q-p-.14, 2.95-lo, tint, out+.035)
        if m.detail:
            n = max(1, round((q-p)/1.3))
            for k in range(n):
                g = (q-p-.14)/n
                w.panel(p+.07+g*(k+.5), 3.2, g-.07, 1.15, SHOP, out+.035)
        else:
            w.panel((p+q)/2, 3.2, q-p-.14, 1.15, SHOP, out+.035)


def ground(m, front, natoma):
    fronts = [(1.25, 9.25, .55, 4.45), (10.4, 12.75, .05, 4.45)]
    sides = []
    for i, (s, q) in enumerate(NATOMA):
        wide = 3.5 if i == 6 else 2.5
        sides.append((s-wide/2, s+wide/2, .55 if i not in (0, 2, 5) else .05, 4.45))
    for w, holes in ((front, fronts), (natoma, sides)):
        if m.detail:
            pierced(m, w, -.8, 5, holes, 0, .24, PIER)
        else:
            w.panel(w.length/2, -.8, w.length, 5.8, PIER, 0)
    # The shop front runs through two bays, with its door between the panes.
    shop(m, front, 1.25, 9.25, .55, (3.75, 5.85), (2,))
    o = -.24 if m.detail else .02
    front.panel(4.8, .05, 1.95, 2.95, BLACK, .03)
    front.panel(4.8, .12, 1.5, 2.45, warm('a98c68'), .05)
    if m.detail:
        front.panel(4.8, .12, .07, 2.45, BLACK, .07)
        front.box(4.8, 2.95, 2.1, .3, .12, BLACK, .15)
    # Office entrance in the north bay, below a brick lintel and a blank transom.
    front.panel(11.575, .05, 2.35, 4.4, SASH, o)
    front.panel(11.575, 3.2, 2.05, 1.1, SHOP, o+.035)
    front.box(11.575, 2.75, 2.35, .24, .4, PIER, -.12)
    front.panel(11.575, .1, 1.7, 2.5, '3e302a', o+.035)
    front.panel(11.575, .2, 1.3, 2.25, warm('b08d62'), o+.06)
    if m.detail:
        front.panel(11.575, .2, .09, 2.25, '3e302a', o+.08)
        m.light(*front.pt(11.575, 2.6, .5), 2.6, 'ffc27c')
        m.light(*front.pt(4.8, 2.7, .6), 2.8, 'ffc890')
    for i, (a, b, lo, hi) in enumerate(sides):
        if lo < .5:                            # Solid service doors
            natoma.panel((a+b)/2, lo, b-a, hi-lo, BLACK, o)
            natoma.panel((a+b)/2, 3.2, b-a-.2, 1.1, SHOP, o+.035)
            if m.detail:
                for k in (-1, 1):
                    natoma.panel((a+b)/2+k*(b-a)/4, lo+.08, (b-a)/2-.14, 2.85, metal('3b3e40'), o+.03)
        else:
            shop(m, natoma, a, b, lo, ((a+b)/2,), (1,) if i in (3, 6) else ())
    # Black plinth, broken only by doors.
    for w, gaps in ((front, [(3.8, 5.8), (10.4, 12.75)]),
                    (natoma, [h[:2] for h in sides if h[2] < .5])):
        s = 0
        for a, b in gaps+[(w.length, 0)]:
            if a-s > .05:
                w.panel((s+a)/2, -.8, a-s, 1.35, BLACK, .05)
                if m.detail:
                    m.quad(w.pt(s, .55, .05), w.pt(a, .55, .05), w.pt(a, .55), w.pt(s, .55), BLACK)
            s = b


def crown(m, front, natoma):
    band(m, 23.9, 24.62, .02, .02, FRIEZE)
    band(m, 24.62, 24.86, .16, .2, CORNICE_SHADE)
    band(m, 24.86, 25.12, .3, .34, CORNICE)
    band(m, 25.12, 25.62, .36, .54, CORNICE)
    band(m, 25.62, 25.9, .56, .56, CORNICE, top=CORNICE)
    if not m.detail:
        return
    under(m, 24.62, 0, .16, CORNICE_SHADE)
    under(m, 24.86, .18, .3, CORNICE_SHADE)
    band(m, 23.84, 23.98, .07, .07, BELT, top=BELT)
    for w in (front, natoma):
        n = round(w.length/.52)
        for i in range(n):                     # Dentils
            s = w.length*(i+.5)/n
            m.quad(w.pt(s-.13, 24.66, .29), w.pt(s+.13, 24.66, .29),
                   w.pt(s+.13, 24.86, .29), w.pt(s-.13, 24.86, .29), CORNICE)
            for k in (-1, 1):
                p = [w.pt(s+k*.13, 24.66, .16), w.pt(s+k*.13, 24.66, .29),
                     w.pt(s+k*.13, 24.86, .29), w.pt(s+k*.13, 24.86, .16)]
                m.quad(*p[::-k], CORNICE_SHADE)
        n = round(w.length/1.25)
        for i in range(n):                     # Plain round medallions
            s = w.length*(i+.5)/n
            ring = [w.pt(s+.17*cos(pi*k/4), 24.3+.17*sin(pi*k/4), .06) for k in range(8)]
            for k in range(1, 7):
                m.tri(ring[0], ring[k], ring[k+1], MEDAL)


def fire_escape(m, w):
    """Five balconies between the second and third bays, joined by ladders."""
    c, width, reach = 7.1-X0, 5.0, 1.05
    levels = [5.8, 9.85, 13.75, 17.55, 21.4]
    for n, z in enumerate(levels):
        w.box(c, z, width, reach, .1, IRON, reach/2)
        path = [w.pt(c-width/2, z+.95, 0), w.pt(c-width/2, z+.95, reach),
                w.pt(c+width/2, z+.95, reach), w.pt(c+width/2, z+.95, 0)]
        m.rail(path, .035, IRON, 3)
        if m.detail:
            m.rail([(x, y, q-.45) for x, y, q in path], .02, IRON, 3)
            for k in range(11):
                u = c+width*(k/10-.5)
                m.beam(w.pt(u, z, reach), w.pt(u, z+.95, reach), .018, IRON, 3)
            for k in (-1, 1):                  # Brackets below each landing
                m.beam(w.pt(c+k*1.9, z-.75, .02), w.pt(c+k*1.9, z, reach-.1), .035, IRON, 3)
        if n < 4:
            way = 1 if n % 2 else -1
            for off in (.3, .82):
                m.beam(w.pt(c-way*.75, z+.1, off), w.pt(c+way*.75, levels[n+1]+.05, off), .045, IRON, 3)
            if m.detail:
                for k in range(1, 12):
                    t = k/12
                    w.box(c+way*.75*(2*t-1), z+.1+(levels[n+1]-z)*t, .2, .52, .035, IRON, .56)
    for u in (c-.24, c+.24):                   # Gooseneck over the cornice
        m.rail([w.pt(u, 21.5, .8), w.pt(u, 26.75, .8), w.pt(u, 26.75, -.8), w.pt(u, 25.9, -.8)],
               .035, IRON, 3)
    if m.detail:
        for k in range(13):
            m.beam(w.pt(c-.24, 22+k*.36, .8), w.pt(c+.24, 22+k*.36, .8), .018, IRON, 3)


def party(m):
    """Plain walls above the neighbors, their copings and the sloping roof."""
    north, west = m.wall((X1, Y1), (X0, Y1)), m.wall((X0, Y1), (X0, Y0))
    for w, top in ((north, 26.2), (west, 26.0)):
        L = w.length
        w.panel(L/2, -.8, L, top+.8, SIDE, 0)
        m.quad(w.pt(0, top), w.pt(L, top), w.pt(L, top, -.7), w.pt(0, top, -.7), CORNICE_SHADE)
        m.quad(w.pt(L, 24.7, -.7), w.pt(0, 24.7, -.7), w.pt(0, top, -.7), w.pt(L, top, -.7), ROOF)
    # End returns where the higher side copings meet the street cornice.
    m.quad((X1, Y1-.7, 25.8), (X1, Y1, 25.8), (X1, Y1, 26.2), (X1, Y1-.7, 26.2), SIDE)
    m.quad((X0, Y0, 25.8), (X0+.7, Y0, 25.8), (X0+.7, Y0, 26), (X0, Y0, 26), SIDE)
    # Upper windows on the north wall are visible beside the lower neighbor.
    for f in (3, 4):
        for s in (2.6, 5.6):
            z = SILLS[f]
            north.panel(s, z-.05, 1.25, 2.1, SASH, .03)
            north.panel(s, z+.05, 1.0, 1.9, PANE, .06)
            if m.detail:
                north.panel(s, z+.95, 1.0, .09, SASH, .08)
    m.quad((X0+.6, Y0+.7, 24.85), (13.9, Y0+.7, 25.7), (13.9, Y1-.6, 25.7), (X0+.6, Y1-.6, 24.95), ROOF)
    # Broad flat curb behind the two street cornices.
    m.quad((X0+.7, Y0+.2, 25.9), (X1-.2, Y0+.2, 25.9), (13.8, Y0+.9, 25.9), (X0+.7, Y0+.9, 25.9), ROOF)
    m.quad((X1-.2, Y0+.2, 25.9), (X1-.2, Y1-.7, 25.9), (13.8, Y1-.7, 25.9), (13.8, Y0+.9, 25.9), ROOF)
    m.quad((13.8, Y0+.9, 24.8), (X0+.7, Y0+.9, 24.8), (X0+.7, Y0+.9, 25.9), (13.8, Y0+.9, 25.9), ROOF)
    m.quad((13.8, Y1-.7, 25.6), (13.8, Y0+.9, 25.6), (13.8, Y0+.9, 25.9), (13.8, Y1-.7, 25.9), ROOF)


def rooftop(m):
    def block(x0, x1, y0, y1, top, paint, cap=None, low=24.8):
        m.box((x0+x1)/2, (y0+y1)/2, low, x1-x0, y1-y0, top-low, paint, top=cap, bottom=False)
    # Lidar positions, shifted 0.7 m and 0.5 m to fit the footprint.
    block(.5, 4.5, 4.55, 7.47, 27.8, HOUSE, 'cbc8bf')            # Low penthouse
    block(1.8, 3.8, 5, 6.1, 28.3, STEEL, low=27.8)
    block(4.5, 7.9, 1.8, 7.47, 28.85, HOUSE, 'd2cfc6')           # Stair and elevator
    block(5.2, 6.7, 5.4, 6.1, 29.4, STEEL, low=28.85)
    block(2.1, 3.7, 2.3, 4.55, 27.1, STEEL)                      # Ducts
    block(-1.3, 2.1, 2.35, 3.35, 26.1, STEEL)
    block(5.3, 6.7, 1.1, 1.8, 26.6, STEEL)
    # Two tall air handlers, the rear one inside a low screen.
    block(-10.3, -8.7, 3.55, 6.75, 28.5, STEEL, 'bfc4c3')
    block(-10.3, -8.7, -.6, 3.05, 29.2, STEEL, 'bfc4c3')
    block(-11.2, -7.9, 3.15, 6.5, 26.6, 'aeb0ab')
    block(-15, -13.9, -1.9, -.1, 26.5, STEEL)
    block(-14.8, -13.3, -3.7, -2.1, 26.6, STEEL)
    # The measured guardrail stops partway along the Natoma side.
    path = [(6.9, -6.35, 26.65), (13.6, -6.35, 26.65), (13.6, 6.2, 26.65)]
    m.rail(path, .035, STEEL, 3)
    if m.detail:
        m.rail([(x, y, z-.5) for x, y, z in path], .022, STEEL, 3)
        for x, y in [(6.9+i*1.675, -6.35) for i in range(5)]+[(13.6, -4.26+i*2.09) for i in range(6)]:
            m.beam((x, y, 25.3), (x, y, 26.65), .03, STEEL, 3)
        block(-8.1, -7.2, -.7, .2, 26.5, STEEL)
        block(-12.6, -11.8, 1.6, 3, 26.2, STEEL)
        block(12, 13.1, 0, 1.2, 26, 'b0b3b0')
        for x, y, z in ((-9.5, 4.4, 28.5), (-9.5, 5.9, 28.5), (-9.5, .3, 29.2), (-9.5, 2, 29.2),
                        (-14.05, -2.9, 26.6), (-14.45, -1, 26.5)):
            m.column(x, y, z, .5, .07, metal('6e7678'), 10)
        door = m.wall((4.5, 1.8), (7.9, 1.8))
        door.panel(2.6, 25.5, .95, 2.05, '6f7473', .03)
        for x, y in ((-5, -3.5), (-1.5, 5.2), (3, -2.8), (9.8, 3.6), (10.4, -3)):
            m.column(x, y, 25, .11, 1.1, STEEL, 6)


def build(m):
    front, natoma = m.wall((X1, Y0), (X1, Y1)), m.wall((X0, Y0), (X1, Y0))
    ground(m, front, natoma)
    upper(m, front, 0, STREET)
    upper(m, natoma, 1, NATOMA)
    # Corbelled brick courses below the second and third floors.
    for z in (5.0, 9.0):
        band(m, z, z+.2, .02, .12, BELT)
        band(m, z+.2, z+.5, .2, .26, PIER, top=BELT)
        if m.detail:
            under(m, z+.2, .1, .2, SILL)
    crown(m, front, natoma)
    fire_escape(m, natoma)
    party(m)
    rooftop(m)
