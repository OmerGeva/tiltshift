"""Anglo Bank Building, 500 Montgomery Street. Local metres. See source.json.

Local -X faces Montgomery Street and -Y faces Sacramento Street. The other
two sides are party walls. The street fronts are drawn on two Wall frames.
"""
from math import cos, pi, sin, tau
from art import ashlar, glass, metal, warm, window

X0, X1, Y0, Y1 = -9.45, 9.45, -13.65, 13.65
PLACE = {'name': 'Anglo Bank Building',
 'at': [-122.40278877, 37.7940031],
 'angle': 9.41,
 'group': 'building',
 'view': [-1, -1, 5.5, 19.45, 46, 38],
 'detail': 50,
 'replace': [[[-9.2, -13.4], [9.2, -13.4], [9.2, 13.4], [-9.2, 13.4]]]}

STONE = ashlar('cdc0a8')
TRIM = 'd6cab3'
SHADE = 'a89c86'
BASE = 'baad96'
FRAME = metal('2f3432')
DARK = glass('35434a')
DECK = 'c9c7bf'
BACK = .6                       # window wall behind the column line
SILL, HEAD = 1.75, 4.95         # ground floor openings
UPPER, TOP = 6.75, 8.75         # second floor openings
CAPITAL, LINTEL = 8.72, 9.4
CORNICE, RAIL = 11.95, 13.7     # laser survey

# (projection, height) from the lintel to the back of the cornice
ORDER = [(.02, LINTEL), (.02, 9.68), (.09, 9.7), (.09, 9.98), (.2, 10.05), (.2, 10.14),
         (.02, 10.16), (.02, 10.92), (.14, 10.96), (.14, 11.2), (.32, 11.22), (.36, 11.36),
         (.78, 11.38), (.78, 11.62), (.95, 11.82), (.95, CORNICE), (-.95, CORNICE)]
PLAIN = [(.02, LINTEL), (.02, 11), (.32, 11.2), (.78, 11.38), (.95, 11.82), (.95, CORNICE), (-.95, CORNICE)]


def entablature(m, profile):
    """One mitred moulding along both streets, closed at each party wall."""
    def path(o):
        return (X0-o, Y1), (X0-o, Y0-o), (X1, Y0-o)
    for (o, z), (p, h) in zip(profile, profile[1:]):
        (a, b, c), (d, e, f) = path(o), path(p)
        m.quad((*a, z), (*b, z), (*e, h), (*d, h), TRIM)
        m.quad((*b, z), (*c, z), (*f, h), (*e, h), TRIM)
        if h > z and p > 0:
            m.quad((X0+.3, Y1, z), (*a, z), (*d, h), (X0+.3, Y1, h), TRIM)
            m.quad((*c, z), (X1, Y0+.3, z), (X1, Y0+.3, h), (*f, h), TRIM)
    # Soffit over the recessed bays
    m.quad((X0, Y1, LINTEL), (X0+BACK, Y1, LINTEL), (X0+BACK, Y0+BACK, LINTEL), (X0, Y0, LINTEL), SHADE)
    m.quad((X0, Y0, LINTEL), (X0+BACK, Y0+BACK, LINTEL), (X1, Y0+BACK, LINTEL), (X1, Y0, LINTEL), SHADE)


