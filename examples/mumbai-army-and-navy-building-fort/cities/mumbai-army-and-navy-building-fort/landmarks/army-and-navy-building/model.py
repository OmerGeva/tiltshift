"""Army and Navy Building, Mahatma Gandhi Road, Fort, Mumbai.

Local -Y faces the street (east), +X runs north toward the old Watson's Hotel.
"""
from math import cos, sin, pi, hypot
from art import ashlar, clay, glass, metal, warm, window

# Main wall line at street level. The central pavilion projects 4.3 m.
RING = [(-17.9, -26.9), (-11.8, -26.9), (-8.3, -30.4), (-8.3, -31.2),
        (8.3, -31.2), (8.3, -30.4), (11.8, -26.9), (17.6, -26.9),
        (17.6, -15.2), (15.8, -15.2), (15.8, 12), (7, 12), (7, 26.9), (-17.9, 26.9)]

PLACE = dict(name="Army and Navy Building", at=[72.830988, 18.9279955], angle=89.45,
             group="attraction", view=[0, -12, 10, 19.25, 58, -66], detail=95,
             replace=[RING],
             lot=dict(ground=[-18.9, -32.3, 18.1, 27.9], surface="plaza"))

STONE = ashlar("a78459")
TRIM = "efece4"
SHADE = "d6d1c6"
SLATE = "3e4646"
GRANITE = "9b6f61"
PLINTH = "6c6964"
TILE = clay("a85d43")
RIDGE = "8f4c38"
DECK = "aaa59b"
PANE = glass("3a4a54")
ROOM = window("66645c")
SHOP = warm("e2b67c")
FRONT = range(7)            # ring edges that face the street
F1, F2, F3 = 6.6, 12.2, 17.2  # first, second and attic floor levels
EAVE, HIGH, APEX = 20.3, 22.5, 26.9


def occupied(floor, edge, i):
    """The same scattered rooms are lit at both detail levels."""
    return (floor*11 + edge*7 + i*5) % 9 in (0, 4)


def offset(ring, amount):
    """Move each edge outward by its own distance, then rejoin the corners."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append((u, v, a[0]+v*amount(i), a[1]-u*amount(i)))
    out = []
    for (u, v, x, y), (s, t, p, q) in zip(lines[-1:]+lines[:-1], lines):
        k = ((p-x)*t - (q-y)*s) / (u*t - v*s)
        out.append((x+k*u, y+k*v))
    return out


def course(m, z, h, out, paint=TRIM):
    """One continuous moulding. The party side toward Watson's stays shallow."""
    ring = offset(RING, lambda i: out if i in FRONT or i == 13 else min(out, .14))
    m.prism(ring, z, z+h, paint, bottom=True)


def balustrade(m, w, s0, s1, z, out=.3, posts=()):
    c, n = (s0+s1)/2, s1-s0
    if m.detail:
        w.box(c, z, n, .3, .14, TRIM, out)
        w.box(c, z+.78, n, .34, .16, TRIM, out)
        k = max(2, round(n/.42))
        for i in range(k):
            x, y = w.xy(s0+n*(i+.5)/k, out)
            m.column(x, y, z+.14, .1, .64, TRIM, 4, cap=False)
    else:
        w.panel(c, z, n, .94, SHADE, out+.15)
        w.panel(c, z+.74, n, .2, TRIM, out+.18)
    for s in posts:
        w.box(s, z, .5, .44, 1.02, TRIM, out)


def hood(m, w, s, z, width, out):
    """Low triangular window hood."""
    if not m.detail:
        w.panel(s, z, width, .34, TRIM, out)
        return
    w.box(s, z, width, .5, .16, TRIM, out)
    a, b, c = (w.pt(s-width/2, z+.16, out+.2), w.pt(s+width/2, z+.16, out+.2),
               w.pt(s, z+.62, out+.2))
    d, e, f = (w.pt(s-width/2, z+.16, 0), w.pt(s+width/2, z+.16, 0), w.pt(s, z+.62, 0))
    m.tri(a, b, c, SHADE)
    m.quad(b, e, f, c, TRIM)
    m.quad(d, a, c, f, TRIM)


def opening(m, w, s, z, width, h, lit=False, arch=False, frame=.32, top=None, bars=True):
    pane = ROOM if lit else PANE
    if m.detail:
        w.box(s, z-.1, width+2*frame, .24, h+frame+.1, TRIM, .06)
    else:
        w.panel(s, z-.1, width+2*frame, h+frame+.1, TRIM, .12)
    if arch:
        w.arch(s, z, width, h, pane, .22, 8 if m.detail else 4)
    else:
        w.panel(s, z, width, h, pane, .22)
    if m.detail and bars:
        w.panel(s, z, .09, h-.02, TRIM, .27)
        w.panel(s, z+h*.6, width, .1, TRIM, .28)
    if top:
        hood(m, w, s, z+h+frame+.02, width+2*frame+.35, .22)


