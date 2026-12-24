"""222 Stockton Street, at Maiden Lane. Local metres, +X along the lane."""
from art import ashlar, brick, edges, glass, metal, warm

PLACE = {'name': '222 Stockton Street',
 'at': [-122.406428, 37.78795636],
 'angle': 9.03,
 'group': 'building',
 'order': 99,
 'view': [-2, .5, 9.6, 19.9, 54, 95],
 'detail': 60,
 'anchor': [-0.6, 0.5, 22.6],
 'replace': [[[-11.2, -5.6], [8.7, -5.2], [9.9, 0.6], [10.3, 7.8], [-11.6, 7.8]]]}

W, E, S, N = -11.2, 10.4, -6.15, 7.2
PLAN = [(W, S), (8.9, S), (9.3, .2), (E, .2), (E, N), (W, N)]
ROOF, PARAPET = 17.8, 19.05
# Sill and height of the three upper floors.
FLOORS = [(7.4, 2.45), (11.05, 2.2), (14.35, 2.1)]
COLUMNS = [-8.6, -6.2, -3.9, -1.7, .6, 2.9, 5.4, 8.2]
FRONT = [2.4, 6.67, 10.95]
LIT_FRONT = {(0, 1), (2, 2)}
LIT_LANE = {(0, 2), (1, 0), (1, 6), (2, 4)}

STONE = ashlar('e3d9bf')
CREAM = 'e6dcc3'
RED = brick('96503f')
DARK = brick('7b392f')
IRON = metal('3b3230')
PANE = glass('3c474d')
ROOM = warm('5d584c')
WHITE = 'dcdad2'


