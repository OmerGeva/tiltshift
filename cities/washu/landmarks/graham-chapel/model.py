"""Graham Chapel · Washington University in St. Louis.

Local +X runs along the ridge toward the east end. Heights are metres above the
lawn. Survey dimensions and estimates are listed in source.json.
"""
from math import cos, hypot, pi, sin, sqrt, tau
from art import ashlar, circle, glass, lit_stone, metal, pavers, rectangle, shingle, warm

PLACE = {'name': 'Graham Chapel',
 'at': [-90.3088858, 38.6482235],
 'angle': -7.2,
 'group': 'attraction',
 'view': [0, 0, 8, 19.15, 58, 142],
 'detail': 70,
 'replace': [],
 'anchor': [0, 0, 24.6]}

GRANITE = ashlar("a8857a")

STONE = "d8ccb4"
PALE = lit_stone("e4dac5")
SLATE = shingle("788886")
LEAD = glass("33424f")
GLOW = warm("e0a864")
OAK = "a9672f"
IRON = metal("2f3437")

L, B = 19.55, 8.1           # outer wall faces from the centre
SILL, TOP = 12.85, 13.55    # crenel and merlon levels along the sides
PIERS = [-13.65, -9.15, -4.57, 0, 4.57, 9.15, 13.65]
TURRETS = [(-19.24, -7.45), (-19.24, 7.45), (19.24, -7.45), (19.24, 7.45)]


def poly(w, pts, tint, out):
    """Convex counterclockwise face on a wall, given in (along, up)."""
    a = w.pt(*pts[0], out)
    for p, q in zip(pts[1:], pts[2:]):
        w.model.tri(a, w.pt(*p, out), w.pt(*q, out), tint)


def bar(w, a, b, t, tint, out, back=None):
    """Flat stone bar between two (along, up) points, with optional side faces."""
    (s, z), (u, v) = a, b
    k = t/2/hypot(u-s, v-z)
    dx, dz = (v-z)*k, -(u-s)*k
    m = w.model
    p, q, r, o = (s+dx, z+dz), (u+dx, v+dz), (u-dx, v-dz), (s-dx, z-dz)
    m.quad(w.pt(*p, out), w.pt(*q, out), w.pt(*r, out), w.pt(*o, out), tint)
    if back is not None:
        m.quad(w.pt(*p, back), w.pt(*q, back), w.pt(*q, out), w.pt(*p, out), tint)
        m.quad(w.pt(*r, back), w.pt(*o, back), w.pt(*o, out), w.pt(*r, out), tint)


def outline(s, z, half, spring, rise, n):
    """Pointed opening, from the lower right corner over the head to lower left."""
    R = (half*half+rise*rise)/(2*half)
    right = [(half-R+sqrt(max(0, R*R-(rise*i/n)**2)), spring+rise*i/n) for i in range(n+1)]
    right[-1] = (0, spring+rise)
    path = [(half, z)]+right
    return [(s+x, y) for x, y in path]+[(s-x, y) for x, y in path[-2::-1]]


def surround(w, inner, outer, tint, out, back):
    m = w.model
    for (a, b), (c, d) in zip(zip(inner, inner[1:]), zip(outer, outer[1:])):
        m.quad(w.pt(*a, out), w.pt(*c, out), w.pt(*d, out), w.pt(*b, out), tint)
        if m.detail:
            m.quad(w.pt(*a, back), w.pt(*a, out), w.pt(*b, out), w.pt(*b, back), tint)
            m.quad(w.pt(*c, out), w.pt(*c, 0), w.pt(*d, 0), w.pt(*d, out), tint)


