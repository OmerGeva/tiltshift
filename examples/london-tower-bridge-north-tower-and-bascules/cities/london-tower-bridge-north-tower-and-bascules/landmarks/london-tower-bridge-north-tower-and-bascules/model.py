"""Tower Bridge, north river pier and tower with the closed central span.

Zero is the river at high water. +Y runs north along the bridge axis.
"""
from math import cos, hypot, pi, sin
from art import (ashlar, brass, glass, metal, rectangle,
                 standing_seam, warm)

HALF = 10.67                       # half of the 70 ft pier
MID, SOUTH = -HALF-30.48, -HALF-60.96   # meeting of the leaves, south pier face
LANDING = SOUTH-4.57               # walkway supports stand 15 ft behind the pier face
END = 28.2                         # half of the 185 ft pier


def cutwater(k=0):
    """Straight flanks with a rounded, slightly pointed nose at each end."""
    nose = [(14.6, -1), (19.6, -.93), (24, -.68), (27, -.34), (END, 0),
            (27, .34), (24, .68), (19.6, .93), (14.6, 1)]
    ring = [(x+k, y*(HALF+k)) for x, y in nose]
    return ring+[(-x, -y) for x, y in ring]


def grounds():
    """The pier and the 49 ft deck of the two leaves, which stand above the strip."""
    ring = cutwater(.35)
    s = SOUTH+.05
    return ring[:-1]+[ring[-1], (-7.9, -HALF-.35), (-7.9, s), (7.9, s), (7.9, -HALF-.35)]


PIER = cutwater()
SPAN = [(-7.6, SOUTH+.35), (7.6, SOUTH+.35), (7.6, -HALF), (-7.6, -HALF)]
PLACE = dict(name="Tower Bridge North Tower and Bascules", at=[-0.07514355, 51.50586192],
             angle=-22.62, group="attraction", view=[0, -27, 29, 17.95, 64, -27],
             detail=95, replace=[PIER, SPAN],
             lot=dict(ground=grounds(), surface="plaza"))

GRANITE = ashlar("a59b89")
DARK = ashlar("8b8375")
PORTLAND = ashlar("d8cdb8")
TIDE = ashlar("5b594b")
SLATE = standing_seam("727d79")
SPIRE = ashlar("9a9484")
GLASS = glass("394650")
SKY = metal("5aa6c9")
BLUE = metal("3f6d9e")
WHITE = metal("e3e8e9")
STEEL = metal("62747e")
GOLD = brass("d3a649")
ROAD = "55585b"
WALK = ashlar("aaa497")

DECK = 9.4
EAVES = 48.6
W, D = 18.5, 10.7                  # masonry between the corner turrets
TX, TY = 9.15, 5.05


def occupied(face, floor, bay):
    return (face*7+floor*5+bay*11+floor*bay*3) % 9 < 2


def pane(m, wall, s, z, w, h, key, out=.1):
    """One stone-framed light. Rooms keep their lamps at both scales."""
    on = occupied(*key)
    if m.detail:
        wall.panel(s, z-.22, w+.5, h+.44, PORTLAND, out)
        wall.panel(s, z, w, h, warm("e9b878") if on else GLASS, out+.05)
    else:
        wall.panel(s, z, w, h, warm("e9b878") if on else GLASS, out+.04)


def group(m, wall, s, z, n, w, h, key, step=None):
    """A mullioned window. The distant copy merges its dark lights."""
    step = step or w+.24
    if m.detail:
        wall.panel(s, z-.3, n*step+.42, h+.62, PORTLAND, .09)
        for i in range(n):
            on = occupied(*key, i)
            wall.panel(s+(i-(n-1)/2)*step, z, w, h, warm("e9b878") if on else GLASS, .15)
        wall.panel(s, z+h*.56, n*step, .15, PORTLAND, .19)
    else:
        wall.panel(s, z-.3, n*step+.42, h+.62, PORTLAND, .09)
        wall.panel(s, z, n*step-.24, h, GLASS, .15)
        for i in range(n):
            if occupied(*key, i):
                wall.panel(s+(i-(n-1)/2)*step, z, w, h, warm("e9b878"), .2)


