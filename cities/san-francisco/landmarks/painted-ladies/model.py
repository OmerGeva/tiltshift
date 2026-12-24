"""Painted Ladies, 722 to 710 Steiner Street, from the Grove Street corner uphill.

+Y faces Alamo Square and +X runs downhill, so a viewer in the park sees +X on
the left. Heights below are survey elevations in metres (NAVD88). DATUM turns
them into model heights. It was chosen so that the sidewalk in front of each
house meets the map's smoothed terrain. See source.json for what was measured.
"""
from math import cos, pi, sin
from art import circle, glass, metal, shingle, window

PLACE = {'name': 'Painted Ladies',
 'at': [-122.43276083, 37.77627541],
 'angle': 98.063,
 'group': 'attraction',
 'order': 20,
 'view': [0, 4, 6, 19.72, 63, 87],
 'detail': 54,
 # Five street trees are redrawn at their surveyed spots with measured heights.
 'clear': [[11.9, 11.8, 1.2, 1.2], [2.2, 11.4, 1.2, 1.2], [-6.0, 11.3, 1.2, 1.2], [-12.4, 11.4, 1.2, 1.2], [-20.2, 10.8, 1.2, 1.2]],
 'replace': [[[26.11, -9.5], [26.03, 6.99], [25.22, 6.99], [25.18, 8.25], [23.2, 8.19], [23.24, 6.97],
              [19.02, 8.08], [17.78, 6.92], [17.83, 1.7], [16.88, 1.69], [17.01, -8.12], [20.59, -8.11],
              [20.61, -9.71], [22.0, -10.33]],
             [[9.41, -7.68], [16.3, -7.55], [15.67, 8.5], [11.14, 8.35], [10.97, 10.28], [9.21, 10.21]],
             [[9.08, -7.67], [9.08, 8.28], [8.78, 10.28], [6.94, 10.33], [6.96, 8.23], [2.66, 8.16],
              [2.19, -7.83]],
             [[-0.1, -7.85], [2.19, -7.83], [2.0, 8.04], [-4.46, 7.98], [-4.81, -7.88], [-0.1, -8.68]],
             [[-5.1, 8.17], [-11.56, 8.18], [-11.69, -9.26], [-9.24, -9.25], [-9.2, -7.99],
              [-4.81, -7.88]],
             [[-12.36, 7.91], [-18.95, 7.85], [-18.78, -10.1], [-12.01, -10.14]],
             [[-19.47, 7.77], [-25.83, 7.71], [-26.11, -8.36], [-24.2, -8.38], [-22.09, -10.23],
              [-19.18, -9.48]]]}

DATUM = 62.64
WHITE = 'f4f2ea'
GOLD = metal('c79f45')
LAMP = '6f787c'  # Occupied rooms look like the other panes by day.


class Front:
    """Draw on a street front. s runs to the viewer's right, v toward the park."""

    def __init__(self, m, left):
        self.m, self.left = m, left

    def p(self, s, v, z):
        return (self.left - s, v, z - DATUM)

    def xy(self, s, v):
        return (self.left - s, v)

    def face(self, pts, v, paint):
        q = [self.p(s, v, z) for s, z in pts]
        for a, b in zip(q[1:], q[2:]):
            self.m.tri(q[0], a, b, paint)

    def plate(self, pts, back, front, paint, edge=None):
        """A convex shape cut from board, counterclockwise as seen from the park."""
        self.face(pts, front, paint)
        for (a, c), (b, d) in zip(pts, pts[1:] + pts[:1]):
            if not self.m.detail and (b > a or front - back < .15):
                continue  # From afar only top edges and returns of deep boards show.
            self.m.quad(self.p(a, back, c), self.p(b, back, d),
                        self.p(b, front, d), self.p(a, front, c), edge or paint)

    def bar(self, s0, s1, z0, z1, back, front, paint, edge=None):
        self.plate([(s0, z0), (s1, z0), (s1, z1), (s0, z1)], back, front, paint, edge)

    def block(self, s0, s1, v0, v1, z0, z1, paint, cap=None):
        ring = [self.xy(s1, v0), self.xy(s0, v0), self.xy(s0, v1), self.xy(s1, v1)]
        self.m.prism(ring, z0 - DATUM, z1 - DATUM, paint, cap=cap)

    def wall(self, s0, v0, s1, v1):
        return self.m.wall(self.xy(s0, v0), self.xy(s1, v1))

    def turned(self, s, v, z, r, h, paint, n=6):
        """A finial: neck, bulb and point."""
        x, y = self.xy(s, v)
        z -= DATUM
        if self.m.detail:
            self.m.column(x, y, z, r * .55, h * .4, paint, n, r * .4, cap=False)
            self.m.column(x, y, z + h * .4, r * .4, h * .35, paint, n, r, cap=False)
            self.m.column(x, y, z + h * .75, r, h * .25, paint, n, 0, cap=False)
        else:
            self.m.column(x, y, z, r * .8, h, paint, 4, 0, cap=False)


def sash(w, s, z, width, height, on, frame, pane, transom=None):
    """A sash window. An occupied room keeps its light at both detail levels."""
    m = w.model
    z -= DATUM
    light = window(LAMP) if on else glass(pane)
    if not m.detail:
        w.panel(s, z - .1, width + .26, height + .22, frame, .05)
        w.panel(s, z, width, height, light, .13)
        return
    w.box(s, z - .12, width + .28, .14, height + .26, frame)
    w.box(s, z - .2, width + .4, .26, .1, frame)
    w.panel(s, z, width, height, light, .11)
    w.panel(s, z + height * .5 - .03, width, .07, frame, .15)
    if transom:
        w.panel(s, z + height * .8, width, .06, frame, .15)
        w.panel(s, z + height * .8 + .06, width, height * .2 - .06, glass(transom), .14)


