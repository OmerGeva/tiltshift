"""Parlin, Calhoun and Homer Rainey Halls · west range of the South Mall, Austin.

One surveyed structure: three tiled wings facing the mall, joined by two lower
flat-roofed links with arcaded walks on the garden side.
"""
from math import cos, pi, sin
from art import ashlar, clay, glass, lit_stone, metal, rectangle, standing_seam, warm
from details import hip

PLACE = {'name': 'Parlin, Calhoun and Rainey Halls',
 'at': [-97.7401876, 30.2844904],
 'angle': -5.13,
 'group': 'building',
 'view': [4, 0, 7, 18.42, 50, -52],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [4, .75, 22]}

STONE = ashlar("e6d8b9")
SMOOTH = lit_stone("eee2c6")
TRIM = "f2e8d0"
TILE = clay("be5e3d")
RIDGE = "b4553a"
COPPER = metal("4d5a52")
IRON = metal("55564f")
TIMBER = "a58a63"
DARK = glass("40535e")
ROOM = warm("4b5a5f")
DOOR = "74432d"
SHADE = "8d8069"
BASE = -5.5


def occupied(i, j, k):
    """Fixed scatter of rooms in use, about one in six at either scale."""
    return (i*7+j*11+k*5+i*j*3) % 13 in (0, 5)


def opening(w, s, z, width, h, lit=False, frame=True):
    m = w.model
    pane = ROOM if lit else DARK
    if not m.detail:
        w.panel(s, z, width, h, pane, .07)
        return
    if frame:
        w.panel(s, z-.24, width+.5, h+.48, TRIM, .05)
        w.panel(s, z-.24, width+.62, .16, SMOOTH, .15)
    w.panel(s, z, width, h, pane, .09)
    w.panel(s, z, .08, h, TRIM, .12)
    for i in range(1, 3 if h > 2.7 else 2):
        w.panel(s, z+h*i/(3 if h > 2.7 else 2)-.04, width, .08, TRIM, .12)


def segment_arch(w, s, z, width, h, rise, out, steps):
    """Points across the head of a shallow segmental arch."""
    return [w.pt(s-width/2+width*i/steps, z+h-rise+rise*sin(pi*i/steps)**.8, out)
            for i in range(steps+1)]


def arcade(m, a, b, z, spring, top, count, width, depth, rise=.62):
    """Open bay fronts. Shallow piers stand clear of the walk of given depth."""
    w = m.wall(a, b)
    step = w.length/count
    n = 6 if m.detail else 2
    thick = min(.62, depth)
    for j in range(count+1):
        lo = 0 if j == 0 else j*step-(step-width)/2
        hi = w.length if j == count else j*step+(step-width)/2
        m.quad(w.pt(lo, BASE), w.pt(hi, BASE), w.pt(hi, top), w.pt(lo, top), SMOOTH)
        for u, turn in ((lo, 1), (hi, 0)):
            if 0 < u < w.length:
                p = [w.pt(u, BASE), w.pt(u, BASE, -thick), w.pt(u, top, -thick), w.pt(u, top)]
                m.quad(*(p[::-1] if turn else p), TRIM)
        if m.detail:
            m.quad(w.pt(hi, BASE, -thick), w.pt(lo, BASE, -thick),
                   w.pt(lo, top, -thick), w.pt(hi, top, -thick), SMOOTH)
    for j in range(count):
        s = (j+.5)*step
        front = segment_arch(w, s, z, width, spring+rise-z, rise, 0, n)
        back = segment_arch(w, s, z, width, spring+rise-z, rise, -thick, n)
        for i in range(n):
            p, q = front[i], front[i+1]
            m.quad(p, q, (q[0], q[1], top), (p[0], p[1], top), SMOOTH)
            m.quad(back[i], back[i+1], q, p, TRIM)


def roof(m, x0, x1, y, half, eave, ridge):
    """Projecting timber eave, gutter line and low pan-tile hip."""
    cx, wide = (x0+x1)/2, x1-x0
    m.box(cx, y, eave-.34, wide-.1, 2*half-.1, .2, TIMBER)
    m.box(cx, y, eave-.14, wide+.12, 2*half+.12, .2, COPPER)
    hip(m, cx, y, eave+.06, wide, 2*half, ridge-eave-.06, TILE)
    run = wide/2-half
    m.wire((cx-run, y, ridge), (cx+run, y, ridge), .13, RIDGE)
    if m.detail:
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.wire((cx+sx*wide/2, y+sy*half, eave+.1), (cx+sx*run, y, ridge), .12, RIDGE)