def pier(m):
    lower, upper = cutwater(.35), cutwater()
    m.prism(lower, -.4, 2.2, TIDE, cap=False)
    m.sides(lower, 2.2, upper, 2.7, DARK)
    m.prism(upper, 2.7, DECK, GRANITE, cap=WALK)
    if m.detail:
        for z in (4.4, 6.2, 7.9):
            m.sides(cutwater(.05), z, cutwater(.05), z+.1, DARK)
    # Solid curved parapets stand around both noses, clear of the roadway.
    rail = cutwater()
    inner = cutwater(-.55)
    for start in (0, 9):
        for i in range(start, start+8):
            a, b, c, d = rail[i], rail[i+1], inner[i+1], inner[i]
            m.quad((*a, DECK), (*b, DECK), (*b, DECK+1.25), (*a, DECK+1.25), GRANITE)
            m.quad((*c, DECK), (*d, DECK), (*d, DECK+1.25), (*c, DECK+1.25), GRANITE)
            m.quad((*a, DECK+1.25), (*b, DECK+1.25), (*c, DECK+1.25), (*d, DECK+1.25), PORTLAND)
    m.box(0, 0, DECK, 9.4, 2*HALF, .06, ROAD, bottom=False)
    # Round stone engine house on the west nose, steel lookout on the east.
    m.column(-20.2, 0, DECK, 4.3, 3.4, GRANITE, 12 if m.detail else 8, cap=False)
    m.column(-20.2, 0, DECK+3.4, 4.65, .4, PORTLAND, 12 if m.detail else 8)
    m.column(-20.2, 0, DECK+3.8, 4.2, 1.5, SLATE, 12 if m.detail else 8, upper=.7)
    m.box(19.6, -2.2, DECK, 4.4, 4.4, 2.9, BLUE, bottom=False)
    m.box(19.6, -2.2, DECK+2.9, 5.2, 5.2, .22, WHITE)
    m.box(19.6, -2.2, DECK+3.12, 3.2, 3.2, 2.1, GLASS, top=False, bottom=False)
    m.box(19.6, -2.2, DECK+5.22, 3.9, 3.9, .3, SKY)
    m.beam((21.2, -.6, DECK+5.4), (21.2, -.6, DECK+10.4), .09, WHITE, 4)
    if m.detail:
        for i in range(6):
            a = pi/6+i*pi/3
            m.box(-20.2+4.2*cos(a), 4.2*sin(a), DECK+1, .9, .22, 1.7, GLASS, a+pi/2)
        for x, y in ((17.1, -4.7), (22.1, -4.7), (22.1, .3), (17.1, .3)):
            m.beam((x, y, DECK+3.1), (x, y, DECK+4.2), .06, WHITE, 4)
        m.edge([(17.1, -4.7), (22.1, -4.7), (22.1, .3), (17.1, .3)], DECK+4.2, .06, WHITE, 4)


