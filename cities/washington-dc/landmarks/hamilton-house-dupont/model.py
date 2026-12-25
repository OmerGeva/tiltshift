"""Hamilton House, 1964 apartments with recessed balconies on New Hampshire Avenue."""
from art import brick, glass, metal, warm, rectangle

PLACE = dict(
    name="Hamilton House",
    at=[-77.0459923, 38.9064637],
    angle=53.8,
    group="building",
    order=90,
    detail=60,
    replace=[[0, 0, 4, 4]],
    view=[-3, 2, 11, 18.55, 57, 103],
)

# Local +x follows New Hampshire Avenue northeast, local +y faces the street.
FRONT = 14.05       # surveyed roof edge
BACK = 12.15        # estimated recessed wall behind the balconies
BASE = 5.5          # tall lobby storey
SLAB = 26.6         # underside of the roof slab
ROOF = 27.14        # surveyed median roof
PEAK = 33.77        # surveyed maximum
STOREY = (SLAB-BASE)/8
GALLERY = BASE+7*STOREY
FINS = [-38.4+11.35*i for i in range(7)]
WEST, EAST = -47.85, 38.55

TAN = brick("bd9478")
STONE = "d8cdb9"
RAIL = metal("4b4a47")
FRAME = "3b3f40"
DARK = glass("46555b")
BLIND = "a9aba3"
SPANDREL = "5d5650"
LIT = [warm("66594a"), warm("5b5348")]
GRAVEL = "cfc6b6"

REAR = [(WEST+.42, BACK), (-48.1, 11.71), (-43.25, -8.01), (-40.24, -8.02),
        (-40.22, -9.6), (-22.21, -9.66), (-22.28, -6.85), (11.81, -6.86),
        (11.82, -20.22), (20.38, -31.94), (32.26, -23.13), (30.32, -20.42),
        (30.32, -6.86), (38.44, -6.87), (EAST, -2.94), (EAST, BACK)]
PLAN = [(WEST, FRONT)]+REAR[1:-1]+[(EAST, FRONT)]


def pane(*key):
    """The same rooms are occupied at both detail levels."""
    h = 17
    for k in key:
        h = (h*137+k*59+31) % 1009
    if h % 9 == 0:
        return LIT[h % 2]
    return BLIND if h % 3 == 1 else DARK


def pair(w, s, z, width, height, paints, out=.08):
    """Two leaves of one opening. Far away, merge them unless a room is lit."""
    if not w.model.detail and not any(p in LIT for p in paints):
        w.panel(s, z, width, height, paints[0], out)
        return
    for i, paint in enumerate(paints):
        w.panel(s+(i-.5)*width/2, z, width/2-.06, height, paint, out)


def balcony_rail(m, w, s, z, width, out):
    w.panel(s, z+1.0, width, .09, RAIL, out)
    if m.detail:
        w.panel(s, z+.1, width, .06, RAIL, out)
    n = round(width/.29) if m.detail else max(1, round(width/3.4))
    for i in range(n+1):
        w.panel(s-width/2+.03+(width-.06)*i/n, z+.16, .05 if m.detail else .11,
                .84, RAIL, out)


def balconies(m, w, s0, s1, z, key, out):
    """Sliding doors behind an open rail. One slab is shared by each pair."""
    s, width = (s0+s1)/2, s1-s0
    glazed = width-.5
    if m.detail:
        w.panel(s, z+.13, glazed+.16, 2.2, FRAME, .04)
    pair(w, s, z+.2, glazed, 2.03, [pane(*key, i) for i in range(2)])
    balcony_rail(m, w, s, z, width, out)


