"""JW Marriott San Francisco Union Square, 500 Post Street. Metres. See source.json.

Local +x runs east along Post Street and +y runs uphill along Mason Street.
"""
from math import cos, hypot, pi, sin
from art import (Model, Wall, brick, glass, metal, pavers, rectangle,
                 warm, window)

W, E, S, N = -20.6, 20.7, -20.65, 20.2
R = 1.5                       # rounded brick corners
SOFFIT, STONE, BELT = 6.4, 9.15, 16.95
FLOOR, ROWS = 3.05, 16
TOP = BELT + FLOOR*ROWS       # 65.75, underside of the attic
PARAPET = 70.4

PLACE = {'name': 'JW Marriott San Francisco Union Square',
 'at': [-122.41047, 37.78832],
 'angle': 8.88,
 'group': 'building',
 'order': 120,
 'view': [0, 0, 36, 18.2, 52, 331],
 'detail': 54,
 'replace': [[[-20.74, -20.5], [21.28, -20.5], [21.23, 20.5], [-21.03, 20.5]]]}

BRICK = brick('ad7a62')
CREAM = 'ddd5c4'
TRIM = 'd3cab8'
SHADE = '37363a'
IRON = metal('2d2c30')
BLUE = metal('41429a')
ROOF = metal('b4b9b0')
DECK = metal('a3a597')
DARK = glass('2c3740')
ROOM = window('49535a')


def rounded(out=0, n=4):
    """Counterclockwise plan with four round corners, grown by `out`."""
    r, ring = R+out, []
    for x, y, a in ((E-R, S+R, -pi/2), (E-R, N-R, 0), (W+R, N-R, pi/2), (W+R, S+R, pi)):
        ring += [(x+r*cos(a+pi/2*i/n), y+r*sin(a+pi/2*i/n)) for i in range(n+1)]
    return ring


def pane(face, col, row):
    """About one occupied room in five, scattered the same way at both scales."""
    k = (face*7919+col*2713+row*1571+col*row*389+face*row*97) % 1009
    return ROOM if k % 100 < 21 else DARK


def half(w, h, n):
    return [(w*cos(pi*i/n), h*sin(pi*i/n)) for i in range(n+1)]


