"""Marble galleries under clay tile hips, with a stacked stone frame at the door."""
from art import clay, glass, lit, metal, rectangle, warm
from details import hip

PLACE = dict(
    name="Michael C. Carlos Museum",
    at=[-84.32417935, 33.79048540],
    angle=35.5,
    group="museum",
    detail=58,
    replace=[],
    view=[0, 0, 5, 19.7, 58, 166],
)

# +X runs along the quadrangle front toward the east-northeast, +Y faces the
# quadrangle. Survey heights below are metres above 270 m. The site is 278.8 m.
SITE = 8.8
EAVE, RIDGE = 21.4, 24.85
QUAD, PLAZA = 10.2, 6.6
TERRACE, FRAME = 17.35, 21.1
FOOT = 4.4

marble = "d9dbd6"
joint = "bfc3bf"
plain = "e3e3dc"
soffit = "d3d1c8"
pink = "b98b7d"
coping = "ecebe4"
tile = clay("a5634c")
pane = glass("3b5963")
dark = "2f4247"
bronze = metal("4c6264")
trellis = "8f8a80"

# The main hall, the south wing and two corner pavilions. x0, x1, y0, y1 at the eave.
HALL = (-17.1, 18.6, -12.15, 7.05)
WING = (-8.95, 10.55, -20.8, -2.5)
WEST = (-22.2, -13.7, 1.35, 9.9)
EAST = (13.9, 22.4, 1.35, 9.9)
OVER = 1.2


def z(h):
    return h-SITE


def slab(m, x0, x1, y0, y1, low, high, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z(low), x1-x0, y1-y0, high-low, paint, top=top, bottom=bottom)


def ring(x0, x1, y0, y1, inset=0):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-2*inset, y1-y0-2*inset)


def band(w, h, a=0., b=None, tall=.28):
    b = w.length if b is None else b
    w.panel((a+b)/2, z(h), b-a, tall, pink, .03)


def slabs(w, low, high, a=0., b=None):
    """Hairline joints between large marble panels, close up only."""
    if not w.model.detail:
        return
    b = w.length if b is None else b
    rows = max(1, round((high-low)/1.02))
    columns = max(1, round((b-a)/2.1))
    step, wide = (high-low)/rows, (b-a)/columns
    for i in range(rows):
        if i:
            w.panel((a+b)/2, z(low+i*step), b-a, .045, joint, .015)
        for j in range(1, columns+(i % 2)):
            w.panel(a+wide*(j-.5*(i % 2)), z(low+i*step), .045, step, joint, .015)


def opening(w, s, h, width, height, paint, cols=2, rows=2, frame=False):
    """A pane, close up divided by slender bronze bars. Lit rooms keep their place."""
    if frame:
        w.panel(s, z(h)-.32, width+.64, height+.64, pink, .055)
    w.panel(s, z(h), width, height, paint, .08)
    if not w.model.detail:
        return
    for i in range(1, cols):
        w.panel(s+width*(i/cols-.5), z(h), .07, height, bronze, .11)
    for i in range(1, rows):
        w.panel(s, z(h)+height*i/rows-.035, width, .07, bronze, .115)


def eaves(m, box, lift=0.):
    slab(m, *box, EAVE-.42+lift, EAVE+lift, coping, top=False)
    x0, x1, y0, y1 = box
    m.cap(ring(*box)[::-1], z(EAVE-.42+lift), soffit)
    if m.detail:  # dark vents in the deep coffered soffit
        for w in m.walls(ring(*box)):
            for i in range(int(w.length/3.2)):
                s = (i+.5)*w.length/int(w.length/3.2)
                w.model.quad(*[(*w.xy(s+a, -b), z(EAVE-.44+lift))
                               for a, b in ((-.3, .35), (-.3, .75), (.3, .75), (.3, .35))], "6d6a63")


def bay(w, s, wide, room=None, small=None, tall=4.0):
    """The gallery window over a small square light in a pink surround."""
    opening(w, s, 16.75, wide, tall, room or pane, 2, 3)
    opening(w, s, 14.45, 1.05, 1.05, small or pane, 2, 2, frame=True)