def gable_roof(f, s0, s1, eave, ridge, back, front, paint, hip=0):
    """Two slopes. hip leans the front end of the ridge back from the eave."""
    mid, m = (s0 + s1) / 2, f.m
    a, b = f.p(mid, front - hip, ridge), f.p(mid, back, ridge)
    m.quad(f.p(s0, front, eave), a, b, f.p(s0, back, eave), paint)
    m.quad(a, f.p(s1, front, eave), f.p(s1, back, eave), b, paint)
    if hip:
        m.tri(f.p(s0, front, eave), f.p(s1, front, eave), a, paint)


def rakes(f, s0, s1, eave, ridge, drop, thick, back, front, paint, edge=None):
    mid = (s0 + s1) / 2
    top, low = drop, drop + thick
    f.plate([(s0, eave - low), (mid, ridge - low), (mid, ridge - top), (s0, eave - top)], back, front, paint, edge)
    f.plate([(mid, ridge - low), (s1, eave - low), (s1, eave - top), (mid, ridge - top)], back, front, paint, edge)


def spindles(f, s0, s1, z0, z1, v, paint, n, fat=.45):
    """An open screen of small uprights between two rails."""
    f.bar(s0, s1, z1 - .07, z1, v - .08, v, paint)
    f.bar(s0, s1, z0, z0 + .07, v - .08, v, paint)
    if f.m.detail:
        step = (s1 - s0) / n
        for i in range(n):
            s = s0 + (i + .5) * step
            f.face([(s - step * fat / 2, z0 + .07), (s + step * fat / 2, z0 + .07),
                    (s + step * fat / 2, z1 - .07), (s - step * fat / 2, z1 - .07)], v - .03, paint)


def fan(f, s, z, side, v, paint, size=.55):
    """A curved bracket under the overhanging gable."""
    if not f.m.detail:
        return
    pts = [(s, z), (s + side * size, z), (s + side * size * .45, z - size * .38), (s, z - size)]
    f.plate(pts[::-1] if side > 0 else pts, v - .1, v, paint)


def arch(f, s0, s1, spring, top, back, front, paint, n=8):
    """A board with a round opening cut out of it."""
    r, mid = (s1 - s0) / 2, (s0 + s1) / 2
    n = n if f.m.detail else 4
    pts = [(mid - r * cos(pi * i / n), spring + min(r, top - spring - .1) * sin(pi * i / n)) for i in range(n + 1)]
    for (a, c), (b, d) in zip(pts, pts[1:]):
        f.face([(a, c), (b, d), (b, top), (a, top)], front, paint)
        f.m.quad(f.p(a, back, c), f.p(b, back, d), f.p(b, front, d), f.p(a, front, c), paint)


def post(f, s, v, z0, z1, r, paint, cap=None):
    x, y = f.xy(s, v)
    if f.m.detail:
        f.m.column(x, y, z0 - DATUM, r, z1 - z0, paint, 6, cap=False)
        f.m.box(x, y, z0 - DATUM, r * 2.7, r * 2.7, .16, paint, bottom=False)
        f.m.box(x, y, z1 - DATUM - .2, r * 2.8, r * 2.8, .2, cap or paint)
    else:
        f.m.box(x, y, z0 - DATUM, r * 2, r * 2, z1 - z0, paint, top=False, bottom=False)


# left and right gable edge, ridge, gable plane, rear wall, rear left and right
# edge, rear ridge and sidewalk. Then colors: walls, trim, accent, gable field,
# roof, panes. lit holds the occupied rooms, front windows first.
HOUSES = [
    dict(no=720, l=15.75, r=9.3, ridge=75.05, vf=8.1, back=-7.75, rl=16.2, rr=9.3, high=75.5, walk=62.45,
         wall='cfbd89', trim='fbf1d2', accent='635d44', field='d6c68f', roof='38383c', pane='6d5a48', lit=('ul', 'dc', 'r1')),
    dict(no=718, l=8.95, r=2.7, ridge=75.7, vf=8.1, back=-7.85, rl=9.15, rr=2.2, high=76.1, walk=63.1,
         wall='a1ac92', trim='eeeddc', accent='b3984f', field='b0bda0', roof='3c3c40', pane='5c696b', lit=('uc', 'ur', 'r2', 'door')),
    dict(no=716, add=(-.1, -3.9, -8.7, 74.1), l=2.0, r=-4.45, ridge=76.5, vf=8.0, back=-7.9, rl=2.1, rr=-5.0, high=76.8, walk=63.7,
         wall='fbe2a0', trim='faf7ec', accent='93312c', field='fbe4a6', roof='735850', pane='7f8b90', lit=('up', 'dr', 'r1', 'r3')),
    dict(no=714, add=(-9.2, -11.7, -9.25, 73.6), l=-5.1, r=-11.6, ridge=77.05, vf=8.15, back=-7.95, rl=-4.9, rr=-11.75, high=77.4, walk=64.35,
         wall='ecd4c2', trim='fff0d8', accent='804439', field='f2dfca', roof='864536', pane='5f4238', lit=('uc', 'dl', 'dc', 'r2')),
    dict(no=712, add=(-12.1, -18.8, -10.1, 70.7), l=-12.4, r=-18.9, ridge=77.6, vf=7.9, back=-8.1, rl=-12.1, rr=-19.0, high=78.0, walk=65.0,
         wall='add4de', trim='f1f6f6', accent='7196ab', field='bedde4', roof='3b3d42', pane='56707c', lit=('attic', 'ur', 'door', 'r3')),
    dict(no=710, add=(-19.3, -24.2, -10.2, 71.2), l=-19.5, r=-25.8, ridge=78.05, vf=7.8, back=-8.2, rl=-19.3, rr=-26.2, high=78.3, walk=65.8,
         wall='a4977c', trim='f8f6ef', accent='c79f45', field='aa9b7d', roof='434347', pane='47535a', lit=('up', 'uc', 'dr', 'r1')),
]


