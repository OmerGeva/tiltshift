"""Two floors of shops and offices behind four cream terracotta bays."""
from art import ashlar, brick, glass, metal, rectangle, warm

PLACE = dict(name="25 Willoughby Street", at=[-73.98784057, 40.69241623], angle=-2.184,
             group="building", detail=60, view=[0, -2, 4.2, 20.1, 56, 24],
             anchor=[0, 0, 9.4], replace=[[0, 0, 4, 4]])

W, D = 8.81, 6.80            # half the surveyed frontage and depth
FACE = -D + .34              # glass plane behind the terracotta
ROOF, COPING, TIP = 7.62, 8.23, 8.46
BAY = (2*W - .56)/4
CREAM, TILE, SHADE = ashlar("dccdae"), ashlar("cebd9c"), "b6a383"
SIDE, BLACK, PANE = brick("9d8470"), metal("292d31"), glass("4d626d")
WHITE = "d8d9d4"


def body(m):
    m.prism([(-W, FACE), (W, FACE), (W, D), (-W, D)], -1, ROOF, SIDE, WHITE)
    # A low coping closes the three party walls.
    for x in (-W+.13, W-.13):
        m.box(x, (FACE+D)/2, ROOF, .26, D-FACE, .24, SIDE, top="b9b2a5", bottom=False)
    m.box(0, D-.13, ROOF, 2*W-.52, .26, .15, SIDE, top="b9b2a5", bottom=False)


def band(m, z, top, tint, depth=.30, cap=None):
    m.box(0, FACE-depth/2, z, 2*W-.04, depth, top-z, tint, top=cap)


def front(m):
    band(m, 3.55, 4.50, TILE, .20)
    band(m, 4.50, 4.66, CREAM, .32)
    band(m, 6.92, COPING-.14, TILE, .20)
    # The front parapet continues behind the terracotta to the roof.
    m.box(0, FACE+.14, ROOF, 2*W-.52, .28, COPING-.14-ROOF, SIDE, bottom=False)
    m.box(0, FACE-.02, COPING-.14, 2*W-.04, .56, .14, CREAM)
    w = m.wall((-W, FACE), (W, FACE))
    for i in range(5):
        s = .28 + i*BAY
        w.box(s, -1, .54, .34, TIP+1, CREAM, .17)
        if m.detail:
            # Paired round mouldings and a small cap on each narrow pier.
            for u in (-.15, .15):
                w.box(s+u, 3.7, .11, .07, 4.45, SHADE, .375)
            w.box(s, 0, .60, .10, .55, SHADE, .39)
            w.box(s, TIP-.24, .60, .10, .14, CREAM, .39)
    for i in range(4):
        c = .28 + (i+.5)*BAY
        upper(m, w, i, c)
        shop(m, w, i, c)


def upper(m, w, i, c):
    """A broad black sash group: one wide light between two narrow ones."""
    width = BAY - .72
    w.panel(c, 4.66, width, 2.26, BLACK, .035)
    parts = ((-width*.355, width*.24), (0, width*.42), (width*.355, width*.24))
    for j, (x, size) in enumerate(parts):
        on = (i, j) in ((0, 1), (2, 0), (2, 1))
        w.panel(c+x, 4.77, size, 1.42, warm("8a806b") if on else PANE, .07)
        w.panel(c+x, 6.27, size, .55, PANE, .07)
    if m.detail:
        # Sunken tile field in the parapet, and joints in the spandrel.
        for z, h in ((7.12, .06), (7.88, .06)):
            w.panel(c, z, width, h, SHADE, .235)
        for x in (-width/2+.03, width/2-.03):
            w.panel(c+x, 7.18, .06, .70, SHADE, .235)
        w.panel(c, 3.98, width, .05, SHADE, .235)


def shop(m, w, i, c):
    width = BAY - .56
    w.panel(c, 0, width, 3.55, BLACK, .035)
    if i == 0:
        # Stair door to the upper floor beside a narrow display.
        w.panel(c-1.05, .12, 1.15, 2.35, glass("38464d"), .07)
        w.panel(c+.70, .55, 1.95, 1.92, warm("87785f"), .07)
        w.panel(c, 2.62, width-.3, .70, PANE, .07)
    else:
        door = .95 if i == 1 else -.95
        w.panel(c+door, .12, 1.05, 2.35, glass("40545d"), .07)
        w.panel(c-door*.68, .55, 1.95, 1.92,
                warm("8d8067") if i in (1, 3) else PANE, .07)
        w.panel(c, 2.62, width-.3, .62, PANE, .07)
    if i == 1:
        # The projecting fascia is left blank.
        w.box(c, 2.92, width+.22, .95, 1.28, metal("30343a"), .83)
        w.panel(c, 3.15, width-.45, .72, "a63a36", 1.34)
    elif i > 1:
        awning(m, w, c, width-.06, "3f5870")


def awning(m, w, c, width, tint):
    a, b = c-width/2, c+width/2
    top, low, out = 3.52, 2.72, 1.12
    p, q = w.pt(a, top, .22), w.pt(b, top, .22)
    r, s = w.pt(b, low, out), w.pt(a, low, out)
    m.quad(s, r, q, p, tint)
    m.quad(p, q, r, s, "2e4256")
    m.quad(w.pt(a, low-.24, out), w.pt(b, low-.24, out), r, s, tint)
    m.quad(s, r, w.pt(b, low-.24, out), w.pt(a, low-.24, out), "2e4256")


def roof(m):
    # Two covered roof lights, a chimney on each party wall and vent pipes.
    for x, y in ((-2.35, 3.55), (4.35, 3.25)):
        m.box(x, y, ROOF, 1.25, 2.70, .23, "c9cac5", top="eeeeea", bottom=False)
    m.box(8.10, .55, ROOF, .72, 1.80, .62, SIDE, top="514b47", bottom=False)
    m.box(-8.12, 3.0, ROOF, .72, .85, .72, brick("8d5b4b"), top="514b47", bottom=False)
    if m.detail:
        for y in (-4.6, -3.0, -1.4, .2, 1.65, 5.3):
            m.quad(*[(*p, ROOF+.03) for p in rectangle(-.05, y, 14.7, .12)], "cbccc7")
        for x, y in ((-3.2, -3.7), (.7, -2.25), (4.5, -2.3), (6.3, -.65)):
            m.column(x, y, ROOF, .10, .48, metal("6b7071"), 8)


def rear(m):
    """The one-storey range in the yard. Its height is an estimate."""
    e, h = W-.18, 4.15
    ring = [(-e, D), (e, D), (e, 23.1), (-.75, 23.1), (-.75, 12.85), (-e, 12.85)]
    m.prism(ring, -1, h, SIDE, "a9a7a0")
    m.box(3.3, 13.7, h, 1.45, 1.7, 1.15, metal("aeb5b4"), top="858d8e", bottom=False)
    m.box(5.2, 13.7, h, 1.45, 1.7, 1.15, metal("aeb5b4"), top="858d8e", bottom=False)
    if m.detail:
        for x in (3.3, 5.2):
            m.column(x, 13.7, h+1.15, .50, .09, "4b5559", 10)
    back = m.wall((W, D), (-W, D))
    for j, s in enumerate((2.5, 6.7, 10.9, 15.1)):
        back.panel(s, 4.85, 1.45, 1.75, BLACK, .04)
        back.panel(s, 4.95, 1.25, 1.55, warm("7f745f") if j == 1 else PANE, .075)
        if m.detail:
            back.box(s, 4.70, 1.65, .16, .14, SHADE, .08)


def build(m):
    body(m)
    front(m)
    roof(m)
    rear(m)
