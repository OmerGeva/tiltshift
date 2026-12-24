"""Bolton Street rowhouses. Original geometry, in metres.

+X runs southeast along Bolton Street and +Y faces the street. Four joined
modules step slightly in plan. Each has three wall dormers in a mansard, the
middle one gabled, two shared porches and a continuous run of rear decks.
"""
from art import glass, window, shingle, metal

PLACE = dict(name="57–81 Bolton Street", at=[-71.0522263, 42.3414524], angle=-41.3785,
             group="building", view=[2, 1, 5, 19.35, 52, -112], detail=60,
             replace=[[(-32.9, -4.0), (32.8, -4.0), (32.8, 4.7), (-32.9, 4.7)]])

SIDING, COURSE, TRIM = "adb0b0", "959999", "f0efe9"
SHINGLES, ROOF, STONE = shingle("55565b"), "6d7376", "8d8981"
DECK, PANE, ROOM = "a7a29a", glass("3e4d59"), window("c6a67e")
BASE, EAVE, TOP, FLAT, PEAK = -.6, 6.65, 10.05, 9.0, 10.9
BACK, COPING = .85, .3          # mansard run and parapet thickness

# west end, east end, street face, rear face, dormers (the middle has a gable)
MODULES = [
    (-33.10, -16.35, 5.20, -4.10, ((-31.86, -29.73), (-25.98, -23.60), (-19.76, -17.60))),
    (-16.35,   0.23, 4.97, -4.35, ((-15.65, -13.30), (-9.52, -7.21), (-3.27, -0.96))),
    (0.23,    16.14, 5.34, -3.97, ((0.55, 2.81), (6.64, 8.96), (13.05, 15.45))),
    (16.14,   32.95, 5.10, -4.20, ((17.43, 19.68), (23.31, 25.70), (29.91, 32.07))),
]
# rear deck outlines: from, to, outer edge
DECKS = [(-33.1, -26.4, -5.9), (-26.4, -21.3, -6.72), (-21.3, -14.2, -5.75),
         (-14.2, -9.6, -6.1), (-9.6, -5, -6.9), (-5, -2.2, -6.05), (-2.2, 2, -5.45),
         (2, 6.6, -6), (6.6, 11.9, -6.58), (11.9, 14.6, -5.85), (14.6, 18, -5.4),
         (18, 22, -5.82), (22, 27, -7.6), (27, 32.95, -5.85)]
SKYLIGHTS = [(-27.7, 0), (-26.6, .1), (-21.2, 0), (-11.6, -.3), (-10.3, -.3), (-5, 0),
             (-4.2, -.2), (5.1, .1), (6.4, .2), (11.8, .2), (21.5, 0), (22.9, 0), (28, .3)]
STUBS = [-22.85, -16.5, .5, 15.1, 17.35]
LIT_STREET = {(0, 2, 0), (0, 5, 0), (1, 1, 0), (1, 4, 0), (1, 8, 0), (2, 0, 0),
              (2, 6, 0), (3, 3, 0), (3, 7, 0), (3, 1, 0)}
LIT_REAR = {(0, 1), (0, 5), (1, 3), (1, 7), (2, 0), (2, 4), (3, 2), (3, 6)}


def opening(m, w, s, z, width, h, n, on=False):
    """A white cased group of n sashes. Both detail levels light the same rooms."""
    w.panel(s, z-.12, width+.26, h+.25, TRIM, .045)
    paint = ROOM if on else PANE
    if not m.detail:
        w.panel(s, z, width, h, paint, .09)
        return
    pitch = width/n
    for i in range(n):
        t = s-width/2+pitch*(i+.5)
        w.panel(t, z, pitch-.1, h, paint, .09)
        w.panel(t, z+h*.49, pitch-.1, .055, TRIM, .12)


def railing(m, a, b, z, h=.95):
    """White top and bottom rails, posts, and pickets close up."""
    w = m.wall(a, b)
    w.box(w.length/2, z+h-.08, w.length, .09, .08, TRIM)
    n = max(1, round(w.length/(1.9 if m.detail else 4)))
    for i in range(n+1):
        w.box(w.length*i/n, z, .13, .13, h+.08, TRIM)
    if m.detail:
        w.box(w.length/2, z+.1, w.length, .06, .06, TRIM)
        k = max(2, round(w.length/.27))
        for i in range(1, k):
            m.box(*w.xy(w.length*i/k), z+.14, .045, .045, h-.2, TRIM, w.angle, top=False, bottom=False)