def portal(m):
    """The road passes under a broad flattened arch in both long faces."""
    half, spring, rise, top = 4.8, 14.6, 4.2, 21.2
    for side in (-1, 1):
        w = W/2-half
        m.box(side*(half+w/2), 0, DECK, w, D, top-DECK, GRANITE, top=False, bottom=False)
    n = 12 if m.detail else 6
    arc = [(half*cos(pi*i/n), spring+rise*sin(pi*i/n)**.86 if 0 < i < n else spring) for i in range(n+1)]
    for (x, z), (u, v) in zip(arc, arc[1:]):
        m.quad((x, D/2, z), (x, -D/2, z), (u, -D/2, v), (u, D/2, v), DARK)
        for y in (-D/2, D/2):
            a, b = ((u, y), (x, y)) if y < 0 else ((x, y), (u, y))
            za, zb = (v, z) if y < 0 else (z, v)
            m.quad((*a, za), (*b, zb), (*b, top), (*a, top), GRANITE)
            # Pale moulded arch ring in front of the darker granite.
            k = 1.13
            o = y+(-.16 if y < 0 else .16)
            p, q = (x*k, spring+(z-spring)*k+.12), (u*k, spring+(v-spring)*k+.12)
            ring = [(u, o, v), (x, o, z), (p[0], o, p[1]), (q[0], o, q[1])]
            m.quad(*(ring if y < 0 else ring[::-1]), PORTLAND)
    if m.detail:
        for y in (-D/2-.2, D/2+.2):
            for x in (-5.12, 5.12):
                m.box(x, y, DECK, .62, .5, spring-DECK, PORTLAND, bottom=False)
            for i in range(15):       # corbels below the first gallery
                m.box((i-7)*1.0, y, 20.25, .42, .72, .75, PORTLAND)
            for x in (-6.9, 6.9):     # painted steel lanterns by the arch
                m.box(x, y+(-.45 if y < 0 else .45), 17.4, .85, .85, 1.8, SKY)
    for y in (-D/2-.42, D/2+.42):
        m.box(0, y, 21, 15.1, .95, 1.15, PORTLAND)


def turret(m, x, y):
    n = 8
    p = pi/8
    m.column(x, y, DECK, 2.02, 2.6, DARK, n, cap=False, phase=p)
    m.column(x, y, DECK+2.6, 2.02, .5, PORTLAND, n, upper=1.72, cap=False, phase=p)
    m.column(x, y, DECK+3.1, 1.72, 41.1-DECK, GRANITE, n, cap=False, phase=p)
    m.column(x, y, 44.2, 1.72, .7, PORTLAND, n, upper=2.05, cap=False, phase=p)
    m.column(x, y, 44.9, 2.05, 6.3, PORTLAND, n, cap=False, phase=p)
    m.column(x, y, 51.2, 2.3, .55, PORTLAND, n, phase=p)
    m.column(x, y, 51.75, 1.86, 6.75, SPIRE, n, upper=.16, cap=False, phase=p)
    m.beam((x, y, 58.3), (x, y, 60.3), .11, PORTLAND, 4)
    if m.detail:
        for z in (21.2, 28.2, 35.2):
            m.column(x, y, z, 1.94, .42, PORTLAND, n, phase=p)
        for i in range(n):          # blind lancets, then small gables on the crown
            a = i*pi/4
            m.box(x+1.9*cos(a), y+1.9*sin(a), 46.1, .5, .12, 3.7, DARK, a+pi/2)
            m.box(x+2.12*cos(a), y+2.12*sin(a), 51.75, .75, .2, .62, PORTLAND, a+pi/2)
        m.box(x, y, 59.35, .85, .14, .16, PORTLAND)
        m.box(x, y, 59.35, .14, .85, .16, PORTLAND)


def dormer(m, wall, wide, face):
    """Tall stone gable rising through the eaves into the main roof."""
    s, base, shoulder, peak = wall.length/2, EAVES-.1, 52.5, 56.4
    back = -(3.3 if face % 2 else 2.7)
    a, b = s-wide/2, s+wide/2
    p = wall.pt
    m.quad(p(a, base, .3), p(b, base, .3), p(b, shoulder, .3), p(a, shoulder, .3), PORTLAND)
    m.tri(p(a, shoulder, .3), p(b, shoulder, .3), p(s, peak, .3), PORTLAND)
    m.quad(p(a, base, back), p(a, base, .3), p(a, shoulder, .3), p(a, shoulder, back), GRANITE)
    m.quad(p(b, base, .3), p(b, base, back), p(b, shoulder, back), p(b, shoulder, .3), GRANITE)
    m.quad(p(a, shoulder, .3), p(s, peak, .3), p(s, peak, back), p(a, shoulder, back), SLATE)
    m.quad(p(s, peak, .3), p(b, shoulder, .3), p(b, shoulder, back), p(s, peak, back), SLATE)
    for i in range(3):
        t = s+(i-1)*wide*.27
        pane(m, wall, t, 49.4, wide*.17, 2.5, (face, 6, i), .34)
    if m.detail:
        wall.panel(s, 53, .95, 1.35, DARK, .4)
        for e in (a, b):
            wall.box(e, base, .62, .7, 5.1, PORTLAND, .3)
            x, y = wall.xy(e, .3)
            m.column(x, y, base+5.1, .42, 1.25, PORTLAND, 4, upper=0, cap=False, phase=pi/4+wall.angle)
        m.beam(p(a, shoulder, .36), p(s, peak, .36), .15, PORTLAND, 4)
        m.beam(p(b, shoulder, .36), p(s, peak, .36), .15, PORTLAND, 4)
        m.beam(p(s, peak, .3), p(s, peak+1, .3), .1, PORTLAND, 4)


