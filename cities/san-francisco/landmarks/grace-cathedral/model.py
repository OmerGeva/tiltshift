"""Grace Cathedral. Local measurements in metres. See source.json.

The +X axis follows the nave toward the Taylor Street front. Heights are read
from USGS laser returns relative to the map ground at `at`.
"""
from math import atan2, cos, pi, sin

from art import (Wall, brass, circle, edges, glass, lit, pavers, rectangle,
                 standing_seam, washed)

PLACE = {
    'name': 'Grace Cathedral',
    'at': [-122.4135482, 37.79193191],
    'angle': 9.164,
    'group': 'attraction',
    'order': 18,
    'view': [2, -10, 25, 17.86, 57, 292],
    'detail': 54,
    # DataSF footprint, turned into the nave axis.
    'replace': [[
        [6.96, 32.97], [3.8, 32.96], [3.85, 4.86], [-4.55, 4.83], [-3.75, 13.17],
        [-4.67, 14.15], [-6.03, 14.18], [-7.02, 12.39], [-15.57, 12.39], [-16.42, 14.16],
        [-17.7, 14.19], [-18.66, 12.23], [-36.8, 11.56], [-36.78, 20.26], [-45.68, 20.28],
        [-46.45, 2.73], [-30.11, 2.51], [-30.1, -0.81], [-36.0, -0.83], [-36.57, 0.67],
        [-42.66, -0.5], [-46.93, -5.57], [-47.09, -12.74], [-42.94, -17.59], [-40.77, -17.0],
        [-40.78, -21.34], [-44.37, -21.34], [-47.07, -24.24], [-47.07, -28.48], [-44.45, -31.37],
        [-23.16, -31.41], [-23.15, -30.26], [-18.12, -30.28], [-18.69, -32.08], [-17.78, -33.05],
        [-16.46, -33.08], [-15.48, -31.21], [-6.99, -31.22], [-6.09, -33.06], [-4.76, -33.11],
        [-3.74, -30.85], [-4.57, -29.97], [-4.56, -23.36], [39.23, -23.21], [39.23, -25.06],
        [47.11, -25.05], [47.11, -16.85], [45.84, -16.84], [45.84, -15.35], [52.15, -15.34],
        [52.14, -12.35], [51.28, -12.35], [52.08, -3.81], [45.8, -3.83], [45.8, -1.55],
        [47.31, -1.53], [47.27, 6.28], [39.38, 6.24], [39.37, 4.97], [7.02, 4.87]]],
}

C = -9.8                      # nave centreline
FOOT = -7                     # below the lowest surrounding street
EAVE, RIDGE = 25.8, 36.0
BAYS = [-3.8, 2.5, 9.6, 17, 24.3, 31.4, 38.8]
CHOIR = [-36.1, -29.7, -23.2, -17.8]

# The walls are bush-hammered concrete, so keep them free of block joints.
STONE = 'cabfa8'
SHADE = 'aea38d'              # recessed concrete
TRIM = 'dacfba'
LEAD = standing_seam('77706c')
FLAT = 'a9a497'
PANE = glass('35465a')
DARK = '39373a'
SPIRE = '4a5254'
STEP = pavers('c6c0b3')


