"""Chase Field with its retractable roof closed, as recorded by the lidar survey.

Origin is the roof centre: survey pack local x 215, y -65.5. Z is above the
street-level ground there (330.7 m in the pack). See source.json.
"""
from math import sqrt, sin, cos, pi, tau, atan2
from art import (along, rectangle, circle, brick, metal, glass, window, warm,
                 standing_seam)

PLACE = dict(
    name='Chase Field',
    at=[-112.0666876796986, 33.44540944395539],
    angle=0,
    group='stadium',
    order=40,
    detail=62,
    replace=[],
    view=[-4, 4, 18, 17.15, 58, 212],
)

BRICK = brick('9d6350')
SAGE = metal('91a894')
PALE = 'dedcd2'
DARK = metal('3a4f4a')
LOUVRE = metal('4b5d58')
ROOF = standing_seam('dcdad0')
STEEL = metal('2f3e3d')
DECK = 'c9c6ba'
PANE = glass('3b5157')
TEAL = metal('4a7570')

# Roof leaves, west to east: edge, edge, crest height (measured).
LEAVES = [(-105, -85, 60.95), (-85, -61, 63.25), (-61, -35, 65.15), (-35, -1, 67.05),
          (-1, 33, 67.05), (33, 59, 65.2), (59, 83, 63.25), (83, 105, 60.95)]
RADIUS, HALF, SPRING = 217.6, 82, 44.6
FLOOR = -9      # carries the walls past the low spots in the ground grid


def sag(v):
    return RADIUS-sqrt(RADIUS*RADIUS-v*v)


def strip(m, w, s0, s1, low, high, paint, out=0):
    """Wall face between two height functions of the distance along the wall."""
    m.quad(w.pt(s0, low(s0), out), w.pt(s1, low(s1), out),
           w.pt(s1, high(s1), out), w.pt(s0, high(s0), out), paint)


def roof(m):
    n = 24 if m.detail else 12
    vs = [-HALF+2*HALF*i/n for i in range(n+1)]
    for k, (a, b, crest) in enumerate(LEAVES):
        for p, q in zip(vs, vs[1:]):
            zp, zq = crest-sag(p), crest-sag(q)
            m.quad((a, p, zp), (b, p, zp), (b, q, zq), (a, q, zq), ROOF)
            # The taller leaf owns the step down to its neighbour.
            if k and LEAVES[k-1][2] < crest:
                d = crest-LEAVES[k-1][2]
                m.quad((a, q, zq-d), (a, p, zp-d), (a, p, zp), (a, q, zq), 'aeb3aa')
            if k < 7 and LEAVES[k+1][2] < crest:
                d = crest-LEAVES[k+1][2]
                m.quad((b, p, zp-d), (b, q, zq-d), (b, q, zq), (b, p, zp), 'aeb3aa')
        # Leaf ends over the south wall and the north header.
        top = crest-sag(HALF)
        for a0, b0, v, s in ((a, b, -HALF, 1), (b, a, HALF, -1)):
            m.quad((a0, v, 42), (b0, v, 42), (b0, v, top), (a0, v, top), PALE)
            m.box((a+b)/2, v-s*.25, top-1.1, b-a, .5, 1.1, SAGE)
        if m.detail:
            for i in range(1, 12):      # twelve cladding rows on each leaf
                v = -HALF+2*HALF*i/12
                z = [crest-sag(v+d)+.07 for d in (-.2, .2)]
                m.quad((a+.2, v-.2, z[0]), (b-.2, v-.2, z[0]),
                       (b-.2, v+.2, z[1]), (a+.2, v+.2, z[1]), 'c3c5bd')
    # Weather cap where the two halves meet.
    for p, q in zip(vs, vs[1:]):
        zp, zq = 67.05-sag(p), 67.05-sag(q)
        m.quad((-1.8, p, zp+.5), (-.2, p, zp+.5), (-.2, q, zq+.5), (-1.8, q, zq+.5), 'dcdcd3')
        m.quad((-1.8, q, zq), (-1.8, p, zp), (-1.8, p, zp+.5), (-1.8, q, zq+.5), 'b9bdb5')
        m.quad((-.2, p, zp), (-.2, q, zq), (-.2, q, zq+.5), (-.2, p, zp+.5), 'b9bdb5')


