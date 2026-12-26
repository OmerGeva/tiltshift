"""515 Folsom Street, a 1918 loft with its west corner rebuilt after 2014.

Local metres. -Y faces Folsom Street and +X runs southwest to the parking lot.
Z is laser NAVD88 height less BASE. The map's coarse ground is about 1.7 m high
at the centre, so BASE is chosen to seat the Folsom Street doors on its sidewalk.
See source.json for measurements and estimates.
"""
from art import edges, glass, metal, window

BASE = 14.8


def h(navd):
    """Local height. Keep edges out of -.1 to .1, which the map drops to its ground."""
    return navd-BASE


LOW = -3.5
ROOF, RIM, CORNICE, ATTIC = h(26.25), h(27.1), h(26.85), h(27.9)

LEFT, WING = -13.2, 4.75               # three-bay wing
SLOT = -11.6                           # recessed bay between the wings
RIGHT, WEST = 8.95, 16.75              # rebuilt corner
FRONT, SHOULDER = -13.9, -10.9
EAST, NOTCH, REAR = -17.05, -3.7, 14.3

SHELL = [(LEFT, FRONT), (WING, FRONT), (WING, SLOT), (RIGHT, SLOT), (RIGHT, FRONT),
         (WEST, FRONT), (WEST, REAR), (EAST, REAR), (EAST, NOTCH), (LEFT, NOTCH)]

PLACE = dict(name="515 Folsom Street", at=[-122.3947247, 37.7867811], angle=224.8,
             group="building", order=96, view=[1, -3, 5, 19.4, 57, 128], detail=60,
             anchor=[0, 0, 17],
             replace=[[(-17.3, -14.5), (17.2, -14.5), (17.2, 14.6), (-17.3, 14.6)]])

CREAM, WHITE, OLIVE = "d8d2c3", "eeeae0", "9a8a66"
TAN, BOARD, ROOFING = "b08a5c", "d3cbb9", "dcdad2"
STEEL, AWNING = metal("2c2e30"), "2f3236"
PANE, ROOM = glass("4d5f68"), window("dcc08d")
DUCT, UNIT = metal("aeb2b1"), metal("8f9696")

# Openings on the plain walls: centre, sill, width, height, lit.
BACK = [(-14.45, 2.2), (-10.45, 3.2), (-5.45, 3.2), (-.45, 3.2), (4.6, 3.1), (9.4, 2.8), (13.9, 2.4)]
FLOORS = [(h(15.2), 2.8), (h(19.4), 2.65), (h(23.3), 2.2)]


def build(m):
    shell(m)
    left_wing(m)
    slot(m)
    corner(m)
    plain_walls(m)
    roof(m)


