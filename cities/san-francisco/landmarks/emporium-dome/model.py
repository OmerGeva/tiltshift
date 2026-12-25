"""Emporium Dome. Local measurements in metres. See source.json.

+X faces Market Street, -X faces Mission Street. Heights are above the pivot.
"""
from math import atan2, cos, pi, sin, sqrt, tau
from art import circle, curtain, edges, glass, metal, window

OUTLINE = [[83.87, -52.5], [84.02, 31.54], [64.02, 31.58], [63.77, 29.97], [52.53, 29.96],
           [52.53, 33.25], [0.82, 33.23], [0.45, 62.47], [-36.51, 62.45], [-36.51, 66.24],
           [-72.03, 66.23], [-72.03, 64.83], [-84.02, 64.82], [-84.02, -66.14], [-37.04, -66.19],
           [-36.92, -50.52], [4.65, -51.13], [53.55, -50.19], [63.86, -50.73], [63.86, -52.47]]
PLACE = {'name': 'Emporium Dome',
 'at': [-122.40621868, 37.78416868],
 'angle': 135.096,
 'group': 'attraction',
 'order': 44,
 'view': [40, -8, 24, 17.55, 47, 97],
 'detail': 54,
 'replace': [OUTLINE]}

DECK, MOAT = 37.0, 31.7
DOME = (30.5, -10.0)
MARKET, MISSION = 1.25, -0.7       # sidewalk levels relative to the pivot
# Shell radius and height, fitted to the survey returns.
SHELL = [(15.5, 38.6), (13.6, 39.9), (11.7, 42.1), (9.8, 44.0), (7.0, 45.9), (4.3, 47.2)]

WHITE = 'eeeadf'
FIELD = 'b9b5ad'
CAPITAL = 'aaa598'
IRON = metal('2f3335')
PANE = glass('46545c')
LAMP = window('5d6a70')
ROOF = 'dedbd2'
PLANT = metal('c3c1b9')
PANEL = metal('e6e4de')
CHAMPAGNE = metal('cfc8b4')
SKY = glass('6f8f96')


def occupied(floor, bay, one_in=5):
    return (floor*37 + bay*bay*11 + bay*23 + floor*bay*7) % one_in == 0


