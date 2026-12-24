"""Rough sandstone gables and an open belfry beside the Rotunda.

Local +Y runs up the nave to the chancel, +X toward the tower side.
Heights are survey elevations above 170.78 m, the grade carried to the map.
"""
from math import acos, cos, pi, sin
from art import ashlar, brass, glass, metal, rectangle, shingle, warm

PLACE = dict(
    name='University of Virginia · University Chapel',
    at=[-78.50436965815116, 38.036378413906],
    angle=-22.74,
    group='landmark',
    order=96,
    detail=54,
    replace=[],
    view=[1.2, -2.4, 7.4, 19.95, 57, -22],
)

stone = ashlar("bd9a6c")
shade = ashlar("a88760")
trim = "d2b78c"
coping = "bda27b"
slate = shingle("626d73")
lead = metal("8d989a")
wood = "5a3026"
pane = glass("3b5163")
violet = glass("55527a")
glow = warm("5d5560")
BASE = -2.0


def pointed(width, h, n, foot=0.):
    """Outline of a pointed opening, counterclockwise from bottom left."""
    r = width*.94                      # arc centres sit just inside the jambs
    c = r-width/2
    top = acos(c/r)
    rise = r*sin(top)
    spring = h-rise
    side = [(r*cos(top*i/n)-c, spring+r*sin(top*i/n)) for i in range(n+1)]
    return [(-width/2, foot), (width/2, foot)]+side+[(-u, v) for u, v in side[-2::-1]]


def vesica(width, h, n):
    """A round window drawn out to a point at top and bottom."""
    a, b = width/2, h/2
    r = (a*a+b*b)/(2*a)
    t = acos((r-a)/r)
    right = [(r*cos(t*(2*i/n-1))-(r-a), r*sin(t*(2*i/n-1))) for i in range(n+1)]
    return right+[(-u, -v) for u, v in right[1:-1]]


def fill(w, s, z, ring, paint, out):
    p = [w.pt(s+u, z+v, out) for u, v in ring]
    for i in range(1, len(p)-1):
        w.model.tri(p[0], p[i], p[i+1], paint)


def lancet(w, s, z, width, h, paint, border=.15):
    m = w.model
    n = 4 if m.detail else 2
    if m.detail:
        fill(w, s, z-border, pointed(width+2*border, h+2.2*border, n), trim, .04)
        w.box(s, z-border-.09, width+3.4*border, .22, .13, coping, .08)
    fill(w, s, z, pointed(width, h, n), paint, .09)
    if m.detail and h > 2:
        for k in range(1, 4):
            w.panel(s, z+h*k*.2, width, .05, "302f32", .12)


def eye(w, s, z, width, h, paint):
    n = 8 if w.model.detail else 4
    if w.model.detail:
        fill(w, s, z, vesica(width+.34, h+.4, n), trim, .04)
    fill(w, s, z, vesica(width, h, n), paint, .09)


def gable(w, s, z, half, rise, paint):
    """Triangle completing a wall under a pitched roof."""
    w.model.tri(w.pt(s-half, z, 0), w.pt(s+half, z, 0), w.pt(s, z+rise, 0), paint)


def parapet(w, s, z, half, rise, lift, thick, paint=coping):
    """Raised gable wall with a sloped coping and kneeler stones."""
    m = w.model
    for k in (-1, 1):
        a, b = (s+k*half, z), (s, z+rise)
        def at(p, up, out): return w.pt(p[0], p[1]+up, out)
        # Outer face, roof-side face and coping, wound toward their viewers.
        front = [at(a, 0, 0), at(b, 0, 0), at(b, lift, 0), at(a, lift, 0)]
        back = [at(a, 0, -thick), at(b, 0, -thick), at(b, lift, -thick), at(a, lift, -thick)]
        cap = [at(a, lift, .1), at(b, lift, .1), at(b, lift, -thick-.05), at(a, lift, -thick-.05)]
        if k > 0:
            front, cap = front[::-1], cap[::-1]
        else:
            back = back[::-1]
        m.quad(*front, stone)
        m.quad(*back, shade)
        m.quad(*cap, paint)
        if m.detail:
            lip = [at(a, lift-.2, .1), at(b, lift-.2, .1), at(b, lift, .1), at(a, lift, .1)]
            m.quad(*(lip[::-1] if k > 0 else lip), paint)
        w.box(s+k*(half+.02), z-.55, .52, thick+.24, .55+lift, paint, -thick/2)


