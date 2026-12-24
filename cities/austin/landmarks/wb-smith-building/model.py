"""W.B. Smith Building and its attached row · 308-322 Congress Avenue, Austin.

One City footprint holds six party-wall fronts. The survey point falls in the
Smith building. Its neighbours, including the Koppel corner, share the mask,
so all six are drawn. X runs across the lots to Congress, Y up the avenue.
"""
from math import cos, pi, sin
from art import (
    brick, convex_parts, edges, glass, metal, rectangle, standing_seam, warm,
)
from lofts import segment

PLACE = {'name': 'W.B. Smith Building',
 'at': [-97.7440009, 30.2660111],
 'angle': -18.1,
 'group': 'building',
 'order': 140,
 'view': [5, -3, 4.6, 19.45, 58, 226],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [19, 1.8, 13.4]}

FOOT = -1.75
ROOF = "d3d2cb"
COPING = "bdb3a0"
TAN = brick("cbaa7c")
KOPPEL = brick("caa77c")
CREAM = brick("e2d8bf")
TAUPE = brick("a79a87")
STONE = "ddceb2"
BROWN = "6f5747"
SASH = "4b3d37"
DARK = metal("3b3a3c")
PANE = glass("46545f")
SHOP = glass("38434a")
ROOM = warm("7a6a53")


def east(v):
    """Congress frontage, on the slight skew of the survey outline."""
    return 19.83+.0097*(v+33.6)


def lot(x, v):
    """The two northern lots taper toward the alley."""
    return (x, v+(.0125*(x-20.2) if v > -6 else 0))


def grade(v):
    return -.75+.0185*(v+33.6)


def shell(m, west, profile, paint):
    """Party-wall building with roof planes that run back from the avenue."""
    spots = [(lot(west, v), lot(east(v), v), a, b) for v, a, b in profile]
    for (p, q, a, b), (r, s, c, d) in zip(spots, spots[1:]):
        m.quad((*p, a), (*q, b), (*s, d), (*r, c), ROOF)
        m.quad((*r, FOOT), (*p, FOOT), (*p, a), (*r, c), paint)
        m.quad((*q, FOOT), (*s, FOOT), (*s, d), (*q, b), paint)
    p, q, a, b = spots[0]
    m.quad((*p, FOOT), (*q, FOOT), (*q, b), (*p, a), paint)
    p, q, a, b = spots[-1]
    m.quad((*q, FOOT), (*p, FOOT), (*p, a), (*q, b), paint)


def upstand(m, a, b, z, ends, thick, paint, cap=COPING):
    """A parapet on the left of a line, with a level or falling top."""
    w = m.wall(a, b)
    ring = [w.xy(0), w.xy(w.length), w.xy(w.length, -thick), w.xy(0, -thick)]
    tops = [ends[0], ends[1], ends[1], ends[0]]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], z), (*ring[j], z), (*ring[j], tops[j]), (*ring[i], tops[i]), paint)
    m.quad(*[(*p, t) for p, t in zip(ring, tops)], cap)


def sash(w, s, z, width, h, on=False, head=None, rise=.13, sill=STONE, pair=False):
    """Double-hung window under a shallow segmental head."""
    m = w.model
    w.panel(s, z, width, h, SASH, .05)
    w.panel(s, z+.07, width-.16, h-.14, ROOM if on else PANE, .075)
    if not m.detail:
        if head:
            w.panel(s, z+h, width+.3, .26, head, .09)
        return
    w.panel(s, z+h*.5, width-.1, .08, SASH, .1)
    if pair:
        w.panel(s, z, .1, h, SASH, .1)
    if head:
        segment(w, s, z+h-.03, width+.34, rise, .27, head, .13, 4)
    w.box(s, z-.15, width+.28, .22, .15, sill, .09)


