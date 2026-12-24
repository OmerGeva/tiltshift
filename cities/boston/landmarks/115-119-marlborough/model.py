"""Three attached Back Bay row houses, west to east: 119, 117 and 115 Marlborough.

+Y points at the rear alley. The street front faces -Y. Roof levels keep the
city survey's datum so that they meet the generated houses on either side.
"""
from math import hypot
from art import (glass, warm, brick, ashlar, shingle, metal, masonry, leaf,
                 edges)

PLACE = dict(name="115–119 Marlborough Street", at=[-71.0775278, 42.3534116], angle=19.9,
             group="building", view=[0, -6, 9.5, 19.85, 58, -8], detail=70,
             replace=[[.2, 0, 21, 16]])

FRONT, REAR = -8.45, 8.75
# House limits. The outer two follow the survey, the inner two the party walls.
W, A, B, E = -11.02, -3.62, 4.0, 11.36

INK = glass("35404a")
LIT = warm("4a545b")
BLACK = "2b2f33"
ROOF = "5b5f62"
BRICK = brick("a87764")
COPING = "c9c2b4"
COPPER = metal("7fb29c")
STEP = "8a6257"
IRON = "2a2d30"
HEDGE = leaf("4f7440")


def shift(path, d):
    """Offset an open street front outwards, with mitred corners."""
    out = []
    n = []
    for (x, y), (u, v) in zip(path, path[1:]):
        k = hypot(u-x, v-y)
        n.append(((v-y)/k, -(u-x)/k))
    for i, (x, y) in enumerate(path):
        a, b = n[max(0, i-1)], n[min(len(n)-1, i)]
        if i in (0, len(path)-1):          # stay on the party line
            out.append((x, y+d*a[1]/abs(a[1])/max(.6, abs(a[1]))))
            continue
        k = d/(1+a[0]*b[0]+a[1]*b[1])
        out.append((x+k*(a[0]+b[0]), y+k*(a[1]+b[1])))
    return out


def band(m, path, z, h, out, paint, top=None):
    """A moulding with a face, top, soffit and two ends."""
    far = shift(path, out)
    for a, b, c, d in zip(path, path[1:], far[1:], far):
        m.quad((*d, z), (*c, z), (*c, z+h), (*d, z+h), paint)
        m.quad((*d, z+h), (*c, z+h), (*b, z+h), (*a, z+h), top or paint)
        m.quad((*a, z), (*b, z), (*c, z), (*d, z), paint)
    for p, q in ((path[0], far[0]), (far[-1], path[-1])):
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)


def slope(m, path, z, top, inset, rows):
    """Mansard in horizontal courses. Rows hold (upper fraction, paint)."""
    old = path
    low = z
    for f, paint in (rows if m.detail else [(1, rows[0][1])]):
        new = shift(path, -inset*f)
        high = z+(top-z)*f
        for a, b, c, d in zip(old, old[1:], new[1:], new):
            m.quad((*a, low), (*b, low), (*c, high), (*d, high), paint)
        old, low = new, high
    return old


def opening(w, s, z, width, h, on, trim, sill=True):
    """One sash. The same rooms are lit at both levels of detail."""
    fill = LIT if on else INK
    if not w.model.detail:
        w.panel(s, z, width, h, fill, .05)
        return
    w.panel(s, z-.02, width+.3, h+.2, trim, .035)
    w.panel(s, z, width+.08, h+.05, BLACK, .06)
    for lower in (0, 1):
        w.panel(s, z+.05+lower*h*.5, width-.08, h*.5-.09, fill, .08)
    if sill:
        w.box(s, z-.14, width+.42, .3, .14, trim)