def disc(m, w, s, z, r, out, tint, n=10):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(w.pt(s, z, out), w.pt(s+r*cos(a), z+r*sin(a), out),
              w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def capital(m, w, s, half, out):
    """Ionic scrolls below a square abacus."""
    if not m.detail:
        w.box(s, CAPITAL, 2*half+.34, .5, LINTEL-CAPITAL, TRIM, out-.22)
        return
    w.box(s, 9.22, 2*half+.3, .55, LINTEL-9.22, TRIM, out-.2)
    w.box(s, 8.95, 2*half, .5, .27, TRIM, out-.22)
    for side in (-1, 1):
        t = s+side*(half+.02)
        m.beam(w.pt(t, 8.98, out-.45), w.pt(t, 8.98, out+.1), .24, TRIM, 10)
        disc(m, w, t, 8.98, .24, out+.1, TRIM)
        disc(m, w, t, 8.98, .13, out+.115, SHADE, 8)
        disc(m, w, t, 8.98, .06, out+.13, TRIM, 6)


def column(m, w, s):
    """Engaged shaft. Only the half in front of the window wall is drawn."""
    n = 26 if m.detail else 6

    def shaft(z, r):
        ring = []
        for i in range(n+1):
            a = pi*(1.12*i/n-.06)
            k = r*(.925 if m.detail and i % 2 else 1)
            ring.append(w.pt(s-k*cos(a), z, -.44+k*sin(a)))
        return ring
    low, high = shaft(2.05, .53), shaft(8.78, .46)
    for i in range(n):
        m.quad(low[i], low[i+1], high[i+1], high[i], TRIM)
    if m.detail:
        w.box(s, SILL, 1.24, .74, .16, TRIM, -.23)
        w.box(s, SILL+.16, 1.14, .69, .14, TRIM, -.255)
    else:
        w.box(s, SILL, 1.2, .72, .3, TRIM, -.24)
    capital(m, w, s, .47, .06)


def pier(m, w, s, width):
    """Square pilaster face with fluting and its own capital."""
    if m.detail:
        w.box(s, SILL, width+.12, .3, .3, TRIM, -.07)
        count = max(4, round(width/.17))
        for i in range(count):
            t = s+(i-(count-1)/2)*(width-.12)/count
            w.panel(t, 2.25, .055, 6.4, SHADE, .02)
    capital(m, w, s, width/2-.12, .02)


def opening(m, w, s, z, h, width, room, door=False):
    """Bronze window frame. A lit room keeps the same panes at both scales."""
    wall = -BACK
    w.panel(s, z, width, h, FRAME, wall+.04)
    cells = [(-.375, .21), (0, .46), (.375, .21)]
    split = z+h*.7
    for i, (t, k) in enumerate(cells):
        paint = room if room and i in (0, 1) else DARK
        if m.detail:
            w.panel(s+t*width, z+.1, k*width, split-z-.15, paint, wall+.08)
            w.panel(s+t*width, split+.05, k*width, z+h-split-.13, DARK, wall+.08)
        elif room and i == 1:
            w.panel(s, z+.1, k*width, split-z-.15, room, wall+.08)
    if not m.detail:
        w.panel(s-width*.25-(.115*width if room else 0), z+.1,
                width*(.27 if room else .5), h-.2, DARK, wall+.07)
        w.panel(s+width*.25+(.115*width if room else 0), z+.1,
                width*(.27 if room else .5), h-.2, DARK, wall+.07)
    if door and m.detail:
        w.panel(s, .2, .1, 2.6, FRAME, wall+.1)
        for side in (-.22, .22):
            w.box(s+side, 1.05, .05, .08, .6, metal('b9ad8d'), wall+.16)


def spandrel(m, w, s, width):
    """Ornamental shelf dividing the two storeys."""
    w.box(s, 5.95, width+.16, .4, .28, TRIM, -BACK+.2)
    if not m.detail:
        return
    w.box(s, HEAD+.02, width+.1, .16, .14, TRIM, -BACK+.08)
    w.panel(s, 5.24, width-.35, .5, SHADE, -BACK+.02)
    w.panel(s, 5.29, width-.45, .4, TRIM, -BACK+.035)
    w.box(s, 5.83, width+.02, .26, .12, TRIM, -BACK+.13)
    w.box(s, 6.23, width-.04, .2, .36, TRIM, -BACK+.1)
    w.box(s, 6.6, width+.08, .3, .11, TRIM, -BACK+.15)
    count = 9
    for i in range(count):
        t = s+(i-(count-1)/2)*(width-.2)/count
        w.panel(t, 6.31, .17, .2, SHADE, -BACK+.215)


def balustrade(m, w, marks):
    """Pedestals follow the columns. The turned balusters stay open."""
    ends = []
    for s, width in marks:
        w.box(s, CORNICE-.02, width, .85, 1.52, TRIM, -.44)
        w.box(s, CORNICE+1.5, width+.16, 1.0, .27, TRIM, -.44)
        ends.append((s-width/2, s+width/2))
    for (_, a), (b, _) in zip(ends, ends[1:]):
        mid, length = (a+b)/2, b-a
        w.box(mid, CORNICE-.02, length, .5, .32, TRIM, -.44)
        w.box(mid, 13.38, length, .46, RAIL-13.38, TRIM, -.44)
        count = 8 if m.detail else 5
        for i in range(count):
            x, y = w.xy(a+length*(i+.5)/count, -.44)
            if m.detail:
                m.lathe(x, y, [(.07, 12.25), (.145, 12.6), (.06, 13.05), (.12, 13.39)], TRIM, 6)
            else:
                w.box(a+length*(i+.5)/count, 12.28, .24, .2, 1.12, TRIM, -.44)


def front(m, w, near, far, bays, rooms, entrances=()):
    """Bays run left to right as seen from the street. near and far are pier widths."""
    L = w.length
    step = (L-near/2-far/2)/bays
    at = [near/2+i*step for i in range(bays+1)]
    width = step-1.45
    for i in range(1, bays):
        column(m, w, at[i])
    for s, size in ((at[0], near), (at[-1], far)):
        pier(m, w, s, size)
    # Stone plinth, open only at the doors
    start = 0
    for i in list(entrances)+[None]:
        stop = L if i is None else at[i]+step/2-width/2
        w.box((start+stop)/2, -.6, stop-start, BACK+.12, .6+SILL, BASE, -BACK/2+.06)
        if i is not None:
            start = stop+width
    for i in range(bays):
        s = at[i]+step/2
        door = i in entrances
        z = .12 if door else SILL
        opening(m, w, s, z, HEAD-z, width, rooms.get((i, 0)), door)
        opening(m, w, s, UPPER, TOP-UPPER, width, rooms.get((i, 1)))
        spandrel(m, w, s, width)
        if door:
            w.box(s, -.6, width, BACK+.1, .72, 'aaa192', -BACK/2)
    marks = [(at[0], near)]+[(s, 1.0) for s in at[1:-1]]+[(at[-1], far)]
    return at, step, marks


def roof(m):
    # Two levels of flat roof, then the volumes seen in the laser survey.
    m.cap([(X0+.8, Y0+.8), (X1, Y0+.8), (X1, Y1-.45), (X0+.8, Y1-.45)], 11.2, DECK)
    for x, y, w, d, top, tint in (
            (4.8, .2, 9.3, 5.2, 11.75, 'd2d0c8'),          # raised deck
            (-.15, 5.65, 6.0, 5.0, 14.2, 'c8c2b5'),        # stair and lift house
            (6.0, 5.4, 6.3, 6.4, 13.85, 'c4beb1'),
            (7.35, 4.15, 3.0, 4.1, 14.4, 'c8c2b5'),
            (-2.8, -9.85, 4.6, 4.0, 14.1, 'c4beb1'),       # corner plant room
            (2.45, -7.95, 2.5, 8.3, 12.85, 'dad8d0'),      # L-shaped duct housing
            (5.7, -3.3, 4.0, 2.1, 12.8, 'dad8d0')):
        m.box(x, y, 11.18, w, d, top-11.18, tint, bottom=False)
    m.box(-3.75, 9.3, 11.18, 6.6, 3.6, 1.82, metal('9da3a3'), bottom=False)
    m.box(4.7, 11.2, 11.18, 5.4, 1.5, 1.3, metal('a6aaa8'), bottom=False)
    if not m.detail:
        return
    for x, y, w, d, top in ((-.15, 5.65, 6, 5, 14.2), (-2.8, -9.85, 4.6, 4, 14.1),
                            (7.35, 4.15, 3, 4.1, 14.4)):
        m.box(x, y, top, w+.16, d+.16, .1, 'cfcbc0')
    for i in range(4):
        m.box(-6.15+i*1.6, 9.3, 13, 1.15, 2.7, .12, metal('6f7778'))
    m.box(6.35, -7.85, 11.2, 1.1, 1.5, 1.05, metal('9da3a3'), bottom=False)
    m.column(6.35, -7.85, 12.25, .4, .14, metal('626a6b'), 10)
    m.box(-2.8, -7.84, 11.2, .95, .06, 2.05, metal('74766f'))
    m.box(-1.6, 3.12, 11.2, .95, .06, 2.05, metal('74766f'))
    for x, y in ((-6.6, -4), (-5.4, 1.5), (4.4, -11), (7.4, -11.2)):
        m.column(x, y, 11.2, .13, .75, metal('858a87'), 8)


def build(m):
    core = [(X0+BACK, Y0+BACK), (X1, Y0+BACK), (X1, Y1), (X0+BACK, Y1)]
    m.prism(core, -.6, 11.15, STONE, cap=False)
    # Piers reach the street line. The corner pier belongs to both fronts.
    for x, y, w, d in ((X0+.65, Y0+.65, 1.3, 1.3), (X0+.31, Y1-.6, .62, 1.2), (X1-.5, Y0+.31, 1, .62)):
        m.box(x, y, -.6, w, d, LINTEL+.6, STONE, top=False, bottom=False)
    entablature(m, ORDER if m.detail else PLAIN)

    west = m.wall((X0, Y1), (X0, Y0))
    south = m.wall((X0, Y0), (X1, Y0))
    soft, dim = window('536772'), window('496273')
    a, step, posts = front(m, west, 1.2, 1.3, 6,
                           {(0, 0): dim, (1, 1): soft, (4, 0): soft, (5, 1): dim}, (0, 3))
    balustrade(m, west, posts)
    b, pace, posts = front(m, south, 1.3, 1, 4, {(1, 0): dim, (2, 1): soft})
    balustrade(m, south, posts)

    # Plain square canopy at the main door. No lettering.
    s = a[3]+step/2
    west.box(s, 3.05, 2.7, 1.9, .95, 'e4e1d9', .4)
    m.light(*west.pt(s, 2.7, .7), 4.2, 'ffc27d')

    if m.detail:
        west.panel(s, 3.01, .7, .035, warm('d8a866'), 1.36)
        for w in (west, south):
            count = round(w.length/.42)
            for i in range(count):
                w.box(w.length*(i+.5)/count, 11.0, .2, .14, .18, TRIM, .2)
        # Fire escape balcony in the last Sacramento Street bay
        t = b[3]+pace/2
        steel = metal('545a58')
        south.box(t, 6.55, 2.7, .95, .1, steel, .2)
        for z in (7.05, 7.55):
            m.rail([south.pt(t-1.3, z, -.2), south.pt(t-1.3, z, .65),
                    south.pt(t+1.3, z, .65), south.pt(t+1.3, z, -.2)], .025, steel, 4)
        for i in range(8):
            q = t-1.3+2.6*i/7
            m.beam(south.pt(q, 6.6, .65), south.pt(q, 7.55, .65), .018, steel, 4)

    roof(m)
    # Low north parapet. The east side meets the taller 576 Sacramento Street.
    m.box((X0+X1)/2+.4, Y1-.22, 11.1, X1-X0-.8, .44, 1.6, 'c4b9a4')
    m.box(X1-.13, Y0+7.6, 11.1, .26, 13.4, .85, 'b8b3a8')