def end_wall(m, w, fascia):
    """Tall end wall, clerestory truss and bowed eave below the outer leaf."""
    L = w.length
    w.box(L/2, FLOOR, L, .3, 19.3-FLOOR, BRICK)
    def arc(s): return 60.95-sag(s-L/2)
    def eave(s): return arc(s)-fascia*(.35+.65*sin(pi*s/L))
    def chord(s): return SPRING+(eave(s)-SPRING)*.5
    def level(z): return lambda s: z
    n = 24 if m.detail else 12
    at = [L*i/n for i in range(n+1)]
    w.panel(L/2, 19.3, L, SPRING-6.4-19.3, PALE, 0)
    for a, b in zip(at, at[1:]):
        strip(m, w, a, b, level(SPRING), chord, PALE)
        strip(m, w, a, b, chord, eave, '222e2f')
        strip(m, w, a, b, eave, arc, SAGE, .7)
        m.quad(w.pt(a, arc(a), .7), w.pt(b, arc(b), .7), w.pt(b, arc(b)), w.pt(a, arc(a)), SAGE)
        m.quad(w.pt(b, eave(b), .7), w.pt(a, eave(a), .7), w.pt(a, eave(a)), w.pt(b, eave(b)), DARK)
        rail = (w.pt(a, chord(a), .4), w.pt(b, chord(b), .4))
        m.beam(*rail, .32, STEEL, 3)
    for i, s in enumerate(at[1:-1], 1):
        if m.detail or i % 2:
            m.beam(w.pt(s, chord(s), .4), w.pt(s, eave(s), .4), .2, '71807a', 3)
        if m.detail and i < n-1:
            t = at[i+1]
            a, b = (s, t) if i % 2 else (t, s)
            m.beam(w.pt(a, chord(a), .4), w.pt(b, eave(b), .4), .16, '71807a', 3)
            m.beam(w.pt(a, SPRING, .2), w.pt(b, chord(b), .2), .16, STEEL, 3)
    # Dark louvre course around the head of the wall.
    w.box(L/2, SPRING-6.4, L, 1, 6.4, LOUVRE)
    if m.detail:
        for j in range(5):
            w.panel(L/2, SPRING-5.7+j*1.15, L-1, .16, '30403c', .55)


def glazed_corner(m, w, s, width):
    w.box(s, 19.3, width, .8, 18.9, PANE)
    if m.detail:
        for i in range(5):
            w.panel(s-width/2+width*i/4, 19.3, .22, 18.9, '9aa9a5', .45)
        for j in range(1, 6):
            w.panel(s, 19.3+j*3.15, width, .2, '9aa9a5', .46)
    w.panel(s+width*.125, 25.9, width*.2, 2.6, window('b99d6d'), .43)