def market(m):
    """The 1908 front: iron shopfronts, a giant order of 18 columns, attic."""
    w = m.wall(OUTLINE[0], OUTLINE[1])
    mid, g = w.length/2, MARKET

    def band(s, z, width, depth, h, tint=WHITE):
        w.box(s, g+z, width, depth, h, tint, out=depth/2)

    def pane(s, z, width, h, floor, bay, out=.14, frame=True):
        if m.detail and frame:
            w.panel(s, g+z-.22, width+.5, h+.44, WHITE, out-.07)
        w.panel(s, g+z, width, h, LAMP if occupied(floor, bay) else PANE, out)

    w.panel(mid, g+14.1, w.length-.4, 4.2, FIELD, .06)
    w.panel(mid, g+19, w.length-3, 12.3, FIELD, .06)
    w.panel(mid, g+32.4, w.length, 3.3, WHITE, .06)
    # Columns, from the centre outwards: one wide bay, two narrow, then seven.
    order = [2.9, 6.2] + [6.2+4.2*i for i in range(1, 8)]
    bays = [(0, 5.8)] + [(q*4.55, 3.3) for q in (-1, 1)]
    bays += [(q*(6.2+4.2*(i+.5)), 4.2) for i in range(7) for q in (-1, 1)]
    bays += [(q*38.7, 6.2) for q in (-1, 1)]

    # Shopfronts between the stone portal and the end pavilions.
    for q in (-1, 1):
        c = mid+q*21.1
        w.panel(mid+q*38.7, g, 6.5, 12.6, WHITE, .06)
        w.panel(c, g, 28.8, 12.5, IRON, .08)
        for i in range(7):
            s = mid+q*(6.75+4.1*(i+.5))
            for f, z, h in ((0, .5, 3.7), (1, 5.2, 1.9), (2, 8, 3.9)):
                w.panel(s, g+z, 3.55, h, LAMP if occupied(f, i+q*3+9, 4) else PANE, .17)
            if m.detail:
                w.box(s+2.05, g, .32, .4, 12.4, IRON, out=.2)
                for x in (-.6, .6):
                    w.panel(s+x, g+8, .1, 3.9, IRON, .22)
        if m.detail:
            band(c, 4.4, 28.8, .5, .45, IRON)
            band(c, 7.3, 28.8, .35, .4, IRON)

    # Tall entrance arch. The carriage-arch pavilions at the ends echo it.
    w.box(mid, g, 13, 1.1, 18.6, WHITE, out=.55)
    for s, width, h, out in ((mid, 7.6, 12.2, 1.2), (mid-38.7, 3.7, 8.4, .16), (mid+38.7, 3.7, 8.4, .16)):
        n = 10 if m.detail else 5
        if m.detail:
            w.arch(s, g, width+1.3, h+.65, CAPITAL, out-.04, n)
        w.arch(s, g, width, h, PANE, out+.05, n)
        w.panel(s, g, width*.8, h*.3, LAMP, out+.12)
        if m.detail:
            for x in (-.26, 0, .26):
                w.panel(s+x*width, g, .16, h*.78, IRON, out+.17)
            w.panel(s, g+h*.3, width, .4, IRON, out+.19)

    # Horizontal divisions are long, simple shadows visible from the street.
    band(mid, 12.6, w.length, .55, 1.3)
    band(mid, 18.2, w.length, .75, .8)
    band(mid, 31.2, w.length, .7, 1.2)
    band(mid, 35.7, w.length, .55, 1.3)
    band(mid, 37, w.length+.6, 1.9, .75)
    w.box(mid, g+37.75, w.length, .9, 2, WHITE, out=0)
    band(mid, 12.6, 13.6, 1.6, 1.5)
    band(mid, 18.1, 14.2, 2.3, .9)
    band(mid, 19, 13.4, 1.9, .22)
    if m.detail:
        w.box(mid, g+20.05, 13.4, .3, .25, WHITE, out=1.75)
        for i in range(15):
            w.box(mid+(i-7)*.93, g+19.2, .32, .22, .85, WHITE, out=1.75)
        for i in range(84):
            w.box(mid+(i-41.5), g+36.4, .42, .75, .6, WHITE, out=.9)
        for s, _ in bays:
            w.box(mid+s, g+37.75, .7, 1.2, 2.2, WHITE, out=0)

    # Engaged Corinthian order, deliberately without carved ornament.
    for off in order:
        for s in (mid-off, mid+off):
            if m.detail:
                x, y = w.xy(s, .55)
                w.box(s, g+19, 1.45, 1.3, .55, WHITE, out=.6)
                m.column(x, y, g+19.55, .6, 9.9, WHITE, 10, .52, cap=False)
                m.column(x, y, g+29.45, .55, 1.45, CAPITAL, 8, .88)
                w.box(s, g+30.9, 1.7, 1.45, .3, WHITE, out=.6)
            else:
                w.box(s, g+19, 1.1, 1, 12.2, WHITE, out=.5)
            w.box(s, g+32.4, .85, .45, 3.3, WHITE, out=.2)
    for q in (-1, 1):
        for off in (36.1, 41.1):
            w.box(mid+q*off, g+19, 1.45, .6, 12.2, WHITE, out=.3)
            w.box(mid+q*off, g, 1.6, .5, 12.6, WHITE, out=.25)
            w.box(mid+q*off, g+32.4, 1.4, .45, 3.3, WHITE, out=.2)

    for i, (off, width) in enumerate(bays):
        s, narrow = mid+off, width == 3.3
        end = width == 6.2
        ww = 1.15 if narrow else 1.95
        if i > 2:
            pane(s, 14.95, 1.7, 2.5, 3, i)
            pane(s, 19.75, ww, 2.05, 4, i)
        if i == 0:
            for k in range(5):
                w.panel(s+(k-2)*2.1, g+14.8, 1.35, 2.6, LAMP if occupied(3, k+31) else PANE, 1.2)
            for x in (-1.15, 1.15):
                pane(s+x, 27.45, 1.5, 2.2, 6, i+(x > 0)*29)
        else:
            pane(s, 27.45, ww, 2.2, 6, i)
        if narrow or end:
            pane(s, 22.9, ww, 2.5, 5, i)
            if m.detail:
                w.box(s, g+22.35, ww+1, .5, .3, WHITE, out=.25)
                a, b, c = (w.pt(s-ww/2-.6, g+25.7, .3), w.pt(s+ww/2+.6, g+25.7, .3), w.pt(s, g+26.7, .3))
                m.tri(a, b, c, WHITE)
        else:
            big = 3.1 if i == 0 else 1.95
            if m.detail:
                w.arch(s, g+22.4, big+1.15, 4.5 if i == 0 else 4.1, WHITE, .1, 8)
            w.arch(s, g+22.6, big, 3.75 if i == 0 else 3.4, LAMP if occupied(5, i) else PANE, .17, 8 if m.detail else 3)
        lights = 3 if i == 0 else 1 if narrow else 2
        for k in range(lights):
            pane(s+(k-(lights-1)/2)*1.6, 32.75, 1.1, 2.4, 7, i*3+k, frame=False)


