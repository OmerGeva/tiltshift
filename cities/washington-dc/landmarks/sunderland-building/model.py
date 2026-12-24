"""Sunderland Building, a square Brutalist office block at 19th and Sunderland.

Each elevation is the same composition turned a quarter circle. Nine splayed
bays start at the left, a blank slab closes the right, and the top floor opens
into a loggia at that corner while the first three bays above stay solid.
"""
from art import glass, metal, rectangle, warm

PLACE = dict(
    name='Sunderland Building',
    at=[-77.0437679, 38.9080873],
    angle=0,
    group='building',
    detail=62,
    replace=[[-.3, 3, 4, 4]],
    view=[0, 0, 12.6, 19.15, 58, -40],
)

concrete = "dccdb7"
reveal = "d3c3ac"
shade = "b3a28b"
joint = "bba991"
gravel = "b39c82"
coping = "d6d3cb"
bronze = metal("463f39")
pane = glass("41464a")
steel = metal("b9bcba")
# A few offices stay on late. The tints differ slightly by room.
rooms = [warm("5b5145"), warm("534c45"), warm("625343")]

X0, X1, Y0, Y1 = -11.52, 11.41, -11.25, 11.24
PLAN = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
FLOOR = 3.13
FIRST = 4.6
TOP = FIRST+6*FLOOR
ROOF = 27.03
RIM = 27.36
DEEP = .52
BELT = 3.9


def upright(w, s0, o0, s1, o1, z, top, tint):
    w.model.quad(w.pt(s0, z, o0), w.pt(s1, z, o1), w.pt(s1, top, o1), w.pt(s0, top, o0), tint)


def shelf(w, s0, s1, front, back, z, tint, under=False):
    ring = [w.pt(s0, z, front), w.pt(s1, z, front), w.pt(s1, z, back), w.pt(s0, z, back)]
    w.model.quad(*(ring[::-1] if under else ring), tint)


def elevation(m, w, side):
    p = w.length/12.65
    edge = .65*p
    end = edge+9*p
    pier = .3*p
    # Solid margins. The slab stops below the corner loggia.
    upright(w, 0, 0, edge, 0, FIRST, RIM, concrete)
    upright(w, end, 0, w.length, 0, FIRST, TOP+.2, concrete)
    upright(w, w.length-.42, 0, w.length, 0, TOP+.2, RIM, concrete)
    upright(w, 0, 0, w.length, 0, BELT, FIRST, concrete)
    upright(w, edge, 0, edge+3*p, 0, TOP, RIM, concrete)
    upright(w, edge+3*p, 0, w.length-.42, 0, TOP+2.95, RIM, concrete)
    for b in range(9):
        s = edge+b*p
        floors = 6 if b < 3 else 7
        top = FIRST+floors*FLOOR if b < 3 else TOP+2.95
        a, c, d = s+.42*p, s+p-pier, s+p
        upright(w, s, 0, s, -DEEP, FIRST, top, reveal)
        upright(w, s, -DEEP, a, -DEEP, FIRST, top, pane)
        upright(w, a, -DEEP, c, 0, FIRST, top, reveal)
        upright(w, c, 0, d, 0, FIRST, top, concrete)
        for k in range(floors):
            z = FIRST+k*FLOOR
            # Spandrel, sill and the soffit of the storey below.
            upright(w, s, 0, c, 0, z, z+.2, concrete)
            shelf(w, s, c, 0, -DEEP, z+.2, reveal)
            if k:
                upright(w, s, 0, c, 0, z-.2, z, concrete)
                shelf(w, s, c, 0, -DEEP, z-.2, shade, True)
            hue = (b*37+k*53+side*29+b*k*11+(b+side)*(k+2)*7) % 97
            mid, wide = (s+a)/2, a-s-.1
            if hue < 14:
                w.panel(mid, z+.92, wide, 1.94, rooms[hue % 3], -DEEP+.04)
            elif hue < 38:
                w.panel(mid, z+1.55, wide, 1.32, "a99a86", -DEEP+.04)
            if m.detail:
                # Operable sash at the foot of every narrow window.
                w.panel(mid, z+.84, a-s, .08, bronze, -DEEP+.08)
                w.panel(mid, z+.55, a-s, .05, bronze, -DEEP+.08)
        shelf(w, s, c, 0, -DEEP, top, shade, True)
    # Corner terrace recessed behind the frame, with a low bronze rail.
    s0, s1, back = end, w.length-.42, -3.6
    z, head = TOP+.2, TOP+2.95
    shelf(w, s0, s1, 0, back, z, shade)
    shelf(w, s0, s1, 0, back, head, shade, True)
    upright(w, s0, 0, s0, back, z, head, reveal)
    upright(w, s1, back, s1, 0, z, head, reveal)
    upright(w, s0, back, s1, back, z, head, pane)
    w.box((s0+s1)/2, z+.76, s1-s0, .14, .19, bronze, -.22)
    if m.detail:
        w.panel((s0+s1)/2, z, s1-s0, .66, glass("77766f"), -.24)
        for j in range(1, 4):
            w.panel(s0+(s1-s0)*j/4, z, .09, head-z, bronze, back+.06)
        # Formwork joints on the blank slab, at every storey.
        for k in range(1, 7):
            w.panel((end+w.length)/2, FIRST+k*FLOOR-.03, w.length-end, .06, joint, .025)
            w.panel(edge/2, FIRST+k*FLOOR-.03, edge, .06, joint, .025)
        for s in (end+p, end+2*p):
            w.panel(s, FIRST, .04, TOP-FIRST, "cebda5", .02)
        for s in (edge+p, edge+2*p):
            w.panel(s, TOP+.05, .04, RIM-TOP-.3, "cebda5", .02)