def pair(m, w, s, z, top, out=.3, gap=.36):
    """Paired attached columns on a shared pedestal, with a common capital."""
    w.box(s, z, 1.36, .74, .95, TRIM, out)
    for d in (-gap, gap):
        x, y = w.xy(s+d, out)
        m.column(x, y, z+.95, .25, top-z-1.4, TRIM, 9 if m.detail else 5, upper=.21, cap=False)
    w.box(s, top-.45, 1.3, .7, .45, SHADE if m.detail else TRIM, out)


def arcade(m, w, n, margin, width, spring, pier=TRIM, start=0.):
    """Round street arches cut through the outer wall, with their soffits."""
    top, r, deep = 5.95, width/2, .8
    span = w.length-2*margin-start
    if start:
        w.box(start/2, 0, start, .8, top, TRIM, -.4)
    if margin > .3:
        for s in (start+margin/2, w.length-margin/2):
            w.box(s, 0, margin, deep, top, TRIM, -deep/2)
            w.box(s, 0, margin+.12, deep+.12, .8, PLINTH, -deep/2)
            if m.detail:
                for k in range(5):
                    w.panel(s, 1.35+.55*k, margin, .07, SHADE, .02)
                w.panel(s, 4.35, margin*.62, 1.15, SHADE, .03)
    steps = 10 if m.detail else 5
    bay = span/n
    for i in range(n):
        c = start+margin+bay*(i+.5)
        for s0, s1 in ((c-bay/2, c-r), (c+r, c+bay/2)):
            if s1-s0 > .02:
                w.panel((s0+s1)/2, spring, s1-s0, top-spring, TRIM, 0)
        p = [(c-r*cos(pi*j/steps), spring+r*sin(pi*j/steps)) for j in range(steps+1)]
        for (a, za), (b, zb) in zip(p, p[1:]):
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, top), w.pt(a, top), TRIM)
            m.quad(w.pt(a, za, -deep), w.pt(b, zb, -deep), w.pt(b, zb), w.pt(a, za), SHADE)
        if m.detail:
            w.box(c, spring+r-.08, .34, .3, .6, SHADE, .08)
    thick = bay-width
    for i in range(n+1):
        if margin > .3 and i in (0, n):
            s, t = start+margin+bay*i+(thick/4 if i == 0 else -thick/4), thick/2
        else:
            s, t = start+margin+bay*i, thick
        if m.detail:
            w.box(s, 0, t, deep, .75, PLINTH, -deep/2)
        w.box(s, .75 if m.detail else 0, t*.86, deep*.86, spring-(1.15 if m.detail else .4), pier, -deep/2)
        w.box(s, spring-.4, t+.06, deep+.06, .4, TRIM, -deep/2)


def urn(m, x, y, z):
    m.box(x, y, z, .95, .95, 1.5, TRIM)
    m.box(x, y, z+1.5, 1.2, 1.2, .2, TRIM)
    m.lathe(x, y, [(.2, z+1.7), (.2, z+1.95), (.5, z+2.3), (.46, z+2.55), (.18, z+2.7), (0, z+2.95)],
            SHADE, 8 if m.detail else 5)


def hip(m, x0, y0, x1, y1, z, top, gable=False):
    """Tiled roof with its ridge along Y. The street end may meet a gable."""
    x, r = (x0+x1)/2, (x1-x0)/2
    a, b = (x, y0 if gable else y0+r, top), (x, y1-r, top)
    p, q, s, t = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    m.quad(q, s, b, a, TILE)
    m.quad(t, p, a, b, TILE)
    m.tri(s, t, b, TILE)
    if not gable:
        m.tri(p, q, a, TILE)
    if m.detail:
        m.beam(a, b, .13, RIDGE, 4)
        for c, e in ((s, b), (t, b)) + (() if gable else ((p, a), (q, a))):
            m.beam(c, e, .1, RIDGE, 4)


