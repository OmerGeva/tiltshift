"""Kong Hwa School, main building, 350 Guillemard Road, Singapore.

The forecourt front is on the negative Y side and faces Guillemard Road.
+X runs west. The origin is the middle of the long blue-green roof.
"""
from art import glass, metal, standing_seam, warm

L = 28.0                     # half length of the roof
B = 7.1                      # half depth of the roof
GATE = 16.5                  # centre of the gable and of the forecourt front
F = -16.0                    # forecourt front of the lower storeys
EAST = -7.4                  # east end of that front, beside the hall
LINK = 2.7                   # west side of the five-level link wing
W = L - .35                  # wall lines, inside the roof edge
FRONT, REAR = -6.75, 6.75
EAVE, RIDGE = 17.2, 22.1
HALF = 6.9                   # half width of the gable
DECK = 10.5                  # roof terrace

PLACE = dict(
    name="Kong Hwa School",
    at=[103.88838838, 1.31098325],
    angle=190.273,
    group="attraction",
    view=[4, -5, 9, 19.45, 60, 152],
    detail=56,
    replace=[[(EAST, F), (L, F), (L, B), (-L, B), (-L, -B), (EAST, -B)]],
    lot=dict(ground=[[EAST - .1, -21.5], [L + 1, -21.5], [L + 1, B + 1], [-L - 1, B + 1],
                     [-L - 1, -B - 1], [EAST - .1, -B - 1]], surface="plaza"),
)

WHITE = "f3f1ea"
SHADE = "dcd9d1"
CREAM = "eae2c8"
RED = "ad3b47"
FRAME = "96283a"
FLOOR = "b9b3a8"
STEEL = metal("a9aeb0")
ROOF = standing_seam("7fb9c2")
EDGE = "5f929c"
PANE = glass("3d5558")
ROOM = warm("3d5558")
VOID = "8b8780"


def slab(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=True):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=bottom)


def window(m, w, s, z, width, h, bays, lit=False):
    """Red-framed school window. The same rooms are lit in both versions."""
    w.panel(s, z, width, h, FRAME, .05)
    if not m.detail:
        w.panel(s, z + .09, width - .18, h - .18, ROOM if lit else PANE, .1)
        return
    one = (width - .08) / bays
    for i in range(bays):
        u = s - width / 2 + .04 + one * (i + .5)
        w.panel(u, z + .08, one - .08, h * .62 - .1, ROOM if lit else PANE, .1)
        w.panel(u, z + h * .62 + .05, one - .08, h * .38 - .13, ROOM if lit else PANE, .1)


def podium(m):
    """Three lower storeys toward the forecourt, under the roof terrace."""
    mid, back = F + 1.1, -B + .4
    # Upper rooms, then the ground floor set further back behind the columns.
    slab(m, EAST + .3, L - .3, mid, back, 2.75, DECK, CREAM, top=FLOOR)
    slab(m, EAST + .3, L - .3, F + 3.4, back, 0, 2.75, CREAM, top=False, bottom=False)
    for z0, z1 in ((2.75, 4.7), (6.3, 8.3)):
        slab(m, EAST + .3, L - .3, F, mid, z0, z1, WHITE)
    slab(m, EAST + .3, L - .3, F, F + .3, 9.75, 11.7, WHITE)
    slab(m, EAST + .3, L - .3, F + .3, mid, 9.75, DECK, WHITE, top=FLOOR)
    for x, a in ((EAST + .3, .6), (L - .3, .6)):
        slab(m, x - a / 2, x + a / 2, F, back, 0, 11.7, WHITE, bottom=False)
    # Two round columns frame the middle bay.
    for x in (GATE - 9, GATE + 9):
        m.column(x, F - .1, 0, .54, 9.9, WHITE, 16 if m.detail else 8, cap=False)
    for x in (EAST + 4.6, LINK - .6, GATE - 8.1, GATE + 8.1):
        m.box(x, F + .95, 0, .7, .7, 2.75, WHITE, top=False, bottom=False)
    w = m.wall((EAST, mid), (L, mid))
    at = lambda x: x - EAST
    upper = [(GATE - 19.3, 2.5, 2), (GATE - 15, 2.5, 3), (GATE - 10.9, 2.5, 3),
             (GATE - 4.4, 4.3, 5), (GATE + 4.4, 4.3, 5), (GATE + 10.3, 1.15, 2)]
    for floor, (z, on) in enumerate(((4.75, (1, 4)), (8.35, (3,)))):
        for i, (x, width, n) in enumerate(upper):
            window(m, w, at(x), z, width, 1.35, n, i in on)
        if m.detail:
            w.panel(at(GATE - 1.2), z + .85, .35, .3, "8e8a80", .06)
    g = m.wall((EAST, F + 3.4), (L, F + 3.4))
    for i in range(5):
        window(m, g, at(GATE - 6.4 + 3.2 * i), 1.15, 3.1, 1.35, 4, i == 2)
    window(m, g, at(GATE - 14.5), 1.15, 3.4, 1.2, 3)
    for x in (GATE + 10, EAST + 3):
        g.panel(at(x), .02, 2.2, 2.3, VOID, .05)
    # Shallow curved hood over the middle bay. The sign face stays blank.
    n = 14 if m.detail else 7
    half = 6.8
    def bow(t):
        x = GATE + half * t
        return x, F - .9 * (1 - t * t), 9.72 + .62 * (1 - t * t)
    pts = [bow(-1 + 2 * i / n) for i in range(n + 1)]
    for (a, ya, za), (b, yb, zb) in zip(pts, pts[1:]):
        m.quad((a, ya, za - .02), (b, yb, zb - .02), (b, yb, zb + .5), (a, ya, za + .5), WHITE)
        m.quad((a, ya, za + .5), (b, yb, zb + .5), (b, F, zb + .5), (a, F, za + .5), SHADE)
        m.quad((a, F, za - .02), (b, F, zb - .02), (b, yb, zb - .02), (a, ya, za - .02), SHADE)
    # Rail along the terrace parapet.
    m.beam((LINK - 9, F + .15, 12.35), (L - .2, F + .15, 12.35), .05, STEEL, 4)
    if m.detail:
        for i in range(21):
            x = LINK - 9 + (L - .2 - LINK + 9) * i / 20
            m.beam((x, F + .15, 11.7), (x, F + .15, 12.35), .03, STEEL, 4)
        for x in (GATE - 9, GATE + 9):
            m.box(x, F - .78, 7.0, .5, .3, .42, "6d7376")


