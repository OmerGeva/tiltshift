"""Emma West Flats, 511 West 7th Street · Austin, Texas."""
from art import ashlar, brick, glass, metal, pavers, warm, window
from details import doric, shrub

PLACE = {'name': 'Emma West Flats',
 'at': [-97.7479882, 30.2703596],
 'angle': -17.4,
 'group': 'building',
 'view': [0, 0, 4.6, 20.4, 63, 212],
 'detail': 62,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 0, 11]}

BRICK = brick("c9ab85")
STONE = ashlar("b49c7c")
WHITE = "f1eee6"
SHADE = "d9d6ce"
COPING = metal("a89c8b")
ROOF = "dcdad3"
DARK = glass("38444c")
ROOM = window("5a5548")
PORCH = warm("4c4438")
DOOR = "2b2a2b"

# Brick block, then the double gallery on 7th Street. Metres, from lidar.
W, E, S, N, FRONT = -4.85, 5.15, -10, 5.2, 7.75
BASE, DECK, UPPER = -3.2, 1.3, 4.9
TOP = 9.25


def opening(m, f, s, z, w, h, pane, door=False):
    """Tall sash or transomed door beneath a rough stone lintel."""
    f.panel(s, z, w+.24, h+.12, WHITE, .03)
    f.panel(s, z+.06, w, h-.06, pane, .06)
    f.box(s, z+h+.1, w+.5, .16, .22, STONE, .05)
    if door:
        # The transom keeps its light above a dark timber door.
        f.panel(s, z+.04, w, h*.77, DOOR, .085)
        if m.detail:
            f.panel(s, z+h*.36, w*.66, h*.34, DARK, .105)
            f.panel(s, z+h*.77, w, .09, WHITE, .105)
    elif m.detail:
        f.panel(s, z+h*.5, w, .08, WHITE, .09)
        f.box(s, z-.1, w+.36, .2, .12, STONE, .06)


def balustrade(m, a, b, z, h=.88):
    """White rails. Turned balusters appear up close."""
    f = m.wall(a, b)
    f.box(f.length/2, z+h-.09, f.length, .11, .09, WHITE)
    f.box(f.length/2, z+.1, f.length, .08, .08, WHITE)
    if m.detail:
        n = round(f.length/.23)
        for j in range(n):
            f.box((j+.5)*f.length/n, z+.17, .065, .065, h-.25, WHITE, top=False)


def gallery(m):
    y = FRONT-.42
    cols = [W+.12, W+3.38, E-3.38, E-.12]
    mid, deep = (W+E)/2, FRONT-N
    # Floor, brick piers and entry walk at the western doors.
    m.box(mid, (N+FRONT-.1)/2, .1, E-W, deep-.1, DECK-.1, SHADE, top="8f8b84", bottom=False)
    for x in cols:
        m.box(x, y, -.6, .76, .76, DECK+1.42, BRICK, bottom=False)
        m.box(x, y, DECK+.82, .9, .9, .16, STONE)
        doric(m, x, y, DECK+.98, 4.42-DECK-.98, .17, WHITE, WHITE)
        doric(m, x, y, UPPER+.02, 7.44-UPPER-.02, .155, WHITE, WHITE)
    for z, top, over, cap in ((4.42, UPPER, .12, "8f8b84"), (7.44, 7.88, .16, ROOF)):
        m.box(mid, (N+FRONT)/2, z, E-W+over, deep, top-z, WHITE, top=cap)
    # Projecting cornice and a shallow pitch back to the brick wall.
    x0, x1, y1 = W-.3, E+.3, FRONT+.25
    m.box(mid, (N+y1)/2, 7.8, x1-x0, y1-N, .16, WHITE)
    m.quad((x0, y1, 7.965), (x0, N, 8.28), (x1, N, 8.28), (x1, y1, 7.965), ROOF)
    m.tri((x1, N, 7.96), (x1, y1, 7.96), (x1, N, 8.28), WHITE)
    m.tri((x0, y1, 7.96), (x0, N, 7.96), (x0, N, 8.28), WHITE)
    if m.detail:
        m.box(mid, FRONT+.02, UPPER-.07, E-W+.3, .22, .1, COPING)
    for i in range(3):
        balustrade(m, (cols[i+1]-.17, y), (cols[i]+.17, y), UPPER)
        if i:
            balustrade(m, (cols[i+1]-.38, y), (cols[i]+.38, y), DECK, .78)
    for x, sign in ((W+.12, -1), (E-.12, 1)):
        ends = [(x, N), (x, y-.17)]
        balustrade(m, *(ends if sign > 0 else ends[::-1]), UPPER)
        ends = [(x, N), (x, y-.38)]
        balustrade(m, *(ends if sign > 0 else ends[::-1]), DECK, .78)
    m.box((cols[0]+cols[1])/2, FRONT+.2, -.4, 2.45, .62, DECK+.22, STONE, bottom=False)
    f = m.wall((E, N), (W, N))
    for s, pane in ((1.45, DARK), (3.55, ROOM), (7.45, DARK)):
        opening(m, f, s, UPPER+.24, .84, 1.98, pane)
    opening(m, f, 5.95, UPPER+.02, .86, 2.2, DARK, True)
    for s, pane in ((1.4, ROOM), (3.45, DARK), (5.65, DARK)):
        opening(m, f, s, DECK+.42, .9, 2.12, pane)
    for s in (7.3, 9.05):
        opening(m, f, s, DECK, .9, 2.55, PORCH, True)
    # Blank address plate and the porch lantern.
    m.box(cols[0], y+.4, DECK-.08, .44, .06, .66, "292b2d")
    if m.detail:
        f.box(8.17, DECK+1.92, .14, .16, .27, metal("33312e"), .1)
    m.light(*f.pt(8.17, DECK+1.9, .5), 3.6, "ffc27c", True)