def street_floors(m, walls):
    # Two-bay wings and the canted links between wing and pavilion.
    for e in (0, 6):
        w = walls[e]
        centres = [2.25, 4.75] if e == 0 else [1.13, 3.61]
        for i, s in enumerate(centres):
            opening(m, w, s, F1+1.15, 1.65, 3.0, occupied(1, e, i))
            opening(m, w, s, F2+1.15, 1.55, 2.6, occupied(2, e, i), top=True)
            w.panel(s, F3+.35, 2.35, 2.1, TRIM, .09)
            for d in (-.52, .52):
                w.panel(s+d, F3+.95, .7, 1.3, ROOM if occupied(3, e, i) else PANE, .16)
        end = .5 if e == 0 else w.length-.5
        for z, top in ((F1+.3, F2-.35), (F2+.3, F3-.35), (F3+.3, EAVE-.1)):
            w.box(end, z, 1., .5, top-z, TRIM, .1)
        for z in (F1+.3, F2+.3):
            balustrade(m, w, 1. if e == 0 else .2, w.length-(.2 if e == 0 else 1.), z,
                       posts=[sum(centres)/2])
    for e in (1, 5):
        w = walls[e]
        c = w.length/2
        opening(m, w, c, F1+1.15, 1.8, 3.0, occupied(1, e, 0), frame=.4)
        opening(m, w, c, F2+1.15, 1.7, 2.6, occupied(2, e, 0), frame=.4, top=True)
        for z in (F1+.3, F2+.3, F3+.3):
            balustrade(m, w, .25, w.length-.25, z, posts=[.45, w.length-.45])
        for z, top in ((F1+.3, F2-.35), (F2+.3, F3-.35)):
            for s in (.42, w.length-.42):
                w.box(s, z, .5, .3, top-z, TRIM, .1)


def pavilion(m, w, high):
    """Central four-bay front with a Venetian window, aedicule and pediment."""
    mid = w.length/2
    for z, top in ((F1+.3, F2-.35), (F2+.3, F3-.35), (F3+.3, HIGH-.1)):
        for s in (.85, w.length-.85):
            pair(m, w, s, z, top)
    # First floor. Four broad shop windows below swags and one bracket.
    for i, d in enumerate((-5.15, -1.75, 1.75, 5.15)):
        opening(m, w, mid+d, F1+1.1, 2.05, 3.1, occupied(1, 3, i), frame=.36)
        w.panel(mid+d, F2-.86, 2.1, .4, SHADE, .24)
    balustrade(m, w, 1.6, w.length-1.6, F1+.3, posts=[mid-3.45, mid, mid+3.45])
    w.box(mid, F2-1.5, .8, .9, 1.5, TRIM, .3)
    # Second floor.
    for i, d in enumerate((-5.15, 5.15)):
        opening(m, w, mid+d, F2+1.15, 1.75, 2.6, occupied(2, 3, i), top=True)
    w.panel(mid, F2+.3, 6.3, 4.4, TRIM, .1)
    for i, d in enumerate((-2.2, 2.2)):
        opening(m, w, mid+d, F2+1.15, 1.25, 2.55, occupied(2, 3, 2+i), frame=.2)
    opening(m, w, mid, F2+1.15, 1.6, 3.25, occupied(2, 3, 4), arch=True, frame=.3)
    balustrade(m, w, 1.6, mid-1.45, F2+.3, posts=[mid-3.4])
    balustrade(m, w, mid+1.45, w.length-1.6, F2+.3, posts=[mid+3.4])
    w.box(mid, F2-.02, 3.2, 1.1, .32, TRIM, .55)
    balustrade(m, w, mid-1.5, mid+1.5, F2+.3, .85, [mid-1.45, mid+1.45])
    # Third floor. The five arched openings are deeper and mostly dark.
    w = high
    w.panel(mid, F3+.3, 6.4, 4.7, TRIM, .1)
    for i, d in enumerate((-5.15, -2.35, 0, 2.35, 5.15)):
        opening(m, w, mid+d, F3+1.15, 1.45 if i != 2 else 1.7, 2.45,
                occupied(3, 3, i), arch=True, frame=.27, bars=i != 2)
    balustrade(m, w, 1.6, mid-1.6, F3+.3, posts=[mid-3.4])
    balustrade(m, w, mid+1.6, w.length-1.6, F3+.3, posts=[mid+3.4])
    w.box(mid, F3-.1, 3.5, 1.2, .4, TRIM, .6)
    balustrade(m, w, mid-1.6, mid+1.6, F3+.3, .95, [mid-1.5, mid+1.5])
    for d in (-1.4, 1.4):
        x, y = w.xy(mid+d, .85)
        m.column(x, y, F3+1.3, .2, 2.75, TRIM, 9 if m.detail else 5, cap=False)
    w.box(mid, F3+4.05, 3.7, 1.2, .55, TRIM, .6)
    # Segmental hood breaks into the main tympanum.
    n = 8 if m.detail else 4
    rim = [(mid-1.95*cos(pi*j/n), HIGH-.1+.95*sin(pi*j/n)) for j in range(n+1)]
    w.box(mid, F3+4.6, 3.9, 1.35, HIGH-.1-F3-4.6, TRIM, .65)
    for (a, za), (b, zb) in zip(rim, rim[1:]):
        m.tri(w.pt(mid, HIGH-.1, 1.3), w.pt(b, zb, 1.3), w.pt(a, za, 1.3), SHADE)
        m.quad(w.pt(a, za, 1.3), w.pt(b, zb, 1.3), w.pt(b, zb, -.2), w.pt(a, za, -.2), TRIM)