def recess(m, wall, s, z, width, tint):
    """One brick bay with a splayed, half-round reveal and a dark room behind."""
    lo, hi, x = z, z+FLOOR, width/2
    rise, spring = 1.88, z+.8
    if not m.detail:
        for (w, h, t, out) in ((1.72, 1.88, CREAM, .09), (1.24, 1.42, tint, .2)):
            p = [wall.pt(s+u, spring+v, out) for u, v in
                 ((-w, 0), (w, 0), (w*.72, h*.7), (0, h), (-w*.72, h*.7))]
            for i in (1, 2, 3):
                m.tri(p[0], p[i], p[i+1], t)
        wall.panel(s, z+.35, 1.6, .68, TRIM, .26)
        return
    n = 6
    outer = [wall.pt(s+u, spring+v) for u, v in half(1.72, rise, n)]
    inner = [wall.pt(s+u, spring+.12+v, -.85) for u, v in half(1.28, 1.45, n)]
    # Brick around the opening. The fan shares the reveal's own vertices.
    a, b = wall.pt(s-x, lo), wall.pt(s+x, lo)
    c, d = wall.pt(s+x, hi), wall.pt(s-x, hi)
    m.quad(a, b, outer[0], outer[-1], BRICK)
    m.tri(b, c, outer[0], BRICK)
    m.tri(d, a, outer[-1], BRICK)
    for i in range(n):
        m.tri(outer[i+1], outer[i], c if i < n/2 else d, BRICK)
        m.quad(outer[i], outer[i+1], inner[i+1], inner[i], CREAM)
    m.tri(c, d, outer[n//2], BRICK)
    m.quad(outer[-1], outer[0], inner[0], inner[-1], TRIM)
    for i in range(1, n):
        m.tri(inner[0], inner[i], inner[i+1], tint)
    m.box(*wall.xy(s, .0), z+.35, 1.6, .5, .68, TRIM, wall.angle, bottom=False)


def slab(wall, s0, s1, z, h, tint, out=0):
    wall.panel((s0+s1)/2, z, s1-s0, h, tint, out)


def tower(m):
    south = Wall(m, (W+R, S), (E-R, S))
    east = Wall(m, (E, S+R), (E, N-R))
    north = Wall(m, (E-R, N), (W+R, N))
    west = Wall(m, (W, N-R), (W, S+R))
    p = south.length/10
    post = [(p, i in (0, 3, 4, 5, 6, 9)) for i in range(10)]
    q = 4.45
    side = (east.length-7*q)/2
    mason = [(side, False)]+[(q, True)]*7+[(side, False)]
    for f, (wall, bays) in enumerate(((south, post), (east, mason))):
        s = 0
        for col, (width, arched) in enumerate(bays):
            mid = s+width/2
            if not (arched and m.detail):
                slab(wall, s, s+width, BELT, TOP-BELT, BRICK)
            for row in range(ROWS):
                z = BELT+row*FLOOR
                tint = pane(f, col, row)
                if arched:
                    recess(m, wall, mid, z, width, tint)
                elif f == 1:
                    wall.panel(mid, z+.55, 1.75, 2.1, CREAM, .09)
                    wall.panel(mid-.1, z+.72, 1.2, 1.7, tint, .2)
            if col:
                wall.panel(s, BELT, .2, TOP-BELT, TRIM, .11)
            s += width
        wall.panel(0, BELT, .2, TOP-BELT, TRIM, .11)
        wall.panel(wall.length, BELT, .2, TOP-BELT, TRIM, .11)
        for row in range(1, ROWS):
            slab(wall, 0, wall.length, BELT+row*FLOOR-.1, .2, TRIM, .14)
    # Lot-line elevations are plainer. Their window layout is an estimate.
    for f, wall, cols in ((2, north, 5), (3, west, 8)):
        slab(wall, 0, wall.length, 0, TOP, BRICK)
        for row in range(ROWS):
            for col in range(cols):
                s, z = wall.length*(col+.5)/cols, BELT+row*FLOOR
                if m.detail:
                    wall.panel(s, z+.6, 1.9, 1.95, CREAM, .09)
                wall.panel(s, z+.75, 1.5, 1.65, pane(f, col, row), .2)
        for row in range(1, ROWS, 1 if m.detail else 3):
            slab(wall, 0, wall.length, BELT+row*FLOOR-.1, .2, TRIM, .14)
    # Round corners, banded every second storey
    n = 4 if m.detail else 2
    ring = rounded(0, n)
    rim = rounded(.12, n)
    for c in range(4):
        k = c*(n+1)
        base = SOFFIT if c in (0, 3) else 0
        for i in range(k, k+n):
            m.quad((*ring[i], base), (*ring[i+1], base), (*ring[i+1], TOP), (*ring[i], TOP), BRICK)
            for row in range(2, ROWS, 2):
                z = BELT+row*FLOOR-.1
                m.quad((*rim[i], z), (*rim[i+1], z), (*rim[i+1], z+.2), (*rim[i], z+.2), TRIM)
    return south, east, n


def podium(m, south, east, n):
    for wall in (south, east):
        slab(wall, 0, wall.length, SOFFIT, BELT-SOFFIT, BRICK)
    band = rounded(.2, n)
    m.prism(band, SOFFIT, STONE, CREAM, cap=TRIM)
    m.prism(rounded(.2, n), BELT-.32, BELT+.06, CREAM, cap=TRIM, bottom=True)
    # Seven paired windows on each street, each pair under a cowled light
    for wall in (south, east):
        step = 4.4
        start = wall.length/2-3*step
        for g in range(7):
            s = start+g*step
            for d in (-1, 1):
                t = s+d*1.0
                if m.detail:
                    wall.arch(t, 9.3, 1.9, 4.25, CREAM, .12, 6)
                    wall.arch(t, 9.45, 1.2, 3.6, pane(4, g, d+2), .24, 6)
                else:
                    wall.panel(t, 9.3, 1.9, 4.0, CREAM, .12)
                    wall.panel(t, 9.45, 1.2, 3.4, pane(4, g, d+2), .24)
            a, b = wall.pt(s, 14.75, .1), wall.pt(s, 14.25, 1.5)
            m.beam(a, b, .46, CREAM, 8 if m.detail else 4)
            if m.detail:
                tip = [wall.pt(s+.36*cos(pi*i/4), 14.24+.34*sin(pi*i/4), 1.56+.12*sin(pi*i/4))
                       for i in range(8)]
                for i in range(1, 7):
                    m.tri(tip[0], tip[i], tip[i+1], warm('40362c'))
                for d in (-1, 1):
                    arc = [wall.pt(s+d*u, v, .5) for u, v in
                           ((2.15, 9.6), (2.15, 13.7), (1.6, 14.9), (.35, 15.75))]
                    m.rail(arc, .06, IRON, 3)
        rail = [wall.pt(start-3.6, 10.5, 1.05), wall.pt(start+6*step+3.6, 10.5, 1.05)]
        m.beam(*rail, .11, IRON, 4)
        if m.detail:
            for x, y, z in rail:
                m.ellipsoid(x, y, z, .24, .24, .24, IRON, 6, 4)


def street(m):
    """Open colonnade on both streets with the lobby and drive court behind."""
    core = [(W+.4, -15.2), (12.6, -15.2), (12.6, 14.6), (E, 14.6), (E, N-R)]
    dark = brick('7a4b3b')
    for a, b in zip(core, core[1:]):
        slab(Wall(m, a, b), 0, hypot(b[0]-a[0], b[1]-a[1]), 0, SOFFIT, dark)
    slab(Wall(m, (W, S+R), (W+.4, -15.2)), 0, 3.97, 0, SOFFIT, dark)
    # The underside of the podium
    for x0, x1, y0, y1 in ((W+.3, E-.1, S+.1, -15.2), (12.6, E-.1, -15.2, 14.6)):
        m.quad((x0, y0, SOFFIT), (x0, y1, SOFFIT), (x1, y1, SOFFIT), (x1, y0, SOFFIT), 'c9c2b4')
    front = Wall(m, core[0], core[1])
    court = Wall(m, core[1], core[2])
    for wall, spots in ((front, (5.4, 15.0, 24.6)), (court, (5.0, 14.6, 23.4))):
        for i, s in enumerate(spots):
            k = 8 if m.detail else 4
            wall.arch(s, .3, 5.0, 5.3, CREAM, .14, k)
            wall.arch(s, .3, 3.9, 4.6, warm('5b4a3a') if i != 1 else DARK, .3, k)
    # Garage opening at the uphill end of Mason Street
    Wall(m, (E, 14.6), (E, N-R)).panel(2.1, 1.1, 3.1, 3.4, SHADE, .12)
    k = 12 if m.detail else 6
    spots = [(x, -19.5) for x in (-19.3, -9.7, 0, 9.7, 19.55)]
    spots += [(19.55, y) for y in (-10.7, -2.5, 5.7, 13.6)]
    for x, y in spots:
        m.column(x, y, 0, .92, SOFFIT, 'd6d2c5', k, cap=False)
        if m.detail:
            m.column(x, y, 5.3, 1.02, .28, CREAM, k)
    with m.drape():
        m.cap([(W+.4, S), (E, S), (E, 14.6), (12.6, 14.6), (12.6, -15.2), (W+.4, -15.2)],
              .07, pavers('a5705c'))
    for x in (-14.5, -4.8, 4.9, 14.5):
        m.light(x, -18, 5.6, 6, 'ffcf98')
    for y in (-6.6, 1.6, 9.6):
        m.light(17, y, 5.6, 6, 'ffcf98')


def canopy(m, wall, s, width, reach):
    """A quarter-barrel of glass on a painted frame."""
    lo, hi = 3.55, 6.1
    n = 5 if m.detail else 2
    arc = [(.25+(reach-.25)*cos(pi/2*i/n), lo+(hi-lo)*sin(pi/2*i/n)) for i in range(n+1)]
    pale = glass('6f9c9b')
    a, b = s-width/2, s+width/2
    for (o, z), (u, v) in zip(arc, arc[1:]):
        m.quad(wall.pt(a, z, o), wall.pt(b, z, o), wall.pt(b, v, u), wall.pt(a, v, u), pale)
    wall.box(s, lo-.45, width+.2, .22, .5, BLUE, reach)
    for t in (a, b):
        wall.box(t, lo-.45, .2, reach, .5, BLUE, reach/2)
    ribs = 4 if m.detail else 1
    for i in range(ribs+1):
        m.rail([wall.pt(a+width*i/ribs, z, o) for o, z in arc], .09 if i % ribs else .15,
               BLUE, 4 if m.detail else 3)
    if m.detail:
        for t in (a, b):
            hub = wall.pt(t, lo, .3)
            for i in range(n):
                p, q = (wall.pt(t, z, o) for o, z in arc[i:i+2])
                m.tri(hub, p, q, pale)
                if i:
                    m.beam(hub, p, .05, BLUE, 3)
        # Blank hanging sign panel
        wall.box(b-.35, 2.6, .12, 1.9, .42, metal('8d959b'), reach*.5)


def crown(m, n):
    ledge = rounded(.3, n)
    out = rounded(.5, n)
    inner = rounded(.12, n)
    m.prism(ledge, TOP, TOP+.45, CREAM, cap=TRIM, bottom=True)
    m.prism(rounded(-.5, n), TOP+.4, 67.45, SHADE, cap=False)
    for wall, c in ((Wall(m, (W+R, S), (E-R, S)), 9), (Wall(m, (E, S+R), (E, N-R)), 9),
                    (Wall(m, (E-R, N), (W+R, N)), 9), (Wall(m, (W, N-R), (W, S+R)), 9)):
        for i in range(c+1):
            if m.detail:
                wall.box(wall.length*i/c, TOP+.45, .4, .85, 1.27, CREAM, -.12)
            else:
                wall.panel(wall.length*i/c, TOP+.45, .4, 1.27, CREAM, .3)
    m.sides(out, 67.4, out, PARAPET, CREAM)
    m.cap(out, PARAPET, CREAM, [inner[::-1]])
    m.sides(inner[::-1], 69.2, inner[::-1], PARAPET, TRIM)
    # Underside of the overhanging parapet
    back = rounded(-.5, n)
    for i in range(len(out)):
        j = (i+1) % len(out)
        m.quad((*out[j], 67.4), (*out[i], 67.4), (*back[i], 67.4), (*back[j], 67.4), TRIM)


def roof(m, n):
    base = [(-20.5, -20.4), (20.0, -20.4), (20.0, 19.0), (-20.5, 19.0)]
    rise = 12.8
    top = [(-20.5+rise, -20.4+rise), (20-rise, -20.4+rise), (20-rise, 19-rise), (-20.5+rise, 19-rise)]
    z0, z1 = 69.4, 69.4+rise/2
    m.cap(rounded(.12, n), 69.2, DECK, [base[::-1]])
    for i in (0, 2, 3):
        j = (i+1) % 4
        m.quad((*base[i], z0), (*base[j], z0), (*top[j], z1), (*top[i], z1), ROOF)
    # The east slope has a sunken service terrace cut into it.
    x0, x1, y0, y1 = 13.0, 18.4, -8.9, -4.5
    pit = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    tmp = Model(m.detail)
    tmp.cap([base[1], base[2], top[2], top[1]], 0, ROOF, [pit[::-1]])
    slope = lambda x: z0+(20-x)/2
    for a, b, c, color in tmp.faces:
        m.faces.append((*[(x, y, slope(x)) for x, y, _ in (a, b, c)], color))
    m.cap(pit, 66.2, metal('8f7a6b'))
    for (a, b), (c, d) in zip(pit[::-1], pit[::-1][1:]+pit[-1:]):
        m.quad((a, b, 66.2), (c, d, 66.2), (c, d, slope(c)), (a, b, slope(a)), DECK)
    m.box(14.6, -6.7, 66.2, 1.9, 2.6, 1.7, metal('7e8587'), bottom=False)
    m.cap(top, z1, ROOF)
    # Four sloping skylights sit in the corners of the raised cross.
    for x, y in ((-6.1, -6.1), (5.5, -6.1), (-6.1, 5.0), (5.5, 5.0)):
        m.box(x, y, z1, 2.6, 2.2, .22, glass('68828e'), bottom=False)
    a, b, c, d = -4.5, 3.9, -11.9, 10.9
    e, f, g, h = -11.5, 10.9, -4.75, 3.9
    cross = [(a, c), (b, c), (b, g), (f, g), (f, h), (b, h), (b, d), (a, d),
             (a, h), (e, h), (e, g), (a, g)]
    m.prism(cross, 71.6, 76.85, 'c3c1b3', cap=DECK)
    peak = (-.3, -.45, 77.7)
    eave = rectangle(-.3, -.45, 6.2, 6.2)
    for p, q in zip(eave, eave[1:]+eave[:1]):
        m.tri((*p, 76.95), (*q, 76.95), peak, glass('5f7a84'))
    if m.detail:
        m.edge(cross, 76.87, .13, TRIM, 4)
        for p in eave:
            m.beam((*p, 76.98), peak, .07, TRIM, 3)
    # Lift and plant block against the north parapet
    m.box(-.5, 16.6, 69.2, 9, 7.2, 7.65, 'c3c1b3', top=DECK, bottom=False)
    m.box(-.2, 16.6, 76.85, 2.4, 2, .5, metal('9da29e'), bottom=False)
    for x, w in ((-11.25, 6.3), (10.75, 5.5)):
        m.box(x, 19.35, 69.2, w, .6, .12, SHADE, bottom=False)
    for x, y, w, d, u in ((-15.8, 13.6, 2.4, 1.6, 1.3), (-17.2, 8.6, 1.1, .9, 1.0),
                          (-17.2, 5.6, 1.1, .9, 1.0)):
        m.box(x, y, 70.6, w, d, u+.6, metal('9aa19f'), bottom=False)
    if m.detail:
        for y in (12.2, 14.8, 17.4):
            m.column(2.4, y+1.0, 76.85, .42, .3, metal('6d7374'), 8)


def build(m):
    south, east, n = tower(m)
    podium(m, south, east, n)
    street(m)
    post = Wall(m, (W, S), (E, S))
    mason = Wall(m, (E, S), (E, N))
    for x in (-14.5, -4.85, 4.85, 14.6):
        canopy(m, post, x-W, 8.5, 3.0)
    for y in (-14.8, -6.55):
        canopy(m, mason, y-S, 6.3, 2.5)
    crown(m, n)
    roof(m, n)
