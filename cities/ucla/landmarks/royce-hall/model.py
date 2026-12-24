"""Royce Hall · UCLA, Los Angeles.

Local frame: x = survey east - 261.4, y = survey north - 200, z = NAVD88 - 136 m.
The map's smoothed terrain is 135.02 m at the anchor, so build() lifts the
finished model by LIFT to keep surveyed elevations.
Masses and roof planes are measured from lidar. Openings are estimated.
"""
from math import cos, sin, pi, tau
from art import ashlar, brick, clay, glass, metal, rectangle, warm

PLACE = {'name': 'Royce Hall',
 'at': [-118.44216817157216, 34.07280304169236],
 'angle': 0,
 'group': 'attraction',
 'order': 10,
 'view': [0, -8, 9, 18.85, 57, -24],
 'detail': 90,
 'replace': [],
 'anchor': [0, -32, 36]}

LIFT = .97

BRICK = brick("cb937c")
STONE = ashlar("dcc9a4")
PALE = "e6d6b4"
TILE = clay("c99a7c")
GRAVEL = "b9b5a8"
DARK = glass("39444a")
SHADE = "4a3b36"
PAVING = "87705d"
LAMP = warm("ffd79a")


def pane(k, i, floor=0):
    """The same scattered rooms stay lit at both scales."""
    return LAMP if (k*5+i*7+floor*3) % 6 == 2 else DARK