def sash(m, wall, s, z, w, height, on=False, cols=4, rows=3, out=.05):
    """Dark steel window. Lit rooms fill only part of the opening."""
    wall.panel(s, z, w, height, PANE, out)
    if on:
        part = max(1, cols//2)/cols
        wall.panel(s-w*(1-part)/2, z+height/rows, w*part, height*(rows-1)/rows, ROOM, out+.03)
    if m.detail:
        for i in range(cols+1):
            wall.panel(s+w*(i/cols-.5), z, .09, height, STEEL, out+.06)
        for j in range(rows+1):
            wall.panel(s, z+height*j/rows-.045, w, .09, STEEL, out+.06)


def shield(m, wall, s, z, w, height, tint, out):
    """Small blank shield, square on top and pointed below."""
    a, b = s-w/2, s+w/2
    m.quad(wall.pt(a, z+w*.5, out), wall.pt(b, z+w*.5, out),
           wall.pt(b, z+height, out), wall.pt(a, z+height, out), tint)
    m.tri(wall.pt(a, z+w*.5, out), wall.pt(s, z, out), wall.pt(b, z+w*.5, out), tint)


def pilaster(m, wall, s, w=.95, depth=.3):
    wall.box(s, LOW, w, depth, CORNICE-.3-LOW, WHITE, depth/2)
    wall.panel(s, 1.25, w*.6, CORNICE-2.7, OLIVE, depth+.03)
    if m.detail:
        wall.box(s, LOW, w+.12, .16, 1.0-LOW, CREAM, depth+.08)       # plinth
        shield(m, wall, s, CORNICE-2.2, w*.92, 1.75, WHITE, depth+.06)
        shield(m, wall, s, CORNICE-1.9, w*.56, 1.35, OLIVE, depth+.09)
        wall.box(s, CORNICE-.42, .3, .28, .3, OLIVE, depth+.14)       # bracket


def spandrel(m, wall, s, z, w):
    wall.box(s, z, w, .16, .95, WHITE, .08)
    wall.panel(s, z+.16, w-.2, .63, OLIVE, .19)
    if m.detail:
        for k in ((-.27, .27) if w > 2 else (0,)):
            shield(m, wall, s+k*w, z+.26, .24, .43, WHITE, .22)


def cap(m, runs):
    """Olive cornice over a white soffit course. Runs are (a, b, wrap at a, wrap at b)."""
    for a, b, first, last in runs:
        wall = m.wall(a, b)
        for z, height, out, tint in ((CORNICE-.36, .2, .72, WHITE), (CORNICE-.16, .3, .85, OLIVE)):
            u, v = -out*first, wall.length+out*last
            wall.box((u+v)/2, z, v-u, out, height, tint, out/2)


def attic(m, wall, a, b, marks, z=None):
    """Panelled parapet above the cornice, set back from its edge."""
    s, w = (a+b)/2, b-a
    top = ATTIC if z is None else z
    wall.box(s, ROOF, w, .3, top-ROOF, OLIVE, -.15)
    wall.box(s, top, w+.1, .42, .12, WHITE, -.15)
    if m.detail:
        wall.panel(s, CORNICE+.16, w, .1, WHITE, .02)
        for k in marks:
            wall.panel(k, CORNICE+.16, .55, top-CORNICE-.16, WHITE, .03)
            shield(m, wall, k, CORNICE+.3, .28, .55, OLIVE, .06)


def shell(m):
    m.prism(SHELL, LOW, ROOF, CREAM, cap=ROOFING)
    # Plain parapets everywhere except the two street wings.
    t = .3
    m.box(WEST-t/2, (SHOULDER+REAR)/2, ROOF, t, REAR-SHOULDER, RIM-ROOF, BOARD, bottom=False)
    m.box((EAST+WEST)/2-t/2, REAR-t/2, ROOF, WEST-EAST-t, t, RIM-ROOF, BOARD, bottom=False)
    m.box(EAST+t/2, 7.05, ROOF, t, REAR-t+.2, RIM-ROOF, BOARD, bottom=False)
    m.box(LEFT+t/2, (FRONT+NOTCH-.3)/2, ROOF, t, NOTCH-FRONT-.3, RIM-ROOF, BOARD, bottom=False)
    m.box((WING+RIGHT)/2, SLOT+t/2, ROOF, RIGHT-WING, t, h(27.3)-ROOF, TAN, bottom=False)


def left_wing(m):
    wall = m.wall((LEFT, FRONT), (WING, FRONT))
    def at(x): return x-LEFT
    for x in (-12.65, -8.1, -2.95, 1.65):
        pilaster(m, wall, at(x))
    bays = [(-10.35, 2.9), (-5.5, 3.8), (-.65, 3.3)]
    for i, (x, w) in enumerate(bays):
        s = at(x)
        sash(m, wall, s, h(23.1), w, 2.75, i == 2, 4, 5)
        spandrel(m, wall, s, h(22.0), w+.25)
        sash(m, wall, s, h(19.35), w, 2.55, i == 0, 3, 2)
        spandrel(m, wall, s, h(18.15), w+.25)
        if i == 1:                      # drive-in door below an awning
            wall.panel(s, h(13.4), w, 4.5, metal("85796a"), .05)
            if m.detail:
                for k in range(8):
                    wall.panel(s, h(14.0)+k*.47, w, .05, "675d50", .08)
                wall.panel(s-w*.32, h(13.45), .95, 2.15, metal("776c5e"), .1)
            awning(m, wall, s, h(16.75), w+.15, 1.35, 1.35)
        else:
            sash(m, wall, s, h(15.0), w, 2.95, i == 2, 3, 3)
            wall.box(s, LOW, w+.2, .18, h(14.95)-LOW, CREAM, .09)
    cap(m, [((LEFT, FRONT), (WING, FRONT), .55, 1), ((WING, FRONT), (WING, SLOT), 0, 0)])
    attic(m, wall, at(-8.55), at(WING), [at(-8.25), at(-2.95), at(1.65), at(WING)-.3])
    attic(m, wall, .05, at(-8.55), [], h(27.15))
    back = m.wall((WING, FRONT), (WING, SLOT+.3))
    attic(m, back, .3, back.length, [.55])


def awning(m, wall, s, z, w, height, reach):
    """Closed, sloping canvas hood. Blank, like the original."""
    a, b = s-w/2, s+w/2
    top, low = z+height, z
    p = [wall.pt(a, top, .08), wall.pt(b, top, .08), wall.pt(b, low, reach), wall.pt(a, low, reach)]
    m.quad(p[3], p[2], p[1], p[0], AWNING)
    m.tri(wall.pt(a, low, .08), p[3], p[0], AWNING)
    m.tri(p[2], wall.pt(b, low, .08), p[1], AWNING)
    m.quad(wall.pt(a, low, .08), wall.pt(b, low, .08), p[2], p[3], AWNING)


def slot(m):
    """The tan recessed bay with one window and awning on every floor."""
    wall = m.wall((WING, SLOT), (RIGHT, SLOT))
    s, w = 1.65, 2.0
    wall.panel(wall.length/2, LOW, wall.length, h(27.3)-LOW, TAN, .025)
    for i, (z, height) in enumerate([(h(14.6), 3.0), (h(19.35), 2.4), (h(23.2), 2.1)]):
        sash(m, wall, s, z, w, height, i == 1, 2, 2 if i else 3, .06)
        wall.box(s, z-.18, w+.2, .2, .18, WHITE, .1)
        awning(m, wall, s+.25, z+height-.35, 3.0, 1.2, 1.15)


def corner(m):
    """The rebuilt corner with the lobby, one bay deep along the lot."""
    ring = [(RIGHT, FRONT), (WEST, FRONT), (WEST, SHOULDER), (RIGHT, SHOULDER)]
    wall, side = m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2])
    n = wall.length
    for s in (.75, n-.65):
        pilaster(m, wall, s, 1.0)
    s, w = n/2+.05, 4.55
    sash(m, wall, s, h(23.1), w, 2.75, True, 6, 5)
    spandrel(m, wall, s, h(22.0), w+.25)
    sash(m, wall, s, h(19.35), w, 2.55, False, 4, 2)
    spandrel(m, wall, s, h(18.15), w+.25)
    # Lobby: transom, glass sidelights and a stone portal.
    wall.panel(s, h(13.9), w, 4.15, PANE, .05)
    if m.detail:
        for k in range(5):
            wall.panel(s+w*(k/4-.5), h(16.7), .09, 1.35, STEEL, .11)
        for k in (-.5, .5):
            wall.panel(s+k*w, h(13.9), .09, 2.8, STEEL, .11)
        wall.panel(s, h(16.65), w, .12, STEEL, .11)
    for k in (-1, 1):
        wall.box(s+k*1.15, LOW, .42, .5, h(16.6)-LOW, WHITE, .25)
    wall.box(s, h(16.2), 2.72, .5, .42, WHITE, .25)
    wall.panel(s, h(13.9), 1.86, 2.3, window("e0b77c"), .09)
    if m.detail:
        wall.panel(s, h(13.9), .08, 2.3, STEEL, .13)
    # Blank panels between two pilasters on the parking side.
    for q in (.4, side.length-.35):
        pilaster(m, side, q, .7, .2)
    q, w = side.length/2+.02, 1.55
    for z in (h(18.15), h(22.0)):
        spandrel(m, side, q, z, w)
    cap(m, [(ring[0], ring[1], 1, 1), (ring[1], ring[2], 0, .3), ((RIGHT, SLOT), ring[0], 0, 0)])
    attic(m, wall, .02, n, [.75, n-.35])
    attic(m, side, .3, side.length, [.6, side.length-.35])
    attic(m, m.wall((RIGHT, SLOT+.3), (RIGHT, FRONT)), 0, 2.3, [])