def shell(m, h):
    """Walls, foundation and the two offset gable roofs from the survey."""
    f = Front(m, h['l'])
    f.w = h['l'] - h['r']
    f.eave = h['ridge'] - f.w / 2
    f.second = f.eave - 3.25
    f.first = f.second - 3.3
    vf = f.vf = h['vf']
    f.main = vf - 1.35
    f.door = vf - 2.9
    f.landing = vf - 1.95
    f.deep = h['walk'] - 5.2
    porch_left = h['no'] != 720
    f.split = 3.05 if porch_left else f.w - 2.75
    f.a, f.b = (.12, f.split) if porch_left else (f.split, f.w - .12)
    f.c, f.d = (f.split, f.w - .12) if porch_left else (.12, f.split)
    wall = h['wall']
    f.block(.12, f.w - .12, 1.0, f.main, f.second - .25, f.eave + .1, wall, False)
    f.block(f.c, f.d, 1.0, f.main, f.deep, f.second - .2, wall, False)
    f.block(f.a, f.b, 1.0, f.door, f.first - .1, f.second - .2, wall, False)
    f.block(f.a, f.b, 1.0, f.landing, f.deep, f.first, wall, 'b9b0a2')
    rear = Front(m, h['rl'])
    width = h['rl'] - h['rr']
    rise = h['high'] - width / 2
    rear.block(.1, width - .1, h['back'], 1.6, f.deep, rise + .08, wall, False)
    rear.m.tri(rear.p(width - .1, h['back'], rise), rear.p(.1, h['back'], rise), rear.p(width / 2, h['back'], h['high'] - .08), wall)
    roof = shingle(h['roof'])
    gable_roof(f, -.02, f.w + .02, f.eave, h['ridge'], -1.4, vf - .04, roof)
    gable_roof(rear, 0, width, rise, h['high'], h['back'] - .18, 1.75, roof, 2.6)
    # Rear walls face the garden. Sashes only, varied by house.
    w = m.wall(rear.xy(width, h['back']), rear.xy(0, h['back']))
    n = h['no'] // 2 % 3
    left, right, deep, top = h.get('add', (0, 0, 0, 0))
    if deep:
        q = Front(m, left)
        q.block(0, left - right, deep, h['back'] + .1, f.deep, top, wall, 'a8a29a')
        low = m.wall((right, deep), (left, deep))
        low.box(low.length / 2, top - .18 - DATUM, low.length + .16, .3, .22, h['trim'])
    for i, (s, z, a, b) in enumerate([(1.55 + n * .15, f.second + .75, 1.0, 1.6), (width - 1.6, f.second + .75, 1.2, 1.6),
                                      (1.6, f.first + .8, 1.1, 1.7), (width - 1.75, f.first + .7, 1.3, 1.8), (width / 2, rise + .75, .8, 1.1)]):
        u, on = h['rr'] + s, f'r{i}' in h['lit']
        if deep and z < top and right - a < u < left + a:
            if z + b + .3 > top:
                continue
            u = max(right + a / 2 + .25, min(left - a / 2 - .25, u))
            sash(low, u - right, z, a, b, on, h['trim'], h['pane'])
        else:
            sash(w, s, z, a, b, on, h['trim'], h['pane'])
    if m.detail:
        rakes(Front(m, h['rr']), 0, -width, rise, h['high'], -.03, .24, h['back'] - .06, h['back'] - .2, h['trim'])
    return f


def stairs(f, h):
    """The flight climbs between two pedestals, under the overhanging floor."""
    side = {716: '9b302c', 714: 'c6a691', 712: 'b7d5de', 718: 'a7ab95', 720: 'c0ae87', 710: '9d927e'}[h['no']]
    tread = {714: 'a48b70', 710: 'b9b3a8'}.get(h['no'], 'd8d3c8')
    m, a, b = f.m, f.a + .02, f.b - .02
    if b - a > 2.35:
        b = a + 2.35
    f.sa, f.sb = a, b
    foot, end = h['walk'], f.vf + 1.55
    top = f.first
    n = 13 if m.detail else 2
    run, rise = (end - f.landing) / n, (top - foot) / n
    for i in range(n):
        z1, v0 = top - i * rise, f.landing + i * run
        m.quad(f.p(a + .3, v0, z1 - rise), f.p(b - .3, v0, z1 - rise), f.p(b - .3, v0, z1), f.p(a + .3, v0, z1), tread)
        m.quad(f.p(a + .3, v0 + run, z1 - rise), f.p(b - .3, v0 + run, z1 - rise),
               f.p(b - .3, v0, z1 - rise), f.p(a + .3, v0, z1 - rise), tread)
    plinth = f.vf - .1
    for s0, s1 in ((a, a + .34), (b - .34, b)):
        f.block(s0, s1, f.door, plinth, f.deep, top + .5, side, h['trim'])
        f.bar(s0 - .05, s1 + .05, top + .5, top + .6, plinth - .5, plinth + .05, h['trim'])
        z0, z1 = top + .32, foot + .42
        m.quad(f.p(s0, end, z1), f.p(s1, end, z1), f.p(s1, plinth, z0), f.p(s0, plinth, z0), h['trim'] if h['no'] != 716 else side)
        for s, order in ((s0, 1), (s1, -1)):
            q = [f.p(s, plinth, f.deep), f.p(s, end, f.deep), f.p(s, end, z1), f.p(s, plinth, z0)]
            m.quad(*q[::order], side)
        m.quad(f.p(s0, end, f.deep), f.p(s1, end, f.deep), f.p(s1, end, z1), f.p(s0, end, z1), side)


