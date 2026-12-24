"""Kyle Field · College Station, Texas.

Local +Y runs along the gridiron toward the north stand. Z starts at the
playing surface, 2 to 3 m below the plazas outside. Ring points are read from
lidar returns. Hidden walls and the underside of the decks are estimates.
"""
from math import atan2, cos, hypot, pi, sin
from art import (
    along, ashlar, brick, curtain, display, edges, glass, lit, metal, rectangle, seats, turf,
)

PLACE = dict(name='Kyle Field', at=[-96.34037219, 30.60988121], angle=38.8,
             group='attraction', view=[0, 2, 14, 17.0, 52, 184], detail=190,
             anchor=[0, 0, 60], replace=[])

BRICK = brick('9a5444')
STONE = ashlar('d3bfa0')
CREAM = 'ddceb2'
CONCRETE = 'b9b0a1'
UNDER = '8f887c'
SHADE = '38332f'
STEEL = metal('7d868c')
PANEL = metal('9a9c9b')
WHITE = 'e6e5df'
BENCH = seats('bdbcb6')
MAROON = seats('74343a')
AISLE = 'd3cec2'


def on(p, q, t):
    """A point part way between two 3D points."""
    return along(p, q, t)


def strut(m, a, b, r, tint):
    """A square steel member, reduced to a filtered line in the overview."""
    if m.detail:
        m.beam(a, b, r, tint, 4)
    else:
        m.wire(a, b, r, tint)


def trim(m, w, s, z, wide, deep, h, tint, out=0, top=None):
    """A projecting box. The overview drops the faces against the wall."""
    if m.detail:
        w.box(s, z, wide, deep, h, tint, out, top)
        return
    f = out+deep/2
    w.panel(s, z, wide, h, tint, f)
    m.quad(w.pt(s-wide/2, z+h, f), w.pt(s+wide/2, z+h, f),
           w.pt(s+wide/2, z+h, 0), w.pt(s-wide/2, z+h, 0), top or tint)


def deck(m, front, back, rows, paint, closed=False, base=None, step=10.2):
    """Stepped seating between two clockwise rails, with radial aisles."""
    n = len(front)
    count = rows if m.detail else 1
    spans = [(j, (j+1) % n) for j in range(n if closed else n-1)]
    for j, k in spans:
        tint = paint(j) if callable(paint) else paint
        width = (hypot(front[k][0]-front[j][0], front[k][1]-front[j][1])
                 + hypot(back[k][0]-back[j][0], back[k][1]-back[j][1]))/2
        for i in range(count):
            a, b = (on(front[p], back[p], i/count) for p in (j, k))
            c, d = (on(front[p], back[p], (i+1)/count) for p in (j, k))
            if m.detail:
                u, v = (*a[:2], c[2]), (*b[:2], d[2])
                m.quad(a, b, v, u, tint)
                a, b = u, v
            m.quad(a, b, d, c, tint)
        aisles = int(width/step+.5)
        for i in range(aisles):
            t = (i+.5)/aisles
            s = .52/max(width, 1)
            lift = .1 + (abs(back[j][2]-front[j][2])/rows if m.detail else 0)

            def at(q, e):
                x, y, z = on(on(front[j], front[k], q), on(back[j], back[k], q), e)
                return x, y, z+lift
            m.quad(at(t-s, 0), at(t+s, 0), at(t+s, 1), at(t-s, 1), AISLE)
    if base is not None and not closed:
        for p, q in ((front[0], back[0]), (back[-1], front[-1])):
            m.quad((*p[:2], base), (*q[:2], base), q, p, CONCRETE)


