"""San Francisco City Hall. Local metres, +x north along Van Ness, +y west.

The plan, roof levels and dome profile follow public lidar returns. Bay
counts follow photographs. Column sizes and ornament are estimates.
See source.json.
"""
from math import cos, pi, sin, tau
from art import ashlar, brass, circle, glass, lit, lit_stone, metal, rectangle, standing_seam, window

PLACE = {'name': 'San Francisco City Hall',
 'at': [-122.41924033, 37.77927574],
 'angle': 99.232,
 'group': 'attraction',
 'order': 5,
 'view': [0, 0, 34.0, 17.45, 56, -67],
 'detail': 54,
 'replace': [[[60.11, -44.95], [60.42, -43.02], [63.38, -41.27], [63.49, -23.69], [61.66, -23.54],
              [61.88, 19.82], [63.68, 19.9], [63.62, 38.0], [60.21, 39.33], [60.18, 41.62],
              [58.31, 41.65], [58.31, 42.46], [48.01, 42.52], [48.0, 41.63], [15.5, 41.73],
              [15.53, 43.47], [14.44, 43.44], [12.23, 46.06], [12.22, 49.09], [-12.28, 49.07],
              [-12.8, 44.74], [-15.48, 43.42], [-15.48, 41.82], [-58.39, 42.7], [-58.39, 41.94],
              [-60.18, 41.94], [-60.23, 40.48], [-62.23, 38.51], [-63.62, 38.49], [-63.68, 20.5],
              [-62.18, 20.43], [-62.01, -22.8], [-63.65, -22.88], [-63.68, -41.35], [-60.41, -43.16],
              [-60.33, -44.62], [-15.69, -44.8], [-15.7, -46.26], [-12.44, -46.29], [-12.44, -49.02],
              [7.96, -49.08], [12.15, -49.09], [12.15, -46.45], [15.16, -46.47], [15.17, -44.87]]]}

X, Y = -.3, -1.7          # dome axis and centre of the symmetrical plan
STONE = ashlar('dcd8cd')
BASE = ashlar('cfcbc0')
TRIM = 'e4e0d6'
COURT = 'cdb98f'
ROOF = '99968e'
COPPER = standing_seam('74998f')
LEAD = '838990'
GOLD = brass('d9ac50')
GILT = 'c39a45'              # unlit gilding for the balcony rails
DARK = '4b545b'


def mirrored(quarter):
    """A closed counterclockwise ring from its first quadrant."""
    q = list(quarter)
    ring = q + [(-x, y) for x, y in q[::-1]] + [(-x, -y) for x, y in q] + [(x, -y) for x, y in q[::-1]]
    return [(X+x, Y+y) for x, y in ring]


