"""Garware Club House beside Wankhede Stadium, Churchgate, Mumbai."""
from math import cos, pi, sin
from art import glass, metal, pavers, rectangle, silvered, warm, washed

# Plan extents, in metres. A north bar and a south-west wing meet around a light court.
W, E, S, N = -20.95, 21.42, -26.15, 25.34
WING, SOUTH, COURT, BAR = 4.7, -3.66, -1.4, 4.23
LINK = -10.08

PLACE = dict(name="Garware Club House", at=[72.825423351, 18.937700145],
             group="attraction", angle=-3.25, view=[-4, 2, 13, 19.05, 56, 128],
             detail=36, replace=[[W, SOUTH, E, N], [W, S, WING, SOUTH]],
             lot=dict(ground=[[W-1, S-1], [WING+1, S-1], [WING+1, SOUTH-1],
                              [E+1, SOUTH-1], [E+1, N+1], [W-1, N+1]], surface="plaza"))

PLUM = metal("a8485a")
PLUM_EDGE = metal("9a4a35")
CHARCOAL = metal("4b505c")
SEAM = "25272c"
LOUVRE = "35373b"
FIN = "4d4f53"
RENDER = "b9b5ac"
SLAB = "d8d5cc"
DECK = "c9c6bd"
GLASS = glass("3c4b55")
STAIR = glass("59645d")
LIT = warm("a99a78")
FRAME = metal("2d3135")
STEEL = metal("9da2a4")
ACRYLIC = "4c7d6b"
APRON = "8a5147"
LINE = washed("e8e8dc")

TERRACE, EAVES, ROOF = 22.4, 27, 27.75


def fold(m, wall, s0, s1, z0, z1, depth, tint, steps, soffit=PLUM_EDGE):
    """A clad ribbon whose upper and lower edges roll back to the wall."""
    r = depth
    path = [(0, z0)]
    path += [(r*sin(pi*i/(2*steps)), z0+r-r*cos(pi*i/(2*steps))) for i in range(1, steps+1)]
    path += [(r*cos(pi*i/(2*steps)), z1-r+r*sin(pi*i/(2*steps))) for i in range(steps+1)]
    for k, ((a, za), (b, zb)) in enumerate(zip(path, path[1:])):
        m.quad(wall.pt(s0, za, a), wall.pt(s1, za, a), wall.pt(s1, zb, b),
               wall.pt(s0, zb, b), soffit if k < steps else tint)
    for s, flip in ((s0, 1), (s1, 0)):
        ring = [wall.pt(s, z, o) for o, z in path]
        for a, b in zip(ring[1:], ring[2:]):
            m.tri(ring[0], *((b, a) if flip else (a, b)), tint)


def ribbon(m, wall, s0, s1, z0, z1, n, tint, depth=.95):
    """Tall cladding panels divided by recessed dark slots."""
    if not m.detail:
        fold(m, wall, s0, s1, z0, z1, depth, tint, 1)
        for i in range(1, n):
            wall.panel(s0+(s1-s0)*i/n, z0+depth, .42, z1-z0-2*depth, SEAM, depth+.08)
        return
    wall.box((s0+s1)/2, z0+.18, s1-s0-.3, .5, z1-z0-.36, SEAM, .23)
    pitch, gap = (s1-s0)/n, .4
    for i in range(n):
        a, b = s0+i*pitch+(gap/2 if i else 0), s0+(i+1)*pitch-(gap/2 if i < n-1 else 0)
        fold(m, wall, a, b, z0, z1, depth, tint, 3)
        for z in (z0+(z1-z0)*.36, z0+(z1-z0)*.68):
            wall.panel((a+b)/2, z, b-a, .055, SEAM, depth+.025)


def screen(m, wall, s0, s1, z0, z1, out=.1):
    """Dark service louvres with slender uprights."""
    mid, w = (s0+s1)/2, s1-s0
    wall.panel(mid, z0, w, z1-z0, LOUVRE, out)
    if m.detail:
        k = int((z1-z0)/.62)
        for i in range(k):
            wall.panel(mid, z0+(i+.35)*(z1-z0)/k, w, .2, FIN, out+.04)
    n = max(1, round(w/3.5))
    for i in range(n+1):
        wall.panel(s0+.1+(w-.2)*i/n, z0, .14, z1-z0, STEEL, out+.08)


def lobby(m, wall, s0, s1, n, salt):
    """The glazed corner stair. Individual panes are lit, never the whole box."""
    wall.panel((s0+s1)/2, .3, s1-s0, 7.9, STAIR, .12)
    for i in range(n):
        for j, z in enumerate((.55, 3.2, 5.85)):
            if (i*3+j*2+salt) % 5 < 2:
                wall.panel(s0+(s1-s0)*(i+.5)/n, z, (s1-s0)/n-.3, 2.25, LIT, .18)
    for z in (.3, 2.95, 5.6, 8):
        wall.panel((s0+s1)/2, z, s1-s0, .2, FRAME, .25)
    if m.detail:
        for z in (2.15, 4.8, 7.45):
            wall.panel((s0+s1)/2, z, s1-s0, .1, FRAME, .24)
    for i in range(n+1):
        wall.panel(s0+.08+(s1-s0-.16)*i/n, .3, .16, 7.9, FRAME, .27)


