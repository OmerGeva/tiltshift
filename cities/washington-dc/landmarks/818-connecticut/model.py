"""Five brick bays, projecting balconies and a set-back glass storey near Farragut Square."""
from art import brick, glass, warm, window, metal, washed, standing_seam, pavers

PLACE = dict(
    name='818 Connecticut Avenue',
    at=[-77.0387554, 38.900899],
    angle=24.28,
    group='landmark',
    detail=62,
    replace=[[-1, 0, 4, 4]],
    view=[8, 0, 17, 18.75, 58, 207],
)

red = brick("a96f5b")
dark_red = brick("8c5b4c")
coping = metal("6b4a45")
frame = metal("3b4144")
pane = glass("3d4a52")
smoke = glass("465560")
rooms = [warm("4a5054"), window("465058"), warm("52504c")]

# +X faces Connecticut Avenue, +Y runs north along it.
FRONT, GLASS, SHOP, REAR = 11.9, 9.6, 9.4, -9.0
SOUTH, NORTH = -16.57, 17.52
BAY = (NORTH-SOUTH)/5
LEDGE, FIRST, FLOOR, PARAPET = 8.35, 9.18, 3.36, 36.0
ROOF, TOP = 39.3, 44.8
W, H, GAP = 1.2, 2.02, .4
EDGE = (BAY-4*W-3*GAP)/2