def round_window(w, s, z, width, h, on, hood, sill=STONE):
    """Round-headed window with a raised brick hood."""
    m = w.model
    n = 6 if m.detail else 3
    w.arch(s, z, width, h, SASH, .05, n)
    w.arch(s, z+.07, width-.16, h-.15, ROOM if on else PANE, .075, n)
    if not m.detail:
        return
    r, top = width/2, z+h-width/2
    def at(i, k):
        return w.pt(s+k*cos(pi*i/6), top+k*sin(pi*i/6), .14)
    for i in range(6):
        m.quad(at(i, r+.05), at(i, r+.27), at(i+1, r+.27), at(i+1, r+.05), hood)
    w.panel(s, z+h*.47, width-.1, .08, SASH, .1)
    w.box(s, z-.15, width+.28, .22, .15, sill, .09)


def corbels(w, a, b, z, h, step, paint, out=.17):
    if w.model.detail:
        n = max(2, round((b-a)/step))
        for i in range(n):
            w.box(a+(b-a)*(i+.5)/n, z, step*.42, .3, h, paint, out)


def awning(w, s, z, width, depth, fall, cloth):
    m = w.model
    a, b = s-width/2, s+width/2
    lo = z-fall
    m.quad(w.pt(a, lo, depth), w.pt(b, lo, depth), w.pt(b, z, .33), w.pt(a, z, .33), cloth)
    m.quad(w.pt(a, lo-.25, depth), w.pt(b, lo-.25, depth), w.pt(b, lo, depth), w.pt(a, lo, depth), cloth)
    for x in (a, b):
        for flip in (1, -1):
            m.tri(*[w.pt(x, z, .33), w.pt(x, lo, .33), w.pt(x, lo, depth)][::flip], cloth)
    if m.detail:
        m.quad(w.pt(b, lo, depth-.02), w.pt(a, lo, depth-.02),
               w.pt(a, z-.04, .33), w.pt(b, z-.04, .33), "5d5b58")


def shopfront(w, a, b, count, foot, top, pier, brickwork, frame, lit=(), doors=(), transom=.72):
    """Brick or iron piers with recessed glazing between them."""
    m = w.model
    step = (b-a)/count
    for i in range(count):
        s = a+step*(i+.5)
        width = step-pier
        low = foot+(.06 if i in doors else .5)
        w.panel(s, foot, width, top-foot, frame, .035)
        w.panel(s, low, width-.16, top-low-.1, ROOM if i in lit else SHOP, .06)
        if m.detail:
            w.panel(s, foot+(top-foot)*transom, width, .13, frame, .085)
            w.panel(s, low, .1, (top-foot)*transom, frame, .085)
    for i in range(count+1):
        s = min(max(a+step*i, a+pier/2), b-pier/2)
        w.box(s, foot-.5, pier, .28, top-foot+.5, brickwork, .1)
        if m.detail:
            w.box(s, foot-.5, pier+.14, .4, .92, STONE, .12)
            w.box(s, top-.3, pier+.12, .38, .2, STONE, .12)


def crest(m, w, s, z, outline, front, back, face, edge):
    """Extrude a rooftop gable or arch through the parapet."""
    def ring(out):
        return [w.pt(s+x, z+y, out) for x, y in outline]
    f, r = ring(front), ring(back)
    for part in convex_parts(outline):
        for i in range(1, len(part)-1):
            t = [part[0], part[i], part[i+1]]
            m.tri(*[w.pt(s+x, z+y, front) for x, y in t], face)
            m.tri(*[w.pt(s+x, z+y, back) for x, y in t[::-1]], face)
    for i in range(1, len(outline)):
        j = (i+1) % len(outline)
        m.quad(f[i], r[i], r[j], f[j], edge)


def unit(m, x, y, z, w, d, h, paint="a7adaa"):
    m.box(x, y, z, w, d, h, paint, bottom=False)
    if m.detail:
        m.column(x, y, z+h, min(w, d)*.33, .08, "4b5557", 8)


def skylight(m, x, y, z, w, d, h):
    base, top = rectangle(x, y, w, d), rectangle(x, y, w*.12, d*.12)
    m.box(x, y, z, w+.2, d+.2, .25, "c9cac4", bottom=False)
    m.prism(base, z+.25, z+h, glass("a9bcc0"), roof=top)