def fascia(m, rail, low, ribbon=None, club=False, closed=False, tall=False):
    """Concourse gap, pale parapet and optional LED strip at a deck front."""
    n = len(rail)
    for j in range(n if closed else n-1):
        (x, y, z), (u, v, w) = rail[j], rail[(j+1) % n]
        a, b = (low[j], low[(j+1) % n]) if isinstance(low, list) else (low, low)
        back = curtain('56666f') if club else SHADE
        if tall:
            # Shaded middle deck, its ribbon front, then the club glazing.
            for c, d, tint in ((None, 13.2, SHADE), (13.2, 14.9, CREAM), (14.9, 18.4, SHADE),
                               (18.4, None, back)):
                m.quad((x, y, a if c is None else c), (u, v, b if c is None else c),
                       (u, v, w-1.35 if d is None else d), (x, y, z-1.35 if d is None else d), tint)
        else:
            m.quad((x, y, a), (u, v, b), (u, v, w-1.35), (x, y, z-1.35), back)
        m.quad((x, y, z-1.35), (u, v, w-1.35), (u, v, w+.75), (x, y, z+.75), CREAM)
        if ribbon:
            length = hypot(u-x, v-y)
            dx, dy = (v-y)/length*.09, -(u-x)/length*.09
            c, d = (14.4, 14.4) if tall else (z, w)
            m.quad((x+dx, y+dy, c-.85), (u+dx, v+dy, d-.85),
                   (u+dx, v+dy, d+.1), (x+dx, y+dy, c+.1), ribbon)


def overhang(m, mid, rim, top, brick_top, bay=9.5):
    """End stand exterior: brick bays, recessed gallery and concrete rakers."""
    wall = [on(p, q, .34) for p, q in zip(rim, mid)]
    inner = [on(p, q, .56) for p, q in zip(rim, mid)]
    for j in range(len(rim)-1):
        # Travel from the right hand end, so that every wall faces out.
        a, b = rim[j+1], rim[j]
        p, q = wall[j+1], wall[j]
        r, s = inner[j+1], inner[j]
        soffit = -1.9
        m.quad((*a[:2], a[2]+soffit), (*b[:2], b[2]+soffit), (*b[:2], top), (*a[:2], top), CONCRETE)
        m.quad((*b[:2], b[2]), (*a[:2], a[2]), (*a[:2], top), (*b[:2], top), CONCRETE)
        m.quad((*r[:2], r[2]+soffit), (*s[:2], s[2]+soffit), (*b[:2], b[2]+soffit), (*a[:2], a[2]+soffit), UNDER)
        m.quad((*r[:2], brick_top), (*s[:2], brick_top), (*s[:2], s[2]+soffit), (*r[:2], r[2]+soffit), SHADE)
        m.quad((*p[:2], brick_top), (*q[:2], brick_top), (*s[:2], brick_top), (*r[:2], brick_top), CONCRETE)
        w = m.wall(p[:2], q[:2])
        m.quad(w.pt(0, -1), w.pt(w.length, -1), w.pt(w.length, brick_top), w.pt(0, brick_top), BRICK)
        bays = max(1, round(w.length/bay))
        for i in range(bays+1):
            t = i/bays
            if m.detail or i % 2 == 0:
                m.beam(on((*a[:2], a[2]-2.5), (*b[:2], b[2]-2.5), t),
                       on((*r[:2], r[2]-2.5), (*s[:2], s[2]-2.5), t), .62, CONCRETE, 4 if m.detail else 3)
            trim(m, w, t*w.length, -1, 2.3, 2.2, brick_top+1.6, BRICK, .5, top=CREAM)
        for i in range(bays):
            c = (i+.5)*w.length/bays
            wide = w.length/bays-3.1
            w.panel(c, 2.6, wide, 4.6, glass('38424a'), .06)
            w.panel(c, 9.4, wide, 5.2, curtain('465765'), .06)
            w.panel(c, 16.8, wide, 7.6, curtain('465765'), .06)
            if m.detail:
                w.panel(c, 15.1, wide, 1.2, '6d3b32', .12)
                w.panel(c, 9.4, .4, 15, WHITE, .14)