def dormer(w, s, z, width, h, on, paint, hood="flat", back=1.0, out=.04):
    depth = back+out
    w.box(s, z, width+.42, depth, h+.22, paint, (out-back)/2)
    w.panel(s, z+.14, width, h-.08, LIT if on else INK, out+.03)
    if hood == "gable":
        p = [w.pt(s-width*.5-.4, z+h+.2, out+.2), w.pt(s+width*.5+.4, z+h+.2, out+.2),
             w.pt(s, z+h+1.02, out+.2)]
        q = [w.pt(s-width*.5-.4, z+h+.2, -back), w.pt(s+width*.5+.4, z+h+.2, -back),
             w.pt(s, z+h+1.02, -back)]
        w.model.tri(*p, paint)
        w.model.quad(p[1], q[1], q[2], p[2], shingle("5d6268"))
        w.model.quad(p[2], q[2], q[0], p[0], shingle("5d6268"))
    else:
        w.box(s, z+h+.2, width+.8, depth+.2, .18, paint, (out-back)/2+.1)
        if hood == "arch" and w.model.detail:
            w.arch(s, z+h+.3, width*.8, .42, paint, out+.21, 6)
    if w.model.detail:
        w.panel(s, z+.1+h*.48, width, .07, BLACK, out+.05)


def party(m, x, parts):
    """Brick fire walls above the roofs. Each part is y0, y1, bottom, top."""
    for y0, y1, z, top in parts:
        m.box(x, (y0+y1)/2, z, .34, y1-y0, top-z, BRICK, top=COPING, bottom=False)


def chimney(m, x, y, z, w, d, top, pots=2):
    m.box(x, y, z, w, d, top-z, BRICK, bottom=False)
    if m.detail:
        m.box(x, y, top-.22, w+.16, d+.16, .2, "94604f")
        for i in range(pots):
            m.column(x, y+(i-(pots-1)/2)*.5, top, .14, .5, "b8694a", 7)


def railing(m, path, z, h=.95, gap=.45):
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        for k in (h, .12):
            m.wire((*a, z+k), (*b, z+k), .022, IRON)
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/gap))
        for i in range(n+1):
            x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
            m.wire((x, y, z), (x, y, z+h), .012, IRON)


def stoop(m, x, width, top, y, run, paint):
    n = 11 if m.detail else 4
    for i in range(n):
        d = run*(n-i)/n
        m.box(x, y-d/2, top*i/n, width, d, top/n, paint, bottom=False)
    for side in (-1, 1):
        u = x+side*(width/2+.14)
        t = .14
        lo, hi = y-run-.1, y
        for v in (u-t, u+t):
            q = [(v, lo, 0), (v, hi, 0), (v, hi, top+.38), (v, lo, .5)]
            m.quad(*(q if v > u else q[::-1]), paint)
        m.quad((u-t, lo, 0), (u+t, lo, 0), (u+t, lo, .5), (u-t, lo, .5), paint)
        m.quad((u-t, lo, .5), (u+t, lo, .5), (u+t, hi, top+.38), (u-t, hi, top+.38), paint)
        if m.detail:
            m.beam((u, lo+.2, 1.35), (u, hi, top+1.25), .03, IRON, 4)
            for k in (.2, run*.5):
                z = .5+(top-.12)*k/run
                m.beam((u, lo+k, z), (u, lo+k, z+.95), .025, IRON, 4)


def garden(m, x0, x1):
    """Low coping, hedge and planting bed. Seasonal planting is illustrative."""
    y0, y1 = -14.2, FRONT-.1
    cx, w = (x0+x1)/2, x1-x0
    m.box(cx, (y0+y1)/2, 0, w, y1-y0, .13, "6d7a4e", bottom=False)
    m.box(cx, y0, 0, w+.3, .3, .34, "8b7a72", bottom=False)
    for x in (x0, x1):
        m.box(x, (y0-1.9+y1)/2+1.1, 0, .28, y1-y0-1.9, .34, "8b7a72", bottom=False)
    m.box(cx, y0+.7, .13, w-.8, .75, .78, HEDGE, bottom=False)
    if m.detail:
        for x, y, r in ((x0+.75, y0+2.3, .52), (x1-.75, y0+2.2, .47), (cx, y0+2.2, .4)):
            m.ellipsoid(x, y, .5, r, r, r*1.05, HEDGE, 8, 4)
        railing(m, [(x0, y1-2.1), (x0, y0), (x1, y0), (x1, y1-2.1)], .34, .72, .5)


