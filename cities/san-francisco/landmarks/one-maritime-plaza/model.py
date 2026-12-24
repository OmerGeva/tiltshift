"""One Maritime Plaza. A braced frame on a raised plaza. Metres, see source.json.

+X runs north along the long side and +Y west. Zero is the street. The tower,
its deck, the roof and the plant enclosure follow lidar. The bracing count
follows photos: four bays by four tiers on the long sides, two by four on the
short ones, each tier six storeys tall.
"""
from math import hypot, tau
from art import ceramic, curtain, glass, metal, rectangle, warm

PLACE = {'name': 'One Maritime Plaza',
 'at': [-122.3992396, 37.79562466],
 'angle': 99.239,
 'group': 'building',
 'order': 91,
 'view': [-1.3, -0.3, 56, 17.72, 57, 116],
 'detail': 54,
 'replace': [[[36.61, -19.17], [36.98, 19.37], [-36.98, 19.37], [-36.54, -19.37]]]}

CX, CY, LONG, SHORT = -1.3, -0.35, 65.0, 33.9
DECK, SOFFIT, FIRST, TIER, ROOF = 7.3, 13.4, 14.05, 23.55, 115.85
LAST = FIRST+4*TIER
SITE = [(36.0, -19.17), (36.98, 19.37), (-36.98, 19.37), (-36.54, -19.37)]

FRAME = ceramic('8d8173')
SHADE = ceramic('70665b')
DARK = metal('37312d')
SLAT = metal('5e5248')
PANES = curtain('3b352f')
SPANDREL = ceramic('5a5047')
STOREY = 4.07  # the spacing of the curtain material's own window rows
STONE = 'c9c1b4'
WALL = 'b3aa9d'
ROOFING = 'd6d1c6'


def member(wall, a, b, width, front, depth, tint):
    """A flat box section lying in the facade plane, from A to B in (s, z)."""
    (s, z), (t, y) = a, b
    size = hypot(t-s, y-z)
    p, q = -(y-z)/size*width/2, (t-s)/size*width/2
    face = [(s-p, z-q), (t-p, y-q), (t+p, y+q), (s+p, z+q)]
    out = [wall.pt(*v, front) for v in face]
    back = [wall.pt(*v, front-depth) for v in face]
    wall.model.quad(*out, tint)
    for i, j in ((0, 1), (2, 3)):
        wall.model.quad(back[i], back[j], out[j], out[i], tint)


def body(inset):
    return rectangle(CX, CY, LONG-2*inset, SHORT-2*inset)


def notched(out=0., cut=1.):
    x, y = LONG/2+out, SHORT/2+out
    u, v = x-cut, y-cut
    return [(CX+a, CY+b) for a, b in (
        (-u, -y), (u, -y), (u, -v), (x, -v), (x, v), (u, v),
        (u, y), (-u, y), (-u, v), (-x, v), (-x, -v), (-u, -v))]


def corner(m, i, j):
    """Paired corner columns with the re-entrant slot between them."""
    ring = [(1, 0), (2.4, 0), (2.4, 2.4), (0, 2.4), (0, 1), (1, 1)]
    ring = [(CX+i*(LONG/2-a), CY+j*(SHORT/2-b)) for a, b in ring]
    m.sides(ring if i*j > 0 else ring[::-1], DECK, ring if i*j > 0 else ring[::-1], ROOF-.4, FRAME)


def facade(m, wall, bays):
    bay = wall.length/bays
    corner_axis = 1.7
    axes = [corner_axis]+[bay*i for i in range(1, bays)]+[wall.length-corner_axis]
    for s in axes[1:-1]:
        wall.box(s, DECK, 1.15, 1.7, ROOF-.4-DECK, FRAME, out=-.85)
    ends = axes[0], axes[-1]
    member(wall, (ends[0], 14.05), (ends[1], 14.05), 1.3, -.05, 1.6, FRAME)
    member(wall, (ends[0], LAST+.1), (ends[1], LAST+.1), .9, -.06, 1.2, FRAME)
    member(wall, (ends[0], ROOF-.8), (ends[1], ROOF-.8), .8, -.05, 1.2, FRAME)
    for i, (a, b) in enumerate(zip(axes, axes[1:])):
        middle = (a+b)/2
        # The slimmer posts stop at the girder over the open plaza.
        member(wall, (middle, FIRST), (middle, ROOF-.8), .55, -.16, 1.1, SHADE)
        for tier in range(4):
            low, high = FIRST+tier*TIER, FIRST+(tier+1)*TIER
            member(wall, (a, low), (b, high), .85, -.08, .95, FRAME)
            member(wall, (b, low), (a, high), .85, -.12, .9, FRAME)
            # Long sides carry the tier beams only through their end bays.
            if tier and (bays == 2 or i in (0, bays-1)):
                member(wall, (a, low), (b, low), .72, -.2, .9, SHADE)
        if m.detail:
            for k in range(7):
                wall.panel(middle, LAST+1.1+k*.83, b-a, .4, SLAT, out=-.6)


def tower(m):
    glass_line = body(1.2)
    m.prism(glass_line, FIRST-.6, LAST, PANES, cap=False)
    m.prism(body(.75), LAST, ROOF-.4, DARK, cap=False)
    if m.detail:
        for wall in m.walls(glass_line):
            for k in range(4, 27):
                wall.panel(wall.length/2, k*STOREY-.4, wall.length, .8, SPANDREL, out=.06)
    under = body(.9)
    m.quad(*[(*p, SOFFIT+.05) for p in under[::-1]], SHADE)
    for wall, bays in zip(m.walls(body(0)), (4, 2, 4, 2)):
        facade(m, wall, bays)
    for i in (-1, 1):
        for j in (-1, 1):
            corner(m, i, j)


