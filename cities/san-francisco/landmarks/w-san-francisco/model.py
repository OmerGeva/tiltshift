"""W San Francisco. Two interlocked precast shafts on a street-wall podium.

Local metres. +X runs up Howard Street, +Y up Third Street. See source.json.
"""
from math import hypot
from zlib import crc32
from art import edges, glass, metal, window

PLACE = {'name': 'W San Francisco',
 'at': [-122.40043995, 37.78545719],
 'angle': 45.052,
 'group': 'building',
 'order': 47,
 'view': [0, -2, 45, 17.72, 53, 16],
 'detail': 54,
 'replace': [[[24.89, 19.3], [7.42, 19.45], [7.37, 17.89], [0.88, 17.82], [0.93, 19.37], [-22.48, 19.31],
              [-22.44, 16.21], [-24.7, 16.27], [-24.81, -0.86], [-22.27, -0.67], [-22.4, -3.49],
              [-24.77, -5.78], [-24.89, -13.78], [-19.22, -19.45], [-11.91, -19.45], [-11.88, -18.57],
              [24.68, -19.28]]]}

STONE = 'e8e3db'
TRIM = 'f1ede6'
JOINT = 'c8c3bc'
ROOF = 'b9b8b4'
BRONZE = metal('5b4a44')

# The levels where the lidar sees the deep ledges, one every two floors.
FIRST, MODULE, PAIRS = 25.1, 5.575, 10
SHOULDER = FIRST+MODULE*PAIRS
FIN = 89.1
DEPTH, SPLAY = .72, .38

# Faces of the two shafts. S is the corner tower, N the lower one behind it.
SW, SE, SN = -12.15, 7.4, -1.35
SS, NS, NN = -19.1, -15.95, 17.7
NW, NE = -2.05, 18.05
SHAFT = [(SW, SS), (SE, SS), (SE, NS), (NE, NS), (NE, NN), (NW, NN), (NW, SN), (SW, SN)]
# Above the shoulder each free corner is notched, leaving a thin upright fin.
CROWN = [(SW, SS), (SE, SS), (SE, NS), (NE, NS), (NE, -15.6), (16.45, -13.8), (NE, -12.3),
         (NE, 13.4), (16.4, 15), (NE, 17.35), (NE, NN), (NW, NN), (NW, 17.35), (-.5, 15.03),
         (NW, 13.6), (NW, SN), (SW, SN), (SW, -1.8), (-10.55, -3.6), (SW, -5.2),
         (SW, -15.9), (-10.55, -17.23), (SW, -18.75)]
NOTCHES = [[(NE, -15.6), (NE, -12.3), (16.45, -13.8)], [(NE, 13.4), (NE, 17.35), (16.4, 15)],
           [(NW, 17.35), (NW, 13.6), (-.5, 15.03)], [(SW, -1.8), (SW, -5.2), (-10.55, -3.6)],
           [(SW, -15.9), (SW, -18.75), (-10.55, -17.23)]]
FINS = [[(14.2, NS), (NE, NS), (NE, -15.6), (16.45, -13.8)],
        [(NE, 17.35), (NE, NN), (13.6, NN), (16.4, 15)],
        [(2.4, NN), (NW, NN), (NW, 17.35), (-.5, 15.03)],
        [(-8.3, SN), (SW, SN), (SW, -1.8), (-10.55, -3.6)],
        [(SW, -18.75), (SW, SS), (-8.3, SS), (-10.55, -17.23)],
        [(3.6, SS), (SE, SS), (SE, NS)]]
NORTH = [(SE, NS), (14.2, NS), (NE, -12.3), (NE, 13.4), (13.6, NN), (2.4, NN), (NW, 13.6), (NW, SN), (SE, SN)]
SOUTH = [(-8.3, SS), (3.6, SS), (SE, NS), (SE, SN), (-8.3, SN), (SW, -5.2), (SW, -15.9)]

# Wide recessed bays, then the single windows of the corner piers. Each is
# (axis of the wall plane, plane, centre along the wall, width).
BAYS = ([('y', SS, -5.05, 4.1), ('y', SS, -.2, 4.2), ('y', NS, 11.2, 2.8), ('y', SN, -4.95, 4.1)]
        + [('x', SW, y, 3.75) for y in (-8.35, -12.4)]
        + [('x', NW, y, 3.65) for y in (10.75, 6.7, 2.65)]
        + [('y', NN, x, w) for x, w in ((4.95, 3), (8.15, 2.7), (11.4, 3))]
        + [('x', NE, y, 3.45) for y in (-9.35, -5.3, -1.2, 2.75, 6.7, 10.7)])