def frontispiece(m, a, b, depth, top, roof, louvers=False):
    """A projecting entrance block with a deep glazed bay. A to B faces out."""
    w = m.wall(a, b)
    c, n = w.length/2, w.length
    opening = min(16.5, n*.43)
    side = (n-opening)/2
    recess = 2.6
    w.box(c, -1, n, depth-recess, roof+1, BRICK, -recess-(depth-recess)/2, top='c9c4b8')
    for s in (side/2, n-side/2):
        w.box(s, -1, side, recess, top+1, BRICK, -recess/2)
        trim(m, w, s, -1, side+.35, .5, 8.3, STONE, .05)
        trim(m, w, s, 20.4, side+.3, .4, 1.25, CREAM, .05)
    w.box(c, 28.6, opening, recess, top-28.6, BRICK, -recess/2)
    # Low parapet around the remaining roof.
    for s in (.35, n-.35):
        w.box(s, roof, .7, depth-recess, top-roof, BRICK, -recess-(depth-recess)/2)
    w.box(c, roof, n, .7, top-roof, BRICK, -depth+.35)
    for z, h, o in ((top-6.4, .8, .35), (top-5.5, .95, .6), (top-.55, .55, .25)):
        trim(m, w, c, z, n+2*o, .55+o, h, CREAM, o/2-.1)
    # Glazing, spandrel and a pale semicircular frame. The sign face is empty.
    w.panel(c, 2.7, opening, 4.8, glass('303b42'), -recess+.06)
    w.panel(c, 8.6, opening, 20, curtain('52666f'), -recess+.06)
    trim(m, w, c, 20.3, opening, .7, 1.2, CREAM, -recess+.35)
    trim(m, w, c, 7.5, n*.78, 3.2, .55, STEEL, 1.3)
    if m.detail:
        for i in range(1, 5):
            w.box(opening*i/5+side, 2.7, .24, .3, 25.9, WHITE, -recess+.2)
        for z in (13, 17, 24.6):
            w.box(c, z, opening, .2, .16, WHITE, -recess+.18)
        rad = opening*.43
        m.rail([w.pt(c+rad*cos(pi*i/10), 21.5+6.7*sin(pi*i/10), -recess+.35) for i in range(11)],
               .19, WHITE, 4)
        if louvers:
            for i in range(4):
                w.panel(n*(.29+.14*i), top-4, 2.7, 2.7, 'a9aaa5', .08)
    for s in (side*.55, n-side*.55):
        m.light(*w.pt(s, 5, 1), 10, 'ffc685')