def base(m):
    m.sides(SITE, -3, SITE, DECK, WALL)
    m.cap(SITE, DECK, STONE)
    # A glazed lobby set well inside the columns. Only some bays are lit.
    room = rectangle(CX, CY, 42, 18)
    m.prism(room, DECK, SOFFIT+.05, glass('4c4a43'), cap=False)
    for side, (wall, n) in enumerate(zip(m.walls(room), (10, 4, 10, 4))):
        step = wall.length/n
        for i in range(n):
            if (i*3+side*2) % 5 < 2:
                wall.panel(step*(i+.5), DECK+.3, step-.5, 3.7, warm('a88f68'), out=.06)
        if m.detail:
            for i in range(n+1):
                wall.panel(min(max(step*i, .15), wall.length-.15), DECK, .3, SOFFIT-DECK, DARK, out=.1)
            wall.panel(wall.length/2, DECK+4.15, wall.length, .28, DARK, out=.12)
    for x in (-24, -8, 8, 24):
        for y in (-13, 13):
            m.light(CX+x, CY+y, DECK+.3, 7, 'ffbd78')
    # Planting on the Washington Street edge, a plain curb on Clay Street.
    m.box(34.6, 0, DECK, 1.7, 36.6, .55, WALL, bottom=False)
    m.box(34.6, 0, DECK+.55, 1.3, 36.2, .8, '5f8250', bottom=False)
    m.box(-36.3, 0, DECK, .4, 38.2, .75, WALL, bottom=False)
    if not m.detail:
        return
    for x in (-32.5, -16.25, 0, 16.25, 32.5):
        if abs(x) < 20:
            for j in (-1, 1):
                m.box(CX+x, j*18.1+CY*.2, DECK, .35, 1.9, .03, WALL, bottom=False)
    north, south = m.wall(SITE[0], SITE[1]), m.wall(SITE[2], SITE[3])
    for wall in (north, south):
        for i in range(1, 16):
            wall.panel(wall.length*i/16, 0, .28, DECK-.5, '988f84', out=.05)
        wall.panel(wall.length/2, DECK-.5, wall.length, .5, STONE, out=.09)
    for s in (9.6, 28.9):
        north.panel(s, 0, 4.1, 3.4, DARK, out=.12)
    south.panel(19.3, .5, 24, 3.2, glass('6e8580'), out=.12)
    for i in range(9):
        south.panel(7.3+i*3, .5, .18, 3.2, STONE, out=.16)


def fan(m, x, y, z):
    m.column(x, y, z, 1.75, .75, metal('a9aaa4'), 14, cap=metal('3d4143'))
    for k in range(3):
        a = tau*k/6
        m.box(x, y, z+.78, 3.0, .32, .06, metal('c3c5bf'), a, bottom=False)


def roof(m):
    m.prism(notched(.03), ROOF-.4, ROOF, FRAME, cap=ROOFING)
    # Plant sits in an open screened court, partly roofed near its north end.
    outer = rectangle(-1.1, -.35, 45.8, 14.5)
    inner = rectangle(-1.1, -.35, 45.1, 13.8)
    top, floor = 120.8, ROOF+.08
    screen = metal('bdb7aa')
    m.sides(outer, ROOF, outer, top, screen)
    m.sides(inner[::-1], floor, inner[::-1], top, metal('8b8780'))
    m.cap(outer, top, ROOFING, [inner])
    m.cap(inner, floor, '6b6a68')
    m.box(8.5, -.35, floor, 12.1, 13.8, top+.12-floor, ROOFING, bottom=False)
    m.box(17.8, -.35, floor, .35, 13.8, 4.2, screen, bottom=False)
    # Cooling tower, tanks and air handlers, placed from roof returns.
    m.box(-4.6, 2.1, floor, 11.4, 4.6, 4.9, metal('a39f95'), bottom=False)
    m.box(-13, -3.9, floor, 6.2, 5.2, 4, ROOFING, bottom=False)
    m.box(-20, -1.2, floor, 4.4, 8.4, 3.6, metal('5d5e5f'), bottom=False)
    for x in (-4.7, -.4):
        m.column(x, -4.1, floor, 1.75, 5, 'dedfd9', 14)
    if not m.detail:
        return
    for x in (-7.2, -2.2):
        fan(m, x, 2.1, floor+4.9)
    m.box(8.5, -.35, top+.12, 12.1, .16, .12, metal('9d988d'), bottom=False)
    m.box(-13, -4.1, floor+4, 3.4, 2.2, .05, metal('4a4c4d'), bottom=False)
    m.box(-13.2, 4, floor, 2.8, 2.6, 3.4, metal('858680'), bottom=False)
    m.box(-20, -1.2, floor+3.6, 3.4, 7.2, .3, metal('b4b5b0'), bottom=False)
    # The window-washing track loops the roof with clipped corners.
    x, y, cut = LONG/2-3, SHORT/2-3, 1.8
    track = [(-x+cut, -y), (x-cut, -y), (x, -y+cut), (x, y-cut),
             (x-cut, y), (-x+cut, y), (-x, y-cut), (-x, -y+cut)]
    m.rail([(CX+a, CY+b, ROOF+.16) for a, b in track], .14, metal('9a948a'), 4, True)


def build(m):
    base(m)
    tower(m)
    roof(m)
