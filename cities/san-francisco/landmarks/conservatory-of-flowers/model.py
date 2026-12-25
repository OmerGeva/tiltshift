"""Conservatory of Flowers. Local measurements in metres. See source.json.

The building is symmetric about x=0. Its long wings run along y=AXIS, with
pavilions turned south at both ends and a two-stage dome at the crossing.
"""
from math import ceil, floor, hypot, pi
from art import edges, glass, rectangle, warm

PLACE = {'name': 'Conservatory of Flowers',
 'at': [-122.46023664, 37.77262569],
 'angle': 6.169,
 'group': 'attraction',
 'order': 14,
 'view': [0, -3, 5, 18.85, 58, -30],
 'detail': 54,
 'replace': [[[-3.36, 16.74], [-3.38, 18.87], [-25.57, 18.79], [-25.53, 13.02], [-31.84, 12.96],
              [-31.8, 7.1], [-5.95, 7.22], [-8.67, 4.17], [-34.51, 4.21], [-35.65, 5.34],
              [-37.69, 3.25], [-36.64, 2.19], [-36.8, -14.56], [-35.25, -16.1], [-32.89, -16.14],
              [-32.92, -17.21], [-27.38, -16.24], [-25.69, -14.56], [-25.67, -6.8], [-8.86, -6.77],
              [-5.47, -10.08], [-3.79, -10.08], [-3.8, -17.03], [-1.46, -17.03], [-1.47, -18.65],
              [1.67, -18.67], [1.68, -17.03], [3.9, -17.04], [3.89, -10.06], [5.88, -10.05],
              [8.79, -6.76], [25.94, -6.73], [25.97, -14.61], [27.61, -16.18], [32.99, -17.27],
              [33.01, -16.19], [35.38, -16.19], [36.96, -14.51], [36.99, 2.24], [37.98, 3.15],
              [35.93, 5.4], [34.48, 4.09], [8.92, 4.14], [5.85, 7.47], [19.41, 7.44], [19.43, 16.28]]]}

FRAME = 'f1f2ec'
WALL = 'e4e8e2'
PANE = 'cbd7d2'
GLAZE = 'd3dedb'
SHADE = '62746f'
BASE = 'b9aea0'
DECK = 'a5a7a1'
LIT = warm('d9d3bd')

AXIS = -1.3      # centre line of the wings and dome
HALF = 5.85      # wing and pavilion half width at the eaves
END = 31.35      # centre line of each end pavilion
SOUTH = -16.75   # south eave of the pavilions
# Inset from the eave and height, from the laser cross sections.
VAULT = [(0, 1.45), (.35, 2.1), (.95, 2.95), (1.9, 3.75), (3.2, 4.5), (4.5, 5.05), (5.78, 5.42)]
SKIRT = [(9.4, 5.75), (8.55, 6.95), (7.9, 7.7), (7.2, 8.35), (6.3, 8.85), (5.5, 9.2)]
DOME = [(5.15, 11.85), (4.5, 13.4), (3.95, 14.5), (3.4, 15.2), (2.45, 16.0), (1.45, 16.6), (.55, 16.98)]


def wing_ring(side, d):
    """Open outline of one wing and its pavilion, inset by d, outside on the right."""
    k = 1-d/HALF
    n, s, e = AXIS+HALF-d, AXIS-HALF+d, SOUTH+d
    out, inn = END+HALF-d, END-HALF+d
    p = [(8.6, n), (out-1.6*k, n), (out, n-1.6*k), (out, e+2.1*k), (out-2.1*k, e),
         (inn+2.1*k, e), (inn, e+2.1*k), (inn, s), (8.6, s)]
    return p[::-1] if side > 0 else [(-x, y) for x, y in p]


def cut_square(h):
    """The dome plan, a square with cut corners. The cut grows toward the ground."""
    c = 1.5+(h-5.15)*.518 if h > 5.15 else 1.5*h/5.15
    p = [(-h+c, -h), (h-c, -h), (h, -h+c), (h, h-c), (h-c, h), (-h+c, h), (-h, h-c), (-h, -h+c)]
    return [(x, y+AXIS) for x, y in p]


def spans(ring, closed):
    pairs = list(edges(ring))
    return pairs if closed else pairs[:-1]