def street(m):
    # A wall walks west to east here, so its outside is the avenue side.
    w = m.wall((EAST, BACK), (WEST, BACK))
    at = lambda x: EAST-x
    deep = FRONT-BACK
    # Brick returns at both ends rise to the roof slab.
    for a, b in ((-47.42, -43.6), (34.9, EAST)):
        m.box((a+b)/2, (BACK+FRONT-.12)/2, BASE, b-a, deep-.12, SLAB-BASE, TAN,
              top=False)
    for i, x in enumerate(FINS):
        wide = i % 2 == 0
        half = 3.5
        w.box(at(x), 4.75, .3, deep, SLAB-4.75, STONE, deep/2, top=False)
        if i < 6:
            # A solid brick pier divides neighbouring balcony stacks.
            a = x+(5.2 if wide else 3.5)
            m.box(a+1.325, BACK+.82, BASE, 2.65, 1.64, GALLERY-BASE, TAN, top=False)
        if wide:
            for side in (-1, 1):
                s = at(x+side*4.35)
                w.box(s, BASE, 1.7, 1.24, GALLERY-BASE, STONE, .62, top=False)
                for f in range(7):
                    z = BASE+f*STOREY
                    w.panel(s, z+.28, 1.3, .64, SPANDREL, 1.29)
                    w.panel(s, z+.92, 1.3, 1.5, pane(i, f, side+3), 1.29)
                    if m.detail:
                        w.panel(s, z+1.92, 1.3, .06, FRAME, 1.33)
                        w.panel(s, z+.88, 1.36, .07, FRAME, 1.33)
        for f in range(7):
            z = BASE+f*STOREY
            w.box(at(x), z-.2, 2*half, 1.84, .22, STONE, .92)
            for side in (-1, 1):
                a, b = sorted((at(x+side*.17), at(x+side*(half-.02))))
                balconies(m, w, a, b, z, (i, f, side+1), 1.82)
    # The top storey is one long gallery, interrupted only by the seven fins.
    a, b = -43.6, 34.9
    w.box(at((a+b)/2), GALLERY-.2, b-a, 1.88, .24, STONE, .94)
    stops = [a]+FINS+[b]
    for i, (p, q) in enumerate(zip(stops, stops[1:])):
        lo, hi = at(q)+.17, at(p)-.17
        balcony_rail(m, w, (lo+hi)/2, GALLERY, hi-lo, 1.86)
        n = max(1, round((hi-lo)/3.7))
        step = (hi-lo)/n
        for j in range(n):
            s = lo+step*(j+.5)
            if m.detail:
                w.panel(s, GALLERY+.13, step-.7, 2.2, FRAME, .04)
            pair(w, s, GALLERY+.2, step-.86, 2.03, [pane(i+11, j, k) for k in range(2)])

    # Tall glazed lobby behind a brick colonnade and a concrete beam.
    m.box((WEST+.42+EAST)/2, BACK+.87, 4.75, EAST-WEST-.42, 1.74, .53, STONE)
    step = 11.35/3
    for k in range(-2, 21):
        x = FINS[0]+step*k
        m.box(x, FRONT-.62, -2.5, .92, .92, 7.25, TAN, top=False)
        if k == 20:
            continue
        s = at(x+step/2)
        lobby = 11 <= k <= 14
        if k == 1:                         # garage ramp under the west stack
            w.panel(s, .1, step-.5, 2.7, "343635", .05)
            w.panel(s, 2.95, step-.5, 1.7, DARK, .05)
            continue
        w.panel(s, .55, step-.3, 4.1, FRAME, .04)
        for i in range(3):
            c = s+(i-1)*(step-.5)/3
            paint = warm("76624a") if lobby else pane(k+5, i, 7)
            w.panel(c, .7, (step-.5)/3-.12, 2.2, paint, .08)
            w.panel(c, 3.05, (step-.5)/3-.12, 1.5, paint if lobby else DARK, .08)


def windows(m, a, b, n, key, share=.78, skip=0, first=0):
    """Wide aluminium windows in the plain brick courtyard elevations."""
    w = m.wall(a, b)
    step = (w.length-skip)/n
    size = step*share
    for f in range(first, 9):
        z = 3.05+f*(SLAB-3.05)/9+.72
        for j in range(n):
            s = step*(j+.5)
            if m.detail:
                w.panel(s, z-.07, size+.14, 1.64, FRAME, .035)
                w.panel(s, z-.17, size+.24, .1, STONE, .07)
            pair(w, s, z, size, 1.5, [pane(key, f*3+k, j) for k in range(2)], .07)
            if m.detail:
                for k in range(2):
                    w.panel(s+(k-.5)*size/2, z, .06, 1.5, FRAME, .1)


def courtyard(m):
    windows(m, (-22.28, -6.85), (11.81, -6.86), 8, 21)
    windows(m, (11.81, -6.86), (11.82, -20.22), 3, 22, skip=1.5)
    windows(m, (11.82, -20.22), (20.38, -31.94), 3, 23)
    windows(m, (20.38, -31.94), (32.26, -23.13), 3, 24)
    windows(m, (30.32, -20.42), (30.32, -6.86), 3, 25)
    windows(m, (30.32, -6.86), (38.44, -6.87), 2, 26)
    # Projecting balconies on the shallow western bay.
    w = m.wall((-40.22, -9.6), (-22.21, -9.66))
    for j, s in enumerate((2.4, 6.7, 11.3, 15.6)):
        for f in range(8):
            z = 3.05+(f+1)*(SLAB-3.05)/9
            if j in (0, 3):
                w.box(s, z-.2, 3.2, 1.3, .22, STONE, .65)
                balconies(m, w, s-1.6, s+1.6, z, (31+j, f, 2), 1.28)
                if m.detail:
                    for e in (-1.58, 1.58):
                        p, q = w.xy(s+e, .02), w.xy(s+e, 1.28)
                        rail = m.wall(p, q) if e > 0 else m.wall(q, p)
                        balcony_rail(m, rail, .63, z, 1.22, .01)
            else:
                w.panel(s, z+.85, 2.7, 1.5, pane(31+j, f, 5), .07)
                if m.detail:
                    w.panel(s, z+.75, 2.9, .1, STONE, .1)
                    w.panel(s, z+.85, .07, 1.5, FRAME, .1)