SINGLES = ([('y', SS, x, 1.9) for x in (-10.5, 5.45)] + [('y', NS, 15.6, 1.9), ('y', SN, -10.3, 1.9)]
           + [('x', SW, y, 1.9) for y in (-3.4, -17.3)] + [('x', NW, 15.4, 1.9)]
           + [('y', NN, x, 1.9) for x in (15.5, .7)] + [('x', NE, y, 1.9) for y in (-13.9, 15.1)])

# DataSF outline. The cornice reaches past it on the two street fronts only.
PODIUM = [(24.68, 19.3), (7.42, 19.45), (7.37, 17.89), (.88, 17.82), (.93, 19.37), (-22.48, 19.31),
          (-22.44, 16.21), (-24.7, 16.27), (-24.81, -.86), (-22.27, -.67), (-22.4, -3.49),
          (-24.77, -5.78), (-24.89, -13.78), (-19.22, -19.45), (-11.91, -19.45), (-11.88, -18.57),
          (24.68, -19.28)]
CORNICE = [(24.68, 19.3), (7.42, 19.45), (7.37, 17.89), (.88, 17.82), (.93, 19.37), (-23.1, 19.31),
           (-23.1, 16.75), (-25.45, 16.75), (-25.55, -1.4), (-23.1, -1.4), (-23.1, -3.2),
           (-25.5, -5.5), (-25.6, -14.1), (-19.55, -20.1), (-11.3, -20.1), (-11.3, -19.95),
           (24.68, -19.95)]


def occupied(*key, share=.2):
    return crc32(repr(key).encode()) % 1000 < share*1000