def street(m, w, side):
    """Recessed ground floor between broad piers, three upper bays apart."""
    p = w.length/12.65
    edge = .65*p
    end = edge+9*p
    back = -1.75
    shelf(w, 0, w.length, 0, back, BELT, shade, True)
    w.box(edge/2, -1.3, edge, -back, BELT+1.3, concrete, back/2, False)
    for j in range(3):
        a, b = edge+3*j*p, edge+(3*j+2.3)*p
        w.box(b+.35*p, -1.3, .7*p, .92, BELT+1.3, concrete, -.46, False)
        mid, wide = (a+b)/2, b-a
        upright(w, a, back, b+.7*p, back, -1.3, BELT, pane)
        if side == 3 or (side == 1 and j):
            # Solid below a clerestory at the restaurant and garden sides.
            w.box(mid, -1.3, wide, .3, 2.4 if side == 1 else 3.4, reveal, -.7)
        if side == 1 and j:
            w.panel(mid-.21*wide, 2.35, .28*wide, .7, rooms[j], back+.07)
        if side == 1 and not j:
            w.panel(mid, .12, 1.7, 2.35, rooms[0], back+.07)
        if m.detail:
            for t in range(1, 4):
                w.panel(a+wide*t/4, 0, .08, BELT, bronze, back+.11)
            w.panel(mid, 2.62, wide, .1, bronze, back+.12)
    # The blank bay reaches the pavement. The 19th Street side has one window.
    w.box((end+w.length)/2, -1.3, w.length-end, -back, BELT+1.3, concrete, back/2, False)
    if side == 1:
        w.panel(end+1.75*p, 1.55, 1.25*p, 1.72, bronze, .03)
        w.panel(end+1.75*p, 1.63, 1.25*p-.16, 1.56, pane, .06)