def porch(m, face, x0, x1, steps, doors):
    """Raised entry with its shingled hood. steps is -1 west or 1 east."""
    mid, long = (x0+x1)/2, x1-x0
    front = face+1.05
    m.box(mid, face+.525, -.5, long, 1.05, 1.36, TRIM, top=False, bottom=False)
    m.box(mid, face+.535, .86, long+.06, 1.07, .07, DECK)
    # hood, open below
    a, b = x0-.12, x1+.12
    y = face+.98
    m.quad((a, y, 3.02), (b, y, 3.02), (b, face, 3.52), (a, face, 3.52), SHINGLES)
    m.quad((b, y, 2.78), (a, y, 2.78), (a, y, 3.02), (b, y, 3.02), TRIM)
    m.quad((a, face, 2.78), (b, face, 2.78), (b, y, 2.78), (a, y, 2.78), TRIM)
    for x, flip in ((a, False), (b, True)):
        p = [(x, y, 2.78), (x, face, 2.78), (x, face, 3.52), (x, y, 3.02)]
        m.quad(*(p[::-1] if flip else p), TRIM)
    w = m.wall((x1, face), (x0, face))
    for i in range(doors):
        s = long*(i+.62)/(doors+.25)
        w.panel(s, .93, 1.12, 1.85, TRIM, .045)
        w.panel(s, 1.08, .62, 1.5, glass("70504a"), .09)
    railing(m, (x1, front-.07), (x0, front-.07), .93)
    closed = x1 if steps < 0 else x0
    railing(m, (closed, face+.12), (closed, front-.07), .93)
    edge = x0 if steps < 0 else x1
    for i in range(4):
        m.box(edge+steps*(.14+.28*i), face+.56, -.5, .28, .92, 1.2-.24*i, DECK, bottom=False)
    if m.detail:
        # sloping stair rail
        p, q = (edge, front-.07, 1.82), (edge+steps*1.1, front-.07, 1.0)
        m.beam(p, q, .045, TRIM, 4)
        m.box(q[0], q[1], -.2, .13, .13, 1.3, TRIM)
        for i in range(1, 4):
            t = i/4
            m.box(p[0]+(q[0]-p[0])*t, p[1], .85-.85*t, .045, .045, .93, TRIM, top=False, bottom=False)


def shell(m):
    front = [p for x0, x1, f, r, _ in reversed(MODULES) for p in ((x1, f), (x0, f))]
    rear = [p for x0, x1, f, r, _ in MODULES for p in ((x0, r), (x1, r))]
    ring = rear+front
    m.sides([*ring], BASE, ring, .12, STONE)
    m.sides([*ring], .12, ring, EAVE, SIDING)
    # upper rear wall, including the small jogs between modules
    for a, b in zip(rear, rear[1:]):
        m.quad((*a, EAVE), (*b, EAVE), (*b, TOP), (*a, TOP), SIDING)
    for i, (x, f, r) in enumerate(((MODULES[0][0], MODULES[0][2], MODULES[0][3]),
                                  (MODULES[-1][1], MODULES[-1][2], MODULES[-1][3]))):
        p = [(x, f, EAVE), (x, r, EAVE), (x, r, TOP), (x, f-BACK, TOP)]
        m.quad(*(p[::-1] if i else p), SIDING)
    # flat roof behind the raised edge
    west, east = MODULES[0][0]+COPING, MODULES[-1][1]-COPING
    lo, hi = [], []
    for i, (x0, x1, f, r, _) in enumerate(MODULES):
        a, b = west if i == 0 else x0, east if i == 3 else x1
        lo += [(a, r+COPING), (b, r+COPING)]
        hi = [(b, f-BACK-COPING), (a, f-BACK-COPING)]+hi
        m.quad(*[(x, y, TOP) for x, y in ((x0, r), (x1, r), (x1, r+COPING), (x0, r+COPING))], TRIM)
        y = f-BACK
        m.quad(*[(x, v, TOP) for x, v in ((x0, y-COPING), (x1, y-COPING), (x1, y), (x0, y))], TRIM)
    for x0, x1, k in ((MODULES[0][0], west, 0), (east, MODULES[-1][1], 3)):
        y0, y1 = MODULES[k][3]+COPING, MODULES[k][2]-BACK-COPING
        m.quad((x0, y0, TOP), (x1, y0, TOP), (x1, y1, TOP), (x0, y1, TOP), TRIM)
    inner = lo+hi
    m.cap(inner, FLAT, ROOF)
    back = inner[::-1]
    m.sides(back, FLAT, back, TOP, "898d8e")