def circle(w, s, h, r):
    if w.model.detail:
        from math import cos, sin, tau
        n = 28
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            w.model.quad(*[w.pt(s+k*cos(t), z(h)+k*sin(t), .04)
                           for k, t in ((r, a), (r, b), (r-.09, b), (r-.09, a))], "b9b8b0")


def pavilion(m, box, outer):
    x0, x1, y0, y1 = box
    m.box((x0+x1)/2, (y0+y1)/2, z(FOOT), x1-x0-2*OVER, y1-y0-2*OVER, EAVE-.42-FOOT, marble, top=False, bottom=False)
    eaves(m, box, .04)
    hip(m, (x0+x1)/2, (y0+y1)/2, z(EAVE+.04), x1-x0, y1-y0, 1.4, tile)
    for i, w in enumerate(m.walls(ring(*box, OVER))):
        for h in (13.95, 16.2, 12.35):
            band(w, h)
        w.panel(w.length/2, z(QUAD-1.2), w.length, 1.75, pink, .03)
        slabs(w, QUAD+.4, EAVE-.42)
        if i not in (2, outer):
            continue
        s = w.length/2
        opening(w, s, 14.45, 1.05, 1.05, pane, 2, 2, frame=True)
        circle(w, s, 18.75, 1.45)
        if i == 2:  # gated arch to the stair behind the wall
            w.panel(s, z(QUAD), 2.7, 3.0, pink, .06)
            w.panel(s, z(QUAD), 2.1, 2.7, dark, .09)
            if m.detail:
                for j in range(1, 6):
                    w.panel(s-1.05+j*.35, z(QUAD), .04, 2.7, bronze, .12)
                    w.panel(s, z(QUAD)+j*.45, 2.1, .04, bronze, .125)


def frame(m):
    """The entrance block, its terrace, and the open three-storey stone frame."""
    x0, x1, y0, y1 = -3.45, 4.35, 5.85, 10.35
    door = (x0+x1)/2
    for a, b in ((x0, door-1.95), (door+1.95, x1)):
        slab(m, a, b, y0, y1, QUAD-1, 14.7, marble, top=False)
    slab(m, x0, x1, y0, y1, 14.7, TERRACE-.3, marble, bottom=True, top=False)
    slab(m, x0-.04, x1+.04, y0, y1+.04, TERRACE-.3, TERRACE, pink, top="c9c6bc")
    slab(m, door-1.95, door+1.95, y0, y1, QUAD-1, QUAD+.7, plain)
    back = m.wall((door+1.95, y0+1.9), (door-1.95, y0+1.9))
    back.panel(1.95, z(QUAD+.7), 3.9, 3.8, plain, 0)
    back.panel(1.95, z(QUAD+.7), 2.7, 3.3, pink, .04)
    back.panel(1.95, z(QUAD+.7), 2.0, 2.8, bronze, .08)
    front = m.wall((x1, y1), (x0, y1))
    slabs(front, 14.7, TERRACE-.3)
    for s in (1., front.length-1.):
        slabs(front, QUAD+.55, 14.7, s-.95, s+.95)
        front.panel(s, z(QUAD-.6), 1.9, 1.15, pink, .03)
    front.panel(front.length/2, z(15.05), 3.9, 1.5, coping, .04)  # inscription left blank
    if m.detail:
        for a, b, c, d in ((-.38, .7, .62, 2.05), (.38, .7, .62, 2.05)):
            for j in range(3):
                back.panel(1.95+a, z(QUAD+.95)+j*.82, c, .68, warm("6d6552"), .11)
        for s in (.72, 3.18):
            back.box(s, z(12.6), .22, .16, .7, lit("ffd08a"), .1)
        for j in range(4):
            front.box(front.length/2, z(QUAD-.6), 3.5, .34, .6+.7-.17*(j+1), plain, .17+.34*j)
        for s in (-1.75, 1.75):
            front.model.rail([front.pt(door-x0+s, z(QUAD+1.6), -.1), front.pt(door-x0+s, z(QUAD+.95), 1.5),
                              front.pt(door-x0+s, z(QUAD-.1), 1.5)], .035, bronze, 4)
    else:
        front.box(front.length/2, z(QUAD-.6), 3.5, 1.0, .95, plain, .5)
    m.light(door, y1-1.1, z(13.9), 5.5, "ffd8a4")

    # Three open slabs. The survey sees the terrace through the middle of the top one.
    a0, a1, b0, b1 = -4.15, 5.05, 5.9, 11.0
    c0, c1, d1 = -1.6, 2.5, 8.9
    for top in (FRAME-2.5, FRAME-1.25, FRAME):
        slab(m, a0, a1, d1, b1, top-.36, top, coping, bottom=True)
        slab(m, a0, c0, b0, d1, top-.36, top, coping, bottom=True)
        slab(m, c1, a1, b0, d1, top-.36, top, coping, bottom=True)
    sides = 12 if m.detail else 6
    spots = [(-2.95+i*1.7, 9.85) for i in range(5)] + [(x, 7.55) for x in (-2.95, 3.85)]
    for x, y in spots:
        for low, high in ((TERRACE, FRAME-2.86), (FRAME-2.5, FRAME-1.61), (FRAME-1.25, FRAME-.36)):
            m.column(x, y, z(low), .39, high-low, plain, sides, cap=False)
    if m.detail:
        for (x, y), (u, v) in zip(spots[:4], spots[1:5]):
            for h in (.12, .95):
                m.beam((x, y, z(TERRACE+h)), (u, v, z(TERRACE+h)), .03, bronze, 4)
            for j in range(1, 6):
                m.beam((x+(u-x)*j/6, y, z(TERRACE+.1)), (x+(u-x)*j/6, y, z(TERRACE+.95)), .02, bronze, 3)