def mission(m):
    """The 2006 store: a broad glass wall below a white panelled box."""
    w = m.wall(OUTLINE[12], OUTLINE[13])
    mid, g, n = w.length/2, MISSION, 20
    step = w.length/n
    w.panel(mid, g, w.length, 5.4, IRON, .06)
    w.panel(mid, g+5.4, w.length-.6, 20.8, curtain('6d8c9c'), .16)
    for i in range(n):
        w.panel(step*(i+.5), g+.5, step-1, 3.9, LAMP if occupied(1, i, 4) else PANE, .15)
    w.box(mid, g+26.2, w.length, .5, .4, IRON, out=.1)
    w.box(mid, DECK+.35, w.length+1.2, 2.4, .7, PANEL, out=-.45)
    if m.detail:
        for i in range(n+1):
            s = min(max(step*i, .3), w.length-.3)
            w.box(s, g, .65, .5, 5.4, IRON, out=.2)
            w.panel(s, g+5.4, .14, 20.8, PLANT, .22)
            w.panel(s, g+26.6, .15, 10.6, PLANT, .1)
        for k in range(12):
            w.box(mid, g+5.4+k*1.73, w.length-.6, .16, .16 if k % 3 else .4, PLANT, out=.24)
        for z in (30.2, 33.8):
            w.panel(mid, g+z, w.length, .15, PLANT, .12)


def offices(m):
    """Sparse estimated openings on the open side court, none on party walls."""
    for k, count in ((13, 7), (15, 7), (16, 8), (11, 5)):
        w = m.wall(OUTLINE[k], OUTLINE[k+1])
        for f, z in enumerate((25.8, 30.3)):
            for i in range(count):
                s = w.length*(i+.5)/count
                w.panel(s, z, w.length/count*.66, 2.3, LAMP if occupied(f+k, i) else PANE, .13)


def skylight(m, x0, x1, z0, z1):
    """A sloped glazed roof over the galleria, rising from z0 to z1."""
    y0, y1 = -16.5, -3.0
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    top = [z0, z1, z1, z0]
    pts = [((*a, DECK), (*b, DECK), (*b, zb), (*a, za))
           for (a, b), (za, zb) in zip(edges(ring), edges(top))]
    for face in pts:
        m.quad(*face, PANEL)
    m.quad(*[(*p, z) for p, z in zip(ring, top)], PANEL)
    def at(x, y):
        return (x, y, z0+(z1-z0)*(x-x0)/(x1-x0)+.14)
    n = max(2, round((x1-x0)/3.8)) if m.detail else 1
    for i in range(n):
        a = x0+(x1-x0)*i/n+.2
        b = x0+(x1-x0)*(i+1)/n-.2
        for lo, hi in ((y0+.5, -9.9), (-9.6, y1-.5)):
            m.quad(at(a, lo), at(b, lo), at(b, hi), at(a, hi), SKY)


