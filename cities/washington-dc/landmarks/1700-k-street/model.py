"""1700 K Street. Stone grid on Farragut Square, twin glass bays on K Street."""
from math import cos, sin, asin, pi
from art import glass, warm, metal, ashlar, clear_glass
from details import flag

PLACE = dict(
    name="1700 K Street",
    at=[-77.0401292, 38.9021579],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 6, 6]],
    view=[3, 1, 17, 17.75, 58, 222],
)

ROOF = 39.7                 # surveyed median roof
FIRST = 4.5                 # top of the shop storey, estimated
H = (ROOF-FIRST)/11         # eleven equal office storeys
SCREEN = 42.1               # open granite frame above the terrace, estimated

granite = ashlar("e4e2da")
edge = "ebe9e2"
steel = metal("c3ccd0")
dark = metal("56636b")
gravel = "c2b79f"
BLUE = [glass("4b7695"), glass("426b89"), glass("55809d")]
ROOM = [warm("55778c"), warm("607e8d")]
SHOP = glass("49606a")


def occupied(i, j, face=0):
    """The same scattered rooms at both levels of detail."""
    return (i*37+j*61+i*j*13+face*29) % 19 < 2


def pane(i, j, face=0):
    return ROOM[(i+j) % 2] if occupied(i, j, face) else BLUE[(i*5+j*3+i*j) % 3]


def bar(w, s, z, width, depth, h, tint, out=0):
    """A facade strip without the two faces hidden against the glass."""
    a, b, c, d = s-width/2, s+width/2, out+depth, z+h
    m = w.model
    m.quad(w.pt(a, z, c), w.pt(b, z, c), w.pt(b, d, c), w.pt(a, d, c), tint)
    m.quad(w.pt(a, d, c), w.pt(b, d, c), w.pt(b, d, out), w.pt(a, d, out), tint)
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z, c), w.pt(a, z, c), tint)
    m.quad(w.pt(a, z, out), w.pt(a, z, c), w.pt(a, d, c), w.pt(a, d, out), tint)
    m.quad(w.pt(b, z, c), w.pt(b, z, out), w.pt(b, d, out), w.pt(b, d, c), tint)


def square_front(m):
    """Seven deeply recessed openings per floor, with an open top storey."""
    w = m.wall((42.5, -17.75), (42.5, 17.5))
    L, D, wide, pier = w.length, .9, 3.5, 1.35
    margin = (L-7*wide-6*pier)/2
    left = [margin+i*(wide+pier) for i in range(7)]

    def front(a, b, z, top, out=0.):
        m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), granite)

    def back(a, b, z, top):
        m.quad(w.pt(b, z, -D), w.pt(a, z, -D), w.pt(a, top, -D), w.pt(b, top, -D), granite)

    stops = [0]+[x for a in left for x in (a, a+wide)]+[L]
    for a, b in zip(stops[::2], stops[1::2]):
        front(a, b, -2, SCREEN)
        back(a, b, ROOF, SCREEN)
    rows = [(.25, 3.75)]+[(FIRST+H*j+.55, FIRST+H*j+2.95) for j in range(10)]
    rows.append((FIRST+H*10+.55, SCREEN-1.0))
    for i, a in enumerate(left):
        b, c = a+wide, a+wide/2
        z = -2
        for j, (low, high) in enumerate(rows):
            front(a, b, z, low)
            z = high
            m.quad(w.pt(a, low), w.pt(b, low), w.pt(b, low, -D), w.pt(a, low, -D), edge)
            m.quad(w.pt(a, high, -D), w.pt(b, high, -D), w.pt(b, high), w.pt(a, high), granite)
            m.quad(w.pt(a, low), w.pt(a, low, -D), w.pt(a, high, -D), w.pt(a, high), granite)
            m.quad(w.pt(b, low, -D), w.pt(b, low), w.pt(b, high), w.pt(b, high, -D), granite)
            top = min(high, ROOF-.35)
            tint = pane(i, j, 1) if j else (warm("826f58") if i in (1, 4, 5) else SHOP)
            w.panel(c, low, wide, top-low, tint, -D+.04)
            if not m.detail:
                continue
            if not j:
                w.panel(c, 2.95, wide, .22, dark, -D+.09)
                continue
            shade = low+1.68 if j < 11 else ROOF-.45
            bar(w, c, shade, wide, .14, .13, steel, -.3)
            bar(w, c, shade-.16, wide, .1, .09, dark, -.62)
            bar(w, c, shade-.1, .2, .1, high-shade+.32, steel, -.12 if j == 11 else .01)
            if j == 11:
                bar(w, c, ROOF+.72, wide, .06, .07, dark, -.7)
        front(a, b, z, SCREEN)
        back(a, b, z, SCREEN)
    m.quad(w.pt(0, SCREEN), w.pt(L, SCREEN), w.pt(L, SCREEN, -D), w.pt(0, SCREEN, -D), edge)
    m.quad(w.pt(L, -2), w.pt(L, -2, -D), w.pt(L, SCREEN, -D), w.pt(L, SCREEN), granite)
    m.quad(w.pt(0, -2, -D), w.pt(0, -2), w.pt(0, SCREEN), w.pt(0, SCREEN, -D), granite)