def bay(f, h):
    """The two-storey canted bay with its own apron and window faces."""
    m, no = f.m, h['no']
    trim, accent, lit = h['trim'], h['accent'], h['lit']
    b0, b1 = (f.w - 3.2, f.w - .3) if no != 720 else (.3, 3.2)
    front = f.vf - .28
    ring = [(b0, f.main - .1), (b0 + .55, front), (b1 - .55, front), (b1, f.main - .1)]

    def layer(z0, z1, out, paint, cap=None):
        mid = (b0 + b1) / 2
        r = [f.xy(mid + (s - mid) * (1 + out / 1.45), v + (out if i in (1, 2) else 0)) for i, (s, v) in enumerate(ring)]
        m.prism(r, z0 - DATUM, z1 - DATUM, paint, cap=cap, bottom=out > 0)

    layer(f.first - .55, f.eave - .3, 0, h['wall'], False)
    layer(f.first - .62, f.first - .42, .1, trim)
    layer(f.second - .32, f.second - .02, .16, trim)
    if m.detail:
        layer(f.first + .5, f.first + .6, .06, trim)
        layer(f.second + .55, f.second + .66, .07, trim)
    if no == 710:
        # A white scalloped skirt roof separates the floors on this house alone.
        low = [f.xy(s, v) for s, v in [(b0 - .18, f.main), (b0 + .45, front + .3), (b1 - .45, front + .3), (b1 + .18, f.main)]]
        m.sides(low, f.second - .02 - DATUM, [f.xy(s, v) for s, v in ring], f.second + .56 - DATUM, shingle('f3f1ea'))
    for level, base, high in (('u', f.second + .72, f.eave - .92), ('d', f.first + .66, f.second - .62)):
        for key, (s0, v0), (s1, v1) in zip('lcr', ring, ring[1:]):
            w = f.wall(s0, v0, s1, v1)
            wide = 1.34 if key == 'c' else .66
            glasswork = {716: '6b7787', 712: '8d7f6a', 710: '55465f'}.get(no) if key == 'c' else None
            sash(w, w.length / 2 + (.05 if key == 'r' else -.05 if key == 'l' else 0), base, wide, high - base,
                 level + key in lit, trim, h['pane'], glasswork)
            if m.detail:
                for s in (.09, w.length - .09):
                    w.panel(s, base - .1 - DATUM, .16, high - base + .3, accent if no in (714,) else trim, .04)
                # Apron panels under the sashes carry each house's second color.
                z = (f.second + .1 if level == 'u' else f.first - .3) - DATUM
                tall = .36 if level == 'u' else .66
                if no == 710:
                    if level == 'd':
                        w.panel(w.length / 2, z, w.length - .3, tall, trim, .03)
                        w.panel(w.length / 2, z + .1, w.length - .5, tall - .2, h['wall'], .06)
                elif no in (716, 714, 720) and level == 'u':
                    k = 5 if key == 'c' else 3
                    w.panel(w.length / 2, z - .04, w.length - .1, tall + .08, trim, .03)
                    for i in range(k):
                        w.panel(w.length * (i + 1) / (k + 1), z + .07, .19, .22, accent, .06)
                else:
                    w.panel(w.length / 2, z, w.length - .3, tall, trim, .03)
                    w.panel(w.length / 2, z + .08, w.length - .46, tall - .16, accent if no in (712, 714) else h['wall'] if no != 716 else accent, .06)
    # Garage door beneath the bay, set into the foundation.
    w = f.wall(b0, f.main, b1, f.main)
    door = {716: 'f0e6cc', 712: 'd5e5ea', 710: 'a29681', 714: 'dcc8af', 718: 'c6c7b4', 720: 'bfb2a2'}[no]
    w.panel(w.length / 2, h['walk'] - 1.2 - DATUM, 2.45, f.first - .72 - h['walk'] + 1.2, trim, .03)
    w.panel(w.length / 2, h['walk'] - 1.2 - DATUM, 2.2, f.first - .9 - h['walk'] + 1.2, door, .07)
    if m.detail:
        for i in range(4):
            w.panel(.62 + i * .55, f.first - 1.35 - DATUM, .42, .26, glass('4d585c'), .1)
    return b0, b1