def gothic(w, s, z, half, spring, rise, lights, transoms, rim, lamps=(), majors=()):
    """Traceried window. `lamps` holds the (light, row) panes with a lamp behind."""
    m = w.model
    n = 6 if m.detail else 3 if half > 2 else 2
    pane, front, web = .04, .24, .15
    hole = outline(s, z, half, spring, rise, n)
    poly(w, hole, LEAD, pane)
    surround(w, hole, outline(s, z-.12, half+rim, spring, rise+rim*1.15, n), STONE, front, pane)
    rows = [z, *transoms, spring]
    step = 2*half/lights
    for i, j in lamps:
        x = s-half+step*(i+.5)
        poly(w, [(x-step*.36, rows[j]+.12), (x+step*.36, rows[j]+.12),
                 (x+step*.36, rows[j+1]-.14), (x-step*.36, rows[j+1]-.14)], GLOW, pane+.04)
    R = (half*half+rise*rise)/(2*half)
    bend = lambda h: R-sqrt(max(0, R*R-h*h))
    for i in range(1, lights):
        x = -half+step*i
        t = .15 if i in majors else .085
        bar(w, (s+x, z), (s+x, spring), t if m.detail else t*1.25, STONE, web, pane if m.detail else None)
        if not m.detail:
            continue
        # Each mullion divides at the springing and crosses its neighbours.
        for way in (-1, 1):
            last = (s+x, spring)
            for k in range(1, 9):
                h = rise*k/8
                y = x+way*bend(h)
                if abs(y) > half-bend(h)-.02:
                    break
                p = (s+y, spring+h)
                bar(w, last, p, t*.85, STONE, web)
                last = p
    for h in transoms:
        bar(w, (s+half, h), (s-half, h), .1 if m.detail else .13, STONE, web+.01, pane if m.detail else None)
    if m.detail:
        # Small arched heads beneath each transom and at the springing.
        for h in rows[1:]:
            for i in range(lights):
                x = s-half+step*i
                for a, b in ((x, x+step*.34), (x+step, x+step*.66)):
                    p, q, r = (a, h-step*.5), (b, h), (a, h)
                    poly(w, [p, q, r] if a < b else [q, p, r], STONE, web-.02)


def block(w, s, z, width, h, tint, out, back=0, top=None, rear=False):
    """Box on a wall without the faces that touch it or the ground."""
    m = w.model
    a, b = s-width/2, s+width/2
    f = [(a, out), (b, out), (b, back), (a, back)]
    ring = [w.xy(*q) for q in f]
    for i in (3, 0, 1, 2) if rear else (3, 0, 1):
        p, q = ring[i], ring[(i+1) % 4]
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
    m.quad(*[(*q, z+h) for q in ring], top or tint)


def string(w, a, b, z, h, d, tint=STONE):
    block(w, (a+b)/2, z, b-a, h, tint, d)


def quoins(w, z, top, wide, narrow, right=True, left=True, course=.42):
    """Alternating long and short dressed stones at the corners of a face."""
    n = max(1, round((top-z)/course/2))
    rise = (top-z)/n
    for on, a, sign in ((left, 0, 1), (right, w.length, -1)):
        if not on:
            continue
        w.panel(a+sign*narrow/2, z, narrow, top-z, STONE, .02)
        for i in range(n):
            w.panel(a+sign*(narrow+wide)/2, z+rise*(i+.25), wide-narrow, rise*.5, STONE, .02)


def spire(m, x, y, z, half, shaft, tip):
    """Square limestone pinnacle with a crocketed spirelet."""
    m.box(x, y, z, 2*half, 2*half, shaft-z, STONE, top=None if m.detail else False, bottom=False)
    r = half*.8
    if not m.detail:
        m.column(x, y, shaft, r*1.5, tip-shaft-.3, PALE, 4, .06, cap=False, phase=pi/4)
        m.column(x, y, tip-.36, .13, .36, PALE, 4, .04)
        return
    base = rectangle(x, y, 2*half+.12, 2*half+.12)
    m.prism(base, shaft-.09, shaft+.05, PALE, bottom=True)
    m.column(x, y, shaft+.05, r*1.35, tip-shaft-.3, PALE, 4, .05, phase=pi/4)
    m.column(x, y, tip-.36, .11, .18, PALE, 4, .13)
    m.column(x, y, tip-.18, .13, .18, PALE, 4, .02)
    if m.detail:
        for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            # Four small gablets around the foot, then crockets on the slopes.
            a, b = x+sx*(half+.03), y+sy*(half+.03)
            m.tri((a+sy*half, b-sx*half, shaft), (a-sy*half, b+sx*half, shaft), (a, b, shaft+.5), STONE)
            m.tri((a+sy*half, b-sx*half, shaft), (a, b, shaft+.5), (x, y, shaft+.5), STONE)
            m.tri((a, b, shaft+.5), (a-sy*half, b+sx*half, shaft), (x, y, shaft+.5), STONE)
        for i in (1, 2.5):
            k = 1-i/4.4
            for q in range(4):
                a = pi/4+q*pi/2
                m.column(x+cos(a)*r*1.35*k, y+sin(a)*r*1.35*k, shaft+(tip-shaft-.3)*i/4.4,
                         .1, .14, PALE, 3, .03, cap=False, phase=a)


