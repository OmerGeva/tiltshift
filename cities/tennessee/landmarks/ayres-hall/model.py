"""Ayres Hall · University of Tennessee, Knoxville.

+Y is the north (Cumberland Avenue) front and +X the east wing, on the building's own axes.
Heights below are above the main floor grade, 292.5 m in the survey. The map ground at the
tower is about 0.8 m lower, so the finished mesh is lifted by GRADE.
"""
from math import pi, sin, cos
from zlib import crc32
from art import ashlar, brick, glass, lit, metal, shingle, warm, washed

PLACE = dict(name='Ayres Hall', at=[-83.9259871, 35.957523], angle=27, group='attraction', order=10,
             view=[0, -3, 13, 18.35, 62, -8], detail=62, anchor=[0, 0, 38], replace=[])

GRADE = .8
BASE = -7.6                       # the east wing stands on ground some 5 m lower
RED = brick('9c5444')
DARK = '87463a'
STONE = 'ddd3bf'
CUT = ashlar('d3c8b2')
TRIM = 'e8dfcc'
TILE = shingle('b5654e')
DECK = 'c3c3bd'
PANE = glass('4d606c')
LAMP = warm('8d8168')
SHADE = '3a3632'

WING_IN, WING_OUT, RIDGE = 34.45, 47.0, 40.72
WING_S, WING_N = -17.1, 15.15
HALL_S, HALL_N = -13.4, 2.6
PAV, PAV_S, PAV_N = 10.2, -16.7, 6.85


def face(m, pts, out, paint):
    """Convex polygon, wound so that it faces the given direction."""
    a, b, c = pts[:3]
    u = [b[i]-a[i] for i in range(3)]
    v = [c[i]-a[i] for i in range(3)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, out)) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], paint)


def block(m, x0, x1, y0, y1, z0, z1, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, abs(x1-x0), abs(y1-y0), z1-z0, paint, top=top, bottom=False)


def occupied(*key):
    return crc32(repr(key).encode()) % 100 < 19