def pane(key, tint=DARK):
    """The same few occupied rooms at both levels of detail."""
    return window('7a6f5c') if (key*37 + key//5*11) % 17 < 4 else glass(tint)


def build(m):
    fine = m.detail
    core = rectangle(X, Y, 118, 80)      # inside every wall, outside the courts

    def band(ring, z, top, tint, cap=None, under=False):
        m.sides(ring, z, ring, top, tint)
        m.cap(ring, top, cap or tint, holes=[core])
        if under:
            m.cap(ring, z, tint, holes=[core])

    def facing(points, out, tint):
        a, b, c = points[:3]
        u, v = [q-p for p, q in zip(a, b)], [q-p for p, q in zip(a, c)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        p = points if sum(i*j for i, j in zip(n, out)) > 0 else points[::-1]
        for i in range(1, len(p)-1):
            m.tri(p[0], p[i], p[i+1], tint)

    def gable(x, half, y0, y1, z, rise, roof, front):
        """Pitched roof with its pediment at y1 and its ridge along y."""
        s = 1 if y1 > y0 else -1
        for k in (-1, 1):
            facing([(x+k*half, y0, z), (x+k*half, y1, z), (x, y1, z+rise), (x, y0, z+rise)], (k, 0, 3), roof)
        facing([(x-half, y1, z), (x+half, y1, z), (x, y1, z+rise)], (0, s, 0), front)

    def shaft(x, y, z, top, r):
        m.column(x, y, z, r, top-z, TRIM, 9 if fine else 5 if r > .9 else 4, upper=r*.86, cap=False)
        if fine:
            m.box(x, y, z, r*2.5, r*2.5, .35, TRIM, bottom=False)
            m.box(x, y, top-.45, r*2.4, r*2.4, .45, TRIM, top=False)

    # Rusticated base, colonnade wall, entablature and attic.
    end, face = 61.2, 42.7
    base = mirrored([(end, 20.8), (62.3, 20.8), (62.3, 38.9), (60, 38.9), (60, 42.4),
                     (58.8, 42.4), (58.8, 43.6), (47.8, 43.6), (47.8, face)])
    upper = mirrored([(end, 38.9), (60, 38.9), (60, 42.4), (58.8, 42.4), (58.8, 42), (47.8, 42), (47.8, 41.1)])
    cornice = mirrored([(62.2, 19.9), (63.4, 19.9), (63.4, 39.9), (61, 39.9), (61, 43.4),
                        (59.8, 43.4), (59.8, 44.6), (46.8, 44.6), (46.8, 43.7)])
    attic = mirrored([(60.8, 21), (61.4, 21), (61.4, 39.2), (59.5, 39.2), (59.5, 41.2)])
    band(base, -3, 7.1, BASE)
    if fine:
        lip = mirrored([(x+.25, y+.25) for x, y in
                        [(end, 20.55), (62.3, 20.55), (62.3, 38.9), (60, 38.9), (60, 42.4),
                         (58.8, 42.4), (58.8, 43.6), (47.3, 43.6), (47.3, face)]])
        band(lip, 7.1, 7.6, TRIM)
    else:
        band(base, 7.1, 7.6, TRIM)
    m.sides(upper, 7.6, upper, 16.8, STONE)
    band(base, 16.8, 19.1, STONE, under=True)
    band(cornice, 19.1, 19.8, TRIM, under=True)
    m.sides(attic, 19.8, attic, 23.9, STONE)

    # Flat roof around two open light courts.
    courts = [(28.2, 15.6), (-29.3, 16.6)]
    cy, cd = -1.9, 37
    m.cap(attic, 23.9, ROOF, holes=[rectangle(x, cy, w, cd) for x, w in courts])
    for i, (x, w) in enumerate(courts):
        ring = rectangle(x, cy, w, cd)
        rim = rectangle(x, cy, w+2.6, cd+2.6)
        m.sides(rim, 23.9, rim, 24.9, TRIM)
        m.cap(rim, 24.9, TRIM, holes=[ring])
        # Hipped glazing over the court, with a pale ridge.
        a, b = cd/2, cd/2-5
        eave = rectangle(x, cy, w, cd)
        r0, r1 = (x, cy-b, 12.1), (x, cy+b, 12.1)
        e = [(*p, 9.6) for p in eave]
        for q in ([e[0], e[1], r0], [e[1], e[2], r1, r0], [e[2], e[3], r1], [e[3], e[0], r0, r1]):
            facing(q, (0, 0, 1), COPPER)
        m.box(x, cy, 12, .9, 2*b, .35, TRIM, bottom=False)
        for j, wall in enumerate(m.walls(ring[::-1])):
            if (x > 0) == (wall.xy(wall.length/2)[0] < x) and wall.length > 30:
                continue                  # the rotunda closes this side
            m.quad(wall.pt(0, 9.4), wall.pt(wall.length, 9.4), wall.pt(wall.length, 24.9), wall.pt(0, 24.9), COURT)
            count = 8 if wall.length > 30 else 3
            for f, z in enumerate((13.4, 17.2, 21)):
                wall.row(count, z, 2.1, 1.35, lambda k: pane(400+97*i+31*j+11*f+k), .8)

    # Green roof margins rise from the attic and drop at an inner curb.
    for s in (-1, 1):
        def path(x, y, z):
            return [(X+s*a, Y+b, z) for a, b in ((15.4, -y), (x, -y), (x, y), (15.4, y))]
        low, high, foot = path(57.9, 38.5, 23.95), path(53.4, 33.8, 25.8), path(53.1, 33.5, 23.95)
        for k in range(3):
            facing([low[k], low[k+1], high[k+1], high[k]], (0, 0, 1), COPPER)
            mid = [(p+q)/2 for p, q in zip(high[k], high[k+1])]
            facing([high[k], high[k+1], foot[k+1], foot[k]], (X-mid[0] if k == 1 else 0, Y-mid[1] if k != 1 else 0, .1), TRIM)

    # Long fronts. Eight colonnade bays, then a corner pavilion.
    for sy in (-1, 1):
        for sx in (-1, 1):
            side = (sy+1) + (sx+1)//2
            def wall(x0, x1, y):
                a, b = (X+sx*x0, Y+sy*y), (X+sx*x1, Y+sy*y)
                return m.wall(a, b) if sx*sy < 0 else m.wall(b, a)
            lower, back, top = wall(16, 47.8, face), wall(16, 47.8, 41.1), wall(16, 47.8, 41.2)
            step = lower.length/8
            for i in range(8):
                s, key = step*(i+.5), side*53 + i*5
                lower.panel(s, 2.3, 1.5, 3.1, pane(key))
                back.panel(s, 8.4, 1.75, 3.1, pane(key+1))
                back.panel(s, 12.8, 1.75, 2.7, pane(key+2))
                top.panel(s, 21.6, 1.35, .95, glass(DARK))
                if i:
                    shaft(X+sx*(16+i*step), Y+sy*42, 7.6, 16.8, .62)
                if fine:
                    back.box(s, 11.75, 2.3, .3, .6, TRIM)
                    top.box(s, 20.3, 2.3, .4, .9, TRIM, .1)
            c = X+sx*53.3
            low, up = wall(47.8, 58.8, 43.6), wall(47.8, 58.8, 42)
            low.panel(5.5, 1.7, 1.9, 3.7, pane(side*53+44))
            up.panel(5.5, 8.4, 2.1, 3.4, pane(side*53+45))
            up.panel(5.5, 12.9, 2.1, 2.6, pane(side*53+46))
            for d in (-4.6, -2.7, 2.7, 4.6):
                shaft(c+d, Y+sy*42.85, 7.6, 16.8, .6)
            gable(c, 6.3, Y+sy*41, Y+sy*44.5, 19.82, 2.2, TRIM, STONE)
            if fine:
                m.box(c, Y+sy*43.95, 7.7, 6.6, .7, .9, GILT)

    # Grove and McAllister ends. A plain centre between columned corners.
    for sx in (-1, 1):
        def wall(y0, y1, x):
            a, b = (X+sx*x, Y+y0), (X+sx*x, Y+y1)
            return m.wall(a, b) if sx > 0 else m.wall(b, a)
        mid, top = wall(-20.8, 20.8, end), wall(-20.8, 20.8, 60.8)
        for i in range(10):
            s, key = mid.length*(i+.5)/10, 260 + (sx+1)*40 + i*5
            mid.panel(s, 2.3, 1.5, 3.1, pane(key))
            mid.panel(s, 8.4, 1.75, 3.6, pane(key+1))
            mid.panel(s, 13.2, 1.6, 2.4, pane(key+2))
            top.panel(s, 21.4, 1.35, 1.15, glass(DARK))
            if fine:
                mid.box(s, 12.25, 2.4, .5, .3, TRIM, .1)
                mid.box(s, 7.65, 2.5, .8, .65, TRIM, .25)
        for sy in (-1, 1):
            low, up, high = (wall(*sorted((sy*20.8, sy*38.9)), x) for x in (62.3, end, 61.4))
            for i in range(3):
                s, key = low.length*(i+.5)/3, 300 + (sx+1)*40 + (sy+1)*20 + i*5
                low.panel(s, 2.3, 1.5, 3.1, pane(key))
                up.panel(s, 8.4, 1.9, 3.3, pane(key+1))
                up.panel(s, 12.9, 1.9, 2.6, pane(key+2))
                high.panel(s, 21.4, 1.35, 1.15, glass(DARK))
            for i in range(4):
                shaft(X+sx*61.85, Y+sy*(21.9+i*5.3), 7.6, 16.8, .6)

    # Cross wings and the two porticoes. The west one stands farther out.
    for s, shoulder, tread, sill in ((1, 43.3, 2.1, 9.4), (-1, -45.6, 1.4, 8.6)):
        inner = Y+s*20
        mid, deep = (inner+shoulder)/2, abs(shoulder-inner)
        m.box(X, mid, -3, 30.6, deep, 28, STONE, bottom=False)
        m.box(X, mid+s*.4, 24.2, 32.2, deep+.8, .8, TRIM)
        m.box(X, mid, 25, 30.6, deep, .7, STONE, top=ROOF, bottom=False)
        front = s*48.3
        gable(X, 12.6, inner, front+s*.85, 25.15, 4.8, 'cfccc3', STONE)
        for k in (-1, 1):
            m.box(X+k*13.9, shoulder-s*2, 25.7, 2.9, 4, 1.2, STONE, bottom=False)
            m.box(X+k*14.9, mid-s*2, 25.7, .7, deep-4, 1, TRIM, bottom=False)
        depth = abs(front-shoulder)
        cy2 = (front+shoulder)/2
        m.box(X, cy2, -3, 25, depth, 11.4, BASE, bottom=False)
        m.box(X, cy2, 21.4, 25, depth, 2.9, STONE)
        m.box(X, cy2+s*.4, 24.3, 26.6, depth+.8, .85, TRIM)
        for x in (-11.4, -9, -3, 3, 9, 11.4):
            shaft(X+x, front-s*1.1, 8.4, 21.4, .95)
        door = m.wall((X+12.5, front), (X-12.5, front)) if s > 0 else m.wall((X-12.5, front), (X+12.5, front))
        rear = m.wall((X+12.5, shoulder), (X-12.5, shoulder)) if s > 0 else m.wall((X-12.5, shoulder), (X+12.5, shoulder))
        for i in range(3):
            t = 12.5 + (i-1)*6
            if s > 0:
                door.panel(t, tread, 2.9, 4.7, window('6b5638') if i == 1 else glass('3b3731'))
                rear.arch(t, 9, 3.3, 7.4, window('8b7f68') if i != 1 else glass('66706f'), n=8 if fine else 4)
            else:
                door.arch(t, tread, 3.1, 5.2, window('6b5638') if i == 1 else glass('3b3731'), n=8 if fine else 4)
                rear.panel(t, 9, 2, 3, pane(380+i))
                rear.panel(t, 13.2, 2, 2.7, pane(385+i))
            if fine:
                ring = [rear.pt(t+1.05*cos(a), 19.1+1.35*sin(a), .12) for a in (tau*j/12 for j in range(12))]
                m.rail(ring, .16, TRIM, 3, True)
        m.box(X, front+s*.55, 8.35, 19.4, 1.1, .3, TRIM)
        m.box(X, front+s*1.05, 8.6, 19.4, .12, .75, GILT)
        # Entrance steps between low stone cheeks.
        for i in range(5) if fine else (0, 3):
            m.box(X, front+s*(1.9+.45*i), -1, 21, 3.8+.9*i, 1+tread-i*tread/5, 'c9c5bb', bottom=False)
        for k in (-1, 1):
            m.box(X+k*11.3, front+s*2.7, -1, 1.7, 5.4, 1.6+tread, BASE, bottom=False)
        if fine:
            for x in (-10, 0, 10):
                m.beam((X+x, front-s*2.4, 26 if x else 29.8), (X+x, front-s*2.4, 36.2), .11, 'e8e8e4', 3)
            for i in range(11):
                m.box(X+(i-5)*2.25, front+s*.05, 22.3, 1, .22, 1.2, TRIM, top=False, bottom=False)
            # Raking cornices leave the sculptural field plain.
            for k in (-1, 1):
                m.beam((X+k*12.6, front+s*.9, 25.3), (X, front+s*.9, 30.1), .32, TRIM, 4)

    # Square rotunda base, thermal windows and the octagonal terrace.
    h = 20.7
    m.box(X, Y, 9.4, 2*h, 2*h, 20.5, STONE, bottom=False)
    q = 10.4
    octagon = [(X+a, Y+b) for a, b in ((h, -q), (h, q), (q, h), (-q, h), (-h, q), (-h, -q), (-q, -h), (q, -h))]
    inside = [(X+(a-X)*.93, Y+(b-Y)*.93) for a, b in octagon]
    m.sides(octagon, 29.9, octagon, 33.6, STONE)
    m.cap(octagon, 33.6, TRIM, holes=[inside])
    m.sides(inside[::-1], 32.3, inside[::-1], 33.6, STONE)
    m.cap(inside, 32.3, 'bdb9b0')
    for a, b in ((octagon[0], octagon[1]), (octagon[4], octagon[5])):
        w = m.wall(a, b)
        w.panel(q, 10, 2*q-.4, 10.8, COURT, .06)
        w.arch(q, 21.2, 12.6, 7.4, glass('56636b'), .1, 14 if fine else 6)
        for t in (-2.2, 2.2):
            w.box(q+t, 21.2, .75, .3, 6.9, TRIM, .15)
        for t in (-6, -2, 2, 6):
            w.panel(q+t, 15.6, 1.3, 2.3, pane(int(470+t)), .12)

    # Sixteen-bay drum. Columns stand half a bay off the main axes.
    n = 32 if fine else 16
    ph = pi/n
    def ring(z, r, h, tint, cap=None):
        m.column(X, Y, z, r, h, tint, n, cap=cap, phase=ph)
    ring(32.3, 17.5, 4, STONE, TRIM)
    ring(36.3, 17.1, 1.7, STONE, 'c9c5bb')
    ring(38, 14.4, 8.6, STONE, False)
    m.column(X, Y, 46.6, 15.7, 1.7, STONE, n, cap=False, phase=ph)
    ring(48.3, 16.1, .7, TRIM)
    ring(49, 14.2, 4.4, STONE, False)
    ring(53.4, 14.7, .8, TRIM)
    if fine:
        m.cap(circle(X, Y, 15.7, n, ph), 46.6, TRIM, holes=[circle(X, Y, 14.4, n, ph)])
    for i in range(16):
        a = tau*(i+.5)/16
        c, s = cos(a), sin(a)
        m.box(X+16.25*c, Y+16.25*s, 38, 1.9, 1.7, 1, STONE, a, bottom=False)
        m.column(X+16.3*c, Y+16.3*s, 39, .72, 7.6, lit_stone('e6e1d5'), 8 if fine else 5, upper=.62, cap=False)
        m.box(X+16.1*c, Y+16.1*s, 46.6, 3.2, 1.8, 2.5, TRIM, a)
        if fine:
            m.lathe(X+16.7*c, Y+16.7*s, [(.55, 49.1), (.4, 50.4), (.72, 51.7), (.25, 52.9), (0, 53.5)], STONE, 6)
            m.lathe(X+14.3*c, Y+14.3*s, [(.36, 54.2), (.42, 55), (0, 56.4)], TRIM, 5)
            m.box(X+14.25*c, Y+14.25*s, 49, .7, 1.5, 4.4, TRIM, a, top=False, bottom=False)
        # The window bay between this pair of columns.
        b = tau*i/16
        t, o = (-sin(b), cos(b)), (cos(b), sin(b))
        def at(u, z, d):
            return (X+d*o[0]+u*t[0], Y+d*o[1]+u*t[1], z)
        d = 14.5
        m.quad(at(-1.15, 39.7, d), at(1.15, 39.7, d), at(1.15, 44.2, d), at(-1.15, 44.2, d),
               window('6f604b') if i % 5 == 1 else glass('444a4d'))
        if fine:
            m.box(X+14.5*o[0], Y+14.5*o[1], 44.4, .7, 3.2, .35, TRIM, b)
            m.tri(at(-1.7, 44.76, 14.8), at(1.7, 44.76, 14.8), at(0, 45.75, 14.8), TRIM)
            for u in (-1.4, 1.4):
                m.box(*at(u, 0, 14.45)[:2], 39.2, .4, .4, 5.2, TRIM, b, bottom=False)
            m.box(X+16.7*o[0], Y+16.7*o[1], 38.75, .35, 4.7, .25, TRIM, b)
            for u in (-1.8, -.9, 0, .9, 1.8):
                m.box(*at(u, 0, 16.7)[:2], 38, .22, .3, .75, TRIM, b, top=False, bottom=False)

    # Lead dome through the measured profile, with gilded ribs.
    dome = [(13.6, 54.2), (13.4, 56.1), (12.95, 58), (12.25, 60.1), (11.2, 62.7),
            (10, 64.4), (8.5, 66), (7, 67.2), (5.6, 68)]
    m.lathe(X, Y, dome if fine else dome[::2], LEAD, n if fine else 24)
    curve = dome if fine else dome[::2]
    for i in range(16):
        a = tau*(i+.5)/16
        for off in (-.026, .026) if fine else (0,):
            wide = .008 if fine else .014
            def on(r, z, side):
                t = a+off+side*wide
                return (X+(r+.09)*cos(t), Y+(r+.09)*sin(t), z+.05)
            for low, high in zip(curve, curve[1:]):
                m.quad(on(*low, -1), on(*low, 1), on(*high, 1), on(*high, -1), GOLD)
        if fine:
            b = tau*i/16
            m.ellipsoid(X+10.05*cos(b), Y+10.05*sin(b), 64.2, .3, .62, .95, GOLD, 6, 4, b)
    if fine:
        m.edge(circle(X, Y, 13.62, n), 54.75, .14, GOLD, 3)

    # Open lantern and tapering spire.
    k = 16 if fine else 8
    m.column(X, Y, 68, 5.7, .6, LEAD, k)
    m.column(X, Y, 68.6, 3.9, 2.4, LEAD, k, upper=3.6)
    m.column(X, Y, 71, 1.7, 6, lit('ffd48a'), 8, cap=False)
    m.column(X, Y, 77, 3.4, .7, GOLD, k)
    m.column(X, Y, 77.7, 2.4, 2.4, LEAD, 8, upper=1.6)
    m.column(X, Y, 80.1, 1.5, 3, GOLD, 8, upper=1.05)
    m.column(X, Y, 83.1, 1, 5.5, LEAD, 8, upper=.38)
    m.column(X, Y, 88.6, .5, 3.4, GOLD, 6, upper=.1)
    for i in range(8):
        a = tau*(i+.5)/8
        c, s = cos(a), sin(a)
        m.column(X+2.85*c, Y+2.85*s, 71, .33, 6, GOLD, 6 if fine else 4, cap=False)
        if fine:
            m.lathe(X+3.05*c, Y+3.05*s, [(.3, 77.7), (.36, 78.6), (0, 79.8)], GOLD, 5)
            m.lathe(X+4.5*c, Y+4.5*s, [(.32, 68.6), (.42, 70.2), (0, 72)], GOLD, 5)
    if fine:
        rail = circle(X, Y, 5.45, 16)
        m.edge(rail, 69.8, .09, '30363c', 3)
        m.edge(rail, 69.2, .06, '30363c', 3)
        for x, y in rail:
            m.beam((x, y, 68.6), (x, y, 70), .08, '30363c', 3)

    # Roof plant and the southern solar array, placed from survey returns
    # and checked against the overhead photograph.
    if fine:
        for x in (-45, -33.5, -25, 25, 33):
            m.box(x, 28.3, 23.9, 1.9, 5, 2, 'c4c2bb', bottom=False)
        for x, y in ((-41, 22.5), (41, 22.5), (-41, -25.5), (41, -25.5)):
            m.box(x, y, 23.9, 4, 2.6, 1.3, 'b5b3ad', bottom=False)
        for i in range(5):
            m.box(-41.3-2*i, -2.5, 24.1, 1.35, 36 if i else 28, .22, glass('34465e'), bottom=False)
        for i in range(4):
            m.box(-27.5, -23.6-1.9*i, 24.1, 15, 1.25, .22, glass('34465e'), bottom=False)