def stairs(m):
    """Two flights rise behind raked marble walls from the pavilions to the terrace."""
    for side, start, end in ((1, 4.35, 15.15), (-1, -3.45, -14.95)):
        run = abs(end-start)
        fall = .49*run
        y0, y1 = 8.55, 8.9
        a, b = (start, end) if side > 0 else (end, start)
        ha, hb = (TERRACE, TERRACE-fall) if side > 0 else (TERRACE-fall, TERRACE)
        low = z(QUAD-1.2)
        m.quad((b, y1, low), (a, y1, low), (a, y1, z(ha)), (b, y1, z(hb)), marble)
        m.quad((a, y0, z(ha)-1.6), (b, y0, z(hb)-1.6), (b, y0, z(hb)), (a, y0, z(ha)), plain)
        m.quad((a, y0, z(ha)), (b, y0, z(hb)), (b, y1+.06, z(hb)), (a, y1+.06, z(ha)), coping)
        w = m.wall((b, y1), (a, y1))
        slabs(w, QUAD+.55, 12.6)
        w.panel(w.length/2, z(QUAD-.6), w.length, 1.15, pink, .03)
        w.panel(w.length/2, z(12.0), w.length, .28, pink, .03)
        # Upper course stops where the rake cuts across it.
        reach = (TERRACE-14.25)/.49
        s = w.length-reach/2 if side > 0 else reach/2
        w.panel(s, z(13.95), reach, .28, pink, .03)
        if m.detail:
            n = 28
            for i in range(n):
                x = start+(end-start)*(i+.5)/n
                h = TERRACE-.55-fall*(i+.5)/n
                m.box(x, 7.2, z(h)-.45, run/n, 2.7, .45, plain, bottom=False)
        else:
            m.quad((a, y0-2.7, z(ha)-.6), (b, y0-2.7, z(hb)-.6), (b, y0, z(hb)-.6), (a, y0, z(ha)-.6), plain)


def quad_front(m):
    w = m.wall((15.1, 5.85), (-14.9, 5.85))
    for h in (16.2, 13.95, 12.0):
        band(w, h)
    band(w, QUAD-.6, tall=1.15)
    slabs(w, QUAD+.4, EAVE-.42)
    for x in (12.35, 9.65, 6.95, -6.05, -8.75, -11.45):
        bay(w, 15.1-x, 1.95, warm("4d5f60") if x in (9.65, -11.45) else None)
    for x in (-2.1, -.4, 1.3, 3.0):
        opening(w, 15.1-x, TERRACE+.1, 1.15, 3.1, warm("4d5f60") if x == 1.3 else pane, 2, 3)


