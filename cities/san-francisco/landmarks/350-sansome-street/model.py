"""350 Sansome Street. Local measurements in metres. See source.json."""
from math import sin, pi
from zlib import crc32
from art import glass, lit, metal, standing_seam, warm, window

PLACE = {'name': '350 Sansome Street',
 'at': [-122.40100577, 37.79380133],
 'angle': 9.19,
 'group': 'building',
 'view': [0, 0, 19, 18.95, 52, 138],
 'detail': 54,
 'replace': [[[14.14, 18.94], [-14.05, 18.94], [-14.18, -18.89], [14.08, -18.89]]]}

# Laser survey: wall planes, sill courses, main roof, parapet, roof volumes.
W, E, S, N = -14.3, 14.0, -19.9, 18.1
SILLS = [10.65 + 3.87*i for i in range(8)]
ROOF, TOP = 40.95, 42.0
PANE = 2.05
BASE = 8.7                      # head of the tall street openings

MARBLE = STONE = 'e8e4db'       # broad smooth slabs, too large to read as coursing
INFILL = metal('747d82')
FRAME = '252b2f'
DARK = glass('33424d')
SHOP = glass('2c3a42')
GRAVEL = '8b877e'
WHITE = 'e8e8e3'


def facade(m, a, b, bays, name):
    """One street face, walked with the outside on the right."""
    w = m.wall(a, b)
    L = w.length
    deep = -.24 if m.detail else .09   # real reveals close up, flush far away
    first = bays[0][0] - bays[0][1]/2
    last = bays[-1][0] + bays[-1][1]/2

    def face(s0, s1, z0, z1, paint, out=0.):
        m.quad(w.pt(s0, z0, out), w.pt(s1, z0, out), w.pt(s1, z1, out), w.pt(s0, z1, out), paint)

    def reveal(s0, s1, z0, z1, foot=True):
        if not m.detail:
            return
        m.quad(w.pt(s0, z0), w.pt(s0, z0, deep), w.pt(s0, z1, deep), w.pt(s0, z1), STONE)
        m.quad(w.pt(s1, z0, deep), w.pt(s1, z0), w.pt(s1, z1), w.pt(s1, z1, deep), STONE)
        m.quad(w.pt(s0, z1, deep), w.pt(s1, z1, deep), w.pt(s1, z1), w.pt(s0, z1), STONE)
        if foot:
            m.quad(w.pt(s0, z0), w.pt(s1, z0), w.pt(s1, z0, deep), w.pt(s0, z0, deep), STONE)

    # Marble bands are cut around the openings when their reveals are visible.
    if m.detail:
        low = BASE
        for z in SILLS:
            face(0, L, low, z, MARBLE)
            face(0, first, z, z+PANE, MARBLE)
            face(last, L, z, z+PANE, MARBLE)
            low = z + PANE
        face(0, L, low, TOP, MARBLE)
    else:
        face(0, L, BASE, TOP, MARBLE)

    for f, z in enumerate(SILLS):
        face(first, last, z, z+PANE, INFILL, deep)
        reveal(first, last, z, z+PANE)
        for i, (s, width, lights) in enumerate(bays):
            if name == 'S' and i == 3:
                continue                # the projecting shaft covers this bay
            seed = crc32(f'{name}{f}/{i}'.encode()) % 100
            lo, hi = s-width/2, s+width/2
            face(lo, hi, z, z+PANE, DARK, deep+.05)
            if seed < 19:              # the same rooms are lit at both scales
                k = lights if seed < 7 else max(1, lights-1)
                face(lo+.08, lo+width*k/lights-.08, z+.08, z+PANE-.08,
                     window(('dba768', 'cfb487', 'e2b877')[seed % 3]), deep+.09)
            if m.detail:
                for j in range(lights+1):
                    w.panel(lo+width*j/lights, z, .11, PANE, FRAME, deep+.13)
                w.panel(s, z+PANE*.52, width, .09, FRAME, deep+.12)
                if i+1 < len(bays):    # joint in the metal infill
                    after = bays[i+1][0] - bays[i+1][1]/2
                    w.panel((hi+after)/2, z, .07, PANE, '5f686d', deep+.04)

    # Two tall storeys of glass and metal between marble piers.
    edge = 0
    for i, (s, _, _) in enumerate(bays):
        if name == 'S' and i == 3:
            continue
        half = 1.38
        lo, hi = s-half, s+half
        if name == 'E':                # the neighbour's raised court is outside
            if m.detail:
                face(edge, lo, 6.95, BASE, MARBLE)
                reveal(lo, hi, 6.95, BASE)
            face(lo, hi, 6.95, BASE, DARK, deep+.03)
            if m.detail:
                for u in (-half+.05, 0, half-.05):
                    w.panel(s+u, 6.95, .1, BASE-6.95, FRAME, deep+.08)
            edge = hi
            continue
        entry = name == 'W' and i == 3
        if m.detail:
            face(edge, lo, -3, BASE, MARBLE)
            reveal(lo, hi, -3, BASE, False)
            face(lo, hi, -3, .12, '6c6a66', deep)
        edge = hi
        face(lo, hi, .12, 4.95, SHOP, deep+.02)
        face(lo, hi, 4.95, 6.95, INFILL, deep+.02)
        face(lo, hi, 6.95, BASE, DARK, deep+.02)
        if entry:
            face(lo+.32, hi-.32, .12, 4.2, warm('c79a5e'), deep+.07)
        elif (i*5 + ord(name)) % 4 == 1:
            face(lo+.2, hi-.2, .75, 3.1, window('d6b27c'), deep+.07)
        if m.detail:
            for u in (-half+.06, half-.06):
                w.panel(s+u, .12, .12, BASE-.12, FRAME, deep+.12)
            for z in (4.9, 6.9, BASE-.12):
                w.panel(s, z, 2*half, .12, FRAME, deep+.13)
            w.panel(s, 6.95, .1, BASE-6.95, FRAME, deep+.11)
            for u in (-.46, .46):
                w.panel(s+u, 4.95, .05, 1.95, '5f686d', deep+.07)
            if entry:
                w.panel(s, 2.75, 2.1, .3, 'd9d5ca', deep+.13)
                for u in (-.62, 0, .62):
                    w.panel(s+u, .12, .07, 2.63, FRAME, deep+.13)
            else:
                w.panel(s, .12, 2*half, .5, FRAME, deep+.1)
                w.panel(s, .62, .08, 3.4, FRAME, deep+.1)
        if not entry and name in 'WN':
            cloth = '7b3a38' if (name, i) == ('W', 2) else '50486a'
            u, v = lo+.06, hi-.06      # plain sloping awning, no lettering
            m.quad(w.pt(u, 3.55, .8), w.pt(v, 3.55, .8), w.pt(v, 4.5, .1), w.pt(u, 4.5, .1), cloth)
            m.quad(w.pt(u, 3.3, .8), w.pt(v, 3.3, .8), w.pt(v, 3.55, .8), w.pt(u, 3.55, .8), cloth)
            if m.detail:
                m.tri(w.pt(u, 3.55, .1), w.pt(u, 3.55, .8), w.pt(u, 4.5, .1), cloth)
                m.tri(w.pt(v, 3.55, .8), w.pt(v, 3.55, .1), w.pt(v, 4.5, .1), cloth)
    if m.detail:
        if name == 'E':
            face(edge, L, 6.95, BASE, MARBLE)
            face(0, L, -3, 6.95, MARBLE)
        else:
            face(edge, L, -3, BASE, MARBLE)
    else:
        face(0, L, -3, BASE, MARBLE)
    return w