def pane(key, dark, share=.2):
    """An occupied room is one opening, so both detail levels light alike."""
    if occupied(*key, share=share):
        return window(('5d5a55', '55585a', '625c52')[crc32(repr(key).encode()) // 1000 % 3])
    return glass(dark)


def inset(ring, d):
    """Move every edge of a counterclockwise ring inwards by d."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n1 = (p[1]-q[1])/a, (q[0]-p[0])/a
        n2 = (q[1]-r[1])/b, (r[0]-q[0])/b
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((q[0]+k*(n1[0]+n2[0]), q[1]+k*(n1[1]+n2[1])))
    return out


def parapet(m, ring, base, top, floor, width, wall, roof, holes=()):
    """Outer face, coping, inner face and the roof behind them."""
    inner = inset(ring, width)
    m.sides(ring, base, ring, top, wall)
    m.cap(ring, top, TRIM, [inner])
    m.sides(inner[::-1], floor, inner[::-1], top, wall)
    m.cap(inner, floor, roof, holes)


def strip(w, s0, s1, z0, z1, paint, a=0., b=None):
    """A wall quad whose two ends may stand at different depths."""
    b = a if b is None else b
    w.model.quad(w.pt(s0, z0, a), w.pt(s1, z0, b), w.pt(s1, z1, b), w.pt(s0, z1, a), paint)


def shelf(w, l, r, z, paint, up=True, deep=DEPTH, splay=SPLAY):
    ring = [w.pt(l, z), w.pt(r, z), w.pt(r-splay, z, -deep), w.pt(l+splay, z, -deep)]
    w.model.quad(*(ring if up else ring[::-1]), paint)


def tall(w, l, r, z0, sill, head, z1, key, share=.12):
    """A two-storey window between a solid sill and head."""
    m = w.model
    if sill > z0:
        strip(w, l, r, z0, sill, STONE)
    strip(w, l, r, head, z1, STONE)
    strip(w, l, l+SPLAY, sill, head, STONE, 0, -DEPTH)
    strip(w, r-SPLAY, r, sill, head, STONE, -DEPTH, 0)
    shelf(w, l, r, sill, TRIM)
    if m.detail:
        shelf(w, l, r, head, JOINT, False)
    mid = (sill+head)/2
    for j, (a, b) in enumerate(((sill, mid), (mid, head))):
        strip(w, l+SPLAY, r-SPLAY, a, b, pane((*key, j), '3b4a55', share), -DEPTH)
    if m.detail:
        c = (l+r)/2
        strip(w, c-.07, c+.07, sill, head, BRONZE, -DEPTH+.08)
        for z in (mid-.45, head-.8):
            strip(w, l+SPLAY, r-SPLAY, z, z+.62, BRONZE, -DEPTH+.04)


def stacked(w, l, r, key):
    """Ten two-floor recesses. Ledge, upper window, spandrel, lower window."""
    m = w.model
    top = FIRST+MODULE*PAIRS
    strip(w, l, l+SPLAY, FIRST, top, STONE, 0, -DEPTH)
    strip(w, r-SPLAY, r, FIRST, top, STONE, -DEPTH, 0)
    strip(w, l+SPLAY, r-SPLAY, FIRST, top, STONE, -DEPTH)
    for k in range(PAIRS):
        t = FIRST+k*MODULE
        shelf(w, l, r, t, TRIM)
        strip(w, l, r, t+4.4, t+MODULE, STONE)
        a, b = l+SPLAY+.1, r-SPLAY-.1
        for j, (z, h) in enumerate(((t+.1, 1.45), (t+2.66, 1.66))):
            strip(w, a, b, z, z+h, pane((*key, k, j), '42525d'), -DEPTH+.05)
        if m.detail:
            shelf(w, l, r, t+4.4, JOINT, False)
            # The spandrel stands a little proud of the glass.
            strip(w, l+SPLAY*.6, r-SPLAY*.6, t+1.6, t+2.58, TRIM, -DEPTH*.62)
            m.quad(w.pt(l+SPLAY*.6, t+2.58, -DEPTH*.62), w.pt(r-SPLAY*.6, t+2.58, -DEPTH*.62),
                   w.pt(r-SPLAY, t+2.58, -DEPTH), w.pt(l+SPLAY, t+2.58, -DEPTH), TRIM)
            c = (l+r)/2
            strip(w, c-.07, c+.07, t, t+4.4, BRONZE, -DEPTH*.62+.05)


def on_wall(w, items):
    """The listed openings that belong to this face, in distance along it."""
    for axis, plane, centre, width in items:
        i = axis == 'y'
        if abs(w.a[i]-plane) < .01 and abs(w.b[i]-plane) < .01:
            lo, hi = sorted((w.a[1-i], w.b[1-i]))
            if lo < centre < hi:
                yield abs(centre-w.a[1-i]), width


def face(w, z0, z1, draw):
    """Solid piers between the recessed bays, with draw() filling each bay."""
    s = 0
    for c, width in sorted(on_wall(w, BAYS)):
        strip(w, s, c-width/2, z0, z1, STONE)
        draw(w, c-width/2, c+width/2, (round(w.a[0]), round(w.a[1]), round(c, 1)))
        s = c+width/2
    strip(w, s, w.length, z0, z1, STONE)


def towers(m):
    base = 12.8
    for w in m.walls(SHAFT):
        face(w, base, FIRST, lambda w, l, r, key: tall(w, l, r, base, 18.6, 23.9, FIRST, (key, 'low')))
        face(w, FIRST, SHOULDER, lambda w, l, r, key: stacked(w, l, r, key))
        floor = MODULE/2
        for c, width in on_wall(w, SINGLES):
            for k in range(-2, 2*PAIRS):
                z = FIRST+k*floor+.5
                key = (round(w.a[0]), round(w.a[1]), round(c, 1), 'single', k)
                w.panel(c, z, width, 1.62, pane(key, '42525d'), .04)
                if m.detail:
                    w.panel(c, z-.12, width+.24, 1.86, BRONZE, .02)
                    w.panel(c, z+1.98, 3.3, .1, JOINT, .025)
    for w in m.walls(CROWN):
        face(w, SHOULDER, FIN, lambda w, l, r, key: tall(w, l, r, SHOULDER, SHOULDER+.12, 87.9, FIN, (key, 'top')))
    # Chamfers behind the fins finish the two octagons.
    for ring in NOTCHES:
        m.cap(ring, SHOULDER, TRIM)
    for ring in FINS:
        m.cap(ring, FIN, TRIM)


def crowns(m):
    grey = metal('9da3a5')
    parapet(m, NORTH, FIN, 90.95, 89.4, .55, STONE, ROOF)
    # A step in the corner tower leaves a narrow ledge below its parapet.
    ledge = [(-7.95, -18.6), (3.4, -18.6), (6.9, -15.75), (6.9, -5.9), (2.35, -1.85), (-8.1, -1.85),
             (-11.65, -5.4), (-11.65, -15.7)]
    m.sides(SOUTH, FIN, SOUTH, 95.7, STONE)
    m.cap(SOUTH, 95.7, TRIM, [ledge])
    wells = [[(-9.1, -9.9), (-2.6, -9.9), (-2.6, -4.7), (-7.4, -4.7), (-9.1, -6.4)],
             [(-7.8, -16), (-2.6, -16), (-2.6, -10.7), (-3.7, -10.7), (-3.7, -14.4), (-7.8, -14.4)]]
    parapet(m, ledge, 95.7, 97.4, 96.25, .6, STONE, ROOF, wells)
    for ring in wells:
        m.sides(ring[::-1], 92.7, ring[::-1], 96.25, JOINT)
        m.cap(ring, 92.7, '8d9395')
    # Square louvred openings high on the two street faces, without the emblem.
    for a, b, c in (((SW, -5.2), (SW, -15.9), 5.2), ((-8.3, SS), (3.6, SS), 5.7)):
        w = m.wall(a, b)
        w.panel(c, 91.3, 2.7, 2.7, JOINT, .03)
        w.panel(c, 91.5, 2.3, 2.3, metal('41514f'), .06)
        if m.detail:
            for z in (89.95, 94.85):
                w.panel(w.length/2, z, w.length, .1, JOINT, .03)
    # Plant behind the parapets and in the open well.
    m.box(-7.9, -8.1, 92.7, 2, 2.6, 4.2, 'd4d8d8', bottom=False)
    m.box(9.8, 11.4, 89.4, 1.9, 3.2, 2, grey, bottom=False)
    m.box(11.6, 8.6, 89.4, 1.2, 8.4, 1.4, 'c9cccb', bottom=False)
    m.box(14.4, 8.4, 89.4, 1.4, 3.2, 2, grey, bottom=False)
    if m.detail:
        m.box(13.1, 15.1, 89.4, 5.8, .9, 1.2, 'c9cccb', bottom=False)
        m.box(3, 3.2, 89.4, 2.2, 2.2, 1.1, grey, bottom=False)
        m.box(13, -8.4, 89.4, 1.6, 2.6, 1, grey, bottom=False)
        m.box(-4.4, -7.3, 92.7, 2, 2, 1.6, grey, bottom=False)
        for x, y in ((1, -7), (3.2, -12.6)):
            m.box(x, y, 96.25, 2.4, 2.4, .7, grey, bottom=False)
            m.column(x, y, 96.95, .8, .25, metal('5f6b70'), 12)
    m.column(-11, -15.6, 96.25, .09, 6.6, metal('d9dcdc'), 6)


def opening(w, c, width, sill, head, key, entry=False):
    """A deep podium bay. The street level may be lit, the floors above rarely."""
    m = w.model
    l, r, d, split = c-width/2, c+width/2, .85, 4.7
    strip(w, l, l+.3, sill, head, STONE, 0, -d)
    strip(w, r-.3, r, sill, head, STONE, -d, 0)
    shelf(w, l, r, sill, TRIM, True, d, .3)
    strip(w, l+.3, r-.3, sill, split, pane((*key, 0), '34424c', 1 if entry else .45), -d)
    strip(w, l+.3, r-.3, split, head, pane((*key, 1), '34424c', .15), -d)
    if m.detail:
        shelf(w, l, r, head, JOINT, False, d, .3)
        strip(w, l+.3, r-.3, split-.2, split+.25, BRONZE, -d+.08)
        for u in (1/3, 2/3):
            s = l+.3+(width-.6)*u
            strip(w, s-.05, s+.05, sill, head, BRONZE, -d+.06)


def podium(m):
    # (edge, number of bays, clear width). Remaining edges are service walls.
    fronts = {7: (4, 3), 11: (2, 2.7), 12: (2, 2.7), 13: (2, 2.5), 15: (7, 3.5)}
    sill, head = .5, 10.4
    for i, (a, b) in enumerate(edges(PODIUM)):
        w = m.wall(a, b)
        if i not in fronts:
            strip(w, 0, w.length, -3, 12, STONE)
            continue
        n, width = fronts[i]
        step = w.length/n
        strip(w, 0, w.length, -3, sill, JOINT)
        strip(w, 0, w.length, head, 12, STONE)
        s = 0
        for j in range(n):
            c = (j+.5)*step
            strip(w, s, c-width/2, sill, head, STONE)
            opening(w, c, width, sill, head, ('podium', i, j), i == 12)
            s = c+width/2
        strip(w, s, w.length, sill, head, STONE)
        if m.detail:
            w.panel(w.length/2, 11.05, w.length, .16, JOINT, .03)
    m.sides(PODIUM, 12, CORNICE, 13, TRIM)
    parapet(m, CORNICE, 13, 13.5, 12.9, .45, TRIM, ROOF)
    # Glass canopy over the corner entrance.
    w = m.wall(PODIUM[12], PODIUM[13])
    w.box(w.length/2, 4.55, 6.4, 1.9, .16, metal('a9b6b8'), .98)


def lounge(m):
    """The octagonal drum at the street corner and its faceted skylight."""
    foot = [(-19.4, -18.95), (SW, -18.95), (SW, -2.7), (-20.2, -2.7), (-24.5, -6.6), (-24.5, -14.1)]
    top = [(-19.2, -18.55), (SW, -18.55), (SW, -3.1), (-20, -3.1), (-24.1, -6.8), (-24.1, -13.9)]
    m.sides(foot, 12.9, top, 16.4, TRIM)
    rim = [(-18.8, -17.7), (SW, -17.7), (SW, -3.9), (-19.6, -3.9), (-23.2, -7.2), (-23.2, -13.5)]
    m.cap(top, 16.4, STONE, [rim])
    peak, wall = (-15.6, -10.4, 18.6), (SW, -10.4, 18.6)
    points = [(*p, 16.42) for p in rim]
    a, b, c, d, e, f = points
    for j, tri in enumerate(((c, d, peak), (d, e, peak), (e, f, peak), (f, a, peak), (a, b, peak))):
        m.tri(*tri, glass(('536c78', '5d7783', '668390', '5d7783', '536c78')[j]))
    m.tri(b, wall, peak, glass('536c78'))
    m.tri(wall, c, peak, glass('536c78'))
    if m.detail:
        for p in (a, d, e, f):
            m.beam(p, peak, .09, metal('ced4d4'), 4)
        for p, q in ((a, b), (c, d), (d, e), (e, f), (f, a)):
            for t in (1/3, 2/3):
                m.beam(tuple(u+(v-u)*t for u, v in zip(p, q)), peak, .05, metal('b4bdbf'), 3)


def terrace(m):
    """The later rooftop bar on Third Street, under a folded steel canopy."""
    x0, x1, y0, y1 = -20.4, NW, -1.35, 17.1
    steel = metal('aeb8bb')
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, 12.9, ring, 17.5, steel)
    m.cap(ring, 17.5, ROOF)
    w = m.wall((x0, y1), (x0, y0))
    n = 6
    for j in range(n):
        w.panel(w.length*(j+.5)/n, 13.2, w.length/n-.25, 2.9, pane(('bar', j), '42545c', j in (1, 4)), .04)
    for x, width in ((-15.6, 6.2), (-5.6, 6.6)):
        m.box(x, 7.8, 17.5, width, 17.6, .85, 'e6e8e7', bottom=False)
        if m.detail:
            for y in (2, 12.5):
                m.box(x, y, 18.35, 1.5, 1.5, 1.2, metal('9da3a5'), bottom=False)
    m.box(-10.7, 7.8, 17.5, 3.4, 17.2, 1.35, metal('8f999a'), bottom=False)
    if m.detail:
        for j in range(8):
            m.box(-10.7, 1+j*2, 18.85, 3.4, .5, .08, metal('6f7a7c'), bottom=False)
    # Seven folds project over the terrace. Draw both sides of the thin plate.
    folds, step = 7, (y1-y0)/7
    for j in range(folds):
        y = y0+j*step
        for (p, zp), (q, zq) in (((y, 16.5), (y+step/2, 17.45)), ((y+step/2, 17.45), (y+step, 16.5))):
            plate = [(-22.3, p, zp), (x0, p, zp), (x0, q, zq), (-22.3, q, zq)]
            m.quad(*plate, metal('c4cccd'))
            if m.detail:
                m.quad(*plate[::-1], metal('8d989a'))
    # Services beside the neighbour, hidden from the streets.
    m.box(19.5, -1.6, 12.9, 2.5, 19, 3.1, metal('a4aaab'), bottom=False)


def build(m):
    podium(m)
    lounge(m)
    terrace(m)
    towers(m)
    crowns(m)