def garden_faces(m):
    """South, east and west elevations step down one storey to the plaza."""
    hall = m.walls(ring(*HALL, OVER))
    wing = m.walls(ring(*WING, OVER))
    south, east, west = hall[0], hall[1], hall[3]
    x0 = HALL[0]+OVER
    w0, w1 = WING[0]+OVER, WING[1]-OVER

    def dress(w, places, stop=None, ground=(), glow=()):
        a, b = stop or (0, w.length)
        for h in (16.2, 13.95, 12.0, 9.95):
            band(w, h, a, b)
        band(w, PLAZA-1, a, b, 1.6)
        slabs(w, PLAZA+.6, EAVE-.42, a, b)
        for i, s in enumerate(places):
            bay(w, s, 1.2, warm("4d5f60") if i in glow else None)
            if i in ground:
                opening(w, s, PLAZA+.1, 1.75, 2.9, pane, 2, 4, frame=True)

    dress(south, [2.0, 5.6], (0, w0-x0), (0, 1), (1,))
    dress(south, [w1-x0+2.1, w1-x0+5.7], (w1-x0, south.length), (0, 1), (0,))
    dress(east, [2.2, 4.9, 7.6, 10.3], (0, 13.6), glow=(2,))
    dress(wing[1], [2.0, 5.2], (0, 8.8), (0, 1), (0,))
    dress(wing[3], [wing[3].length-5.2, wing[3].length-2.0], (wing[3].length-8.8, wing[3].length), (0, 1), (1,))
    for h in (16.2, 13.95, 12.0):
        band(wing[0], h)
    band(wing[0], PLAZA-1, tall=1.6)
    slabs(wing[0], PLAZA+.6, EAVE-.42)
    for s in (1.65, wing[0].length-1.65):
        bay(wing[0], s, 1.2)


def plaza_entry(m):
    """A triangular portal cut into the shallow bay below the south eave."""
    x0, x1, y0, y1 = -4.0, 5.6, -22.2, -19.5
    mid, half, apex = (x0+x1)/2, 3.9, 12.7
    top, low, floor = z(FRAME), z(FOOT), z(PLAZA)
    y = y0
    front = lambda x, h, d=0: (x, y+d, h)
    m.quad(front(x0, low), front(mid-half, low), front(mid-half, floor), front(x0, floor), marble)
    m.quad(front(mid+half, low), front(x1, low), front(x1, floor), front(mid+half, floor), marble)
    m.quad(front(mid-half, low), front(mid+half, low), front(mid+half, floor), front(mid-half, floor), pink)
    m.quad(front(x0, floor), front(mid-half, floor), front(mid, z(apex)), front(x0, z(apex)), marble)
    m.quad(front(mid+half, floor), front(x1, floor), front(x1, z(apex)), front(mid, z(apex)), marble)
    m.quad(front(x0, z(apex)), front(x1, z(apex)), front(x1, top), front(x0, top), marble)
    m.box((x0+x1)/2, (y0+y1)/2, top, x1-x0+.2, y1-y0, .001, coping, bottom=False)
    for xa, ya, xb, yb in ((x1, y0, x1, y1), (x0, y1, x0, y0)):
        m.quad((xa, ya, low), (xb, yb, low), (xb, yb, top), (xa, ya, top), marble)
    face = m.wall((x0, y0), (x1, y0))
    slabs(face, apex, FRAME)
    if m.detail:  # courses stop at the raked edges of the portal
        for i in range(1, 6):
            h = PLAZA+(apex-PLAZA)*i/6
            gap = half*(1-i/6)
            for a, b in ((0, mid-gap-x0), (mid+gap-x0, face.length)):
                face.panel((a+b)/2, z(h), b-a, .045, joint, .015)
    for w in (m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0))):
        slabs(w, PLAZA, FRAME)
    # Splayed reveals, floor and the recessed door.
    depth, tight = 2.0, .72
    p, q, r = front(mid-half, floor), front(mid+half, floor), front(mid, z(apex))
    s, t, u = (front(mid-half*tight, floor, depth), front(mid+half*tight, floor, depth),
               front(mid, floor+(apex-PLAZA)*tight, depth))
    m.quad(p, s, u, r, "cdc9bf")
    m.quad(t, q, r, u, "bdb9b0")
    m.quad(p, q, t, s, "bdb8ad")
    m.tri(s, t, u, "a9a69e")
    door = m.wall((mid-1.2, y0+depth), (mid+1.2, y0+depth))
    door.panel(1.2, floor, 1.9, 2.25, bronze, .04)
    if m.detail:
        for a in (.75, 1.65):
            for j in range(4):
                door.panel(a, floor+.2+j*.5, .62, .4, warm("756b55"), .07)
    m.light(mid, y0+1.1, z(9.4), 6, "ffd8a4")