def plain_walls(m):
    west = m.wall((WEST, SHOULDER), (WEST, REAR))
    west.panel(west.length/2, LOW, west.length, RIM-LOW, BOARD, .02)
    for z, height, on in ((h(19.0), 2.2, False), (h(22.95), 2.1, True)):
        sash(m, west, 9.85, z, 1.0, height, on, 1, 3)
    if m.detail:
        # Board marks in the old concrete, and conduit from the meter box.
        for z in (h(16.4), h(18.7), h(20.6), h(22.4), h(24.4), h(25.9)):
            west.panel(15.0, z, 20.0, .05, "bdb5a3", .04)
        west.box(4.9, h(15.2), .5, .3, .8, UNIT, .15)
        west.box(13.4, h(16.9), 7.5, .1, .1, UNIT, .06)
    back = m.wall((WEST, REAR), (EAST, REAR))
    for i, (x, w) in enumerate(BACK):
        for f, (z, height) in enumerate(FLOORS):
            sash(m, back, WEST-x, z, w, height, (i*3+f*5) % 8 == 1, 4, 3)
    east = m.wall((EAST, REAR), (EAST, NOTCH))
    for i, y in enumerate((11.5, 7.9)):
        for f, (z, height) in enumerate(FLOORS[1:]):
            sash(m, east, REAR-y, z, 2.2, height, i == f == 1, 4, 3)