def row(length, count, pitch, ends, middle):
    """Bay centres with narrower corner groups: centre, width, sash count."""
    return [(length/2+(i-(count-1)/2)*pitch, *(ends if i in (0, count-1) else middle))
            for i in range(count)]


def canopy(m, w, s):
    """Shallow bowed metal entrance canopy, hung from the wall."""
    n = 10 if m.detail else 5
    arc = [(s-3.1+6.2*i/n, .5+1.75*sin(pi*(.1+.8*i/n))) for i in range(n+1)]
    ring = [w.xy(s-3.1, .06)] + [w.xy(u, o) for u, o in arc] + [w.xy(s+3.1, .06)]
    m.prism(ring, 4.6, 4.86, 'a3a8a8', bottom=True)
    if m.detail:
        for u in (-1.7, 0, 1.7):
            out = 2.25 if u == 0 else 1.9
            m.beam(w.pt(s+u, 4.88, out), w.pt(s+u*.55, 6.6, .08), .035, 'b9bdbc', 4)
            w.panel(s+u*.7, 4.32, .34, .16, lit('ffd59a'), .12)
    m.light(*w.pt(s, 3.9, 1.3), 5.5, 'ffc98a')


def roof(m):
    t = .34
    outer = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (W+t, N-t)]
    m.cap(inner, ROOF, GRAVEL)
    m.cap(outer, TOP, metal('cfcdc6'), [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, 'c9c5bc')

    def block(x0, x1, y0, y1, z, side=WHITE, top=None, base=ROOF):
        m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, z-base, side, top=top, bottom=False)

    seam = standing_seam('e3e5e2')
    # Lift house and mechanical rooms, following the surveyed steps.
    block(-4.7, 2.9, -8.8, 1.85, 45.3, top='a3a39d')
    block(-4.7, 3.3, 1.85, 4.25, 43.5, top='b4b4ad')
    block(-.5, 3.3, 4.25, 6.5, 43.5, top='b4b4ad')
    block(3.3, 8.15, 1.0, 9.0, 44.45, top=seam)
    block(3.3, 12.2, -8.8, 1.0, 44.45, top=seam)
    block(4.55, 12.2, -13.35, -8.8, 44.45, top=seam)
    block(10.9, 13.3, 12.4, 16.7, 43.6, '9ea3a2')
    block(3.4, 7.5, -18.0, -15.0, 43.3, '92999a')
    block(10.0, 11.9, -18.0, -16.7, 43.9, 'a5aaa9')
    if m.detail:
        block(2.9, 3.3, -8.8, 1.85, 44.45, top='a3a39d')
        block(8.15, 9.8, 2.1, 6.0, 43.5, 'a5aaa9')
        block(6.5, 8.2, -3.0, .1, 45.5, 'c4bba8', base=44.45)
        block(6.3, 8.2, -7.7, -4.7, 45.5, 'd0d1cc', base=44.45)
    for x, y, r, h in ((-.6, .1, .55, 1.2), (-2.6, -3.1, .42, .9), (.9, -3.3, .5, .8)):
        m.column(x, y, 45.3, r, h, metal('9ba2a3'), 10 if m.detail else 6)
    if not m.detail:
        return
    for x, y in ((-3.2, -.8), (-1.2, -1.6), (.8, -1.4), (-1.9, -5.0)):
        block(x-.65, x+.65, y-.35, y+.35, 45.55, 'c3c4bd', base=45.3)
    for i in range(3):                 # fans on the south equipment platform
        m.column(4.15+1.3*i, -16.5, 43.3, .48, .25, metal('5d6668'), 10)
    for i in range(3):                 # louvres on the north-east enclosure
        m.box(12.1, 13.2+1.35*i, 43.6, 1.7, .85, .22, metal('6d7576'), bottom=False)
    # Lift-house door and window on the visible west and south sides.
    lift = m.wall((-4.7, 1.85), (-4.7, -8.8))
    lift.panel(1.3, ROOF+.1, .95, 2.05, '8f9797', .05)
    for s in (4.6, 6.6, 8.6):
        lift.panel(s, ROOF+.55, .9, .55, metal('9da3a2'), .05)
    m.wall((-4.7, -8.8), (2.9, -8.8)).panel(4.6, ROOF+1.5, 1.0, 1.3, DARK, .05)
    # Paved service strip beside the mechanical rooms.
    m.box(-6.1, -3.3, ROOF, 1.0, 12.8, .05, '767269', bottom=False)
    m.box(-1.2, -10.2, ROOF, 10.8, 1.0, .05, '767269', bottom=False)


def build(m):
    long = row(N-S, 7, 5.0, (2.75, 3), (3.15, 3))
    short = row(E-W, 5, 5.05, (2.75, 3), (3.65, 4))
    west = facade(m, (W, N), (W, S), long, 'W')
    facade(m, (E, N), (W, N), short, 'N')
    facade(m, (W, S), (E, S), short, 'S')
    facade(m, (E, S), (E, N), long, 'E')
    canopy(m, west, long[3][0])
    # Full-height shaft on the narrow south lane.
    m.box(6.05, S-.63, -3, 3.5, 1.36, 45.9, MARBLE, top='c9c5bc', bottom=False)
    roof(m)