def tower(m):
    portal(m)
    m.box(0, 0, 21.2, W, D, EAVES-21.2, GRANITE, bottom=False)
    for x in (-TX, TX):
        for y in (-TY, TY):
            turret(m, x, y)
    for z, h, out in ((28, .5, .5), (35, .5, .5), (41.6, .65, .8), (47.7, .9, .9)):
        m.box(0, 0, z, W+out, D+out, h, PORTLAND)
    for f, wall in enumerate(m.walls(rectangle(0, 0, W, D))):
        s = wall.length/2
        broad = f % 2 == 0
        if broad:
            group(m, wall, s, 23, 4, .82, 4, (f, 1))
            group(m, wall, s, 30.1, 4, .82, 3.8, (f, 2))
            wall.arch(s, 36.7, 4.1, 4.3, PORTLAND, .09, 8 if m.detail else 5)
            wall.arch(s, 37, 3.4, 3.65, GLASS, .16, 8 if m.detail else 5)
            group(m, wall, s, 43.4, 3, .8, 3, (f, 4))
            for i, t in enumerate((-4.4, 4.4)):
                group(m, wall, s+t, 23.5, 2, .72, 2.8, (f+i, 1))
                group(m, wall, s+t, 30.6, 2, .72, 2.8, (f+i, 2))
                group(m, wall, s+t, 37.3, 2, .72, 2.5, (f+i, 3))
            if m.detail:
                for x in (-.85, 0, .85):
                    wall.panel(s+x, 37, .16, 3, PORTLAND, .22)
                wall.box(s, 35.2, 5.2, 1.3, .35, PORTLAND, .5)
                wall.box(s, 35.55, 5.2, .18, .85, PORTLAND, 1.05)
        else:
            group(m, wall, s, 12, 3, .8, 3, (f, 0))
            if m.detail:
                for t in (-2.2, 2.2):
                    pane(m, wall, s+t, 16.8, .7, 1.9, (f, 0, 5))
            group(m, wall, s, 17, 2, .8, 2.1, (f, 7))
            group(m, wall, s, 23.2, 4, .82, 3.3, (f, 1))
            group(m, wall, s, 30.2, 4, .82, 3.3, (f, 2))
            group(m, wall, s, 36.9, 4, .82, 3, (f, 3))
            group(m, wall, s, 43.3, 3, .82, 3, (f, 4))
            wall.box(s, 21, wall.length-3, .7, .7, PORTLAND, .2)
            if m.detail:
                wall.box(s, 42.1, 4.9, 1.1, .85, PORTLAND, .42)
                for i in range(9):
                    wall.box(s+(i-4)*.72, 40.95, .3, .62, .7, PORTLAND, .25)
        if m.detail:                # merlons on the eaves parapet
            n = 13 if broad else 7
            for i in range(n):
                t = 2.2+(wall.length-4.4)*i/(n-1)
                if abs(t-s) > (3.4 if broad else 2.7):
                    wall.box(t, EAVES, .68, .4, .95, PORTLAND, .2)
        dormer(m, wall, 6 if broad else 4.7, f)
    # Steep slate roof, cresting and the gilded lantern.
    base, crown = rectangle(0, 0, W-2, D-1), rectangle(0, 0, 3.6, 1.9)
    m.prism(base, EAVES, 60.4, SLATE, cap=DARK, roof=crown)
    m.box(0, 0, 60.4, 4.1, 2.4, .4, PORTLAND)
    m.box(0, 0, 60.8, 2.7, 1.4, 1.1, GOLD, bottom=False)
    m.column(0, 0, 61.9, .72, 1.5, GOLD, 6, upper=.2, cap=False)
    m.beam((0, 0, 63.3), (0, 0, 65), .1, GOLD, 4)
    if m.detail:
        for x in (-1.75, -.6, .6, 1.75):
            for y in (-.95, .95):
                m.column(x, y, 60.8, .16, 1.35, GOLD, 4, upper=0, cap=False)
        m.box(0, 0, 64.05, .8, .12, .14, GOLD)
        for x in (-4.4, 4.4):       # little roof lights high on the slates
            for y in (-1, 1):
                m.box(x, y*2.55, 54.1, 1, 1, 1.3, SLATE)