def shell(m, tiers, closed, pitch, rib=.15, middle=(0, AXIS)):
    """Curved glazing between level outlines, with raised arches and glazing bars.

    Arches are spaced from the middle, so they line up from eave to ridge.
    """
    for (r1, z1), (r2, z2) in zip(tiers, tiers[1:]):
        for (a, b), (c, d) in zip(spans(r1, closed), spans(r2, closed)):
            m.quad((*a, z1), (*b, z1), (*d, z2), (*c, z2), glass(GLAZE))
            if not m.detail:
                continue
            length = hypot(b[0]-a[0], b[1]-a[1])
            ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
            run = (c[0]-a[0])*-uy+(c[1]-a[1])*ux
            slope = hypot(run, z2-z1)
            # Outward normal, lifted clear of the panes.
            nx, ny, nz = uy*(z2-z1)/slope*.08, -ux*(z2-z1)/slope*.08, run/slope*.08
            lo, hi = (c[0]-a[0])*ux+(c[1]-a[1])*uy, (d[0]-a[0])*ux+(d[1]-a[1])*uy

            def at(s, t):
                return (a[0]+ux*s-uy*run*t+nx, a[1]+uy*s+ux*run*t+ny, z1+(z2-z1)*t+nz)
            origin = (middle[0]-a[0])*ux+(middle[1]-a[1])*uy
            left, right = min(0, lo), max(length, hi)
            for i in range(ceil((left-origin)/pitch-.5), floor((right-origin)/pitch-.5)+1):
                s = origin+(i+.5)*pitch
                # Each arch stays in its own plane between the hips and valleys.
                start, stop = 0, 1
                if s < 0: start = s/lo
                if s > length: start = (s-length)/(hi-length)
                if s < lo: stop = s/lo
                if s > hi: stop = (length-s)/(length-hi)
                if stop-start > .1:
                    # A small lap closes the joint where two tiers bend.
                    start, stop = start-.03, stop+.03
                    m.quad(at(s-rib/2, start), at(s+rib/2, start),
                           at(s+rib/2, stop), at(s-rib/2, stop), FRAME)
            t = .085/slope
            m.quad(at(0, 0), at(length, 0), at(length+(hi-length)*t, t), at(lo*t, t), FRAME)
        if m.detail:
            for a, c in zip(r1, r2):
                m.beam((*a, z1), (*c, z2), .085, FRAME, 4)


def band(m, ring, z, h, tint, closed=True):
    for a, b in spans(ring, closed):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)


def eave(m, inner, outer, z, h, closed=True):
    """A projecting gutter with a visible underside."""
    band(m, outer, z, h, FRAME, closed)
    for (a, b), (c, d) in zip(spans(inner, closed), spans(outer, closed)):
        m.quad((*c, z), (*a, z), (*b, z), (*d, z), WALL)
        m.quad((*c, z+h), (*d, z+h), (*b, z+h), (*a, z+h), FRAME)