def bulge(m, ring, x0):
    """Curved concourse deck that hangs over the brick base on forked columns."""
    side = 1 if x0 > 0 else -1
    def z(p): return 43-3*min(1, abs(p[0]-x0)/11)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        L = w.length
        def top(s): return z(a)+(z(b)-z(a))*s/L
        strip(m, w, 0, L, lambda s: 28.4, top, SAGE)
        back = [(x0, b[1]), (x0, a[1])]
        m.quad((*a, z(a)), (*b, z(b)), (*back[0], 43), (*back[1], 43), 'a3b7a8')
        m.quad((*b, 28.4), (*a, 28.4), (*back[1], 28.4), (*back[0], 28.4), DARK)
        if m.detail:
            w.panel(L/2, 29.7, L, .18, '71877a', .05)
            w.panel(L/2, 38.2, L, .18, '71877a', .05)
        if L > 14:
            count = int(L//4.6)
            for j in range(count):
                s = L*(j+.5)/count
                on = (i*5+j*3) % 7 == 1
                if m.detail or on:
                    w.panel(s, 32.6, 1.5, 1.7, window('d8b67f') if on else PANE, .06)
            for s in (0, L/2):
                foot = w.pt(s, 19.2, -1.6)
                if m.detail:
                    for d in (-1.9, 1.9):
                        m.beam(foot, w.pt(max(0, min(L, s+d)), 28.4, -.8), .33, PALE, 5)
                else:
                    m.beam(foot, w.pt(s, 28.4, -.8), .5, PALE, 4)
    # Shadowed concourse wall behind the columns.
    lo, hi = min(p[1] for p in ring), max(p[1] for p in ring)
    m.box(x0+side*1.2, (lo+hi)/2, 19.3, 1.2, hi-lo-1, 9.1, '39474a', top=False, bottom=False)


def ends(m):
    east = m.wall((105, -HALF), (105, HALF))
    west = m.wall((-105, HALF), (-105, -HALF))
    end_wall(m, east, 4.2)
    end_wall(m, west, 1.7)
    glazed_corner(m, east, 157.5, 12)
    glazed_corner(m, west, 6.5, 12)
    bulge(m, [(105, -41.5), (108, -37.5), (111, -31.5), (115, -24.5), (116, 0),
              (115.6, 25), (115, 42.5), (105, 42.5)], 105)
    bulge(m, [(-105, 42.5), (-116.6, 42.5), (-117.6, 20), (-117.3, -5), (-116.2, -22),
              (-113, -31.5), (-108, -39.5), (-105, -43.5)], -105)
    # Brick base outside the end walls.
    for x0, x1, y0, y1, h in ((105, 114.5, -31.5, 84.5, 19.3), (105, 114, -46.5, -31.5, 23),
                              (114.5, 120.5, -26, 32.5, 19.7),
                              (-115, -105, -68, 84.5, 19.3), (-129, -115, -22.5, 53.5, 17.8),
                              (-127.5, -111, -81, -53, 18.6)):
        m.box((x0+x1)/2, (y0+y1)/2, FLOOR, x1-x0, y1-y0, h-FLOOR, BRICK, top=DECK, bottom=False)
        if m.detail:
            for w in m.walls(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)):
                w.box(w.length/2, h-.1, w.length, .5, .75, 'cdbba5', -.2)
    # Slot windows and stair glazing in the long east brick wall.
    e = m.wall((114.5, 32.5), (114.5, 84.5))
    for s in (17, 30):
        w = 2.6
        e.panel(s, 1.5, w, 16.5, PALE, .05)
        for j in range(4):
            e.panel(s, 2.4+j*4, w-.6, 2.8, window('c9a874') if (j == 2 and s == 17) else PANE, .1)
    e = m.wall((120.5, -26), (120.5, 32.5))
    if m.detail:
        for j, s in enumerate(range(5, 58, 6)):
            for z in (7.5, 13.5):
                e.panel(s, z, .5, 2.4, '6b3d33', .05)
    w = m.wall((-115, 84.5), (-115, 53.5))
    # Plain service block south of the drum.
    for a, b in (((-127.5, -53), (-127.5, -81)), ((-127.5, -81), (-111, -81))):
        f = m.wall(a, b)
        count = round(f.length/5.5)
        for i in range(count):
            q = f.length*(i+.5)/count
            f.panel(q, .3, 3.4, 4, PANE, .05)
            f.panel(q, 11.2, 3.4, 2.2, window('d0ab70') if i == 3 else PANE, .05)
    for j in range(4):
        w.panel(6, 2.2+j*4.2, 5, 3, window('c9a874') if j == 1 else PANE, .06)