def belt(m, z, top, out, paint, lid=True, under=True):
    """One course wrapping the Stockton and Maiden Lane fronts."""
    outer = [(E, N), (E, N+out), (W-out, N+out), (W-out, S), (W, S)]
    for a, b in zip(outer, outer[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
    ring = [(W, S), (W, N)] + outer[:4]
    if lid:
        m.cap(ring, top, paint)
    if under:
        m.cap(ring[::-1], z, paint)


def awning(m, f, s, w, z=3.35, drop=.75, out=1.0):
    green = '3f6b45'
    a, b = f.pt(s-w/2, z, .1), f.pt(s+w/2, z, .1)
    c, d = f.pt(s+w/2, z-drop, out), f.pt(s-w/2, z-drop, out)
    m.quad(d, c, b, a, green)
    m.quad(a, b, c, d, '31563a')
    f.panel(s, z-drop-.2, w, .2, green, out)
    for side in (-1, 1):
        p = [f.pt(s+side*w/2, z, .1), f.pt(s+side*w/2, z-drop, .1), f.pt(s+side*w/2, z-drop, out)]
        m.tri(*(p if side < 0 else p[::-1]), green)


def upper_front(m, f):
    for level, (z, h) in enumerate(FLOORS):
        for bay, s in enumerate(FRONT):
            pane = ROOM if (level, bay) in LIT_FRONT else PANE
            f.panel(s, z, 2.1, h, CREAM, .05)
            if level < 2:
                f.box(s, z+h, 2.75, .16, .5, STONE)
            if not m.detail:
                f.panel(s, z+.1, 1.8, h-.2, pane, .1)
                continue
            f.box(s, z-.14, 2.35, .3, .14, DARK)
            # Fixed centre light between narrow casements.
            for x, w in ((-.74, .34), (0, .9), (.74, .34)):
                f.panel(s+x, z+.1, w, h-.2, pane, .09)
            for x in (-.15, .15):
                f.panel(s+x, z+.1, .045, h-.2, CREAM, .12)
            for j in range(1, 5):
                f.panel(s, z+.1+(h-.2)*j/5, 1.82, .045, CREAM, .125)
            if level == 0:
                # Shallow iron balconies above the shop cornice.
                f.box(s, 6.78, 3.1, .5, .07, CREAM, .27)
                for top in (7.02, 7.68):
                    f.box(s, top, 3.1, .05, .05, CREAM, .5)
                for k in range(13):
                    f.panel(s-1.5+k*.25, 6.85, .045, .85, CREAM, .5)
        if m.detail:
            for s in (4.53, 8.81):
                f.panel(s, z-.45, .09, h+.9, DARK, .03)


def lane_front(m, f):
    for level, (z, h) in enumerate(FLOORS):
        for col, u in enumerate(COLUMNS):
            s = E-u
            if level == 0 and col == 0:
                # Bricked-in opening at the corner.
                f.panel(s, z, 1.15, h, DARK, .03)
                continue
            pane = ROOM if (level, col) in LIT_LANE else PANE
            f.panel(s, z, 1.12, h, CREAM if m.detail else pane, .05)
            if m.detail:
                f.panel(s, z+.08, .94, h*.5-.12, pane, .08)
                f.panel(s, z+h*.5+.04, .94, h*.5-.12, pane, .08)
                f.box(s, z-.13, 1.35, .28, .13, DARK)


def fire_escape(m, f, u, w):
    s = E-u
    decks = (6.95, 10.65, 14.2)
    for i, z in enumerate(decks):
        f.box(s, z, w, 1.02, .1, IRON, .56)
        if not m.detail:
            continue
        for t in (.5, 1.0):
            path = [f.pt(s-w/2, z+t, .08), f.pt(s-w/2, z+t, 1.05),
                    f.pt(s+w/2, z+t, 1.05), f.pt(s+w/2, z+t, .08)]
            for a, b in zip(path, path[1:]):
                m.wire(a, b, .025, IRON)
        n = round(w/.4)
        for k in range(n+1):
            x = s-w/2+w*k/n
            m.wire(f.pt(x, z+.1, 1.05), f.pt(x, z+1, 1.05), .015, IRON)
        # A steep stair to the next deck, or a ladder over the cornice.
        side = -1 if i % 2 else 1
        if i < 2:
            for d in (.45, .92):
                m.wire(f.pt(s-side*w*.36, z+.1, d), f.pt(s+side*w*.3, decks[i+1], d), .04, IRON)
            for k in range(1, 12):
                x = s-side*w*.36+side*w*.66*k/12
                y = z+.1+(decks[i+1]-z-.1)*k/12
                m.wire(f.pt(x, y, .45), f.pt(x, y, .92), .025, IRON)
        else:
            for d in (-.22, .22):
                m.wire(f.pt(s+w*.36+d, z+.1, 1), f.pt(s+w*.36+d, 19.6, 1), .03, IRON)
            for k in range(14):
                m.wire(f.pt(s+w*.36-.22, z+.4+k*.36, 1), f.pt(s+w*.36+.22, z+.4+k*.36, 1), .018, IRON)


def shopfront(m, f, s, w, lit=False, door=False):
    base = .12 if door else .55
    f.panel(s, -.3, w+.3, 4.75, CREAM, .05)
    n = max(1, round(w/1.25))
    if not m.detail:
        f.panel(s, base, w, 4.1-base, PANE, .09)
    for i in range(n):
        x = s-w/2+w*(i+.5)/n
        if m.detail:
            f.panel(x, base, w/n-.12, 3.1-base, PANE, .09)
            f.panel(x, 3.2, w/n-.12, .95, PANE, .09)
        if lit and i % 2 == 0:
            f.panel(x, 1.05, w/n-.4, 1.35, ROOM, .13)


def ground(m, front, lane):
    for i, s in enumerate(FRONT[:2]):
        shopfront(m, front, s, 3.25, lit=i == 1, door=i == 1)
        front.panel(s, 4.55, 3.4, .72, CREAM, .07)
        awning(m, front, s, 3.4)
    shopfront(m, front, 11.35, 1.75, door=True)
    front.panel(11.35, 4.55, 1.9, .72, CREAM, .07)
    for u in (-9.1, -5.9, -2.7):
        shopfront(m, lane, E-u, 2.3, lit=u == -5.9)
        awning(m, lane, E-u, 2.45)
    for u in (1.2, 4.1, 7.9):
        lane.panel(E-u, -.4, 1.35, 3.0, IRON, .05)
        lane.panel(E-u, 3.0, 1.35, .8, PANE, .05)
    if m.detail:
        for f, wall in ((front, 13.35), (lane, 21.6)):
            f.panel(wall/2, 5.35, wall, .1, STONE, .04)
        for s in (.35, 4.53, 8.81, 13.0):
            front.panel(s, 2.1, .55, .22, STONE, .05)
    m.light(*front.pt(6.67, 2.9, 1.3), 4.2, 'ffd6a0')
    m.light(*front.pt(11.35, 2.9, .9), 2.8, 'ffd6a0')


def rooftop(m):
    # Parapet with a separate inner face and coping.
    inner = [(W+.45, S+.35), (8.55, S+.35), (8.95, .55), (E-.35, .55), (E-.35, N-.45), (W+.45, N-.45)]
    m.cap(inner, ROOF, WHITE)
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, WHITE)
    m.cap(PLAN, PARAPET, STONE, [inner])
    # Set-back upper room and its raised eastern edge.
    room = [(1.75, -3.45), (9.0, -3.45), (9.2, .2), (E-.4, .6), (E-.4, 5.05), (1.75, 5.05)]
    m.prism(room, ROOF, 20.62, 'cfcabd', WHITE)
    m.box(9.6, 2.85, 20.62, .7, 4.3, .8, 'c4c0b5')
    # Ventilation and equipment grouped as in the laser returns.
    m.box(4.05, -.55, 20.62, 2.1, 1.7, 1.55, metal('a9adab'))
    m.box(8.2, -.4, 20.62, 1.3, 4.9, .85, metal('b8bab6'))
    m.box(-3.5, -1.0, ROOF, 1.5, 4.7, 1.68, metal('bfc1bb'))
    m.box(-2.0, -4.75, ROOF, 2.4, 1.7, 2.2, 'c9c4b7')
    m.box(3.2, -4.75, ROOF, 1.9, 1.7, 2.1, metal('a5a9a6'))
    if m.detail:
        west = m.wall((1.75, 5.05), (1.75, -3.45))
        for s in (1.5, 3.7, 5.9):
            west.panel(s, 18.45, 1.35, 1.65, PANE)
        for y in (-1.0, -.1):
            m.column(4.05, y, 22.17, .32, .16, metal('6e7473'), 8)
        for y in (-2.6, -1.0, .6):
            m.box(-3.5, y, 19.48, .9, .9, .14, metal('858b89'))
        m.column(1.0, -4.8, ROOF, .28, 1.5, metal('8d928f'), 8)
        m.beam((4.9, -1.3, 21.2), (8.2, -2.2, 21.2), .2, metal('a4a8a4'), 6)
        m.column(-3.4, 2.2, ROOF, .13, 1.3, metal('8d928f'), 6)


def build(m):
    for i, (a, b) in enumerate(edges(PLAN)):
        paint = RED if i > 3 else brick('8f5546')
        m.quad((*a, -1.4), (*b, -1.4), (*b, PARAPET), (*a, PARAPET), paint)
    lane = m.wall(PLAN[4], PLAN[5])
    front = m.wall(PLAN[5], PLAN[0])
    ground(m, front, lane)
    upper_front(m, front)
    lane_front(m, lane)
    fire_escape(m, lane, -.55, 3.7)
    fire_escape(m, lane, 5.4, 3.1)
    rooftop(m)
    # Street cornice, white belt under the top floor and main cornice.
    belt(m, 5.62, 6.0, .16, STONE, lid=False)
    belt(m, 6.0, 6.52, .3, STONE, lid=False)
    belt(m, 6.52, 6.76, .48, STONE)
    belt(m, 13.7, 14.02, .07, STONE)
    belt(m, 16.72, 17.06, .14, STONE, lid=False)
    belt(m, 17.42, 17.92, .82, STONE)
    belt(m, 17.06, 17.42, .24, STONE, lid=False, under=False)
    if m.detail:
        for f, length in ((front, 13.35), (lane, 21.6)):
            n = round(length/.62)
            for k in range(n):
                f.box(length*(k+.5)/n, 17.13, .24, .5, .27, STONE, .49)
            n = round(length/.9)
            for k in range(n):
                f.panel(length*(k+.5)/n, 6.14, .58, .22, 'c9bea2', .33)
