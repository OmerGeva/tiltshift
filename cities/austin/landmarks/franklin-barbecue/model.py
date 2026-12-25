"""Franklin Barbecue · Austin, Texas.

A low block dining room on East 11th Street, a long lean-to porch beside
Branch Street and a timber smokehouse raised on posts at the back.
"""
from math import cos, exp, pi, sin, sqrt
from art import edges, glass, metal, pavers, rectangle, scale, standing_seam, warm

PLACE = {'name': 'Franklin Barbecue',
 'at': [-97.73126223, 30.27017622],
 'angle': -23.23,
 'group': 'attraction',
 'order': 32,
 'view': [-1.5, -2.6, 2.2, 20.3, 56, 70],
 'detail': 67,
 'replace': [[0.22, -0.82, 3, 3]],
 'anchor': [0, -15, 8.3],
 'clear': [[0.1, -16, 19, 5]]}

TEAL = "35b3ad"
WHITE = "f0ede4"
BLACK = metal("2b3032")
RUST = metal("7d5548")
PANE = glass("2b383b")
GLOW = warm("6a5a45")
SPLIT = 2.6     # change from teal to white paint
DECK = 1.18
LOFT = 1.5      # underside of the smokehouse


def two_tone(m, ring, low, top):
    """Teal below and white above. The upper edge may follow a pitch."""
    for a, b in edges(ring):
        m.quad((*a, low), (*b, low), (*b, SPLIT), (*a, SPLIT), TEAL)
        m.quad((*a, SPLIT), (*b, SPLIT), (*b, top(b)), (*a, top(a)), WHITE)


def slab(m, ring, level, thick, roof, trim):
    """Flat or single-pitch roof on a convex outline."""
    up = [(*p, level(p)) for p in ring]
    down = [(*p, level(p)-thick) for p in ring]
    for i in range(1, len(ring)-1):
        m.tri(up[0], up[i], up[i+1], roof)
        m.tri(down[0], down[i+1], down[i], trim)
    for (a, b), (c, d) in zip(edges(down), edges(up)):
        m.quad(a, b, d, c, trim)


def railing(m, a, b, za, zb, h=1.02):
    """Black steel guard that can follow a stair."""
    m.beam((*a, za+h), (*b, zb+h), .045, BLACK, 4)
    n = max(1, round(sqrt((a[0]-b[0])**2+(a[1]-b[1])**2+(za-zb)**2)/.36)) if m.detail else 1
    if m.detail:
        m.beam((*a, za+.14), (*b, zb+.14), .03, BLACK, 4)
    for i in range(n+1):
        t = i/n
        x, y, z = a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]), za+t*(zb-za)
        m.box(x, y, z, .045, .045, h, BLACK, top=False, bottom=False)


def sign(m):
    """Unlettered kidney-shaped board between two pipes on a corner pole."""
    x, y = -1.05, -16.45
    m.column(x, y, .4, .1, 6.72, RUST, 8)
    for z in (5.02, 6.95):
        m.beam((x, y, z), (x, y-3.2, z), .06, RUST, 6)
    for s in (.82, 2.5):
        m.box(x, y-s, 5.02, .07, .07, 1.93, BLACK)
    n = 20 if m.detail else 12
    def at(i):
        t = -cos(pi*i/n)
        k = sqrt(max(0, 1-t*t))
        high = 6.05+k*(.73-.12*t)-.27*exp(-((t-.12)/.36)**2)
        return y-1.68+1.38*t, 6.05-k*(.62-.12*t), high
    face, rim = metal("343a3b"), metal("232829")
    for i in range(n):
        (a, l, h), (b, q, r) = at(i), at(i+1)
        if a < b:
            (a, l, h), (b, q, r) = (b, q, r), (a, l, h)
        w, e = x-.085, x+.085
        m.quad((w, a, l), (w, b, q), (w, b, r), (w, a, h), face)
        m.quad((e, b, q), (e, a, l), (e, a, h), (e, b, r), face)
        m.quad((w, a, h), (w, b, r), (e, b, r), (e, a, h), rim)
        m.quad((e, a, l), (e, b, q), (w, b, q), (w, a, l), rim)
    m.light(x-1, y-1.7, 5.3, 2.6, "ffd7a0")