def pediment(m):
    y, half, base = -31.2, 7.7, HIGH+.5
    m.box(0, -30.7, HIGH, 17.6, 2.1, .5, TRIM)
    m.tri((-half, y, base), (half, y, base), (0, y, APEX-.5), TRIM)
    if m.detail:
        # Ochre line around the plain recessed field.
        path = [(-5.6, y-.06, base+.45), (5.6, y-.06, base+.45), (0, y-.06, APEX-1.35)]
        for a, b in zip(path, path[1:]+path[:1]):
            m.beam(a, b, .07, "c99c55", 4)
    for s in (-1, 1):
        a, b = (s*(half+.3), base-.05), (0, APEX-.6)
        front, back = y-.55, y+1
        c, d = (a[0], a[1]+.6), (b[0], APEX)
        faces = [((a, front), (b, front), (d, front), (c, front)),
                 ((c, front), (d, front), (d, back), (c, back)),
                 ((b, front), (a, front), (a, back), (b, back)),
                 ((b, back), (a, back), (c, back), (d, back))]
        for face in faces:
            p = [(q[0], fy, q[1]) for q, fy in face]
            m.quad(*(p if s < 0 else p[::-1]), TRIM)
        if m.detail:
            for i in range(17):
                t = (i+.7)/17.6
                x, z = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.box(x, y-.24, z-.2, .2, .42, .24, SHADE)
        m.box(s*7.95, -30.75, base, 1.5, 1.7, 1.15, TRIM)
        m.box(s*7.95, -30.75, base+1.15, 1.75, 1.95, .2, SHADE)


def side_floors(m, walls):
    """Return elevations. Bay count behind the front rooms is an estimate."""
    for e, n in ((13, 13), (7, 3), (9, 7), (10, 2), (11, 4), (12, 6)):
        w = walls[e]
        rich = e in (13, 7)
        for i in range(n):
            s = w.length*(i+.5)/n
            for f, z, h in ((1, F1+1.15, 2.8), (2, F2+1.15, 2.5), (3, F3+.95, 1.3)):
                pane = ROOM if occupied(f, e, i) else PANE
                if rich and m.detail:
                    w.box(s, z-.15, 2.05, .2, h+.45, TRIM, .04)
                    if f == 2:
                        w.box(s, z+h+.3, 2.4, .42, .2, TRIM, .12)
                else:
                    w.panel(s, z-.15, 2.05, h+.45, TRIM, .1)
                w.panel(s, z, 1.5, h, pane, .18)
                if m.detail:
                    w.panel(s, z, .09, h, TRIM, .22)
                    if f < 3:
                        w.panel(s, z+h*.6, 1.5, .09, TRIM, .23)
            if e in (13, 9, 12) and i % 2 == 0 and not (e == 13 and i == n-1):
                if m.detail:
                    w.panel(s, .9, 1.9, 3.5, SHADE, .06)
                w.panel(s, 1.1, 1.5, 3.1, PANE, .12)
        if rich:
            for s in (.5, w.length-.5):
                w.box(s, F1+.3, 1., .3, EAVE-F1-.4, TRIM, .04)