def build(m):
    detail = m.detail

    def fan(points, tint):
        for i in range(1, len(points)-1):
            m.tri(points[0], points[i], points[i+1], tint)

    def lancet(w, s, z, width, h, tint, out=.06):
        """A pointed opening. `h` includes the arch."""
        r = width/2
        spring = z+h-.866*width
        fan([w.pt(s+a, b, out) for a, b in (
            (-r, z), (r, z), (r, spring), (.732*r, spring+.5*width), (0, z+h),
            (-.732*r, spring+.5*width), (-r, spring))], tint)

    def disc(w, s, z, r, tint, out, n=12):
        fan([w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)], tint)

    def tracery(w, s, z, width, h, light=None):
        """Stone reveal, two lights and a round eye above."""
        lancet(w, s, z-.35, width+.8, h+.75, SHADE, .05)
        lancet(w, s, z, width, h, PANE, .1)
        if detail:
            spring = z+h-.866*width
            w.box(s, z, .22, .22, spring-z+.1, TRIM, .12)
            disc(w, s, spring+.27*width, .3*width, TRIM, .15, 10)
            if not light:
                disc(w, s, spring+.27*width, .21*width, PANE, .19, 8)
        if light:
            disc(w, s, z+h-.596*width, .21*width, light, .19, 8)

    def pier(w, s, width, stages, z=FOOT):
        """Buttress on a wall with sloped weatherings. Stages are (projection, top)."""
        a, b = s-width/2, s+width/2
        for out, top in stages:
            back = top+out*1.1
            p, q = w.pt(a, z, out), w.pt(b, z, out)
            u, v = w.pt(b, top, out), w.pt(a, top, out)
            m.quad(p, q, u, v, STONE)
            m.quad(v, u, w.pt(b, back), w.pt(a, back), TRIM)
            m.quad(w.pt(a, z), p, v, w.pt(a, back), STONE)
            m.quad(q, w.pt(b, z), w.pt(b, back), u, STONE)
            z = top

    def gable_x(x0, x1, y, half, z, top, tint, ends=None, hip=(0, 0)):
        """Ridge along X. Hips pull the ridge in from each end."""
        a, b, c, d = (x0, y-half, z), (x1, y-half, z), (x1, y+half, z), (x0, y+half, z)
        e, f = (x0+hip[0], y, top), (x1-hip[1], y, top)
        m.quad(a, b, f, e, tint)
        m.quad(c, d, e, f, tint)
        m.tri(b, c, f, tint if hip[1] else ends or tint)
        m.tri(d, a, e, tint if hip[0] else ends or tint)

    def gable_y(x, half, y0, y1, z, top, tint, ends=None, hip=(0, 0)):
        a, b, c, d = (x-half, y0, z), (x+half, y0, z), (x+half, y1, z), (x-half, y1, z)
        e, f = (x, y0+hip[0], top), (x, y1-hip[1], top)
        m.quad(b, c, f, e, tint)
        m.quad(d, a, e, f, tint)
        m.tri(a, b, e, tint if hip[0] else ends or tint)
        m.tri(c, d, f, tint if hip[1] else ends or tint)

    def block(x0, x1, y0, y1, top, tint=STONE, cap=FLAT, z=FOOT):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)

    # ---- Nave, choir and the three sided apse under one lead roof.
    apse = [(-36, C-8.4), (-36, C+8.4), (-41.9, C+7.6), (-45.4, C+3.1),
            (-45.4, C-3.1), (-41.9, C-7.6)]
    body = [apse[4], apse[5], apse[0], (47.6, C-8.4), (47.6, C+8.4), apse[1], apse[2], apse[3]]
    m.prism(body, FOOT, EAVE, STONE, cap=FLAT)
    base = [(-43.7, C-2.5), (-41, C-6.2), (-35.8, C-6.9), (46.6, C-6.9),
            (46.6, C+6.9), (-35.8, C+6.9), (-41, C+6.2), (-43.7, C+2.5)]
    m.sides(base, EAVE, base, 27, SHADE)
    ridge = (-36.6, C, RIDGE), (46.6, C, RIDGE)
    low = [(*p, 27) for p in base]
    m.quad(low[2], low[3], ridge[1], ridge[0], LEAD)
    m.quad(low[4], low[5], ridge[0], ridge[1], LEAD)
    for i in (5, 6, 7, 0, 1):
        m.tri(low[i], low[(i+1) % 8], ridge[0], LEAD)

    # Clerestory, choir and apse windows between stepped buttresses.
    south = Wall(m, (-60, C-8.4), (60, C-8.4))
    north = Wall(m, (60, C+8.4), (-60, C+8.4))
    at_south, at_north = (lambda x: x+60), (lambda x: 60-x)
    for w, at, side in ((south, at_south, 0), (north, at_north, 1)):
        for i, (a, b) in enumerate(zip(BAYS, BAYS[1:])):
            mid = at((a+b)/2)
            lancet(w, mid, 19.1, 1.5, 4.9, PANE, .06)
            if detail:
                lancet(w, mid, 18.7, 2.2, 5.8, SHADE, .035)
                w.box(mid, 24.9, 6.2, .3, .45, TRIM, .1)
            if i:
                pier(w, at(a), 1, [(.9, 24.6)], 17)
                w.box(at(a), EAVE-.3, .95, .9, 1.3, TRIM, -.25)
        for i, (a, b) in enumerate(zip(CHOIR, CHOIR[1:])):
            z = 16.4 if i == 1 and side else 13
            tracery(w, at((a+b)/2), z, 2.9 if i < 2 else 2.2, 24-z,
                    lit('566691') if (i+side) % 3 == 0 else None)
            pier(w, at(a), 1.1, [(1.3, 17), (.9, 24.4)], 7)
            w.box(at(a), EAVE-.3, 1, .9, 1.3, TRIM, -.25)
            if detail:
                w.box(at((a+b)/2), 24.9, b-a-1.1, .3, .45, TRIM, .1)
    for k, i in enumerate((1, 2, 3, 4, 5)):
        w = Wall(m, apse[i], apse[(i+1) % 6])
        tracery(w, w.length/2, 9.4, 3.1 if i in (2, 3, 4) else 2.6, 14.6,
                lit('705f88') if k == 2 else None)
        if detail:
            w.box(w.length/2, 24.9, w.length-1, .3, .45, TRIM, .1)
    for x, y in apse[2:]:
        a = atan2(y-C, x+36.5)
        px, py = x+cos(a)*.7, y+sin(a)*.7
        m.box(px, py, FOOT, 2.6, 1.1, 24, STONE, a)
        m.box(px-cos(a)*.35, py-sin(a)*.35, 17, 1.7, 1, 9.9, STONE, a, TRIM)
    # Low ambulatory roof between the apse piers.
    outer = [(-36, C+10), (-42.6, C+9.2), (-47.2, C+3.7), (-47.2, C-3.7), (-42.6, C-9.2), (-36, C-10)]
    inner = [apse[1], apse[2], apse[3], apse[4], apse[5], apse[0]]
    for (a, b), (c, d) in list(zip(edges(outer), edges(inner)))[:5]:
        m.quad((*a, FOOT), (*b, FOOT), (*b, 6.6), (*a, 6.6), STONE)
        m.quad((*a, 6.6), (*b, 6.6), (*d, 8), (*c, 8), LEAD)

    # ---- Aisles, their parapets and the tall blind arches along the street.
    for sign in (-1, 1):
        y0, y1 = C+sign*8.4, C+sign*14.2
        ring = [(-3.9, min(y0, y1)), (39.5, min(y0, y1)), (39.5, max(y0, y1)), (-3.9, max(y0, y1))]
        m.sides(ring, FOOT, ring, 16.8, STONE)
        hi, lo = [(-3.9, y0, 17.6), (39.5, y0, 17.6)], [(-3.9, y1, 16.8), (39.5, y1, 16.8)]
        if sign < 0:
            m.quad(lo[0], lo[1], hi[1], hi[0], FLAT)
        else:
            m.quad(hi[0], hi[1], lo[1], lo[0], FLAT)
        block(-3.9, 39.5, y1-.25, y1+.25, 17.9, TRIM, TRIM, 16)
        w = (Wall(m, (-60, y1), (60, y1)) if sign < 0 else Wall(m, (60, y1), (-60, y1)))
        at = at_south if sign < 0 else at_north
        for i, (a, b) in enumerate(zip(BAYS, BAYS[1:])):
            mid = at((a+b)/2)
            lancet(w, mid, -1.2, 5, 15.8, SHADE, .05)
            lancet(w, mid, 2, 1.9, 8.8, PANE, .1)
            if detail:
                disc(w, mid, 12, .95, PANE, .1, 8)
                for k in range(-3, 4):
                    w.panel(mid+k*.8, 16.75, .4, .75, DARK, .29)
            if i:
                pier(w, at(a), 1.15, [(1.7, 6), (1.15, 13.2)])
                w.box(at(a), 14, .8, .7, 4.6, TRIM, .2)

    # Raised rooftop array on the south aisle.
    q = [(9.6, -22.6, 17.65), (24.5, -22.6, 17.65), (24.5, -19.8, 18.1), (9.6, -19.8, 18.1)]
    m.quad(*q, '4c5763')
    m.quad((9.6, -22.6, 16.9), (24.5, -22.6, 16.9), q[1], q[0], SHADE)
    m.quad((24.5, -22.6, 16.9), (24.5, -19.8, 17.3), q[2], q[1], SHADE)
    m.quad((9.6, -19.8, 17.3), (9.6, -22.6, 16.9), q[0], q[3], SHADE)
    if detail:
        for i in range(1, 9):
            x = 9.6+i*14.9/9
            m.quad((x-.07, -22.6, 17.7), (x+.07, -22.6, 17.7), (x+.07, -19.8, 18.15), (x-.07, -19.8, 18.15), 'b9bab6')

    # ---- Transepts. The south end faces California Street.
    X = -11
    for y0, y1, sign in ((-32.4, C-7, -1), (C+7, 12.4, 1)):
        block(-17.8, -4, y0, y1, EAVE)
        end = y0 if sign < 0 else y1
        a, b = sorted((end-sign*1.3, C))
        m.quad((X+5.9, a, 26.5), (X+5.9, b, 26.5), (X, b, 34), (X, a, 34), LEAD)
        m.quad((X-5.9, b, 26.5), (X-5.9, a, 26.5), (X, a, 34), (X, b, 34), LEAD)
        # End gable behind an open gallery, between octagonal turrets.
        g = sorted((end-sign*1.7, end-sign*1.1))
        for y, order in ((g[0], 1), (g[1], -1)):
            m.tri(*[(X-6.7, y, 25.8), (X+6.7, y, 25.8), (X, y, 34.7)][::order], STONE)
        for s in (-1, 1):
            q = [(X+s*6.7, g[0], 25.8), (X+s*6.7, g[1], 25.8), (X, g[1], 34.7), (X, g[0], 34.7)]
            m.quad(*q[::s], TRIM)
        block(-16.5, -5.5, *sorted((end-sign*.5, end+sign*.1)), 28.7, TRIM, TRIM, 25)
        for x in (-16.9, -5):
            m.column(x, end, FOOT, 1.5, 31, STONE, 8, cap=TRIM, phase=pi/8)
            m.column(x, end, 24, 1.2, 6.6, STONE, 8, cap=False, phase=pi/8)
            m.column(x, end, 30.6, 1.4, 2.7, TRIM, 8, 0, phase=pi/8)
        w = Wall(m, (-17.8, end), (-4, end)) if sign < 0 else Wall(m, (-4, end), (-17.8, end))
        mid = w.length/2
        lancet(w, mid, 11.2, 9.6, 13.6, SHADE, .05)
        disc(w, mid, 18.6, 3.9, PANE, .1, 16)
        for i in range(7):
            r, t = (0, 0) if i == 6 else (2.55, pi*i/3+pi/6)
            p = mid+r*cos(t), 18.6+r*sin(t)
            glow = i in (1, 4, 6)
            if detail:
                disc(w, *p, 1.22, TRIM, .15, 10)
            if detail or glow:
                disc(w, *p, .84, lit('6c679c') if glow else PANE, .2, 8)
        if detail:
            for i in range(8):
                lancet(w, mid-4.2+i*1.2, 26, .7, 2.1, DARK, .16)
            for i in range(5):
                lancet(w, mid-3.2+i*1.6, 11.7, 1.1, 3.1, PANE, .1)
        if sign < 0:
            # California Street porch.
            block(-16.2, -5.4, -34.6, -32, 9.5, STONE, TRIM)
            p = Wall(m, (-16.2, -34.6), (-5.4, -34.6))
            lancet(p, 5.4, -3.6, 6, 10.6, TRIM, .06)
            lancet(p, 5.4, -3.6, 4.6, 9.4, DARK, .12)
        for x, w in ((-17.8, Wall(m, (-17.8, 40), (-17.8, -60))), (-4, Wall(m, (-4, -60), (-4, 40)))):
            at = (lambda y: 40-y) if x < -10 else (lambda y: y+60)
            for y in ((-28, -21.3) if sign < 0 else (1.8, 8.4)):
                lancet(w, at(y), 17.6, 2.1, 6.4, SHADE, .05)
                lancet(w, at(y), 18, 1.4, 5.5, PANE, .1)
                if x > -10 and abs(y-C) > 15:
                    lancet(w, at(y), -1, 4, 12.5, SHADE, .05)
                    lancet(w, at(y), 2, 1.7, 7.6, PANE, .1)
            y = -24.6 if sign < 0 else 5
            pier(w, at(y), 1, [(.9, 24)], 9)
            w.box(at(y), EAVE-.3, .95, .9, 1.3, TRIM, -.25)

    # ---- Fleche over the crossing, 72 m above the map ground with its cross.
    def octagon(z, r, h, r2, tint, cap=False):
        m.column(X, C, z, r, h, tint, 8, r2, cap, pi/8)
    drum = washed('6f6a57')      # softly uplit at night
    octagon(31, 2.5, 9.2, 2.05, drum, DARK)
    octagon(40.2, 2.35, .5, 2.35, SPIRE, SPIRE)
    for x, y in circle(X, C, 1.85, 8, pi/8):
        m.box(x, y, 40.6, .5, .5, 5.2, SPIRE, atan2(y-C, x-X), bottom=False)
    octagon(40.6, .5, 5, .5, DARK)
    octagon(45.4, 2.2, .7, 2.2, SPIRE, SPIRE)
    octagon(46.1, 1.35, 3.6, 1.15, SPIRE)
    octagon(49.7, 1.15, 18.6, .16, SPIRE)
    gold = brass('c9a85a')
    m.box(X, C, 68.2, .22, .22, 3.9, gold)
    m.box(X, C, 70.3, .2, 2.2, .24, gold)
    if detail:
        for x, y in circle(X, C, 2.1, 8, pi/8):
            m.column(x, y, 45.4, .24, 2.8, SPIRE, 4, 0)
            a = atan2(y-C, x-X)
            m.box(x+.55*cos(a), y+.55*sin(a), 45.2, 1.3, .22, .24, SPIRE, a)
        for i in range(10):
            z = 50.6+i*1.65
            r = 1.15-(z-49.7)*.0532+.1
            for x, y in circle(X, C, r, 4, pi/8+(i % 2)*pi/4):
                m.box(x, y, z, .3, .3, .3, SPIRE, pi/8, bottom=False)
        ring = circle(X, C, 2.5, 8, pi/8)
        top = circle(X, C, 2.05, 8, pi/8)
        for (a, b), (c, d) in zip(edges(ring), edges(top)):
            # Pale lozenge on each lead panel, set just off the sloping face.
            def face(u, z):
                t = (z-31)/9.2
                p = [(a[k]+(c[k]-a[k])*t)*(1-u)+(b[k]+(d[k]-b[k])*t)*u for k in (0, 1)]
                return X+(p[0]-X)*1.03, C+(p[1]-C)*1.03, z
            m.quad(face(.5, 36.9), face(.85, 38.2), face(.5, 39.5), face(.15, 38.2), washed('a39c80'))

    # ---- Twin bell towers with open belfries.
    for y, inner in ((-21.8, 1), (2.1, -1)):
        x, h = 43.6, 4.4
        ring = rectangle(x, y, 2*h, 2*h)
        m.sides(ring, FOOT, ring, 30, STONE)
        m.cap(ring, 30, DARK)
        for u in (-1, 1):
            for v in (-1, 1):
                m.box(x+u*3.45, y+v*3.45, 30, 1.9, 1.9, 9, STONE, bottom=False)
        m.box(x, y, 38.9, 2*h, 2*h, 2.1, STONE)
        m.box(x, y, 41, 2*h+.5, 2*h+.5, .35, TRIM)
        m.box(x, y, 41.35, 2*h+.1, 2*h+.1, 1.35, STONE, top=FLAT, bottom=False)
        m.column(x, y, 42.7, 4.1, 1.8, SHADE, 4, 4.1, False, pi/4)
        m.column(x, y, 44.5, 4.4, .9, LEAD, 4, 0, phase=pi/4)
        # Stair turret at the corner beside the rose window.
        m.column(x+4, y+inner*4.1, FOOT, 1.45, 49.4, STONE, 8, cap=False, phase=pi/8)
        m.column(x+4, y+inner*4.1, 42.4, 1.6, 1.2, TRIM, 8, cap=TRIM, phase=pi/8)
        for i, w in enumerate(m.walls(ring)):
            # Walls run south, east, north, west.
            hidden = i == (2 if inner > 0 else 0)
            w.box(4.4, 30, .75, .8, 8.9, STONE, -.45)
            for s in (2.95, 5.85):
                # Pointed heads fill the corners of each tall opening.
                for k in (-1, 1):
                    q = [(s+k*1.05, 36.6), (s+k*1.05, 38.95), (s, 38.95), (s+k*.75, 37.9)]
                    fan([w.pt(a, b, -.02) for a, b in q[::k]], STONE)
                if detail:
                    lancet(w, s, 27.4, 1.1, 2.3, DARK, .05)
            if detail:
                w.box(4.4, 26.6, 8.9, .25, .4, TRIM, .1)
                for k in range(7):
                    w.panel(1.6+k*.93, 41.55, .5, .85, DARK, .1)
            if i == 3:
                continue
            for s in (2.75, 6.05):
                if not hidden:
                    lancet(w, s, 18.6, 2.3, 7.4, SHADE, .05)
            if not hidden:
                w.box(4.4, 16.5, 6.6, .55, 1.5, TRIM, .25)
                w.box(4.4, 6.9, 6.6, .3, .35, TRIM, .1)
                if detail:
                    for k in range(6):
                        w.panel(1.9+k, 16.85, .55, .75, DARK, .55)
                for s in (.65, 8.15):
                    corner = (i == 1 and (s > 4.4) == (inner > 0))
                    if not corner:
                        pier(w, s, 1.3, [(1.7, 8.5), (1.1, 19.5), (.55, 34)])
            if i == 1:
                lancet(w, 4.4, -1.8, 3.6, 6.4, TRIM, .06)
                lancet(w, 4.4, -1.8, 1.9, 4.2, DARK, .12)
            if i == 0 and inner > 0 and detail:
                # South clock has marks set directly in the concrete.
                for k in range(12):
                    t = pi*k/6
                    m.beam(w.pt(4.4+.95*sin(t), 12.6+.95*cos(t), .08),
                           w.pt(4.4+1.35*sin(t), 12.6+1.35*cos(t), .08), .07, DARK, 3)
                m.beam(w.pt(4.4, 12.6, .1), w.pt(5, 13, .1), .06, DARK, 3)
                m.beam(w.pt(4.4, 12.6, .1), w.pt(3.5, 13.1, .1), .06, DARK, 3)

    # ---- Taylor Street front between the towers.
    block(46, 48.2, C-7.2, C+7.2, 25.9, STONE, TRIM)
    for x, order in ((47.3, 1), (46.5, -1)):
        m.tri(*[(x, C-7.2, 25.8), (x, C+7.2, 25.8), (x, C, 36.6)][::order], STONE)
    for s in (-1, 1):
        q = [(46.5, C+s*7.2, 25.8), (47.3, C+s*7.2, 25.8), (47.3, C, 36.6), (46.5, C, 36.6)]
        m.quad(*q[::-s], TRIM)
    front = Wall(m, (48.2, C-7.2), (48.2, C+7.2))
    mid = 7.2
    front.panel(mid, 14.6, 8.8, 8.3, SHADE, .05)
    disc(front, mid, 18.8, 3.95, TRIM, .1, 24)
    disc(front, mid, 18.8, 3.5, PANE, .15, 24)

    def petal(i):
        t = pi*i/6+pi/12
        return mid+2.72*cos(t), 18.8+2.72*sin(t)
    if detail:
        front.box(mid, 14, 11.4, .4, .45, TRIM, .15)
        front.box(mid, 25.5, 11.4, .4, .45, TRIM, .15)
        for i in range(12):
            t = pi*i/6
            a, b = (mid+.8*cos(t), 18.8+.8*sin(t)), (mid+2*cos(t), 18.8+2*sin(t))
            m.beam(front.pt(*a, .2), front.pt(*b, .2), .08, TRIM, 3)
            disc(front, *petal(i), .69, TRIM, .19, 8)
            if i % 4 != 1:
                disc(front, *petal(i), .46, PANE, .23, 6)
        disc(front, mid, 18.8, .85, TRIM, .22, 10)
    for i in (1, 5, 9):
        disc(front, *petal(i), .46, lit('64709f'), .23, 6)
    disc(front, mid, 18.8, .5, lit('8d7596'), .27, 8)
    for i in range(6):
        s = mid+(i-2.5)*1.65+(.25 if i > 2 else -.25)
        lancet(front, s, 23.05, 1, 2.2, DARK, .06)

    # Gabled porch and the gilded bronze doors behind it.
    lancet(front, mid, -1.8, 5, 8.4, SHADE, .06)
    front.panel(mid, -1.8, 2.5, 4.7, brass('a88a4c'), .14)
    front.panel(mid, -1.8, .1, 4.7, DARK, .17)
    for s in (-1, 1):
        a, b = sorted((C+s*2.5, C+s*5.6))
        block(48.2, 52, a, b, 5.6, STONE, FLAT)
        w = Wall(m, (52, a), (52, b))
        lancet(w, 1.55, -1.8, 1.2, 5.2, DARK, .06)
        for d in (2.75, 5.35):
            m.box(52, C+s*d, FOOT, .9, .7, 13, TRIM, bottom=False)
            m.column(52, C+s*d, 6, .55, 2.9, TRIM, 4, 0)
        # Gable roof, then the arched front as two mirrored strips.
        q = [(48.2, C+s*3.7, 5.4), (52.2, C+s*3.7, 5.4), (52.2, C, 13.2), (48.2, C, 13.2)]
        m.quad(*q[::-s], LEAD)
        arch = [(2.5, 2.6), (2.1, 4.6), (1.2, 6.2), (0, 7.2)]
        rake = [(3.7, 5.4), (3, 6.88), (1.6, 9.83), (0, 13.2)]
        for (p, u), (e, f) in zip(zip(arch, rake), zip(arch[1:], rake[1:])):
            f4 = [(52.2, C+s*p[0], p[1]), (52.2, C+s*u[0], u[1]),
                  (52.2, C+s*f[0], f[1]), (52.2, C+s*e[0], e[1])]
            m.quad(*f4[::s], TRIM)
    m.box(52, C, 13, .25, .25, 1.6, TRIM)
    m.box(52, C, 13.8, .22, .9, .22, TRIM)

    # Great Stairs, from the porch landing down toward Taylor Street.
    block(48, 53, -26.6, 7, -1.8, STEP, STEP)
    if detail:
        flights = [(53, -2.2), (53.6, -2.6), (54.2, -3), (61.6, -3.4), (62.6, -3.75),
                   (64.2, -4.1), (66, -4.45), (67, -4.8)]
    else:
        flights = [(53, -3), (62, -4.1)]
    for i, (x, z) in enumerate(flights):
        end = flights[i+1][0] if i+1 < len(flights) else 68.5
        block(x, end, -24, -2, z, STEP, STEP)
    block(53, 62, -25, -24, -2.4, TRIM, TRIM)
    block(53, 62, -2, -1.2, -2.4, TRIM, TRIM)

    # ---- Chapel of Grace beside the choir, with its own hipped apse.
    K = -27.05
    ring = [(-46.9, K-2.3), (-44, K-5.25), (-23.5, K-5.25), (-23.5, K+5.25), (-44, K+5.25), (-46.9, K+2.3)]
    m.prism(ring, FOOT, 13.6, STONE, cap=FLAT)
    r = [(-46, K-2), (-43.6, K-4.7), (-24.6, K-4.7), (-24.6, K+4.7), (-43.6, K+4.7), (-46, K+2)]
    e, f = (-41.4, K, 19.2), (-25.8, K, 19.2)
    m.sides(r, 13.6, r, 14, SHADE)
    r = [(*p, 14) for p in r]
    m.quad(r[1], r[2], f, e, LEAD)
    m.quad(r[3], r[4], e, f, LEAD)
    m.tri(r[2], r[3], f, LEAD)
    for i in (4, 5, 0):
        m.tri(r[i], r[(i+1) % 6], e, LEAD)
    block(-24.4, -23.4, K-5.3, K+5.3, 15.1, STONE, TRIM)
    w = Wall(m, ring[1], ring[2])
    for i in range(6):
        s = i*4.1
        pier(w, s, .9, [(1.3, 5), (.85, 11.4)])
        w.box(s, 12, .6, .6, 2.9, TRIM, .1)
        if i < 5:
            lancet(w, s+2.05, 1, 2.6, 11.8, SHADE, .05)
            lancet(w, s+2.05, 1.6, 1.5, 9.6, PANE, .1)
    for i in (4, 5, 0):
        w = Wall(m, ring[i], ring[(i+1) % 6])
        lancet(w, w.length/2, 2.4, 2.4, 10.4, SHADE, .05)
        lancet(w, w.length/2, 3, 1.5, 8.6, PANE, .1)
    for x, y in (ring[5], ring[0]):
        a = atan2(y-K, x+42)
        m.box(x, y, FOOT, 1.8, .9, 21.6, STONE, a, TRIM)

    # ---- Low links, vestries and the garth walk.
    block(-41, -28.4, -21.9, C-8.3, 10.2)
    block(-28.4, -23.4, -21.9, C-8.3, 14.6)
    gable_y(-25.9, 2.3, -21.9, C-8.3, 14.6, 15.8, LEAD)
    block(-23.5, -17.7, -31.4, C-8.3, 10.5)
    w = Wall(m, (-23.5, -31.4), (-17.7, -31.4))
    lancet(w, 2.7, 1.5, 1.2, 5, PANE, .08)
    block(-23.4, -17.7, C+8.3, 12.2, 10.5)
    block(-30.1, -23.4, C+8.3, 2.6, 15.8)
    block(-37, -30.1, C+8.3, 2.6, 8.4)
    block(-36.8, -23.4, 2.6, 11.4, 9.4)
    gable_x(-37.5, -23.4, 7, 4.4, 9.4, 11.9, LEAD, STONE)
    block(-46.1, -36.7, 2.9, 20.2, 9.3)
    gable_y(-41.1, 4.7, 7, 20.2, 9.3, 14.4, LEAD, hip=(0, 3.8))
    gable_x(-46.1, -36.7, 7, 4.2, 9.3, 14.1, LEAD, STONE)
    west = Wall(m, (-46.1, 20.2), (-46.1, 2.9))
    for s in ((2.6, 6, 9.4, 13.2) if detail else (6, 13.2)):
        lancet(west, s, 5.6, 1.4, 2.7, PANE, .06)
    block(4.4, 7.6, 5, 20.9, 2.7, STONE, FLAT)
    block(5.4, 7.6, 20.9, 30.4, 2.7, STONE, FLAT)
    gable_y(6, 1.65, 5, 30.4, 2.7, 3.9, LEAD, STONE)
    w = Wall(m, (7.6, 5), (7.6, 30.4))
    if detail:
        for i in range(8):
            lancet(w, 1.7+i*3.15, -.9, 1.9, 3.1, DARK, .06)