def tower(m, x0, x1, y0, y1, house, outer):
    """Corner building with tall arches, a walled roof and stair penthouse."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -1, 31.3, BRICK, cap='bcb8ad')
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        n = w.length
        m.box(*w.xy(n/2, -.45), 31.3, n if i % 2 == 0 else n-1.8, .9, 3.35, BRICK, w.angle, top=CREAM)
        trim(m, w, n/2, 34.65, n+.4, 1.2, .35, CREAM, -.4)
        if i not in outer:
            continue
        trim(m, w, n/2, -1, n+.5, .5, 6.2, STONE, .05)
        bands = ((24.1, .65, .18), (29.1, .6, .25), (29.8, .75, .5))
        for z, h, o in bands if m.detail else ((24.1, .65, .18), (29.1, 1.45, .5)):
            trim(m, w, n/2, z, n+2*o, .4+o, h, CREAM, o/2)
        for j in range(3):
            s = n*(.5+(j-1)*.287)
            w.arch(s, 2.6, 8.2, 19.9, 'c98252', .33, 8 if m.detail else 5)
            w.arch(s, 2.6, 6.9, 19.1, SHADE, .42, 8 if m.detail else 5)
            for z in (9.3, 15):
                w.panel(s, z, 6.9, 1.0, CREAM, .5)
            if m.detail:
                w.panel(s, 10.5, 5.8, 2.2, curtain('4c4a47'), .48)
            trim(m, w, s, 6.4, 7.8, 2.3, .4, STEEL, 1.2)
            m.light(*w.pt(s, 7.7, 1.4), 9, 'ffb870')
    x, y, u, v = house
    m.box((x+u)/2, (y+v)/2, 31.3, u-x, v-y, 3.9, PANEL, top='d9d8d0', bottom=False)


def grandstand(m, side, y0, y1, xin, xout, face, ledge, top_front, top_back, gate):
    """Upper deck, suites and cantilever canopy on one touchline."""
    s = side
    yc, length = (y0+y1)/2, y1-y0

    def path(x, z):
        ends = (y0, y1) if s < 0 else (y1, y0)
        return [(x, y, z) for y in ends]
    x, z, ya, yb = top_front
    u, w = top_back
    order = (ya, yb) if s < 0 else (yb, ya)
    deck(m, [(x, y, z) for y in order], [(u, y, w) for y in order], 17, BENCH, base=20)
    # Dark gallery behind the raked brick piers.
    ground = m.wall(*([(face, yb), (face, ya)] if s < 0 else [(face, ya), (face, yb)]))
    n = ground.length
    m.quad(ground.pt(0, -1), ground.pt(n, -1), ground.pt(n, ledge), ground.pt(0, ledge), BRICK)
    back = abs(face-u)-.5
    m.quad(ground.pt(0, ledge), ground.pt(n, ledge), ground.pt(n, ledge, -back), ground.pt(0, ledge, -back), CONCRETE)
    m.quad(ground.pt(0, ledge, -back), ground.pt(n, ledge, -back), ground.pt(n, 46, -back), ground.pt(0, 46, -back), '5b544c')
    ground.box(n/2, (ledge+46)/2+2, n, 1.6, 1.3, CONCRETE, -back+.8)
    bays = round(n/9.3)
    for i in range(bays+1):
        t = i/bays*n
        if gate[0]+1 < ground.xy(t)[1] < gate[1]-1:
            continue
        foot, head = 2.7, .7
        v = [ground.xy(t-1.05, foot), ground.xy(t+1.05, foot), ground.xy(t+1.05, 0), ground.xy(t-1.05, 0)]
        r = [ground.xy(t-1.05, head), ground.xy(t+1.05, head), ground.xy(t+1.05, 0), ground.xy(t-1.05, 0)]
        m.prism(v, -1, ledge+1, BRICK, cap=CREAM, roof=r)
    for i in range(bays):
        t = (i+.5)*n/bays
        yy = ground.xy(t)[1]
        if gate[0]-2 < yy < gate[1]+2:
            continue
        wide = n/bays-2.3
        ground.panel(t, 1.8, wide, 4.3, glass('3a4144'), .06)
        ground.panel(t, 7.7, wide, 2.9, SHADE, .06)
        ground.panel(t, 12.2, wide, ledge-13.6, '4b4a49' if i % 5 else 'aaa9a3', .06)
        if m.detail:
            for z in (6.6, 11):
                ground.box(t, z, wide, .8, .85, CREAM if z > 8 else BRICK, .3)
    # Suite level hangs below the roof and shades the open gallery.
    xb = xout-s*2.2
    m.box(xb-s*4, yc, 45.6, 8, length-2.4, 6.9, PANEL, top=False)
    out = m.wall(*([(xb, y1-1.2), (xb, y0+1.2)] if s < 0 else [(xb, y0+1.2), (xb, y1-1.2)]))
    out.panel(out.length/2, 49.7, out.length-2, 1.75, glass('33434c'), .08)
    lamps = max(6, int(length/9))
    for i in range(lamps*2):
        if (i*7+3) % 5 == 0:
            out.panel((i+.5)*(out.length-2)/(lamps*2)+1, 49.9, 2.3, 1.3, lit('d5a873'), .15)
    # Canopy section: thin field edge, deep louvered outer edge.
    edge = [(xin, 51.35), (xin, 52.45), (xout, 56.75), (xout, 53.1)]
    for (a, b), (c, d), tint in ((edge[0], edge[1], PANEL), (edge[1], edge[2], WHITE),
                                 (edge[2], edge[3], STEEL), (edge[3], edge[0], '9c9d9a')):
        p, q = ((y0, y1) if s < 0 else (y1, y0))
        m.quad((a, p, b), (a, q, b), (c, q, d), (c, p, d), tint)
    for y in (y0, y1):
        ring = [(a, y, b) for a, b in edge]
        m.quad(*(ring if (y == y0) == (s > 0) else ring[::-1]), STEEL)
    if m.detail:
        m.box(xout+s*.02, yc, 54.8, .22, length, .2, 'c1c5c4')
        for i in range(1, 5):
            y = y0+length*i/5
            m.quad((xin, y-.12, 52.5), (xin, y+.12, 52.5), (xout, y+.12, 56.8), (xout, y-.12, 56.8), 'c5c6c2')
    posts = round(length/15)
    for i in range(posts+1):
        y = y0+2.2+(length-4.4)*i/posts
        strut(m, (xb+s*.7, y, 45), (xout+s*.05, y, 56.5), .42, STEEL)
        root = 35 if not ya <= y <= yb else ledge+.8
        if gate[0] < y < gate[1]:
            continue
        if ya < y < yb:
            m.beam((face-s*2.2, y, ledge), (u+s*.6, y, 45.8), .8, CONCRETE, 4 if m.detail else 3)
        for v in (-3.1, 3.1):
            strut(m, (face-s*.4, y, root), (xb-s*.7, y+v, 45.7), .46, STEEL)
    # Sports lighting, tucked under the field edge.
    for i in range(10):
        y = y0+length*(i+.5)/10
        m.box(xin-s*.1, y, 50.45, .8, 7.2, .95, '555b5e')
        lamps = 6 if m.detail else 1
        for j in range(lamps):
            v, wide = y+(j-(lamps-1)/2)*1.13, .4 if m.detail else 3.2
            a, b = (v-wide, v+wide) if s > 0 else (v+wide, v-wide)
            q = xin-s*.54
            m.quad((q, b, 50.6), (q, a, 50.6), (q, a, 51.2), (q, b, 51.2), lit('fff6df'))
        if i % 2 == 0:
            m.light(s*17, (i-4)*13, 6, 24, 'cfc3aa')


def board(m, x, y, z, width, height, thick, angle, faces):
    """An unlettered video display. The face looks along local -Y of the box."""
    m.box(x, y, z, width, thick, height, '3c4144', angle)
    a = (x-width/2*cos(angle), y-width/2*sin(angle))
    b = (x+width/2*cos(angle), y+width/2*sin(angle))
    w = m.wall(a, b)
    at = .55
    usable = width-1.1
    for share, tint in faces:
        w.panel(at+usable*share/2, z+.6, usable*share-.08, height-1.2, display(tint), thick/2+.07)
        at += usable*share


def gridiron(m):
    """Regulation markings, plain end zones and yellow gooseneck goals."""
    line = 'f1efe2'
    m.cap([(-35.6, -65.5), (34, -65.5), (34, 63.9), (-35.6, 63.9)], .62, '6d766b')
    m.cap(rectangle(0, 0, 59, 122), .68, turf('4f8743'))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .75, turf('5d9550' if j % 2 else '548c48'))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.29, 48.77, 9.144), .75, turf('46793c'))
        m.cap(rectangle(s*24.9, 0, 1.0, 111.7), .82, line)
        m.cap(rectangle(0, s*55.35, 50.8, 1.0), .82, line)
        m.column(0, s*56.7, .68, .22, 2.2, 'edc23f', 6)
        m.wire((0, s*56.7, 2.8), (0, s*54.86, 3.3), .15, 'edc23f')
        m.wire((-2.82, s*54.86, 3.3), (2.82, s*54.86, 3.3), .15, 'edc23f')
        for e in (-1, 1):
            m.wire((e*2.82, s*54.86, 3.3), (e*2.82, s*54.86, 13.8), .13, 'edc23f')
    for j in range(-10, 11, 1 if m.detail else 4):
        m.cap(rectangle(0, j*4.572, 48.77, .36 if j % 10 == 0 else .2), .82, line)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, j*.9144, .65, .16), .82, line)
        for s in (-1, 1):
            m.box(s*31.5, 0, .62, 1.1, 36, .55, 'd8d4c8')


def build(m):
    gridiron(m)

    # Lower bowl. The west touchline is shallower than the east.
    low_in = [(-35.6, -61), (-35.6, 59), (-35.6, 63.9), (-33, 63.9), (31, 63.9), (34, 63.9),
              (34, 60), (34, -61), (34, -65.5), (30, -65.5), (-31, -65.5), (-35.6, -65.5)]
    low_out = [(-51.6, -71.3, 4.7), (-51.6, 70.7, 4.8), (-60, 83.1, 8.8), (-38, 95.1, 9.3),
               (36.4, 95.1, 9.3), (56, 84.7, 9), (59.6, 80.7, 8.7), (59.6, -63.3, 8.7),
               (55, -75.3, 7.6), (42.4, -84.5, 6.7), (-34, -84.5, 6.7), (-46, -79, 5.8)]
    low_in = [(*p, 1.15) for p in low_in]
    for a, b in edges(low_in):
        m.quad((*a[:2], .1), (*b[:2], .1), b, a, CREAM)
    deck(m, low_in, low_out, 14, lambda j: MAROON if j <= 5 else BENCH, closed=True)
    for x, a in ((-29.5, -.75), (0, 0), (28.5, .75)):
        # Three player and service tunnels cut the south rows.
        def cut(u, v):
            px, py = x+u*cos(a)+v*sin(a), -65.6+u*sin(a)-v*cos(a)
            return px, min(py, -65.6), 1.62+.292*max(0, -65.6-py)
        a0, b0, c0, d0 = cut(2.1, 0), cut(-2.1, 0), cut(-2.1, 8), cut(2.1, 8)
        m.quad(a0, b0, c0, d0, SHADE)
        m.quad((a0[0], -65.4, .62), (b0[0], -65.4, .62), (b0[0], -65.4, 1.62), (a0[0], -65.4, 1.62), SHADE)

    ribbon = display('8d3b43')
    # West loge tier, and the raised ring that wraps both ends of the field.
    west_f = [(-51.6, -71.3, 10.1), (-51.6, 70.7, 10.1), (-59.8, 82.8, 13.9)]
    west_b = [(-70, -73.3, 18.7), (-70, 68.7, 18.7), (-61.5, 81.7, 14.4)]
    fascia(m, west_f, [4.7, 4.8, 8.8], ribbon)
    deck(m, west_f, west_b, 9, lambda j: MAROON, base=4)
    m.tri((-51.6, -71.3, 14.2), (-70, -73.3, 18.7), (-64, -78.5, 20.6), BENCH)
    south_f = [(59.6, -53, 14), (59.6, -63.3, 14), (55, -75.3, 14.2), (42.4, -84.5, 14.4),
               (-34, -84.5, 14.4), (-46, -79, 14.4), (-51.6, -71.3, 14.2)]
    south_b = [(72, -53, 20.6), (70.6, -72, 20.6), (62, -88.3, 20.6), (46, -96, 20.6),
               (-38, -95.9, 20.6), (-50, -89.7, 20.6), (-64, -78.5, 20.6)]
    fascia(m, south_f, [8.7, 8.7, 7.6, 6.7, 6.7, 5.8, 4.7], ribbon)
    deck(m, south_f, south_b, 6, BENCH, base=4)

    ring_f = [(72, -53, 22.8), (70.6, -72, 22.8), (66, -82, 22.8), (62, -88.3, 22.8), (46, -96, 22.8),
              (-38, -95.9, 22.8), (-50, -89.7, 22.8), (-58, -83, 22.8), (-64, -78.5, 22.8),
              (-70, -73.3, 23.1), (-70, 68.7, 23.5), (-60, 83.1, 24.1), (-38, 95.1, 24.1),
              (36.4, 95.1, 24.1), (56, 84.7, 24.1), (59.6, 79, 21.4), (59.6, 63, 20.6)]
    ring_b = [(81.4, -53), (80, -76), (79.4, -88.3), (73, -96), (50, -109), (-40, -109), (-55, -103),
              (-66, -94), (-72, -89.3), (-80.4, -74.3), (-80.4, 67), (-67.4, 87), (-44, 108),
              (42, 108), (67, 91), (78, 74.7), (81.4, 63)]
    ring_b = [(*p, 31.3) for p in ring_b]
    lows = [20.6]*9+[18.7, 18.7, 9, 9.3, 9.3, 9, 8.7, 8.7]
    fascia(m, ring_f[:10], lows[:10], club=True)
    fascia(m, ring_f[9:12], lows[9:12])
    fascia(m, ring_f[11:], lows[11:], ribbon, club=True, tall=True)
    deck(m, ring_f, ring_b, 8, BENCH, base=8)
    # A roofed loge box interrupts the middle of the west deck.
    m.box(-72.8, 1.5, 22, 5, 37, 4.4, CREAM, top=WHITE, bottom=False)
    m.wall((-70.3, -16), (-70.3, 19)).panel(17.5, 23.5, 34, 1.9, glass('3b474d'), .08)

    # The older east side keeps two separate straight upper decks.
    east_f = [(59.6, 63, 14), (59.6, -53, 14)]
    east_b = [(81.4, 63, 24.2), (81.4, -53, 24.2)]
    fascia(m, east_f, 8.7, ribbon)
    deck(m, east_f, east_b, 10, BENCH, base=8)
    fascia(m, [(81.4, 63, 29.2), (81.4, -53, 29.2)], 24.2, club=True)

    # Concourse level joins the four corner buildings to the bowl.
    for poly in ([(-80.4, 67), (-67.4, 87), (-44, 108), (-67.4, 98), (-67.4, 108), (-90, 108), (-90, 67)],
                 [(81.4, 63), (90, 63), (90, 108), (67.2, 108), (67.2, 100.5), (42, 108), (67, 91), (78, 74.7)],
                 [(-80.4, -74.3), (-90, -74.3), (-90, -103), (-72, -89.3)],
                 [(81.4, -53), (80, -76), (79.4, -88.3), (90, -96), (90, -53)]):
        m.cap(poly, 31.3, 'c8c3b7')

    # End stands above the concourse.
    north_m = [(-67.4, 97.7, 31.4), (-44, 108, 31.4), (42, 108, 31.4), (67.2, 100.5, 31.4)]
    north_r = [(-67.4, 126.3, 49.5), (-47.4, 137.3, 49.5), (46.6, 137.3, 49.5), (67.2, 126.3, 49.5)]
    deck(m, north_m, north_r, 18, BENCH, base=31)
    overhang(m, north_m, north_r, 50.9, 27)
    south_m = [(79.4, -88.3, 31.4), (73, -96, 31.4), (50, -109, 31.4), (-40, -109, 31.4),
               (-55, -103, 31.4), (-66, -94, 31.4), (-72, -89.3, 31.4)]
    south_r = [(101, -103.9, 46.4), (80, -124.3, 46.4), (52, -135.7, 46.4), (-44, -135.7, 46.4),
               (-65, -128.3, 46.4), (-83, -115.3, 46.4), (-91.4, -103.9, 46.4)]
    deck(m, south_m, south_r, 17, BENCH, base=31)
    overhang(m, south_m, south_r, 47.6, 25)

    # Touchline stands share a canopy height but have different setbacks.
    grandstand(m, -1, -82.3, 83.1, -90.8, -116, -116.3, 20.6,
               (-80.4, 31.4, -74.3, 74.7), (-106, 48.8), (-21.7, 20.3))
    grandstand(m, 1, -64.9, 74.7, 88.8, 114.5, 108.6, 25,
               (81.4, 29.3, -64.9, 74.7), (104.5, 42.5), (-11.7, 20.7))

    # Entrance blocks on three sides.
    frontispiece(m, (20.4, 139.3), (-20.4, 139.3), 13, 39.5, 33.4)
    frontispiece(m, (-125.6, 20.3), (-125.6, -21.7), 15, 39.7, 35.3, True)
    frontispiece(m, (119.6, -11.7), (119.6, 20.7), 11, 38.9, 33.6, True)

    # Brick stair blocks beside the north stand, then the four arched corners.
    for x0, x1 in ((-76, -60), (60, 76)):
        ring = [(x0, 104), (x1, 104), (x1, 136.7), (x0, 136.7)]
        m.prism(ring, -1, 31.6, BRICK, cap='bcb8ad')
        for a, b in list(edges(ring))[1:]:
            w = m.wall(a, b)
            trim(m, w, w.length/2, 31.3, w.length+.3, .8, 1.5, CREAM, -.1)
            trim(m, w, w.length/2, 28.8, w.length+.4, .6, .7, CREAM, .1)
            trim(m, w, w.length/2, -1, w.length+.3, .5, 7.8, STONE, .05)
    tower(m, -121, -81, 74.7, 115.3, (-111, 83, -89, 106), (2, 3))
    tower(m, 82, 121, 74.7, 115.3, (89, 78, 111, 106), (1, 2))
    tower(m, -121, -83, -115.3, -74.3, (-109.4, -103.9, -91.4, -85.3), (0, 3))
    tower(m, 84, 120.4, -105.7, -64.9, (90, -94.7, 109, -76), (0, 1))

    # Main video board and the two smaller screens over the north corners.
    screen = [(.22, '6a3038'), (.56, '7d5250'), (.22, '6a3038')]
    a = m.wall((25.8, -132.15), (-25.6, -132.15))
    m.box(.1, -135.4, 49, 51.5, 6, 16, '3c4144')
    m.box(-.4, -136.9, 49, 22, 9.2, 19.6, '474d50')
    at = .5
    for share, tint in screen:
        wide = 50.4*share
        a.panel(at+wide/2, 50, wide-.1, 14.1, display(tint), .08)
        at += wide
    for x in (-21, -10, 10, 21):
        m.beam((x, -134.8, 44), (x, -134.8, 49.2), .55, STEEL, 4)
    for x, y, u, v in ((-83.6, 76.8, -72, 93), (78.4, 93.4, 87.8, 77.8)):
        c = atan2(v-y, u-x)
        length = hypot(u-x, v-y)-.6
        board(m, (x+u)/2, (y+v)/2, 36.6, length, 11.3, 1.5, c, [(1, '8a4b4d')])
        for t in (.2, .8):
            m.beam((x+(u-x)*t, y+(v-y)*t, 31), (x+(u-x)*t, y+(v-y)*t, 37), .42, STEEL, 4)

    # Twenty-six slim poles along the north rim, with plain cloth.
    for i in range(26):
        t = i/25
        if t < .13:
            x, y = along((-67, 126.4), (-47.4, 137.1), t/.13)
        elif t > .87:
            x, y = along((46.6, 137.1), (66.8, 126.4), (t-.87)/.13)
        else:
            x, y = along((-47.4, 137.1), (46.6, 137.1), (t-.13)/.74)
        m.wire((x, y, 50.4), (x, y, 59), .09, 'e2e3df')
        m.quad((x, y, 57.4), (x+1.9, y+.35, 57.3), (x+1.9, y+.35, 58.6), (x, y, 58.8),
               'f0ece2' if i % 2 else '7a3139')