def gable(f, h):
    m, no = f.m, h['no']
    trim, accent = h['trim'], h['accent']
    vf, w, e, top = f.vf, f.w, f.eave, h['ridge']
    mid, back = w / 2, vf - .36
    f.face([(.1, e), (w - .1, e), (mid, top - .1)], back, h['field'])
    rake = {718: 'a0a68d', 714: '874737', 712: accent}.get(no, trim)
    rakes(f, -.08, w + .08, e - .02, top + .06, 0, .2, back - .1, vf + .06, trim, shingle(h['roof']))
    rakes(f, .1, w - .1, e - .02, top - .14, .02, .3, back, vf - .03, rake)
    if no not in (710,):
        rakes(f, .55, w - .55, e - .02, top - .59, 0, .1, back, vf - .14, trim)
    # Cornice, frieze beam and the brackets that carry the overhang.
    f.bar(-.12, w + .12, e - .26, e + .04, f.main - .2, vf + .1, trim)
    f.bar(.02, w - .02, e - .72, e - .26, f.main, vf - .16, trim if no in (714, 710) else h['field'])
    if m.detail:
        for i in range(13):
            s = .2 + (w - .4) * i / 12
            f.bar(s - .07, s + .07, e - .38, e - .27, vf - .2, vf - .03, trim)
        f.bar(.02, w - .02, e - .76, e - .66, vf - .3, vf - .11, trim)
    if no != 710:
        for s, edge in ((.02, 0), (w - .02, 1)):
            f.bar(s - .16, s + .16, e - .3, e + .55, vf - .3, vf + .14, trim)
            if no in (718, 714) or no == 712 and not edge:
                f.turned(s, vf - .08, e + .55, .1, .55, accent if no == 714 else trim)
        f.bar(mid - .1, mid + .1, top - .95, top + .1, vf - .1, vf + .13, trim)
        f.turned(mid, vf, top + .08, .13, 1.0 if no == 712 else .8, '9b795c' if no == 714 else trim)
    # The attic window and what surrounds it is different on every house.
    wide, z, tall = (1.0, e + .62, .95) if no in (712, 710) else (.76, e + .66, .9)
    ww = f.wall(mid - 1.5, back, mid + 1.5, back)
    sash(ww, 1.5, z, wide, tall, 'attic' in h['lit'], trim, h['pane'])
    if no in (712, 710):
        ww.panel(1.5, z - DATUM, .12, tall, trim, .17)
    if m.detail and no != 710:
        ww.box(1.5, z + tall + .1 - DATUM, wide + .7, .3, .13, trim)
        for s in (-1, 1):
            ww.box(1.5 + s * (wide / 2 + .22), z - .1 - DATUM, .13, .24, tall + .2, accent if no == 714 else trim)
        ww.panel(1.5, z - .43 - DATUM, wide + .3, .24, accent if no in (716, 714, 720, 712) else trim, .05)
    if no != 710:
        for d in (-1, 1):
            tri = [(mid + d * 1.0, e + .3), (mid + d * 1.0, e + 1.35), (mid + d * 1.98, e + .3)]
            paint = {716: accent, 720: accent, 712: '5a8298', 714: '804439', 718: trim}[no]
            f.face(tri if d < 0 else tri[::-1], back + .04, paint)
            if no in (720, 718, 714, 712):
                tri = [(mid + d * 1.07, e + .37), (mid + d * 1.07, e + 1.19), (mid + d * 1.83, e + .37)]
                f.face(tri if d < 0 else tri[::-1], back + .08, h['field'] if no != 712 else 'dbe9f2')
    if no == 712 and m.detail:
        for d in (-1, 1):
            for i in range(6):
                s = .42 + i * .47
                f.face([(mid + d * (mid - s) + .09 * cos(a * pi / 3), e + s - .33 + .09 * sin(a * pi / 3)) for a in range(6)], vf + .0, GOLD)
    if no == 710:
        # Gold sunburst, a studded lattice and a white shingled lip.
        f.face([(mid + .56 * cos(pi * i / 8), e + 1.74 + .46 * sin(pi * i / 8)) for i in range(9)], back + .1, GOLD)
        m.quad(f.p(.25, vf - .02, e + .04), f.p(w - .25, vf - .02, e + .04), f.p(w - .6, back, e + .42), f.p(.6, back, e + .42), shingle('f3f1ea'))
        if m.detail:
            for d in (-1, 1):
                for j in range(4):
                    z = e + .52 + j * .28
                    reach = mid - .5 - (z - e)
                    k = int((reach - .72) / .28)
                    f.face([(mid + d * .7 - (0 if d > 0 else reach - .7), z - .03), (mid + d * .7 + (reach - .7 if d > 0 else 0), z - .03),
                            (mid + d * .7 + (reach - .7 if d > 0 else 0), z + .03), (mid + d * .7 - (0 if d > 0 else reach - .7), z + .03)], back + .06, trim)
                    for i in range(max(0, k)):
                        s = mid + d * (.86 + i * .28)
                        f.face([(s - .06, z + .08), (s + .06, z + .08), (s + .06, z + .2), (s - .06, z + .2)], back + .05, GOLD)
                for i in range(9):
                    s = .3 + i * .33
                    x = mid + d * (mid - s)
                    f.face([(x - .07, e + s - .37), (x + .07, e + s - .37), (x + .07, e + s - .23), (x - .07, e + s - .23)], vf + .0, GOLD)