def canopy(m):
    """Surveyed porte-cochere outline. Its lettering is intentionally omitted."""
    x, y = 9.17, 18.2
    m.box(x, y, 3.25, 3.41, 8.32, .95, "e3d8c4", top="b9b1a2")
    for dx in (-1.25, 1.25):
        for py in (16.2, 21.3):
            m.box(x+dx, py, -1.5, .19, .19, 4.75, metal("45433f"), top=False)
    for py in ((16.4, 18.7, 21) if m.detail else (18.7,)):
        m.light(x, py, 3.2, 3.6, "ffc98b")


def rooftop(m):
    # Pavers and planted margins adjoin the elevator penthouse.
    m.box(2.2, 0, ROOF, 20.6, 10.2, .16, "6d6354")
    m.box(2.2, -.1, ROOF+.16, 20, 5.9, .08, "ddd4c2")
    for a, b in (((-8, -3.2), (12.4, -3.2)), ((12.4, 3), (-8, 3)), ((-8, 3), (-8, -3.2))):
        w = m.wall(a, b)
        balcony_rail(m, w, w.length/2, ROOF+.24, w.length, 0)
    # The penthouse height is estimated. Flues reach the survey maximum.
    house = rectangle(18.2, -3.4, 11.4, 11)
    m.prism(house, ROOF, 31.45, TAN, "4d5153")
    m.box(18.2, -3.4, 31.45, 11.7, 11.3, .2, STONE, top="4d5153")
    for x, y, top, r in ((15.4, -.6, PEAK, .2), (20.6, -5.9, 32.9, .3)):
        m.column(x, y, 31.6, r, top-31.6, metal("c3c7c5"), 8 if m.detail else 4)
    # Open mechanical yard in the rear wing.
    yard = rectangle(20, -14.6, 10.6, 11)
    m.cap(yard, ROOF+.06, "3b4144")
    for w in m.walls(yard):
        w.box(w.length/2, ROOF, w.length, .2, 1.45, STONE)
    m.box(18.6, -12.4, ROOF+.1, 5.2, 2.7, 2.35, metal("9da5a5"))
    for x in (17.35, 19.85):
        m.column(x, -12.4, ROOF+2.45, 1.02, .3, metal("ced2cf"), 14 if m.detail else 7,
                 cap="49545a")
    if m.detail:
        for i in range(5):
            m.box(23.4, -17.8+i*1.25, ROOF+.1, 2.4, .5, .62, "596164")
        m.beam((14.9, -10.2, ROOF+1.1), (14.9, -17, ROOF+1.1), .17, metal("c0c4bf"), 5)
        m.beam((14.9, -17, ROOF+1.1), (22, -17, ROOF+1.1), .17, metal("c0c4bf"), 5)
    # Small exhaust units and louvres follow the length of the main roof.
    for x, y, a, h in ((-10.2, .1, 2.1, 1.35), (-25.4, 1.3, 2, 1.25), (-39.2, .5, 2.2, 1.45),
                       (-36.3, -2.5, 2, .65)):
        m.box(x, y, ROOF, a, 1.35, h, metal("a8b0af"), top="697377")
    if m.detail:
        for x, y in ((-14.6, -2.3), (-27.4, -.8), (29.4, 3.6), (26.7, -13), (-41.5, 2.4)):
            m.column(x, y, ROOF, .28, .75, metal("b8bbb6"), 8)
        for x in (-4.7, -3, -1.3):
            m.box(x, 1.7, ROOF+.3, .65, 1.8, .3, "b78459")
        for x, y in ((2, 1.4), (5.3, .6), (8.5, -1.5), (-4, -2)):
            m.column(x, y, ROOF+.24, .56, .72, "9a7254", 8)
            for dx in (-1, 1):
                m.box(x+dx, y, ROOF+.24, .5, .5, .47, "4c4a45")


def build(m):
    m.prism(REAR, -3, SLAB, TAN, cap=False)
    m.prism(PLAN, SLAB, ROOF, STONE, cap=GRAVEL, bottom=True)
    street(m)
    courtyard(m)
    canopy(m)
    rooftop(m)
