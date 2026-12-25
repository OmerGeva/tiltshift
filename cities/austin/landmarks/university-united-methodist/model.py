"""University United Methodist Church · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, circle, clay, glass, rectangle, warm

PLACE = dict(name='University United Methodist Church', at=[-97.7412191, 30.2879324],
             angle=-5, group='attraction', view=[-1, -2, 9, 19.45, 56, 38], detail=62,
             anchor=[3.6, -10.05, 24.2], replace=[[-.5, .3, 4, 4]])

STONE = ashlar('e6d9bb')
ROUGH = ashlar('d8c9a8')
TRIM = 'efe5cc'
JOINT = 'cdbd9b'
TILE = clay('b9624a')
RIDGE = 'a4523a'
WOOD = '74302a'
IRON = '3c3b3d'
DARK = glass('33424a')
STAINED = glass('4a6470')
GLOW = warm('b98f58')
BASE = -1.6

# Roof planes. Eave and ridge heights are the laser returns over 180.0 m.
RIDGE_Z, EAVE_Z, SLAB = 15.1, 9.82, .27
TR = (-18.8, 18.6, -9.8, 8.0)     # east-west gable, including the overhang
NS = (-14.5, 4.1, -13.6, 12.1)    # north-south gable
TX, TY, TW = 3.6, -10.05, 6.6     # tower
LX, LY = -5.2, -.9                # lantern over the crossing


def slab(m, a, b, c, d, paint, t=SLAB, skip=()):
    """A tiled plane with timber soffit and edges. Corners are counterclockwise."""
    low = [(x, y, z-t) for x, y, z in (a, b, c, d)]
    top = [a, b, c, d]
    m.quad(a, b, c, d, paint)
    m.quad(low[3], low[2], low[1], low[0], WOOD)
    for i in range(4):
        if i not in skip:
            j = (i+1) % 4
            m.quad(low[i], low[j], top[j], top[i], IRON)


def body(m, x0, x1, y0, y1, za, zb, paint, z=BASE, skip=()):
    """Walls below a shed. The top runs from za on the south to zb on the north."""
    p = [(x0, y0, za), (x1, y0, za), (x1, y1, zb), (x0, y1, zb)]
    for i in range(4):
        if i not in skip:
            a, b = p[i], p[(i+1) % 4]
            m.quad((*a[:2], z), (*b[:2], z), b, a, paint)


def gable_wall(m, a, b, z, eave, peak, paint):
    m.quad((*a, z), (*b, z), (*b, eave), (*a, eave), paint)
    m.tri((*a, eave), (*b, eave), ((a[0]+b[0])/2, (a[1]+b[1])/2, peak), paint)


def ring(w, s, z, r0, r1, out, paint, n=12, other=None, sweep=pi):
    """Flat arched band in a wall plane, for voussoirs and tracery."""
    def at(j, r):
        a = sweep*j/n
        return w.pt(s+r*cos(a), z+r*sin(a), out)
    for j in range(n):
        w.model.quad(at(j, r0), at(j, r1), at(j+1, r1), at(j+1, r0),
                     other if other and j % 2 else paint)


def arched(w, s, z, width, h, fill, *, surround=.34, sill=True):
    """Round-headed opening, dressed reveal and rock-faced voussoirs."""
    m = w.model
    if m.detail:
        ring(w, s, z+h-width/2, width/2, width/2+surround+.3, .05, TRIM, 9, JOINT)
    w.arch(s, z, width+.26, h+.13, TRIM, .09, 10 if m.detail else 6)
    w.arch(s, z, width, h, fill, .13, 10 if m.detail else 6)
    if m.detail:
        w.panel(s, z+h-width/2-.05, width, .11, IRON, .17)
        if sill:
            w.box(s, z-.2, width+.5, .3, .2, TRIM, .08)


def opening(w, s, z, width, h, fill):
    w.panel(s, z, width, h, fill, .1)
    if w.model.detail:
        w.panel(s, z+h, width+.3, .24, TRIM, .1)
        w.panel(s, z+h*.5, width, .08, IRON, .14)
        w.box(s, z-.17, width+.34, .26, .17, TRIM, .07)


def rose(w, s, z, width, h):
    """Large stained-glass lunette with three arched lights and an outer band."""
    m, r = w.model, width/2
    spring = z+h-r
    w.arch(s, z, width+.66, h+.33, TRIM, .08, 18 if m.detail else 10)
    w.arch(s, z, width, h, STAINED, .13, 18 if m.detail else 10)
    for d, u, v, paint in ((0, 1.62, 4.0, GLOW), (-1.52, 1.05, 2.75, DARK), (1.52, 1.05, 2.75, DARK)):
        if m.detail:
            w.arch(s+d, z, u+.24, v+.12, IRON, .17, 8)
        w.arch(s+d, z+.1, u, v-.1, paint, .21, 8 if m.detail else 5)
    if m.detail:
        ring(w, s, spring, r-.1, r+.03, .19, IRON, 18)
        ring(w, s, spring, r-1.02, r-.9, .18, IRON, 16)
        for j in range(10):
            a = pi*j/9
            c, k = cos(a), sin(a)
            def p(q, t):
                return w.pt(s+q*c-t*k, spring+q*k+t*c, .185)
            m.quad(p(r-.95, -.05), p(r-.05, -.05), p(r-.05, .05), p(r-.95, .05), IRON)
        for i in (-1, 1):
            w.panel(s+i*(r-.96), z, .12, spring-z, IRON, .18)
            w.panel(s+i*(r-.05), z, .12, spring-z, IRON, .18)
    w.box(s, z-.3, width+1, .42, .3, TRIM, .1)
    if m.detail:
        for i in range(5):
            w.box(s+(i-2)*1.6, z-.55, .24, .3, .25, TRIM, .1)


def bracket(m, x, y, z, dx, dy, reach=.9):
    """Curved timber knee under an overhanging roof."""
    m.beam((x, y, z-1.05), (x+dx*reach*.62, y+dy*reach*.62, z-.62), .13, WOOD, 4)
    m.beam((x+dx*reach*.62, y+dy*reach*.62, z-.62), (x+dx*reach, y+dy*reach, z-.1), .13, WOOD, 4)
    m.box(x+dx*.1, y+dy*.1, z-1.3, .34, .34, .34, TRIM)


def rafters(m, a, b, dx, dy, z, reach, step=.95):
    """Exposed tails below a level eave. A to B follows the wall line."""
    length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    n = max(1, round(length/step))
    for i in range(n):
        t = (i+.5)/n
        x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
        m.box(x+dx*reach/2, y+dy*reach/2, z, .13 if dy else reach, reach if dy else .13, .17,
              "8f3d31", top=False)


def pipe(m, x, y, z0, z1):
    m.box(x, y, z0, .17, .17, z1-z0, IRON)
    m.box(x, y, z1-.4, .4, .4, .42, IRON)


def sanctuary(m):
    x0, x1, y0, y1 = TR
    mid = (y0+y1)/2
    slab(m, (x0, y0, EAVE_Z), (x1, y0, EAVE_Z), (x1, mid, RIDGE_Z), (x0, mid, RIDGE_Z), TILE, skip=(2,))
    slab(m, (x1, y1, EAVE_Z), (x0, y1, EAVE_Z), (x0, mid, RIDGE_Z), (x1, mid, RIDGE_Z), TILE, skip=(2,))
    u0, u1, v0, v1 = NS
    cx = (u0+u1)/2
    # The street end of the east slope stops against the tower wall.
    cut, side = TY-TW/2+.3, TX-TW/2
    stop = RIDGE_Z-(side-cx)*(RIDGE_Z-EAVE_Z)/(u1-cx)
    slab(m, (u1, cut, EAVE_Z), (u1, v1, EAVE_Z), (cx, v1, RIDGE_Z), (cx, cut, RIDGE_Z), TILE, skip=(2, 3))
    slab(m, (side, v0, stop), (side, cut, stop), (cx, cut, RIDGE_Z), (cx, v0, RIDGE_Z), TILE, skip=(1, 2))
    slab(m, (u0, v1, EAVE_Z), (u0, v0, EAVE_Z), (cx, v0, RIDGE_Z), (cx, v1, RIDGE_Z), TILE, skip=(2,))
    # Stone body, inset below the deep eaves.
    wall_z, peak = EAVE_Z+.32, RIDGE_Z-.3
    a, b, c, d = x0+1, x1-1, y0+1, y1-1
    e, f, g, h = u0+1, u1-1, v0+.9, v1-.9
    gable_wall(m, (a, d), (a, c), BASE, wall_z, peak, STONE)
    gable_wall(m, (b, c), (b, d), BASE, wall_z, peak, STONE)
    gable_wall(m, (e, g), (f, g), BASE, wall_z, peak, STONE)
    gable_wall(m, (f, h), (e, h), BASE, wall_z, peak, STONE)
    for p, q in (((a, c), (b, c)), ((b, d), (a, d)), ((f, g), (f, h)), ((e, h), (e, g))):
        m.quad((*p, BASE), (*q, BASE), (*q, wall_z), (*p, wall_z), STONE)

    south = m.wall((e, g), (f, g))
    s = cx-e
    # Rock-faced lower storey facing 24th Street.
    south.box((.3-e)/2, BASE, .3-e, .24, 3.7, ROUGH, .02, top=TRIM)
    rose(south, s, 5.55, 6.4, 5.35)
    for i in range(5):
        arched(south, s+(i-2)*1.72, 2.5, .92, 2.05, GLOW if i in (1, 4) else DARK)
    north = m.wall((f, h), (e, h))
    rose(north, f-cx, 5.55+2.3, 5.2, 3.7)

    west = m.wall((a, d), (a, c))
    s = d-mid
    west.box(west.length/2, BASE, west.length+.1, .24, 3.0, ROUGH, .02, top=TRIM)
    for i in (-1, 0, 1):
        opening(west, s+i*1.35, 2.55, .72, 1.0, GLOW if i == 1 else DARK)
    west.panel(s, 10.7, .34, 1.7, IRON, .08)
    if m.detail:
        west.panel(s, 12.4, .8, .2, TRIM, .09)
        west.box(west.length/2, 5.7, west.length, .14, .17, TRIM, .03)

    east = m.wall((b, c), (b, d))
    s = mid-c
    for j, z in enumerate((2.6, 5.7, 8.7)):
        for i in range(5):
            opening(east, s+(i-2)*2.6, z, 1.05, 1.75 if j < 2 else 1.25,
                    GLOW if (i, j) in ((1, 0), (3, 1), (0, 2)) else DARK)

    if m.detail:
        m.beam((x0, mid, RIDGE_Z), (LX-4.5, mid, RIDGE_Z), .15, RIDGE, 6)
        m.beam((LX+4.5, mid, RIDGE_Z), (x1, mid, RIDGE_Z), .15, RIDGE, 6)
        m.beam((cx, v0, RIDGE_Z), (cx, LY-4.5, RIDGE_Z), .15, RIDGE, 6)
        m.beam((cx, LY+4.5, RIDGE_Z), (cx, v1, RIDGE_Z), .15, RIDGE, 6)
        for t in (-.86, -.42, .42, .86):
            half = (y1-y0)/2-1
            z = RIDGE_Z-abs(t)*half*(RIDGE_Z-EAVE_Z)/((y1-y0)/2)-SLAB
            bracket(m, a, mid+t*half, z, -1, 0)
            bracket(m, b, mid+t*half, z, 1, 0)
            half = (u1-u0)/2-1
            z = RIDGE_Z-abs(t)*half*(RIDGE_Z-EAVE_Z)/((u1-u0)/2)-SLAB
            if t < .8:
                bracket(m, cx+t*half, g, z, 0, -1)
            bracket(m, cx+t*half, h, z, 0, 1)
        z = EAVE_Z-SLAB-.05
        rafters(m, (a, c), (e, c), 0, -1, z, .9)
        rafters(m, (TX+TW/2, c), (b, c), 0, -1, z, .9)
        rafters(m, (a, d), (e, d), 0, 1, z, .9)
        rafters(m, (f, d), (b, d), 0, 1, z, .9)
        rafters(m, (e, g), (e, c), -1, 0, z, .9)
        rafters(m, (e, d), (e, h), -1, 0, z, .9)
        for x, y in ((e+.35, g-.12), (.1, g-.12), (a+.35, c-.12), (b-.35, c-.12), (a+.35, d+.12)):
            pipe(m, x, y, .5, 9.3)


def lantern(m):
    """Octagonal clerestory over the crossing."""
    k = cos(pi/8)
    wall = circle(LX, LY, 4.5/k, 8, pi/8)
    eave = circle(LX, LY, 5.35/k, 8, pi/8)
    m.prism(wall, 10.8, 16.12, 'd9cdb2', cap=False)
    for i, w in enumerate(m.walls(wall)):
        for j in range(3):
            w.panel(w.length/2+(j-1)*1.12, 15.22, .8, .68,
                    GLOW if (i*3+j) % 5 == 1 else DARK, .06)
    m.cap(eave[::-1], 16.03, WOOD)
    m.prism(eave, 16.03, 16.27, IRON, cap=False)
    m.sides(eave, 16.27, circle(LX, LY, .1, 8, pi/8), 19.2, TILE)
    if m.detail:
        for x, y in eave:
            m.beam((x, y, 16.29), (LX, LY, 19.22), .12, RIDGE, 5)
    m.lathe(LX, LY, [(.2, 19.12), (.1, 19.4), (.19, 19.6), (0, 19.85)], RIDGE, 6)


def tower(m):
    r = TW/2
    plan = rectangle(TX, TY, TW, TW)
    m.prism(plan, BASE, 19.75, STONE, cap=False)
    m.box(TX, TY, BASE, TW+.22, TW+.22, 7.1, ROUGH, top=TRIM, bottom=False)
    faces = m.walls(plan)
    for i, w in enumerate(faces):
        s = r
        arched(w, s, 16.0, 1.75, 2.35, IRON)
        if m.detail:
            for j in range(6):
                w.panel(s, 16.13+j*.24, 1.55, .1, 'cbbb9b', .19)
            # Dressed string course and shallow corner piers around the belfry.
            w.box(s, 15.35, TW+.16, .2, .22, TRIM, .02)
            for k in (.42, TW-.42):
                w.panel(k, 15.57, .7, 3.2, TRIM, .06)
                w.box(k, 18.45, .86, .3, .3, TRIM, .06)
        for k in (-1, 1):
            if i == 0:
                opening(w, s+k*.68, 6.55, .62, 1.55, GLOW if k < 0 else DARK)
            if i in (0, 1):
                w.panel(s+k*.68, 11.2, .3, 1.5, IRON, .07)
    # Pyramidal roof with timber brackets.
    e, z = 9.75/2, 19.86
    eave = rectangle(TX, TY, 2*e, 2*e)
    m.cap(eave[::-1], z-.26, WOOD)
    m.prism(eave, z-.26, z, IRON, cap=False)
    m.sides(eave, z, rectangle(TX, TY, .16, .16), 22.65, TILE)
    m.lathe(TX, TY, [(.23, 22.52), (.1, 22.8), (.21, 22.95), (0, 23.15)], RIDGE, 6)
    if m.detail:
        for x, y in eave:
            m.beam((x, y, z+.02), (TX, TY, 22.68), .12, RIDGE, 5)
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            for k in (-1, 1):
                q = k*(r-.42)
                bracket(m, TX+dx*r-dy*q, TY+dy*r+dx*q, z-.26, dx, dy, 1.35)
            a = (TX+dx*r-dy*e, TY+dy*r+dx*e)
            b = (TX+dx*r+dy*e, TY+dy*r-dx*e)
            rafters(m, a, b, dx, dy, z-.42, e-r-.1, .82)
    # Arched red entrance between battered buttresses.
    w = m.wall((TX-r, TY-r-.11), (TX+r, TY-r-.11))
    arched(w, r, 1.9, 1.75, 3.0, "8b3b2b", surround=.55, sill=False)
    if m.detail:
        w.panel(r, 1.9, .07, 2.05, IRON, .19)
        for k in (-.45, .45):
            for z in (2.2, 3.15):
                w.panel(r+k, z, .5, .7, '713024', .17)
    y = TY-r
    for k in (-1, 1):
        x = TX+k*(r-.62)
        foot = [(x-.5, y-1.15), (x+.5, y-1.15), (x+.5, y+.1), (x-.5, y+.1)]
        head = [(x-.5, y-.18), (x+.5, y-.18), (x+.5, y+.1), (x-.5, y+.1)]
        m.prism(foot, BASE, 4.6, TRIM, roof=head)
    # Raised stoop. The steps descend west beside the sidewalk.
    front = y-2.35
    m.box(TX+1.05, (front+y)/2, BASE, 5.7, y-front, 3.45, ROUGH, top='d8d0be', bottom=False)
    for i in range(5):
        m.box(TX-1.98-i*.38, (front+y)/2-.1, BASE, .38, y-front-.4, 3.24-i*.21, 'd3cab7', bottom=False)
    m.box(TX+1.05, front-.14, BASE, 5.9, .34, 3.75, ROUGH, top=TRIM, bottom=False)
    if m.detail:
        for z in (2.45, 3.0):
            m.box(TX+1.05, front-.14, z, 5.7, .06, .07, IRON)
        for i in range(15):
            m.box(TX-1.75+i*.4, front-.14, 2.15, .05, .05, .9, IRON)
        for k in (-1, 1):
            m.box(TX+k*1.45, y-.36, 4.3, .26, .3, .5, IRON)
    m.light(TX+1.45, y-.65, 4.5, 4.2, 'ffc77f', True)


def wings(m):
    # Two-storey eastern range on 24th Street.
    x0, x1, y0, y1 = TX+TW/2, 14.5, -12.7, -8.75
    slope = .3
    lo = 7.72
    slab(m, (x0, y0-.75, lo), (x1+.7, y0-.75, lo), (x1+.7, y1, lo+(y1-y0+.75)*slope),
         (x0, y1, lo+(y1-y0+.75)*slope), TILE, .22, skip=(2, 3))
    body(m, x0, x1, y0, y1, lo+.02, lo+.02+(y1-y0)*slope, STONE, skip=(2, 3))
    w = m.wall((x0, y0), (x1, y0))
    w.box(w.length/2, BASE, w.length+.06, .2, 3.75, ROUGH, .02, top=TRIM)
    for j, z in enumerate((2.45, 5.35)):
        for i in range(5):
            opening(w, .85+i*1.36, z, .82, 1.85, GLOW if (i, j) in ((1, 0), (3, 1)) else DARK)
    side = m.wall((x1, y0), (x1, y1))
    for j, z in enumerate((2.55, 5.4)):
        for i in range(2):
            opening(side, 1.1+i*1.75, z, .8, 1.7, GLOW if i+j == 0 else DARK)
    if m.detail:
        w.box(w.length/2, 4.75, w.length, .14, .19, TRIM, .03)
        rafters(m, (x0, y0), (x1, y0), 0, -1, lo-.32, .66)
        pipe(m, x0+2.89, y0-.14, .9, 7.4)
        pipe(m, x1-.2, y0-.14, .9, 7.4)
    # North range, falling away from the transept.
    x0, x1, y0, y1 = 3.0, 14.5, 6.9, 11.95
    lo, hi = 7.92, 7.92+(y1+.6-y0)*.27
    slab(m, (x0, y0, hi), (x1+.65, y0, hi), (x1+.65, y1+.6, lo), (x0, y1+.6, lo), clay('a35d4c'), .22, skip=(0, 3))
    body(m, x0, x1, y0, y1, hi-.12, lo+.04, STONE, skip=(0, 3))
    w = m.wall((x1, y1), (9.4, y1))
    for j, z in enumerate((2.6, 5.4)):
        for i in range(3):
            opening(w, .9+i*1.6, z, .85, 1.7, GLOW if (i, j) == (2, 1) else DARK)
    w = m.wall((x1, y0), (x1, y1))
    for j, z in enumerate((2.6, 5.4)):
        for i in range(3):
            opening(w, 1+i*1.5, z, .8, 1.7, GLOW if (i, j) == (0, 1) else DARK)
    # Flat link toward Heinsohn Hall, with a low coping.
    x0, x1, y0, y1 = -.8, 9.4, 11.1, 17.3
    plan = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(plan, BASE, 7.38, STONE, cap='bdb8ac')
    for w in m.walls(plan)[1:]:
        w.box(w.length/2, 7.3, w.length+.1, .28, .27, TRIM, -.1)
    for w, n in ((m.wall((x0, y1), (x0, 12.5)), 2), (m.wall((x1, 12.8), (x1, y1)), 2)):
        for j, z in enumerate((2.3, 5.1)):
            for i in range(n):
                opening(w, w.length*(i+.5)/n, z, 1.05, 1.6, GLOW if (i, j) == (1, 0) else DARK)


def porches(m):
    """Low stone entrance vestibules in both corners facing Guadalupe."""
    x0, x1 = -17.4, -13.4
    for side in (-1, 1):
        inner = -8.75 if side < 0 else 6.95
        outer = -12.35 if side < 0 else 10.75
        edge = outer+side*.65
        lo, hi = 4.3, 5.6
        rise = (hi-lo)/abs(edge-inner)
        p = [(x0-.6, edge, lo), (x1, edge, lo), (x1, inner, hi), (x0-.6, inner, hi)]
        top = lo+rise*.65-.1
        if side < 0:
            slab(m, *p, TILE, .22, skip=(1, 2))
            body(m, x0, x1, outer, inner, top, hi-.1, STONE, skip=(1, 2))
            front = m.wall((x0, outer), (x1, outer))
        else:
            slab(m, p[3], p[2], p[1], p[0], TILE, .22, skip=(0, 1))
            body(m, x0, x1, inner, outer, hi-.1, top, STONE, skip=(0, 1))
            front = m.wall((x1, outer), (x0, outer))
        flank = m.wall((x0, max(inner, outer)), (x0, min(inner, outer)))
        arched(front, front.length/2, .85, 1.9, 2.95, IRON, surround=.5, sill=False)
        arched(flank, flank.length/2, 1.95, 1.7, 1.75, IRON, surround=.45)
        if m.detail:
            for i in range(5):
                flank.panel(flank.length/2+(i-2)*.32, 2.0, .06, .85, TRIM, .18)
            for z in (2.25, 2.6):
                flank.panel(flank.length/2, z, 1.6, .06, TRIM, .19)
            rafters(m, (x0, outer), (x1, outer), 0, side, lo-.34, .55)
        for i in range(3):
            m.box((x0+x1)/2, outer+side*(.35+.36*i), BASE, 2.9, .72, 2.4-.2*i, 'd8d0be', bottom=False)
        m.light((x0+x1)/2, outer+side*.7, 3.6, 3.4, 'ffc77f')


def build(m):
    sanctuary(m)
    lantern(m)
    tower(m)
    wings(m)
    porches(m)