def porch(f, h, b0, b1):
    m, no = f.m, h['no']
    trim, accent, wall = h['trim'], h['accent'], h['wall']
    vf = f.vf
    plane = vf - .3
    left = no != 720
    a, b = (.08, b0) if left else (b1, f.w - .08)
    # Upper window behind the overhang, then the screen across its opening.
    back = f.wall(0, f.main, f.w, f.main)
    s = (a + b) / 2 - (.1 if left else -.12)
    sash(back, s, f.second + .8, .86, f.eave - f.second - 1.95, 'up' in h['lit'], trim, h['pane'])
    corner = .16 if left else f.w - .16
    if no == 710:
        spindles(f, a, b + .35, f.eave - 1.3, f.eave - .74, plane, trim, 17, .42)
        post(f, corner, plane - .12, f.second + .1, f.eave - .72, .1, trim, GOLD)
    else:
        spindles(f, a + .5, b - .15, f.eave - 1.06, f.eave - .74, plane, trim, 9, .5)
        for x, side in ((a + .02, 1), (b + (.45 if left else -.1), -1 if left else 1)):
            fan(f, x, f.eave - .74, side, plane, trim if no != 718 else accent)
        far = f.w - .1 if left else .1
        fan(f, far, f.eave - .74, -1 if left else 1, plane, trim if no != 718 else accent)
        f.bar(corner - .09, corner + .09, f.eave - 1.75, f.eave - .72, f.main, plane, trim)
    # Balcony floor and rail. 716 has a plain parapet and 710 a little pediment.
    f.bar(a - .1, b + .1, f.second - .3, f.second, f.main - .2, vf + .02, trim)
    if no == 716:
        f.bar(a, b, f.second, f.second + .34, plane - .12, plane, trim)
        f.bar(a - .05, b, f.second + .34, f.second + .42, plane - .16, plane + .06, wall)
    elif no == 710:
        p0, p1 = a + .02, a + 1.95
        mid = (p0 + p1) / 2
        f.face([(p0, f.second), (p1, f.second), (mid, f.second + .78)], plane + .1, trim)
        f.face([(p0 + .42, f.second + .1), (p1 - .42, f.second + .1), (mid, f.second + .56)], plane + .14, GOLD)
        gable_roof(f, p0 - .08, p1 + .08, f.second, f.second + .86, f.main, vf - .1, shingle('f3f1ea'))
    else:
        paint = {714: trim, 712: 'c5e0e7'}.get(no, trim)
        spindles(f, a, b, f.second + .02, f.second + .66, plane, paint, {720: 7, 718: 9, 714: 12, 712: 12}[no],
                 {720: .62, 718: .55}.get(no, .42))
        if no in (718, 720) and m.detail:
            f.bar(a, b, f.second + .3, f.second + .37, plane - .06, plane - .01, trim)
        for x in (a + .08, (a + b) / 2, b - .05):
            f.bar(x - .1, x + .1, f.second, f.second + .78, plane - .16, plane + .04, trim)
            if m.detail:
                f.turned(x, plane - .06, f.second + .78, .1, .26, trim)
    # Entrance below. Posts stand on the stair pedestals.
    base, head = f.first + .6, f.second - .3
    p0, p1 = f.sa + .17, f.sb - .17
    cap = GOLD if no in (710, 712) else None
    colour = accent if no == 714 else trim
    dark = f.wall(f.a, f.door, f.b, f.door)
    c = (p0 + p1) / 2 - f.a
    leaf = {720: '6b6257', 718: '51564c', 716: 'f2efe6', 714: '7c4a2c', 712: '6d97a6', 710: 'a0937c'}[no]
    dark.panel(c, f.first - DATUM, 1.5, 2.72, trim, .04)
    dark.panel(c, f.first - DATUM, 1.0, 2.1, leaf, .09)
    lamp = window(LAMP) if 'door' in h['lit'] else glass(h['pane'])
    dark.panel(c, f.first + 2.2 - DATUM, 1.0, .4, lamp, .09)
    if m.detail:
        dark.panel(c, f.first + 1.05 - DATUM, .55, .8, glass('4a4f55'), .13)
    for s in (p0, p1):
        post(f, s, plane - .1, base, head - (.95 if no in (716, 712, 720) else .5), .11, colour, cap)
    if no in (716, 712, 720):
        board = {716: wall, 712: wall, 720: trim}[no]
        arch(f, p0 + .1, p1 - .1, head - .95, head, plane - .2, plane, board)
        for x in (p0, p1):
            f.bar(x - .1, x + .1, head - .95, head, plane - .2, plane, accent if no == 716 else trim)
        if m.detail:
            # A raised archivolt outlines the opening.
            r, x = (p1 - p0) / 2 - .1, (p0 + p1) / 2
            for i in range(8):
                q = [(x - k * cos(pi * j / 8), head - .95 + min(k, .85 + k - r) * sin(pi * j / 8)) for k, j in ((r, i), (r, i + 1), (r + .1, i + 1), (r + .1, i))]
                f.face(q, plane + .04, trim)
        if b0 - p1 > .5 and left:
            spindles(f, p1, b0 + .1, head - .5, head, plane - .02, trim, 4, .5)
        elif not left:
            spindles(f, b1 - .1, p0, head - .42, head, plane - .02, trim, 3, .5)
    else:
        spindles(f, p0, b + .1, head - .5, head, plane, trim, 14 if no != 710 else 10, .42)
        f.bar(p0 - .1, b + .1, head - .12, head, plane - .25, plane + .02, trim)


def chimney(m, u, v, z0, z1, w, d, paint='7d5a4c', pots=1):
    m.box(u, v, z0 - DATUM, w, d, z1 - z0 - .3, paint, bottom=False)
    m.box(u, v, z1 - DATUM - .3, w + .14, d + .14, .18, '3e3a39')
    m.box(u, v, z1 - DATUM - .12, w * .6, d * .6, .12, '2f2f31', bottom=False)


def flue(m, u, v, z0, z1, r, paint):
    m.column(u, v, z0 - DATUM, r, z1 - z0, paint, 6 if m.detail else 4)