def occupied(i, j, seed):
    """Small clusters of rooms, the same in both detail levels."""
    n = ((i//2)*37+j*53+seed*29+(i//2)*j*11) % 17
    return rooms[n % 3] if n < 4 and (i+j+seed) % 5 else None


def left(i):
    """South side of front window i, measured along the facade."""
    return (i//4)*BAY+EDGE+(i % 4)*(W+GAP)


def front(m):
    wall = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    q = lambda a, b, z, t, tint, out=0: wall.panel((a+b)/2, z, b-a, t-z, tint, out)
    deep = -.38 if m.detail else .04
    for i in range(20):
        for j in range(8):
            wall.panel(left(i)+W/2, FIRST+j*FLOOR, W, H, occupied(i, j, 1) or pane, deep)
    if not m.detail:
        q(0, wall.length, LEDGE, PARAPET, red)
        return
    stops = [0]+[s for i in range(20) for s in (left(i), left(i)+W)]+[wall.length]
    for a, b in zip(stops[::2], stops[1::2]):
        q(a, b, LEDGE, PARAPET, red)
    for i in range(20):
        a, b = left(i), left(i)+W
        for s, t, u, v in ((a, 0, a, deep), (b, deep, b, 0)):
            m.quad(wall.pt(s, FIRST, t), wall.pt(u, FIRST, v),
                   wall.pt(u, PARAPET-.4, v), wall.pt(s, PARAPET-.4, t), dark_red)
        q(a, b, LEDGE, FIRST-.16, red)
        for j in range(8):
            z = FIRST+j*FLOOR
            # Sloping brick sill and the shaded head of each opening.
            m.quad(wall.pt(a, z-.16), wall.pt(b, z-.16),
                   wall.pt(b, z, deep), wall.pt(a, z, deep), red)
            m.quad(wall.pt(a, z+H, deep), wall.pt(b, z+H, deep),
                   wall.pt(b, z+H), wall.pt(a, z+H), dark_red)
            q(a, b, z+H, z+FLOOR-.16 if j < 7 else PARAPET, red)
    for k in range(1, 5):
        q(k*BAY-.05, k*BAY+.05, LEDGE, PARAPET, "6f3f35", .025)


def street(m):
    """Open brick piers, balconies, a parking bay and the double-height entry."""
    y = lambda k: SOUTH+k*BAY
    mid = (SHOP+FRONT)/2
    for k in range(6):
        c = min(max(y(k), SOUTH+.46), NORTH-.46)
        m.box(mid, c, -3, FRONT-SHOP-.04, .92, LEDGE+3, red, top=False, bottom=False)
    m.quad((SHOP, SOUTH, LEDGE), (SHOP, NORTH, LEDGE),
           (FRONT, NORTH, LEDGE), (FRONT, SOUTH, LEDGE), "9b9791")
    back = m.wall((SHOP, SOUTH), (SHOP, NORTH))
    m.box(mid, (SOUTH+NORTH)/2, -3, FRONT-SHOP, NORTH-SOUTH, 3.2, pavers("a0968a"), bottom=False)
    for k in range(5):
        s = (k+.5)*BAY
        w = BAY-.95
        if k == 0:
            back.panel(s, .06, w, 3.9, "292b2d", .05)
        elif k == 2:
            back.panel(s, .1, w, 7.9, smoke, .05)
            for u in (-.72, .72):
                back.panel(s+u, .15, 1.3, 2.6, warm("66594a"), .09)
        else:
            back.panel(s, .1, w, 4.2, smoke, .05)
        if k != 2:
            back.panel(s, 5.75, w, 2.3, pane, .05)
            back.panel(s+(1.5 if k % 2 else -1.5), 5.85, 1.35, 2.1, rooms[k % 3], .09)
            # The survey includes a 1.4 m projection at the fourth bay.
            c, wide, out = y(k+.5), BAY-.12, 13.27-SHOP
            if m.detail:
                m.box((SHOP+13.27)/2, c, 4.55, out, wide, .3, red, top="8e8a84")
                back.box(s, 4.85, wide, .24, .95, red, out-.12, top=False)
                back.box(s, 5.8, wide+.06, .32, .13, coping, out-.13)
                for u in (-1, 1):
                    m.box(12.46, c+u*(wide/2-.12), 4.85, 1.14, .24, .95, red, top=coping)
            else:
                m.box((SHOP+13.27)/2, c, 4.55, out, wide, 1.25, red, top="8e8a84")
        if m.detail:
            tall = 8.1 if k == 2 else 4.4
            if k:
                for u in (-.5, -.23, .23, .5):
                    back.box(s+u*w, .08, .09, .1, tall-.1, frame, .12, top=False)
                back.box(s, 2.95, w, .1, .12, frame, .13)
            if k == 2:
                back.box(s, 4.5, w, .12, .4, frame, .14)
    m.light(FRONT-.6, y(2.5), 3.4, 6, "ffc58c")


def pavilion(m):
    """Low restaurant enclosure on the surveyed projection."""
    a, b, x = 5.98, 16.8, 16.15
    zl, zh = 3.15, 4.4
    m.box((FRONT+x)/2, (a+b)/2, -3, x-FRONT, b-a, 3.6, dark_red, top=False, bottom=False)
    m.quad((x, a, .6), (x, b, .6), (x, b, zl), (x, a, zl), smoke)
    for c, s in ((a, 1), (b, -1)):
        ring = [(FRONT, c, .6), (x, c, .6), (x, c, zl), (FRONT, c, zh)]
        m.quad(*ring[::s], smoke)
    m.quad((x+.35, a-.1, zl), (x+.35, b+.1, zl), (FRONT, b+.1, zh), (FRONT, a-.1, zh),
           standing_seam("59666a"))
    face = m.wall((x, a), (x, b))
    face.box(face.length/2, zl-.52, face.length+.2, .12, .56, washed("d9c39d"), .36)
    n = 8
    for i in (1, 4, 6):
        face.panel((i+.5)*face.length/n, .75, 1.05, 1.75, warm("6a5949"), .05)
    if m.detail:
        for i in range(n+1):
            face.box(i*face.length/n, .55, .1, .12, zl-.55, frame, .08, top=False)
        for i in range(1, 9):
            u = a+(b-a)*i/9
            m.beam((x+.33, u, zl+.05), (FRONT, u, zh+.05), .045, frame, 3)


def upper(m):
    # The low rear terrace follows the angled alley. The tower stays square to the avenue.
    low = [(SHOP, SOUTH), (SHOP, NORTH), (-4.11, NORTH), (-5.2, 15.16), (-6.45, 12.13),
           (-12.9, 11.3), (-13.66, 4.58), (-14.39, -2.19), (-15.37, -9.86), (-16.24, SOUTH)]
    m.prism(low, -3, 8, red, pavers("93796c"))
    tower = [(GLASS, SOUTH), (GLASS, NORTH), (-4.11, NORTH), (-5.2, 15.16), (-6.45, 12.13),
             (REAR, 11.8), (REAR, SOUTH)]
    m.prism(tower, 8, ROOF, red, "898c8c")
    # End returns of the front slab and its planted terrace.
    for y, s in ((SOUTH, 1), (NORTH, -1)):
        ring = [(GLASS, y, LEDGE), (FRONT, y, LEDGE), (FRONT, y, PARAPET), (GLASS, y, ROOF-.1)]
        m.quad(*ring[::s], red)
        inner = y+.36*s
        ring = [(GLASS, inner, 35.5), (FRONT, inner, 35.5), (FRONT, inner, PARAPET), (GLASS, inner, ROOF-.1)]
        m.quad(*ring[::-s], red)
        rake = [(FRONT, y, PARAPET), (FRONT, inner, PARAPET), (GLASS, inner, ROOF-.1), (GLASS, y, ROOF-.1)]
        m.quad(*rake[::s], coping)
    m.quad((GLASS, SOUTH, 35.5), (FRONT-.35, SOUTH, 35.5),
           (FRONT-.35, NORTH, 35.5), (GLASS, NORTH, 35.5), pavers("a59a8a"))
    m.quad((FRONT-.35, NORTH, 35.5), (FRONT-.35, SOUTH, 35.5),
           (FRONT-.35, SOUTH, PARAPET), (FRONT-.35, NORTH, PARAPET), red)
    m.quad((FRONT-.35, SOUTH+.36, PARAPET), (FRONT, SOUTH+.36, PARAPET),
           (FRONT, NORTH-.36, PARAPET), (FRONT-.35, NORTH-.36, PARAPET), coping)

    glazed = m.wall((GLASS, SOUTH+.37), (GLASS, NORTH-.37))
    size = glazed.length
    glazed.panel(size/2, 35.5, size, 1.05, glass("38424a"), .06)
    glazed.panel(size/2, 36.55, size, 2.5, smoke, .06)
    for i in (2, 3, 8, 13, 14, 17):
        glazed.panel((i+.5)*size/20, 36.65, size/20-.16, 1.5, rooms[i % 3], .1)
    if m.detail:
        for i in range(21):
            glazed.box(i*size/20, 35.5, .09, .1, 3.62, frame, .11, top=False)
        for z in (36.5, 38.2, 39.12):
            glazed.box(size/2, z, size, .12, .12, frame, .13)
        for i in range(5):
            m.box(11.2, SOUTH+(i+.5)*BAY, 35.51, .55, 4.4, .5, "8b7a68", top="66794f", bottom=False)

    alley = m.wall((REAR, 11.8), (REAR, SOUTH))
    pitch = alley.length/16
    for i in range(16):
        for j in range(9):
            alley.panel((i+.5)*pitch, FIRST+j*FLOOR, 1.15, 1.9, occupied(i, j, 6) or pane, .045)
    if m.detail:
        for a, b in zip(tower, tower[1:]+tower[:1]):
            edge = m.wall(a, b)
            edge.box(edge.length/2, ROOF, edge.length, .3, .28, coping, -.16)
        for a, b in zip(low[5:], low[6:]):
            edge = m.wall(a, b)
            edge.box(edge.length/2, 8, edge.length, .28, .85, red, -.15)


def penthouse(m):
    x, y, w, d = -1.65, -.45, 14.5, 22.4
    m.box(x, y, ROOF, w, d, TOP-ROOF, red, top="e4e4df", bottom=False)
    m.box(-6.85, 8.35, TOP, 3.6, 4.2, .75, metal("777f82"), top="454c50", bottom=False)
    if not m.detail:
        return
    for a in m.walls([(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]):
        a.box(a.length/2, TOP, a.length, .28, .22, "d5d5cf", -.15)
    for u in (7.35, 9.35):
        m.column(-6.85, u, TOP+.75, .83, .2, "9aa2a4", 12)
        m.column(-6.85, u, TOP+.95, .27, .12, frame, 8)
    m.box(4.2, 8.4, TOP, .95, 2.7, .12, "4d5457", bottom=False)
    m.box(-6.5, 4.4, TOP, 1.5, 2.2, .55, metal("9ba2a3"), bottom=False)
    m.box(.9, 13.8, ROOF, 1.3, 2.9, 1.25, metal("7f9484"), bottom=False)


def build(m):
    front(m)
    street(m)
    pavilion(m)
    upper(m)
    penthouse(m)