def rooms(m, wall, s0, s1, n, floors, salt, width=2.1, height=1.75):
    """Plain rear windows with a sparse, fixed pattern of occupied rooms."""
    pitch = (s1-s0)/n
    for j, z in enumerate(floors):
        if not m.detail:
            wall.panel((s0+s1)/2, z, s1-s0-pitch+width, height, GLASS, .06)
        for i in range(n):
            s, on = s0+pitch*(i+.5), (i*i*3+i*4+j*7+salt) % 11 < 2
            if m.detail or on:
                wall.panel(s, z, width, height, LIT if on else GLASS, .1)
            if m.detail:
                wall.box(s, z+height+.08, width+.3, .5, .14, SLAB, .2)
            elif i:
                wall.panel(s-pitch/2, z, pitch-width, height, RENDER, .1)


def masses(m):
    m.box((W+E)/2, (BAR+N)/2, 0, E-W, N-BAR, TERRACE, RENDER, top=DECK, bottom=False)
    m.box((W+WING)/2, (S+SOUTH)/2, 0, WING-W, SOUTH-S, EAVES, RENDER, top=SLAB, bottom=False)
    m.box((W+LINK)/2, (SOUTH+BAR)/2, 0, LINK-W, BAR-SOUTH, EAVES, RENDER, top=SLAB, bottom=False)
    # Sunken roof of the light court and the slim gallery on its south edge.
    m.box((LINK+E)/2, (COURT+BAR)/2, 0, E-LINK, BAR-COURT, 9.2, RENDER, top=DECK, bottom=False)
    m.box((LINK+E)/2, (SOUTH+COURT)/2, 0, E-LINK, COURT-SOUTH, 13.4, RENDER, top=SLAB, bottom=False)


def front(m):
    north, west = m.wall((E, N), (W, N)), m.wall((W, N), (W, S))
    n, w = north.length, west.length
    # Charcoal elevation toward the stadium.
    ribbon(m, north, 0, n, 8.6, 21.7, 22, CHARCOAL, .8)
    lobby(m, north, n-8.4, n, 4, 1)
    north.panel((n-8.4)/2, .3, n-8.4, 8, CHARCOAL, .08)
    for i in range(7):
        s = 2.6+i*4.45
        north.panel(s, 1, 2.8, 2.5, GLASS, .13)
        north.panel(s, 5, 2.8, 2.1, LIT if i in (1, 4) else GLASS, .13)
    north.box(n/2, 21.9, n, 1, .34, PLUM_EDGE, .4)
    # Plum entrance elevation. One tall fold steps down to a longer one.
    ribbon(m, west, 0, 13.6, 8.6, 21.7, 5, PLUM)
    ribbon(m, west, 13.6, w, 4.75, 17.6, 14, PLUM)
    lobby(m, west, 0, 13.3, 6, 3)
    screen(m, west, 13.6, w, .35, 4.6)
    screen(m, west, 13.6, w, 17.6, EAVES-.1)
    screen(m, west, 0, 13.6, 21.7, EAVES-.1)
    # Entrance under a flat slatted awning.
    west.panel(28.6, .3, 6.4, 3.5, GLASS, .22)
    for s in (26.9, 30.3):
        west.panel(s, .45, 1.35, 2.8, LIT, .28)
    for s in (20.4, 36.8):
        west.box(s, 4.3, .24, 4.6, .32, STEEL, 2.4)
    for i in range(8 if m.detail else 3):
        west.box(28.6, 4.36, 16.2, .26 if m.detail else .7, .16, STEEL,
                 .75+i*(.55 if m.detail else 1.7))
    west.box(28.6, 4.24, 16.8, .28, .42, PLUM_EDGE, 4.75)
    for s in (24.4, 28.6, 32.8):
        m.light(*west.xy(s, 2.4), .5, 4.2, "ffd49a")
    m.light(*west.xy(4, 1.6), .5, 5.4, "ffcf7d")


def rear(m):
    floors = (1.2, 5.1, 9.1, 13, 17)
    south = m.wall((W, S), (WING, S))
    wing = m.wall((WING, S), (WING, SOUTH))
    east = m.wall((E, BAR), (E, N))
    rooms(m, south, .8, south.length-.8, 7, floors, 2)
    rooms(m, wing, 1, wing.length-1, 6, floors, 6)
    rooms(m, east, .7, east.length-.7, 6, floors, 4)
    # The recreation floors look across the inner court through larger glazing.
    gallery = m.wall((WING, SOUTH), (E, SOUTH))
    rooms(m, gallery, .3, gallery.length-.3, 5, (.8, 4.9, 9.2), 1, 2.7, 3)
    # This wall faces the narrow court, so only its upper storeys can be seen.
    inner = m.wall((LINK, BAR), (E, BAR))
    rooms(m, inner, .6, inner.length-.6, 9, (13.9, 17.8), 5)
    screen(m, south, 0, south.length, 21.9, EAVES-.1)
    screen(m, wing, 0, wing.length, 21.9, EAVES-.1)