def dormer(m, x, y, nx, ny, sill, peak, width, back, arched=False, lit=False):
    """Dormer whose face is centred at x,y and looks along nx,ny."""
    tx, ty = -ny, nx
    w = m.wall((x-tx*width/2, y-ty*width/2), (x+tx*width/2, y+ty*width/2))
    s = width/2
    if arched:
        spring = peak-.42
        n = 5 if m.detail else 3
        head = [(s-width*.5*cos(pi*i/n), spring+.42*sin(pi*i/n)) for i in range(n+1)]
        skin = COPPER
    else:
        spring = peak-.62
        head = [(-.22, spring), (s, peak), (width+.22, spring)]
        skin = "dccbab"
    w.box(s, sill-.6, width, back, spring-sill+.6, skin, -back/2, top=False)
    for (u, h), (v, k) in zip(head, head[1:]):
        m.quad(w.pt(u, h, .18), w.pt(v, k, .18), w.pt(v, k, -back), w.pt(u, h, -back),
               standing_seam("6f8377") if arched else TILE)
        m.tri(w.pt(s, spring, .02), w.pt(v, k, .02), w.pt(u, h, .02), skin)
    w.panel(s, sill+.12, width*.62, spring-sill-.16, ROOM if lit else DARK, .05)
    if m.detail:
        w.panel(s, sill+.12, .09, spring-sill-.16, TRIM, .08)
        w.panel(s, sill+.02, width*.72, .1, TRIM, .09)


def quoins(m, x0, x1, y0, y1, z, top):
    for x in (x0, x1):
        for y in (y0, y1):
            u, v = x-.72*(1 if x == x1 else -1), y-.72*(1 if y == y1 else -1)
            if m.detail:
                n = round((top-z)/.98)
                for i in range(n):
                    m.box(u, v, z+i*(top-z)/n, 1.66, 1.66, (top-z)/n-.15, SMOOTH)
            else:
                m.box(u, v, z, 1.64, 1.64, top-z, SMOOTH)


def brackets(m, wall, eave):
    if not m.detail:
        return
    n = round(wall.length/1.75)
    for j in range(n):
        wall.box((j+.5)*wall.length/n, eave-.62, .2, 1, .28, TIMBER, .5)


def pediment(w, s, z, width):
    """Plain broken segmental hood. Its carved centre is reduced to a boss."""
    m = w.model
    n = 5 if m.detail else 2
    w.box(s, z-.5, width, .3, .28, TRIM, .15)
    for side in (-1, 1):
        def p(i, r):
            a = pi*(.12+.27*i/n)
            return s-side*cos(a)*width*.54*r, z-.52+sin(a)*width*.44*r
        for i in range(n):
            a, b, c, d = p(i, .8), p(i+1, .8), p(i+1, 1), p(i, 1)
            face = [w.pt(*q, .3) for q in (a, b, c, d)]
            m.quad(*(face if side < 0 else face[::-1]), TRIM)
            top = [w.pt(*d, .3), w.pt(*c, .3), w.pt(*c), w.pt(*d)]
            m.quad(*(top if side < 0 else top[::-1]), TRIM)
    if m.detail:
        w.box(s, z-.1, .72, .24, .72, TRIM, .12)


def balcony(w, s, z, width):
    m = w.model
    w.box(s, z-.26, width, 1.3, .26, TRIM, .65)
    w.box(s, z-.62, width*.84, .8, .36, SMOOTH, .4)
    path = [w.xy(s-width/2+.08, 0), w.xy(s-width/2+.08, 1.22),
            w.xy(s+width/2-.08, 1.22), w.xy(s+width/2-.08, 0)]
    for a, b in zip(path, path[1:]):
        for h in (.12, .98):
            m.wire((*a, z+h), (*b, z+h), .035, IRON)
        run = m.wall(a, b)
        n = max(1, round(run.length/(.36 if m.detail else 2.4)))
        for j in range(n+1):
            m.wire(run.pt(j*run.length/n, z), run.pt(j*run.length/n, z+.98), .024, IRON)