def mansard(m, module):
    x0, x1, f, r, dormers = module
    x = x0
    spans = []
    for a, b in dormers:
        spans.append((x, a))
        x = b
    spans.append((x, x1))
    y = f-BACK
    for a, b in spans:
        m.quad((b, f, EAVE), (a, f, EAVE), (a, y, TOP), (b, y, TOP), SHINGLES)
        w = m.wall((b, f), (a, f))
        w.box((b-a)/2, EAVE-.12, b-a, .09, .2, TRIM, .05)
    for i, (a, b) in enumerate(dormers):
        c = (a+b)/2
        w = m.wall((b, f), (a, f))
        for x, flip in ((a, True), (b, False)):
            p = [(x, f, EAVE), (x, f, TOP), (x, y, TOP)]
            m.tri(*(p if not flip else p[::-1]), SIDING)
        w.panel((b-a)/2, EAVE, b-a, TOP-EAVE, SIDING, 0)
        if i == 1:
            back = y-COPING
            m.tri((b, f, TOP), (a, f, TOP), (c, f, PEAK), SIDING)
            m.tri((a, back, TOP), (b, back, TOP), (c, back, PEAK), SIDING)
            m.quad((b, back, TOP), (b, f, TOP), (c, f, PEAK), (c, back, PEAK), SHINGLES)
            m.quad((a, f, TOP), (a, back, TOP), (c, back, PEAK), (c, f, PEAK), SHINGLES)
            for p in (a, b) if m.detail else ():
                m.beam((p, f+.03, TOP), (c, f+.03, PEAK), .08, TRIM, 4)
        else:
            m.quad((a, y, TOP), (b, y, TOP), (b, f, TOP), (a, f, TOP), TRIM)
            w.box((b-a)/2, TOP-.2, b-a+.1, .09, .2, TRIM, .05)


def street(m, k, module):
    x0, x1, f, r, dormers = module
    w = m.wall((x1, f), (x0, f))
    centres = [(a+b)/2 for a, b in dormers]
    lower = [x0+1, centres[1], x1-1]
    on = lambda i: (k, i, 0) in LIT_STREET
    for i, x in enumerate(lower):
        opening(m, w, x1-x, 1.55, 1.42, 1.4, 2, on(i))
    for i, x in enumerate(centres):
        n = 4 if i == 1 else 3
        opening(m, w, x1-x, 4.45, .72*n, 1.35, n, on(3+i))
        opening(m, w, x1-x, 7.2, 1.35, 1.4, 2, on(6+i))
    for i in (0, 1):
        x = (centres[i]+centres[i+1])/2
        opening(m, w, x1-x, 4.95, .7, .8, 1)
        if m.detail:
            t = x1-(centres[1]+(-1.9 if i == 0 else 1.9))
            w.box(t, 4.75, .62, .3, .42, "c7c5bd", .15)
    porch(m, f, x0+2.1, x0+6.5, 1, 2 if k % 2 else 3)
    porch(m, f, x1-6.5, x1-2.1, -1, 2)
    for x in (x0, x1):
        w.box(x1-x, .12, .15, .1, EAVE-.2, TRIM, .02)
    if m.detail:
        for i in range(12):
            z = .55+.5*i
            w.panel(w.length/2, z, w.length, .035, COURSE, .015)
        for a, b in dormers:
            for i in range(6):
                w.panel(x1-(a+b)/2, 6.95+.5*i, b-a, .035, COURSE, .015)