def casements(m, w, s, z, n, h, key, pane=.86, rows=(1.,), out=.05):
    """Ribbon of n lights in one limestone surround. rows are heights from the sill up."""
    gap = .17
    width = n*pane+(n-1)*gap
    w.panel(s, z-.24, width+.56, h+.5, STONE, out)
    left = s-width/2
    lights = [occupied(key, i//2) for i in range(n)]
    if m.detail:
        w.box(s, z-.3, width+.74, .22, .16, TRIM, .09)
        for side in (-1, 1):                       # toothed quoins
            for j in range(int(h/.62)+1):
                if j % 2 == 0:
                    w.panel(s+side*(width/2+.4), z-.1+j*.62, .3, .5, STONE, out)
        for i, on in enumerate(lights):
            c = left+pane/2+i*(pane+gap)
            level = z
            for part in rows:
                size = part*h-(.13 if len(rows) > 1 else 0)
                w.panel(c, level, pane, size, LAMP if on else PANE, out+.05)
                level += part*h
    else:
        w.panel(s, z, width, h, PANE, out+.05)
        for i, on in enumerate(lights):
            if on:
                w.panel(left+pane/2+i*(pane+gap), z, pane, h, LAMP, out+.1)


LOW = (.7, .3)                    # casement and one hopper transom
TALL = (.52, .24, .24)            # fourth floor, two rows of transoms


def checker(m, w, s, z, cols, rows, size, out=.06, frame=.12, start=0):
    """Checkerboard of vertical brick and pale stone, the building's signature motif."""
    w.panel(s, z-frame, cols*size+2*frame, rows*size+2*frame, TRIM, out)
    for j in range(rows):
        for i in range(cols):
            if (i+j+start) % 2 == 0:
                w.panel(s+(i-(cols-1)/2)*size, z+j*size+.02, size-.04, size-.04, DARK, out+.05)


def course(m, w, z, h=.24, out=.05, trim=STONE):
    w.panel(w.length/2, z, w.length, h, trim, out)


def shell(m, ring, z, top, base=.35):
    """Brick walls over a limestone foundation reaching below the slope."""
    m.sides(ring, BASE, ring, base, CUT)
    m.sides(ring, base, ring, top, RED)
    return m.walls(ring)


def parapet(m, x0, x1, y0, y1, deck, top, t=.42):
    """Coped brick upstand around a flat roof."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.cap(inner, deck, DECK)
    m.sides(inner[::-1], deck, inner[::-1], top, RED)
    m.cap(outer, top, TRIM, [inner])
    for w in m.walls(outer):
        course(m, w, top-.26, .26, .07, TRIM)


def wing(m, s):
    """Tile-roofed cross wing with stone-coped gables. s is -1 west, 1 east."""
    x0, x1 = sorted((s*WING_IN, s*WING_OUT))
    ring = [(x0, WING_S), (x1, WING_S), (x1, WING_N), (x0, WING_N)]
    south, east, north, west = shell(m, ring, BASE, 11.35)
    outside, inside = (west, east) if s < 0 else (east, west)
    ridge = s*RIDGE
    top, slope = 16.45, .82

    def z(x):
        return top-slope*abs(x-ridge)
    for x in (x0-.25, x1+.25):
        out = (x-ridge, 0, 5)
        a, b = WING_S+.45, WING_N-.45
        face(m, [(ridge, a, top), (ridge, b, top), (x, b, z(x)), (x, a, z(x))], out, TILE)
        face(m, [(x, a, z(x)), (x, b, z(x)), (x, b, z(x)-.24), (x, a, z(x)-.24)], (x-ridge, 0, 0), metal('7d9184'))
    if m.detail:
        m.box(ridge, (WING_S+WING_N)/2, top-.05, .34, WING_N-WING_S-1, .15, 'a14f3a', bottom=False)
    for end, y, inn in ((-1, WING_S, WING_S+.5), (1, WING_N, WING_N-.5)):
        rise = [(x0, 11.35), (x1, 11.35), (x1, 11.85), (ridge, 17.1), (x0, 11.85)]
        face(m, [(x, y, q) for x, q in rise], (0, end, 0), RED)
        face(m, [(x, inn, q) for x, q in rise], (0, -end, 0), RED)
        for x in (x0, x1):                         # sloped coping, then its pale front edge
            face(m, [(x, y, 11.85), (x, inn, 11.85), (ridge, inn, 17.1), (ridge, y, 17.1)], (x-ridge, 0, 5), TRIM)
            face(m, [(x, y, 11.35), (x, inn, 11.35), (x, inn, 11.85), (x, y, 11.85)], (x-ridge, 0, 0), TRIM)
            f = y+end*.07
            face(m, [(x, f, 11.85), (x, f, 11.38), (ridge, f, 16.63), (ridge, f, 17.1)], (0, end, 0), TRIM)
        w = south if end < 0 else north
        mid = w.length/2
        block(m, ridge-.45, ridge+.45, y-.12, y+.62, 16.75, 17.5, TRIM)
        course(m, w, 11.5, .3, .06)
        w.panel(mid, 12.9, 1.15, 2.5, STONE, .08)
        if m.detail:
            w.panel(mid, 13.3, .72, 1.1, TRIM, .14)
            for side in (-1, 1):
                w.panel(mid+side*.85, 11.8, .15, 4.1, STONE, .06)
            for q, half in ((13.4, 3.8), (14.9, 2.)):
                for side in (-1, 1):
                    w.panel(mid+side*(half/2+.7), q, half-.4, .13, STONE, .06)
    # Five bays. Ribbons of 3, 2, 6, 2, 3, widening under the eave.
    bays = ((3.3, 3), (8.8, 2), (16.1, 6), (23.4, 2), (28.9, 3))
    for f, z0 in enumerate((1.05, 4.75, 8.45)):
        for i, (c, n) in enumerate(bays):
            casements(m, outside, c, z0, n if f < 2 or n == 6 else n+1, 2.35, (s, 'out', f, i),
                      rows=LOW, pane=.86 if f < 2 else .8)
        casements(m, north, north.length/2, z0, 5, 2.4, (s, 'n', f), pane=.98, rows=LOW)
        # South front: three lights under the gable and a pair above the side door.
        u = (3.9, 10.3) if s < 0 else (south.length-3.9, south.length-10.3)
        casements(m, south, u[0], z0, 3, 2.35, (s, 's', f), rows=LOW)
        if f:
            casements(m, south, u[1], z0, 2, 2.35, (s, 'sd', f), rows=LOW)
    door(m, south, u[1])
    for w in (outside, north):
        course(m, w, .35, .22, .09, TRIM)
    # The hillside exposes a limestone ground storey along both outer fronts.
    low = -2.75 if s > 0 else -1.75
    for i, (c, n) in enumerate(bays):
        if s > 0 or i in (0, 1, 2):
            casements(m, outside, c, low, min(n, 4), 2.1, (s, 'low', i), rows=(1.,), pane=.8)
    if m.detail:                                   # copper downpipes
        for w, places in ((outside, (6.35, 25.85)), ):
            for c in places:
                w.box(c, .4, .13, .13, 10.6, metal('6f8076'), .1)


def door(m, w, s, h=3.15, z=0):
    """Side entrance: arched stone surround, checker panel and lit transom."""
    w.panel(s, BASE, 3.1, 4.05-BASE, STONE, .12)
    w.arch(s, z, 1.95, h, SHADE, .17, 8 if m.detail else 4)
    w.arch(s, z+2.05, 1.6, 1.0, LAMP, .21, 6 if m.detail else 3)
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*.41, z+.1, .66, 1.85, PANE, .21)
        w.panel(s, z+3.55, 2.7, .16, TRIM, .19)
        for side in (-1, 1):
            w.box(s+side*1.95, 2.0, .24, .24, .55, lit('ffd9a0'), .2)
    w.box(s, BASE, 3.3, 1.7, -BASE, CUT, .8)
    w.box(s, BASE, 3.8, .5, -BASE-.25, CUT, 1.85)
    w.box(s, BASE, 4.2, .5, -BASE-.5, CUT, 2.3)


def hall(m, s):
    """Three-storey range beside the pavilion, with tile slopes and a flat ridge."""
    x0, x1 = sorted((s*PAV, s*WING_IN))
    ring = [(x0, HALL_S), (x1, HALL_S), (x1, HALL_N), (x0, HALL_N)]
    m.sides(ring, BASE, ring, .35, CUT)
    south, _, north, _ = m.walls(ring)
    for w in (south, north):
        m.quad(w.pt(0, .35), w.pt(w.length, .35), w.pt(w.length, 10.9), w.pt(0, 10.9), RED)
        course(m, w, .35, .2, .08, TRIM)
    x2 = s*(RIDGE)
    a, b = sorted((s*PAV, x2))
    # The flat ridge dies into the slope of the cross wing.
    stop = s*(RIDGE-(16.45-15.4)/.82)
    for y, eave in ((-2.75, HALL_N+.3), (-8.15, HALL_S-.3)):
        far = s*(RIDGE-(16.45-10.62)/.82)
        face(m, [(s*PAV, y, 15.4), (stop, y, 15.4), (far, eave, 10.62), (s*PAV, eave, 10.62)],
             (0, y+5.45, 3), TILE)
        face(m, [(s*PAV, eave, 10.62), (far, eave, 10.62), (far, eave, 10.4), (s*PAV, eave, 10.4)],
             (0, eave+5.45, 0), metal('7d9184'))
    face(m, [(s*PAV, -2.75, 15.4), (stop, -2.75, 15.4), (stop, -8.15, 15.4), (s*PAV, -8.15, 15.4)],
         (0, 0, 1), DECK)
    for k, size in ((17.6, 1.5), (23.6, 1.3), (28.2, 1.3), (32.6, 2.)):   # low units on the ridge
        m.box(s*k, -4.7, 15.4, size, 1.2, .4, 'aaadaa', bottom=False, top='d4d5d0')
    for f, z0 in enumerate((1., 4.65, 8.05)):
        h = 2.4 if f < 2 else 1.95
        rows = LOW if f < 2 else (1.,)
        for i in range(5):                         # south: five paired windows
            c = PAV+1.85+i*3.42
            c = c-PAV if s > 0 else WING_IN-c
            casements(m, south, c, z0, 2, h, (s, 'hs', f, i), rows=rows, pane=.84)
        for i, (c, n) in enumerate(((13.7, 5), (20.6, 2), (27.4, 5))):
            c = WING_IN-c if s > 0 else c-PAV      # north: ribbons of 5, 2, 5
            casements(m, north, c, z0, n, h, (s, 'hn', f, i), rows=rows, pane=.84)


def annex(m, s):
    """Flat-roofed block in the south angle, flush with the gable."""
    x0, x1 = sorted((s*27.6, s*WING_IN))
    ring = [(x0, WING_S), (x1, WING_S), (x1, HALL_S+.1), (x0, HALL_S+.1)]
    south, east, _, west = shell(m, ring, BASE, 12.9)
    side = west if s > 0 else east
    a, b = sorted((s*27.6, s*36.4))
    y1 = -9.9
    # Upper level overlaps the hall and the wing slope.
    m.sides([(a, HALL_S+.1), (b, HALL_S+.1), (b, y1), (a, y1)], 10.4,
            [(a, HALL_S+.1), (b, HALL_S+.1), (b, y1), (a, y1)], 12.9, RED)
    m.sides([(a, WING_S+.55), (b, WING_S+.55), (b, HALL_S), (a, HALL_S)], 11.2,
            [(a, WING_S+.55), (b, WING_S+.55), (b, HALL_S), (a, HALL_S)], 12.9, RED)
    face(m, [(a, WING_S+.4, 12.9), (b, WING_S+.4, 12.9), (b, y1, 12.9), (a, y1, 12.9)], (0, 0, 1), DECK)
    t = .42
    inner = s*(27.6+t)
    xa, xb = sorted((s*27.6, inner))
    block(m, xa, xb, WING_S, y1, 12.9, 13.85, RED, TRIM)
    xa, xb = sorted((inner, s*WING_IN))
    block(m, xa, xb, WING_S, WING_S+t, 12.9, 13.85, RED, TRIM)
    for w in (south, side):
        course(m, w, 13.6, .25, .07, TRIM)
        course(m, w, 11.5, .3, .06)
        course(m, w, .35, .2, .08, TRIM)
    c = south.length/2
    south.panel(c, 12.45, 3.9, .75, TRIM, .09)
    for i in range(6 if m.detail else 0):
        south.panel(c-1.5+i*.6, 12.6, .42, .42, 'b3a48c', .13)
    for f, z0 in enumerate((1.05, 4.75, 8.45)):
        casements(m, south, c, z0, 4, 2.35, (s, 'an', f), rows=LOW)
    m.box(s*31.4, -12.3, 12.9, 1.2, 1.1, .5, 'a9aeac', bottom=False)


def stair(m, s):
    """Stair tower tucked in the north angle."""
    x0, x1 = sorted((s*30.9, s*WING_IN))
    ring = [(x0, HALL_N-.1), (x1, HALL_N-.1), (x1, 3.5), (x0, 3.5)]
    _, east, north, west = shell(m, ring, BASE, 13.05)
    a, b = sorted((s*30.9, s*36.2))
    parapet(m, a, b, -.6, 3.5, 12.5, 13.05, .35)
    m.sides([(a, -.6), (b, -.6), (b, 3.5), (a, 3.5)], 10.4, [(a, -.6), (b, -.6), (b, 3.5), (a, 3.5)], 13.05, RED)
    c = north.length/2
    checker(m, north, c, 11.45, 5, 2, .5)
    for f, z0 in enumerate((4.75, 8.35)):
        casements(m, north, c, z0, 2, 2.35, (s, 'st', f), rows=LOW)
    door(m, north, c)
    for x in (.22, north.length-.22):
        north.box(x, BASE, .44, .5, 10.9-BASE, RED, .2, TRIM)


def bay(m, side, floors):
    """Three-sided projecting window bay over an entrance."""
    y = PAV_N if side > 0 else PAV_S
    front = y+side*.95
    ring = [(-4.15, y), (-3.1, front), (3.1, front), (4.15, y)]
    if side > 0:
        ring = ring[::-1]
    top = 18.7
    walls = [m.wall(ring[i], ring[i+1]) for i in range(3)]
    for w in walls:
        m.quad(w.pt(0, 5.5), w.pt(w.length, 5.5), w.pt(w.length, top), w.pt(0, top), RED)
    m.cap(ring, top, TRIM)
    m.quad((4.15, y, 17), (-4.15, y, 17), (-4.15, y, top), (4.15, y, top), RED) if side < 0 else \
        m.quad((-4.15, y, 17), (4.15, y, 17), (4.15, y, top), (-4.15, y, top), RED)
    for k, w in enumerate(walls):
        for z0, h, rows in floors:
            n = 4 if k == 1 else 1
            casements(m, w, w.length/2, z0, n, h, (side, 'bay', k, round(z0)), pane=1.18 if n == 4 else .72, rows=rows)
        course(m, w, 16.15, .3, .1, TRIM)
        course(m, w, top-.28, .28, .07, TRIM)
        for x in (.13, w.length-.13):
            w.panel(x, 5.5, .26, top-5.5, STONE, .055)
    w = walls[1]
    # A plain round boss marks the seal's position. Its artwork is left out.
    w.panel(w.length/2, 16.55, 1.9, 1.8, STONE, .1)
    if m.detail:
        n = 14
        for r, paint, out in ((.72, 'c7bba4', .14), (.5, TRIM, .18)):
            for i in range(n):
                m.tri(w.pt(w.length/2, 17.45, out), *[w.pt(w.length/2+r*cos(2*pi*(i+j)/n), 17.45+r*sin(2*pi*(i+j)/n), out)
                                                      for j in (0, 1)], paint)


def portal(m, side, wide, spring, rise, top):
    """Deep Tudor-arched stone entrance between two buttresses."""
    y = PAV_N if side > 0 else PAV_S
    front = y+side*1.55
    half = 3.35
    w = m.wall((half, front), (-half, front)) if side > 0 else m.wall((-half, front), (half, front))
    c, r, n = half, wide/2, 12 if m.detail else 6
    depth = -1.3
    curve = [(c-r*cos(pi*i/n), spring+rise*sin(pi*i/n)**.86) for i in range(n+1)]
    pt = w.pt
    for a, b in ((0, c-r), (c+r, 2*half)):
        m.quad(pt(a, BASE), pt(b, BASE), pt(b, top), pt(a, top), STONE)
    m.quad(pt(c-r, BASE), pt(c+r, BASE), pt(c+r, 0), pt(c-r, 0), STONE)
    for (a, p), (b, q) in zip(curve, curve[1:]):
        m.quad(pt(a, p), pt(b, q), pt(b, top), pt(a, top), STONE)
        m.quad(pt(a, p, depth), pt(b, q, depth), pt(b, q), pt(a, p), 'bdb19a')
        m.tri(pt(c, spring, depth), pt(b, q, depth), pt(a, p, depth), warm('d9b880'))
        if m.detail:                               # raised archivolt
            def ring(s, z):
                return c+(s-c)*1.13, spring+(z-spring)*1.15
            m.quad(pt(a, p, .08), pt(b, q, .08), pt(*ring(b, q), .08), pt(*ring(a, p), .08), 'c9bda6')
    for x, sign in ((c-r, 1), (c+r, -1)):
        q = [pt(x, 0), pt(x, 0, depth), pt(x, spring, depth), pt(x, spring)]
        m.quad(*(q if sign < 0 else q[::-1]), 'bdb19a')
        m.quad(*(q[::-1] if sign < 0 else q), 'bdb19a')
    m.quad(pt(c-r, 0, 0), pt(c+r, 0, 0), pt(c+r, 0, depth), pt(c-r, 0, depth), '8b857b')
    m.quad(pt(c-r, 0, depth), pt(c+r, 0, depth), pt(c+r, spring, depth), pt(c-r, spring, depth), STONE)
    for i in range(4):                             # double doors between two single leaves
        d = c+(i-1.5)*wide*.235
        w.panel(d, .08, wide*.2, 2.15, PANE, depth+.06)
    w.panel(c, 2.4, wide*.92, .16, TRIM, depth+.08)
    if m.detail:                                   # perpendicular tracery
        for i in range(-3, 4):
            d = i*wide*.135
            w.panel(c+d, 2.5, .09, spring-2.5+rise*(1-(abs(d)/r)**2)**.43-.05, TRIM, depth+.1)
        w.panel(c, 3.25, wide*.94, .1, TRIM, depth+.11)
    m.quad((-half, y, top), (half, y, top), (half, front, top), (-half, front, top), DECK) if side > 0 else \
        m.quad((-half, front, top), (half, front, top), (half, y, top), (-half, y, top), DECK)
    course(m, w, top-.3, .3, .1, TRIM)
    w.panel(c, top-.95, 1.0, 1.1, TRIM, .13)
    for s in (-1, 1):                              # outer buttresses with gabled caps
        x = s*(half+.55)
        f = front+side*.3
        a, b = sorted((y, f))
        block(m, x-.6, x+.6, a, b, BASE, 6.7, STONE, False)
        for g in (-1, 1):
            face(m, [(x+g*.6, a, 6.7), (x+g*.6, b, 6.7), (x, b, 7.3), (x, a, 7.3)], (g, 0, 1), TRIM)
        for q in (a, b):
            face(m, [(x-.6, q, 6.7), (x+.6, q, 6.7), (x, q, 7.3)], (0, 1 if q == b else -1, 0), STONE)
        bw = m.wall((x+.6, f), (x-.6, f)) if side > 0 else m.wall((x-.6, f), (x+.6, f))
        bw.panel(.6, 1.1, 1.0, 1.6, RED, .05)
        bw.panel(.6, 4.0, .46, 2.1, 'a99d88', .05)
        if m.detail:
            bw.box(.6, 2.95, .26, .24, .5, lit('ffd9a0'), .14)
    m.light(0, y+side*3.1, 3.1+GRADE, 9, 'ffc27a')


def pavilion(m):
    ring = [(-PAV, PAV_S), (PAV, PAV_S), (PAV, PAV_N), (-PAV, PAV_N)]
    south, east, north, west = shell(m, ring, BASE, 18.35)
    parapet(m, -PAV, PAV, PAV_S, PAV_N, 17.45, 18.35)
    for k, w in enumerate((south, north)):
        for c in (2.75, w.length-2.75):
            casements(m, w, c, .7, 2, 2.5, (k, c, 0), rows=LOW, pane=.8)
            casements(m, w, c, 4.9, 1, 2.3, (k, c, 1), rows=LOW, pane=.95)
            w.panel(c, 8.2, 2.25, 4.4, STONE, .05)         # third and fourth floors share a surround
            casements(m, w, c, 8.65, 1, 2.35, (k, c, 2), rows=LOW, pane=.95, out=.06)
            casements(m, w, c, 12.75, 2, 3., (k, c, 3), rows=TALL, pane=.86, out=.07)
            if m.detail:
                w.panel(c, 11.35, .62, .72, TRIM, .11)
            checker(m, w, c, 16.62, 3, 3, .47)
        for z in (3.75, 4.35) if k else (4.35,):
            for a, b in ((0, 6.0), (w.length-6.0, w.length)):
                w.panel((a+b)/2, z, b-a, .2, STONE, .045)
        for a, b in ((0, 1.3), (4.2, 6.05), (w.length-6.05, w.length-4.2), (w.length-1.3, w.length)):
            w.panel((a+b)/2, 15.95, b-a, .28, STONE, .05)
    for k, w in enumerate((east, west)):
        course(m, w, 15.95, .28, .05)
        for v in (-15.05, 4.7):
            c = v-PAV_S if k == 0 else PAV_N-v
            for f, (z0, n, h, rows) in enumerate(((.7, 2, 2.5, LOW), (4.9, 1, 2.3, LOW), (8.65, 1, 2.35, LOW), (12.75, 2, 3., TALL))):
                casements(m, w, c, z0, n, h, ('ew', k, v, f), rows=rows, pane=.8)
    m.box(-7.4, -11.6, 17.45, 1.5, 1.3, .8, 'a3a8a6', bottom=False)


HALF = 2.95                       # half the centre panel between the corner buttresses


def tower_plan(r, notch=.36):
    """Square with shallow recesses, leaving four broad corner buttresses."""
    k = r-notch
    one = [(-r, -r), (-HALF, -r), (-HALF, -k), (HALF, -k), (HALF, -r)]
    ring = []
    for q in range(4):
        cs, sn = ((1, 0), (0, 1), (-1, 0), (0, -1))[q]
        ring += [(x*cs-y*sn, x*sn+y*cs) for x, y in one]
    return ring


def tower(m):
    """Open belfry under a checker frieze and four clocks, stepping in twice."""
    sill, head = 20.3, 28.45
    r1, r2, r3 = 6.65, 6.5, 6.38
    low = tower_plan(r1)
    m.sides(low, 17.3, low, sill, RED)
    m.cap(low, sill, 'a39b8d')
    # Corner buttresses around the bell chamber.
    c = (r1+HALF)/2
    for x in (-c, c):
        for y in (-c, c):
            m.box(x, y, sill, r1-HALF, r1-HALF, 27.7-sill, RED, top=False, bottom=False)
            q = (r2+HALF)/2
            m.box(x/c*q, y/c*q, 27.7, r2-HALF, r2-HALF, head-27.7, RED, top=False, bottom=False)
    k = r1-.36
    face(m, [(-k, -k, head), (k, -k, head), (k, k, head), (-k, k, head)], (0, 0, -1), SHADE)
    mid = tower_plan(r2, r2-k)
    m.sides(mid, head, mid, 31.55, RED)
    crown = tower_plan(r3, .2)
    m.sides(crown, 31.55, crown, 35.3, RED)
    m.cap(mid, 31.55, TRIM)
    t = 5.6
    well = [(-t, -t), (t, -t), (t, t), (-t, t)]
    m.cap(crown, 35.3, TRIM, [well])
    m.sides(well[::-1], 34.25, well[::-1], 35.3, RED)
    m.cap(well, 34.25, DECK)
    for q in range(4):
        cs, sn = ((1, 0), (0, 1), (-1, 0), (0, -1))[q]

        def at(x, y):
            return x*cs-y*sn, x*sn+y*cs

        def wall(r):
            return m.wall(at(-r, -r), at(r, -r))
        w = wall(k)
        s0 = k
        thick = .85
        for a, b in ((-HALF, -1.65), (-.33, .33), (1.65, HALF)):
            w.box(s0+(a+b)/2, sill, b-a, thick, head-sill, STONE, -thick/2, False)
        for side in (-1, 1):
            w.panel(s0+side*2.62, sill, .62, head-sill, RED, .04)
            # Pointed heads, visible from inside and out.
            x, h, apex = s0+side*.99, .66, 28.25
            for e in (-1, 1):
                pts = [(x+e*h*(1-j*j/9), 26.95+(apex-26.95)*j/3) for j in range(4)]
                for out, sign in ((0, 1), (-thick, -1)):
                    for (a, za), (b, zb) in zip(pts, pts[1:]):
                        face(m, [w.pt(x+e*h, za, out), w.pt(a, za, out), w.pt(b, zb, out), w.pt(x+e*h, zb, out)],
                             (sign*w.sn, -sign*w.cs, 0), STONE)
                    face(m, [w.pt(x+e*h, apex, out), w.pt(x, apex, out), w.pt(x, head, out), w.pt(x+e*h, head, out)],
                         (sign*w.sn, -sign*w.cs, 0), STONE)
            if m.detail:
                w.box(x, 24.9, .13, .2, 3.35, TRIM, -.3)
                w.box(x, 24.9, 1.32, .2, .16, TRIM, -.3)
                w.box(x, 26.75, 1.32, .2, .14, TRIM, -.3)
        checker(m, w, s0, 28.72, 9, 3, .56, .05)
        w.box(s0, 30.72, 2*HALF-.04, .34, .3, TRIM, .1)
        if m.detail:
            for x in (-2.55, 0, 2.55):
                w.box(s0+x, 30.55, .55, .3, .55, STONE, .26)
        # Clock stage.
        w = wall(r3-.2)
        s0 = r3-.2
        w.panel(s0, 31.6, 2*HALF-.1, 3.7, STONE, .05)
        w.panel(s0, 31.95, 3.35, 3.1, RED, .1)
        w.box(s0, 35.05, 3.5, .8, .62, TRIM, -.22)
        w.box(s0, 35.6, 1.7, .7, .5, TRIM, -.2)
        clock(m, w, s0, 33.45, 1.42)
        if m.detail:
            for side in (-1, 1):
                w.panel(s0+side*2.3, 32.1, .6, 1.7, 'b7aa93', .1)
                w.panel(s0+side*2.3, 34.1, .62, .62, 'b7aa93', .1)
        # Buttress offsets, copings and narrow niches.
        for r, z, h in ((r1, 27.5, .32), (r2, 31.3, .3), (r3, 35.02, .28)):
            w = wall(r)
            for a in ((r-HALF)/2, 2*r-(r-HALF)/2):
                w.box(a, z, r-HALF+.1, .2, h, TRIM, .02)
        for r, z, h in ((r1, 24.4, 3.0), (r2, 28.6, 1.), (r3, 32.3, 2.7)):
            w = wall(r)
            for a in ((r-HALF)/2, 2*r-(r-HALF)/2):
                if r != r2:
                    w.panel(a, z, .62, h, STONE, .06)
                    if m.detail:
                        w.panel(a, z+.25, .2, h-.45, 'a4967f', .1)
                        w.panel(a, z-.1, 1.05, .4, STONE, .06)
                elif m.detail:
                    w.panel(a, z+.9, .55, .55, STONE, .06)


def clock(m, w, s, z, r):
    """Limestone dial with dark marks. Bars stand in for the numerals."""
    n = 28 if m.detail else 14

    def at(a, d, out):
        return w.pt(s+d*sin(a), z+d*cos(a), out)
    for rad, paint, out in ((r, washed(TRIM), .17), (r*.62, washed('d2c6ae'), .21)):
        for i in range(n):
            m.tri(at(0, 0, out), at(2*pi*(i+1)/n, rad, out), at(2*pi*i/n, rad, out), paint)
    ink = '2d2c2d'

    def bar(a, d0, d1, half, out):
        dx, dz = cos(a)*half, -sin(a)*half
        p = [w.pt(s+d*sin(a)+e*dx, z+d*cos(a)+e*dz, out) for d, e in ((d0, -1), (d0, 1), (d1, 1), (d1, -1))]
        m.quad(*p, ink)
    if m.detail:
        for i in range(12):
            bar(2*pi*i/12, r*.7, r*.92, .06, .23)
    bar(2*pi*(10+10/60)/12, -.15, r*.5, .085, .27)
    bar(2*pi*10/60, -.2, r*.8, .06, .3)


def forecourt(m):
    """Broad north steps, low balustrades with globe lamps, and the short south landing."""
    for i in range(6):
        block(m, -9.6, 9.6, PAV_N, 10.2+i*.42, BASE if i == 5 else -.17*(i+1)-.17, -.17*i, 'cfc6b5')
    for s in (-1, 1):
        x = s*9.95
        block(m, x-.24, x+.24, PAV_N, 12.3, BASE, .75, STONE, TRIM)
        block(m, x-.5, x+.5, 12.1, 13.1, BASE, 1.35, STONE, TRIM)
        m.column(x, 12.6, 1.35, .13, .3, SHADE, 6)
        m.ellipsoid(x, 12.6, 1.65, .36, .36, .36, lit('fff0cf'), 8 if m.detail else 6, 5 if m.detail else 3)
        m.light(x, 12.6, 2+GRADE, 7, 'ffd9a0')
    for i in range(6):
        block(m, -5.2-i*.1, 5.2+i*.1, PAV_S, -19.4-i*.4, BASE if i == 5 else -.17*(i+1)-.17, -.17*i, 'cfc6b5')


def build(m):
    for s in (-1, 1):
        wing(m, s)
        hall(m, s)
        annex(m, s)
        stair(m, s)
    pavilion(m)
    bay(m, 1, ((7.0, 1.45, (1.,)), (9.1, 2.6, LOW), (12.7, 3., TALL)))
    bay(m, -1, ((8.5, 3.1, (.34, .33, .33)), (12.7, 3., TALL)))
    portal(m, 1, 3.9, 2.5, 2.2, 6.1)
    portal(m, -1, 4.3, 2.9, 2.45, 6.7)
    tower(m)
    forecourt(m)
    # Lift everything from the measured floor grade to the map's local ground.
    m.faces = [tuple((*p[:2], p[2]+GRADE) for p in f[:3])+(f[3],) for f in m.faces]