def bays(m, ring, closed, z, h, pitch, lamps, skip=lambda x, y: False):
    """Tall panes between white posts. Lit rooms match at both detail levels."""
    n = 0
    for a, b in spans(ring, closed):
        face = m.wall(a, b)
        count = max(1, round(face.length/pitch))
        w = face.length/count
        for i in range(count):
            n += 1
            s = w*(i+.5)
            if skip(*face.xy(s)):
                continue
            on = (n*7+n//5) % 23 in lamps
            if m.detail:
                if h > 1.5:
                    face.arch(s, z, w-.24, h, LIT if on else glass(PANE), .04, 4)
                else:
                    face.panel(s, z, w-.24, h, LIT if on else glass(PANE), .04)
            elif on:
                face.panel(s, z, w-.24, h, LIT, .04)


def ridge(m, a, b, z):
    """Ridge board with the iron cresting that runs along every roof."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = hypot(dx, dy)
    x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
    m.box(x, y, z-.12, *((length, .24) if abs(dx) > abs(dy) else (.24, length)), .22, FRAME, bottom=False)
    if m.detail:
        count = round(length/.75)
        for i in range(count):
            t = (i+.5)/count
            m.column(a[0]+dx*t, a[1]+dy*t, z+.1, .17, .34, FRAME, 4, upper=0)


def gable(m, x, y0, y1, half, z, eaves, peak, front, turn=0, over=.25):
    """Small gabled volume running from y0 back to y1. turn is in quarter turns."""
    def at(u, v):
        u, v = [(u, v), (-v, u), (-u, -v), (v, -u)][turn]
        return (x+u, AXIS+v)
    ring = [at(-half, y0), at(half, y0), at(half, y1), at(-half, y1)]
    m.prism(ring, z, eaves, WALL, cap=False)
    m.tri((*ring[0], eaves), (*ring[1], eaves), (*at(0, y0), peak), WALL)
    w, f, top = half+over, y0-over, peak+.1
    low = eaves-over*(peak-eaves)/half+.1
    for s in (-1, 1):
        a, b, c, d = at(s*w, f), at(s*w, y1), at(0, y1), at(0, f)
        q = [(*a, low), (*b, low), (*c, top), (*d, top)]
        m.quad(*(q if s > 0 else q[::-1]), glass(GLAZE) if m.detail else FRAME)
        g = [(*a, low-.2), (*d, top-.2), (*d, top), (*a, low)]
        m.quad(*(g if s < 0 else g[::-1]), FRAME)
        if m.detail:
            m.beam((*a, low), (*b, low), .07, FRAME, 4)
    if m.detail:
        m.beam((*at(0, f), top), (*at(0, y1), top), .09, FRAME, 4)
    front(m.wall(ring[0], ring[1]))


def half_building(m, side):
    levels = VAULT if m.detail else [VAULT[i] for i in (0, 2, 4, 6)]
    shell(m, [(wing_ring(side, d), z) for d, z in levels], False, 1.3,
          middle=(side*END, AXIS))
    wall = wing_ring(side, .2)
    band(m, wing_ring(side, .12), -1, 1.4, BASE, False)
    band(m, wall, .4, .95, WALL, False)
    bays(m, wall, False, .52, .68, 1.3, (4, 11))
    eave(m, wall, wing_ring(side, -.1), 1.29, .18, False)
    ridge(m, (side*8.9, AXIS), (side*(END-1.6), AXIS), 5.45)
    ridge(m, (side*END, SOUTH+HALF), (side*END, AXIS-1.6), 5.45)

    # Pyramid roof where the wing meets its pavilion.
    x = side*END
    m.box(x, AXIS, 4.7, 3.3, 3.3, .85, WALL, bottom=False)
    m.box(x, AXIS, 5.55, 3.6, 3.6, .2, FRAME)
    tiers = [([(x+u*r, AXIS+v*r) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z)
             for r, z in ((1.6, 5.75), (1.12, 6.75), (.62, 7.5), (.2, 7.95))]
    shell(m, tiers, True, .8, .08, (x, AXIS))
    m.column(x, AXIS, 7.9, .24, .25, FRAME, 6)
    m.column(x, AXIS, 8.15, .13, .75, FRAME, 5, upper=0)

    # Garden door in the south end.
    def door(face):
        face.panel(face.length/2, .1, 1.5, 2.2, glass(SHADE), .04)
        if m.detail:
            face.box(face.length/2, .1, .1, .1, 2.2, FRAME, .05)
            face.box(face.length/2, 1.0, 1.5, .1, .12, FRAME, .05)
    gable(m, x, -16.6, -12.0, 1.3, -1, 2.55, 3.25, door)

    # Diagonal lobby on the outer north corner.
    a = side*pi/4
    m.box(side*36.2, 3.55, -1, 2.9, 2.6, 3.75, WALL, -a, bottom=False)
    m.box(side*36.2, 3.55, 2.75, 3.2, 2.9, .2, FRAME, -a)
    c, s = side*.7071, .7071
    u, v = side*36.2+1.3*c, 3.55+1.3*s
    face = m.wall((u+.7*s, v-.7*c), (u-.7*s, v+.7*c))
    face.panel(.7, .1, 1.3, 2.2, glass(SHADE), .04)


def dome(m):
    wall = cut_square(9.1)
    band(m, cut_square(9.16), -1, 1.4, BASE)
    band(m, wall, .4, 5.3, WALL)

    def joined(x, y):
        return abs(y-AXIS) < 5.4 and abs(x) > 8.9 or y < -10 and abs(x) < 4.1 or y > 7 and abs(x) < 5
    bays(m, wall, True, .75, 4.1, 1.3, (3, 9, 16), joined)
    # Latticed ventilators form a dark dashed line below the eaves.
    if m.detail:
        for face in m.walls(wall):
            count = round(face.length/1.3)
            face.row(count, 5.05, .42, face.length/count-.22, SHADE)
            for i in range(count+1):
                face.box(face.length*i/count, .4, .17, .14, 5.2, FRAME, .03)
    else:
        for face in m.walls(wall):
            face.panel(face.length/2, 5.05, face.length-.2, .42, '9aa6a2')
    eave(m, wall, cut_square(9.52), 5.6, .18)
    pick = (lambda p: p) if m.detail else (lambda p: p[::2] + ([] if len(p) % 2 else p[-1:]))
    shell(m, [(cut_square(h), z) for h, z in pick(SKIRT)], True, 1.35)

    # Balcony, clerestory drum and upper dome.
    drum = cut_square(5.0)
    eave(m, drum, cut_square(5.75), 9.14, .2)
    band(m, drum, 9.3, 2.35, WALL)
    for i, face in enumerate(m.walls(drum)):
        count = 3 if i % 2 == 0 else 1
        for j in range(count):
            s = face.length*(j+.5)/count
            w = face.length/count-.35
            face.panel(s, 9.75, w, .72, glass('a9b8b3'), .04)
            face.panel(s, 10.66, w, .62, glass(PANE), .04)
            if m.detail:
                face.box(s-w/2-.17, 9.34, .2, .22, 2.3, FRAME, .06)
                # Crossed glazing bars of the lower lights.
                for k in range(2):
                    u = s-w/2+w*k/2
                    for p, q in ((0, 1), (1, 0)):
                        m.beam(face.pt(u, 9.75+.72*p, .07), face.pt(u+w/2, 9.75+.72*q, .07), .03, FRAME, 3)
    eave(m, drum, cut_square(5.36), 11.62, .25)
    if m.detail:
        rail = cut_square(5.7)
        m.edge(rail, 10.1, .035, FRAME, 3)
        for (a, b) in edges(rail):
            for i in range(3):
                x, y = a[0]+(b[0]-a[0])*i/3, a[1]+(b[1]-a[1])*i/3
                m.beam((x, y, 9.3), (x, y, 10.1), .035, FRAME, 3)
    shell(m, [(cut_square(h), z) for h, z in pick(DOME)], True, 1.3)
    m.cap(cut_square(.55), 16.98, FRAME)

    # Turned finial, measured top at 20.9 m.
    if m.detail:
        m.lathe(0, AXIS, [(.95, 16.85), (.62, 17.2), (.42, 17.7), (.66, 17.9), (.6, 18.1), (.34, 18.25),
                          (.42, 18.7), (.2, 19.3), (.26, 19.45), (.11, 19.6), (.08, 20.5)], FRAME, 8)
        m.ellipsoid(0, AXIS, 20.68, .22, .22, .22, FRAME, 6, 4)
    else:
        m.column(0, AXIS, 16.85, .75, 1.3, FRAME, 6, upper=.45)
        m.column(0, AXIS, 18.15, .4, 2.75, FRAME, 5, upper=.06)

    def light(face):
        for i in range(3):
            tint = glass(SHADE)
            if m.detail:
                face.arch(face.length*(i+.5)/3, 6.1, .74, 2.1, tint, .04, 4)
        if not m.detail:
            face.panel(face.length/2, 6.2, 2.3, 1.7, tint, .04)
        if m.detail:
            face.box(face.length/2, 7.0, 2.6, .1, .12, FRAME, .06)
    for turn in (0, 1, 3):
        gable(m, 0, -9.3, -5.0, 1.45, 5.7, 8.35, 9.1, light, turn)


def entrance(m):
    base = rectangle(0, -13.6, 8.1, 7.0)
    m.prism(base, -1, .4, BASE, cap=False)
    m.prism(base, .4, 3.35, WALL, cap=False)
    for i, face in enumerate(m.walls(base)):
        if i == 2:
            continue
        count = 6
        for j in range(count):
            if i == 0 and j in (2, 3):
                continue
            s = face.length*(j+.5)/count
            on = (i, j) in ((0, 1), (1, 3), (3, 4))
            if m.detail or on:
                face.panel(s, .55, face.length/count-.2, 2.1, LIT if on else glass(PANE), .04)
            if m.detail:
                face.panel(s, 2.8, face.length/count-.2, .35, SHADE, .04)
    low = [(-4.25, -17.3), (4.25, -17.3), (4.25, -10.2), (-4.25, -10.2)]
    high = [(-1.5, -15.6), (1.5, -15.6), (1.5, -10.2), (-1.5, -10.2)]
    eave(m, base, low, 3.27, .16)
    shell(m, [(low, 3.43), (high, 4.45)], True, 1.3)

    # Raised nave with a hood carried over the doors.
    def hood(face):
        for i in range(4):
            face.panel(face.length*(i+.5)/4, 3.4, .6, 1.15, glass(SHADE), .04)
    gable(m, 0, -17.2, -8.9, 1.5, 3.1, 4.65, 5.25, hood)
    m.cap(rectangle(0, -17.8, 3, 1.4)[::-1], 3.1, WALL)
    ridge(m, (0, -18.7), (0, -10.3), 5.42)
    for x in (-1.38, 1.38):
        m.box(x, -18.35, -1, .2, .2, 4.1, FRAME, bottom=False)
        if m.detail:
            m.beam((x, -17.1, 2.2), (x, -18.3, 3.05), .07, FRAME, 4)
    face = m.wall((-1.35, -17.12), (1.35, -17.12))
    face.panel(1.35, 0, 2.6, 3.05, warm('8f8a72'), .03)
    if m.detail:
        for s in (.05, .7, 1.35, 2.0, 2.65):
            face.box(s, 0, .1, .1, 3.05, FRAME, .06)
        for z in (.0, .95, 2.25):
            face.box(1.35, z, 2.7, .1, .13, FRAME, .06)
    m.light(0, -19.2, 2.6, 5, 'ffcf95')


def greenhouse(m, x0, x1, y0, y1, low, peak):
    """Plain working glasshouse behind the display wings."""
    y = (y0+y1)/2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -1, low, WALL, cap=False)
    for x, s in ((x0, -1), (x1, 1)):
        a, b = (x, y0, low), (x, y1, low)
        m.tri(*((a, b, (x, y, peak)) if s > 0 else (b, a, (x, y, peak))), WALL)
    for q in ([(x0, y0, low), (x1, y0, low), (x1, y, peak), (x0, y, peak)],
              [(x1, y1, low), (x0, y1, low), (x0, y, peak), (x1, y, peak)]):
        m.quad(*q, glass('c3cfcb'))
    if m.detail:
        m.box((x0+x1)/2, y, peak-.06, x1-x0, .22, .16, FRAME, bottom=False)
        count = round((x1-x0)/2.2)
        for i in range(count+1):
            x = x0+(x1-x0)*i/count
            for v in (y0, y1):
                m.beam((x, v, low+.02), (x, y, peak+.02), .055, FRAME, 3)
        for a, b in ((0, 1), (2, 3)):
            face = m.wall(ring[a], ring[b])
            face.row(count, .9, low-1.2, (x1-x0)/count-.3, glass(PANE))


def rear(m):
    greenhouse(m, -32, -4.1, 6.85, 12.8, 2.65, 4.0)
    greenhouse(m, -26.1, -4.1, 12.95, 18.95, 2.7, 4.0)
    greenhouse(m, 5.1, 19.4, 6.9, 16.4, 3.05, 5.4)
    # Flat service link with a parapet.
    link = rectangle(.5, 12.35, 9.2, 9.7)
    inner = rectangle(.5, 12.35, 8.8, 9.3)
    m.prism(link, -1, 5.95, WALL, cap=False)
    m.cap(link, 5.95, FRAME, [inner[::-1]])
    band(m, inner[::-1], 5.25, .7, WALL)
    m.cap(inner, 5.25, DECK)
    if m.detail:
        m.box(2.2, 14.6, 5.25, 1.6, 1.3, .9, 'b9bcb6', bottom=False)
        for face in m.walls(link)[1:]:
            face.box(face.length/2, 5.8, face.length+.1, .16, .15, FRAME)


def build(m):
    for side in (-1, 1):
        half_building(m, side)
    dome(m)
    entrance(m)
    rear(m)