def entrance(w, s, z, top):
    """Rusticated surround, paired wooden doors and two wall lanterns."""
    m = w.model
    for side in (-1, 1):
        w.box(s+side*1.72, z-.3, .95, .26, top-z-.35, SMOOTH, .13)
        x = s+side*1.72
        w.box(x, z+1.75, .3, .3, .75, IRON, .42)
        w.panel(x, z+1.85, .2, .5, warm("d9c08c"), .59)
        m.light(*w.pt(x, z+2.1, .8), 4.2, "ffce8d")
    w.panel(s, z, 2.3, top-z-.65, TRIM, .05)
    w.panel(s, z, 1.7, 2.5, DOOR, .1)
    if m.detail:
        for side in (-1, 1):
            for j in range(4):
                w.panel(s+side*.42, z+.3+j*.52, .5, .34, DARK, .13)
        w.panel(s, z, .06, 2.5, "3f2a20", .13)
        for j in range(3):
            w.box(s, z-.18*(j+1)-.5, 3.4+j*.5, .42, .68, "cdbfa4", .22+.4*j)


def flank(w, count, rows, seed, *, skip=(), margin=1.9):
    """A long elevation. Each row is sill, height and width."""
    step = (w.length-2*margin)/count
    for k, (z, h, width) in enumerate(rows):
        for j in range(count):
            if (k, j) not in skip:
                opening(w, margin+(j+.5)*step, z, width, h, occupied(j, k, seed))


def shell(m, x0, x1, y0, y1, z, eave, belt, *, bottom=False):
    plan = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    m.prism(plan, z, belt, STONE, cap=False, bottom=bottom)
    m.prism(plan, belt, eave-.34, SMOOTH, cap=False)
    walls = m.walls(plan)
    for w in walls:
        w.box(w.length/2, belt-.12, w.length+.24, .2, .24, TRIM, .02)
        brackets(m, w, eave)
    return walls


def parlin(m):
    x0, x1, y0, y1, eave, ridge = -17.7, 26.2, 38.5, 55.1, 16.5, 20.95
    south, east, north, west = shell(m, x0, x1, y0, y1, BASE, eave, 12.35)
    quoins(m, x0, x1, y0, y1, 3.1, 12.2)
    for w in (south, east, north, west):
        w.box(w.length/2, BASE, w.length+.18, .2, 3.05-BASE, SMOOTH, 0)
    # East end facing the mall: three storeys around a tall central bay.
    s = east.length/2
    entrance(east, s, 3.3, 7.6)
    balcony(east, s, 8, 10.6)
    east.panel(s, 8, 3.2, 4.1, TRIM, .04)
    opening(east, s, 8.15, 1.75, 3.6, True)
    pediment(east, s, 12.4, 3.7)
    for side in (-1, 1):
        for k, (z, h) in enumerate(((5.05, 2.05), (8.85, 2.4), (12.95, 1.6))):
            opening(east, s+side*4, z, 1.45, h, occupied(side+2, k, 1))
    rows = [(4.9, 2.1, 1.4), (8.85, 2.4, 1.4), (12.95, 1.6, 1.4)]
    flank(north, 11, rows, 2)
    # The link covers the western third below its roof.
    cover = {(k, j) for k in (0, 1, 2) for j in range(4)}
    flank(south, 11, rows, 3, skip=cover)
    flank(m.wall((-1, y0), (x1, y0)), 7, [(2.35, 1.35, 1.3)], 5, margin=1)
    flank(west, 4, rows, 4)
    roof(m, -19, 27.5, 46.8, 9.6, eave, ridge)
    for i, x in enumerate((-7, .6, 8.1, 15.8)):
        dormer(m, x, 46.8-7.4, 0, -1, 17.65, 19.7, 2.1, 4.6, lit=i == 2)
        dormer(m, x, 46.8+7.4, 0, 1, 17.65, 19.7, 2.1, 4.6, lit=i == 0)
    dormer(m, 25.7, 46.8, 1, 0, 17.35, 19.05, 2.8, 3.6)
    dormer(m, -17.2, 46.8, -1, 0, 17.35, 19.05, 2.8, 3.6)