def gallery(m, a, b, z, depth, posts, lit=(), rooms=0):
    """One open corridor level: red parapet, posts and the rooms behind."""
    w = m.wall(a, b)
    n = w.length
    w.box(n / 2, z - .3, n, .3, .95, WHITE, out=-.15)
    w.box(n / 2, z + .65, n, .14, .55, RED, out=-.08)
    w.box(n / 2, z + 2.3, n, .16, .42, RED, out=-.1)
    for i in range(posts + 1):
        s = .3 + (n - .6) * i / posts
        w.box(s, z + .3, .5, .5, 3.0, WHITE, out=-.3)
    inner = m.wall(w.xy(0, -depth), w.xy(n, -depth))
    for i in range(rooms):
        s = n * (i + .5) / rooms
        window(m, inner, s, z + .95, n / rooms * .56, 1.45, 4, i in lit)
        if m.detail:
            inner.panel(s + n / rooms * .41, z + .02, .95, 2.15, FRAME, .06)


def main_block(m):
    """The long roofed block. Its top storey shows above the terrace."""
    slab(m, -W + .2, W - .2, FRONT + 1.9, REAR, 0, EAVE - .5, CREAM, top=False, bottom=False)
    for x in (-W + .15, W - .15):                      # end walls
        slab(m, x - .15, x + .15, FRONT, REAR + .05, 0, EAVE - .4, WHITE, top=False, bottom=False)
    slab(m, -W + .2, W - .2, FRONT, FRONT + 1.9, EAVE - .75, EAVE, WHITE, top=False)
    levels = (3.4, 6.9, DECK, 13.75)
    for k, z in enumerate(levels):
        slab(m, -W + .2, W - .2, FRONT + .02, FRONT + 1.9, z - .3, z, SHADE, top=FLOOR)
        # Free front east of the link, beside the hall.
        gallery(m, (-W + .25, FRONT), (EAST, FRONT), z, 1.9, 4, ((1,), (), (2,), (0,))[k], 4)
        if k > 1:
            gallery(m, (LINK, FRONT), (W - .25, FRONT), z, 1.9, 5, ((3,), (1, 4))[k - 2], 5)
    e = m.wall((-W, FRONT + 1.9), (EAST, FRONT + 1.9))
    for i in range(4):
        window(m, e, e.length * (i + .5) / 4, 1.1, 2.7, 1.4, 3)
    for i in range(5):
        m.box(-W + .3 + (EAST + W - .6) * i / 4, FRONT + .3, 0, .5, .5, 3.1, WHITE, top=False, bottom=False)
    # Rear and end faces. No usable photo shows them, so they stay plain.
    r = m.wall((W - .1, REAR), (-W + .1, REAR))
    lit = {(1, 2), (1, 9), (2, 6), (3, 3), (3, 11), (4, 8)}
    for k, z in enumerate((0,) + levels):
        if k:
            r.box(r.length / 2, z - .35, r.length, .5, .95, WHITE, out=.2)
        for i in range(13):
            window(m, r, r.length * (i + .5) / 13, z + 1.0, 2.7, 1.45, 3, (k, i) in lit)
    for i in range(14):
        r.box(.3 + (r.length - .6) * i / 13, 0, .45, .6, EAVE - .5, WHITE, out=.15)
    r.box(r.length / 2, EAVE - .7, r.length, .5, .7, WHITE, out=.1)
    for a, b, on in (((-W, REAR), (-W, FRONT), 2), ((W, FRONT), (W, REAR), 3)):
        w = m.wall(a, b)
        for k, z in enumerate((0,) + levels):
            window(m, w, w.length / 2, z + 1.0, 1.6, 1.35, 2, k == on)