def slab(m, x0, x1, y0, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def rim(m, x0, x1, y0, y1, z, h, t, paint=STONE, sides="snwe"):
    """Low parapet inside the given outline."""
    if "s" in sides: slab(m, x0, x1, y0, y0+t, z, z+h, paint, PALE)
    if "n" in sides: slab(m, x0, x1, y1-t, y1, z, z+h, paint, PALE)
    if "w" in sides: slab(m, x0, x0+t, y0+t, y1-t, z, z+h, paint, PALE)
    if "e" in sides: slab(m, x1-t, x1, y0+t, y1-t, z, z+h, paint, PALE)


def gable(m, x0, x1, y0, y1, z, peak, ends=(True, True), axis="x"):
    """Two tile planes, with brick gable ends where they are exposed."""
    if axis == "x":
        c = (y0+y1)/2
        a, b, p = (x0, y0, z), (x1, y0, z), (x1, c, peak)
        q, d, e = (x0, c, peak), (x1, y1, z), (x0, y1, z)
        tri = ((e, a, q), (b, d, p))
    else:
        c = (x0+x1)/2
        a, b, p = (x1, y0, z), (x1, y1, z), (c, y1, peak)
        q, d, e = (c, y0, peak), (x0, y1, z), (x0, y0, z)
        tri = ((e, a, q), (b, d, p))
    m.quad(a, b, p, q, TILE)
    m.quad(d, e, q, p, TILE)
    for on, t in zip(ends, tri):
        if on: m.tri(*t, BRICK)


def pyramid(m, x, y, z, w, d, h, paint):
    r = [(*p, z) for p in rectangle(x, y, w, d)]
    for i in range(4):
        m.tri(r[i], r[(i+1) % 4], (x, y, z+h), paint)


def screen(w, s0, s1, z0, top, holes, depth, paint, soffit=PALE, out=0, n=8):
    """A real wall with round-headed openings. top is a height or a function."""
    m = w.model
    n = n if m.detail else 5
    f = top if callable(top) else (lambda s: top)
    P = lambda s, z, d=0: w.pt(s, z, out-d)
    s = s0
    for c, width, base, crown in holes:
        r = width/2
        m.quad(P(s, z0), P(c-r, z0), P(c-r, f(c-r)), P(s, f(s)), paint)
        if base > z0:
            m.quad(P(c-r, z0), P(c+r, z0), P(c+r, base), P(c-r, base), paint)
            m.quad(P(c-r, base), P(c+r, base), P(c+r, base, depth), P(c-r, base, depth), soffit)
        spring = crown-r
        arc = [(c-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(P(a, za), P(b, zb), P(b, f(b)), P(a, f(a)), paint)
            m.quad(P(a, za), P(a, za, depth), P(b, zb, depth), P(b, zb), soffit)
        m.quad(P(c-r, base), P(c-r, base, depth), P(c-r, spring, depth), P(c-r, spring), soffit)
        m.quad(P(c+r, base), P(c+r, spring), P(c+r, spring, depth), P(c+r, base, depth), soffit)
        s = c+r
    m.quad(P(s, z0), P(s1, z0), P(s1, f(s1)), P(s, f(s)), paint)


def ring(w, s, z, width, h, tint, out=.09, band=.34, n=8):
    """A flat arch band around an opening. z is the spring line's base."""
    r, m = width/2, w.model
    c = z+h-r
    n = n if m.detail else 5
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        q = lambda t, k: w.pt(s+k*cos(t), c+k*sin(t), out)
        m.quad(q(a, r), q(a, r+band), q(b, r+band), q(b, r), tint)


def window(w, s, z, width, h, tint, band=STONE):
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h-.2, tint, .06)
        return
    w.arch(s, z, width, h, tint, .06, 6)
    ring(w, s, z, width, h, band, .09, .3, 6)
    w.panel(s, z, .1, h-.1, PALE, .1)
    w.panel(s, z+h*.55, width, .1, PALE, .1)


def corbels(w, s0, s1, z, spacing=.95):
    """A projecting course above a row of little arch springers."""
    w.box((s0+s1)/2, z, s1-s0, .3, .32, STONE, .1)
    if w.model.detail:
        n = max(2, round((s1-s0)/spacing))
        for i in range(n+1):
            s = s0+.12+(s1-s0-.24)*i/n
            w.panel(s, z-.55, .22, .55, STONE, .1)


def tower(m, x, y, count):
    w, d, eave = 8.6, 8.6, 32.75
    plan = rectangle(x, y, w, d)
    m.prism(plan, -1.2, 26.3, BRICK, cap=SHADE)
    if not m.detail:
        m.prism(plan, 26.3, eave, BRICK, cap=False)
    for k, f in enumerate(m.walls(plan)):
        L = f.length
        outer = k == (3 if x < 0 else 1)
        # Stone base with its paired arches, below the wing roof line.
        if k == 0:
            f.panel(L/2, -1.2, L, 8, STONE, .05)
            for j in (-1, 1):
                if m.detail:
                    f.arch(L/2+j*.95, .6, 1.5, 3.7, SHADE, .09, 8)
                    if j > 0: f.panel(L/2, 5, L-1.6, .4, BRICK, .08)
                else:
                    f.panel(L/2+j*.95, .6, 1.5, 3.4, SHADE, .09)
        elif outer:
            f.panel(L/2, -1.2, L, 8, STONE, .05)
        inner = L-2.3
        start = 7 if k == 0 or outer else 17
        for z in (6.9, 10.3, 16.7, 21.3, 26):
            if z >= start-.2:
                corbels(f, 1.05, L-1.05, z)
        # Slender uprights divide the shaft in two on the east and three west.
        for j in range(count+1):
            s = 1.15+inner*j/count
            f.box(s, start, .26 if j in (0, count) or count == 3 else .7, .2,
                  32-start, STONE, .06)
        if m.detail:
            for j in range(10):
                z = start+.7+j*(eave-start-1)/10
                for s in (.5, L-.5):
                    f.panel(s, z, .98, .42, STONE, .05)
            if k == 0:
                s = 1.15+inner*(.5/count if count == 2 else .5/3)
                for z in (11.3, 14):
                    f.arch(s, z, .55, 1.8, DARK, .06, 6)
                    ring(f, s, z, .55, 1.8, STONE, .08, .2, 6)
                if count == 3:
                    for z in (18.3, 22.9):
                        f.arch(1.15+inner*5/6, z, .42, 1.8, DARK, .06, 6)
        # The belfry stands open.
        holes = [(1.15+inner*(j+.5)/count, 1.25 if count == 3 else 1.55, 27, 31) for j in range(count)]
        if m.detail:
            screen(f, 0, L, 26.3, eave, holes, .75, BRICK)
            for s, width, z, top in holes:
                ring(f, s, z, width, top-z, STONE, .06, .4)
                for e in (-1, 1):
                    f.panel(s+e*(width/2+.2), z, .4, 3.4, STONE, .055)
            f.box(L/2, 31.75, inner, .2, .3, STONE, .08)
        else:
            for s, width, z, top in holes:
                f.panel(s, z, width, 3.8, SHADE, .05)
    if m.detail:
        m.box(x, y, 26.3, 1.6, 1.6, 6.2, SHADE, top=False, bottom=False)
    m.box(x, y, eave, 9.15, 9.15, .22, STONE, top=False)
    pyramid(m, x, y, eave+.22, 9.35, 9.35, 1.68, TILE)
    m.light(x, y, 28, 5, "ffc67e")


def porch(m):
    """Two tiers of three deep arches under the front gable."""
    x0, x1, y0, back = -7.7, 7.8, -36.1, -31.2
    slab(m, x0, x1, back, -28.2, -.8, 19.4, BRICK, TILE)
    slab(m, x0, x1, y0, back, -.8, .5, STONE, PAVING)
    slab(m, x0, x1, y0+.7, back, 8.9, 9.5, STONE, PAVING)
    f = m.wall((x0, y0), (x1, y0))
    L, c = f.length, f.length/2
    slope = lambda s: 22.2-abs(s-c)*2.65/c
    bays = [(c-4.8, 3.7), (c, 3.9), (c+4.8, 3.7)]
    screen(f, 0, L, .5, 9.5, [(s, w, .5, 7.5) for s, w in bays], .8, STONE)
    # Split the upper wall at the ridge line so the coping stays true.
    crowns = (15.7, 17.9, 15.7)
    holes = [(s, w, 9.9, t) for (s, w), t in zip(bays, crowns)]
    screen(f, 0, L, 9.5, slope, holes, .8, BRICK)
    for (s, w), t in zip(bays, crowns):
        ring(f, s, .5, w, 7, PALE, .06, .38)
        ring(f, s, 9.9, w, t-9.9, STONE, .06, .42)
        for e in (-1, 1):
            f.panel(s+e*(w/2+.23), 9.9, .46, t-w/2-9.9, STONE, .05)
    m.box(.05, y0, 21.85, .6, .7, .6, PALE)
    corbels(f, 0, L, 9.3, .8)
    for s in (.3, c-2.4, c+2.4, L-.3):
        f.box(s, .5, .45, .3, 8.7, PALE, .06)
        f.box(s, 9.6, .34, .24, slope(s)-10.4, STONE, .06)
    # Raking cornice and the small arches following it.
    for e in (-1, 1):
        a, b = f.pt(c+e*c, 19.45, .12), f.pt(c, 22.1, .12)
        m.beam(a, b, .27, PALE, 4)
        if m.detail:
            for j in range(9):
                s = c+e*(.5+j*.86)
                f.panel(s, slope(s)-1.05, .24, .8, STONE, .07)
    ys = back+3
    for e, a, b in ((-1, x0, 0.05), (1, 0.05, x1)):
        if e < 0:
            m.quad((a, y0, 19.55), (b, y0, 22.2), (b, ys, 22.2), (a, ys, 19.55), TILE)
        else:
            m.quad((a, y0, 22.2), (b, y0, 19.55), (b, ys, 19.55), (a, ys, 22.2), TILE)
    slab(m, x0, x1, -29.9, -28.2, 19.4, 23.7, BRICK, PALE)
    g = m.wall((x0, back), (x1, back))
    for i, (s, w) in enumerate(bays):
        g.panel(s, .5, 2.1, 3, "79452f", .07)
        g.panel(s, 3.5, 2.8, .35, PALE, .08)
        # A lit great window sits behind each upper arch.
        (g.arch if m.detail else g.panel)(s, 10, 2.1, 4.3, LAMP if i == 1 else DARK, .07)
        if m.detail:
            ring(g, s, .7, 2.1, 4.2, PALE, .08, .3)
            for j in (-1, 0, 1):
                g.arch(s+j*.85, 5.2, .6, 1.9, DARK, .07, 6)
                g.panel(s+j*.62, 10, .08, 3.6, PALE, .09)
            g.panel(s, 12, 2.1, .08, PALE, .1)
        m.light(*f.pt(s, 5.4, -2.4), 4.6, "ffd08a", True)
    for i in range(5) if m.detail else (1, 3):
        m.box(.05, y0-.28-i*.42, -.7, 15.4, .7, 1.04-i*.2, PALE, bottom=False)


def arcade(m, x0, x1, end):
    """Four groups of three small arches, with a flat stone roof."""
    f = m.wall((x0, -34.9), (x1, -34.9))
    L, bay = f.length, f.length/4
    slab(m, x0, x1, -34.85, -29.4, -3 if end < 0 else -1, .45, STONE, PAVING)
    slab(m, x0, x1, -34.3, -29.4, 5, 5.65, STONE, GRAVEL)
    holes = [(bay*(i+.5)+(j-1)*1.5, 1.2, .45, 4) for i in range(4) for j in range(3)]
    if m.detail:
        screen(f, 0, L, .45, 6.6, holes, .45, STONE, n=6)
        m.quad(f.pt(L, 5.65, -.45), f.pt(0, 5.65, -.45), f.pt(0, 6.6, -.45), f.pt(L, 6.6, -.45), STONE)
        m.quad(f.pt(0, 6.6), f.pt(L, 6.6), f.pt(L, 6.6, -.45), f.pt(0, 6.6, -.45), PALE)
        for i in range(5):
            f.box(min(max(i*bay, .3), L-.3), .45, .55, .25, 6.2, PALE, .06)
        f.box(L/2, 4.9, L, .14, .2, PALE, .05)
    else:
        slab(m, x0, x1, -34.9, -34.4, .45, 6.6, STONE)
        for s, w, z, t in holes:
            f.panel(s, z, w, t-z-.2, SHADE, .05)
    # The outside end is a single broad arch.
    a, b = ((x1, -34.9), (x1, -29.4)) if end > 0 else ((x0, -29.4), (x0, -34.9))
    e = m.wall(a, b)
    if m.detail:
        screen(e, 0, 5.5, .45, 6.6, [(2.75, 3.1, .45, 4.6)], .5, STONE)
        ring(e, 2.75, .45, 3.1, 4.15, BRICK, .06, .4)
    else:
        e.box(2.75, .45, 5.5, .5, 6.15, STONE, -.25)
        e.panel(2.75, .45, 3.1, 3.8, SHADE, .05)
    for i in (0, 2):
        m.light(*f.pt(bay*(i+1), 2.6, -2.6), 2.7, "ffc781")


def apse(m, x, side, low):
    """Half-round end pavilion with a tiled half cone."""
    y, r, n = -23.5, 4.3, 12 if m.detail else 6
    arc = [(x+side*r*cos(-pi/2+pi*i/n), y+r*sin(-pi/2+pi*i/n)) for i in range(n+1)]
    if side < 0: arc = arc[::-1]
    eave = 14.1
    for i, (a, b) in enumerate(zip(arc, arc[1:])):
        for z, t, paint in ((low, 6.4, STONE), (6.4, eave, BRICK)):
            m.quad((*a, z), (*b, z), (*b, t), (*a, t), paint)
        m.tri((*a, eave), (*b, eave), (x, y, 16.6), TILE)
        w = m.wall(a, b)
        w.box(w.length/2, 6.4, w.length, .3, .28, PALE)
        if m.detail:
            w.box(w.length/2, eave-.3, w.length, .3, .3, PALE)
            w.box(w.length/2, 9.4, w.length, .1, .5, STONE)
            if i % 2 == 0:
                w.box(0, 6.6, .24, .3, 5, PALE, .1)
            else:
                w.panel(0, 7.1, .7, 1.5, PALE, .1)
                w.panel(0, 10.2, .7, 1.4, PALE, .1)
            w.panel(w.length/2, 11.9, w.length, .35, STONE, .07)
            for z in (1.4, 2.7, 4):
                w.panel(w.length/2, z, w.length, .24, BRICK, .05)


def front_wing(m, x0, x1, side):
    y0, y1 = -29.4, -17.6
    slab(m, x0, x1, y0, y1, -4 if side < 0 else -1, 16.4, BRICK)
    gable(m, x0, x1, y0-.25, y1+.25, 16.42, 19.05)
    outer = x0 if side < 0 else x1
    # A coped end gable rises just above the tiles.
    for sy in (-1, 1):
        m.beam((outer, -23.5+sy*6.1, 16.6), (outer, -23.5, 19.45), .36, PALE, 4)
        m.box(outer-side*.35, -23.5+sy*5.7, 15.7, 1, 1, 1.5, STONE, bottom=False)
        pyramid(m, outer-side*.35, -23.5+sy*5.7, 17.2, 1.15, 1.15, 1.2, PALE)
    f = m.wall((x0, y0), (x1, y0))
    L = f.length
    f.box(L/2, 8.35, L, .24, .7, STONE, .04)
    f.box(L/2, 16, L, .4, .35, PALE, .05)
    for i in range(4):
        s = L*(i+.5)/4
        window(f, s, 9.5, 1.75, 3.8, pane(1 if side < 0 else 2, i))
        if m.detail:
            ring(f, s, 9.2, 2.9, 4.8, "9c5b49", .05, .35)
        for e in (-.7, .7):
            f.panel(s+e, 6.95, .9, 1.05, DARK, .06)
        if m.detail: f.arch(s, .45, 1.5, 3.2, SHADE if i % 2 else "8c5a3d", .05, 6)
    apse(m, outer, side, -4 if side < 0 else -1)


def aisle(m, x0, x1, side):
    """Lower office range beside the auditorium, with skylights on its roof."""
    y0, y1 = -17.6, 27.3
    low = -7.5 if side < 0 else -1
    slab(m, x0, x1, y0, y1, low, 13.35, BRICK, GRAVEL)
    outer = x0 if side < 0 else x1
    a, b = sorted((outer, outer-side*1.2))
    slab(m, a, b, y0, 20.3, 13.35, 14.5, STONE, PALE)
    f = m.wall((x0, 20.3), (x0, y0)) if side < 0 else m.wall((x1, y0), (x1, 20.3))
    L = f.length
    f.box(L/2, 8.3, L, .22, .6, STONE, .04)
    f.box(L/2, 13.1, L, .3, .3, PALE, .05)
    for i in range(7):
        s = L*(i+.5)/7
        for e in (-1.2, 1.2):
            window(f, s+e, 9.3, 1.35, 3, pane(3 if side < 0 else 4, i, e > 0))
            f.panel(s+e, 5.2, 1.3, 2, pane(5, i, e > 0), .05)
        if m.detail:
            f.box(i*L/7+.3, 0, .55, .3, 13, BRICK, .1)
            pyramid(m, outer-side*.6, y0+2.6+i*5.55, 14.5, 1, 1, .7, PALE)
    # Four sloping mechanical curbs against the auditorium wall.
    inner = x1 if side < 0 else x0
    for c, d in ((-10, 4), (-4.2, 3.6), (1.3, 3.6), (6.8, 3.5)):
        o = inner+side*2.9
        ya, yb = c-d/2, c+d/2
        p = [(o, ya, 14.1), (o, yb, 14.1), (inner, yb, 15.05), (inner, ya, 15.05)]
        m.quad(*(p[::-1] if side < 0 else p), "cfccc1")
        slab(m, min(o, inner), max(o, inner), ya, yb, 13.35, 14.1, "aaa79d")
        if m.detail:
            for t in (ya, yb):
                q = [(o, t, 14.1), (inner, t, 14.1), (inner, t, 15.05)]
                m.tri(*(q if (t == ya) == (side < 0) else q[::-1]), "aaa79d")
    if m.detail:
        for j in range(6):
            x = (x0+x1)/2+side*1.4
            m.box(x, -9+j*4.3, 13.35, 1.5, 1.1, .32, glass("56666b"), bottom=False)


def chequer(m, x, y):
    """Square stair pavilion with patterned stone and a tiled hip."""
    slab(m, x-3.35, x+3.35, y-3.35, y+3.35, -7.5 if x < 0 else -1, 17.5, BRICK)
    pyramid(m, x, y, 17.52, 7.1, 7.1, 1.25, TILE)
    for k, f in enumerate(m.walls(rectangle(x, y, 6.7, 6.7))):
        s = f.length/2
        f.box(s, 17.15, 6.7, .3, .35, PALE, .05)
        f.box(s, 13.7, 6.7, .25, .3, PALE, .05)
        f.panel(s, 14, 4.4, 3.1, STONE, .05)
        for e in (-.75, .75):
            (f.arch if m.detail else f.panel)(s+e, 14.3, 1.15, 2.3, DARK, .08)
        if (k == 3 and x < 0) or (k == 1 and x > 0):
            if m.detail:
                for i in range(8):
                    for j in range(7):
                        if (i+j) % 2 == 0 and (i in (0, 1, 6, 7) or j > 4):
                            f.panel(s+(i-3.5)*.56, 7.6+j*.85, .56, .85, STONE, .045)
            window(f, s, 5.8, 1.7, 5.7, DARK)


def lantern(m, x, y):
    """Round, colonnaded turret above the rear corners of the auditorium."""
    slab(m, x-2.1, x+2.1, y-2.3, y+2.4, 20.4, 22.3, BRICK, PALE)
    n = 16 if m.detail else 8
    m.column(x, y, 22.3, 1.6, 5.4, STONE, n, cap=False)
    if m.detail:
        for i in range(8):
            a = tau*(i+.5)/8
            m.column(x+1.78*cos(a), y+1.78*sin(a), 22.7, .17, 4.3, PALE, 5, cap=False)
            b = tau*i/8
            m.box(x+1.55*cos(b), y+1.55*sin(b), 23.2, .2, .6, 3.4, SHADE, b, bottom=False)
        m.column(x, y, 22.3, 2, .4, PALE, n)
    m.lathe(x, y, [(1.6, 27), (2, 27.1), (2, 28.3), (1.55, 28.4), (1.55, 29.5), (1.75, 29.6), (0, 30.05)], STONE, n)


def auditorium(m):
    x0, x1, y0, y1 = -16.4, 15.9, -27.6, 27.3
    slab(m, x0, x1, y0, y1, 8, 20.5, BRICK, "b4b3aa")
    rim(m, x0, x1, y0, y1, 20.5, .66, 1.3, STONE, "nwe")
    for k, (x, face) in enumerate(((x0, m.wall((x0, y1), (x0, y0))), (x1, m.wall((x1, y0), (x1, y1))))):
        sign = -1 if k == 0 else 1
        L = face.length
        face.box(L/2, 19.6, L, .2, .3, PALE, .04)
        for i in range(8):
            y = -18.4+i*5.61
            m.box(x-sign*.55, y, 13.35, 1.5, 1.2, 8, BRICK, top=False if m.detail else PALE, bottom=False)
            if m.detail: pyramid(m, x-sign*.55, y, 21.35, 1.7, 1.4, .6, PALE)
            if m.detail:
                s = y-y0 if k else y1-y
                for z in (15.2, 17.2, 19):
                    face.panel(s, z, 1.2, .4, STONE, .24)
            if i < 7:
                s = y+2.8-y0 if k else y1-y-2.8
                n = 12 if m.detail else 6
                for r, paint, out in ((1.15, STONE, .06), (.72, SHADE, .1))[:2 if m.detail else 1]:
                    mid = face.pt(s, 17, out)
                    for j in range(n):
                        q = [face.pt(s+r*cos(tau*t/n), 17+r*sin(tau*t/n), out) for t in (j, j+1)]
                        m.tri(mid, *q, paint)
    # Roof plant recorded near the front, and two rear hatches.
    slab(m, -9, 8.1, -26, -23, 20.5, 22, "aeb2b2", "cdd0cd")
    if m.detail:
        for x in (-5, 5):
            m.box(x, 21.5, 20.5, 3.6, 3.4, .4, "d9d9d2", bottom=False)
        for i in range(6):
            m.box(-7.6+i*2.9, -24.5, 22, 1.9, 2.1, .1, "8e9696", bottom=False)
    lantern(m, -14.2, 24.9)
    lantern(m, 13.8, 24.9)


def rear(m):
    """Split classroom range, stage link and the northeast wing."""
    for k, (x0, x1) in enumerate(((-35.1, -9.5), (9.1, 34.9))):
        low = -9.5 if k == 0 else -3
        slab(m, x0, x1, 27.3, 38, low, 13.4, BRICK)
        gable(m, x0, x1, 25.7+.4, 38.25, 13.42, 15.9)
        f = m.wall((x1, 38), (x0, 38))
        f.box(f.length/2, 13, f.length, .35, .35, PALE, .05)
        f.box(f.length/2, 6.7, f.length, .22, .5, STONE, .04)
        for i in range(7):
            s = f.length*(i+.5)/7
            window(f, s, 8, 1.6, 3.4, pane(6+k, i))
            f.panel(s, 3.2, 1.6, 2.2, pane(8+k, i), .05)
            if k == 0:
                f.panel(s, -1.4, 1.6, 2.2, pane(9, i, 1), .05)
        for x in (x0+.35, x1-.35):
            for e in (-1, 1):
                m.beam((x, 32.1+e*5.9, 13.6), (x, 32.1, 16.15), .28, PALE, 4)
        # Rounded stair turret on the rear wall.
        x, n = (-13.4, 12.6)[k], 10 if m.detail else 6
        arc = [(x+3.2*cos(pi*i/n), 38+3.4*sin(pi*i/n)) for i in range(n+1)]
        for a, b in zip(arc, arc[1:]):
            m.quad((*a, low), (*b, low), (*b, 10.9), (*a, 10.9), BRICK)
            m.tri((*a, 10.9), (*b, 10.9), (x, 38, 12.2), TILE)
    # Lean-to behind the auditorium and the lower flat roofs.
    slab(m, -9.5, 9.1, 27.3, 31, -1, 15.4, BRICK, TILE)
    m.quad((-9.5, 31.1, 15.42), (-9.5, 27.3, 16.8), (9.1, 27.3, 16.8), (9.1, 31.1, 15.42), TILE)
    slab(m, -9.5, 9.1, 31, 38, -4, 9, BRICK, GRAVEL)
    rim(m, -9.5, 9.1, 36, 38, 9, .9, .5, sides="n")
    slab(m, -9.9, 10, 38, 46, -4, 4.95, BRICK, "c79680")
    rim(m, -9.9, 10, 38, 46, 4.95, .4, .4, sides="nwe")
    f = m.wall((9.1, 38), (-9.5, 38))
    f.row(4, 6, 2, 1.8, lambda i: pane(10, i), 1.5)
    # Northwest corner annex, above the lower service yard.
    p = [(-42.1, 26), (-35.1, 26), (-35.1, 38.2), (-39.9, 38.2), (-44.4, 32), (-44.4, 29.5)]
    m.prism(p, -9.5, 9.05, BRICK, cap=GRAVEL)
    for i, f in enumerate(m.walls(p)):
        if i != 1:
            f.box(f.length/2, 9.05, f.length, .4, .75, STONE, -.2)
            if i in (2, 3):
                f.row(2, 4, 2, 1.3, DARK, .5)
    slab(m, -34.4, -28.4, 20, 26, -8, 4.5, BRICK, GRAVEL)
    rim(m, -34.4, -28.4, 20, 26, 4.5, 1, .5, sides="sw")
    # Lower gabled wing continuing north.
    x0, x1, y0, y1 = 34.9, 45.6, 26, 55
    slab(m, x0, x1, y0, y1, -1, 9.7, BRICK)
    gable(m, x0-.2, x1+.2, y0, y1, 9.72, 12.2, axis="y")
    for k, f in enumerate(m.walls(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0))):
        f.box(f.length/2, 9.35, f.length, .3, .32, PALE, .05)
        if k in (1, 3):
            for i in range(8):
                s = f.length*(i+.5)/8
                if k == 3 and s > 17: continue
                window(f, s, 5.5, 1.5, 2.9, pane(11+k, i))
                f.panel(s, 1.3, 1.5, 2.1, pane(12+k, i, 1), .05)
        elif k == 2:
            for s in (2.7, 5.35, 8):
                window(f, s, 5.5, 1.5, 2.9, DARK)
    slab(m, 28.4, 45.6, 20.8, 26, -1, 5.5, BRICK, "d8d2c4")
    f = m.wall((28.4, 20.8), (45.6, 20.8))
    f.box(f.length/2, 5.2, f.length, .3, .5, STONE, .05)
    for i in range(5):
        f.arch(1.8+i*3.4, .8, 1.7, 3.4, SHADE, .05, 8 if m.detail else 4)


def west_base(m):
    """Small service roofs against the lower west side."""
    slab(m, -38.4, -28.4, -17.4, -12, -8, 4.5, BRICK, GRAVEL)
    rim(m, -38.4, -28.4, -17.4, -12, 4.5, 1.05, .5, sides="nw")
    slab(m, -32, -28.4, -12, -6.4, -8, 4.5, BRICK, GRAVEL)
    rim(m, -32, -28.4, -12, -6.4, 4.5, 1.05, .5, sides="nw")
    slab(m, -31.9, -28.4, 14, 20, -8, 5.1, BRICK, GRAVEL)
    slab(m, -42.7, -31.6, -12, 20, -8, .45, STONE, "c8c1ae")
    for y in (-2, 4, 10):
        slab(m, -31.4, -28.4, y-1.9, y+1.9, -8, 1.55, BRICK, GRAVEL)


def build(m):
    auditorium(m)
    aisle(m, -28.4, -16.4, -1)
    aisle(m, 15.9, 28.4, 1)
    front_wing(m, -38.6, -16.4, -1)
    front_wing(m, 15.9, 38.4, 1)
    arcade(m, -37.9, -16.4, -1)
    arcade(m, 16.5, 38.5, 1)
    porch(m)
    tower(m, -12, -32, 3)
    tower(m, 12.1, -32, 2)
    chequer(m, -25.3, 23.7)
    chequer(m, 24.8, 23.7)
    rear(m)
    west_base(m)
    m.faces = [(*[(x, y, z+LIFT) for x, y, z in face[:3]], face[3]) for face in m.faces]
    m.lights = [(x, y, z+LIFT, *rest) for x, y, z, *rest in m.lights]