def calhoun(m):
    x0, x1, y0, y1, eave, ridge = -23.1, 26.2, -6.7, 8.2, 17, 21
    floor, head = 1, 5.25
    # The mall end and exposed parts of both flanks sit over an open walk.
    m.prism([(x0, y0), (2.6, y0), (2.6, y1), (x0, y1)], BASE, head, STONE, cap=False)
    m.box(12.8, .75, BASE, 20.4, y1-y0-4.8, head-BASE, SHADE, top=False, bottom=False)
    m.box((23+x1)/2-.05, .75, BASE, x1-23-.1, y1-y0-.1, floor-BASE, SMOOTH, top="c9bda4", bottom=False)
    for y in (y0+1.25, y1-1.25):
        m.box(12.8, y, BASE, 20.4, 2.3, floor-BASE, SMOOTH, top="c9bda4", bottom=False)
    arcade(m, (x1, y0), (x1, y1), floor, 3.75, head, 5, 1.95, 3.2)
    arcade(m, (x1, y1), (2.6, y1), floor, 3.75, head, 9, 1.75, 2.4)
    arcade(m, (2.6, y0), (x1, y0), floor, 3.75, head, 9, 1.75, 2.4)
    south, east, north, west = shell(m, x0, x1, y0, y1, head, eave, 13.15, bottom=True)
    quoins(m, x0, x1, y0, y1, 5.5, 13)
    for w in (south, east, north, west):
        w.box(w.length/2, head-.05, w.length+.3, .24, .3, TRIM, .03)
    s = east.length/2
    balcony(east, s, 6.15, 7.4)
    east.panel(s, 6.15, 3.1, 6.3, TRIM, .04)
    opening(east, s, 6.35, 1.7, 5.2, True)
    pediment(east, s, 13, 3.6)
    for side in (-1, 1):
        for k, (z, h) in enumerate(((6.55, 1.75), (10.1, 1.75), (14, 1.55))):
            opening(east, s+side*4.7, z, 1.3, h, occupied(side+2, k, 7))
    rear = m.wall((23, y0+2.4), (23, y1-2.4))
    for side in (-1, 1):
        rear.panel(rear.length/2+side*1.45, floor, 1.75, 2.7, DOOR, .06)
        if m.detail:
            for i in (-1, 1):
                rear.panel(rear.length/2+side*1.45+i*.4, floor+1.1, .46, 1.1, ROOM, .1)
        m.light(24.4, .75+side*3, 3.9, 5.2, "ffcf91")
    for x in (3, 13):
        m.light(x, 7.2, 3.9, 5, "ffcf91")
    rows = [(6.55, 2, 1.3), (10.1, 2, 1.3), (14, 1.55, 1.3)]
    flank(north, 13, rows, 8, skip={(k, j) for k in range(3) for j in range(8, 12) if k < 2 or j > 7})
    flank(south, 13, rows, 9, skip={(0, j) for j in range(1, 7)})
    flank(west, 4, [(1.5, 2.1, 1.3)]+rows, 10)
    west.model.prism(rectangle(x0+.05, .75, .1, 14.9), BASE, .9, SMOOTH)
    roof(m, -24.4, 27.5, .75, 8.7, eave, ridge)
    for i, x in enumerate((-11.2, -2, 7, 16.2)):
        dormer(m, x, .75-6.5, 0, -1, 18.1, 19.9, 2.1, 4.1, lit=i == 1)
        dormer(m, x, .75+6.5, 0, 1, 18.1, 19.9, 2.1, 4.1, lit=i == 3)
    dormer(m, 25.8, .75, 1, 0, 17.85, 19.5, 2.8, 3.6)
    dormer(m, -22.7, .75, -1, 0, 17.85, 19.5, 2.8, 3.6)
    # Low terrace on the south garden, measured just above the lawn.
    m.box(9, -9, BASE, 12, 3.6, .45-BASE, SMOOTH, top="c9bda4")