def roof(m):
    # Stair and lift head in the northeast notch, with a low ridge.
    x0, x1, y0, y1 = EAST+.02, -12.65, NOTCH+.02, -.2
    ridge, eave, low = h(30.0), h(29.6), h(29.2)
    r = -15.6
    m.quad((x0, y0, ROOF), (x1, y0, ROOF), (x1, y0, low), (x0, y0, eave), CREAM)
    m.tri((x0, y0, eave), (x1, y0, low), (r, y0, ridge), CREAM)
    m.quad((x1, y1, ROOF), (x0, y1, ROOF), (x0, y1, eave), (x1, y1, low), CREAM)
    m.tri((x1, y1, low), (x0, y1, eave), (r, y1, ridge), CREAM)
    m.quad((x1, y0, ROOF), (x1, y1, ROOF), (x1, y1, low), (x1, y0, low), CREAM)
    m.quad((x0, y1, ROOF), (x0, y0, ROOF), (x0, y0, eave), (x0, y1, eave), CREAM)
    m.quad((x0, y0, eave), (r, y0, ridge), (r, y1, ridge), (x0, y1, eave), ROOFING)
    m.quad((r, y0, ridge), (x1, y0, low), (x1, y1, low), (r, y1, ridge), ROOFING)
    # Wedge-shaped stair roof beside the parking lot, tall toward the street.
    a, b, c, d = 13.4, WEST-.32, -7.2, -1.9
    hi, lo = h(29.8), h(26.65)
    m.quad((a, c, ROOF), (b, c, ROOF), (b, c, hi), (a, c, hi), CREAM)
    m.quad((a, c, hi), (b, c, hi), (b, d, lo), (a, d, lo), ROOFING)
    for x, flip in ((a, True), (b, False)):
        p = [(x, c, ROOF), (x, d, ROOF), (x, d, lo), (x, c, hi)]
        m.quad(*(p[::-1] if flip else p), CREAM)
    m.quad((b, d, ROOF), (a, d, ROOF), (a, d, lo), (b, d, lo), CREAM)
    if m.detail:
        m.wall((a, c), (b, c)).panel(1.5, h(27.45), 1.9, 1.3, PANE, .04)
    m.box((12.4+WEST-.3)/2, (-10.4-7.22)/2, ROOF, WEST-.3-12.4, 3.16, h(27.2)-ROOF, CREAM,
          top=ROOFING, bottom=False)
    # Two rows of small sloping skylights.
    for x, spots in ((7.05, range(-5, 9, 2)), (-6.95, (-5, -3, -1, 3, 5, 7))):
        for y in spots:
            skylight(m, x, y)
    # Air handlers and ducts behind the northeast stair.
    m.box(-12.4, 9.6, ROOF+.35, 2.7, 2.2, h(28.4)-ROOF-.35, UNIT, top=DUCT, bottom=False)
    m.box(-9.3, 9.8, ROOF+.35, 3.3, 2.5, h(28.85)-ROOF-.35, UNIT, top=DUCT, bottom=False)
    m.box(-10.6, 6.0, ROOF, 3.0, 1.0, h(27.4)-ROOF, DUCT, bottom=False)
    m.box(-4.7, 7.1, ROOF, 2.3, 1.2, h(27.2)-ROOF, UNIT, top=DUCT, bottom=False)
    m.box(11.6, 3.2, ROOF, 1.4, 1.9, h(27.2)-ROOF, UNIT, top=DUCT, bottom=False)
    if m.detail:
        m.box(-11.4, 7.45, ROOF+.35, 7.2, .5, .5, DUCT)
        m.box(-9.6, 6.85, ROOF+.35, .5, .7, .5, DUCT)
        m.box(14.2, 3.6, ROOF+.35, 3.8, .35, .3, DUCT)
        for x, y, z in ((-12.4, 9.6, h(28.4)), (-10.1, 9.8, h(28.85)), (-8.5, 9.8, h(28.85))):
            m.column(x, y, z, .5, .1, "4b5051", 10)
        m.box(-1.0, 3.2, ROOF+.02, .14, 13, .1, "b3b1a9")
        m.column(-2.1, 1.0, ROOF, .22, .7, DUCT, 8)


def skylight(m, x, y):
    a, b, c, d = x-.5, x+.5, y-.7, y+.7
    z, t = ROOF, ROOF+.55
    m.quad((a, c, z), (b, c, z), (b, c, z+.2), (a, c, t), WHITE)
    m.quad((b, d, z), (a, d, z), (a, d, t), (b, d, z+.2), WHITE)
    m.quad((a, d, z), (a, c, z), (a, c, t), (a, d, t), WHITE)
    m.quad((b, c, z), (b, d, z), (b, d, z+.2), (b, c, z+.2), WHITE)
    m.quad((a, c, t), (b, c, z+.2), (b, d, z+.2), (a, d, t), PANE)
