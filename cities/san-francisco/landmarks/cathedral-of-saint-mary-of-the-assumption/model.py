"""Cathedral of Saint Mary of the Assumption. Local measurements in metres. See source.json.

Eight hyperbolic paraboloids turn a square into a cross over a low square
church. North (+Y) is the Geary Boulevard plaza. Heights are laser returns
above the map's ground at the centre of the building.
"""
from math import cos, sin, pi
from art import glass, metal, window, glow, brass, pavers

PLACE = {'name': 'Cathedral of Saint Mary of the Assumption',
 'at': [-122.42536804, 37.78423887],
 'angle': 9.187,
 'group': 'attraction',
 'order': 28,
 'view': [0, 12, 27, 17.2, 58, 212],
 'detail': 54,
 'replace': [[[37.37, -38.12], [38.25, -9.84], [65.51, -9.82], [65.38, 8.63], [38.24, 8.79],
              [38.4, 38.61], [-39.62, 38.61], [-39.75, 8.76], [-65.51, 8.73], [-65.33, -9.6],
              [-38.78, -8.35], [-38.8, -37.82]],
             # The raised entrance plaza, surveyed as a separate block.
             [-0.6, 67.4, 24, 40]]}

CX, CY = -.3, -.7       # centre of the cupola and roof
DECK = 5.45             # plaza and church floor
SOFFIT, PARAPET = 16.95, 18.55
TOP = 64.85             # ridge of the cross
WALL = 35.1             # projecting travertine

SHELL = 'ebe7de'
STONE = 'd9d0c1'
SHADE = 'b9ae9d'
ROOF = 'dedad1'
BRICK = 'b9806c'
PALE = 'd8cfc0'
BRONZE = metal('4b463f')
PANE = glass('35434c')
STAINED = ('2e4a6b', '34506a', '3d4a6e', '5a4a55', '2f5a62')


def side(m, i):
    """Local axes of one facade. a runs outward, b along the wall."""
    t = pi*i/2
    c, s = round(cos(t)), round(sin(t))

    def at(a, b, z):
        return (CX+a*c-b*s, CY+a*s+b*c, z)

    def box(a, b, z, depth, width, h, tint, **k):
        x, y, _ = at(a, b, 0)
        m.box(x, y, z, *((depth, width) if c else (width, depth)), h, tint, **k)

    def face(a, b1, b2, z1, z2, tint):
        m.quad(at(a, b1, z1), at(a, b2, z1), at(a, b2, z2), at(a, b1, z2), tint)
    return at, box, face


def cupola(m, at, face, i):
    half, inset, low, high = 19, 1.5, 18.43, 63.93
    run = half-inset

    def shell(s, t, sign, out=0):
        return at(half-run*s*t+out, sign*(inset+run*s*(1-t)+out*s), low+(high-low)*t)
    rows, cols = (18, 14) if m.detail else (6, 5)
    for sign in (-1, 1):
        for j in range(rows):
            t, u = .055+.945*j/rows, .055+.945*(j+1)/rows
            for k in range(cols):
                p = [shell(k/cols, t, sign), shell((k+1)/cols, t, sign),
                     shell((k+1)/cols, u, sign), shell(k/cols, u, sign)]
                m.quad(*(p if sign > 0 else p[::-1]), SHELL)
        if m.detail:
            # Travertine joints follow the straight rulings of each shell.
            for k in range(1, 7):
                m.wire(shell(k/7, .08, sign, .05), shell(k/7, .985, sign, .05), .028, 'bdb6a9')
            for j in range(1, 14):
                m.wire(shell(0, j/14, sign, .05), shell(1, j/14, sign, .05), .028, 'bdb6a9')

        # The two stone lips of a cross arm hold a full-height glazed slot.
        def flat(points):
            q = [at(a, sign*b, z) for a, b, z in points]
            q = q if sign > 0 else q[::-1]
            for n in range(1, len(q)-1):
                m.tri(q[0], q[n], q[n+1], SHELL)
        tip, shoulder = 20.25, TOP-2.1
        flat([(tip, .85, 19), (tip, 1.95, 19), (tip, 1.95, shoulder), (tip, 1.25, TOP), (tip, .85, TOP)])
        flat([(tip, 1.95, 19), (17.2, 1.95, 19), (17.2, 1.95, shoulder), (tip, 1.95, shoulder)])
        flat([(tip, 1.95, shoulder), (1.95, 1.95, shoulder), (1.25, 1.25, TOP), (tip, 1.25, TOP)])
        flat([(tip, .6, TOP), (tip, 1.25, TOP), (1.25, 1.25, TOP), (.6, .6, TOP)])
        flat([(tip, .85, TOP), (19.55, .85, TOP), (19.55, .85, 19), (tip, .85, 19)])
    # Glass on the end of the arm and in the roof between the lips.
    if m.detail:
        n = 15
        for j in range(n):
            z, h = 19+(TOP-.3-19)*j/n, (TOP-.3-19)/n
            face(19.6, -.85, .85, z, z+h-.16, glow(STAINED[(j*3+i*2) % 5]))
            face(19.68, -.85, .85, z+h-.16, z+h, BRONZE)
    else:
        face(19.6, -.85, .85, 19, TOP-.3, glow('38506a'))
    face(tip, -.85, .85, TOP-.3, TOP, SHELL)
    m.quad(at(.6, -.6, TOP), at(tip, -.6, TOP), at(tip, .6, TOP), at(.6, .6, TOP), '8f918f')