def glass_bay(m, east, west, lobby, face):
    """Ten hung office storeys. The three bays beside the lobby start higher."""
    w = m.wall((east, 18.9), (west, 18.9))
    n, D = 12, 1.4
    step = w.length/n
    top = FIRST+10*H
    raised = range(n-3, n) if lobby else range(3)
    solid = range(0, n-3) if lobby else range(3, n)
    a, b = solid[0]*step, (solid[-1]+1)*step
    for lo, hi, j0 in ((0, w.length, 1), (a, b, 0)):
        z = FIRST+j0*H
        high = top if j0 else FIRST+H
        for s, t in ((lo, 1), (hi, -1)):
            p = [w.pt(s, z, -D), w.pt(s, z), w.pt(s, high), w.pt(s, high, -D)]
            m.quad(*(p if t == 1 else [p[1], p[0], p[3], p[2]]), BLUE[1])
        m.quad(w.pt(lo, z, -D), w.pt(hi, z, -D), w.pt(hi, z), w.pt(lo, z), steel)
    m.quad(w.pt(0, top), w.pt(w.length, top), w.pt(w.length, top, -D), w.pt(0, top, -D), "bfc3c0")
    for j in range(10):
        z = FIRST+j*H
        lo, hi = (a, b) if j == 0 else (0, w.length)
        if not m.detail:
            w.panel((lo+hi)/2, z, hi-lo, H, BLUE[j % 3], 0)
        for i in range(n):
            if j == 0 and i in raised:
                continue
            if m.detail:
                w.panel((i+.5)*step, z, step, H, pane(i, j, face), 0)
                w.panel((i+.5)*step, z+2.42, step, .07, steel, .035)
            elif occupied(i, j, face):
                w.panel((i+.5)*step, z+.5, step-.2, H-.5, pane(i, j, face), .04)
        if m.detail:
            bar(w, (lo+hi)/2, z, hi-lo, .08, .5, steel)
        else:
            w.panel((lo+hi)/2, z, hi-lo, .5, steel, .08)
    bar(w, w.length/2, top-.2, w.length, .1, .32, steel)
    for i in range(n+1):
        s = min(max(i*step, .12), w.length-.12)
        inside = a-.1 <= i*step <= b+.1
        z = FIRST if inside else FIRST+H
        if m.detail:
            for d in (-.09, .09):
                bar(w, s+d, z, .08, .16, top+.75-z, steel, .08)
        else:
            w.panel(s, z, .2, top-z, steel, .12)
    if m.detail:
        bar(w, w.length/2, top+.85, w.length, .05, .06, steel, -.1)
    # Louvres and a round outrigger shelter the recessed top storey.
    count = 24 if m.detail else 12
    for i in range(count):
        x = east+(west-east)*(i+.5)/count
        m.box(x, 18.43, ROOF+.25, .62, 1.86, .1, steel, bottom=m.detail)
    m.beam((east+.1, 19.42, ROOF+.33), (west-.1, 19.42, ROOF+.33), .19, steel, 8 if m.detail else 4)