def buttress(w, s, depth, stages, width=.62):
    """Stepped pier with a weathered slope closing every stage."""
    m, z = w.model, BASE
    for i, top in enumerate(stages):
        d = depth*(1-i/len(stages))
        e = depth*(1-(i+1)/len(stages))
        slope = min(.75, d-e+.25)
        l, r = s-width/2, s+width/2
        p = [w.pt(l, z, d), w.pt(r, z, d), w.pt(r, top-slope, d), w.pt(l, top-slope, d)]
        m.quad(*p, stone)
        m.quad(p[3], p[2], w.pt(r, top, e), w.pt(l, top, e), trim)
        for q, turn in ((l, 0), (r, 1)):
            f = [w.pt(q, z, 0), w.pt(q, z, d), w.pt(q, top-slope, d), w.pt(q, top, e), w.pt(q, top, 0)]
            if turn: f = f[::-1]
            for j in range(1, 4):
                m.tri(f[0], f[j], f[j+1], stone)
        z = top-.02


def nave(m):
    half, eave, ridge = 5.55, 4.84, 14.22
    x0, x1, y0, y1 = -half, half, -12.9, 12.1
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, BASE, eave, stone, cap=False)
    south, east, north, west = m.walls(ring)
    gable(south, half, eave, half, ridge-eave, stone)
    gable(north, half, eave, half, ridge-eave, stone)
    # Slate planes run from the south parapet to a short north verge.
    ex, ez = 6.02, ridge-(ridge-eave)*6.02/half
    s, n = y0+.45, y1+.2
    m.quad((ex, s, ez), (ex, n, ez), (0, n, ridge), (0, s, ridge), slate)
    m.quad((-ex, n, ez), (-ex, s, ez), (0, s, ridge), (0, n, ridge), slate)
    m.beam((0, s, ridge+.03), (0, n, ridge+.03), .1, lead, 4)
    parapet(south, half, eave, half, ridge-eave, .75, .7)
    # Apex block and the wheel-headed stone cross.
    m.box(0, y0+.32, ridge+.35, .95, .86, 1.17, coping)
    z = ridge+1.5
    y = y0+.32
    m.box(0, y, z, .3, .26, 1.72, trim)
    m.box(0, y, z+.93, 1.18, .24, .28, trim, bottom=True)
    if m.detail:
        ringpts = [(.43*cos(pi*i/6), y, z+1.07+.43*sin(pi*i/6)) for i in range(12)]
        m.rail(ringpts, .07, trim, 4, True)
    # The west front: four lancets, one great pointed eye and two small ones.
    c = half
    for i, u in enumerate((-2.42, -1.22, 1.22, 2.42)):
        lancet(south, c+u, 4.36, .76, 3.34, glow if i == 1 else pane)
    eye(south, c, 9.02, 1.72, 2.3, violet)
    for k in (-1, 1):
        eye(south, c+k*1.83, 8.55, .72, 1.02, pane)
        lancet(south, c+k*.48, 11.05, .46, 1.42, pane, .11)
    if m.detail:
        south.box(c, 10.72, 2.05, .2, .16, trim, .06)
        south.panel(c, 8.16, .09, 1.72, trim, .13)
        south.panel(c, 9.12, 1.42, .09, trim, .14)
    for k in (-1, 1):
        buttress(south, c+k*5.2, .75, (2.1, 4.7), .66)
    for wall, spots in ((east, (2.45, 5.75)), (west, (25-2.45, 25-5.75))):
        for i, t in enumerate(spots):
            lancet(wall, t, 1.35, 1.12, 2.75, glow if (wall is east and i) else pane)
        buttress(wall, sum(spots)/2, .72, (1.6, 3.7))
        buttress(wall, .42 if wall is east else 24.58, .75, (2.0, 4.4), .7)
    # Chancel lights, known from the interior. Their exterior setting is estimated.
    for u in (-.95, 0, .95):
        lancet(north, half+u, 2.8, .64, 3.0+(.6 if not u else 0), pane)