def octagon(x, y, apothem):
    return circle(x, y, apothem/cos(pi/8), 8, pi/8)


def turret(m, x, y):
    """Granite octagon, carved limestone stage, open lantern and ogee cap."""
    stages = ((1.86, -1, 1.35), (1.74, 1.35, 3.5), (1.64, 3.5, 16.1))
    bands = ((3.42, 1.8, .16), (12.0, 1.78, .22), (16.0, 1.84, .24))
    if not m.detail:
        stages, bands = ((1.8, -1, 3.5), stages[2]), bands[1:]
    for r, z, top in stages:
        m.prism(octagon(x, y, r), z, top, GRANITE, False if top > 16 else STONE)
    for z, r, h in bands:
        m.prism(octagon(x, y, r), z, z+h, STONE, bottom=m.detail)
    if m.detail:
        for w in m.walls(octagon(x, y, 1.64)):
            quoins(w, 3.6, 12, .4, .22, course=.44)
            quoins(w, 12.22, 16, .4, .22, course=.44)
            w.panel(w.length/2, 13.9, .15, 1.35, "4a4746", .03)
        for w in m.walls(octagon(x, y, 1.74)):
            quoins(w, 1.4, 3.4, .42, .24, course=.44)
    # Panelled stage with a slim pier on every corner.
    m.prism(octagon(x, y, 1.22), 16.24, 19.55, STONE, cap=False)
    for i in range(8):
        a = pi/8+tau*i/8
        c, s = cos(a), sin(a)
        if m.detail:
            m.box(x+1.34*c, y+1.34*s, 16.24, .34, .28, 3.35, PALE, a, bottom=False)
            m.column(x+1.4*c, y+1.4*s, 19.59, .16, .85, PALE, 4, .02, phase=a)
        elif i % 2 == 0:
            m.column(x+1.36*c, y+1.36*s, 16.24, .2, 3.35, PALE, 4, cap=False, phase=a+pi/4)
            m.column(x+1.4*c, y+1.4*s, 19.59, .17, .85, PALE, 4, .02, cap=False, phase=a)
    m.prism(octagon(x, y, 1.42), 19.38, 19.6, PALE, bottom=m.detail)
    if m.detail:
        for w in m.walls(octagon(x, y, 1.22)):
            h = w.length/2
            poly(w, outline(h, 16.75, .19, 18.3, .3, 2), "a79b86", .02)
            w.box(h, 17.3, .3, .1, .14, PALE, .05)
            w.box(h, 18.8, .5, .1, .12, PALE, .05)
            w.box(h, 19.36, .22, .3, .24, STONE, .26)
    # Lantern. Dark openings alternate with stone posts.
    m.prism(octagon(x, y, .84), 19.6, 21.5, "4c4d4c", cap=False)
    for i in range(8):
        a = pi/8+tau*i/8
        if m.detail:
            m.box(x+.95*cos(a), y+.95*sin(a), 19.6, .26, .32, 1.9, PALE, a, top=False, bottom=False)
        else:
            w = m.wall((x+.98*cos(a)+.2*sin(a), y+.98*sin(a)-.2*cos(a)),
                       (x+.98*cos(a)-.2*sin(a), y+.98*sin(a)+.2*cos(a)))
            w.panel(.2, 19.6, .4, 1.9, PALE, 0)
    if m.detail:
        for w in m.walls(octagon(x, y, .93)):
            for a, b, c in (((.0, 21.5), (.0, 20.85), (w.length/2, 21.5)),
                            ((w.length/2, 21.5), (w.length, 20.85), (w.length, 21.5))):
                poly(w, [a, b, c], STONE, 0)
            w.panel(w.length/2, 19.6, w.length, .45, STONE, 0)
        for i in range(8):
            a = pi/8+tau*i/8
            m.column(x+1.05*cos(a), y+1.05*sin(a), 21.6, .1, .5, PALE, 4, .02)
    m.prism(octagon(x, y, 1.07), 21.45, 21.64, STONE, cap=False, bottom=m.detail)
    cap = [(1.04, 21.64), (.97, 21.95), (.74, 22.3), (.43, 22.66), (.2, 23.05), (.11, 23.4)]
    m.lathe(x, y, cap if m.detail else [cap[0], cap[2], cap[3], cap[5]], PALE, 8)
    m.column(x, y, 23.38, .12, .2, PALE, 6 if m.detail else 4, .24, cap=False)
    m.column(x, y, 23.58, .24, .42, PALE, 6 if m.detail else 4, .04)
    if m.detail:
        for i in range(8):
            a = pi/8+tau*i/8
            for r, z in cap[1:5]:
                m.column(x+(r+.03)*cos(a), y+(r+.03)*sin(a), z, .11, .16, STONE, 3, .03, cap=False, phase=a)