def soffit(y):
    """Bottom chord. The leaves spring low at the piers and meet thin."""
    t = min(1, abs(y-MID)/30.48)
    return top(y)-1.15-4.25*t**1.75


def top(y):
    t = min(1, abs(y-MID)/30.48)
    return DECK+.65*(1-t*t)


def leaf(m, sign):
    """One 100 ft leaf from its pier face to the joint at midstream."""
    n = 10 if m.detail else 5
    ys = [MID+sign*(.06+30.42*i/n) for i in range(n+1)]
    if sign < 0:
        ys = ys[::-1]
    edge = 7.62
    for y0, y1 in zip(ys, ys[1:]):
        a, b, c, d = top(y0), top(y1), soffit(y0), soffit(y1)
        for x0, x1, dz, paint in ((-4.7, 4.7, .06, ROAD), (-edge, -4.7, .2, WALK), (4.7, edge, .2, WALK)):
            m.quad((x0, y0, a+dz), (x1, y0, a+dz), (x1, y1, b+dz), (x0, y1, b+dz), paint)
        m.quad((-edge, y1, b-.75), (edge, y1, b-.75), (edge, y0, a-.75), (-edge, y0, a-.75), STEEL)
        for s in (-1, 1):
            x = s*edge
            def face(k, za, zb, zc, zd, paint):
                p = [(x+s*k, y0, za), (x+s*k, y1, zb), (x+s*k, y1, zd), (x+s*k, y0, zc)]
                m.quad(*(p if s > 0 else p[::-1]), paint)
                q = [(x+s*k-s*.24, *v[1:]) for v in p]
                m.quad(*(q[::-1] if s > 0 else q), paint)
            face(.12, a-.75, b-.75, a+.3, b+.3, BLUE)       # fascia
            face(.1, a+.3, b+.3, a+1.3, b+1.3, WHITE if m.detail else BLUE)
            m.beam((x, y0, a+1.36), (x, y1, b+1.36), .15, BLUE, 4)
            # Open web below: chords, uprights and one diagonal per bay.
            m.beam((x, y0, c), (x, y1, d), .3, SKY, 4)
            deep = (y0, y1) if abs(y0-MID) > abs(y1-MID) else (y1, y0)
            m.beam((x, deep[0], top(deep[0])-.7), (x, deep[1], soffit(deep[1])), .17, SKY, 4)
            m.beam((x, deep[0], top(deep[0])-.7), (x, deep[0], soffit(deep[0])), .2, SKY, 4)
            if m.detail:
                m.beam((x, y0, a+.38), (x, y1, b+.38), .13, BLUE, 4)
                for k in range(3):
                    y = y0+(y1-y0)*(k+.5)/3
                    z = top(y)
                    m.box(x, y-(y1-y0)/6, z+.3, .42, .2, 1.05, BLUE, bottom=False)
                    for u, v in ((-.42, .42), (.42, -.42)):
                        m.wire((x+s*.14, y+u, z+.45), (x+s*.14, y+v, z+1.2), .05, SKY)
        for x in (-2.6, 2.6):       # two inner girders, plain because they sit in shade
            for q in (0, 1):
                p = [(x, y0, a-.75), (x, y1, b-.75), (x, y1, d), (x, y0, c)]
                m.quad(*(p[::-1] if q else p), STEEL)
            m.box(x, (y0+y1)/2, min(c, d)-.02, .5, abs(y1-y0), .14, STEEL)
        if m.detail:
            m.beam((-edge, y1, d), (edge, y1, d), .16, STEEL, 4)
    # Close both cut ends of the deck.
    for y in (ys[0], ys[-1]):
        m.box(0, y, top(y)-.75, 2*edge, .1, .8, STEEL)
    if m.detail:
        for i in range(1, 8):       # centre dashes, no lettering
            y = MID+sign*30.48*i/8
            m.quad((-.07, y-.95, top(y-.95)+.09), (.07, y-.95, top(y-.95)+.09),
                   (.07, y+.95, top(y+.95)+.09), (-.07, y+.95, top(y+.95)+.09), WHITE)