def shell(m, path, x0, x1, z, top, stone, cap):
    """Street front, brick rear, closed party lines."""
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), stone)
    m.quad((x1, path[-1][1], z), (x1, REAR, z), (x1, REAR, top), (x1, path[-1][1], top), BRICK)
    m.quad((x1, REAR, z), (x0, REAR, z), (x0, REAR, top), (x1, REAR, top), BRICK)
    m.quad((x0, REAR, z), (x0, path[0][1], z), (x0, path[0][1], top), (x0, REAR, top), BRICK)
    if cap:
        m.cap(path+[(x1, REAR), (x0, REAR)], top, cap)


def back_bay(m, x0, x1, y, top, floors, seed):
    ring = [(x1, REAR), (x1-.75, y), (x0+.75, y), (x0, REAR)]
    m.prism(ring, 0, top, BRICK, cap=ROOF)
    if m.detail:
        band(m, ring, top-.3, .3, .14, "6b4a3f")
    for i in range(3):
        w = m.wall(ring[i], ring[i+1])
        for j, (z, h) in enumerate(floors):
            opening(w, w.length/2, z, 1.0 if i == 1 else .62, h, (i*2+j*3+seed) % 7 == 0, "8f8a80")


def rear_row(m, xs, floors, seed):
    w = m.wall((E, REAR), (W, REAR))
    for i, x in enumerate(xs):
        for j, (z, h) in enumerate(floors):
            opening(w, E-x, z, 1.0, h, (i*3+j*2+seed) % 6 == 0, "8f8a80")


def front(m, path, floors, trim, lit, skip=()):
    """Three windows around the bay and one on the flat side."""
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        s = w.length/2
        for j, (z, h) in enumerate(floors):
            if (i, j) in skip:
                continue
            if w.length > .8:
                opening(w, s, z, 1.12 if i in (1, 3) else .74, h, (i, j) in lit, trim)


def no119(m):
    stone, trim = ashlar("bb9384"), "c49d8d"
    p = [(W, FRONT), (-9.95, -10.05), (-7.75, -10.05), (-6.75, FRONT), (A, FRONT)]
    shell(m, p, W, A, 0, 15.45, stone, None)
    front(m, p, [(.75, 1.25), (3.5, 3.0), (8.0, 2.6), (11.75, 2.35)], trim,
          {(1, 1), (2, 1), (3, 2), (0, 3)}, skip={(3, 0)})
    for z, h, d in ((2.65, .24, .13), (7.2, .26, .16), (11.05, .16, .1)):
        band(m, p, z, h, d, trim)
    band(m, p, 14.5, .55, .16, BLACK)
    band(m, p, 15.05, .4, .46, BLACK)
    w = m.wall(p[3], p[4])
    s = w.length/2
    # Its front door was lowered to the pavement in 1924.
    w.panel(s, 0, 2.45, 2.5, BLACK, .05)
    w.panel(s, .06, 1.02, 2.22, "a5683d", .1)
    for d in (-.86, .86):
        w.panel(s+d, .25, .42, 2.0, INK, .1)
    if m.detail:
        w.panel(s, .95, .72, 1.15, LIT, .13)
        m.light(*w.xy(s, .7), 2.2, 3.2, "ffc68a")
        for q in (m.wall(p[0], p[1]), m.wall(p[1], p[2]), m.wall(p[2], p[3]), w):
            for z in (6.62, 10.72, 14.18):
                if z == 6.62 and q is w:
                    continue
                q.box(q.length/2, z, 1.5 if q.length > 2 else .98, .2, .28, trim)
            n = 4 if q.length > 2 else 2
            for k in range(n):
                q.box((k+.5)*q.length/n, 14.6, .16, .44, .45, BLACK, .12)
        # Two small iron escapes on the flat bay.
        for z in (7.72, 11.45):
            w.box(s+.15, z, 2.5, .8, .09, IRON, .42)
            a, b, c, d = (w.xy(s-1.1, .06), w.xy(s-1.1, .8), w.xy(s+1.4, .8), w.xy(s+1.4, .06))
            railing(m, [a, b, c, d], z+.09, .9, .32)
    slate = shingle("a9aba2")
    top = slope(m, p, 15.45, 18.15, .72, [(1, slate)])
    back = [(A, REAR), (W, REAR)]
    lid = [(A, 8.35), (W, 8.35)]
    m.quad((*back[0], 15.45), (*back[1], 15.45), (*lid[1], 18.15), (*lid[0], 18.15), slate)
    m.cap(top+lid, 18.15, ROOF)
    band(m, top, 18.02, .16, .12, BLACK, ROOF)
    # The faceted cap over the bay.
    ring = [top[0], top[1], top[2], top[3], (-7.1, -6.9), (-8.8, -6.4), (-10.5, -6.9)]
    for a, b in edges(ring):
        m.tri((*a, 18.18), (*b, 18.18), (-8.8, -8.0, 18.95), "a3a8a6")
    for i, lit in enumerate((0, 1, 0, 0)):
        q = m.wall(p[i], p[i+1])
        dormer(q, q.length/2, 15.55, .92 if i in (1, 3) else .62, 1.75, lit, "39434b", "arch", .85)
    m.box(-4.9, 1.2, 18.15, 1.25, 1.75, .3, COPING, bottom=False, top=glass("8fa6ad"))
    if m.detail:
        m.column(-7.9, 2.8, 18.15, .1, .55, "8d9496", 6)
        m.column(-9.4, 4.6, 18.15, .13, .4, "8d9496", 6)
    back_bay(m, -10.55, -6.35, 10.25, 15.4, [(.8, 1.5), (3.6, 2.6), (7.8, 2.4), (11.6, 2.2)], 3)
    party(m, W+.18, [(FRONT+.45, 8.6, 15.4, 19.35)])
    chimney(m, W+.42, 7.0, 18.0, .75, 1.7, 20.85)
    chimney(m, W+.42, -5.2, 18.0, .7, 1.2, 20.2)