def roof(m, at, box):
    def ring(a1, z1, a2, z2, tint):
        m.quad(at(a1, -a1, z1), at(a1, a1, z1), at(a2, a2, z2), at(a2, -a2, z2), tint)
    out = 36.2
    ring(32.1, 17.75, 17.6, 22.7, ROOF)
    ring(out-.45, 17.7, 32.1, 17.75, 'cbc6bb')
    ring(out, SOFFIT, out, PARAPET, STONE)
    ring(out, PARAPET, out-.45, PARAPET, SHELL)
    m.quad(at(out-.45, out-.45, 17.7), at(out-.45, .45-out, 17.7),
           at(out-.45, .45-out, PARAPET), at(out-.45, out-.45, PARAPET), STONE)
    ring(32.9, SOFFIT, out, SOFFIT, SHADE)
    if m.detail:
        for b in (-11, 12):
            box(33.7, b, 17.7, 1.1, 1.7, .75, 'c5c1b8')


def facade(m, at, box, face, i):
    h = SOFFIT-DECK
    # Dark corner rooms between the solid walls, glazed on both faces.
    for sign in (-1, 1):
        b1, b2 = sorted((sign*20, sign*33.4))
        face(33.4, b1, b2, DECK, SOFFIT, PANE)
        box(33.6, sign*17.05, DECK, 3, 5.9, h, STONE, top=False, bottom=False)
        b1, b2 = sorted((sign*3.5, sign*14.1))
        face(33.9, b1, b2, DECK, SOFFIT, STONE)
        box(34.2, sign*3.05, DECK, 1.8, .9, h, SHELL, top=False, bottom=False)
        if m.detail:
            for k in range(1, 7):
                box(33.45, sign*(20+13.4*k/6.02), DECK, .3, .2, h, BRONZE, top=False, bottom=False)
            for z in (1.25, 4.3):
                box(33.45, sign*26.7, DECK+z, .24, 13.4, .2, BRONZE)
            # Recessed joints frame three columns of stone panels.
            for k in range(4):
                b = sign*(4.1+3.2*k)
                face(33.94, b-.11, b+.11, DECK, SOFFIT, SHADE)
            for k in range(1, 7):
                z = DECK+h*k/7
                face(33.95, b1, b2, z-.1, z+.1, SHADE)
                b3, b4 = sorted((sign*14.1, sign*20))
                face(35.14, b3, b4, z-.06, z+.06, SHADE)
    # The recessed bronze entrance.
    face(33.1, -2.6, 2.6, DECK, SOFFIT, glass('2c3033'))
    if m.detail:
        for b in (-1.3, 0, 1.3):
            box(33.15, b, DECK, .16, .13, h, BRONZE, top=False, bottom=False)
        for z in (2.7, 5.6, 8.5):
            box(33.15, 0, DECK+z, .16, 5.2, .16, BRONZE)
    # A few low lights in the entrance and corner rooms, alike at both distances.
    for b, z, w, t in ((-.65, .1, 1.1, 2.5), (.65, .1, 1.1, 2.5)):
        face(33.2, b-w/2, b+w/2, DECK+z, DECK+z+t, window('57483a'))
    for k in ((1, 4), (2, 5), (0, 3), (2, 4))[i]:
        sign = 1 if k % 2 else -1
        b = sign*(20+13.4*(k+.5)/6.02)
        face(33.46, b-.85, b+.85, DECK+1.6, DECK+4.2, window('57483a'))