def street_wall(m):
    """Recessed ground floor, two-storey lobby, centre slot and top storey."""
    w = m.wall((41.5, 17.5), (-38.3, 17.5))
    L = w.length

    def at(x): return 41.5-x
    w.panel(L/2, -2, L, ROOF+2, BLUE[1], 0)
    w.panel(at(-37.25), -2, 2.1, ROOF+2, granite, .05)
    for j in range(1, 11):
        w.panel(at(2.3), FIRST+j*H, 4.2, .5, steel, .06)
        if j < 10 and occupied(j, 4, 6):
            w.panel(at(1.35), FIRST+j*H+.5, 1.9, H-.5, ROOM[0], .05)
    bar(w, at(3.1), -.5, .85, .3, FIRST+10*H+.5, granite)
    top = FIRST+10*H
    for i in range(26):
        s = 1.6+(L-3.8)*(i+.5)/26
        if occupied(i, 10, 3):
            w.panel(s, top+.35, 2.7, H-.75, ROOM[i % 2], .05)
        if m.detail:
            w.panel(s+1.46, top, .13, H, steel, .08)
    w.panel(L/2, ROOF-.35, L, .35, steel, .1)
    # Shops alternate along the arcade; the bright central range is the lobby.
    shops = [(41.3-6.95*k, 41.3-6.95*(k+1)) for k in range(4)]
    shops += [(-8.9-6.82*k, -8.9-6.82*(k+1)) for k in range(4)]
    for k, (a, b) in enumerate(shops):
        c, width = at((a+b)/2), a-b
        bar(w, at(a)+.5, -2, 1, .32, FIRST+2, granite)
        w.panel(c+.5, .35, width-1, 3.1, warm("826f58") if k in (1, 4, 6) else SHOP, .07)
        w.panel(c+.5, 3.45, width-1, FIRST-3.45, steel, .12)
        w.panel(c+.5, -2, width-1, 2.35, granite, .12)
        if m.detail:
            for d in (-1, 1):
                w.panel(c+.5+d*(width-1)/6, .35, .12, 3.1, steel, .11)
    lobby = [(13.5, 8.7), (8.1, 3.9), (3.3, 1.2), (.6, -3.6), (-4.2, -8.9)]
    for k, (a, b) in enumerate(lobby):
        c, width = at((a+b)/2), a-b
        for z, h, tint in ((.05, 3.55, warm("94694a")), (4.3, 3.1, warm("8b8068") if k % 2 else BLUE[1])):
            w.panel(c, z, width, h, tint, .08)
        w.panel(c, 3.6, width, .7, steel, .14)
        if m.detail:
            for d in (-.95, .95):
                w.panel(c+d, .05, .12, 2.6, dark, .13)
            w.panel(c, 2.55, 2.02, .16, dark, .13)
        if k:
            bar(w, at(a)-.3, -2, .6, .32, FIRST+H+2, granite)
    m.light(2.6, 20.6, 3.2, 9, "ffc98a")


def marquee(m):
    """Glass fan rising from an oval steel collar to the surveyed curved rim."""
    cx, cy, r = 2.6, 15.1, 9.08
    n = 16 if m.detail else 8
    start = asin(2.75/r)
    rim, collar = [], []
    for i in range(n+1):
        t = start+(pi-2*start)*i/n
        rim.append((cx+r*cos(t), cy+r*sin(t), 7.35))
        u = pi*i/n
        collar.append((cx+2.15*cos(u), 17.85+1.25*sin(u), 6.05))
    for i in range(n):
        a, b, c, d = collar[i], rim[i], rim[i+1], collar[i+1]
        m.quad(a, b, c, d, clear_glass("a9d0d2"))
        m.quad(d, c, b, a, clear_glass("a9d0d2"))
    m.rail(rim, .1, steel, 5 if m.detail else 3)
    m.rail(collar, .17, steel, 5 if m.detail else 3)
    if m.detail:
        for i, (a, b) in enumerate(zip(collar, rim)):
            m.beam(a, b, .065, steel, 4)
            if i % 2 == 0:
                m.light(b[0], b[1], b[2]+.12, .7, "ffdf9e", True)
        for i in (3, 6, 10, 13):
            x, y, z = rim[i]
            m.wire((x, y, z), (cx+(x-cx)*.42, 19.05, 11.2), .025, steel)


def plain_wall(m, a, b, face, low=0):
    """Quiet rear elevations. Their bay rhythm is an estimate."""
    w = m.wall(a, b)
    w.panel(w.length/2, -2, w.length, ROOF+2.8, granite, 0)
    if w.length < 3:
        return
    n = max(1, round(w.length/4.6))
    step = w.length/n
    for j in range(low, 11):
        z = FIRST+j*H+.85
        if not m.detail:
            w.panel(w.length/2, z, w.length-1.2, 1.75, BLUE[1], .04)
        for i in range(n):
            if m.detail or occupied(i, j, face):
                w.panel((i+.5)*step, z, step-1.7, 1.75, pane(i, j, face), .07)