def south_row(m):
    """308 to 314 Congress. Four gabled roofs behind level parapets."""
    shell(m, 1.8, [(-33.55, 8.15, 8.15), (-29.4, 8.75, 8.75), (-25.7, 8.1, 8.1)], TAUPE)
    shell(m, 1.8, [(-25.7, 8.1, 8.15), (-22.4, 8.77, 8.77), (-19.05, 8.15, 8.2)], CREAM)
    shell(m, -3.2, [(-19.05, 7.75, 8.2), (-15.65, 8.2, 8.75), (-12.3, 7.75, 8.2)], CREAM)
    shell(m, -3.3, [(-12.3, 7.95, 8.25), (-8.75, 8.45, 8.72), (-5.4, 7.95, 8.15)], TAN)
    # Side parapet and the party walls that stand above the roofs.
    upstand(m, (1.8, -33.55), (east(-33.5)-.5, -33.55), 8.0, (8.9, 8.9), .4, TAUPE)
    for x, y, t in ((11, -25.9, 8.85), (1.8, -19.25, 8.9), (-3.2, -12.5, 8.85)):
        upstand(m, (x, y), (east(y)-.5, y), 7.7, (t, t), .36, "c9c0ae")

    fronts = [(-33.55, -25.7, 9.2, TAUPE), (-25.7, -12.3, 8.9, CREAM), (-12.3, -5.4, 8.9, TAN)]
    for a, b, top, paint in fronts:
        upstand(m, (east(a), a), (east(b), b), 7.9, (top, top), .5, paint)

    # 308: three pilastered bays, round windows and a corbelled cornice.
    w = m.wall((east(-33.55), -33.55), (east(-25.7), -25.7))
    step = w.length/3
    foot = grade(-30)
    shopfront(w, .12, w.length-.12, 4, foot, 3.35, .5, TAUPE, DARK, lit=(1,), doors=(1, 3))
    w.box(w.length/2, 3.42, w.length, .36, .42, metal("4d4944"), .16)
    for i in range(3):
        s = step*(i+.5)
        round_window(w, s, 4.85, 1.12, 2.5, i == 1, "b9ac98")
        if m.detail:
            w.panel(s, 7.78, step-.75, .1, "8d816f", .05)
        corbels(w, s-step/2+.3, s+step/2-.3, 8.25, .36, .34, "b9ac98", .14)
    for i in range(4):
        s = min(max(step*i, .24), w.length-.24)
        w.box(s, 4.0, .48, .24, 5.2, TAUPE, .11)
    w.box(w.length/2, 8.62, w.length, .44, .2, "b9ac98", .18)
    w.box(w.length/2, 9.2, step, .5, .28, TAUPE, -.05, top=COPING)

    # 310-312: painted brick, plain string courses, one long dark awning.
    w = m.wall((east(-25.7), -25.7), (east(-12.3), -12.3))
    foot = grade(-19)
    shopfront(w, .1, w.length-.1, 6, foot, 3.35, .62, CREAM, DARK, lit=(0, 4), doors=(1, 4))
    w.box(w.length/2, 3.42, w.length, .3, .44, metal("3f3a38"), .13)
    for i in range(6):
        sash(w, w.length*(i+.5)/6, 4.85, 1.08, 2.4, i in (0, 3), "d5cab0")
    w.box(w.length/2, 7.86, w.length, .24, .14, "d8cdb3", .1)
    w.box(w.length/2, 8.42, w.length, .36, .18, "d8cdb3", .15)
    awning(w, w.length/2+.1, 3.36, 11.8, 1.5, .55, "4c4d4f")

    # 314: narrow tan brick front.
    w = m.wall((east(-12.3), -12.3), (east(-5.4), -5.4))
    foot = grade(-9)
    shopfront(w, .1, w.length-.1, 3, foot, 3.45, .5, TAN, DARK, lit=(2,), doors=(1,))
    w.box(w.length/2, 3.52, w.length, .3, .4, metal("4b463f"), .13)
    for i in range(3):
        sash(w, w.length*(i+.5)/3, 4.95, 1.06, 2.4, i == 2, "d9bd93")
    corbels(w, .2, w.length-.2, 8.05, .3, .36, "d9bd93", .12)
    w.box(w.length/2, 8.35, w.length, .4, .2, "d9bd93", .16)
    awning(w, w.length/2, 3.44, 5.9, 1.05, .5, "c2b08c")

    # Quiet side and alley walls. Their openings are estimates.
    side = m.wall((1.8, -33.55), (east(-33.55), -33.55))
    rear = m.wall((1.8, -19.05), (1.8, -33.55))
    for i in range(4):
        sash(side, 2.6+i*4.3, 4.95, .98, 1.9, i == 2, "9b8e7b")
    for i in range(4):
        sash(rear, 1.9+i*3.5, 4.95, .98, 1.8, i == 1)
    rear = m.wall((-3.25, -5.7), (-3.25, -19.05))
    for i in range(4):
        sash(rear, 1.7+i*3.3, 4.7, .98, 1.8, i == 3)
    # Open steel frame along the parking lot.
    steel = metal("35383a")
    for i in range(6):
        p = side.xy(1+i*3.3, 1.75)
        m.box(*p, FOOT, .16, .16, 4.55, steel, top=steel)
        if m.detail:
            m.beam((*p, 2.7), side.pt(1+i*3.3, 2.7, 0), .07, steel, 4)
    side.box(9.25, 2.7, 16.9, .14, .18, steel, 1.75)

    unit(m, 10.6, -14.3, 8.45, 2.0, 1.2, 1.15)
    unit(m, 13.3, -8.45, 8.55, 1.1, 1.9, 1.45)
    unit(m, 3.4, -9.3, 8.5, 1.1, 1.6, 1.1)
    unit(m, -1.2, -16.1, 8.1, 1.3, 1.8, .85)
    for x in (14.3, 16.2):
        unit(m, x, -29.7, 8.62, .9, 1.1, .8)
    if m.detail:
        m.box(6.4, -9.9, 8.35, 1.1, 1.1, .5, "4b5254")
        m.box(6.6, -16.3, 8.45, 1.7, 1.0, .5, "4b5254")
        for y in (-22.1, -29.1):
            m.box(7.3, y, 8.55, 1.5, .7, .42, "d9dad4")

    # Low patio buildings in the angle behind the row.
    m.prism([(-9.3, -22.9), (1.75, -22.9), (1.75, -19.1), (-3.25, -19.1), (-3.25, -17.3),
             (-9.3, -17.3)], FOOT, 2.35, "a8957d", "b7b4aa")
    m.box(-7.6, -25.2, FOOT, 3.3, 2.8, 4.1, "9d9c96", top="c1c3bf")
    for i in range(6):
        m.box(-8.75+i*1.03, -20.1, 2.35, 1.0, 5.2, .18,
              standing_seam(("9a5440", "d5d3c9", "d5d3c9", "9a5440", "b6bcb8", "9a5440")[i]),
              bottom=False)