def buttress(m, w, s):
    """Four stages, each set back below a sloping limestone weathering."""
    stages = [(-1, 1.35, 1.12), (1.35, 3.5, .98), (3.5, 8.75, .78), (8.75, 12.85, .42)]
    if not m.detail:
        stages[:2] = [(-1, 3.5, 1.0)]
    for i, (z, top, out) in enumerate(stages):
        block(w, s, z, .96, top-z, GRANITE, out, top=STONE)
        if m.detail and top > 0:
            f = m.wall(w.xy(s-.48, out), w.xy(s+.48, out))
            quoins(f, max(z, 0), top-.02, .34, .2, course=.48)
            for sign in (-1, 1) if out > .5 else ():
                a, b = w.xy(s+sign*.48, out), w.xy(s+sign*.48, 0)
                g = m.wall(a, b) if sign > 0 else m.wall(b, a)
                quoins(g, max(z, 0), top-.02, min(.3, out*.6), min(.17, out*.4),
                       right=sign < 0, left=sign > 0, course=.48)
        if i < len(stages)-1:
            nxt = stages[i+1][2]
            rise = .62 if top > 8 else .22
            p = [w.pt(s-.52, top, out+.05), w.pt(s+.52, top, out+.05),
                 w.pt(s+.52, top+rise, nxt), w.pt(s-.52, top+rise, nxt)]
            m.quad(*p, PALE)
            if m.detail:
                m.tri(p[1], w.pt(s+.52, top, nxt), p[2], STONE)
                m.tri(w.pt(s-.52, top, nxt), p[0], p[3], STONE)
                w.box(s, top-.12, 1.04, out+.05, .12, STONE, (out+.05)/2)
    x, y = w.xy(s, -.05)
    m.box(x, y, SILL, .84, .84, .95, GRANITE, top=STONE, bottom=False)
    spire(m, x, y, 13.8, .31, 15.15, 16.95)


def merlon(m, w, s, z, width, h, depth, out):
    block(w, s, z, width, h, GRANITE, out+depth/2, out-depth/2, PALE, True)
    if m.detail:
        w.box(s, z+h-.1, width+.12, depth+.14, .1, PALE, out)


def side(m, sign):
    a, b = (-L, -B), (L, -B)
    if sign > 0:
        a, b = (L, B), (-L, B)
    w = m.wall(a, b)
    at = lambda u: L-sign*u
    # A real wall thickness leaves the gutter behind the battlements open.
    w.box(L, -1, 2*L, .6, SILL+1, GRANITE, -.3, STONE)
    string(w, 1.4, 2*L-1.4, 1.35, .15, .17)
    string(w, 1.4, 2*L-1.4, 3.42, .16, .15)
    string(w, 1.4, 2*L-1.4, 12.0, .17, .16)
    for u in PIERS:
        buttress(m, w, at(u))
    ends = [-17.6, *PIERS, 17.6]
    for i, (p, q) in enumerate(zip(ends, ends[1:])):
        lo, hi = p+(.48 if i else 0), q-(.48 if i < 7 else 0)
        # The end bays run into the turrets, so they are a little narrower.
        c, span = at((lo+hi)/2), hi-lo
        merlon(m, w, c, SILL, span*.33, TOP-SILL, .6, -.3)
        if m.detail:
            for e in (-1, 1):
                merlon(m, w, c+e*span*.415, SILL, span*.17, TOP-SILL, .6, -.3)
        elif i < 7:
            # From afar one piece passes behind the pinnacle.
            merlon(m, w, at(q), SILL, 2.18, TOP-SILL, .6, -.3)
        lamps = {1: [(1, 1), (2, 1)], 4: [(0, 0), (1, 0), (2, 1)], 6: [(2, 0), (2, 1)]}
        if sign > 0:
            lamps = {0: [(1, 1), (2, 1)], 3: [(1, 0), (1, 1), (2, 1)], 5: [(3, 1), (2, 1)]}
        # Window heights above the measured string course are estimates.
        z = 4.55 if sign > 0 and p > 4 else 3.95
        half = min(1.3, span/2-.36)
        gothic(w, c, z, half, 8.65, 1.85, 4, (6.35,), .24, lamps.get(i, ()), (2,))
        if m.detail:
            for e in (-.62, .62):
                w.box(c+e, 11.78, .24, .26, .27, STONE, .13)