def transept(m, side):
    half, eave, ridge, y = 3.8, 5.78, 12.32, 2.9
    x = 9.45*side
    ring = rectangle(x/2, y, abs(x), 2*half)
    walls = m.walls(ring)
    for i, w in enumerate(walls):       # omit the wall buried in the nave
        if i != (3 if side > 0 else 1):
            w.panel(w.length/2, BASE, w.length, eave-BASE, stone, 0)
    end = walls[1 if side > 0 else 3]
    gable(end, half, eave, half, ridge-eave, stone)
    ez = ridge-(ridge-eave)*4.18/half
    inner, outer = 1.05*side, x-.4*side
    # Each valley meets the matching nave slope, avoiding slate inside the hall.
    low = (14.22-ez)/1.69*side
    for k in (-1, 1):
        q = [(outer, y+k*4.18, ez), (outer, y, ridge), (inner, y, ridge), (low, y+k*4.18, ez)]
        m.quad(*(q if side*k > 0 else q[::-1]), slate)
    m.beam((inner, y, ridge+.03), (outer, y, ridge+.03), .09, lead, 4)
    parapet(end, half, eave, half, ridge-eave, .55, .55)
    for i, u in enumerate((-.98, .98)):
        lancet(end, half+u, 1.35, 1.28, 4.15, glow if side*u > 0 else pane)
    eye(end, half, 6.75, 1.12, 1.62, violet)
    lancet(end, half, 9.25, .42, 1.42, pane, .1)
    for k in (-1, 1):
        buttress(end, half+k*3.42, .62, (1.9, 4.6), .64)


def narthex(m):
    x, y0, y1, eave = 5.2, -15.35, -12.9, 2.5
    ring = [(-x, y1), (-x, y0), (x, y0), (x, y1)]
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, eave-BASE, stone, 0)
    # Low slate skirt with a hip at each corner.
    e, f = .24, 3.62
    a, b = (-x-e, y0-e, eave-.08), (x+e, y0-e, eave-.08)
    c, d = (x+e, y1, eave-.08), (-x-e, y1, eave-.08)
    p, q = (-x+1.65, y1-.03, f), (x-1.65, y1-.03, f)
    m.quad(a, b, q, p, slate)
    m.tri(b, c, q, slate)
    m.tri(d, a, p, slate)
    if m.detail:
        for u, v in ((a, p), (b, q)):
            m.beam(u, v, .055, lead, 4)
    w = m.wall((-x, y0), (x, y0))
    for k in (-1, 1):
        for j in range(3):
            lancet(w, x+k*(2.72+.74*j), 1.06, .44, 1.06, glow if (k, j) == (1, 1) else pane, .09)
        buttress(w, x+k*4.94, .5, (.95, 1.95), .5)
    # Gabled portal, standing just proud of the skirt.
    h, y, spring, top = 1.72, -15.85, 2.68, 5.28
    portal = [(-h, y1), (-h, y), (h, y), (h, y1)]
    for a, b in zip(portal, portal[1:]):
        v = m.wall(a, b)
        v.panel(v.length/2, BASE, v.length, spring-BASE, stone, 0)
    v = m.wall((-h, y), (h, y))
    gable(v, h, spring, h, top-spring, stone)
    slope = (top-spring)/h
    g = h+.12
    m.quad((g, y+.3, top-slope*g), (g, y1, top-slope*g), (0, y1, top), (0, y+.3, top), slate)
    m.quad((-g, y1, top-slope*g), (-g, y+.3, top-slope*g), (0, y+.3, top), (0, y1, top), slate)
    parapet(v, h, spring, h, top-spring, .28, .42)
    n = 6 if m.detail else 3
    if m.detail:
        fill(v, h, .02, pointed(2.62, 3.72, n), trim, .05)
    fill(v, h, .02, pointed(2.06, 3.26, n), wood, .1)
    if m.detail:
        v.panel(h, .02, .05, 2.4, "31201d", .13)
        for u in (-.77, -.27, .27, .77):
            fill(v, h+u, .3, pointed(.34, 1.45, 2), "6e4032", .13)
        v.box(h, 1.86, 2.0, .06, .14, "3e241f", .14)
    m.box(0, y-.45, -.35, 3.3, 1.0, .36, trim)
    m.box(0, y-.92, -.55, 3.8, 1.0, .38, trim)
    m.light(0, y-.55, 3.05, 5.5, "ffbf84", m.detail)