def smith(m):
    """316-318 Congress. Two tall storeys, a low central gable and long flat roof."""
    a, b = -5.4, 8.9
    shell(m, -27.55, [(a, 9.68, 10.55), (b, 9.68, 10.55)], TAN)
    upstand(m, lot(-27.5, a), lot(east(a)-.5, a), 9.5, (10.48, 11.1), .38, TAN)
    upstand(m, lot(-27.6, b-.4), lot(east(b)-.5, b-.4), 9.5, (10.75, 11.1), .55, KOPPEL)
    upstand(m, (east(a), a), (east(b), b), 10.3, (11.2, 11.2), .5, TAN)
    w = m.wall((east(a), a), (east(b), b))
    half = w.length/2
    foot = grade(1.8)
    trim = "dcc194"
    shopfront(w, .1, w.length-.1, 6, foot, 3.55, .85, TAN, "6d4932", lit=(1, 4), doors=(1, 4))
    awning(w, half, 5.0, w.length-.7, 1.75, 1.45, "303235")
    w.box(half, 5.32, w.length-.1, .26, .18, trim, .1)
    corbels(w, .1, w.length-.1, 5.08, .24, .4, trim, .09)
    for i in range(6):
        sash(w, w.length*(i+.5)/6, 6.15, 1.2, 2.65, i in (1, 5), trim, .16, pair=True)
    for s in (.32, w.length/3, w.length*2/3, w.length-.32):
        w.box(s, 5.5, .5, .2, 4.35, TAN, .09)
    w.box(half, 9.82, w.length, .32, .18, trim, .13)
    corbels(w, .2, w.length-.2, 10.0, .42, .42, trim, .14)
    w.box(half, 10.42, w.length, .52, .24, trim, .2)
    # Stepped base and gable measured above the parapet.
    crest(m, w, half, 11.2, [(-2.55, 0), (2.55, 0), (2.55, .78), (1.62, .78),
                            (0, 1.9), (-1.62, .78), (-2.55, .78)], .06, -.5, TAN, trim)

    # Exposed side and alley elevations. Openings are estimates.
    p, q = lot(-27.55, a), lot(-3.4, a)
    side = m.wall(p, q)
    for i in range(5):
        sash(side, 2.8+i*4.7, 5.9, 1.05, 2.1, i == 3, trim)
    rear = m.wall(lot(-27.55, b), lot(-27.55, a))
    for i in range(4):
        sash(rear, rear.length*(i+.5)/4, 5.9, 1.05, 2.1, i == 2, trim)
        rear.panel(rear.length*(i+.5)/4, -.2, 1.5, 2.6, "6b6259", .05)

    def z(x):
        return 10.18+.0184*x
    for x in (-18.15, 10.5):
        skylight(m, x, 2.9, z(x)-.08, 3.0, 2.5, 1.35)
    for x, y in ((-21.7, -.4), (-7.1, .2), (-5.5, 2.15), (-3.05, 2.1), (.55, .85), (5.15, 2.3)):
        unit(m, x, y, z(x)-.08, 1.15, 1.9, 1.5, "8f9896")
    for x in (-13.9, -12.3, -10.5):
        unit(m, x, 5.1, z(x)-.08, 1.25, .95, 1.0)
    if m.detail:
        m.rail([(-13.6, 4.1, 10.1), (-8.2, 4.1, 10.15), (-8.2, 3.7, 10.15), (-1.8, 3.7, 10.25),
                (-1.8, 6.6, 10.25)], .09, "5b6467", 4)