def gable(m, sign):
    """End wall with a raking battlement. The two ends differ, as built."""
    w = m.wall((L*sign, -B*sign), (L*sign, B*sign))
    top = lambda v: 16.9-.42*abs(v)
    v = 6.0
    ring = [(B-v, -1), (B+v, -1), (B+v, top(v)), (B, top(0)), (B-v, top(v))]
    poly(w, ring, GRANITE, 0)
    poly(w, [(s, z) for s, z in ring[::-1]], GRANITE, -.62)
    for (s, z), (t, y) in ((ring[2], ring[3]), (ring[3], ring[4])):
        m.quad(w.pt(s, z, 0), w.pt(t, y, 0), w.pt(t, y, -.62), w.pt(s, z, -.62), PALE)
    # Merlon tops follow the rake, .7 m above the crenels.
    spots = [(e*c, d) for c, d in ((1.3, .84), (2.68, .84), (4.06, .84), (5.42, .82)) for e in (-1, 1)]
    for c, d in spots+([(0, 1.0)] if sign > 0 else []):
        lo, hi = c-d/2, c+d/2
        cut = [lo, 0, hi] if lo < 0 < hi else [lo, hi]
        for p, q in zip(cut, cut[1:]):
            A = [(B+p, top(p)), (B+q, top(q)), (B+q, top(q)+.7), (B+p, top(p)+.7)]
            poly(w, A, GRANITE, .03)
            poly(w, A[::-1], GRANITE, -.65)
            m.quad(w.pt(*A[3], .08), w.pt(*A[2], .08), w.pt(*A[2], -.7), w.pt(*A[3], -.7), PALE)
            if m.detail:
                bar(w, A[3], A[2], .14, PALE, .08)
        for s, flip in ((lo, False), (hi, True)):
            f, g = (.03, -.65) if flip else (-.65, .03)
            m.quad(w.pt(B+s, top(s), f), w.pt(B+s, top(s), g), w.pt(B+s, top(s)+.7, g), w.pt(B+s, top(s)+.7, f), STONE)
    # Raking string course with carved stops reduced to plain blocks.
    rake = lambda v: 15.15-.42*abs(v)
    for e in (-1, 1):
        p, q = (B+e*5.9, rake(5.9)), (B, rake(0))
        bar(w, *((q, p) if e < 0 else (p, q)), .22, PALE, .2, 0)
        m.quad(*[w.pt(s, z+.12, o) for (s, z), o in
                 (((p, .2), (q, .2), (q, 0), (p, 0)) if e < 0 else ((q, .2), (p, .2), (p, 0), (q, 0)))], PALE)
        if m.detail:
            for c in (1.55, 2.95, 4.35, 5.6):
                w.box(B+e*c, rake(c)-.33, .26, .3, .28, STONE, .15)
    string(w, 2.0, 2*B-2.0, 1.35, .15, .17)
    string(w, 2.0, 2*B-2.0, 3.42, .16, .3 if sign > 0 else .17)
    if sign < 0:
        gothic(w, B, 5.35, 2.95, 9.6, 2.95, 7, (6.85, 8.25), .5,
               [(2, 0), (3, 0), (4, 0), (3, 1), (5, 1)], (2, 5))
        # Blank corbel block and the central pinnacle, which only the west end has.
        w.box(B, 14.85, .62, .4, .6, STONE, .2)
        w.box(B, 15.4, .5, .72, 2.0, STONE, -.22)
        x, y = w.xy(B, -.22)
        spire(m, x, y, 17.4, .27, 17.75, 19.0)
        portal(m, w)
    else:
        gothic(w, B, 4.3, 2.95, 9.6, 2.95, 7, (6.1, 7.85), .5,
               [(1, 0), (3, 1), (4, 1), (3, 2)], (2, 5))