def flank(m, f, east):
    """Single, paired and single windows on both apartments."""
    span = f.length
    front = (lambda d: span-d) if east else (lambda d: d)
    lit = {(0, 2), (1, 0)} if east else {(0, 1), (1, 3)}
    for k, z in enumerate((DECK+.46, UPPER+.42)):
        for j, d in enumerate((2.15, 6.45, 7.75, 12.2)):
            opening(m, f, front(d), z, .82, 2.0, ROOM if (k, j) in lit else DARK)
    if m.detail:
        for d in (4.3, 9.6, 13.6):
            f.panel(front(d), 8.3, .42, .2, "4e4438", .03)
        f.box(front(1.05), .2, .1, .1, 8.7, metal("6a5e50"), .08)
    # Basement lights follow the downhill lot towards the alley.
    for d in (9.4, 12.6):
        f.panel(front(d), -.1, .95, .62, WHITE, .03)
        f.panel(front(d), -.02, .78, .46, DARK, .06)


def rear(m):
    # Lower rear bay, without a parapet.
    x0, x1, y = -3.3, 4.5, -11
    m.box((x0+x1)/2, (S+y)/2, BASE, x1-x0, S-y, 8.28-BASE, BRICK, top=ROOF, bottom=False)
    m.box((x0+x1)/2, (S+y)/2-.06, 8.16, x1-x0+.2, S-y+.12, .14, COPING, top=ROOF)
    f = m.wall((x0, y), (x1, y))
    for k, z in enumerate((DECK+.46, UPPER+.42)):
        for j, s in enumerate((1.4, 3.9, 6.4)):
            opening(m, f, s, z, .82, 1.9, ROOM if (k, j) == (1, 1) else DARK)
    for s in (1.4, 3.9, 6.4):
        f.panel(s, -.1, .95, .8, WHITE, .03)
        f.panel(s, -.02, .78, .64, DARK, .06)


def roof(m):
    t = .3
    m.quad((W+t, S, 8.3), (E-t, S, 8.3), (E-t, N-t, 8.8), (W+t, N-t, 8.8), ROOF)
    # The parapet returns across the western half of the rear only.
    runs = [((W+E)/2, N-t/2, E-W, t), (W+t/2, (S+N-t)/2, t, N-t-S),
            (E-t/2, (S+N-t)/2, t, N-t-S), ((W+t-.9)/2, S+t/2, -.9-W-t, t)]
    for x, y, w, d in runs:
        m.box(x, y, 8.2, w, d, TOP-.12-8.2, BRICK, top=False, bottom=False)
        m.box(x, y, TOP-.12, w+(.1 if w > d else .1), d+(0 if d > w else .1), .12, COPING)
    if m.detail:
        # Corbelled courses at the head of the front wall.
        for z, out in ((8.72, .05), (8.92, .1)):
            m.wall((E, N), (W, N)).box((E-W)/2, z, E-W, .12, .11, STONE, out)
    # Packaged air conditioning units found in the lidar returns.
    for x, y, w, d, top in ((.8, -1.05, 1.05, 1.1, 9.84), (-1.15, -2.55, 2, 1.25, 9.84),
                            (.55, -3.75, 1.05, .95, 9.32)):
        m.box(x, y, 8.4, w, d, top-8.4, "a9adab", top="8f9594", bottom=False)
        if m.detail:
            m.column(x, y, top, min(w, d)*.36, .04, "4d5557", 12)
            for f in m.walls([(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]):
                for j in range(3):
                    f.panel(f.length/2, top-.78+j*.22, f.length*.8, .09, "727a7a", .02)


def build(m):
    # The outer brick faces stop under the parapet, which carries them up.
    ring = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(ring, BASE, 8.2, BRICK, cap=False)
    walls = m.walls(ring)
    flank(m, walls[1], True)
    flank(m, walls[3], False)
    gallery(m)
    rear(m)
    roof(m)
    with m.drape():
        x = -3.1
        m.quad((x-1.3, FRONT+.5, .05), (x+1.3, FRONT+.5, .05),
               (x+1.3, FRONT+3.6, .05), (x-1.3, FRONT+3.6, .05), pavers("a5806b"))
        if m.detail:
            for j, r in enumerate((.5, .62, .46, .58, .5, .62)):
                shrub(m, -.9+j*1.12, FRONT+.75, .1, r, "5f7d4c" if j % 2 else "7a9163")