def koppel(m):
    """320-322 Congress. Chamfered corner, bracketed cornice and restored tower."""
    a, b = 8.9, 23.9
    p, q = (20.36, 21.2), (17.7, 23.87)
    # Walls below the roof, with the corner cut off. The roof uses the same outline.
    ring = [lot(-27.7, b), lot(-27.7, a), (east(a), a), p, q]
    ridge, eave, gutter = 11.12, 9.95, 9.6
    def roof(v):
        return eave+(ridge-eave)*(v-a)/7.05 if v < 15.95 else ridge-(v-15.95)*.187
    for i, (u, v) in enumerate(edges(ring)):
        if i == 0:
            mid = lot(-27.7, 15.95)
            m.quad((*u, FOOT), (*mid, FOOT), (*mid, ridge), (*u, gutter), KOPPEL)
            m.quad((*mid, FOOT), (*v, FOOT), (*v, eave), (*mid, ridge), KOPPEL)
        elif i != 1:
            m.quad((*u, FOOT), (*v, FOOT), (*v, 10.35), (*u, 10.35), KOPPEL)
    west, crown = lot(-27.7, a), lot(-27.7, 15.95)
    e = east(16)-.05
    m.quad((*west, eave), (e, a, eave), (e, 15.95, ridge), (*crown, ridge), ROOF)
    m.quad((*crown, ridge), (e, 15.95, ridge), (e, 21.3, roof(21.3)), (*lot(-27.7, 21.3), roof(21.3)), ROOF)
    n1 = lot(17.75, 23.55)
    m.quad((*lot(-27.7, 21.3), roof(21.3)), (e, 21.3, roof(21.3)), (*n1, roof(23.6)),
           (*lot(-27.7, 23.55), roof(23.6)), ROOF)
    upstand(m, (east(a), a), p, 9.9, (11.05, 11.05), .5, KOPPEL)
    upstand(m, q, lot(-27.7, b), 9.4, (10.85, 10.85), .55, KOPPEL)

    trim = "8a6e58"
    # Congress front.
    w = m.wall((east(a), a), p)
    foot = grade(16)
    shopfront(w, .1, w.length-.1, 5, foot, 5.0, .42, KOPPEL, BROWN, lit=(0, 3), doors=(2,), transom=.66)
    w.box(w.length/2, 3.3, w.length-.3, 1.7, .18, metal("5b4a40"), .85)
    w.box(w.length/2, 5.06, w.length, .34, .3, STONE, .13)
    five = [w.length*(i+.5)/5 for i in range(5)]
    for i, s in enumerate(five):
        sash(w, s, 6.05, 1.16, 2.7, i in (0, 3), STONE, .18)
        if m.detail:
            m.wire(w.pt(s-.9, 5.1, .2), w.pt(s-.9, 3.48, 1.6), .035, DARK)
    for s in (.25, w.length*.2, w.length*.4, w.length*.6, w.length*.8, w.length-.25):
        w.box(s, 5.36, .46, .22, 4.3, KOPPEL, .1)
        if m.detail:
            w.panel(s, 7.35, .34, .34, STONE, .24)
    cornice(w, KOPPEL, trim)
    arc = [(2.85*cos(pi*i/10), 2.45*sin(pi*i/10)) for i in range(11)]
    s = 15.35-a
    crest(m, w, s, 10.95, [(-3.2, 0), (3.2, 0)]+arc, .42, -1.2, trim, "a98c6c")
    n = 10 if m.detail else 5
    c = w.pt(s, 10.98, .47)
    for i in range(n):
        def at(j):
            return w.pt(s+2.25*cos(pi*j/n), 10.98+1.92*sin(pi*j/n), .47)
        m.tri(c, at(i), at(i+1), "d3b184")

    # Fourth Street front. Five chimneys come from the survey returns.
    w = m.wall(q, lot(-27.7, b))
    def along(x):
        return (17.7-x)*w.length/45.4
    posts = [12.3, 8.35, 4.4, .35, -3.7, -7.75, -11.8, -15.6, -19.3, -23.1]
    stops = [.2]+[along(x) for x in posts]+[w.length-.25]
    for i, (u, v) in enumerate(zip(stops, stops[1:])):
        s = (u+v)/2
        sash(w, s, 5.95, 1.42, 2.45, i in (2, 5, 9), STONE, .2, pair=True)
        w.arch(s, 1.15, 1.5, 2.65, STONE, .05, 6 if m.detail else 3)
        w.arch(s, 1.3, 1.14, 2.3, ROOM if i in (1, 6) else glass("41594f"), .08, 5 if m.detail else 3)
        if m.detail:
            w.box(s, 1.02, 1.6, .22, .14, STONE, .09)
            awning(w, s, 3.35, 1.1, .32, .6, "2f5b4a")
        corbels(w, u+.35, v-.35, 9.35, .5, .4, "b99870", .13)
    for i, s in enumerate(stops):
        if m.detail:
            for k in (-.27, 0, .27):
                w.box(s+k, 5.3, .15, .2, 4.6, KOPPEL, .09)
            w.box(s, 4.85, .85, .3, .42, STONE, .12)
        else:
            w.box(s, 5.3, .6, .2, 4.6, KOPPEL, .09)
    w.box(w.length/2, 9.9, w.length, .4, .22, trim, .17)
    w.box(w.length/2, 10.72, w.length, .5, .2, trim, .2)
    for x in (12.3, 4.4, -3.7, -11.8, -23.1):
        s = along(x)
        w.box(s, 10.3, .85, .72, 2.85, KOPPEL, -.24)
        w.box(s, 13.1, 1.12, .98, .42, trim, -.24)

    # Corner bay, blank name panel and steep metal cap.
    t = m.wall(p, q)
    c = t.length/2
    t.panel(c, foot, 2.0, 3.2, BROWN, .04)
    t.panel(c, foot+.08, 1.75, 3.0, ROOM, .07)
    t.panel(c, foot, .1, 3.1, BROWN, .1)
    t.box(c, 3.52, 2.9, 1.1, .16, metal("a8724d"), .5)
    t.panel(c, 3.8, 1.9, 1.15, SHOP, .06)
    t.box(c, 5.05, t.length, .3, .24, STONE, .12)
    round_window(t, c, 5.85, 1.35, 3.5, False, STONE)
    for s in (.42, t.length-.42):
        t.box(s, 5.3, .8, .5, 5.2, KOPPEL, .15)
        if m.detail:
            t.box(s, 5.0, .7, .62, .5, "776a5c", .24)
            t.panel(s, 7.3, .5, .5, STONE, .42)
    body = t.length
    t.box(c, 10.3, body, 1.5, 3.55, KOPPEL, -.35)
    m.tri(t.pt(c-1.3, 9.95, .46), t.pt(c+1.3, 9.95, .46), t.pt(c, 10.85, .46), STONE)
    t.panel(c, 12.05, 2.5, 1.2, "dcc093", .45)
    t.box(c, 13.72, body+.2, 1.75, .28, trim, -.35)
    base = [t.xy(0, .45), t.xy(body, .45), t.xy(body, -1.15), t.xy(0, -1.15)]
    tip = [t.xy(c-.5, -.2), t.xy(c+.5, -.2), t.xy(c+.5, -.5), t.xy(c-.5, -.5)]
    m.prism(base, 14.0, 17.0, standing_seam("cda86f"), roof=tip)
    m.tri(t.pt(c-1.15, 14.0, .52), t.pt(c+1.15, 14.0, .52), t.pt(c, 15.0, .52), "dcbb83")
    for s in (.05, body-.05):
        x, y = t.xy(s, .38)
        n = 8 if m.detail else 5
        m.lathe(x, y, [(.06, 11.7), (.24, 12.1), (.24, 13.2), (.42, 13.55), (.42, 13.9), (.3, 14.15),
                       (.36, 14.3), (.36, 14.55), (.05, 14.95)] if m.detail else
                [(.1, 11.8), (.42, 13.6), (.05, 14.95)], "cfac7c", n)

    # Alley wall openings are estimates.
    rear = m.wall(lot(-27.7, b), lot(-27.7, a))
    for i in range(3):
        sash(rear, rear.length*(i+.5)/3, 5.95, 1.2, 2.2, i == 0, STONE)
        rear.panel(rear.length*(i+.5)/3, -.1, 1.6, 2.6, "6b6259", .05)

    # Condensers, low skylights and roof vents.
    for i in range(5 if m.detail else 1):
        if m.detail:
            unit(m, -14.4+i*1.75, 10.8+.15*(i % 2), 10.15, 1.35, 1.7, 1.15, "7f8887")
        else:
            m.box(-10.9, 10.85, 10.15, 8.35, 1.7, 1.15, "7f8887", bottom=False)
    unit(m, -5.5, 13.9, 10.7, 1.5, 1.4, 1.1)
    for x, v, wide, d in ((-25.5, 11.2, 1.6, 1.4), (-17.9, 11.2, 1.6, 1.4), (-4, 11.3, 1.5, 1.2),
                          (9.3, 11.25, 1.5, 1.3), (-10.4, 19.3, 2.7, 2.2)):
        m.box(x, v, roof(v)-.25, wide, d, .75, "d6d7d1", top=glass("b4c5c6"), bottom=False)
    for x in (-18.5, 7.6):
        m.column(x, 15.6, 10.95, .55, .5, "8a918f", 8)
        m.dome(x, 15.6, 11.45, .62, .42, "a5aca9", 8, 2)


def cornice(w, paint, trim):
    """Pressed-metal brackets between two broad mouldings."""
    s = w.length/2
    w.box(s, 9.62, w.length, .3, .16, trim, .13)
    corbels(w, .2, w.length-.2, 9.85, .5, .62, BROWN, .22)
    w.box(s, 10.36, w.length, .72, .26, trim, .28)
    w.box(s, 10.7, w.length, .5, .2, BROWN, .2)


def build(m):
    south_row(m)
    smith(m)
    koppel(m)
    # Small pools below the awnings, where the shops meet the sidewalk.
    for y, r in ((-29.6, 3.8), (-20.5, 4.4), (-9, 3.6), (-1.5, 4.4), (5, 4.4), (15, 4.8)):
        m.light(east(y)+1.1, y, 2.75, r, "ffbd7c")