def corner_house(m):
    """722 at Grove Street: larger, with blue shingles, a faceted tower and north gables."""
    slate, low, cream, white, ink = '495b79', '536882', 'edece6', 'fbfaf7', '2d3854'
    roof, pane = shingle('75685c'), '405469'
    z = lambda e: e - DATUM
    deep, first, second, frieze, eave = 57.6, 64.0, 67.75, 71.25, 72.0
    # Main block follows the footprint, with its rear bump and Grove Street bay.
    ring = [(26.0, -8.0), (26.0, 6.4), (17.9, 6.4), (17.9, 1.7), (17.0, 1.7), (17.0, -8.1), (20.6, -8.1), (20.6, -9.7), (24.8, -9.7), (24.8, -8.0)]
    m.prism(ring, z(deep), z(second), low, cap=False)
    m.prism(ring, z(second), z(eave), shingle(slate), cap=False)
    m.prism([(26.4, -8.0), (26.4, -4.4), (26.0, -4.4), (26.0, -8.0)], z(deep), z(eave), slate, cap=False)
    # Roofs measured from the returns: front hip, higher rear ridge, two gables.
    e = z(eave)
    def pt(u, v, h):
        return (u, v, z(h))
    a, b = pt(21.5, 2.7, 75.8), pt(21.5, -3.2, 75.8)
    nw, ne, sw, se = pt(26.2, 6.6, eave), pt(26.2, -4, eave), pt(16.8, 6.6, eave), pt(16.8, -4, eave)
    m.tri(nw, sw, a, roof)
    m.quad(ne, nw, a, b, roof)
    m.quad(sw, se, b, a, roof)
    c, d = pt(20.9, -2.7, 76.4), pt(20.9, -6.5, 76.4)
    p, q, r, s = pt(25.6, -1.6, eave), pt(16.7, -1.6, eave), pt(16.7, -10.0, eave), pt(25.6, -10.0, eave)
    m.tri(p, q, c, roof)
    m.quad(q, r, d, c, roof)
    m.tri(r, s, d, roof)
    m.quad(s, p, c, d, roof)
    for v, wide, top, face in ((.6, 3.2, 75.3, 25.6), (-6.9, 3.0, 75.2, 26.45)):
        m.quad(pt(face, v + wide, eave), pt(21.2, v + wide, eave), pt(21.2, v, top), pt(face, v, top), roof)
        m.quad(pt(21.2, v - wide, eave), pt(face, v - wide, eave), pt(face, v, top), pt(21.2, v, top), roof)
        g = face - .3
        m.tri(pt(g, v - wide + .1, eave), pt(g, v + wide - .1, eave), pt(g, v, top - .12), slate)
        for side in (-1, 1):
            m.beam(pt(face, v + side * wide, eave), pt(face, v, top), .13, cream, 4)
        w = m.wall((g, v - 1), (g, v + 1))
        sash(w, 1, eave + .75, .9, 1.1, False, cream, pane)
    # The rear gable oversails the cutaway corner, so close its underside.
    m.box(25.6, -6.9, e - .16, 1.5, 6.1, .16, cream)
    x = Front(m, 25.6)
    x.turned(0, .6, 75.3, .13, .8, slate)
    # The cornice wraps a navy band with small light and dark insets.
    walls = [((26.0, -4.4), (26.0, 6.4)), ((26.0, 6.4), (22.1, 6.4)), ((17.9, 3.5), (17.9, 1.7)), ((17.0, 1.7), (17.0, -8.1)), ((26.4, -8.0), (26.4, -4.4))]
    def bands(p, q, scrolls=True):
        w = m.wall(p, q)
        w.box(w.length / 2, z(eave) - .12, w.length + .25, .5, .14, cream)
        w.panel(w.length / 2, z(frieze), w.length, .62, ink, .05)
        if m.detail and scrolls:
            n = max(2, round(w.length / .52))
            for i in range(n):
                s = w.length * (i + .5) / n
                w.panel(s, z(frieze) + .15, w.length / n * .69, .3, white, .08)
                w.panel(s, z(frieze) + .23, w.length / n * .32, .14, ink, .105)
        w.box(w.length / 2, z(second) - .1, w.length + .1, .2, .24, cream)
        w.box(w.length / 2, z(first) + .28, w.length + .06, .14, .14, cream)
        if m.detail:
            for s in (.1, w.length - .1):
                w.panel(s, z(first) + .4, .18, 7.2, cream, .04)
        return w
    lit = {(0, 1, 1), (0, 3, 0), (1, 0, 1), (1, 0, 0), (3, 1, 1), (3, 2, 0)}
    for i, (p, q) in enumerate(walls):
        w = bands(p, q, i in (0, 1, 4))
        n = {0: 4, 1: 1, 2: 0, 3: 3, 4: 2}[i]
        for j in range(n):
            s = w.length * (j + .5) / n if i != 1 else 2.05
            sash(w, s, second + 1.0, .95, 2.05, (i, j, 1) in lit, cream, pane)
            if i != 1:
                sash(w, s, first + .85, .95, 2.05, (i, j, 0) in lit, cream, pane)
    w = m.wall((20.6, -9.7), (24.8, -9.7))
    for j in range(2):
        sash(w, 1.1 + j * 2, second + 1.0, 1.0, 1.9, j == 0, cream, pane)
        sash(w, 1.1 + j * 2, first + .7, 1.1, 2.0, j == 1, cream, pane)
    # Tower. An eight-sided upper stage over a wider ground-floor bay.
    tx, ty = 19.6, 5.1
    k = pi / 8
    upper = circle(tx, ty, 1.95, 8, k)
    lower = circle(tx, ty + .55, 2.45, 8, k)
    m.prism(lower, z(deep), z(second) - .35, low, cap=False)
    m.sides(circle(tx, ty + .55, 2.68, 8, k), z(second) - .35, upper, z(second) + .3, shingle('41465b'))
    m.prism(upper, z(second) - .1, e, shingle(slate), cap=False)
    m.column(tx, ty, z(frieze), 2.0, .62, ink, 8, cap=False, phase=k)
    m.column(tx, ty, e - .14, 2.3, .14, cream, 8, phase=k)
    m.column(tx, ty, e, 2.36, 3.75, roof, 8, 0, cap=False, phase=k)
    x = Front(m, tx)
    x.turned(0, ty, 75.55, .17, .95, '60647a')
    up = m.walls(upper)
    down = m.walls(lower)
    for i, on in ((0, 0), (1, 1), (2, 1), (3, 0), (7, 0)):
        w = up[i]
        sash(w, w.length / 2, second + .95, .92, 2.15, on, cream, pane)
        w.box(w.length / 2, z(second) + .45, w.length + .06, .14, .16, cream)
        if m.detail:
            for s in (.07, w.length - .07):
                w.panel(s, z(second) + .6, .15, 2.85, cream, .04)
            for j in range(3):
                s = w.length * (j + .5) / 3
                w.panel(s, z(frieze) + .15, .32, .32, white, .09)
                w.panel(s, z(frieze) + .23, .16, .16, ink, .115)
        if i != 7:
            w = down[i]
            sash(w, w.length / 2, first + .75, 1.15, 2.0, i == 2, cream, pane)
            w.panel(w.length / 2, z(second) - .62, w.length, .27, ink, .04)
            w.box(w.length / 2, z(first) + .4, w.length + .04, .14, .14, cream)
            if m.detail:
                for s in (.09, w.length - .09):
                    w.panel(s, z(first) + .5, .17, 2.75, cream, .04)
                w.panel(w.length / 2, z(first) - .45, w.length - .4, .55, cream, .03)
                w.panel(w.length / 2, z(first) - .38, w.length - .56, .41, slate, .06)
    # Small gablet over the lower bay.
    x = Front(m, 20.35)
    x.face([(0, second - .32), (1.5, second - .32), (.75, second + .28)], ty + 3.02, cream)
    x.face([(.35, second - .22), (1.15, second - .22), (.75, second + .1)], ty + 3.05, GOLD)
    # Glazed entrance pavilion with a balcony on top.
    x = Front(m, 25.6)
    v1, wide = 8.0, 3.1
    x.block(0, wide, 6.3, v1, deep, first + .55, low)
    x.block(0, wide, 6.3, v1, first + .55, second, slate, '989692')
    x.bar(-.15, wide + .15, second - .12, second + .1, 6.3, v1 + .15, cream)
    w = x.wall(0, v1, wide, v1)
    w.panel(wide / 2, z(second) - .62, wide, .48, ink, .03)
    if m.detail:
        for i in range(4):
            w.panel(.4 + i * .77, z(second) - .5, .5, .16, white, .06)
    sash(w, .95, first + .75, 1.3, 2.05, False, cream, '3f4d4d')
    w.panel(2.35, z(first) - .1, .95, 3.2, cream, .05)
    w.panel(2.35, z(first), .78, 2.2, '7a2527', .09)
    w.panel(2.35, z(first) + 2.3, .78, .5, window(LAMP), .09)
    side = m.wall((25.6, 6.4), (25.6, v1))
    sash(side, .8, first + .75, 1.0, 2.05, False, cream, '3f4d4d')
    spindles(x, 0, wide, second + .1, second + .72, v1 - .02, cream, 12, .45)
    m.box(25.55, 7.2, z(second) + .62, .08, 1.5, .08, cream)
    if m.detail:
        for i in range(5):
            m.box(25.55, 6.6 + i * .27, z(second) + .1, .07, .08, .54, cream, top=False, bottom=False)
    for s in (.08, wide / 2 + .1, wide - .08):
        x.bar(s - .1, s + .1, second + .1, second + .86, v1 - .18, v1 + .03, cream)
        x.turned(s, v1 - .08, second + .86, .1, .28, white)
    # Short entrance flight at the lower grade.
    foot = 61.75
    n = 10 if m.detail else 3
    run = 2.4
    rise = (first - foot) / (n + 1)
    for i in range(n):
        h = first - (i + 1) * rise
        x.block(1.70, 3.0, v1, v1 + run * (i + 1) / n, deep, h, 'b7b3aa')
    if m.detail:
        # The entrance at Grove has an open railing in place of the tall
        # cheek walls that frame the flights farther up Steiner.
        iron = metal('3d4350')
        for side in (1.76, 2.94):
            for i in range(n):
                v = v1 + run * (i + .5) / n
                h = first - rise * (i + 1)
                radius = .055 if i in (0, n - 1) else .022
                m.beam(x.p(side, v, h - .04), x.p(side, v, h + .85), radius, iron, 4)
            for height in (.32, .84):
                m.beam(x.p(side, v1, first - .5 * rise + height),
                       x.p(side, v1 + run, foot + .5 * rise + height), .04, iron, 4)
    chimney(m, 17.55, 2.9, 66.0, 74.5, .72, 1.1)
    chimney(m, 19.9, -7.3, 74.6, 76.5, .8, .6)