def link(m):
    """Flat-roofed wing between the terrace and the hall."""
    y0, y1 = F + 1.1, FRONT + .1
    slab(m, EAST + .2, LINK - 1.7, y0 + 1.9, y1, DECK, 16.7, CREAM, top=False, bottom=False)
    slab(m, EAST, LINK, y0, y1, 16.2, 17.1, WHITE, top=SHADE)
    slab(m, EAST, EAST + .3, y0, y1, DECK, 16.2, WHITE, top=False, bottom=False)
    slab(m, EAST + .3, LINK - .05, y0 + .05, y1, 13.45, 13.75, SHADE, top=FLOOR)
    for z in (DECK, 13.75):
        gallery(m, (EAST + .25, y0), (LINK, y0), z, 1.9, 2, (1,) if z > 12 else (), 2)
        gallery(m, (LINK, y0), (LINK, y1), z, 1.7, 2, (), 2)
    if m.detail:
        for a, b in (((EAST, y0), (LINK, y0)), ((LINK, y0), (LINK, y1))):
            m.beam((*a, 17.4), (*b, 17.4), .035, STEEL, 4)


def roof(m):
    lift = RIDGE - EAVE
    low = EAVE - .02
    # The front slope stops at the valleys of the cross gable.
    g0, g1 = GATE - HALF, GATE + HALF
    top = (GATE, 0, RIDGE)
    m.quad((-L, -B, EAVE), (g0, -B, EAVE), top, (-L, 0, RIDGE), ROOF)
    m.quad((g1, -B, EAVE), (L, -B, EAVE), (L, 0, RIDGE), top, ROOF)
    m.quad((L, B, EAVE), (-L, B, EAVE), (-L, 0, RIDGE), (L, 0, RIDGE), ROOF)
    # Cross gable, brought just forward of the eave.
    y = -B - .15
    apex = (GATE, y, RIDGE)
    m.quad((g0, y, EAVE), (GATE, y, RIDGE), top, (g0, -B, EAVE), ROOF)
    m.quad((GATE, y, RIDGE), (g1, y, EAVE), (g1, -B, EAVE), top, ROOF)
    m.tri((g0 + .1, y + .02, low), (g1 - .1, y + .02, low), (GATE, y + .02, RIDGE - .08), WHITE)
    for x in (g0, g1):
        m.beam((x, y, EAVE), apex, .11, EDGE, 5 if m.detail else 3)
    # End gables and the undersides of the eaves.
    for x, s in ((-W, -1), (W, 1)):
        p = [(x, -B, low), (x, B, low), (x, 0, RIDGE - .15)]
        m.tri(*(p if s > 0 else p[::-1]), WHITE)
        for v in (-B, B):
            m.beam((s * L, v, EAVE), (s * L, 0, RIDGE), .1, EDGE, 5 if m.detail else 3)
    m.quad((-L, B, low), (L, B, low), (L, -B, low), (-L, -B, low), SHADE)
    m.beam((-L, 0, RIDGE), (L, 0, RIDGE), .12, EDGE, 5 if m.detail else 3)
    m.box(0, -B, EAVE - .24, 2 * L, .22, .26, WHITE)
    m.box(0, B, EAVE - .24, 2 * L, .22, .26, WHITE)


def forecourt(m):
    slab(m, EAST, L + .8, -21.3, F + 3.4, 0, .05, "c9c3b7", bottom=False)
    slab(m, GATE - 2.1, GATE + 2.1, -19.2, -17.6, .05, .2, "b98f8a", bottom=False)
    n = 6 if m.detail else 4
    for i, x in enumerate((GATE + 1.45, GATE, GATE - 1.45)):
        m.column(x, -18.4, .2, .055, 6.9, STEEL, n, upper=.04)
        m.column(x, -18.4, 7.1, .1, .18, "a83a3a", n)
    # Two hanging flags, plain cloth only.
    for x, bands in ((GATE, (("c8323c", 5.95, 6.75), ("f4f2ee", 5.15, 5.95))),
                     (GATE - 1.45, (("ecc62f", 5.0, 6.75),))):
        for tint, z0, z1 in bands:
            p = [(x - .06, -18.4, z0), (x - .5, -18.62, z0 - .18), (x - .5, -18.62, z1 - .3), (x - .06, -18.4, z1)]
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)


def build(m):
    podium(m)
    main_block(m)
    link(m)
    roof(m)
    forecourt(m)