def north(m):
    front = m.wall((114.5, 86.5), (-115, 86.5))
    L = front.length
    # Lower storeys: brick, then a sage band with grouped factory windows.
    m.box(-.25, 84.2, FLOOR, 229.5, 4.6, 10-FLOOR, BRICK, bottom=False)
    m.box(0, 84.2, 10, 210, 4.6, 9.3, SAGE, top=DECK, bottom=False)
    for s in (-1, 1):
        m.box(s*109.9-.15, 84.2, 10, 9.7, 4.6, 9.3, BRICK, top=DECK, bottom=False)
    face = m.wall((105, 86.5), (-105, 86.5))
    pitch = 29.36
    for i in range(7):
        s = 105+(i-3)*pitch
        for k in range(3):
            on = (i*4+k*3) % 11 == 2
            face.panel(s+(k-1)*6.3, 11.3, 5.7, 5.7, PANE, .06)
            if on:
                face.panel(s+(k-1)*6.3-.95, 14.3, 1.7, 2.5, window('d6b277'), .1)
            if m.detail:
                for q in (-1, 1):
                    face.panel(s+(k-1)*6.3+q*.95, 11.3, .16, 5.7, 'b7c4b6', .13)
                for q in (1, 2):
                    face.panel(s+(k-1)*6.3, 11.3+q*1.9, 5.7, .16, 'b7c4b6', .13)
    if m.detail:
        for z in (10, 18.8):
            face.box(105, z, 210, .5, .45, 'b2c0b0', .1)
    # Seven tall hinged wall panels between lattice piers. Banners are omitted.
    face = m.wall((105, HALF), (-105, HALF))
    face.panel(105, 19.3, 210, 19.3, '26343a', .02)
    for i in range(7):
        s = 105+(i-3)*pitch
        for k in range(2):
            c = s+(k-.5)*11.7
            face.box(c, 20.4, 11.3, .5, 16.4, metal('5c7071' if i != 3 else '3b4b50'), 1)
            if m.detail:
                for q in (1, 2, 3):
                    face.panel(c, 20.4+q*4.1, 11.3, .18, '3f5052', 1.29)
                face.panel(c, 20.4, .18, 16.4, '3f5052', 1.3)
    for i in range(8):
        s = 105+(i-3.5)*pitch
        s = max(2.3, min(207.7, s))
        face.box(s, 19.3, 4.6, 2.2, 18, glass('657f86'), 2.4)
        corners = [(s+a, o) for a in (-2.3, 2.3) for o in (1.2, 3.8)]
        if m.detail:
            for a, o in corners[1::2]:
                m.beam(face.pt(a, 19.3, o), face.pt(a, 37.3, o), .17, STEEL, 4)
            for j in range(7):
                face.panel(s, 19.5+j*2.95, 4.6, .2, STEEL, 3.55)
            face.panel(s, 19.3, .2, 18, STEEL, 3.55)
    # Track beam that carries the operable panels, then the roof header.
    m.box(0, 84.2, 37.2, 210, 4.6, 1.4, STEEL)
    m.box(0, HALF+.6, 38.6, 210, 1.2, 6.6, DARK)
    if m.detail:
        w = m.wall((105, HALF+1.2), (-105, HALF+1.2))
        for j in range(3):
            w.panel(105, 40.1+j*1.75, 209, .15, '26373a', .05)
        for i in range(15):
            m.beam(w.pt(3.5+i*14.5, 38.6, 0), w.pt(3.5+i*14.5, 39.4, 3), .13, STEEL, 3)


def pavilion(m):
    """Low curved entrance hall facing Jefferson Street."""
    cx, cy, r = -2, 37.5, 81
    half = atan2(sqrt(r*r-49*49), 49)
    n = 26 if m.detail else 18
    def ring(rad, a=half):
        return [(cx+rad*sin(a-2*a*i/n), cy+rad*cos(a-2*a*i/n)) for i in range(n+1)]
    path = ring(r)
    m.cap(path, 9.95, DECK)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, -1, L, 8.4, PANE, 0)
        w.panel(L/2, 7.4, L, 3.1, SAGE, .02)
        w.box(0, -1, 1.5, .9, 8.6, BRICK, .1)
        if i % 4 == 1:
            w.panel(L*.62, .3, L*.42, 3.1, warm('d9a25f'), .06)
        if m.detail:
            w.panel(L/2, 3.6, L, .22, '9fb0a4', .08)
            w.panel(L*.54, 0, .16, 7.4, '9fb0a4', .09)
            w.panel(L/2, 10.1, L, .4, 'd5d2c5', .04)
    # Freestanding steel sunshade follows the curve.
    a = half*.6
    outer, inner = ring(r+6, a), ring(r+.8, a)
    for i in range(n):
        p, q, c, d = outer[i], outer[i+1], inner[i+1], inner[i]
        for u, v in ((0, .38), (.6, 1)) if m.detail else ((0, .9),):
            quad = [along(p, d, u), along(q, c, u), along(q, c, v), along(p, d, v)]
            m.quad(*[(*k, 7.2) for k in quad], TEAL)
            if m.detail:
                m.quad(*[(*k, 7.12) for k in quad[::-1]], STEEL)
        if i % 2 == 0:
            m.beam((*p, -.5), (*p, 7.1), .22, STEEL, 5)
            if m.detail:
                m.beam((*p, 7), (*d, 7), .14, STEEL, 3)
    m.box(1, 110.5, 9.95, 44, 8, .9, 'dcd9ce')
    m.box(1, 110.5, 10.85, 8.5, 7, 2.1, PALE)
    for x in (-34, 0, 34):
        m.light(x, 119, 4, 9, 'ffc78a')