def dining_room(m):
    plan = [(-.7, -15.9), (8.07, -15.9), (7.9, 3.1), (-.7, 3.1)]
    two_tone(m, plan, -2.2, lambda p: 4.3)
    slab(m, [(-.95, -16.3), (8.32, -16.3), (8.15, 3.12), (-.95, 3.12)],
         lambda p: 4.65, .36, "dfe0db", TEAL)
    south, east, _, west = m.walls(plan)
    # Corner door, then the wide openings behind the porch.
    west.panel(17.6, DECK, 1.02, 2.12, TEAL, .05)
    west.panel(17.6, DECK+1.02, .72, .94, GLOW, .08)
    for s, w, paint in ((14.4, 2.7, PANE), (10.9, 2.7, GLOW), (7.3, 2.5, PANE), (3.7, 2.5, PANE)):
        west.panel(s, DECK+.75, w, 1.62, BLACK, .05)
        for k in (-1, 1):
            west.panel(s+k*w/4, DECK+.83, w/2-.13, 1.46, paint, .08)
    south.panel(5.2, 1.97, 1.72, 1.42, TEAL, .05)
    south.panel(5.2, 2.07, 1.5, 1.22, PANE, .08)
    for s in (5.5, 12.4):
        east.panel(s, 2.35, 1.3, .92, BLACK, .05)
        east.panel(s, 2.42, 1.16, .78, PANE, .08)
    # Condensers sit along the porch side of the roof.
    for x, y, w, d, h in ((.5, -13.2, .5, 1.05, .9), (.7, -9.9, 1.05, 1.05, 1.3), (.5, -6.6, .5, 1, .8)):
        m.box(x, y, 4.65, w, d, h, "c9ccc6", top="aeb3ae", bottom=False)
        if m.detail:
            m.quad((x-w/2-.03, y+d*.42, 4.8), (x-w/2-.03, y-d*.42, 4.8),
                   (x-w/2-.03, y-d*.42, 4.5+h), (x-w/2-.03, y+d*.42, 4.5+h), metal("68736f"))
    m.column(4.6, -4.2, 4.65, .3, .62, metal("b9bdb8"), 8)


def porch(m):
    concrete = "bdb6a8"
    m.box(-4, -12.5, -1.2, 6.6, 6.9, 1.2+DECK, concrete, top=pavers("cfc8ba"), bottom=False)
    m.box(-2.55, -3.32, -1.2, 3.7, 11.44, 1.2+DECK, TEAL, top=concrete, bottom=False)
    for i in range(3):
        m.box(-7.47-i*.34, -11.2, -.7, .36, 2, .7+DECK-.21*(i+1), concrete, bottom=False)
    # Corrugated single pitch, falling toward Branch Street.
    level = lambda p: 3.5+(p[0]+7.6)*.083
    slab(m, rectangle(-4.15, -6.95, 6.9, 18.7), level, .13, standing_seam("bcc3c3"), "e4e4de")
    m.box(-7.3, -6.95, 3.1, .13, 18.4, .27, BLACK)
    for y in (-16, -12.4, -8.7, -5, -1.4, 2.1):
        m.box(-7.3, y, -.6, .13, .13, 3.8, BLACK, top=False, bottom=False)
    m.box(-4.1, -16, 3.3, 6.4, .13, .22, BLACK)
    m.box(-3.6, -16, .5, .13, .13, 3, BLACK, top=False, bottom=False)
    # Guards beside the corner steps and raised patio.
    railing(m, (-7.2, -15.9), (-7.2, -12.25), DECK, DECK)
    railing(m, (-7.2, -10.15), (-7.2, -9.1), DECK, DECK)
    railing(m, (-7.2, -9.1), (-4.4, -9.1), DECK, DECK)
    railing(m, (-4.35, -9), (-4.35, 2.3), DECK, DECK)
    for y in (-12.25, -10.15):
        railing(m, (-7.2, y), (-8.3, y), DECK, .5)
    if m.detail:
        for y in (-5.1, 2.35):   # white downspouts
            m.beam((-7.6, y, 3.36), (-7.42, y, 2.75), .055, "eeeeea", 5)
            m.beam((-7.42, y, 2.75), (-7.42, y, -.3), .055, "eeeeea", 5)
    # Red stair to the smokehouse.
    n = 8 if m.detail else 4
    for i in range(n):
        m.box(-5.75, -1.875+(i+.5)*4.4/n, -.7, 1.5, 4.4/n, .7+.02+(i+1)*(LOFT+.1)/n, "c5432f",
              top="d4553b", bottom=False)
    for x in (-6.55, -4.95):
        railing(m, (x, -1.8), (x, 2.75), .1, LOFT+.1)
    for y in (-13.5, -6, 0):
        m.light(-5.4, y, 1.85, 1.75, "ffce93", True)