def tower(m):
    x, y, h = 6.75, -2.9, 2.38
    low = 5.05
    sill, crown, deck = 13.35, 17.35, 17.85
    m.prism(rectangle(x, y, low, low), BASE, 8.75, stone, cap=False)
    m.prism(rectangle(x, y, low, low), 8.75, 9.05, trim, cap=False, roof=rectangle(x, y, 2*h, 2*h))
    shaft = rectangle(x, y, 2*h, 2*h)
    m.prism(shaft, 9.05, sill, stone, cap=shade)
    walls = m.walls(shaft)
    for w in walls:
        w.box(h, sill-.22, 2*h+.3, .3, .24, trim, .02)
    # Belfry: corner piers and spandrels cut to a genuinely open pointed arch.
    width, tall, n = 2.36, 3.72, 6 if m.detail else 3
    arch = [(u, sill+v) for u, v in pointed(width, tall, n)[2:]]
    thick = .55
    for w in walls:
        for out in (0, -thick):
            for k in (-1, 1):
                l, r = sorted((h+k*width/2, h+k*(h if out == 0 else h-thick)))
                p = [w.pt(l, sill, out), w.pt(r, sill, out), w.pt(r, deck, out), w.pt(l, deck, out)]
                m.quad(*(p if out == 0 else p[::-1]), stone if out == 0 else shade)
            for (u1, z1), (u2, z2) in zip(arch, arch[1:]):
                p = [w.pt(h+u2, z2, out), w.pt(h+u1, z1, out), w.pt(h+u1, deck, out), w.pt(h+u2, deck, out)]
                m.quad(*(p if out == 0 else p[::-1]), stone if out == 0 else shade)
        reveal = [(width/2, sill)]+arch+[(-width/2, sill)]
        for (u1, z1), (u2, z2) in zip(reveal, reveal[1:]):
            m.quad(w.pt(h+u1, z1, 0), w.pt(h+u2, z2, 0), w.pt(h+u2, z2, -thick), w.pt(h+u1, z1, -thick), trim)
        # Paired lights with a Y-shaped head.
        t = .1
        w.box(h, sill, .22, .24, 2.0, trim, -.25)
        for k in (-1, 1):
            path = [(0, 1.95), (k*.3, 2.62), (k*.72, 2.92)] if m.detail else [(0, 1.95), (k*.7, 2.9)]
            m.rail([w.pt(h+u, sill+v, -.25) for u, v in path], t, trim, 4)
        if m.detail:
            fill(w, h, sill+tall+.04, [(-.0, 0), (.34, .2), (0, .42), (-.34, .2)], trim, .04)
    # Bell and headstock behind the openings.
    m.beam((x-1.7, y, 16.2), (x+1.7, y, 16.2), .11, "4c4038", 4)
    m.column(x, y, 14.75, .66, 1.3, brass("6e5a38"), 10 if m.detail else 6, .3)
    if m.detail:
        m.light(x, y, 15.4, 3.6, "ffb46c")
    # Paired lancets below the belfry, shown on the three free faces.
    for i, w in enumerate(walls):
        if i == 3: continue
        for k in (-1, 1):
            if i != 2 or k:
                lancet(w, h+k*.62, 9.35, .5, 2.75, pane, .12)
    # Corbelled battlements over the deck.
    m.cap(shaft, deck, shade)
    rim = rectangle(x, y, 2*h+.36, 2*h+.36)
    m.prism(shaft, 17.25, 17.5, trim, cap=False, roof=rim)
    m.prism(rim, 17.5, 18.22, stone, cap=False)
    inner = rectangle(x, y, 2*h-.3, 2*h-.3)
    m.cap(rim, 18.22, coping, [inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, deck), (*a, deck), (*a, 18.22), (*b, 18.22), shade)
    edge = h+.18-.165
    for i in range(5):
        u = -edge+i*edge/2
        for px, py in ((u, -edge), (u, edge), (-edge, u), (edge, u)):
            if abs(px) == edge and abs(py) == edge and (px, py) != (u, py):
                continue                # each corner merlon is drawn once
            size = .33 if m.detail else .4
            wide = .6
            w, d = (wide, size) if abs(py) == edge and (px, py) == (u, py) else (size, wide)
            m.box(x+px, y+py, 18.2, w, d, .46, stone, 0, coping, False)
    if m.detail:
        for w in walls:
            for i in range(9):
                w.box(.35+i*(2*h-.7)/8, 16.98, .2, .2, .27, trim, .08)
    # Roof walkway seen as a pale cross frame from above.
    m.box(x, y, deck, 3.2, .42, .42, lead, bottom=False)
    for k in (-1, 1):
        m.box(x+k*1.4, y, deck, .42, 3.2, .43, lead, bottom=False)
    # Stone water spouts at the corners.
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = (x+sx*2.3, y+sy*2.3, 17.42)
            m.beam(a, (x+sx*3.02, y+sy*3.02, 17.6), .19, trim, 4, .12)
    base = m.walls(rectangle(x, y, low, low))
    south, east, north, _ = base
    for w, spots in ((south, (.42, low-.42)), (east, (.42, low-.42)), (north, (.42,))):
        for s in spots:
            buttress(w, s, .92, (2.6, 6.0, 8.9), .7)
    # East door below its own steep gable.
    c = low/2
    east.box(c, BASE, 2.5, .5, 2.6-BASE, stone, .2)
    q = 1.25
    f = .45
    m.tri(east.pt(c-q, 2.6, f), east.pt(c+q, 2.6, f), east.pt(c, 5.0, f), stone)
    for k in (-1, 1):
        r = [east.pt(c+k*(q+.12), 2.42, f+.1), east.pt(c, 5.12, f+.1), east.pt(c, 5.12, 0), east.pt(c+k*(q+.12), 2.42, 0)]
        m.quad(*(r if k > 0 else r[::-1]), coping)
    if m.detail:
        fill(east, c, .05, pointed(1.65, 3.05, 5), trim, f+.04)
    fill(east, c, .05, pointed(1.25, 2.72, 5 if m.detail else 2), wood, f+.09)
    m.box(x+low/2+.95, y, -.45, 1.1, 2.6, .47, trim)
    if m.detail:
        m.light(x+low/2+1.05, y, 2.7, 3.8, "ffbf84")


