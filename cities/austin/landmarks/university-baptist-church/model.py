"""University Baptist Church · 2130 Guadalupe Street, Austin, Texas.

+X faces Guadalupe Street and +Y faces 22nd Street once the object is turned
to the campus grid. Z is zero at the Guadalupe sidewalk. The alley and the
playground are more than a metre lower.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, clay, glass, metal, rectangle, warm
from details import hip, roundel

PLACE = {'name': 'University Baptist Church',
 'at': [-97.7422505, 30.2847644],
 'angle': -4.78,
 'group': 'attraction',
 'order': 101,
 'view': [2, 0, 8, 19.55, 54, -66],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [3, 6.5, 19.6]}

BRICK = brick("b89a6c")
STONE = "d6ccb6"
COURSED = ashlar("cfc4ad")
TILE = clay("a95846")
COPING = "8b8172"
DARK = glass("37434b")
WARM = warm("4b5254")
TIMBER = "59432f"
FLOOR = -2.6

CX, CY = 3.0, 6.5          # crossing of the two ridges
RIDGE, EAVE, HALF = 17.1, 13.4, 6.4
EAST, WEST, NORTH, SOUTH = 20.9, -13.9, 19.7, -6.2


def pane(on):
    return WARM if on else DARK


def gable(m, wall, mid, profile, thick=.5):
    """A brick end wall with a shaped, coped parapet.

    The profile gives half of a symmetrical top edge from the outside in.
    Repeating a distance makes a vertical step.
    """
    edge = [(-s, z) for s, z in profile] + [(s, z) for s, z in profile[-2::-1]]
    # Close both ends of the free-standing wall.
    for s, z, turn in ((mid+edge[0][0], edge[0][1], 1), (mid+edge[-1][0], edge[-1][1], -1)):
        p = [wall.pt(s, FLOOR, -thick), wall.pt(s, FLOOR), wall.pt(s, z), wall.pt(s, z, -thick)]
        m.quad(*p[::turn], BRICK)
    for (s, z), (t, w) in zip(edge, edge[1:]):
        a, b = mid+s, mid+t
        if t-s < .001:
            lo, hi = min(z, w), max(z, w)
            p = [wall.pt(a, lo), wall.pt(a, lo, -thick), wall.pt(a, hi, -thick), wall.pt(a, hi)]
            m.quad(*(p if w < z else p[::-1]), BRICK)
            continue
        m.quad(wall.pt(a, FLOOR), wall.pt(b, FLOOR), wall.pt(b, w), wall.pt(a, z), BRICK)
        low = 8.6
        m.quad(wall.pt(b, low, -thick), wall.pt(a, low, -thick),
               wall.pt(a, z, -thick), wall.pt(b, w, -thick), BRICK)
        # The coping laps over both faces of the wall.
        o, i, h = .11, -thick-.11, .2
        A, B, C, D = wall.pt(a, z, o), wall.pt(b, w, o), wall.pt(b, w, i), wall.pt(a, z, i)
        up = lambda q: (q[0], q[1], q[2]+h)
        m.quad(up(A), up(B), up(C), up(D), COPING)
        m.quad(A, B, up(B), up(A), COPING)
        m.quad(C, D, up(D), up(C), COPING)


def finial(m, x, y, z, h, r):
    if m.detail:
        m.lathe(x, y, [(r, z), (r, z+.14*h), (.5*r, z+.2*h), (r*.98, z+.42*h), (.8*r, z+.56*h),
                       (.36*r, z+.64*h), (.55*r, z+.78*h), (0, z+h)], STONE, 8)
    else:
        m.column(x, y, z, r*.8, h, STONE, 4, 0, cap=False)


def cross_window(w, s, z, width, h, on, sill=True):
    """Tall sash with one mullion and a high transom, set in plain brick."""
    w.panel(s, z, width, h, pane(on), .05)
    if w.model.detail:
        frame = "b7ad96"
        w.panel(s, z, .09, h, frame, .08)
        w.panel(s, z+h*.68, width, .09, frame, .08)
        if sill:
            w.box(s, z-.13, width+.2, .2, .13, STONE, .08)


def arched(w, s, z, width, h, on, border=.28):
    """Round-headed opening in a cast stone surround."""
    m = w.model
    if m.detail:
        w.arch(s, z-.2, width+2*border, h+.2+border, STONE, .09, 10)
        w.arch(s, z, width, h, pane(on), .13, 10)
        w.panel(s, z, .08, h-.05, "b7ad96", .16)
        w.panel(s, z+h-width/2-.05, width, .09, "b7ad96", .16)
        w.box(s, z-.36, width+.8, .3, .2, STONE, .13)
        w.box(s, z+h+border-.1, .42, .24, .42, STONE, .13)
    else:
        w.panel(s, z-.2, width+2*border, h+.4, STONE, .07)
        w.panel(s, z, width, h-.25, pane(on), .12)


def great_window(w, s, z, on):
    """Three lights below a round head, framed by an original scrolled surround."""
    m = w.model
    w.panel(s, z, 4.5, 3.7, STONE, .1)
    w.arch(s, z+2.3, 3.5, 3.0, STONE, .1, 12 if m.detail else 5)
    for side in (-1, 1):
        w.panel(s+side*1.45, z+.35, .78, 3.0, pane(False), .16)
    if not m.detail:
        w.panel(s, z+.35, 1.7, 4.0, pane(on), .16)
        return
    w.arch(s, z+.35, 1.78, 4.35, pane(on), .16, 10)
    w.panel(s, z+3.25, 1.78, .12, STONE, .2)
    w.box(s, z-.2, 5.0, .4, .24, STONE, .16)
    w.box(s, z-.95, 2.0, .22, .75, STONE, .08)
    for side in (-1, 1):
        w.box(s+side*2.14, z, .36, .34, 3.65, STONE, .15)
        roundel(w, s+side*1.92, z+3.98, .47, STONE, COPING, .27, .13, 10)
        roundel(w, s+side*1.05, z+5.12, .35, STONE, COPING, .27, .1, 10)
    w.arch(s, z+4.95, 1.1, 1.35, STONE, .22, 8)
    w.box(s, z+6.1, .3, .3, .45, STONE, .16)


def frontispiece(m, w, s):
    """Three-part entrance screen. The ornament is reduced to simple relief."""
    fine = m.detail
    bays = (-3.25, 0, 3.25)
    posts = (-4.9, -1.63, 1.63, 4.9)
    # Granite steps and a coursed lower stage with three deep doors.
    for i in range(3):
        w.box(s, FLOOR, 11.9-.3*i, 3.0-.42*i, 2.72+.16*i, "9d9488", .1)
    w.box(s, .4, 11.1, .9, 4.2, COURSED, .45)
    for i, b in enumerate(bays):
        if fine:
            w.arch(s+b, .42, 2.32, 3.36, STONE, .94, 10)
            w.arch(s+b, .42, 1.72, 3.0, "2b2521", .97, 10)
            w.panel(s+b, .42, .07, 2.6, TIMBER, 1.0)
            w.box(s+b, 3.72, .62, .2, .72, STONE, .98)
            for side in (-1, 1):
                roundel(w, s+b+side*.86, 4.06, .27, STONE, COPING, .97, .08, 8)
        else:
            w.panel(s+b, .42, 1.72, 2.85, "2b2521", .97)
    w.box(s, 4.6, 11.4, 1.16, .26, STONE, .5)
    # Window stage between four spiral columns.
    w.box(s, 4.86, 10.2, .3, 5.7, STONE, .12)
    for i, b in enumerate(bays):
        lit = i == 1
        if fine:
            w.arch(s+b, 5.3, 2.34, 4.78, "c3b89f", .3, 12)
            w.arch(s+b, 5.4, 1.92, 4.45, pane(lit), .33, 12)
            for d in (-.52, .52):
                w.panel(s+b+d, 5.4, .08, 3.95, "b7a684", .36)
            for z in (6.95, 8.85):
                w.panel(s+b, z, 1.92, .09, "b7a684", .37)
        else:
            w.panel(s+b, 5.4, 1.92, 4.2, pane(lit), .33)
    for p in posts:
        x, y = w.xy(s+p, .62)
        w.box(s+p, 4.86, .92, .92, .62, STONE, .6)
        m.column(x, y, 5.48, .33, 4.6, STONE, 8 if fine else 4, .29, cap=False)
        if fine:
            m.lathe(x, y, [(.3, 9.75), (.5, 10.22), (.5, 10.32)], STONE, 8)
            for strand in (0, pi):
                n = 14
                path = [(x+.33*cos(strand+tau*1.75*j/n), y+.33*sin(strand+tau*1.75*j/n),
                         6.45+3.2*j/n) for j in range(n+1)]
                m.rail(path, .055, "eae1cc", 3)
            m.column(x, y, 6.3, .39, .13, STONE, 8)
    w.box(s, 10.32, 10.9, .98, .85, STONE, .5)
    w.box(s, 11.17, 11.5, 1.36, .28, STONE, .58, top=COPING)
    for p in posts:
        w.box(s+p, 10.32, .84, .3, .85, STONE, 1.08)
        w.box(s+p, 11.45, .66, .66, .55, STONE, .56)
    for p in (posts[0], posts[3]):
        finial(m, *w.xy(s+p, .56), 12.0, 1.55, .33)
    # The central window climbs into the gable.
    w.box(s, 11.45, 3.3, .5, 3.1, STONE, .22)
    if fine:
        w.arch(s, 13.4, 2.5, 2.2, STONE, .48, 10)
        w.arch(s, 11.85, 1.36, 2.9, DARK, .52, 10)
        w.panel(s, 11.85, .08, 2.1, "b7a684", .56)
        w.panel(s, 13.85, 1.36, .12, "b7a684", .56)
        for side in (-1, 1):
            roundel(w, s+side*1.12, 14.35, .42, STONE, COPING, .55, .12, 10)
            # Falling side scrolls step down to the outer finials.
            path = [w.pt(s+side*(1.75+2.4*t), 11.6+2.1*(1-t)**2.2, .32) for t in (0, .2, .42, .68, 1)]
            m.rail(path, .15, STONE, 5)
            roundel(w, s+side*3.3, 12.02, .42, STONE, COPING, .4, .12, 10)
        w.arch(s, 15.1, 1.15, 1.1, STONE, .5, 8)
    else:
        w.panel(s, 11.85, 1.36, 2.6, DARK, .52)
        w.panel(s, 14.5, 1.5, 1.3, STONE, .3)
    for side in (-1, 1):
        x, y = w.xy(s+side*1.63, .5)
        w.box(s+side*1.63, 12.0, .52, .5, 1.9, STONE, .48)
        finial(m, x, y, 13.9, 1.35, .29)
    finial(m, *w.xy(s, .36), 16.0, .75, .24)


def cross_roof(m):
    """Two equal gabled ranges meet in four clean valleys."""
    x, y, h = CX, CY, HALF
    ends = ((EAST-.5, 1, 0), (WEST+.5, -1, 0), (NORTH-.5, 0, 1), (SOUTH+.5, 0, -1))
    for end, u, v in ends:
        for t in (-1, 1):
            if u:
                p = [(x, y, RIDGE), (end, y, RIDGE), (end, y+t*h, EAVE), (x+u*h, y+t*h, EAVE)]
                turn = u*t
            else:
                p = [(x, y, RIDGE), (x, end, RIDGE), (x+t*h, end, EAVE), (x+t*h, y+v*h, EAVE)]
                turn = -v*t
            m.quad(*(p if turn > 0 else p[::-1]), TILE)
            # Shaded eave below the last row of tile.
            q = [p[2], p[3]] if turn > 0 else [p[3], p[2]]
            m.quad((*q[1][:2], EAVE-.24), (*q[0][:2], EAVE-.24), q[0], q[1], TIMBER)
            dx, dy = (0, -.55*t) if u else (-.55*t, 0)
            f = [(a+dx, b+dy, EAVE-.24) for a, b, _ in q]
            m.quad((*q[0][:2], EAVE-.24), (*q[1][:2], EAVE-.24), f[1], f[0], TIMBER)
    if m.detail:
        r = .13
        m.beam((WEST+.5, y, RIDGE+.03), (EAST-.5, y, RIDGE+.03), r, "96483a", 5)
        m.beam((x, SOUTH+.5, RIDGE+.03), (x, NORTH-.5, RIDGE+.03), r, "96483a", 5)


def low_roofs(m):
    """Stair and aisle roofs that lean against the tall walls."""
    x0, x1 = CX-9.1, CX+9.1
    wall = 5.9
    for t in (-1, 1):
        inner, outer = CY+t*wall, CY+t*(8.95 if t > 0 else 7.8)
        # East aisles. Their roofs reach the front gable.
        a = [(x1-.6, inner, 11.4), (x1-.6, outer, 9.75), (EAST-.4, outer, 9.75), (EAST-.4, inner, 11.4)]
        m.quad(*(a if t < 0 else a[::-1]), TILE)
        path = [(x1, outer), (EAST-.4, outer)]
        w = m.wall(*(path if t < 0 else path[::-1]))
        m.quad(w.pt(0, FLOOR), w.pt(w.length, FLOOR), w.pt(w.length, 9.75), w.pt(0, 9.75), BRICK)
        for i, s in enumerate((2.0, 5.6)):
            cross_window(w, s, 3.5, 1.0, 2.2, t < 0 and i == 1)
        # Stair ends beside the front carry a level parapet.
        yy = CY+t*8.35
        m.box(18.2, yy, FLOOR, 4.5, 2.0, 10.5-FLOOR, BRICK, top="9c8a71", bottom=False)
        if m.detail:
            m.box(18.2, CY+t*9.25, 10.5, 4.6, .3, .28, COPING)
        # Aisles along the transepts, on both sides of each arm.
        for side in (-1, 1):
            u, v = CX+side*wall, CX+side*9.0
            y0, y1 = CY+t*wall, (NORTH-.4 if t > 0 else SOUTH+.4)
            p = [(u, y0, 11.4), (v, y0, 9.65), (v, y1, 9.65), (u, y1, 11.4)]
            m.quad(*(p if side*t > 0 else p[::-1]), TILE)
    for x, side in ((x0+.1, -1), (x1-.1, 1)):
        m.box(x-side*1.5, CY, FLOOR, 3.0, NORTH-SOUTH-.8, 9.65-FLOOR, BRICK, top=False, bottom=False)


def transept_front(m, w, street):
    """The matching north and south ends, with a row of plain windows."""
    mid = w.length/2
    great_window(w, mid, 8.0, street)
    low = 3.1 if street else 2.5
    for i, (d, width) in enumerate(((-3.55, 1.05), (-2.05, 1.05), (0, 1.55), (2.05, 1.05), (3.55, 1.05))):
        cross_window(w, mid+d, low, width, 2.6, i == (1 if street else 3))
    for d in (-6.75, 6.75):
        arched(w, mid+d, low, 1.0, 2.9, False)
    for d in (-6.75, -3.55, -2.05, 0, 2.05, 3.55, 6.75):
        w.panel(mid+d, .55 if street else -.65, 1.2, .72, DARK, .05)
    if m.detail:
        w.box(mid, low-.7, w.length-.1, .12, .14, "a68a60", .04)


def west_stair(m):
    """Stair tower and walled areaway where the alley meets 22nd Street."""
    x, y, w, d = -9.0, 16.5, 5.0, 3.7
    ring = rectangle(x, y, w, d)
    m.prism(ring, FLOOR, 8.4, BRICK, cap="a79a84")
    for f in m.walls(ring):
        f.box(f.length/2, 8.4, f.length, .3, .72, BRICK, -.15, top=COPING)
    north, west = m.wall((x+w/2, y+d/2), (x-w/2, y+d/2)), m.wall((x-w/2, y+d/2), (x-w/2, y-d/2))
    # Rounded parapet over the west face.
    n = 8 if m.detail else 4
    crest = [(d/2+1.45*cos(pi*i/n), 9.12+.72*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, q) in zip(crest, crest[1:]):
        for out in (.01, -.31):
            p = [west.pt(d/2, 9.1, out), west.pt(a, z, out), west.pt(b, q, out)]
            m.tri(*(p if out > 0 else p[::-1]), BRICK)
        m.quad(west.pt(a, z, .04), west.pt(a, z, -.34), west.pt(b, q, -.34), west.pt(b, q, .04), COPING)
    if m.detail:
        west.arch(d/2, 5.7, .95, 1.8, DARK, .06, 8)
    else:
        west.panel(d/2, 5.7, .95, 1.6, DARK, .06)
    cross_window(west, d/2, 2.7, .95, 1.5, True)
    cross_window(north, 1.3, 4.1, .9, 1.6, False)
    north.panel(3.4, .1, 1.1, 2.15, TIMBER, .05)
    north.box(3.4, 2.65, 2.1, 1.1, .16, TILE, .55)
    # Tile slope between the tower and the west arm.
    y0, y1 = CY+5.85, y-d/2
    m.quad((-11.9, y0, 5.3), (CX-9.1, y0, 8.4), (CX-9.1, y1, 8.4), (-11.9, y1, 5.3), TILE)
    m.quad((-11.9, y1, FLOOR), (-11.9, y0, FLOOR), (-11.9, y0, 5.3), (-11.9, y1, 5.3), BRICK)
    m.box(-12.75, 15.7, FLOOR, 1.9, 2.0, 3.7-FLOOR, BRICK, top="8f8169", bottom=False)


def classroom_wing(m):
    """Two floors along the alley under a tiled hip, with a bay on the play yard."""
    m.box(-8.15, -12.9, FLOOR, 12.1, 28.2, 5.2-FLOOR, BRICK, top=False, bottom=False)
    m.box(-4.7, -22.5, FLOOR, 7.9, 8.8, 5.18-FLOOR, BRICK, top=False, bottom=False)
    # The main hip dies into the south wall of the church.
    x, e, z0, z1 = -8.05, 6.35, 5.1, 8.85
    y0, y1 = -27.4, CY-5.9
    r0 = y0+e
    m.quad((x+e, y0, z0), (x+e, y1, z0), (x, y1, z1), (x, r0, z1), TILE)
    m.quad((x-e, y1, z0), (x-e, y0, z0), (x, r0, z1), (x, y1, z1), TILE)
    m.tri((x-e, y0, z0), (x+e, y0, z0), (x, r0, z1), TILE)
    hip(m, -5.2, -22.5, z0+.02, 10.4, 9.75, 2.85, TILE, ridge=.8)
    m.box(x, (y0+y1)/2, z0-.2, 2*e, y1-y0, .19, TIMBER, top=False)
    m.box(-5.2, -22.5, z0-.2, 10.4, 9.75, .2, TIMBER, top=False)
    bay = [(-1.0, -24.6), (.1, -24.6), (.95, -23.5), (.95, -21.5), (.1, -20.4), (-1.0, -20.4)]
    m.prism(bay, FLOOR, 6.75, BRICK, cap="c9c0ac")
    for i, f in enumerate(m.walls(bay)[1:4]):
        for j, z in enumerate((-.35, 3.0)):
            cross_window(f, f.length/2, z, f.length*.66, 1.75, (i, j) == (1, 1))
        if m.detail:
            f.box(f.length/2, 6.75, f.length+.1, .3, .2, COPING, -.05)
    yard = m.wall((-2.1, -17.9), (-2.1, SOUTH))
    for j, z in enumerate((-.3, 3.05)):
        for i, s in enumerate((2.5, 6.0, 9.4)):
            if j == 0 and i == 2:
                continue
            for k in (-1, 0, 1):
                cross_window(yard, s+k*.86, z, .74, 1.6, (i, j) in ((1, 1), (0, 0)), False)
    yard.panel(9.4, -1.1, 1.25, 2.25, TIMBER, .05)
    yard.box(9.4, 1.5, 2.3, 1.2, .18, TILE, .6)
    alley = m.wall((-14.2, CY-5.6), (-14.2, -27.0))
    for j, z in enumerate((-.45, 3.0)):
        for i in range(8):
            if j == 0 and i == 1:
                alley.panel(2+3.45*i, -1.35, 1.9, 2.4, "8f979a", .05)
                continue
            cross_window(alley, 2+3.45*i, z, 1.5, 1.6, (i, j) in ((3, 1), (6, 0)), False)
    south = m.wall((-14.2, -27.0), (-.75, -26.9))
    for i, s in enumerate((2.6, 6.7, 10.8)):
        cross_window(south, s, 3.0, 1.2, 1.6, i == 0, False)
    # Masonry stack through the south pitch.
    m.box(-5.0, -18.9, 5.6, 1.15, 1.3, 4.3, BRICK, top=False, bottom=False)
    m.box(-5.0, -18.9, 9.85, 1.4, 1.55, .25, COPING, top="40382f")


def yard_fence(m):
    """Slim iron railing between the Guadalupe walk and the play yard."""
    a, b, x = -26.4, -3.4, 20.2
    n = 13
    for i in range(n+1):
        y = a+(b-a)*i/n
        m.box(x, y, -.75, .09, .09, 2.05, "2d3130", bottom=False)
    for z in (-.05, 1.12):
        m.wire((x, a, z), (x, b, z), .025, "2d3130")
    for i in range(n*8):
        y = a+(b-a)*(i+.5)/(n*8)
        m.wire((x, y, -.4), (x, y, 1.2), .011, "2d3130")


def build(m):
    x, y, h = CX, CY, 5.9
    # Tall cruciform walls rise behind the lower aisles.
    plan = [(x+h, SOUTH+.4), (x+h, y-h), (EAST-.4, y-h), (EAST-.4, y+h), (x+h, y+h), (x+h, NORTH-.4),
            (x-h, NORTH-.4), (x-h, y+h), (WEST+.4, y+h), (WEST+.4, y-h), (x-h, y-h), (x-h, SOUTH+.4)]
    m.prism(plan, FLOOR, EAVE+.24, BRICK, cap=False)
    low_roofs(m)
    cross_roof(m)

    front = m.wall((EAST, y-9.4), (EAST, y+9.4))
    north = m.wall((x+9.15, NORTH), (x-9.15, NORTH))
    south = m.wall((x-9.15, SOUTH), (x+9.15, SOUTH))
    back = m.wall((WEST, y+6.1), (WEST, y-6.1))
    peak = RIDGE+.62
    gable(m, front, 9.4, [(9.4, 10.9), (8.2, 10.9), (5.75, 12.35), (5.75, 14.9), (5.1, 14.95), (0, peak)])
    for w in (north, south):
        gable(m, w, 9.15, [(9.15, 10.2), (8.1, 10.4), (5.95, 11.75), (5.95, 14.6), (5.3, 14.65), (0, peak)])
    gable(m, back, 6.1, [(6.1, 14.5), (5.4, 14.6), (0, peak)])

    frontispiece(m, front, 9.4)
    transept_front(m, north, True)
    transept_front(m, south, False)
    for s in (3.3, 8.9):
        cross_window(back, s, 9.9, .9, 2.2, False)

    west_stair(m)
    classroom_wing(m)

    # The broad boiler stack is the highest point on the site.
    sx, sy = -10.45, 1.1
    m.box(sx, sy, 8, 2.15, 1.9, 10.75, BRICK, top=False, bottom=False)
    m.box(sx, sy, 18.75, 2.4, 2.15, .28, COPING, top="51483d")
    for d in (-.35, .45):
        m.column(sx+.35+d*.6, sy+d*.9, 19.03, .24, 1.65, "a45b42", 8 if m.detail else 4)

    if m.detail:
        yard_fence(m)
        for a, b in ((x+5.97, 14.2), (x+5.97, -1.2), (x-5.97, 14.2)):
            m.box(a, b, 11.0, .13, .13, 2.3, metal("4c4740"), bottom=False)
    # The two street trees that flank the entrance.
    with m.drape():
        m.tree(25.7, -6.2, 0, 11.2, "oak")
        m.tree(25.7, 19.4, 0, 9.4, "oak")
    for d in (-3.25, 0, 3.25):
        m.light(EAST+1.5, y+d, 3.0, 3.4, "ffc880")
    m.light(-1.3, -8.4, 1.2, 3.0, "ffc880")
