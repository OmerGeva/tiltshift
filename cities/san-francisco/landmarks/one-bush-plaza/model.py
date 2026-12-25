"""One Bush Plaza. Local measurements in metres. See source.json.

A glass office slab stands on dark stone piers. A short link joins it to
a windowless, tiled service tower on the Market Street side.
"""
from math import cos, pi, sin

from art import Wall, curtain, glass, metal, rectangle, warm, window

PLACE = {'name': 'One Bush Plaza',
 'at': [-122.40001454, 37.79103001],
 'angle': 8.955,
 'group': 'building',
 'order': 64,
 'view': [-3, -5, 45, 17.8, 52, 38],
 'detail': 54,
 'replace': [[[-30.6, -10.63], [-11.85, -10.63], [-11.9, -17.47], [-14.3, -17.48], [-14.24, -26.24],
              [7.82, -26.25], [7.75, -17.33], [4.88, -17.35], [4.94, -10.62], [30.59, -10.6],
              [30.5, 10.61], [-30.59, 10.61]]]}

# Footprint survey: slab, link and service tower.
X, Y = 30.55, 10.61
LINK = (-11.85, 4.9, -17.4)
CORE = (-3.23, -21.8, 22.06, 8.85)
# Lidar levels above local ground at 5.2 m.
SOFFIT, SKIRT, SILL = 7.4, 8.05, 9.5
FLOOR, GLAZED, FLOORS = 4.16, 3.25, 17
ATTIC = SILL + 16*FLOOR + GLAZED
ROOF, PARAPET, CORE_ROOF, CORE_TOP = 87.65, 88.5, 92.5, 94.0
MODULE, CORNER = 1.667, .53

STEEL = metal('a9b6b7')
DARK = glass('29434c')
STONE = '3d4a47'
TILE = '6a645b'


def build(m):
    # Overview tone includes the slim mullions that are too fine to draw.
    pane = glass('4c8886') if m.detail else glass('578986')
    slab(m, pane)
    service(m)
    ground(m)
    roof(m)


def slab(m, pane):
    # Counterclockwise faces, with their first bay number. The link hides the gap.
    faces = [((-X, -Y), (LINK[0], -Y), 0), ((LINK[1], -Y), (X, -Y), 1),
             ((X, -Y), (X, Y), 2), ((X, Y), (-X, Y), 3), ((-X, Y), (-X, -Y), 4)]
    for a, b, side in faces:
        w = Wall(m, a, b)
        full, mid = w.length, w.length/2

        def strip(lo, hi, paint):
            w.panel(mid, lo, full, hi-lo, paint, 0)

        strip(SOFFIT, SKIRT, metal('4b4a47'))
        strip(SKIRT, SILL, DARK)
        for f in range(FLOORS):
            z = SILL + f*FLOOR
            strip(z, z+GLAZED, pane)
            strip(z+GLAZED, z+FLOOR if f < FLOORS-1 else ATTIC, DARK)
        strip(ATTIC, PARAPET, DARK)

        # Mullion positions follow one grid around each outside corner.
        if side == 0:
            grid = [CORNER+i*MODULE for i in range(12) if CORNER+i*MODULE < full]
        elif side == 1:
            grid = sorted(full-CORNER-i*MODULE for i in range(16) if full-CORNER-i*MODULE > 0)
        else:
            count = 12 if side in (2, 4) else 36
            grid = [CORNER+(full-2*CORNER)*i/count for i in range(count+1)]
        rooms(w, side, grid, m.detail)

        if side in (0, 1, 3):               # Plant louvres between solid ends
            lo, hi = {0: (4, len(grid)-1), 1: (0, len(grid)-5), 3: (4, 32)}[side]
            w.panel((grid[lo]+grid[hi])/2, ATTIC+.25, grid[hi]-grid[lo], 4.3,
                    metal('6b5347'), .04)
        if not m.detail:
            continue
        for i in range(1, 6):
            z = ATTIC + (PARAPET-ATTIC)*i/6
            w.panel(mid, z-.05, full, .1, '16262c', .055)
        for s in grid:                      # Projecting aluminium fins
            p, q, d = s-.055, s+.055, .27
            for (i, j), (k, l) in (((p, 0), (p, d)), ((p, d), (q, d)), ((q, d), (q, 0))):
                m.quad(w.pt(i, SKIRT-.1, j), w.pt(k, SKIRT-.1, l),
                       w.pt(k, PARAPET+.05, l), w.pt(i, PARAPET+.05, j), STEEL)


def rooms(w, side, grid, detail):
    """Occupied rooms at both scales. Drawn blinds appear up close only."""
    for f in range(FLOORS):
        z, i = SILL + f*FLOOR, 0
        while i < len(grid)-1:
            h = abs(sin((i*12.9898+f*78.233+side*37.719)*1.137)*43758.5453) % 1
            n = min(1+int(h*1000) % 3, len(grid)-1-i)
            mid, wide = (grid[i]+grid[i+n])/2, grid[i+n]-grid[i]-.12
            if h < .13:
                tint = (window if h < .06 else warm)('5f9391')
                w.panel(mid, z+.1, wide, GLAZED-.2, tint, .05)
            elif detail and h > .66:
                w.panel(mid, z+.08, wide, GLAZED-.16, glass('78aaa5' if h > .82 else '315c62'), .05)
            i += n