def terrace(m):
    """Screened rooftop court beneath an open, projecting eaves ring."""
    ring = rectangle((W+E)/2, (BAR+N)/2, E-W, N-BAR)
    x, y = (W+E)/2, (BAR+N)/2
    for wall in m.walls(ring):
        screen(m, wall, 0, wall.length, TERRACE, EAVES-.1, -.12)
    inside = m.walls(rectangle(x, y, E-W-.5, N-BAR-.5))
    for wall in inside:
        m.quad(wall.pt(wall.length, TERRACE), wall.pt(0, TERRACE),
               wall.pt(0, EAVES), wall.pt(wall.length, EAVES), LOUVRE)
    outer, hole = rectangle(x, y+.45, E-W+2.6, N-BAR+2.3), rectangle(x, y, 34.6, 15.4)
    m.cap(outer, ROOF, SLAB, [hole])
    m.sides(outer, EAVES, outer, ROOF, PLUM_EDGE)
    m.sides(hole[::-1], EAVES, hole[::-1], ROOF, SLAB)
    m.cap(outer[::-1], EAVES, PLUM_EDGE, [hole[::-1]])
    # Regulation doubles court, laid along the bar.
    m.box(x, y, TERRACE+.02, 33.6, 14.6, .05, APRON, bottom=False)
    m.box(x, y, TERRACE+.09, 23.77, 10.97, .04, ACRYLIC, bottom=False)
    z, t = TERRACE+.16, .16

    def line(cx, cy, w, d):
        m.quad(*[(*p, z) for p in rectangle(cx, cy, w, d)], LINE)
    for v in (-5.4, 5.4):
        line(x, y+v, 23.77, t)
    for u in (-11.8, 11.8):
        line(x+u, y, t, 10.8)
    if m.detail:
        for v in (-4.11, 4.11):
            line(x, y+v, 23.5, t)
        for u in (-6.4, 6.4):
            line(x+u, y, t, 8.1)
        line(x, y, 12.7, t)
    m.box(x, y, TERRACE+.13, .07, 11.6, .95, FRAME)
    for u in (-13, 13):
        for v in (-6.6, 6.6):
            m.beam((x+u, y+v, TERRACE), (x+u, y+v, EAVES), .09, STEEL, 4)
            m.light(x+u*.55, y+v*.5, TERRACE+.3, 5.2, "dfe7e2")


def wing_roof(m):
    # The west eaves continue south from the court enclosure.
    # One outline, meeting the court canopy without a second coplanar roof.
    west, join = W-1.3, (BAR+N)/2+.45-(N-BAR+2.3)/2
    ring = [(west, S-.8), (WING+.8, S-.8), (WING+.8, SOUTH+.5), (LINK+.4, SOUTH+.5),
            (LINK+.4, join), (west, join)]
    m.prism(ring, EAVES, ROOF, PLUM_EDGE, SLAB)
    m.cap(ring[::-1], EAVES, PLUM_EDGE)
    # Lift head, cooling plant and solar collectors, kept low behind the eaves.
    m.box(-6.2, -7.3, ROOF, 6.8, 4.6, 1.35, RENDER, top=SLAB, bottom=False)
    for i in range(3):
        m.box(-15.6+i*3.1, -7.4, ROOF, 2.3, 3.2, 1.1, STEEL, top="70767a", bottom=False)
        if m.detail:
            m.column(-15.6+i*3.1, -7.4, ROOF+1.1, .82, .14, FRAME, 10)
    for i in range(4):
        for j in range(4 if m.detail else 1):
            cx = -8.1 if not m.detail else -15.6+j*5
            w = 19.4 if not m.detail else 4.4
            y = -23.3+i*3.1
            a, b = ROOF+.18, ROOF+.82
            m.quad((cx-w/2, y-.95, a), (cx+w/2, y-.95, a), (cx+w/2, y+.95, b), (cx-w/2, y+.95, b),
                   silvered("35485c"))
            if m.detail:
                m.quad((cx+w/2, y+.95, ROOF), (cx-w/2, y+.95, ROOF), (cx-w/2, y+.95, b), (cx+w/2, y+.95, b), STEEL)


def build(m):
    points = PLACE["lot"]["ground"]
    m.cap([tuple(p) for p in points], .04, pavers("aaa69b"))
    masses(m)
    front(m)
    rear(m)
    terrace(m)
    wing_roof(m)