def lean_to(m):
    """Low aisle in the angle south of the west transept."""
    x0, x1, y0, y1 = -9.75, -5.5, -4.45, -.9
    ring = [(x0, y1), (x0, y0), (x1, y0)]
    eave = 3.1
    west, south = m.wall(*ring[:2]), m.wall(*ring[1:])
    south.panel(south.length/2, BASE, south.length, eave-BASE, stone, 0)
    west.panel(west.length/2, BASE, west.length, eave-BASE, stone, 0)
    m.tri((x0, y1, eave), (x0, y0, eave), (x0, y1, 5.6), stone)
    m.quad((x0-.2, y0-.25, eave-.12), (x1, y0-.25, eave-.12), (x1, y1, 5.62), (x0-.2, y1, 5.62), slate)
    lancet(south, 2.1, .75, .55, 1.75, pane)
    lancet(west, 1.7, .75, .55, 1.75, pane)


def vestries(m):
    # Steep north-west room, hipped at the street end, with a flat northern strip.
    x0, x1, y0, y1, eave, ridge = -10.1, -3, 6.7, 11.3, 4.72, 8.78
    y = 9.0
    ring = [(x1, y1), (x0, y1), (x0, y0), (x1, y0)]
    walls = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for w in walls:
        w.panel(w.length/2, BASE, w.length, eave-BASE, stone, 0)
    e = .2
    a, b, c, d = (x0-e, y0-e, eave-.15), (x1, y0-e, eave-.15), (x1, y1+e, eave-.15), (x0-e, y1+e, eave-.15)
    p, q = (-7.7, y, ridge), (x1, y, ridge)
    m.quad(a, b, q, p, slate)
    m.quad(c, d, p, q, slate)
    m.tri(d, a, p, slate)
    m.beam(p, q, .08, lead, 4)
    street = walls[1]
    for s in (1.25, 3.35):
        sash(street, s, 1.1, 1.2, 2.1, pane)
    m.box(-7.0, 11.75, BASE, 5.0, .9, 4.92-BASE, stone, top=lead)
    # Polygonal reception bay at the north-east, with its chimney at the prow.
    room = [(5.3, 6.65), (9.55, 6.65), (11.35, 7.95), (11.35, 10.05), (9.55, 11.45), (5.3, 11.45)]
    eave = 4.42
    faces = [m.wall(a, b) for a, b in zip(room, room[1:])]
    for w in faces:
        w.panel(w.length/2, BASE, w.length, eave-BASE, stone, 0)
    m.prism([(5.3, 6.45), (9.62, 6.45), (11.57, 7.85), (11.57, 10.15), (9.62, 11.65), (5.3, 11.65)],
            eave, eave+.2, trim, cap=False)
    skirt = [(5.3, 6.45), (9.62, 6.45), (11.57, 7.85), (11.57, 10.15), (9.62, 11.65), (5.3, 11.65)]
    crown = [(5.3, 8.75), (9.2, 8.75), (9.6, 8.95), (9.6, 9.1), (9.2, 9.3), (5.3, 9.3)]
    for i in range(5):
        m.quad((*skirt[i], eave+.2), (*skirt[i+1], eave+.2), (*crown[i+1], 5.72), (*crown[i], 5.72), slate)
    m.cap(crown, 5.72, lead)
    sash(faces[0], 2.35, 1.0, 2.5, 2.45, glow, 3)
    sash(faces[1], faces[1].length/2, 1.0, 1.35, 2.45, pane)
    sash(faces[3], faces[3].length/2, 1.0, 1.35, 2.45, pane)
    sash(faces[4], 2.0, 1.0, 1.35, 2.45, pane)
    m.box(11.45, 8.95, BASE, .95, 1.5, 5.2-BASE, stone, top=trim)
    m.box(11.35, 8.95, 5.2, .72, 1.05, 2.0, stone, top=False)
    m.box(11.35, 8.95, 7.2, .9, 1.24, .2, trim)
    for k in (-1, 1):
        r = [(11.35-.45, 8.95+k*.6, 7.4), (11.35+.45, 8.95+k*.6, 7.4), (11.35+.45, 8.95, 8.02), (11.35-.45, 8.95, 8.02)]
        m.quad(*(r if k < 0 else r[::-1]), trim)
    for px in (-.44, .44):
        t = [(11.35+px, 8.95-.6, 7.4), (11.35+px, 8.95+.6, 7.4), (11.35+px, 8.95, 8.02)]
        m.tri(*(t if px > 0 else t[::-1]), stone)


def sash(w, s, z, width, h, paint, lights=2):
    """Square mullioned window with a transom, unlike the pointed church lights."""
    if w.model.detail:
        w.panel(s, z-.14, width+.3, h+.34, trim, .04)
    w.panel(s, z, width, h, paint, .09)
    if w.model.detail:
        for i in range(1, lights):
            w.panel(s-width/2+width*i/lights, z, .1, h, wood, .12)
        w.panel(s, z+h*.62, width, .1, wood, .13)
        w.box(s, z-.24, width+.44, .24, .13, coping, .08)


def build(m):
    nave(m)
    transept(m, 1)
    transept(m, -1)
    narthex(m)
    tower(m)
    lean_to(m)
    vestries(m)