def south(m):
    """Grandstand back: brick base and curved green glazing under a sloped roof."""
    cx, cy, r = -3, -45.5, 74.5
    half = atan2(sqrt(r*r-36.2**2), 36.2)
    n = 32 if m.detail else 20
    def z(y): return 42.7+.225*(y+84.5)
    def ring(rad):
        return [(cx-rad*sin(half-2*half*i/n), cy-rad*cos(half-2*half*i/n)) for i in range(n+1)]
    path, lip = ring(r-1.2), ring(r)
    # Straight chord sections keep the gentle roof fall exact.
    ridge = -HALF
    for a, b in zip(lip, lip[1:]):
        m.quad((*a, z(a[1])), (*b, z(b[1])), (b[0], ridge, z(ridge)), (a[0], ridge, z(ridge)), ROOF)
        w = m.wall(a, b)
        strip(m, w, 0, w.length, lambda s, a=a, b=b: z(a[1])-3.4+(z(b[1])-z(a[1]))*s/w.length,
              lambda s, a=a, b=b: z(a[1])+(z(b[1])-z(a[1]))*s/w.length, SAGE)
    for i, (a, b, c, d) in enumerate(zip(path, path[1:], lip, lip[1:])):
        w = m.wall(a, b)
        L = w.length
        za, zb = z(c[1])-3.4, z(d[1])-3.4
        def under(s): return za+(zb-za)*s/L
        m.quad((*d, zb), (*c, za), (*a, za), (*b, zb), DARK)
        if min(a[0], b[0]) < -57 or max(a[0], b[0]) > 56.5:
            w.panel(L/2, FLOOR, L, 19.3-FLOOR, BRICK, 0)
        strip(m, w, 0, L, lambda s: 19.3, lambda s: 22.2, SAGE)
        strip(m, w, 0, L, lambda s: 22.2, under, PANE)
        m.beam(w.pt(0, 19.3, .15), w.pt(0, za, .15), .42, SAGE, 4)
        if m.detail:
            for h in (25.2, 28.2):
                w.panel(L/2, h, L, .2, '8a9f90', .06)
            w.panel(L/2, 22.2, .18, under(L/2)-22.2, '6f857c', .06)
        if i % 7 == 3:
            w.panel(L*.26, 25.5, L*.4, 2.5, window('cfad76'), .05)
    m.box(-.25, -101.8, FLOOR, 115.5, 40.6, 19.3-FLOOR, BRICK, top=DECK, bottom=False)
    base = rectangle(-.25, -101.8, 115.5, 40.6)
    for k, w in enumerate(m.walls(base)):
        if k == 2:
            continue
        L = w.length
        w.box(L/2, 19.2, L, .5, 1.1, 'c4a48e', -.2)
        count = max(3, round(L/9.6))
        for i in range(count):
            s = L*(i+.5)/count
            w.panel(s, .2, 5.4, 4.2, '59666a', .05)
            if m.detail:
                w.panel(s, 10.6, 4.4, 1.4, PANE, .05)
                for q in (-1, 0, 1):
                    w.panel(s+q*1.7, .2, .16, 4.2, '86918f', .09)
            if (i*3+k) % 8 == 2:
                w.panel(s-1.1, 10.6, 2, 1.4, window('d0ab70'), .09)
        if m.detail:
            w.panel(L/2, 6, L, .35, 'c4a48e', .05)
            w.panel(L/2, 14.2, L, .35, 'c4a48e', .05)
    # White walls either side, with a glazed stair and dark louvre head.
    for a, b in ((-105, -65.5), (59.5, 105)):
        w = m.wall((a, -HALF), (b, -HALF))
        L = w.length
        w.box(L/2, FLOOR, L, .6, 19.3-FLOOR, BRICK)
        w.panel(L/2, 19.3, L, 18.9, PALE, 0)
        w.box(L/2, 38.2, L, 1, 6.4, LOUVRE)
        s = L*.55
        w.panel(s, 4, 5.2, 34.2, PANE, .36)
        for j in range(8):
            if j in (2, 5):
                w.panel(s-1.3, 5+j*4.1, 2.1, 2.5, window('cba873'), .42)
            if m.detail:
                w.panel(s, 4+j*4.27, 5.2, .24, 'b2beb4', .42)
        if m.detail:
            for h in (25.6, 31.9):
                w.panel(L/2, h, L, .14, 'c4c5bc', .04)
            for j in range(5):
                w.panel(L/2, 38.9+j*1.15, L-1, .16, '30403c', .55)
    # Service sheds at the southeast foot.
    m.box(82.5, -93.5, FLOOR, 41, 16.6, 6-FLOOR, 'b9b7ad', top='d8d6cc', bottom=False)
    m.box(83, -107, 4.8, 38, 8.4, .5, TEAL)
    for x in (65, 77, 89, 101):
        m.column(x, -110.4, FLOOR, .25, 4.8-FLOOR, STEEL, 5, cap=False)