def podium(m):
    """The low service range closing the gap to 1330 19th Street."""
    ring = [(-11.57, 11.24), (9.54, 11.24), (9.54, 17.55), (-11.57, 17.55)]
    m.prism(ring, -1.3, 4.25, concrete, gravel)
    face = m.wall(ring[1], ring[2])
    face.panel(3.1, -.1, 4.6, 3.2, "4b4640", .04)
    rear = m.wall(ring[3], ring[0])
    rear.panel(3.1, -.1, 4.2, 3, "4b4640", .04)
    if m.detail:
        for x, y in ((-3.3, 14.7), (-1.6, 14.2), (.8, 15), (2.7, 14.4)):
            m.box(x, y, 4.25, 1.15, 1, 1.05, steel, bottom=False)
            m.column(x, y, 5.3, .38, .05, "555b5c", 8)


def roof(m):
    inner = [(X0+.3, Y0+.3), (X1-.3, Y0+.3), (X1-.3, Y1-.3), (X0+.3, Y1-.3)]
    m.cap(inner, ROOF, gravel)
    m.cap(PLAN, RIM, coping, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, reveal)
    # Central plant room, three fifths of the plan, with an open cooling well.
    hx, hy, top, cx = 6.9, 6.8, 30.9, -.1
    house = rectangle(cx, 0, 2*hx, 2*hy)
    well = [(cx-hx+.35, .75), (cx-hx+4.75, .75), (cx-hx+4.75, hy-.35), (cx-hx+.35, hy-.35)]
    m.sides(house, ROOF, house, top, concrete)
    m.cap(house, top, gravel, [well])
    m.sides(well[::-1], ROOF+.5, well[::-1], top, "77706a")
    m.cap(well, ROOF+.5, "4c4a47")
    m.box(-4.45, 2.6, ROOF+.5, 3.1, 2.9, 2.2, steel, bottom=False)
    m.box(-4.45, 5.02, top-.42, 4.4, .3, .42, coping)
    # Exhaust riser up the north face, then across to the plant room.
    m.box(-5.4, 11.72, 4.25, .95, .85, 23.95, steel, bottom=False)
    m.box(-5.4, 9.46, 27.4, .95, 5.35, .85, steel)
    # Diagonal duct from the northwest corner.
    m.box(-9.25, 9.1, 27.35, 4.4, .75, .75, steel, -.62)
    if not m.detail:
        return
    m.edge(house, top+.03, .08, coping, 4)
    for x in (-10.1, -9.3, -8.5):
        m.box(x, 5.4, ROOF+.12, .45, 6.6, .5, steel)
    m.column(-4.45, 2.6, ROOF+2.7, 1.05, .16, "4c5254", 14)
    m.column(-.35, -.05, top, .72, .5, "7b6552", 12)
    for x, y in ((4.1, 4.7), (4.1, .2), (-4.1, .2)):
        m.column(x, y, top, .32, .62, steel, 8)
    for x in (-5.4, -2.1, 0, 3.4):
        m.column(x, -2.7, top, .12, .95, steel, 6)
    for x, y in ((8.3, 9.2), (9.2, -8.2), (-8.3, -9.7)):
        m.box(x, y, ROOF, .55, .55, .5, steel, bottom=False)
    m.box(-.2, -9.25, ROOF, 1.1, 1.1, .28, "5c544c", bottom=False)
    # Small tilted panels leaning at the foot of the plant room walls.
    walls = m.walls(house)
    for i, s in ((0, 3.8), (0, 9.3), (1, 3.5), (3, 9.7)):
        w = walls[i]
        for j in range(4):
            t = s+(j-1.5)*.82
            m.quad(w.pt(t-.36, ROOF+.12, .95), w.pt(t+.36, ROOF+.12, .95),
                   w.pt(t+.36, ROOF+.78, .16), w.pt(t-.36, ROOF+.78, .16), glass("7d91a3"))


def build(m):
    walls = m.walls(PLAN)
    for i, w in enumerate(walls):
        elevation(m, w, i)
        if i != 2:
            street(m, w, i)
    podium(m)
    roof(m)
    # Lobby light beneath the corner of 19th Street and Sunderland Place.
    m.light(X1-.7, -7.4, 3.2, 5.2, "f2c18a")