def rear(m, k, module):
    x0, x1, f, r, _ = module
    w = m.wall((x0, r), (x1, r))
    bay = w.length/3
    for i in range(3):
        s = bay*i
        flip = i % 2
        door, small = (bay*.7, bay*.24) if flip else (bay*.3, bay*.76)
        opening(m, w, s+door, 3.52, 1.8, 2.0, 2, (k, i) in LIT_REAR)
        opening(m, w, s+small, 4.35, .85, 1.1, 1)
        opening(m, w, s+door, 7.05, 1.55, 1.4, 2, (k, i+3) in LIT_REAR)
        opening(m, w, s+small, 7.55, .7, .85, 1, (k, i+6) in LIT_REAR)
        if m.detail:
            # under the decks
            opening(m, w, s+door, .3, 1.7, 1.95, 2)
            opening(m, w, s+small, 1.1, .85, 1.1, 1)
    if m.detail:
        for i in range(19):
            w.panel(w.length/2, .55+.5*i, w.length, .035, COURSE, .015)


def decks(m):
    for i, (x0, x1, y) in enumerate(DECKS):
        # Every slab meets the rear wall, wherever that module steps.
        wall = max(r for a, b, f, r, _ in MODULES if a < x1 and b > x0)
        m.box((x0+x1)/2, (y+wall)/2, 3.14, x1-x0, wall-y, .22, TRIM, top=DECK)
        railing(m, (x0+.04, y+.06), (x1-.04, y+.06), 3.36)
        if i and abs(DECKS[i-1][2]-y) > .2:
            other = DECKS[i-1][2]
            railing(m, (x0, min(y, other)+.06), (x0, max(y, other)+.06), 3.36)
        for x in (x0+.2, x1-.2):
            m.box(x, y+.15, -.4, .14, .14, 3.54, TRIM, top=False, bottom=False)
    railing(m, (32.88, -5.79), (32.88, -4.3), 3.36)
    # end stair at the west, and the lower flight from the wide east deck
    for x, y, d in ((-33.1, -5.2, -1), (22, -6.75, -1)):
        if not m.detail:
            m.beam((x, y, 3.1), (x+d*2.86, y, .1), .3, DECK, 4)
        for i in range(11 if m.detail else 0):
            m.box(x+d*(.13+.26*i), y, 3.1-.28*i, .28, 1.0, .1, DECK)
        for side in (-.52, .52):
            a, b = (x, y+side), (x+d*2.86, y+side)
            m.beam((*a, 4.25), (*b, 1.15), .05, TRIM, 4)
            m.beam((*a, 3.2), (*b, .1), .09, TRIM, 4)
            m.box(*b, -.3, .13, .13, 1.55, TRIM)


def roof(m):
    for x, y in SKYLIGHTS:
        m.box(x, y, FLAT, .85, .85, .28, "dfe1dd", bottom=False)
        m.quad(*[(x+a, y+b, FLAT+.31) for a, b in ((-.29, -.29), (.29, -.29), (.29, .29), (-.29, .29))],
               glass("60737e"))
    for x in STUBS:
        m.box(x, -2.85, FLAT, .5, 1.5, 1.08, "9da1a1", top=TRIM, bottom=False)
    if m.detail:
        for x in (-28.2, -12.6, -6.4, 4.2, 12.9, 20, 29.4):
            m.column(x, -1.9, FLAT, .09, .42, metal("3f4548"), 6)
            m.column(x+.5, -1.5, FLAT, .07, .34, metal("3f4548"), 6)


def build(m):
    shell(m)
    for k, module in enumerate(MODULES):
        mansard(m, module)
        street(m, k, module)
        rear(m, k, module)
    decks(m)
    roof(m)
    if m.detail:
        # siding courses on the two end walls
        for a, b in (((MODULES[-1][1], -4.2), (MODULES[-1][1], 5.1)),
                     ((-33.1, 5.2), (-33.1, -4.1))):
            w = m.wall(a, b)
            for i in range(12):
                w.panel(w.length/2, .55+.5*i, w.length, .035, COURSE, .015)
            for i in range(6):
                z = 6.75+.5*i
                cut = BACK*(z-EAVE)/(TOP-EAVE)
                mid = (w.length-cut)/2 if a[1] < b[1] else (w.length+cut)/2
                w.panel(mid, z, w.length-cut-.05, .035, COURSE, .015)