def pattern(m, x, y, w, d, nx, ny):
    """Red paving with a pale lattice of diamonds, drawn from simple squares."""
    m.box(x, y, DECK, w, d, .04, pavers(BRICK), bottom=False)
    if not m.detail:
        return
    dx, dy = w/nx, d/ny

    def diamond(px, py, k, z, tint):
        m.quad((px, py-dy*k, z), (px+dx*k, py, z), (px, py+dy*k, z), (px-dx*k, py, z), tint)
    for i in range(nx):
        for j in range(ny):
            px, py = x-w/2+dx*(i+.5), y-d/2+dy*(j+.5)
            diamond(px, py, .46, DECK+.08, PALE)
            diamond(px, py, .32, DECK+.12, BRICK)
            diamond(px, py, .13, DECK+.16, PALE)


def deck(m, x, y, w, d, low):
    """A slab that shades the garage wall underneath."""
    m.box(x, y, low, w-1.4, d-1.4, DECK-.9-low, SHADE, top=False, bottom=False)
    m.box(x, y, DECK-.9, w, d, .9, STONE, top=PALE)


def parapet(m, x, y, w, d):
    m.box(x, y, DECK, w, d, .85, STONE, top=SHELL, bottom=False)


def grounds(m):
    # Main plaza. The church stands at the same level on its own base.
    m.box(CX, CY, -4, 71.2, 71.2, DECK+4, STONE, top=PALE, bottom=False)
    deck(m, -.45, 65.9, 40.2, 61.6, -.5)
    pattern(m, -.45, 66.5, 22, 54, 4, 9)
    for s in (-1, 1):
        x = -.45+s*19.8
        parapet(m, x, 49.0, .6, 25.4)
        parapet(m, x, 81.9, .6, 29.6)
        # A cross stair to the car park on either side.
        deck(m, -.45+s*21.9, 64.4, 3.8, 5.4, 0)
        steps = 9 if m.detail else 4
        for k in range(steps):
            top = DECK-(DECK-2.4)*(k+1)/(steps+1)
            m.box(-.45+s*(23.8+4*(k+.5)/steps), 64.4, 0, 4/steps, 3.4, top, PALE, bottom=False)
        if m.detail:
            for y in (61.95, 66.85):
                parapet(m, -.45+s*21.9, y, 3.8, .5)
    # The last steps meet the coarser map grade at Geary.
    for k in range(3):
        m.box(-.45, 97.05+.7*k, 2, 40.2, .7, DECK-2-.33*(k+1), PALE, bottom=False)

    # Gough Street and Starr King entrances, on bridges of their own.
    for s in (-1, 1):
        deck(m, s*47.6-.3, -.4, 25.4, 18.8, -2)
        m.box(s*36.6-.3, -.4, DECK-.9, 5, 27.6, .9, STONE, top=PALE)
        pattern(m, s*49.5-.3, -.4, 16, 10.6, 4, 2)
        for y in (-9.5, 8.7):
            parapet(m, s*49.4-.3, y, 21.8, .6)
        steps = 13 if m.detail else 5
        for k in range(steps):
            top = DECK-(DECK-.9)*(k+1)/(steps+1)
            m.box(s*(60.3+7.4*(k+.5)/steps)-.3, -.4, -2, 7.4/steps, 18.8, top+2, PALE, bottom=False)

    # Globe lamps on the plaza, as clusters from a distance.
    for s in (-1, 1):
        for y in (42.5, 60, 78, 92):
            x = -.45+s*15.5
            m.light(x, y, DECK+3.9, 6, 'ffd6a0', True)
            if m.detail:
                m.column(x, y, DECK, .09, 3.7, BRONZE, 5)
                m.box(x, y, DECK+3.55, 1.1, .08, .08, BRONZE)
                for q in (-.5, .5):
                    m.ellipsoid(x+q, y, DECK+3.85, .21, .21, .21, window('f3eee2'), 6, 4)


def build(m):
    grounds(m)
    for i in range(4):
        at, box, face = side(m, i)
        cupola(m, at, face, i)
        roof(m, at, box)
        facade(m, at, box, face, i)
    # The gilded cross faces the plaza.
    gold = brass('d2b36a')
    m.box(CX, CY, TOP-.05, .5, .42, 80.7-TOP, gold, bottom=False)
    m.box(CX, CY, 77.6, 4.5, .42, .5, gold)