def roof(m, plan):
    m.cap(plan, ROOF, gravel)
    # Low parapet beyond the stone screen.
    for a, b in list(zip(plan, plan[1:]+plan[:1])):
        if a[0] > 41 and b[0] > 41:
            continue
        w = m.wall(a, b)
        t = .32
        m.quad(w.pt(0, ROOF+.8, 0), w.pt(w.length, ROOF+.8, 0),
               w.pt(w.length, ROOF+.8, -t), w.pt(0, ROOF+.8, -t), edge)
        m.quad(w.pt(w.length, ROOF, -t), w.pt(0, ROOF, -t),
               w.pt(0, ROOF+.8, -t), w.pt(w.length, ROOF+.8, -t), granite)
    n = m.wall((41.5, 17.5), (-38.3, 17.5))
    n.panel(n.length/2, ROOF, n.length, .8, steel, .02)
    # Continuous penthouse with an open cooling well at the west end.
    wall, z, top = "d5d3cb", ROOF, 44.4
    m.box(1.5, 1.2, z, 41, 17.4, top-z, wall, top=gravel, bottom=False)
    for x, y, a, b in ((-25.5, 9.75, 13, .3), (-25.5, -7.35, 13, .3), (-31.85, 1.2, .3, 16.8)):
        m.box(x, y, z, a, b, top-z, wall, top=edge, bottom=False)
    m.cap([(-31.7, -7.2), (-19, -7.2), (-19, 9.6), (-31.7, 9.6)], 40.6, "566067")
    for y in (-4.3, 1.2, 6.7):
        m.box(-25, y, 40.6, 6, 4.3, 3.1, "aab2b5", bottom=False)
        m.column(-25, y, 43.7, 1.72, .3, steel, 16 if m.detail else 8, cap="3f4a50")
        if m.detail:
            for k in range(3):
                m.box(-25, y, 44.02, 3.1, .3, .05, "a4aeb1", k*pi/3, bottom=False)
            m.box(-20.6, y, 40.6, 1.3, 3, 2, "87939a", bottom=False)
    # Narrow plant slot, then the pale rooftop room facing the square.
    m.box(24, 1.2, z, 4, 16.8, 1.4, "68747a", bottom=False)
    for y in (9.75, -7.35):
        m.box(24, y, z, 4, .3, top-z, wall, top=edge, bottom=False)
    room = [(26, -7.5), (34.8, -7.5), (34.8, 9.9), (26, 9.9)]
    m.prism(room, z, 43.1, BLUE[1], cap=False)
    m.box(30.55, 1.2, 43.1, 9.1, 17.9, .42, edge, top="dfe2e1")
    for k in (0, 2):
        m.wall(room[1], room[2]).panel(3+k*4.1, z+.3, 2.6, 2.7, ROOM[0], .05)
    # Terrace wraps the east and southeast sides.
    for x, y, a, b in ((38.2, .1, 6.2, 33.8), (28.8, -12, 12.6, 7), (28.8, 13.3, 12.6, 6)):
        m.quad(*[(x+i*a/2, y+j*b/2, z+.08) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], "e3e2dc")
    for x, y, a, b in ((29, 15.8, 12, .8), (40.5, 9.8, .8, 5), (40.5, -7.7, .8, 5), (31, -16.5, 9, .8)):
        m.box(x, y, z+.08, a, b, .5, "716b61", bottom=False)
        if m.detail:
            m.box(x, y, z+.58, a-.2, b-.2, .5, "5d7d4b", bottom=False)
    if m.detail:
        # Timber-toned pergola and simple furniture.
        for x in (13.4, 17.6, 21.8):
            for y in (-14.7, -8.6):
                m.box(x, y, z, .16, .16, 2.65, dark, top=False, bottom=False)
        for y in (-14.7, -8.6):
            m.box(17.6, y, z+2.65, 8.8, .16, .2, dark)
        for i in range(13):
            m.box(13.4+i*.7, -11.65, z+2.87, .14, 6.5, .16, "856c58")
        for x, y in ((26, -11), (29, -11), (32, -11), (26, -14), (29, -14), (32, -14), (38, -3), (38, 3), (38, 13)):
            m.column(x, y, z+.08, .6, .72, "6d7678", 8)
        for x, y, s in ((-12, 4.5, 2), (-3, -1, 1.6), (13.5, 4.4, 1.7), (12.5, -2.5, .9)):
            m.box(x, y, top, s, s, .7, "8a9496", bottom=False)
    flag(m, 40.7, -.1, ROOF, 8.2)


def build(m):
    plan = [(-38.3, -24.2), (-36.9, -25.7), (-11.9, -25.7), (.4, -15.3), (.4, -10.7),
            (12.2, -10.7), (12.2, -15.6), (23.1, -15.6), (23.1, -17.5), (28.8, -17.5),
            (28.8, -18), (41.6, -17.75), (41.6, 17.5), (-38.3, 17.5)]
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        if i not in (11, 12):
            # The southeast side meets a lower neighbour; show windows above it.
            plain_wall(m, a, b, i, 9 if i in (8, 10) else 0)
    square_front(m)
    glass_bay(m, 41.3, 4.4, True, 2)
    glass_bay(m, .2, -36.2, False, 5)
    street_wall(m)
    marquee(m)
    roof(m, plan)