def rainey(m):
    x0, x1, y0, y1, eave, ridge = -18.1, 26.1, -54.3, -38.5, 11.5, 15.65
    south, east, north, west = shell(m, x0, x1, y0, y1, BASE, eave, 8.6)
    quoins(m, x0, x1, y0, y1, -.9, 8.4)
    for w in (south, east, north, west):
        w.box(w.length/2, BASE, w.length+.18, .2, -.95-BASE, SMOOTH, 0)
    s = east.length/2
    entrance(east, s, -.95, 2.9)
    balcony(east, s, 3.35, 9.8)
    east.panel(s, 3.35, 3.2, 5, TRIM, .04)
    opening(east, s, 3.5, 1.7, 3.95, True)
    pediment(east, s, 8.75, 3.8)
    for side in (-1, 1):
        opening(east, s+side*3.75, .35, 1.4, 2.1, side > 0)
        opening(east, s+side*3.75, 3.55, 1.45, 3.4)
    rows = [(.3, 2, 1.3), (3.95, 3.1, 1.3)]
    flank(south, 11, rows, 12, skip={(0, 5), (1, 5)})
    s = south.length/2
    south.panel(s, 3.35, 3.1, 5, TRIM, .04)
    opening(south, s, 3.6, 1.7, 3.85)
    pediment(south, s, 8.75, 3.7)
    entrance(south, s, -.95, 2.9)
    flank(north, 11, rows, 13, skip={(k, j) for k in (0, 1) for j in range(6, 11)})
    flank(west, 4, rows, 14)
    roof(m, -19.4, 27.4, -46.4, 9.2, eave, ridge)
    # Curved metal dormers, unlike the tiled ones to the north.
    for i, x in enumerate((-7, 4.5, 15.7)):
        dormer(m, x, -46.4-7, 0, -1, 12.3, 13.35, 1.75, 3.2, True, i == 1)
    for x in (-10.9, 12.4, 19.7):
        dormer(m, x, -46.4+7, 0, 1, 12.3, 13.35, 1.75, 3.2, True)
    dormer(m, 1, -46.4+7.5, 0, 1, 12.2, 13.95, 2, 4.4, True)
    dormer(m, 26.3, -46.4, 1, 0, 12.1, 14.05, 2, 4.2, True, True)
    dormer(m, -18.2, -46.4, -1, 0, 12.1, 14.05, 2, 4.2, True)


def link(m, x0, x1, y0, y1, deck, parapet, rows, bays, seed, walk):
    """Flat-roofed connecting range with a lean-to arcade along the garden."""
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(cx, cy, BASE, w, d, deck-BASE, STONE, top="c2c3be", bottom=False)
    for x in (x0, x1):
        inner = .2 if x == x0 else -.2
        m.box(x+inner, cy, deck, .42, d, parapet-deck, SMOOTH, top=TRIM, bottom=False)
    west, east = m.wall((x0, y1), (x0, y0)), m.wall((x1, y0), (x1, y1))
    for k, w in enumerate((west, east)):
        w.box(d/2, deck-.45, d, .18, .28, TRIM, .09)
        flank(w, bays, rows if k == 0 else rows[1:], seed+k, margin=.7)
        if m.detail:
            for j in range(bays+1):
                w.panel(.7+j*(d-1.4)/bays, rows[k][0]-.5, .5, deck-.5-rows[k][0], SMOOTH, .06)
    out, floor, low, high = walk
    m.box((x1+out-.1)/2, cy, BASE, out-.1-x1, d, floor-BASE, SMOOTH, top="c9bda4", bottom=False)
    east.panel(d/2, floor, d, low-floor, SHADE, .03)
    arcade(m, (out, y0), (out, y1), floor, low-1.05, low-.12, bays, 2.05, .5, .55)
    m.quad((out+.25, y0, low), (out+.25, y1, low), (x1, y1, high), (x1, y0, high),
           standing_seam("a5a59b"))
    m.box(out+.1, cy, low-.14, .4, d, .12, TRIM)
    for j in (1, bays//2, bays-2):
        m.light((x1+out)/2, y0+(j+.5)*d/bays, low-.9, 4.6, "ffcf91")


def build(m):
    parlin(m)
    calhoun(m)
    rainey(m)
    # Taller north link, four levels to the west; two-storey south link.
    link(m, -17.3, -4.3, 8.2, 38.5, 14.8, 15.3,
         [(1.75, 1.8, 1.7), (5.5, 2, 1.7), (8.6, 1.9, 1.7), (11.7, 1.8, 1.7)], 8, 20,
         (-.5, 1.75, 4.2, 5.1))
    link(m, -18.1, -.7, -38.5, -6.7, 8.25, 9.2,
         [(0, 2.1, 1.7), (4.6, 2.1, 1.7)], 8, 23, (2.7, .15, 2.6, 3.8))
    # One low roof unit in the lidar, also a dark mark on the overhead photograph.
    m.box(-9.3, -14.5, 8.25, 2, 2, .8, "8f9592", top="70777a")