def build(m):
    # Recessed shopfront behind the open arcade.
    core = [(-17.9, -23), (17.6, -23)] + RING[8:]
    m.prism(core, 0, 5.95, TRIM, cap=False)
    m.prism([RING[-1], *RING[:-1]], 5.95, F3, STONE, cap=DECK, bottom=True)
    walls = m.walls(RING)

    shop = m.wall((-17.9, -23), (17.6, -23))
    for i, (x, width) in enumerate(((-16.1, 2), (-13.2, 2), (-10, 2), (-5.2, 2.5), (-1.75, 2.5),
                                    (1.75, 2.5), (5.2, 2.5), (10, 2), (13.1, 2), (15.9, 2))):
        s = x+17.9
        if m.detail:
            shop.panel(s, .1, width+.4, 4.7, GRANITE, .05)
        shop.arch(s, .2, width, 4.3, SHOP if i in (0, 3, 5, 8) else PANE, .12, 6 if m.detail else 3)
        if m.detail:
            shop.panel(s, .2, .1, 4.1, SLATE, .17)
            shop.panel(s, 2.9, width, .12, SLATE, .18)

    arcade(m, walls[0], 2, 0, 2.3, 3.75, PLINTH, start=1.)
    arcade(m, walls[1], 1, .7, 2.3, 3.75, GRANITE)
    arcade(m, walls[3], 4, 1.5, 2.75, 3.6, GRANITE)
    arcade(m, walls[5], 1, .7, 2.3, 3.75, GRANITE)
    arcade(m, walls[6], 2, .45, 1.95, 3.9, PLINTH)
    arcade(m, m.wall((-17.9, -23), (-17.9, -26.9)), 1, .7, 2.0, 3.9)
    arcade(m, m.wall((17.6, -26.9), (17.6, -23)), 1, .7, 2.0, 3.9)
    m.box(-8.05, -30.8, 0, .5, .8, 5.95, TRIM)
    m.box(8.05, -30.8, 0, .5, .8, 5.95, TRIM)

    # Attic range runs behind the terraces on the canted links.
    attic = [(-17.9, -26.9), (17.6, -26.9)] + RING[8:]
    m.prism(attic, F3, EAVE, STONE, cap=DECK)
    m.prism([(-8.3, -31.2), (8.3, -31.2), (8.3, -22), (-8.3, -22)], F3, HIGH, STONE, cap=False)
    high = m.wall((-8.3, -31.2), (8.3, -31.2))

    course(m, 5.95, .35, .03)
    for z in (F1, F2, F3):
        course(m, z-.32, .3, .3)
        course(m, z, .3, .62)
    # Blank dark panel over the central arches.
    walls[3].panel(8.3, 5.98, 13.4, .5, SLATE, .34)

    # Low parapet follows the attic but leaves the central pavilion clear.
    for a, b, out in (((-17.9, -26.9), (-8.3, -26.9), .1), ((8.3, -26.9), (17.6, -26.9), .1),
                      ((-17.9, 26.9), (-17.9, -26.9), .1), ((17.6, -26.9), (17.6, -15.2), 0),
                      ((15.8, -15.2), (15.8, 12), 0), ((15.8, 12), (7, 12), 0),
                      ((7, 12), (7, 26.9), 0), ((7, 26.9), (-17.9, 26.9), 0)):
        w = m.wall(a, b)
        w.box(w.length/2, EAVE-.12, w.length+.2, .6, .3, TRIM, out)
        w.box(w.length/2, EAVE+.18, w.length, .35, .55, STONE, -.1, TRIM)
    for x, y in ((-17.4, -26.5), (-11.9, -26.5), (11.9, -26.5), (17.1, -26.5), (-17.4, -8)):
        urn(m, x, y, EAVE-.5)

    street_floors(m, walls)
    # One narrow attic window on each terrace.
    for s in (-10.05, 10.05):
        w = m.wall((-17.9, -26.9), (17.6, -26.9))
        opening(m, w, s+17.9, F3+.95, 1.1, 1.3, frame=.2, bars=False)
    pavilion(m, walls[3], high)
    side_floors(m, walls)
    for x, turn in ((-8.3, 0), (8.3, 1)):
        a, b = (x, -26.9), (x, -31.2)
        w = m.wall(b, a) if turn else m.wall(a, b)
        w.box(w.length-.55 if not turn else .55, F3+.3, 1.1, .4, HIGH-F3-.4, TRIM, .05)
        w.box(w.length/2, HIGH, w.length, .5, .5, TRIM, .1)
    pediment(m)

    # Clay roofs. The central gable continues behind the pediment.
    m.prism([(-8.1, -29.6), (8.1, -29.6), (8.1, 3), (-8.1, 3)], EAVE, HIGH+.1, STONE, cap=False)
    hip(m, -8.4, -30.2, 8.4, 3.3, HIGH+.1, APEX-.45, gable=True)
    hip(m, -17.3, -26.2, -7.2, 26.3, EAVE+.35, 23.5)
    hip(m, 6.2, -26.2, 15.3, 11.4, EAVE+.35, 23.3)
    hip(m, -7.4, 0, 6.4, 26.3, EAVE+.35, 23.8)