def build(m):
    corner_house(m)
    for h in HOUSES:
        f = shell(m, h)
        stairs(f, h)
        b0, b1 = bay(f, h)
        gable(f, h)
        porch(f, h, b0, b1)
    # Rooftop pieces that stand clear of the ridges in the laser survey.
    chimney(m, 12.1, -7.6, 74.6, 77.2, .75, .7)
    chimney(m, 5.2, -7.5, 75.2, 77.1, .9, .6)
    chimney(m, -1.8, -7.7, 75.9, 78.3, .9, .6)
    chimney(m, -16.0, -8.0, 77.0, 79.6, .8, .6, '4a4545')
    flue(m, -4.2, 3.4, 73.4, 76.15, .17, 'b9b08f')
    flue(m, -18.7, 3.2, 74.4, 78.6, .13, '66696b')
    chimney(m, -25.6, 2.8, 74.9, 76.4, .6, .6, '8c5a48')
    flue(m, -25.6, 2.8, 76.3, 79.4, .12, '85888a')
    # Canopy tops from the survey. All five stay below the second-floor sills.
    with m.drape():
        for u, v, tall, kind in ((11.9, 11.8, 6.2, 'Metrosideros excelsa'), (2.2, 11.4, 5.7, 'Ficus'), (-6.0, 11.3, 5.2, 'Ficus'),
                                 (-12.4, 11.4, 5.9, 'Ficus'), (-20.2, 10.8, 5.5, 'Ficus')):
            m.tree(u, v, 0, tall, kind)
    # Skylights: thin glazed boxes lying on the slopes.
    for u, v, ridge, mid in ((8.0, -2.6, 76.1, 5.67), (8.0, .4, 76.1, 5.67), (-20.2, 1.0, 78.05, -22.65), (-20.2, -.8, 78.3, -22.75), (15.2, 3.7, 75.05, 12.52)):
        h = ridge - abs(u - mid) - DATUM
        k = 1 if u > mid else -1
        q = [(u - .45, v - .4, h + k * .45 + .15), (u + .45, v - .4, h - k * .45 + .15), (u + .45, v + .4, h - k * .45 + .15), (u - .45, v + .4, h + k * .45 + .15)]
        m.quad(*q, glass('8fa3ad'))
        if m.detail:
            for a, b in zip(q, q[1:] + q[:1]):
                m.quad((a[0], a[1], a[2] - .3), (b[0], b[1], b[2] - .3), b, a, 'd6d6d2')