def service(m):
    x0, x1, y = LINK
    link = metal('46514f')
    for x, a, b in ((x0, -Y, y), (x1, y, -Y)):
        m.quad((x, a, -2), (x, b, -2), (x, b, ROOF+.25), (x, a, ROOF+.25), link)
    m.quad((x0, y, ROOF+.25), (x1, y, ROOF+.25), (x1, -Y, ROOF+.25), (x0, -Y, ROOF+.25), '9a9d98')

    x, y, w, d = CORE
    outer = rectangle(x, y, w, d)
    inner = rectangle(x, y, w-.7, d-.7)
    m.sides(outer, -2, outer, CORE_TOP, TILE)
    m.cap(outer, CORE_TOP, 'aaa69b', [inner[::-1]])
    m.sides(inner[::-1], CORE_ROOF, inner[::-1], CORE_TOP, 'b9b6ac')
    m.cap(inner, CORE_ROOF, 'd3d1c8')
    # Raised end bays and central overrun, as in the survey.
    pale = 'dedbd1'
    m.box(-12.6, y, CORE_ROOF, 2.5, d-.8, 1.4, pale, bottom=False)
    m.box(5.65, y, CORE_ROOF, 3.5, d-.8, 1.4, pale, bottom=False)
    m.box(-4, -22.7, CORE_ROOF, 8, 2.8, 1.35, metal('8b9290'), top=pale, bottom=False)


def ground(m):
    m.quad((-X, Y, SOFFIT), (X, Y, SOFFIT), (X, -Y, SOFFIT), (-X, -Y, SOFFIT), 'c8c6bc')
    for i in range(9):
        for y in (-9.6, 9.6):
            if y < 0 and LINK[0]-.6 < (i-4)*4*MODULE < LINK[1]+.6:
                continue
            m.box((i-4)*4*MODULE, y, -2, 1.05, 1.6, SOFFIT+2, STONE, top=False, bottom=False)
    # Travertine deck and the three-sided glass lobby.
    m.box(-2, 0, -2, 42, 14.8, 3.35, 'c9bea6', bottom=False)
    lobby = rectangle(0, 0, 26, 12.8)
    m.sides(lobby, 1.35, lobby, SOFFIT, curtain('8fa39a'))
    m.quad((LINK[0], -Y, -2), (LINK[1], -Y, -2), (LINK[1], -Y, SOFFIT), (LINK[0], -Y, SOFFIT), STONE)
    if m.detail:
        for w in m.walls(lobby):
            n = round(w.length/3.2)
            for i in range(n+1):
                w.box(w.length*i/n, 1.35, .12, .16, SOFFIT-1.35, metal('343b3a'), .08)
        for x in (-20, 20):
            m.light(x, 0, 6.6, 8, 'ffd09a')


def rounded(x, y, w, d, r, n):
    path = []
    for cx, cy, start in ((x+w/2-r, y-d/2+r, -pi/2), (x+w/2-r, y+d/2-r, 0),
                          (x-w/2+r, y+d/2-r, pi/2), (x-w/2+r, y-d/2+r, pi)):
        path += [(cx+r*cos(start+pi/2*i/n), cy+r*sin(start+pi/2*i/n)) for i in range(n+1)]
    return path


def roof(m):
    t = .32
    outer, inner = rectangle(0, 0, 2*X, 2*Y), rectangle(0, 0, 2*X-2*t, 2*Y-2*t)
    m.cap(outer, PARAPET, metal('7f8d8e'), [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, '8f9492')
    # Grey perimeter walk around a white deck with rounded corners.
    deck = rounded(0, -.2, 53, 15, 4.2, 6 if m.detail else 3)
    m.cap(inner, ROOF, '999b95', [deck[::-1]])
    m.prism(deck, ROOF, ROOF+.22, 'b9bab4', 'dfddd4')
    top = ROOF+.22
    for x in (11.3, 16.7, 21.7):            # Three round fan housings
        m.column(x, 1.6, top, 1.35, 1.05, metal('b4b9b6'), 16 if m.detail else 8, cap='39444a')
        if m.detail:
            m.column(x, 1.6, top+1.05, .35, .12, 'aab0ad', 8)
            for a in (0, pi/2):
                m.box(x, 1.6, top+1.06, 2.5, .1, .06, 'aab0ad', a, bottom=False)
    for x, y, w, d in ((-24.4, -5.4, 2.2, 1.5), (-18.2, -5.2, 1.6, 1.1)):
        m.box(x, y, top, w, d, 1.35, metal('7e8785'), top='a9ada8', bottom=False)
    # Window washing carriage parked above the link.
    z = ROOF+.25
    m.box(-4.6, -12.6, z+.3, 6.4, 1.3, 1.5, metal('8d8f89'), top='b7b6ad')
    if m.detail:
        steel = metal('666d6b')
        for x in (-7.2, -2):
            m.box(x, -12.6, z, .5, 1.6, .3, steel, bottom=False)
            m.beam((x, -12.6, z+1.8), (x, -15.6, z+2.6), .13, steel, 4)
        m.beam((-7.2, -15.6, z+2.6), (-2, -15.6, z+2.6), .1, steel, 4)
        w = Wall(m, (X-1.2, Y-1.2), (-X+1.2, Y-1.2))
        for s in range(6, 56, 8):           # Small vents along the walk
            w.box(s, ROOF, .5, .5, .45, 'c3c4bd')