def west_entry(m):
    # Hollow entrance drum beneath a pipe ring.
    x, y = -111, -40.5
    n = 32 if m.detail else 20
    m.column(x, y, -1, 12.6, 7.5, PANE, n, cap=False)
    m.column(x, y, 6.5, 13, 18.5, PALE, n, cap=False)
    m.lathe(x, y, [(13, 25), (12.4, 25)], PALE, n)
    m.lathe(x, y, [(12.4, 25), (12.4, 18.6)], 'bdbfb8', n)
    m.cap(circle(x, y, 12.4, n), 18.6, DECK)
    rim = circle(x, y, 14, n)
    m.edge(rim, 27.8, .3, STEEL, 4)
    for i in range(0, n, 2):
        a = tau*i/n
        m.beam((x+13*cos(a), y+13*sin(a), 23.6), (*rim[i], 27.8), .16, STEEL, 4)
    for i in range(0, n, 4):
        a = tau*(i+.5)/n
        if cos(a) < .3:
            m.box(x+12.7*cos(a), y+12.7*sin(a), .2, .3, 1.7, 3.2, warm('dba765'), a, bottom=False)
    # Teal awnings over the terrace doors.
    for i in range(5):
        yy = -15+15.2*i
        m.quad((-129, yy-7.2, 17.95), (-116.4, yy-7.2, 19.1), (-116.4, yy+7.2, 19.1), (-129, yy+7.2, 17.95), TEAL)
        w = m.wall((-129, yy+7.2), (-129, yy-7.2))
        w.panel(7.2, 0, 11, 6.2, '2d3b3d', .05)
        w.panel(3.2 if i % 2 else 9.4, .2, 2.4, 3, warm('d79d59'), .1)
        w.panel(7.2, 10.2, 11, 3.6, PANE, .05)
        if m.detail:
            for q in range(5):
                w.panel(1.9+q*2.65, 0, .18, 6.2, '7f908a', .12)
                w.panel(1.9+q*2.65, 10.2, .18, 3.6, '9fb0a4', .1)
            w.panel(7.2, 15.2, 14, .35, 'c4a48e', .05)
    # Shade pavilion: nine bays pairing solar panes with red and cream cloth.
    x0, x1, y0, pitch = -148.5, -130.5, -24, 10.8
    for i in range(9):
        y = y0+i*pitch
        m.quad((x0, y+5.2, 9.7), (x1, y+5.2, 9.7), (x1, y+9.9, 10.5), (x0, y+9.9, 10.5), glass('5f7289'))
        if m.detail:
            m.quad((x1, y+5.2, 9.62), (x0, y+5.2, 9.62), (x0, y+9.9, 10.42), (x1, y+9.9, 10.42), STEEL)
        for k in range(4):
            a, b = x0+4.5*k, x0+4.5*(k+1)
            c = 'a14f49' if (i+k) % 2 else 'e6dcc6'
            m.quad((a, y+.4, 9.7), (b, y+.4, 9.7), (b, y+4.9, 9.7), (a, y+4.9, 9.7), c)
            if m.detail:
                m.quad((b, y+.4, 9.62), (a, y+.4, 9.62), (a, y+4.9, 9.62), (b, y+4.9, 9.62), c)
            if m.detail and k:
                m.quad((a-.08, y+5.2, 9.75), (a+.08, y+5.2, 9.75), (a+.08, y+9.9, 10.55), (a-.08, y+9.9, 10.55), 'c8ced0')
    for i in range(10):
        y = y0+i*pitch
        for x in (x0+.5, x1-.5):
            m.column(x, y, -.6, .28, 10, STEEL, 6, cap=False)
        m.beam((x0, y, 9.4), (x1, y, 9.4), .22, STEEL, 4)
        if m.detail:
            m.beam((x0, y, 7.6), (x1, y, 7.6), .16, STEEL, 4)
            for k in range(4):
                a, b = x0+4.5*k, x0+4.5*(k+1)
                m.beam((a, y, 7.6 if k % 2 else 9.4), (b, y, 9.4 if k % 2 else 7.6), .11, STEEL, 3)
    for x in (x0, x1):
        m.beam((x, y0, 9.4), (x, y0+9*pitch, 9.4), .22, STEEL, 4)
    for y in (-8, 24, 56):
        m.light(-139, y, 5, 10, 'ffc78a')


def build(m):
    roof(m)
    ends(m)
    north(m)
    pavilion(m)
    south(m)
    west_entry(m)