def smokehouse(m):
    ring = [(-7.13, 3.15), (7.85, 3.15), (8.05, 15.9),
            (5.41, 15.48), (-1.29, 14.43), (-7.27, 12.78)]
    level = lambda p: 4.55+(p[0]+7.2)*.065
    two_tone(m, ring, LOFT, lambda p: level(p)-.1)
    m.cap(ring[::-1], LOFT, "4b4a45")
    slab(m, scale(ring, 1.035, .3, 9.2), level, .24, "c9cecd", WHITE)
    # Storage under the loft, with an open bay facing Branch Street.
    m.prism([(-2.6, 3.2), (7.7, 3.2), (7.85, 14.9), (-2.6, 13.3)], -1.6, LOFT, TEAL, False)
    for y in (3.6, 8, 12.3):
        m.box(-6.75, y, -1, .18, .18, 1+LOFT, BLACK, top=False, bottom=False)
        if y > 4:
            m.beam((-6.75, y, -.35), (-6.75, y-1.45, LOFT), .075, BLACK, 5)
    # Grouped dark screens leave a solid corner toward the porch.
    west = m.wall(ring[-1], ring[0])
    west.panel(4.1, 2.42, 5.9, 1.75, BLACK, .05)
    for i in range(5):
        west.panel(4.1+(i-2)*1.16, 2.52, 1.02, 1.55, GLOW if i == 3 else PANE, .09)
    north = m.wall(ring[-2], ring[-1])
    north.panel(3.1, 2.42, 3.6, 1.75, BLACK, .05)
    for i in range(3):
        north.panel(3.1+(i-1)*1.16, 2.52, 1.02, 1.55, PANE, .09)
    clerestory(m, level)
    # Five short flues by Branch Street and two slender ones farther back.
    for y in (11.5, 10.6, 8.7, 7.8, 5.8):
        flue(m, -4.6, y, level((-4.6, y)), .24, 1.25)
    for x, y in ((5, 5.6), (6.3, 4.6)):
        flue(m, x, y, level((x, y)), .12, 7.2-level((x, y)))


def flue(m, x, y, z, r, h):
    m.column(x, y, z-.05, r+.1, .2, "b9583d", 8)
    m.column(x, y, z+.1, r, h-.1, metal("34383a"), 10 if m.detail else 6, cap="17191a")


def clerestory(m, level):
    """High screened side to the west, falling back into the main roof."""
    x0, x1, y0, y1 = -.9, 3.9, 6, 11
    a, b = level((x0, 0)), level((x1, 0))
    top, low = 6.45, b+.22
    m.quad((x0, y1, a), (x0, y0, a), (x0, y0, top), (x0, y1, top), WHITE)
    m.quad((x0, y0, a), (x1, y0, b), (x1, y0, low), (x0, y0, top), WHITE)
    m.quad((x1, y1, b), (x0, y1, a), (x0, y1, top), (x1, y1, low), WHITE)
    m.quad((x1, y0, b), (x1, y1, b), (x1, y1, low), (x1, y0, low), WHITE)
    k = (low-top)/(x1-x0)
    slab(m, rectangle((x0+x1)/2-.2, (y0+y1)/2, x1-x0+.75, y1-y0+.5),
         lambda p: top+.16+(p[0]-x0)*k, .18, "d3d7d6", WHITE)
    w = m.wall((x0, y1), (x0, y0))
    w.panel(2.5, a+.5, 4.5, .78, BLACK, .04)
    for i in range(4):
        w.panel(2.5+(i-1.5)*1.1, a+.57, .98, .64, PANE, .08)


def build(m):
    dining_room(m)
    porch(m)
    smokehouse(m)
    sign(m)