def pergola(m):
    """Stepped piers and beams follow the east stair from pavilion to plaza."""
    x0, x1 = 17.55, 21.6
    parts = 4
    length = 11.2
    for i in range(parts):
        ya, yb = 2.4-length*i/parts, 2.4-length*(i+1)/parts
        ym = (ya+yb)/2
        top = 13.2-.83*i
        tread = QUAD-.3-.5*i  # stays above the smoothed local terrain
        slab(m, x1-.5, x1, yb, ya, FOOT, tread+.95, marble, top=coping)
        slab(m, x0, x1-.5, yb, ya, FOOT, tread, plain)
        for x in (x0+.28, x1-.25):
            for y in (ya-.3, yb+.35):
                m.box(x, y, z(tread), .5, .5, top-.4-tread, plain, top=False, bottom=False)
            m.box(x, ym, z(top-.4), .24, ya-yb, .2, trellis)
        n = 7 if m.detail else 3
        for j in range(n):
            m.box((x0+x1)/2, yb+(ya-yb)*(j+.5)/n, z(top-.2), x1-x0+.5, .13 if m.detail else .3, .2, trellis)
        if m.detail:
            for j in range(5):
                m.box((x0+x1-.5)/2, ya-(ya-yb)*(j+.5)/5, z(tread), x1-x0-1.2, (ya-yb)/5, .36-.09*j, coping, bottom=False)


def build(m):
    slab(m, HALL[0]+OVER, HALL[1]-OVER, HALL[2]+OVER, HALL[3]-OVER, FOOT-1, EAVE-.42, marble, top=False)
    slab(m, WING[0]+OVER, WING[1]-OVER, WING[2]+OVER, WING[3], FOOT-1, EAVE-.42, marble, top=False)
    # The low flat link stops short of the older hall next door.
    slab(m, -25.4, -15.9, -11.4, 3.9, FOOT-1, 20.8, marble, top="b9b7ae")
    for w in m.walls(ring(-25.4, -15.9, -11.4, 3.9)):
        w.box(w.length/2, z(20.8), w.length, .3, .3, coping, -.15)
        band(w, 13.95)
        slabs(w, PLAZA, 20.8)
    eaves(m, HALL)
    eaves(m, WING, .02)
    x0, x1, y0, y1 = HALL
    hip(m, (x0+x1)/2, (y0+y1)/2, z(EAVE), x1-x0, y1-y0, RIDGE-EAVE, tile, ridge=x1-x0-18.2)
    # South wing: a hipped outer end, with its ridge running into the main roof.
    a0, a1, b0, _ = WING
    xm, e, r = (a0+a1)/2, z(EAVE+.02), z(RIDGE-.05)
    head, nose, tail = b0+9.4, (xm, b0+9.4, r), (xm, -2.6, r)
    m.tri((a0, b0, e), (a1, b0, e), nose, tile)
    m.quad((a1, b0, e), (a1, -2.6, e), tail, nose, tile)
    m.quad((a0, -2.6, e), (a0, b0, e), nose, tail, tile)
    slab(m, 3.9, 6.0, -18.1, -15.4, 21.9, 25.0, plain, top="98978f")
    if m.detail:
        ridge = [(x0+9.1, -2.55, z(RIDGE)), (x1-9.1, -2.55, z(RIDGE))]
        for a, b in ((ridge[0], ridge[1]), (nose, tail),
                     ((x0, y0, z(EAVE)), ridge[0]), ((x0, y1, z(EAVE)), ridge[0]),
                     ((x1, y0, z(EAVE)), ridge[1]), ((x1, y1, z(EAVE)), ridge[1]),
                     ((a0, b0, e), nose), ((a1, b0, e), nose)):
            m.beam(a, b, .12, "9d5540", 4)
    pavilion(m, WEST, 3)
    pavilion(m, EAST, 1)
    quad_front(m)
    stairs(m)
    frame(m)
    garden_faces(m)
    plaza_entry(m)
    pergola(m)