def door(m, w, s, z, half, spring, rise, rim):
    n = 5 if m.detail else 2
    hole = outline(s, z, half, spring, rise, n)
    poly(w, hole, OAK, .04)
    surround(w, hole, outline(s, z, half+rim, spring, rise+rim, n), PALE, .2, .04)
    if m.detail:
        k = round(half*2/.3)
        for i in range(1, k):
            x = -half+2*half*i/k
            bar(w, (s+x, z), (s+x, spring+rise*.45*(1-abs(x)/half)), .035, "6d431f", .06)
        bar(w, (s, z), (s, spring+rise*.95), .06, "57361b", .07)


def lantern(m, w, s, z, power=5):
    x, y = w.xy(s, .3)
    if m.detail:
        m.box(x, y, z, .2, .2, .38, IRON, w.angle)
    m.box(x, y, z+.06, .22, .22, .22, warm("ffc886"), w.angle, top=False, bottom=False)
    if m.detail:
        m.column(x, y, z+.38, .19, .16, IRON, 4, .02, phase=pi/4)
        w.box(s, z-.05, .06, .34, .05, IRON, .17)
    m.light(x, y, z+.2, power, "ffbf84")


def portal(m, w):
    """West porch. Its roof doubles as a terrace below the great window."""
    x, out = B, 2.85
    w.box(x, -1, 5.5, out, 5.2, STONE, out/2, "b9ad99")
    f = m.wall(w.xy(x-2.75, out), w.xy(x+2.75, out))
    door(m, f, 2.75, .1, 1.45, 2.15, .72, .34)
    f.box(2.75, 3.62, 5.5, .2, .16, PALE, .08)
    # Open parapet around three edges.
    for g in (f, m.wall(w.xy(x-2.75, 0), w.xy(x-2.75, out)), m.wall(w.xy(x+2.75, out), w.xy(x+2.75, 0))):
        g.box(g.length/2, 4.2, g.length, .22, .22, STONE, -.11)
        g.box(g.length/2, 4.86, g.length, .26, .2, PALE, -.11)
        n = max(3, round(g.length/(.42 if m.detail else .85)))
        for i in range(n):
            if m.detail:
                g.box(g.length*(i+.5)/n, 4.42, .15, .16, .44, STONE, -.11)
            else:
                g.panel(g.length*(i+.5)/n, 4.42, .4, .44, STONE, -.05)
    for e in (-1, 1):
        c = 2.75+e*2.5
        a, b = f.xy(c, .05)
        m.prism(octagon(a, b, .5), -1, 5.1, STONE, cap=False)
        m.prism(octagon(a, b, .58), 5.02, 5.3, PALE, bottom=m.detail)
        if m.detail:
            m.prism(octagon(a, b, .58), 1.35, 1.5, PALE, bottom=True)
            m.prism(octagon(a, b, .57), 3.42, 3.58, PALE, bottom=True)
            for g in m.walls(octagon(a, b, .5)):
                poly(g, outline(g.length/2, 1.95, .1, 2.95, .2, 2), "a79b86", .015)
        lantern(m, f, 2.75+e*1.98, 2.3)
    if m.detail:
        for e in (-1, 1):
            f.panel(2.75+e*.85, 3.06, .9, .4, "b4a78f", .03)
        f.box(2.75, -.1, 3.5, .8, .2, STONE, .4)