def walkways(m):
    """High footways. Blue chords and white lattice around a glazed passage."""
    y0, y1 = LANDING, -D/2
    length, low, high = y1-y0, 42.7, 46.3
    mid = (y0+y1)/2
    n = 18 if m.detail else 8
    for x in (-7.1, 7.1):
        m.box(x, mid, low, 3.2, length, .3, STEEL)
        m.box(x, mid, low+.3, 2.9, length, high-low-.3, glass("4a6470"), top=False, bottom=False)
        m.box(x, mid, high, 3.5, length, .28, SLATE)
        for s in (-1, 1):
            u = x+s*1.72
            m.box(u, mid, low-.35, .3, length, .75, SKY)
            m.box(u, mid, high-.3, .3, length, .55, SKY)
            for i in range(n):
                a, b = y0+length*i/n, y0+length*(i+1)/n
                pairs = ((low+.4, high-.3), (high-.3, low+.4)) if m.detail else (((low+.4, high-.3),) if i % 2 else ((high-.3, low+.4),))
                for p, q in pairs:
                    if m.detail:
                        m.beam((u, a, p), (u, b, q), .11, WHITE, 3)
                    else:
                        m.wire((u, a, p), (u, b, q), .13, WHITE)
            m.box(u+s*.12, MID, low-.5, .34, 3.2, high-low+1.1, WHITE)   # blank centre panel
            if m.detail:
                m.box(u+s*.2, MID, low+.55, .34, 1.7, 2.2, SKY)
                m.beam((u+s*.24, y0, low-.75), (u+s*.24, y1, low-.75), .1, STEEL, 4)
        m.beam((x, MID+x*.45, high), (x, MID+x*.45, high+6), .09, WHITE, 4)
        for q in (0, 1):            # plain cloth without a device
            p = [(x, MID+x*.45, high+4.5), (x+2.2, MID+x*.45+.5, high+4.4),
                 (x+2.2, MID+x*.45+.5, high+5.7), (x, MID+x*.45, high+5.8)]
            m.quad(*(p[::-1] if q else p), "b8483f")


def lights(m):
    for x in (-13.4, 13.4):
        m.light(x, 0, DECK+.3, 8.5, "ffd7a0")
    for y in (-8.4, 8.4):
        m.light(0, y, DECK+.3, 7, "ffd7a0")
    for y in (-22, MID, -60):
        for x in (-6.9, 6.9):
            z = top(y)
            m.beam((x, y, z+.2), (x, y, z+4.6), .08, BLUE, 4)
            m.light(x, y, z+4.75, 5.4, "ffd7a0", True)


def build(m):
    pier(m)
    tower(m)
    leaf(m, 1)
    leaf(m, -1)
    walkways(m)
    lights(m)