def no117(m):
    stone, trim = ashlar("86604f"), "957062"
    p = [(A, FRONT), (-1.95, -10.2), (.25, -10.2), (1.4, FRONT), (B, FRONT)]
    shell(m, p, A, B, 0, 15.65, stone, "8d8a84")
    front(m, p, [(.75, 1.25), (3.45, 2.9), (8.05, 2.55), (12.15, 2.2)], trim,
          {(1, 1), (3, 2), (2, 3)}, skip={(3, 0), (3, 1)})
    for z, h, d in ((2.55, .22, .12), (7.25, .3, .16), (7.75, .12, .1), (10.75, .3, .09), (11.55, .18, .13)):
        if not m.detail and h < .2:
            continue
        band(m, p, z, h, d, trim)
    band(m, p, 14.85, .45, .24, trim)
    band(m, p, 15.3, .45, .44, COPPER)
    w = m.wall(p[3], p[4])
    s = w.length/2
    # Arched brownstone porch above a full flight of steps.
    w.box(s, 2.5, 2.4, .5, 4.5, trim, .2)
    w.arch(s, 2.55, 1.62, 3.85, BLACK, .47, 10)
    w.panel(s, 2.6, 1.3, 2.75, "1f2528", .49)
    w.box(s, 7.0, 2.55, .75, .26, trim, .3)
    if m.detail:
        for d in (-.33, .33):
            w.panel(s+d, 3.35, .44, 1.75, INK, .52)
        w.arch(s, 5.45, 1.3, .82, LIT, .51, 8)
        for d in (-.98, .98):
            m.column(*w.xy(s+d, .56), 2.6, .13, 2.75, trim, 8)
            w.box(s+d, 5.3, .42, .42, .24, "a07c6d", .5)
        m.light(*w.xy(s, 1.0), 4.7, 3.6, "ffc68a")
        for i in range(3):
            q = m.wall(p[i], p[i+1])
            q.box(q.length/2, 6.45, 1.55 if i == 1 else 1.0, .22, .3, trim)
            q.box(q.length/2, 11.08, 1.3 if i == 1 else .8, .2, .2, trim)
            q.panel(q.length/2, 14.42, 1.35 if i == 1 else .85, .16, "7a5647", .05)
        m.beam((A+.16, FRONT-.2, 0), (A+.16, FRONT-.2, 15.2), .075, COPPER, 6)
    stoop(m, 2.72, 1.85, 2.5, FRONT-.25, 3.0, STEP)
    # Copper-clad setback, front terrace and upper wooden roof deck.
    y0, y1 = -4.7, 8.35
    m.quad((A, y0, 15.65), (B, y0, 15.65), (B, y0, 18.95), (A, y0, 18.95), metal("7d5342"))
    m.quad((B, REAR, 15.4), (A, REAR, 15.4), (A, y1, 18.75), (B, y1, 18.75), shingle("6f7376"))
    m.quad((A, y0, 18.95), (B, y0, 18.95), (B, y1, 18.75), (A, y1, 18.75), ROOF)
    m.box(.2, y0, 18.7, 7.2, .5, .28, COPPER)
    f = m.wall((A, y0), (B, y0))
    for x, lit in ((1.6, 1), (3.5, 0), (5.9, 0)):
        f.panel(x, 15.75, 1.25, 2.1, LIT if lit else INK, .05)
    m.box(.2, -2.7, 18.8, 7.1, 3.7, .36, "a67a66", bottom=False)
    m.box(.1, -2.75, 19.16, 2.2, 1.9, .4, "ddd3bd", bottom=False)
    for x, y, a, b, h, c in ((-2.3, 1.5, .9, .9, 1.15, "b9bdbb"), (-2.35, 3.05, .85, .85, .6, "a3a9a8"),
                             (-2.35, 4.3, .85, .85, .75, "a3a9a8"), (2.7, 3.45, 1.35, 1.0, .65, "d5d6d0"),
                             (2.95, -.05, 1.2, 1.6, .75, "c4c8c5")):
        m.box(x, y, 18.75, a, b, h, c, bottom=False)
        if m.detail and h > .7:
            m.column(x, y, 18.75+h, .32, .06, "4d5355", 10)
    if m.detail:
        q = shift(p, -.12)
        railing(m, [(q[0][0]+.2, q[0][1]), *q[1:4], (q[4][0]-.2, q[4][1])], 15.75, .95, .4)
        railing(m, [(A+.35, -4.45), (B-.35, -4.45)], 19.16, .95, .4)
        m.column(.3, .4, 18.8, .12, .45, "e4e5e0", 6)
        # Terrace table and planters stand in for changing furniture.
        m.box(-1.0, -7.4, 15.65, 1.3, .9, .72, "b8aa93", bottom=False)
        for x in (-3.0, .75):
            m.box(x, -6.6, 15.65, .55, 1.2, .5, "6f6a63", bottom=False)
            m.ellipsoid(x, -6.6, 16.35, .32, .6, .35, HEDGE, 7, 4)
    back_bay(m, -2.55, .85, 10.35, 15.35, [(.8, 1.5), (3.6, 2.6), (7.8, 2.4), (11.6, 2.2)], 1)
    party(m, A, [(-8.0, -4.7, 15.4, 18.3), (-4.7, 1.0, 18.0, 20.0), (1.0, 8.6, 18.0, 19.5)])
    chimney(m, A+.1, -5.1, 15.6, .75, 1.3, 21.4)
    chimney(m, A+.1, 5.9, 18.5, .7, 1.5, 20.35)


