"""Bizzell Memorial Library · Norman, Oklahoma.

Three connected phases. The 1928 Collegiate Gothic front and its turreted
entry stand to the south, the 1958 stacks behind it, the 1982 Neustadt Wing
to the west. Plans below are written in the metres of the site survey and
moved to the model origin by at(). Z = 0 is 356.8 m in the lidar survey.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, circle, clay, glass, lit_stone, metal, warm

PLACE = dict(name="Bizzell Memorial Library", at=[-97.44587856, 35.20825340],
             angle=0, group="attraction", detail=70, replace=[],
             view=[-1, -24, 6, 18.25, 55, -24], anchor=[17, -57, 24])

EAST, NORTH = 80, -250          # survey metres to model metres
BASE = -5                       # below the sunken court beside the wing

RED = brick("a8503c")           # 1928
STACK = brick("9f4f3d")         # 1958
WING = brick("a95540")          # 1982
WING_PLAIN = brick("9c4c39")
STONE = ashlar("ddd2bb")
TRIM = "e6dcc6"
CONCRETE = "dcd3c1"
TILE = clay("6f9d86")
ROOF = "c3c3bd"
PALE = "d3d3cd"
DARK = glass("33414b")
BRONZE = glass("2b3138")
LAMP = warm("6b5a45")


def at(x, y):
    return x+EAST, y+NORTH


def rect(x0, x1, y0, y1):
    return [at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)]


def block(m, x0, x1, y0, y1, z, h, tint, cap=None, bottom=False):
    x, y = at((x0+x1)/2, (y0+y1)/2)
    m.box(x, y, z, x1-x0, y1-y0, h, tint, top=cap, bottom=bottom)


def slab(w, s, z, width, depth, h, tint, out=0., top=None):
    """Trim fixed to a wall: front, ends and top. Same placement as Wall.box."""
    m, a, b, f, k = w.model, s-width/2, s+width/2, out+depth/2, out-depth/2
    e = z+h
    m.quad(w.pt(a, z, f), w.pt(b, z, f), w.pt(b, e, f), w.pt(a, e, f), tint)
    m.quad(w.pt(b, z, f), w.pt(b, z, k), w.pt(b, e, k), w.pt(b, e, f), tint)
    m.quad(w.pt(a, z, k), w.pt(a, z, f), w.pt(a, e, f), w.pt(a, e, k), tint)
    m.quad(w.pt(a, e, f), w.pt(b, e, f), w.pt(b, e, k), w.pt(a, e, k), top or tint)


def occupied(seed, i, floor):
    """About a quarter of the rooms, the same ones at both scales."""
    return (seed*37+i*53+floor*71+(i*floor)*19) % 101 < 27


def pointed(w, s, z, width, h, tint, out, rise=.34, n=8):
    """Four-centred Gothic head over a rectangular opening."""
    if not w.model.detail:
        n = 4
        if rise < .2:
            return w.panel(s, z, width, h, tint, out)
    spring = z+h-width*rise
    w.panel(s, z, width, spring-z, tint, out)
    def p(j):
        t = 2*j/n-1
        return w.pt(s+t*width/2, spring+width*rise*(1-abs(t)**2.1)**.72, out)
    mid = w.pt(s, spring, out)
    for j in range(n):
        w.model.tri(mid, p(j+1), p(j), tint)


def tracery(w, s, z, width, h, pane, out=.05, lights=4, transom=None):
    """Stone surround, dark leaded pane and upright mullions."""
    m = w.model
    if m.detail:
        pointed(w, s, z-.16, width+.5, h+.42, TRIM, out)
    pointed(w, s, z, width, h, pane, out+.05)
    if m.detail:
        for j in range(1, lights):
            u = (j/lights-.5)*width
            w.panel(s+u, z, .09, h-width*.34*(.12+1.5*abs(u/width)), TRIM, out+.09)
        if transom:
            w.panel(s, z+transom, width, .13, TRIM, out+.1)
        slab(w, s, z-.3, width+.5, .3, .18, TRIM, out=.1)


def crenels(w, z, top, start=0, stop=None, pitch=1.16):
    """Low stone-capped battlement. A plain top rail keeps the skyline far away."""
    stop = w.length if stop is None else stop
    span, mid = stop-start, (start+stop)/2
    if not w.model.detail:
        w.box(mid, z, span, .4, top-z, TRIM, out=-.2)
        return
    w.box(mid, z, span, .4, .16, TRIM, out=-.2)
    n = max(1, round(span/pitch))
    for j in range(n):
        s = start+(j+.5)*span/n
        w.box(s, z+.16, span/n*.56, .4, top-z-.16, TRIM, out=-.2)


def mansard(m, a, b, z, top, run, start=0., end=0.):
    """One tiled slope. A to B walks the eave with the building on the left."""
    w = m.wall(a, b)
    m.quad(w.pt(0, z, 0), w.pt(w.length, z, 0),
           w.pt(w.length-end, top, -run), w.pt(start, top, -run), TILE)
    # Square ends are closed. Mitred ones meet the next slope.
    if not start:
        m.tri(w.pt(0, z, 0), w.pt(0, top, -run), w.pt(0, z, -run), RED)
    if not end:
        m.tri(w.pt(w.length, z, 0), w.pt(w.length, z, -run), w.pt(w.length, top, -run), RED)


def turret(m, sx, sy, r, base, top, crown=True):
    """Octagonal Gothic turret with stone bands, quoins and battlement."""
    x, y = at(sx, sy)
    turn = pi/8
    foot = 1.12*r
    if not m.detail:
        q = r*1.05
        if base < 0:
            m.column(x, y, BASE, foot*1.1, 5.9, STONE, 8, phase=turn, cap=False)
            base = .9
        m.column(x, y, base, q, top-1.05-base, RED, 8, phase=turn, cap=False)
        m.column(x, y, top-1.05, r*1.07, .55 if crown else 1.05, TRIM, 8, phase=turn)
        if crown:
            for i in range(0, 8, 2):
                a = tau*i/8
                m.box(x+r*.93*cos(a), y+r*.93*sin(a), top-.5, .24, r*.5, .5, TRIM, a, bottom=False)
        return
    if base < 0:
        m.column(x, y, BASE, foot*1.1, 5.9, STONE, 8, phase=turn)
        m.column(x, y, .9, foot, 5.9, RED, 8, phase=turn, cap=TRIM)
        m.column(x, y, 6.8, r*1.06, 8.2, RED, 8, phase=turn, cap=TRIM)
        shaft = 15.
    else:
        shaft = base
    neck = top-1.05
    m.column(x, y, shaft, r, neck-shaft, RED, 8, phase=turn, cap=False)
    m.column(x, y, neck, r*1.07, .55, TRIM, 8, phase=turn, cap="8d8a82")
    # Merlons occupy the corners of the crown.
    for i in range(8):
        a = tau*i/8
        m.box(x+r*.93*cos(a), y+r*.93*sin(a), neck+.55, .24, r*.5, .5,
              TRIM, a, bottom=False)
    bands = [(6.7, foot*1.05), (14.8, r*1.13), (16.2, r*1.09)] if base < 0 else []
    if crown:
        bands += [(top-4.6, r*1.09), (top-2.4, r*1.1)]
    for z, q in bands:
        if z > shaft or base < 0:
            m.column(x, y, z, q, .22, TRIM, 8, phase=turn)
    for i in range(8):
        a = turn+tau*i/8
        k, end = (.9 if base < 0 else shaft), neck
        j = 0
        while k < end-.3:
            q = foot if k < 6.7 else r*1.06 if k < 14.9 else r
            m.box(x+q*cos(a)*.985, y+q*sin(a)*.985, k, .17,
                  .46 if j % 2 else .26, min(.98, end-k), TRIM, a, bottom=False, top=False)
            k += .98
            j += 1
        if crown and i % 2 == 0:       # plain stone rain spouts
            m.beam((x+r*cos(a), y+r*sin(a), top-2.35),
                   (x+(r+.78)*cos(a), y+(r+.78)*sin(a), top-2.12), .15, TRIM, 4, .1)


def gothic_front(m):
    """1928: reading room over offices, with four corner turrets."""
    x0, x1, y0, y1 = -91.9, -34.1, 190.5, 215.2
    ring = rect(x0, x1, y0, y1)
    m.prism(ring, BASE, 1., STONE, cap=False)
    m.prism(ring, 1., 13.9, RED, cap="8f8d86")
    walls = m.walls(ring)
    # The survey shows a 16.6 m roof rim around a lower 15.1 m deck.
    m.prism(rect(-88.6, -37.4, 193.9, 215.2), 13.9, 15.1, "a59d90", cap=ROOF)
    block(m, -88.6, -37.4, 193.9, 200.8, 15.1, 1.5, PALE)
    for a, b in ((-88.6, -80), (-46, -37.4)):
        block(m, a, b, 200.8, 215.2, 15.1, 1.5, PALE)
    for a, b in ((-91.4, -88.6), (-37.4, -34.6)):       # deck behind the gables
        block(m, a, b, 193.9, 203.7, 13.9, 2.7, RED, PALE)
    # Tiled slopes, front and flanks.
    for a, b in ((x0+1., -68.2), (-57.9, x1-1.)):
        mansard(m, at(a, 191.4), at(b, 191.4), 13.7, 16.6, 2.5)
    mansard(m, at(-35, 203.8), at(-35, 215.2), 13.8, 16.6, 2.4)
    mansard(m, at(-91, 215.2), at(-91, 203.8), 13.8, 16.6, 2.4)

    south, east, _, west = walls
    # Six bays each side of the entry.
    for side, (a, b) in enumerate(((1.7, 23.3), (34.5, 56.1))):
        crenels(south, 13.9, 14.9, a-.4, b+.4)
        for z, h in ((.86, .3), (5.75, .24), (13.05, .24)):
            slab(south, (a+b)/2, z, b-a, .26, h, TRIM, out=.12)
        for i in range(6):
            s = a+(i+.5)*(b-a)/6
            k = side*6+i
            # The great reading room keeps a warm glow in scattered windows.
            tracery(south, s, 6.35, 2.1, 6.2, LAMP if k in (1, 4, 6, 9, 10) else DARK, transom=2.)
            pointed(south, s, 1.85, 1.95, 2.25, LAMP if k in (3, 8) else DARK, .1, .16)
            if m.detail:
                south.panel(s, 1.68, 2.35, 2.62, TRIM, .05)
                for u in (-.33, .33):
                    south.panel(s+u, 1.85, .09, 2., TRIM, .13)
                south.panel(s, -.55, 1.7, .85, BRONZE, .05)
        for i in range(7):
            s = a+i*(b-a)/6
            if not m.detail:
                slab(south, s, BASE, .6, .45, 18, RED, out=.16, top=TRIM)
                continue
            slab(south, s, BASE, .62, .62, 5.9, STONE, out=.2)
            slab(south, s, .9, .62, .62, 4.9, RED, out=.2, top=TRIM)
            slab(south, s, 5.8, .5, .4, 7.2, RED, out=.14, top=TRIM)
            for z in (1.6, 3.1, 4.6, 7.2, 8.9, 10.6, 12.2):
                south.panel(s, z, .62 if z < 5.8 else .5, .6, TRIM, out=.53 if z < 5.8 else .36)

    # Gabled ends hold a tall bay. Three regular bays continue behind it.
    for sign, w in ((1, east), (-1, west)):
        def s_at(y):
            return y-y0 if sign > 0 else y1-y
        mid = s_at(197.3)
        w.box(mid, 13.9, 10.4, .5, 1.9, RED, out=-.25, top=TRIM)
        for width, z, h in ((7.2, 15.8, .75), (4.6, 16.55, .7), (2.2, 17.25, .65)):
            w.box(mid, z, width, .5, h, RED, out=-.25, top=TRIM)
            if m.detail:
                w.box(mid, z+h-.16, width+.16, .62, .18, TRIM, out=-.25)
        w.box(mid, BASE, 5.0, 1.5, 6., STONE, out=.75)
        w.box(mid, 1., 5.0, 1.5, 13.1, RED, out=.75, top=TRIM)
        w.box(mid, 14.1, 5.2, 1.6, .32, TRIM, out=.75)
        tracery(w, mid, 5.9, 3.5, 7.4, LAMP if sign > 0 else DARK, out=1.54, lights=6, transom=2.6)
        w.panel(mid, 1.7, 3.3, 2.6, DARK, 1.56)
        a, b = sorted((s_at(204.2), s_at(214.9)))
        crenels(w, 13.9, 14.9, a, b)
        for z, h in ((.86, .3), (5.75, .24), (13.05, .24)):
            slab(w, (a+b)/2, z, b-a, .26, h, TRIM, out=.12)
        for i in range(3):
            s = a+(i+.5)*(b-a)/3
            tracery(w, s, 6.35, 2.1, 6.2, LAMP if i == 1+(sign < 0) else DARK, transom=2.)
            pointed(w, s, 1.85, 1.95, 2.25, DARK, .1, .16)
        for i in range(1, 3):
            slab(w, a+i*(b-a)/3, BASE, .62, .62, 17.6, RED, out=.2, top=TRIM)
        for y in (191.2, 203.6):
            turret(m, x1+.1 if sign > 0 else x0-.1, y, .95, -1, 16.4, crown=False)

    # Air handling on the low deck, paired about the entry axis.
    for x in (-78, -48):
        block(m, x-2.7, x+2.7, 202, 208.2, 15.1, 2., "dddeda", "e9e9e5")
        if m.detail:
            c = at(x, 205.1)
            m.column(*c, 17.1, 1.25, .35, metal("b8bdbd"), 12)
    for x in (-71.2, -54.8):
        block(m, x-1.1, x+1.1, 209.5, 212.7, 15.1, 1.1, "b9bab6", PALE)


def entry(m):
    """Battlemented entry pavilion, a deep recess and stepped stone portal."""
    c = -63.15
    # Recessed lower room, then the pavilion wall carried across the turrets.
    block(m, c-4.9, c+4.9, 191., 198.2, BASE, 19., RED)
    for sx in (-1, 1):
        x = c+sx*4.25
        block(m, x-.65, x+.65, 188.8, 191., BASE, 19.1, RED)
    block(m, c-4.9, c+4.9, 188.8, 198.2, 14., 5.25, RED, ROOF, bottom=True)
    ring = rect(c-4.9, c+4.9, 188.8, 198.2)
    walls = m.walls(ring)
    for k, w in enumerate(walls):
        w.box(w.length/2, 19.1, w.length, .45, 1.25, TRIM, out=-.18)
        n = 5 if k % 2 == 0 else 4
        for j in range(n):
            w.box((j+.5)*w.length/n, 20.35, w.length/n*.58, .45, .95, TRIM, out=-.18)
        if k in (1, 3):
            for s in (3.2, 6.2):
                w.box(s, 16.9, 1., .16, 1.75, TRIM, out=.05)
                w.panel(s, 17.05, .62, 1.4, DARK, .15)
    for x, y in ((c-4.8, 188.3), (c+4.8, 188.3), (c-4.8, 198.1), (c+4.8, 198.1)):
        turret(m, x, y, 1.5, -1 if y < 190 else 14.2, 23.3)

    front = walls[0]
    mid = front.length/2
    # Projecting stone gallery with a hanging scalloped edge.
    front.box(mid, 14.05, 6.9, 1.2, 2.2, STONE, out=.55, top=TRIM)
    if m.detail:
        front.box(mid, 16.12, 7., 1.3, .2, TRIM, out=.56)
    for j in range(7):
        s = mid+(j-3)*.95
        front.box(s, 13.45, .42, 1.1, .6, TRIM, out=.55) if m.detail else front.panel(s, 13.45, .42, .6, TRIM, 1.1)
        if m.detail:
            front.box(s, 14.3, .13, .14, 2.4, TRIM, out=1.18)
            front.box(s, 16.7, .3, .24, .38, TRIM, out=1.18)
            if j < 6:
                front.panel(s+.475, 14.55, .55, 1.25, "c6baa3", 1.17)
    for j in range(3):
        s = mid+(j-1)*1.95
        slab(front, s, 16.3, .95, .14, 1.95, TRIM, out=.05)
        pointed(front, s, 16.35, .55, 1.65, LAMP if j == 1 else DARK, .14)
    # Two slim uprights end in simple finials above the battlement.
    for u in (-.98, .98):
        front.box(mid+u, 18.2, .2, .22, 3.2, TRIM, out=.14)
        x, y = front.xy(mid+u, .14)
        m.lathe(x, y, [(.12, 21.3), (.32, 21.65), (.2, 21.9), (0, 21.95)], TRIM, 6 if m.detail else 3)
    if m.detail:                       # blank roundel, no emblem
        x, y = front.xy(mid, .06)
        for i in range(14):
            a, b = tau*i/14, tau*(i+1)/14
            m.tri((x, y, 19.), (x+.42*cos(a), y, 18.72+.42*sin(a)),
                  (x+.42*cos(b), y, 18.72+.42*sin(b)), TRIM)

    back = m.wall(at(c-3.6, 190.4), at(c+3.6, 190.4))
    for j in (0, 1):
        tracery(back, 1.95+j*3.3, 6.6, 2.1, 6.4, LAMP, transom=2.)
    slab(back, 3.6, 6.2, .5, .3, 7.8, TRIM, out=.12)
    # Stone portal between the turrets.
    p = m.wall(at(c-3.35, 188.), at(c+3.35, 188.))
    s = p.length/2
    p.box(s, BASE, 6.7, 3., 11.9, STONE, out=-1.5, top=TRIM)
    for width, z in ((5.7, 6.9), (4.3, 7.45), (2.9, 8.)):
        p.box(s, z, width, .5, .57, STONE, out=-.25, top=TRIM)
    p.box(s, 8.5, .9, .5, 1.2, STONE, out=-.25)
    if m.detail:
        p.box(s, 6.75, 6.9, .7, .2, TRIM, out=-.2)
    x, y = p.xy(s, -.25)
    m.column(x, y, 9.7, .42, 1.1, TRIM, 4, 0, phase=pi/4)
    pointed(p, s, -.35, 4.9, 5.1, "c9bda6", .04)
    pointed(p, s, -.35, 4.1, 4.65, "4b2c20", .08)
    if m.detail:
        for j in range(4):
            p.panel(s+(j-1.5)*.92, .5, .62, 1.75, warm("8a6844"), .12)
            p.panel(s+(j-1.5)*.92, 2.55, .72, .95, warm("8a6844"), .12)
    else:
        p.panel(s, .5, 3.4, 2.9, warm("5e4731"), .12)
    for i, z in enumerate((-.35, -.52, -.69)):
        if m.detail or i == 1:
            p.box(s, BASE, 6.+i*.5, 1.1+i*.42, z-BASE, STONE, out=.55+i*.21)
    for u in (-2.9, 2.9):
        m.light(*p.pt(s+u, 2.6, .9), 6.5, "ffc588", True)


def stacks(m):
    """1958 addition. Window spacing is an estimate behind heavy planting."""
    ring = rect(-98.5, -26., 215., 248.5)
    m.prism(ring, BASE, .9, STONE, cap=False)
    m.prism(ring, .9, 13.9, STACK, cap="8f8d86")
    m.prism(rect(-97.9, -28.7, 217.8, 245.4), 13.9, 16.6, "a69a8c", cap=PALE)
    south, east, north, west = m.walls(ring)
    # Raised brick centre bays, seen at 17.0 m to the north and east.
    block(m, -71.8, -53.4, 245.4, 248.6, 13.9, 2.7, STACK, PALE)
    block(m, -28.7, -25.9, 221.3, 242., 13.9, 2.7, STACK, PALE)
    north.box(36.6, 16.6, 18.4, .4, .42, TRIM, out=-.1)
    east.box(231.65-215, 16.6, 20.7, .4, .42, TRIM, out=-.1)
    for a, b in ((-26.9, -53.4), (-71.8, -97.9)):
        mansard(m, at(a, 247.6), at(b, 247.6), 13.9, 16.6, 2.2, start=1.8 if a > -30 else 0)
        north.box(-26-(a+b)/2, 13.9, abs(b-a)+1.7, .4, .9, TRIM, out=-.2)
    for a, b in ((215.9, 221.3), (242., 247.6)):
        mansard(m, at(-26.9, a), at(-26.9, b), 13.9, 16.6, 1.8,
                1.9 if a < 220 else 0, 2.2 if a > 220 else 0)
        east.box((a+b)/2-215, 13.9, b-a+1.6, .4, .9, TRIM, out=-.2)
    for a, b in ((-97.9, -91.9), (-34.1, -26.9)):
        mansard(m, at(a, 215.9), at(b, 215.9), 13.9, 16.6, 1.9, end=1.8 if b > -30 else 0)
        south.box((a+b)/2+98.5, 13.9, b-a+1.6, .4, .9, TRIM, out=-.2)

    def windows(w, start, stop, count, seed):
        for i in range(count):
            s = start+(i+.5)*(stop-start)/count
            for f, (z, h) in enumerate(((1.8, 2.3), (5.6, 2.4), (9.5, 2.6))):
                on = occupied(seed, i, f)
                if m.detail:
                    w.panel(s, z-.14, 1.75, h+.28, TRIM, .04)
                if m.detail or on:
                    w.panel(s, z, 1.4, h, LAMP if on else DARK, .09)
                if m.detail:
                    w.panel(s, z, .08, h, TRIM, .12)
            if not m.detail:
                w.panel(s, 1.8, 1.4, 10.3, BRONZE, .05)
            if m.detail:
                slab(w, s+(stop-start)/count/2, BASE, .5, .4, 18.4, STACK, out=.12, top=TRIM)
    windows(north, .8, 71.7, 18, 3)
    windows(east, .8, 32.7, 8, 5)
    windows(south, 64.8, 71.8, 2, 2)
    for w in (north, east):
        slab(w, w.length/2, .82, w.length, .2, .25, TRIM, out=.08)
        slab(w, w.length/2, 13.2, w.length, .2, .24, TRIM, out=.08)

    # Pale penthouse and its three main air handlers.
    block(m, -78., -48.2, 215., 242.2, 16.6, 2.75, "c9ccc9", "dcddd8")
    if m.detail:
        for w in m.walls(rect(-78., -48.2, 215., 242.2)):
            w.box(w.length/2, 19.2, w.length, .3, .28, "e3e4df", out=.05)
    for x0, x1, y0, y1, top in ((-72.3, -68.2, 216.8, 222.8, 22.1), (-70.8, -66.6, 224., 231.6, 21.4),
                                (-59.6, -55.2, 224., 231.6, 21.4)):
        block(m, x0, x1, y0, y1, 19.35, top-19.35, "bfc5c5", "e8e9e5")
        if m.detail:
            x, y = at((x0+x1)/2, (y0+y1)/2)
            for d in (-1.6, 1.6):
                m.column(x, y+d, top, .95, .3, "7e8889", 10)
            block(m, x0-.05, x1+.05, y0+.6, y1-.6, 19.8, .9, "88908f")
    for x, y in ((-80.4, 222), (-45.8, 221.6)):
        block(m, x-1.1, x+1.1, y-2.4, y+2.4, 16.6, 1.5, "c7cac7", PALE)
    for x in (-90.4, -35.4):
        for y in (225.2, 238.4):
            block(m, x-.9, x+.9, y-.9, y+.9, 16.6, .95, "e1e2de")


def group(m, a, b, tall=True, seed=0, floor=None, corner=0):
    """Three deep slots between four brick fins, banded in pale concrete.

    A to B is the measured outer face of the fins.
    """
    w = m.wall(a, b)
    n, fin, deep = 3, 1.02, .85
    pitch = (w.length-fin)/n
    top = 20.65 if tall else 16.6
    for i in range(n+1):
        x, y = w.xy(fin/2+i*pitch, -deep/2)
        m.box(x, y, BASE, fin, deep, top-BASE, WING, w.angle, bottom=False)
    bands = [(4.9, 6.), (14.3, 15.5)]+([(18.6, 19.9)] if tall else [])
    for z, end in bands:
        fix = w.box if z == bands[-1][0] else lambda *q, out: slab(w, *q, out=out)
        fix(w.length/2, z, w.length+.08, deep+.04, end-z, CONCRETE, out=-deep/2+.03)
    gap = pitch-fin
    slit = min(.72, gap*.55)

    def taper(s, z, end):
        """Concrete hopper from the full bay in front to the window behind."""
        q = [w.pt(s-gap/2, z, 0), w.pt(s+gap/2, z, 0),
             w.pt(s+slit/2, end, .04-deep), w.pt(s-slit/2, end, .04-deep)]
        m.quad(*(q if end > z else q[::-1]), CONCRETE)
        for e in (-1, 1):
            t = [w.pt(s+e*gap/2, z, 0), w.pt(s+e*gap/2, end, .04-deep),
                 w.pt(s+e*slit/2, end, .04-deep)]
            m.tri(*(t if (e > 0) == (end > z) else t[::-1]), CONCRETE)

    for i in range(n):
        s = fin/2+(i+.5)*pitch
        panes = [(7.1, 2.), (11.3, 2.)]+([(16.1, 1.8)] if tall else [])
        if not m.detail:                # one dark strip, then the same lit rooms
            w.panel(s, 7.1, slit, 10.8 if tall else 6.2, BRONZE, .03-deep)
        for f, (z, h) in enumerate(panes):
            if m.detail or occupied(seed, i, f):
                w.panel(s, z, slit, h, LAMP if occupied(seed, i, f) else BRONZE, .08-deep)
        w.panel(s, 9.1, slit, 2.2, CONCRETE, .05-deep)
        if m.detail:
            taper(s, 6., 7.1)
            taper(s, 14.3, 13.3)
            if tall:
                taper(s, 15.5, 16.2)
                taper(s, 18.6, 17.8)
    # Ground floor set just behind the fins: solid brick or a wide window.
    back = 1.5
    if floor != "open":
        # Stop short at an outside corner, where two of these walls meet.
        lo = back if corner < 0 else .05
        hi = w.length-(back if corner > 0 else .05)
        slab(w, (lo+hi)/2, BASE, hi-lo, .3, 4.95-BASE, WING_PLAIN, out=-back-.15)
        if floor:
            kind, z, h = floor
            for i in range(n):
                if not m.detail and i != 1:
                    continue
                e0 = max(lo+.05, fin/2+i*pitch+.06)
                e1 = min(hi-.05, fin/2+(i+1)*pitch-.06)
                w.panel((e0+e1)/2, z, e1-e0, h, kind if i == 1 else BRONZE, .05-back)
            if m.detail:
                w.panel((lo+hi)/2, z-.55, hi-lo-.1, .55, CONCRETE, .06-back)


def wing(m):
    """1982 Neustadt Wing, nearly mirrored about its west entry."""
    axis = 232.1
    deep, back = .85, 1.8
    def upper(x0, x1, y0, y1, z, cap):
        """Floors above an open ground-level reveal."""
        m.prism(rect(x0, x1, y0, y1), 4.9, z, WING, cap=cap, bottom=True)
    # Core and connection to the stacks. The west notch lights the entry bay.
    m.prism(rect(-132.7+1.45, -98.6, 219.2, 245.2), BASE, 4.9, WING_PLAIN, cap=False)
    core = [at(*p) for p in ((-132.7, 219.2), (-103.6, 219.2), (-103.6, 245.2), (-132.7, 245.2),
                             (-132.7, 235.9), (-124.2, 235.9), (-124.2, 228.3), (-132.7, 228.3))]
    m.prism(core, 4.9, 24.75, WING_PLAIN, cap="cfcfca")
    walls = m.walls(core)
    for w in walls:
        w.box(w.length/2, 24.15, w.length, .3, .85, CONCRETE, out=-.1)
    for y in (220.2, 227.7, 236.4, 244.2):
        block(m, -133.5, -131.6, y-.8, y+.8, 15., 11.1, WING, WING)
        block(m, -133.55, -131.55, y-.84, y+.84, 24., .95, CONCRETE)
    # Dark louvre in the plain east wall, over the connecting roof.
    walls[1].panel(13, 20.2, 6.2, 3.8, "4c4a49", .05)
    block(m, -107.4, -105, 230.9, 232.7, 24.75, .9, WING)
    block(m, -103.6, -98.6, 219.2, 245.2, 4.9, 14.85, WING_PLAIN, PALE)
    link = m.wall(at(-98.6, 219.2), at(-98.6, 245.2))
    link.box(13, 18.6, 26, .35, 2., CONCRETE, out=-.17)

    for sign in (-1, 1):
        def ys(a, b):
            return sorted((axis+sign*a, axis+sign*b))
        # Wide shoulder, narrow end and central end bay, stepping away.
        lo, hi = ys(13.1, 20.4)
        ends = {"y0": deep if sign < 0 else 0, "y1": deep if sign > 0 else 0}
        upper(-135.4+deep, -101.1, lo+ends["y0"], hi-ends["y1"], 19.6, PALE)
        m.prism(rect(-135.4+back, -101.1, lo+ends["y0"]*2.7, hi-ends["y1"]*2.7), BASE, 4.9, WING_PLAIN, cap=False)
        l2, h2 = ys(20.4-deep, 29.3)
        membrane = "4d5459" if sign < 0 else PALE     # dark roof in the 2021 photo
        # Leave the fins' depth outside the wall, on the west and the end.
        a, b = (l2+deep, h2) if sign < 0 else (l2, h2-deep)
        upper(-132.5+deep, -103.6, a, b, 19.45, membrane)
        a, b = (l2+back, h2) if sign < 0 else (l2, h2-back)
        m.prism(rect(-132.5+back, -103.6-.4, a, b), BASE, 4.9, WING_PLAIN, cap=False)
        l3, h3 = ys(29.3-deep, 31.9-deep)
        upper(-122.7, -113.5, l3, h3, 19.5, PALE)
        g0, g1 = ys(27.4, 30.35)
        block(m, -122.9, -113.3, g0, g1, BASE, 9.95, WING_PLAIN)
        # West front: end, shoulder and low bay.
        def west(a, b, x, **k):
            p, q = ys(a, b)
            group(m, at(x, q), at(x, p), **k)
        west(20.45, 29.3, -132.5, corner=-sign, seed=11+sign, floor=(LAMP if sign > 0 else BRONZE, 1.8, 2.4))
        west(13.1, 20.4, -135.4, seed=15+sign, floor=(BRONZE, 1.8, 2.4))
        p, q = ys(4., 12.4)
        m.prism(rect(-136.9+deep, -132.7, p, q), BASE, 15.3, WING, cap="b9a99b")
        group(m, at(-136.9, q), at(-136.9, p), tall=False, seed=21+sign)
        # North and south ends carry the same rhythm.
        def end(x0, x1, d, **k):
            y = axis+sign*d
            group(m, *((at(x0, y), at(x1, y)) if sign < 0 else (at(x1, y), at(x0, y))), **k)
        end(-132.5, -123.6, 29.3, corner=sign, seed=31+sign, floor=(BRONZE, 1.6, 2.4))
        end(-123.5, -112.7, 31.9, seed=35+sign)
        end(-112.6, -103.6, 29.3, seed=41+sign, floor=(BRONZE, 1.6, 2.4))
        # Solid returns and pale upper rails on the quieter east side.
        for x, p, q in ((-103.6, 20.4, 29.3), (-101.1, 13.1, 20.4)):
            p, q = ys(p, q)
            w = m.wall(at(x, p), at(x, q))
            for z, h in ((14.3, 1.2), (18.6, 1.3)):
                w.box(w.length/2, z, w.length, .3, h, CONCRETE, out=-.08)
            w.box(w.length/2, 19.9, w.length, .5, .7, WING, out=-.25)
    block(m, -109.4, -105.4, 246, 248.4, 19.6, 2.65, WING_PLAIN, PALE)

    # Entry bay breaks forward on the axis under a taller parapet.
    upper(-138.+deep, -124.2, 228.3, 235.9, 19.65, PALE)
    group(m, at(-138., 235.9), at(-138., 228.3), seed=7, floor="open")
    door = m.wall(at(-134.6, 235.8), at(-134.6, 228.4))
    s = door.length/2
    slab(door, s, BASE, 7.4, 3.4, 9.95, WING_PLAIN, out=-1.7)
    door.panel(s, .5, 6., 3.9, BRONZE, .06)
    for j in range(4):
        door.panel(s+(j-1.5)*1.35, .6, 1.1, 2.4, warm("8a7558"), .12)
    m.light(*door.pt(s, 4., 3.), 7, "ffd09a")


def build(m):
    if not m.detail:                # undersides never show at a distance
        solid = m.box
        m.box = lambda *a, **k: solid(*a, **{**k, "bottom": False})
    gothic_front(m)
    entry(m)
    stacks(m)
    wing(m)