def rotunda(m):
    x, y = DOME
    n = 48 if m.detail else 24
    m.column(x, y, MOAT, 15.5, SHELL[0][1]-MOAT, CHAMPAGNE, n, cap=False)
    m.lathe(x, y, SHELL[:3], CHAMPAGNE, n)
    m.lathe(x, y, SHELL[2:], SKY, n)
    # Lantern drum and shallow cap over the crown.
    m.lathe(x, y, [(4.3, 47.2), (4.3, 47.7), (3.5, 47.7)], CHAMPAGNE, n//2)
    m.lathe(x, y, [(3.5, 47.7), (3.5, 49.9)], SKY, n//2)
    m.lathe(x, y, [(3.9, 49.9), (3.9, 50.3), (2, 51.2), (0, 51.7)], CHAMPAGNE, n//2)

    def on(r, z, a, lift=.1):
        return (x+(r+lift)*cos(a), y+(r+lift)*sin(a), z+lift)
    for i in range(8):                       # eight broad ribs
        a = tau*(i+.5)/8
        for (r, z), (u, v) in zip(SHELL[2:], SHELL[3:]):
            m.beam(on(r, z, a), on(u, v, a), .3 if m.detail else .4, CHAMPAGNE, 4)
    if m.detail:
        for r, z in SHELL[3:5]:
            m.rail([on(r, z, tau*j/n, .02) for j in range(n)], .09, CHAMPAGNE, 3, True)
        for i in range(48):                  # fine glazing bars
            if i % 6 == 3:
                continue
            a = tau*i/48
            for (r, z), (u, v) in zip(SHELL[2:], SHELL[3:]):
                m.beam(on(r, z, a, .02), on(u, v, a, .02), .07, CHAMPAGNE, 3)
        for i in range(12):
            a = tau*i/12
            m.beam(on(3.5, 47.7, a, .05), on(3.5, 49.9, a, .05), .14, CHAMPAGNE, 4)
        m.rail([on(15.5, 38.6, tau*j/n, 0) for j in range(n)], .28, CHAMPAGNE, 4, True)


def rooftop(m):
    def block(x0, y0, x1, y1, z, top, tint=PLANT):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=ROOF, bottom=False)
    # Office floor along the side court. Its edge bows around the rotunda.
    reach = sqrt(20**2-13**2)
    a0, a1 = pi+atan2(13, reach), tau-atan2(13, reach)
    n = 12 if m.detail else 6
    arc = [(DOME[0]+20*cos(a0+(a1-a0)*i/n), DOME[1]+20*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    m.prism([(-36.7, -50.5), (4.65, -51.1), (53.55, -50.2), (62.5, -50.6), (62.5, -23), *arc[::-1],
             (-36.7, -23)], DECK, 42, PANEL, ROOF)
    for box in ((45.5, -46.5, 61.5, -35, 42, 47.8), (12, -49.3, 45.5, -44.5, 42, 46),
                (-30, -47, 1, -43, 42, 45.5), (-42.5, -65.8, -37.3, -51, DECK, 42.5),
                (53, -21.5, 59, -16.5, DECK, 41.3), (53, -3, 59, 10, DECK, 41.3),
                (-61, 43, -46, 56, DECK, 41.2), (-72, -55.5, -57.5, -41, DECK, 41),
                (-12, 48.5, .2, 62, DECK, 42.2), (-61, -.5, -47, 4, DECK, 41.1),
                (65.5, -50.5, 82.8, -41, DECK, 40.6), (65.5, 27.5, 82.8, 31.2, DECK, 40.8)):
        block(*box)
    if not m.detail:
        return
    for box in ((-55.5, -16.5, -50, -8, DECK, 42), (-22, 37, -9, 43.5, DECK, 41.6),
                (-10.5, 31.5, -5, 42, DECK, 43.2), (14, 25.5, 32, 28.5, DECK, 41.8),
                (35, 22.5, 47, 28, DECK, 41), (5, 20, 10, 25, DECK, 41),
                (9.5, -34, 13, -23.5, 42, 46),
                (-20, -34.5, -16.5, -28, 42, 47), (-10, -34, -4, -28, 42, 46.2),
                (54, -31, 61, -27, 42, 46), (66, 19, 82, 22, DECK, 40.8),
                (36, 15, 41, 19, DECK, 38.9), (-62, 20, -60.5, 45, DECK, 38.2),
                (68, 4, 72, 10, DECK, 39.4), (69, -30, 75, -25, DECK, 39)):
        block(*box)


def build(m):
    n = 48 if m.detail else 24
    m.sides(OUTLINE, -3, OUTLINE, DECK, PANEL)
    well = circle(*DOME, 20, n)
    m.cap(OUTLINE, DECK, ROOF, [well])
    m.sides(well[::-1], MOAT, well[::-1], DECK, PANEL)
    m.cap(well, MOAT, ROOF, [circle(*DOME, 15.5, n)])
    # Low parapet on the new building. The Market front has its own.
    for i, (a, b) in enumerate(edges(OUTLINE)):
        if i in (0, 12):
            continue
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .4, 1, PANEL, out=-.2)
    market(m)
    mission(m)
    offices(m)
    skylight(m, -36.8, 8.8, 41, 39.2)
    skylight(m, 48.5, 59, 39.6, 41.2)
    rotunda(m)
    rooftop(m)
