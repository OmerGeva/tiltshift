"""100 First Plaza. Metres from the tower centre, before the 44.54 degree turn.

+X faces First Street, +Y faces Mission Street. Four identical sides step in
at 31, 73, 92, 104 and 109 m. Mission Street alone has a front strip.
See source.json for what was measured and what was estimated.
"""
from math import hypot
from art import ashlar, glass, metal, rectangle, window

# Three sides open for the foot of the glass prow. Counterclockwise from southwest.
BASE = [(-19.1, -22.8), (-3.5, -22.8), (-3.5, -19.7), (3.5, -19.7), (3.5, -22.8),
        (19.1, -22.8), (19.1, -21.9), (21.9, -21.9), (21.9, -19.1), (22.8, -19.1),
        (22.8, -3.5), (19.7, -3.5), (19.7, 3.5), (22.8, 3.5), (22.8, 19.1),
        (21.9, 19.1), (21.9, 21.9), (19.1, 21.9), (19.1, 26.6), (-19.1, 26.6),
        (-19.1, 21.9), (-21.9, 21.9), (-21.9, 19.1), (-22.8, 19.1), (-22.8, 3.5),
        (-19.7, 3.5), (-19.7, -3.5), (-22.8, -3.5), (-22.8, -19.1), (-21.9, -19.1),
        (-21.9, -21.9), (-19.1, -21.9)]
PLACE = dict(name='100 First Plaza', at=[-122.39754748, 37.78929840], angle=44.54,
             group='building', order=94, view=[0, 0, 62, 18.1, 50, -38], detail=54,
             replace=[[(-21, -22), (21, -22), (21, 21), (18, 25), (-18, 25), (-21, 21)]])

STONE = ashlar('dcc8ba')
PALE = ashlar('e6d7ca')
CROWN = ashlar('ceb3a7')
ROOF = '9c968e'
DARK = glass('263c50')
PANE = (glass('30485c'), glass('3b566b'), glass('283d4e'))
SHAFT = (glass('38567a'), glass('31496d'))
FRAME = metal('c3ccd6')
ROSE = metal('8d7779')
SILL, FLOOR, HEAD = 10.7, 3.86, 2.05       # 25 office floors above the base


def turn(k, x, y):
    return ((x, y), (-y, x), (-x, -y), (y, -x))[k]


def occupied(*key):
    """A fixed pattern, equal in both detail levels."""
    n = 7
    for v in key:
        n = (n * 1103515245 + round(v * 8) * 7919 + 12345) & 0x7fffffff
        n ^= n >> 11
    return n % 100