def no115(m):
    stone, trim = ashlar("bc8f7f"), "c79c8b"
    p = [(B, FRONT), (5.85, -10.1), (8.2, -10.1), (9.35, FRONT), (E, FRONT)]
    shell(m, p, B, E, 0, 12.1, stone, None)
    front(m, p, [(.75, 1.25), (3.6, 2.75), (7.75, 2.6)], trim,
          {(0, 1), (1, 1), (1, 2)}, skip={(3, 0), (3, 1)})
    for z, h, d in ((2.5, .3, .22), (3.2, .16, .13), (6.95, .24, .15)):
        band(m, p, z, h, d, trim)
    band(m, p, 11.05, .55, .16, BLACK)
    band(m, p, 11.6, .5, .48, BLACK, "7d4b38")
    w = m.wall(p[3], p[4])
    s = w.length/2-.02
    w.box(s, 2.5, 1.92, .4, 4.45, trim, .12)
    w.panel(s, 2.55, 1.28, 3.75, "1d2124", .35)
    w.box(s, 6.9, 1.98, .7, .28, trim, .28)
    if m.detail:
        w.panel(s, 5.55, 1.1, .6, LIT, .38)
        w.panel(s, 2.62, 1.02, 2.7, "343a3c", .38)
        for d in (-.8, .8):
            for k in (-.09, .09):
                w.panel(s+d+k, 3.1, .06, 2.7, "a97f70", .34)
            w.box(s+d, 6.05, .38, .3, .24, trim, .32)
        m.light(*w.xy(s, .9), 4.7, 3.6, "ffc68a")
        for i, (a, b) in enumerate(zip(p, p[1:])):
            q = m.wall(a, b)
            n = 9 if i == 1 else 6
            for k in range(n):
                q.box((k+.5)*q.length/n, 11.22, .11, .3, .22, "3a3f43", .16)
            if i == 1:
                q.box(q.length/2, 6.45, 1.7, .32, .36, trim, .08)
        c = m.wall(p[2], p[3])
        # Iron balcony from the canted bay to the shared front with 113.
        path = [c.xy(.2, .55), w.xy(.35, .75), w.xy(w.length-.08, .75)]
        m.quad((*path[0], 7.5), (*path[1], 7.5), (*w.xy(0, 0), 7.5), (*c.xy(.2, 0), 7.5), IRON)
        w.box(w.length/2+.12, 7.42, w.length-.3, .75, .08, IRON, .38)
        railing(m, path, 7.5, .95, .3)
    stoop(m, E-.98, 1.4, 2.5, FRONT-.2, 3.0, "b18676")
    # Patterned lower mansard, then the plain slate storey added behind it.
    grey, pink, cream = shingle("8a8a92"), shingle("bd8074"), shingle("cbbf9c")
    top = slope(m, p, 12.1, 15.05, .5, [(.34, grey), (.4, cream), (.48, pink), (.54, cream),
                                        (.68, grey), (.73, cream), (.8, pink), (1, grey)])
    y0 = top[0][1]+.12
    m.cap(top+[(E, y0), (B, y0)], 15.05, ROOF)
    band(m, top, 14.95, .14, .12, BLACK, ROOF)
    for i, lit in enumerate((0, 1, 0, 1)):
        q = m.wall(p[i], p[i+1])
        dormer(q, q.length/2, 12.2, .96 if i in (1, 3) else .66, 1.9, lit, BLACK,
               "gable" if i == 1 else "flat", .8)
    y2, y1 = -4.85, 8.4
    blue = shingle("95a0a8")
    m.quad((B, y0, 15.05), (E, y0, 15.05), (E, y0+.3, 18.25), (B, y0+.3, 18.25), blue)
    m.quad((B, y0+.3, 18.25), (E, y0+.3, 18.25), (E, y2, 18.72), (B, y2, 18.72), ROOF)
    m.box((B+E)/2, y0+.22, 18.12, E-B, .5, .18, "4a4744")
    f = m.wall((B, y0), (E, y0))
    for x, lit in ((1.25, 0), (3.7, 0), (6.15, 1)):
        dormer(f, x, 15.75, .98, 1.85, lit, "3a3f42", "flat", .55, .06)
    # Side walls stay exposed above the lower terrace at 113.
    for x, sign in ((E, 1), (B, -1)):
        q = [(x, y0, 12.1), (x, REAR, 12.1), (x, y1, 18.65), (x, y2, 18.72), (x, y0+.3, 18.25), (x, y0, 15.05)]
        for i in range(1, 5):
            t = (q[0], q[i], q[i+1])
            m.tri(*(t if sign > 0 else t[::-1]), BRICK)
    m.quad((E, REAR, 12.1), (B, REAR, 12.1), (B, REAR, 14.4), (E, REAR, 14.4), BRICK)
    m.quad((E, REAR, 14.4), (B, REAR, 14.4), (B, y1, 18.65), (E, y1, 18.65), blue)
    m.quad((B, y2, 18.72), (E, y2, 18.72), (E, y1, 18.65), (B, y1, 18.65), ROOF)
    # The remodelled roof: deck, sloped glazed room and mechanical screen.
    m.box(7.7, -1.5, 18.6, 7.1, 6.6, .5, "8f877e", bottom=False)
    m.box(9.85, 3.55, 18.6, 1.9, 3.3, 1.27, "a99a88", bottom=False)
    u0, u1, u2, u3, a, b = 4.25, 6.35, 7.45, 8.85, -3.2, 1.6
    lead = metal("7f938e")
    m.quad((u0, a, 19.75), (u1, a, 21.65), (u1, b, 21.65), (u0, b, 19.75), "66706f")
    m.tri((u1, a, 21.65), (u3, a, 21.65), (u2, a+1.2, 22.0), lead)
    m.tri((u3, b, 21.65), (u1, b, 21.65), (u2, b-1.2, 22.0), lead)
    m.quad((u3, a, 21.65), (u3, b, 21.65), (u2, b-1.2, 22.0), (u2, a+1.2, 22.0), lead)
    m.quad((u1, b, 21.65), (u1, a, 21.65), (u2, a+1.2, 22.0), (u2, b-1.2, 22.0), lead)
    for y, sign in ((a, 1), (b, -1)):
        q = [(u0, y, 19.0), (u3, y, 19.0), (u3, y, 21.65), (u1, y, 21.65), (u0, y, 19.75)]
        for i in (1, 2, 3):
            t = (q[0], q[i], q[i+1])
            m.tri(*(t if sign > 0 else t[::-1]), "4f5859")
    m.quad((u3, a, 19.0), (u3, b, 19.0), (u3, b, 21.65), (u3, a, 21.65), "4f5859")
    g = m.wall((u3, a), (u3, b))
    for i in range(3):
        g.panel(.85+i*1.55, 19.2, 1.3, 2.15, LIT if i == 1 else INK, .04)
    k = (21.65-19.75)/(u1-u0)
    for y in (-1.95, .35):
        q = [(5.0, y-.5), (5.85, y-.5), (5.85, y+.5), (5.0, y+.5)]
        m.quad(*[(x, v, 19.75+(x-u0)*k+.05) for x, v in q], glass("a9c0c4"))
    m.box(6.3, 3.65, 18.6, 1.9, 2.5, 2.75, "9da3a1", bottom=False)
    m.box(8.1, 3.6, 18.6, .95, 3.4, 2.2, "6d625a", bottom=False)
    m.box(6.2, 5.3, 18.6, 3.6, .2, 2.2, "6d625a", bottom=False)
    if m.detail:
        for y in (3.05, 4.25):
            m.box(6.3, y, 21.35, 1.5, .5, .05, "4d5355", bottom=False)
        railing(m, [(8.95, 1.85), (E-.25, 1.85), (E-.25, -4.6), (B+.35, -4.6)], 19.1, .95, .45)
        for x, y in ((10.75, -4.0), (10.75, -2.6)):
            m.box(x, y, 19.1, .6, .9, .45, "e0dbd0", bottom=False)
            m.ellipsoid(x, y, 19.75, .3, .45, .32, HEDGE, 7, 4)
    back_bay(m, 7.55, 11.1, 10.35, 11.95, [(.8, 1.5), (3.6, 2.6), (7.8, 2.4)], 2)
    m.box(6.2, 9.5, 0, 2.0, 1.5, 3.9, BRICK, top=ROOF, bottom=False)
    party(m, B, [(-8.1, -5.6, 15.4, 18.75), (-4.4, 8.6, 18.0, 19.65)])
    chimney(m, B+.1, -5.0, 15.6, .75, 1.2, 20.35, 1)
    chimney(m, E-.35, 6.4, 18.5, .65, 1.2, 20.2)


def build(m):
    no119(m)
    no117(m)
    no115(m)
    garden(m, -10.6, -6.35)
    garden(m, -3.2, 1.35)
    garden(m, 4.45, 9.3)
    rear_row(m, [-4.95, 2.45], [(.8, 1.5), (3.6, 2.5), (7.8, 2.3), (11.7, 2.1)], 1)
    rear_row(m, [6.0], [(4.3, 2.1), (7.8, 2.3), (11.7, 2.1)], 2)
    w = m.wall((E, REAR), (W, REAR))
    for x, z, lit in ((-9.0, 15.6, 0), (-5.6, 15.6, 1), (-1.6, 15.7, 0), (1.9, 15.7, 0), (6.0, 15.2, 1), (9.2, 15.2, 0)):
        dormer(w, E-x, z, .95, 1.75, lit, "4a4f50", "flat", .7)
