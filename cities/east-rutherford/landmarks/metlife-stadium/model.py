"""MetLife Stadium, East Rutherford. Original geometry on a measured lidar section.

Local axes follow the long axis of the bowl. Every ring is an inset from one
fitted outline: 310 m radius sides and 141 m radius ends meeting at four corners.
Heights are above the playing field, which lies about 0.7 m below the plaza.
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from art import (along, ashlar, curtain, display, glass, lit, metal, rectangle,
                 seats, turf, window)

PLACE = dict(name='MetLife Stadium', at=[-74.07435997, 40.81352724], angle=13.1,
             group='stadium', order=5, detail=170, replace=[], anchor=[0, 0, 56],
             area=[(-116, -104), (116, -104), (116, 104), (60, 134), (-60, 134), (-116, 104)],
             view=[0, 0, 14, 16.8, 47, 62])

SIDE, END = 17, 16                     # segments along each side and each end
N = 2*(SIDE+END)
# Three-bay openings line up with the five surveyed pairs of gate pylons.
PORTALS = [(7, 8, 9), (29, 30, 31), (40, 41, 42), (51, 52, 53), (62, 63, 64)]
OPEN = {i for p in PORTALS for i in p}
CORNERS = (0, SIDE, SIDE+END, 2*SIDE+END)
# Surveyed gate pylons in the local frame, with the height of each pair.
GATES = [((142, 26.3), (142.8, -24.8), 20.1, 2.5), ((-106.3, 133.1), (-53, 163), 16.8, 4),
         ((-168.2, 27.3), (-167, -29.4), 21.4, 3), ((-105.2, -133.7), (-50.8, -162.8), 17, 4),
         ((52.4, -156.9), (101.7, -130.1), 17.5, 4)]

steel = metal('59636b')
pale = metal('c9ced2')
concrete = 'b9b6ad'
cream = 'd5d1c4'
dark = '2b3137'


def ring(d):
    """The fitted outline moved d metres toward the field."""
    r, e = 310-d, 141-d
    x = (r*r-e*e-195*195)/390
    y = sqrt(e*e-x*x)
    a, b = atan2(y, x+195), atan2(y, x)
    half = [(r*cos(t)-195, r*sin(t)) for t in (-a+2*a*i/SIDE for i in range(SIDE))]
    half += [(e*cos(t), e*sin(t)) for t in (b+(pi-2*b)*i/END for i in range(END))]
    return half+[(-u, -v) for u, v in half]


def band(m, d, z, e, h, tint, keep=None):
    """A strip from inset d, height z to inset e, height h. Faces tangent x rise."""
    p, q = ring(d), ring(e)
    for i in range(N):
        if keep is not None and not keep(i):
            continue
        j = (i+1) % N
        paint = tint(i) if callable(tint) else tint
        if paint is not None:
            m.quad((*p[i], z), (*p[j], z), (*q[j], h), (*q[i], h), paint)


def tier(m, stops, rows, tone):
    """Raked seats through (inset, height) stops, from the front row to the back."""
    total = stops[-1][0]-stops[0][0]

    def level(d):
        for (a, z), (b, h) in zip(stops, stops[1:]):
            if d >= b-1e-6:
                return z+(h-z)*(d-a)/(b-a)
    if not m.detail:
        for (a, z), (b, h) in zip(stops, stops[1:]):
            band(m, b, h, a, z, tone)
        return
    for k in range(rows):
        a, b = stops[0][0]+total*k/rows, stops[0][0]+total*(k+1)/rows
        z, h = level(a), level(b)
        band(m, a, h, a, z, concrete)              # riser
        band(m, b, h+.02, a, h, tone)              # nearly level seating row
    # Radial stairs mark the wedges.
    front, back = ring(stops[0][0]), ring(stops[-1][0])
    for i in range(N):
        p, q = front[i], back[i]
        w = hypot(q[0]-p[0], q[1]-p[1])
        nx, ny = -(q[1]-p[1])/w*.6, (q[0]-p[0])/w*.6
        up = (stops[-1][1]-stops[0][1])/rows+.12
        for (a, za), (b, zb) in zip(stops, stops[1:]):
            s, t = (a-stops[0][0])/total, (b-stops[0][0])/total
            u, v = along(p, q, s), along(p, q, t)
            m.quad((u[0]-nx, u[1]-ny, za+up), (v[0]-nx, v[1]-ny, zb+up),
                   (v[0]+nx, v[1]+ny, zb+up), (u[0]+nx, u[1]+ny, za+up), cream)


def field(m):
    z = .35
    m.cap(ring(75), z, turf('4d7a40'))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), z+.06, turf('5c8f49' if j % 2 else '528342'))
    white = 'f3f2e6'
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), z+.06, turf('43703b'))
        m.cap(rectangle(s*25.2, 0, 1.6, 112.9), z+.13, white)
        m.cap(rectangle(0, s*55.65, 48.8, 1.6), z+.13, white)
        gold = 'eac14d'
        m.beam((0, s*57.2, z), (0, s*57.2, z+3.05), .2, gold, 4)
        m.wire((0, s*57.2, z+3), (0, s*54.9, z+3.05), .15, gold)
        m.wire((-2.82, s*54.9, z+3.05), (2.82, s*54.9, z+3.05), .14, gold)
        for u in (-2.82, 2.82):
            m.wire((u, s*54.9, z+3.05), (u, s*54.9, z+13.7), .12, gold)
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .4 if j in (-10, 10) else .24), z+.12, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .6, .16), z+.12, white)


def bowl(m):
    grey = [seats(c) for c in ('858b91', '7b8288')]
    tone = lambda i: grey[i % 2]
    band(m, 75, 2.1, 75, .35, '4a5258')                       # field wall
    tier(m, [(75, 2.1), (62, 5.1), (47.5, 9.8)], 9, tone)
    band(m, 44, 9.8, 47.5, 9.8, concrete)                     # main concourse
    band(m, 44, 15.4, 44, 9.8, lambda i: warmbay(i, 3))
    band(m, 47, 16.5, 47, 15.2, display('27466b'))            # ribbon board
    tier(m, [(47, 16.5), (35.5, 21.2)], 5, tone)
    band(m, 35.4, 25.7, 35.4, 21.2, lambda i: warmbay(i, 1))  # two suite levels
    if m.detail:
        band(m, 35.7, 26.7, 35.7, 25.7, cream)
    band(m, 35.4, 30.6, 35.4, 26.7, lambda i: warmbay(i, 2))
    band(m, 35.4, 32.1, 35.4, 30.6, cream)
    tier(m, [(35.4, 32.1), (11, 47.4)], 9, tone)
    if m.detail:
        band(m, 10.4, 48.6, 11, 48.6, cream)
    band(m, 10.4 if not m.detail else 11, 48.6, 11, 47.4, cream)
    band(m, 10.4, 40, 10.4, 48.6, cream)                      # pale rear parapet
    if m.detail:
        # Upper-deck stair openings.
        a, b = ring(26.5), ring(23.5)
        rise = (47.4-32.1)/(35.4-11)
        for i in range(0, N, 2):
            j = (i+1) % N
            p, q = along(a[i], a[j], .39), along(a[i], a[j], .61)
            u, v = along(b[i], b[j], .39), along(b[i], b[j], .61)
            z = 32.1+8.9*rise+1.9
            m.quad((*q, z), (*p, z), (*u, z+3*rise), (*v, z+3*rise), dark)
    # Four hanging corner boards, blank.
    face = ring(37.5)
    for c in CORNERS:
        x, y = face[c]
        t = atan2(y, x)
        w = m.wall((x-17.7*sin(t), y+17.7*cos(t)), (x+17.7*sin(t), y-17.7*cos(t)))
        w.box(17.7, 21.8, 36.4, 1.2, 10, dark)
        w.panel(17.7, 22.3, 35.4, 9.1, display('2b4f78'), .7)


def warmbay(i, k):
    """Few occupied rooms, identical at both detail levels."""
    return window('6d6250') if (i*7+k*5) % 11 < 2 else glass('303c46')


def exterior(m):
    shut = lambda i: i not in OPEN
    band(m, .6, 0, .6, 7.4, lambda i: ashlar('c8bfa9'), shut)
    band(m, .6, 7.4, .6, 42.4, lambda i: glass('4d5860'), shut)
    band(m, .6, 20, .6, 42.4, glass('4d5860'), lambda i: i in OPEN)
    if m.detail:
        band(m, .6, 42.4, 2, 42.4, pale)
    band(m, 2 if m.detail else .6, 42.4, 2, 40, '70767a')
    band(m, 2, 40, 10.4, 40, '5b6063')                        # roof walk behind screen
    # Long tilted aluminium louvers. Broad courses avoid shimmer.
    rows = 13 if m.detail else 7
    pitch = 34.6/rows
    for k in range(rows):
        z = 7.6+k*pitch
        def on(i, low=z):
            return i not in OPEN or low >= 20
        band(m, -.15, z, .1, z+pitch*.56, metal('b3bbc2' if k % 3 else 'a2abb3'), on)
    outer = ring(.45)
    for i in range(N):
        if i in OPEN:
            continue
        a, b = outer[i], outer[(i+1) % N]
        w = m.wall(a, b)
        if m.detail:                                          # storefront bays in the stone
            for s in (.27, .73):
                n = i*2+(s > .5)
                w.panel(w.length*s, 1.1, w.length*.34, 4.7,
                        window('86775c') if n*5 % 17 < 3 else glass('3c4a52'), .06)
    face = ring(-.5)
    for c in CORNERS:                                         # dark seam at each corner
        x, y = face[c]
        m.box(x*.997, y*.997, 7.4, 1.3, 1.3, 35, dark, atan2(y, x), bottom=False)
    rim, back, lip = ring(.6), ring(9), ring(-6.5)
    for bays in PORTALS:
        first, last = bays[0], (bays[-1]+1) % N
        for i in bays:
            j = (i+1) % N
            m.quad((*back[i], .5), (*back[j], .5), (*back[j], 6.8), (*back[i], 6.8),
                   window('9a835f') if i == bays[1] else glass('41505a'))
            m.quad((*back[i], 6.8), (*back[j], 6.8), (*back[j], 20), (*back[i], 20), curtain('45555f'))
            m.quad((*back[i], 20), (*back[j], 20), (*rim[j], 20), (*rim[i], 20), dark)
            # Projecting entrance canopy.
            m.quad((*lip[i], 16.6), (*lip[j], 16.6), (*back[j], 17.2), (*back[i], 17.2), pale)
            m.quad((*lip[i], 15.4), (*lip[j], 15.4), (*lip[j], 16.6), (*lip[i], 16.6), pale)
            m.quad((*back[i], 15.4), (*back[j], 15.4), (*lip[j], 15.4), (*lip[i], 15.4), '868c90')
        for i, turn in ((first, 1), (last, -1)):
            p, q = (rim[i], back[i]) if turn > 0 else (back[i], rim[i])
            m.quad((*p, 0), (*q, 0), (*q, 20), (*p, 20), cream)
            p, q = (back[i], lip[i]) if turn > 0 else (lip[i], back[i])
            m.quad((*p, 15.4), (*q, 15.4), (*q, 16.8), (*p, 16.8), pale)
        for i in (*bays, last):
            x, y = along(rim[i], lip[i], .55)
            m.column(x, y, 0, .55, 15.4, steel, 6, cap=False)


def crown(m):
    """The solar-panel ring stands clear of the seats on repeated steel frames."""
    inner, outer, foot, deck = ring(21.6), ring(9.4), ring(11.6), ring(5)
    zi, zo = 54.9, 53.9
    panel = glass('48535a')
    for i in range(N):
        j = (i+1) % N
        g = .045
        a, b = along(outer[i], outer[j], g), along(outer[i], outer[j], 1-g)
        c, d = along(inner[i], inner[j], g), along(inner[i], inner[j], 1-g)
        m.quad((*a, zo), (*b, zo), (*d, zi), (*c, zi), panel)
        m.quad((*c, zi-.3), (*d, zi-.3), (*b, zo-.3), (*a, zo-.3), steel)
        m.quad((*outer[i], zo-.9), (*outer[j], zo-.9), (*outer[j], zo+.05), (*outer[i], zo+.05), steel)
        m.quad((*inner[j], zi-1.1), (*inner[i], zi-1.1), (*inner[i], zi+.05), (*inner[j], zi+.05), steel)
        if m.detail or i % 2 == 0:
            m.beam((*outer[i], zo-.25), (*inner[i], zi-.25), .3, steel, 4 if m.detail else 3)
            m.beam((*foot[i], 46.8), (*foot[i], zo), .34, steel, 4 if m.detail else 3)
        if m.detail:
            m.beam((*foot[i], 48.6), (*inner[i], zi-.9), .22, steel, 3)
            m.beam((*deck[i], 40), (*outer[i], zo-.5), .24, steel, 3)
            m.quad((*along(inner[i], inner[j], .5), zi-2.4), (*inner[i], zi-2.4),
                   (*inner[i], zi-2.1), (*along(inner[i], inner[j], .5), zi-2.1), steel)
        # Sports lights below the inner lip.
        if i % 3 == 0:
            p, q = along(inner[i], inner[j], .28), along(inner[i], inner[j], .72)
            m.quad((*q, zi-1.9), (*p, zi-1.9), (*p, zi-1.12), (*q, zi-1.12), lit('fff4d9'))
    # Blank sign frames, east and west.
    for s in (-1, 1):
        w = m.wall((s*107.6, -23*s), (s*107.6, 23*s))
        w.box(23, 50.4, 46, .5, 4.5, 'dfe2e2')


def plaza(m):
    """Entry paving, reaching only as far as the surveyed gates."""
    with m.drape():
        inner = ring(9)
        outer = [(172*cos(atan2(y, x)), 172*sin(atan2(y, x))) for x, y in inner]
        for i in range(N):
            j = (i+1) % N
            m.quad((*outer[i], .06), (*outer[j], .06), (*inner[j], .06), (*inner[i], .06), 'b8b4a8')


def gates(m):
    for a, b, top, bow in GATES:
        w = m.wall(a, b)
        # Keep every wall's outside away from the stadium.
        x, y = along(a, b, .5)
        if w.sn*x-w.cs*y < 0:
            a, b = b, a
            w = m.wall(a, b)
        for s in (0, w.length):
            w.box(s, 0, 7, 2.9, 4.2, ashlar('c8bfa9'))
            w.box(s, 4.2, 6.1, 2.3, top-4.2, dark)
            w.panel(s, 4.7, 5.5, top-5.2, display('31577f'), 1.2)
            if m.detail:
                m.wall(b, a).panel(w.length-s, 4.7, 5.5, top-5.2, display('31577f'), 1.2)
        n = 6 if m.detail else 4
        path = []
        for k in range(n+1):
            t = k/n
            path.append(w.xy(4+(w.length-8)*t, bow*4*t*(1-t)))
        for p, q in zip(path, path[1:]):
            e = m.wall(p, q)
            e.box(e.length/2, 4.7, e.length, 4.4, .7, metal('8b979f'))
        for k in range(0 if m.detail else 1, n+1, 1 if m.detail else 3):
            m.column(*path[k], 0, .22, 4.7, steel, 5, cap=False)


def build(m):
    field(m)
    bowl(m)
    exterior(m)
    crown(m)
    gates(m)
    plaza(m)
    for x in (-17, 17):
        for y in (-40, 0, 40):
            m.light(x, y, 1, 34, 'fff0d0')
    for a, b, _, _ in GATES:
        m.light(*along(a, b, .5), 2, 20, 'ffd3a0')