def annex(m):
    """Low battlemented entry block on the north side and its raised landing."""
    x0, x1, y1 = 4.0, 18.55, 13.15
    m.box((x0+x1)/2, (B+y1)/2, -1, x1-x0-.7, y1-B-.35, 4.6, GRANITE, top="85837b", bottom=False)
    faces = [m.wall((x1, y1), (x0, y1)), m.wall((x0, y1), (x0, B)), m.wall((x1, B), (x1, y1))]
    for k, w in enumerate(faces):
        n = w.length
        w.box(n/2, -1, n, .35, 4.88, GRANITE, -.175, PALE)
        w.box(n/2, .42, n+.1, .1, .14, STONE, .05)
        w.box(n/2, 3.32, n+.12, .16, .15, STONE, .06)
        count = (9 if m.detail else 7) if k == 0 else 3
        gap = n/count
        for i in range(count+1):
            c = min(max(gap*i, gap*.17), n-gap*.17)
            merlon(m, w, c, 3.88, gap*(.34 if i in (0, count) else .58), .55, .35, -.175)
        if m.detail:
            quoins(w, .56, 3.3, .55, .32, left=k != 2, right=k != 1, course=.4)
    north, west, _ = faces
    # Doorway near the east corner, then two pairs of leaded lights.
    door(m, north, 2.7, .05, .55, 1.75, .5, .28)
    for j, s in enumerate((7.35, 12.0)):
        north.box(s, 1.3, 1.75, .12, 1.65, STONE, .06)
        for e in (-1, 1):
            north.panel(s+e*.36, 1.47, .56, 1.3, GLOW if j == 0 and e > 0 else LEAD, .14)
    c = west.length-2.6
    west.box(c, .6, 2.75, .16, 2.5, STONE, .08)
    west.panel(c, .6, 2.05, 2.05, OAK, .18)
    if m.detail:
        for i in range(1, 8):
            west.panel(c-1.025+2.05*i/8, .7, .06 if i == 4 else .035, 1.85, "6d431f", .2)
    lantern(m, north, 4.1, 2.0)
    for e in (-1, 1):
        lantern(m, west, c+e*1.62, 2.25)
    # Landing, steps and the ramp down to the west path.
    floor = pavers("c3ad93")
    m.box(1.65, 11.35, -1, 4.7, 6.5, 1.6, floor, bottom=False)
    for i in range(3):
        m.box(-.7-.35*(i+.5), 10.1, -1, .35, 2.6, 1.45-.15*i, STONE, top=floor, bottom=False)
    p = [(-5.2, 11.8), (-.7, 11.8), (-.7, 13.1), (-5.2, 13.1)]
    h = [.12, .6, .6, .12]
    m.quad(*[(*q, z) for q, z in zip(p, h)], floor)

    def parapet(a, b, za, zb):
        """Granite knee wall under a sloping limestone coping."""
        w = m.wall(a, b)
        n = w.length
        for o, flip in ((.17, False), (-.17, True)):
            r = [(0, -1), (n, -1), (n, zb-.14), (0, za-.14)]
            poly(w, r[::-1] if flip else r, GRANITE, o)
            if not m.detail:
                continue
            r = [(-.03, za-.14), (n+.03, zb-.14), (n+.03, zb), (-.03, za)]
            poly(w, r[::-1] if flip else r, PALE, o*1.35)
        m.quad(w.pt(-.03, za, .23), w.pt(n+.03, zb, .23), w.pt(n+.03, zb, -.23), w.pt(-.03, za, -.23), PALE)
        for s, z, turn in ((0, za, False), (n, zb, True)):
            c = [w.pt(s, -1, .2), w.pt(s, -1, -.2), w.pt(s, z, -.2), w.pt(s, z, .2)]
            m.quad(*(c if turn else c[::-1]), STONE)
    parapet((4.0, 14.6), (-.7, 14.6), 1.5, 1.5)
    parapet((-.7, 14.6), (-.7, 13.27), 1.5, 1.5)
    parapet((-.7, 13.27), (-5.2, 13.27), 1.5, 1.0)
    parapet((-.7, 11.6), (-5.2, 11.6), 1.0, .8)
    parapet((4.0, 13.15), (4.0, 14.6), 1.5, 1.5)


def build(m):
    # Pale slate roof between the end parapets, with open gutters at both eaves.
    ridge, eave, y, x = 15.8, 12.76, 6.9, L-.6
    m.quad((-x, -y, eave), (x, -y, eave), (x, 0, ridge), (-x, 0, ridge), SLATE)
    m.quad((x, y, eave), (-x, y, eave), (-x, 0, ridge), (x, 0, ridge), SLATE)
    if m.detail:
        m.box(0, 0, ridge-.06, 2*x, .2, .1, metal("728a80"), bottom=False)
    for s in (-1, 1):
        m.cap(rectangle(0, s*7.2, 2*x, .62), 12.7, "6d6c67")
        side(m, s)
        gable(m, s)
    for x, y in TURRETS:
        turret(m, x, y)
    annex(m)