def build(m):
    def quad(k, a, b, z, top, paint, out=.05):
        """Vertical panel. Its outside lies to the right from a to b."""
        n = hypot(b[0]-a[0], b[1]-a[1])
        ox, oy = (b[1]-a[1])/n*out, -(b[0]-a[0])/n*out
        p, q = turn(k, a[0]+ox, a[1]+oy), turn(k, b[0]+ox, b[1]+oy)
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)

    def lerp(a, b, t):
        return a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t

    def rows(lo, hi):
        return [(f, SILL+f*FLOOR) for f in range(26)
                if SILL+f*FLOOR > lo+.4 and SILL+f*FLOOR+HEAD < hi-1.1]

    def bay(k, x, y, lo, hi, width=3.5, depth=.75):
        """Folded concrete bay facing -Y, with a sloping cap and paired windows."""
        l, r, c = (x-width/2, y), (x+width/2, y), (x, y-depth)
        eave = hi-2.3
        for a, b in ((l, c), (c, r)):
            quad(k, a, b, lo, eave, STONE, 0)
        L, R, C, T = (turn(k, *p) for p in (l, r, c, (x, y)))
        top = (*T, hi-.35)
        m.tri((*L, eave), (*C, eave), top, PALE)
        m.tri((*C, eave), (*R, eave), top, PALE)
        for f, z in rows(lo, hi):
            for s, (a, b) in enumerate(((l, c), (c, r))):
                n = occupied(k, x, y, f, s)
                paint = window('52616c') if n < 17 else PANE[n % 3]
                p, q = (.16, .94) if not s else (.06, .84)
                quad(k, lerp(a, b, p), lerp(a, b, q), z, z+HEAD, paint)

    def glazing(k, a, b, lo, hi, frame, step, paint=DARK, key=0):
        """A full glass wall, thin grid close up, a few individual lit rooms."""
        length = hypot(b[0]-a[0], b[1]-a[1])
        n = max(1, round(length/step))
        quad(k, a, b, lo, hi, paint, .04)
        for f in range(26):
            z = SILL+f*FLOOR
            if z < lo+.3 or z+HEAD > hi-.5:
                continue
            for i in range(n):
                if occupied(k, *a, *b, f, i, key) < 9:
                    quad(k, lerp(a, b, (i+.08)/n), lerp(a, b, (i+.92)/n), z, z+HEAD-.3,
                         window('4f6277'), .07)
        quad(k, a, b, hi-.4, hi, frame, .1)
        if m.detail:
            half = .055
            for i in range(n+1):
                t = min(max(i/n, half/length), 1-half/length)
                quad(k, lerp(a, b, t-half/length), lerp(a, b, t+half/length), lo, hi, frame, .11)
            z = SILL-.6
            while z < hi-.6:
                if z > lo+.3:
                    quad(k, a, b, z-.055, z+.055, frame, .1)
                z += FLOOR/2 if frame is FRAME else FLOOR

    def block(ring, lo, hi, paint=STONE, roof=ROOF):
        m.prism(ring, lo, hi, paint, roof)

    # Podium and its setbacks. Each lower roof is a simple platform.
    outer = [(x, min(y, 21.9)) for x, y in BASE]
    outer = [p for p in outer if p not in ((19.1, 21.9), (-19.1, 21.9))]
    m.sides(outer, -2, outer, 9.2, PALE)
    hall = [(-19.1, 21.9), (19.1, 21.9), (19.1, 26.6), (-19.1, 26.6)]
    m.cap(hall[::-1], 9.2, PALE)                              # arcade soffit
    m.sides(BASE, 9.2, BASE, 31, STONE)
    m.cap(BASE, 31, ROOF)

    cross = lambda w, d: [(-w, -d), (w, -d), (w, -w), (d, -w), (d, w), (w, w),
                          (w, d), (-w, d), (-w, w), (-d, w), (-d, -w), (-w, -w)]
    # The low wings leave a gap in the middle of each side for the shaft.
    for k in range(4):
        for s in (-1, 1):
            x0, x1 = sorted((s*3.6, s*13.4))
            block([turn(k, *p) for p in ((x0, -22.4), (x1, -22.4), (x1, -18), (x0, -18))], 31, 73)
    block(rectangle(0, 0, 36, 36), 31, 73)
    block(cross(13.4, 18.1), 73, 92)
    block(cross(8.8, 18.1), 92, 103.7)
    block(rectangle(0, 0, 26.8, 26.8), 92, 107.6)

    for k in range(4):
        # Ground to 31 m. The north side stands forward over the arcade.
        front = -26.6 if k == 2 else -22.8
        spans = (6.1, 10.6, 15.1) if k == 2 else (6.1, 10.6, 16.7)
        for x in spans:
            for s in (-1, 1):
                bay(k, s*x, front, 9.9, 31, 3.5, .55)
        if k == 2:
            glazing(k, (-3.5, front), (3.5, front), 9.9, 31, ROSE, 1.75)
        for s in (-1, 1):
            a, b = sorted((s*13.0, s*14.7))
            if k != 2:
                glazing(k, (a, front), (b, front), 9.9, 31, ROSE, 1.7)
        # The front strip turns the corner with one more bay at each end.
        if k in (1, 3):
            bay(k, 24.25 if k == 1 else -24.25, -19.1, 9.9, 31, 3.5, .55)
        # Low wing, middle tier and upper tier, each a pair about the shaft.
        for s in (-1, 1):
            for x in (6.1, 10.7):
                bay(k, s*x, -22.4, 31, 73)
                bay(k, s*(x+.75 if x < 8 else x+.6), -18.1, 73, 92)
            bay(k, s*6.9, -18.1, 92, 103.7, 3.2)
            bay(k, s*11.1, -13.4, 92, 108.9)
        # Dark glass folds into every inside corner.
        glazing(k, (13.4, -22.4), (13.4, -18), 31, 73, ROSE, 1.5)
        glazing(k, (13.4, -18), (18, -18), 31, 73, ROSE, 1.55)
        glazing(k, (18, -18), (18, -13.4), 31, 73, ROSE, 1.55)
        glazing(k, (18, -13.4), (22.4, -13.4), 31, 73, ROSE, 1.5)
        glazing(k, (13.4, -18.1), (13.4, -13.4), 73, 92, ROSE, 1.55)
        glazing(k, (13.4, -13.4), (18.1, -13.4), 73, 92, ROSE, 1.55)
        glazing(k, (8.8, -18.1), (8.8, -13.4), 92, 103.7, ROSE, 1.55)
        glazing(k, (13.4, -8.8), (18.1, -8.8), 92, 103.7, ROSE, 1.55)
        # A prow of glass runs up the middle, with a bright window above it.
        w, y, tip = 5.1, -18.1, -23.25
        lo = 31 if k == 2 else -2
        ring = [(-w, y), (0, tip), (w, y)]
        for i, (a, b) in enumerate(zip(ring, ring[1:])):
            quad(k, a, b, lo, 92, SHAFT[i], 0)
            glazing(k, a, b, lo, 92, FRAME, 1.45, SHAFT[i], 5)
        m.cap([turn(k, *p) for p in ring], 92, ROOF)
        glazing(k, (-3.9, y), (3.9, y), 92, 102.4, FRAME, 1.3, SHAFT[0], 9)

        # Raised corners around the top office floor.
        for s in (-1, 1):
            m.box(*turn(k, s*10.7, -13.0), 107.6, *((5.4, .8) if k % 2 == 0 else (.8, 5.4)),
                  1.5, STONE, bottom=False)
        # Twin fins climb over the stepped crown on every side.
        for s in (-1, 1):
            size = (1.25, 2.4) if k % 2 == 0 else (2.4, 1.25)
            m.box(*turn(k, s*3.85, -9.7), 112.2, *size, 4.8, PALE, bottom=False)
            size = (1.25, 1.2) if k % 2 == 0 else (1.2, 1.25)
            m.box(*turn(k, s*3.85, -11.5), 107.6, *size, 6, PALE, bottom=False)

    # Crown: two stepped walls, a sunken plant deck and an open steel grid.
    block(rectangle(0, 0, 23.2, 23.2), 107.6, 112.3, CROWN)
    rim = rectangle(0, 0, 20.6, 20.6)
    inner = rectangle(0, 0, 18.7, 18.7)
    m.sides(rim, 112.3, rim, 114.9, CROWN)
    m.cap(rim, 114.9, PALE, [inner])
    m.sides(inner, 114.9, inner, 116.4, PALE)
    lip = rectangle(0, 0, 18, 18)
    m.cap(inner, 116.4, PALE, [lip])
    m.sides(lip[::-1], 112.3, lip[::-1], 116.4, CROWN)
    if m.detail:
        m.box(-5.6, -5.9, 112.3, 5.6, 3.2, 2.7, metal('858783'), bottom=False)
        m.box(5.2, 1.5, 112.3, 2.8, 6.4, 2.4, metal('92938d'), bottom=False)
        m.box(-5.3, 5.8, 112.3, 3.4, 2.6, 4.2, metal('7f8382'), bottom=False)
    steps = (-7.2, -5.4, -3.6, -1.8, 0, 1.8, 3.6, 5.4, 7.2) if m.detail else (-4.6, 0, 4.6)
    for t in steps:
        high = abs(t) < 5
        for flip in (0, 1):
            w, d = (18, .32) if not flip else (.32, 18)
            x, y = (0, t) if not flip else (t, 0)
            m.box(x, y, 116.5 if high else 116.0, w, d, .4, PALE, bottom=False)

    # Tapered foot and mast, measured to 134 m by lidar.
    m.prism(rectangle(0, 0, 3.0, 3.0), 112.3, 125.8, CROWN, roof=rectangle(0, 0, 1.3, 1.3))
    for w, d in ((4.4, 1.1), (1.1, 4.4)):
        m.prism(rectangle(0, 0, w, d), 116.8, 124, PALE,
                roof=rectangle(0, 0, *(1.9 if n > 2 else .9 for n in (w, d))))
    m.column(0, 0, 125.8, .34, 8.2, metal('b9aaa3'), 6, .12)

    # Street level: tall Mission Street arcade, stone piers and shop glass.
    for i in range(10):
        x = -18.4+i*36.8/9
        m.box(x, 25.9, -2, 1.25, 1.25, 11.2, PALE, top=False, bottom=False)
    for k in range(4):
        y = -21.9 if k == 2 else -22.8
        for i in range(8):
            x = -15.75+i*4.5
            if k != 2 and abs(x) < 5:
                continue
            tone = window('5b6871') if occupied(k, i, 3) < 45 else DARK
            quad(k, (x-1.45, y), (x+1.45, y), .7, 4.4, tone, .07)
            quad(k, (x-1.45, y), (x+1.45, y), 5.5, 8.1, PANE[i % 3], .07)
        # Cornice at the base of the office floors, and the podium parapet.
        yy = -26.6 if k == 2 else -22.8
        half = 19.1
        for a, b in (((-half, half),) if k == 2 else ((-half, -3.5), (3.5, half))):
            quad(k, (a, yy), (b, yy), 9.0, 9.9, PALE, .3)
    if m.detail:
        for x in (-13.8, -4.6, 4.6, 13.8):
            m.light(x, 24.2, 8.4, 6, 'ffcf96')
