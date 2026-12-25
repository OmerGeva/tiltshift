"""Robert Dollar Building, 311 California Street. Original stylized geometry.

Local metres. +X runs along California Street toward Battery, +Y toward
California. The DataSF footprint sets the plan, USGS returns set the heights.
"""
from math import cos, pi, sin
from art import ashlar, brass, glass, metal, warm, window

W, E, S, N = -16.6, 15.9, -15., 12.2      # property lines
NOTCH, SETBACK = -13.75, -2.1             # upper floors step back at southwest
WELL_W, WELL_E, WELL_N = -4.4, 1.94, -2.75
BASE, DECK, TOP = 9.95, 38.9, 42.6
SHAFT, ATTIC, FLOOR = 13.7, 35., 3.55

PLACE = dict(name='Robert Dollar Building', at=[-122.4001989, 37.7929629], angle=8.726,
             group='building', view=[0, 0, 23, 18.95, 45, 208], detail=54,
             replace=[[(W, S), (E, S), (E, N), (W, N)]])

STONE = ashlar('d2c7b3')
CREAM = 'd6ccb9'
LIGHT = 'e0d7c5'
SHADE = 'a99d89'
DARK = '7d7264'
STUCCO = 'cdbb9f'
BRONZE = metal('4a4340')
PANE = glass('34434c')
SHOP = glass('28333b')
ROOF = 'bdb8ac'
WHITE = 'd9d8d2'


def room(face, floor, bay, part):
    """A fixed scatter of occupied rooms, shared by both detail levels."""
    n = (face*83 + floor*47 + bay*29 + (floor*bay)*13 + part*5) % 31
    return warm('918770') if n in (3, 17) else window('81909a') if n in (8, 22, 27) else PANE


def street_front(m, wall, lines, lights, face):
    """Two-storey order, one transitional floor, six shaft floors, arched attic.
    lines gives the (start, end) of each pier along the property line."""
    L = wall.length

    def pier(a, b, z, top, out, tint, depth=.55):
        m.box(*wall.xy((a+b)/2, out-depth/2), z, b-a, depth, top-z, tint, wall.angle,
              top=None if m.detail else False, bottom=m.detail)

    def band(z, h, out, tint, top=None):
        # Extends past the corner so the two street cornices meet.
        a, b = (-out if face == 0 else 0), (L if face == 0 else L+out)
        wall.box((a+b)/2, z, b-a, out+.45, h, tint, (out-.45)/2, top)

    for a, b in lines:
        pier(a, b, 0, 8.45, .0, CREAM)
        pier(a, b, BASE, ATTIC, .0, STONE)
        pier(a, b, ATTIC+.6, 39.95, .0, CREAM)
        pier(a-.12, b+.12, 7.45, 8.4, .16, LIGHT, .5)          # capital block
        if m.detail:
            pier(a-.08, b+.08, 0, .7, .13, SHADE, .3)
            pier(a-.16, b+.16, 8.18, 8.4, .27, LIGHT, .4)
            pier(a-.06, b+.06, 7.2, 7.36, .12, SHADE, .3)
            pier(a, b, 13.0, 13.35, .16, LIGHT, .3)
            pier(a-.05, b+.05, 34.2, 35.0, .24, DARK, .4)
            pier(a-.05, b+.05, 39.3, 39.9, .2, SHADE, .35)
            for s in (a+.18, b-.18):                            # slim shafts
                wall.panel(s, .8, .1, 6.4, LIGHT, .04)
                wall.panel(s, ATTIC+.7, .13, 3.6, LIGHT, .04)
    band(8.4, .75, .06, CREAM)
    band(9.15, .32, .3, DARK if m.detail else SHADE)
    band(9.47, .48, .9, LIGHT)
    band(13.38, .32, .35, SHADE)
    band(ATTIC, .58, .5, DARK)
    band(39.9, .62, .14, SHADE)
    band(40.52, .4, .42, CREAM)
    band(TOP-.22, .22, .12, SHADE)

    if m.detail:
        n = round(L/1.16)
        for i in range(n):
            s = L*(i+.5)/n
            wall.panel(s, 9.2, .42, .2, SHADE, .32)
            wall.panel(s, 40., .55, .38, DARK, .17)

    for bay, ((_, a), (b, _)) in enumerate(zip(lines, lines[1:])):
        w, c = b-a, (a+b)/2
        entrance = face == 0 and bay == 3

        # Tall bronze storefronts with a mezzanine band.
        if entrance:
            wall.panel(c, 6.05, w, 2.35, SHOP, -.4)
            wall.box(c, 5.75, w, .55, .3, LIGHT, -.2)
            door, spring, crown = w*.74, 3.75, 4.85
            wall.panel(c, .15, door, 3.6, warm('b38342'), -.4)
            steps = 8 if m.detail else 4
            for i in range(steps):
                t, u = pi*i/steps, pi*(i+1)/steps
                p, q = c-cos(t)*door/2, c-cos(u)*door/2
                y, v = spring+sin(t)*(crown-spring), spring+sin(u)*(crown-spring)
                m.quad(wall.pt(p, spring, -.4), wall.pt(q, spring, -.4),
                       wall.pt(q, v, -.4), wall.pt(p, y, -.4), warm('a27a45'))
                m.quad(wall.pt(p, y, -.12), wall.pt(q, v, -.12),
                       wall.pt(q, 5.75, -.12), wall.pt(p, 5.75, -.12), CREAM)
                if m.detail:
                    m.beam(wall.pt(p, y, -.05), wall.pt(q, v, -.05), .1, LIGHT, 4)
            side = (w-door)/2
            for s in (a+side/2, b-side/2):
                wall.box(s, 0, side, .3, spring, CREAM, -.27)
            if m.detail:
                wall.panel(c, .2, door*.62, 2.45, brass('8a6839'), -.33)
                wall.panel(c, .3, door*.5, 2.2, warm('9e7140'), -.3)
                for i in range(7):
                    wall.box(a+w*(i+.5)/7, 5.0, .1, .1, .7, LIGHT, -.08)
                m.light(*wall.pt(c, 3.6, .4), 4, 'ffc27a')
        else:
            shop = window('6f7b80') if (bay*2+face) % 5 == 1 else SHOP
            wall.panel(c, .55, w, 3.55, shop, -.4)
            wall.panel(c, 4.1, w, 1.45, BRONZE, -.4)
            wall.panel(c, 5.55, w, 2.85, room(face, 1, bay, 0), -.4)
            if m.detail:
                wall.box(c, .0, w, .3, .55, BRONZE, -.25)
                for z in (2.75, 4.05, 5.5, 6.25):
                    wall.box(c, z, w, .14, .13, BRONZE, -.32)
                wall.box(c, 5.6, .11, .12, .65, BRONZE, -.33)
                wall.box(c, .55, .1, .12, 2.2, BRONZE, -.33)

        # Paired windows on California, triple windows on Battery.
        mull = .34
        part = (w-(lights-1)*mull)/lights
        for f in range(7):
            z = BASE if f == 0 else SHAFT+(f-1)*FLOOR
            sill, h = (.35, 2.95) if f == 0 else (1.02, 2.32)
            if f:
                wall.panel(c, z, w, sill, STONE, -.22)
                if m.detail:
                    wall.box(c, z+sill-.13, w, .3, .13, LIGHT, -.12)
            for j in range(lights):
                s = a+part/2+j*(part+mull)
                wall.panel(s, z+sill, part, h, room(face, f+2, bay, j), -.4)
                if m.detail:
                    wall.panel(s, z+sill+h*.7, part, .09, BRONZE, -.37)
                    wall.panel(s, z+sill, .08, h*.7, BRONZE, -.37)
                    if f:                                       # roundel relief
                        for r, tint, out in ((.27, SHADE, -.19), (.17, LIGHT, -.16)):
                            pts = [wall.pt(s+r*cos(pi*k/3), z+.46+r*sin(pi*k/3), out) for k in range(6)]
                            for k in range(1, 5):
                                m.tri(pts[0], pts[k], pts[k+1], tint)
            for j in range(lights-1):
                s = a+part+mull/2+j*(part+mull)
                if m.detail:
                    wall.box(s, z, mull, .3, FLOOR if f else 3.4, LIGHT, -.22)
                elif not f:
                    wall.panel(s, z, mull, ATTIC-z, LIGHT, -.18)

        # A shallow arch heads each group in the attic.
        base, spring, crown = ATTIC+.95, 38.35, 39.55
        for j in range(lights):
            s = a+part/2+j*(part+mull)
            wall.panel(s, base, part, 3.55, room(face, 10, bay, j), -.4)
            if m.detail:
                wall.panel(s, base+1.75, part, .09, BRONZE, -.37)
        for j in range(lights-1):
            s = a+part+mull/2+j*(part+mull)
            if m.detail:
                wall.box(s, base-.35, mull, .2, 3.9, LIGHT, -.3)
            else:
                wall.panel(s, base-.35, mull, 3.9, LIGHT, -.25)
        steps = 10 if m.detail else 4
        for i in range(steps):
            t, u = pi*i/steps, pi*(i+1)/steps
            p, q = c-cos(t)*w/2, c-cos(u)*w/2
            y, v = spring+sin(t)*(crown-spring), spring+sin(u)*(crown-spring)
            m.quad(wall.pt(p, y, -.03), wall.pt(q, v, -.03),
                   wall.pt(q, 39.95, -.03), wall.pt(p, 39.95, -.03), CREAM)
            if m.detail:
                m.quad(wall.pt(p, y, -.42), wall.pt(q, v, -.42),
                       wall.pt(q, v, -.03), wall.pt(p, y, -.03), SHADE)


def plain_windows(m, wall, count, floors, face, z0, margin=.8, width=1.35, step=FLOOR):
    """Punched openings on the stucco courtyard and party walls."""
    for f in range(floors):
        z = z0+f*step
        for j in range(count):
            s = margin+(wall.length-2*margin)*(j+.5)/count
            tint = room(face, f+2, j, 1)
            if tint == PANE and not m.detail and face in (4, 5, 6):
                continue                                       # dark light well
            wall.panel(s, z, width, 2.05, tint, .05)
            if m.detail:
                wall.box(s, z-.14, width+.24, .22, .14, LIGHT, .06)
                wall.panel(s, z+1.35, width, .08, BRONZE, .08)
                wall.panel(s, z, .07, 1.35, BRONZE, .08)


def flag(m, x, y, z, colors):
    """A small hanging cloth, readable from both sides."""
    dx, dy = -.985, -.17
    n = len(colors)
    for i, tint in enumerate(colors):
        z1, z2 = z-1.45*i/n, z-1.45*(i+1)/n
        a, b = (x, y, z2), (x+2.35*dx, y+2.35*dy, z2-.35)
        c, d = (x+2.35*dx, y+2.35*dy, z1-.35), (x, y, z1)
        m.quad(a, b, c, d, tint)
        m.quad(d, c, b, a, tint)


def build(m):
    inset = .4
    e, n = E-inset, N-inset

    # Structural shell. Street faces sit behind their terracotta piers.
    m.prism([(W, S), (e, S), (e, n), (W, n)], -1, BASE, STUCCO, cap=ROOF)
    body = [(NOTCH, S), (WELL_W, S), (WELL_W, WELL_N), (WELL_E, WELL_N), (WELL_E, S),
            (e, S), (e, n), (W, n), (W, SETBACK), (NOTCH, SETBACK)]
    m.sides(body, BASE, body, DECK, STUCCO)
    m.cap(body, DECK, ROOF)
    m.box((WELL_W+WELL_E)/2, (S+WELL_N)/2, BASE, WELL_E-WELL_W, WELL_N-S, 1.6, STUCCO, top=ROOF, bottom=False)

    # Tall street parapet, stepped returns and lower curbs to the south.
    def curb(x1, y1, x2, y2, top, tint=STUCCO):
        m.box((x1+x2)/2, (y1+y2)/2, DECK, x2-x1, y2-y1, top-DECK, tint, top=CREAM, bottom=False)
    curb(W, N-.45, E, N, TOP, STONE)
    curb(E-.45, S, E, N-.45, TOP, STONE)
    curb(W, SETBACK, W+.4, N-.45, TOP)
    curb(10.4, S, E-.45, S+.4, TOP)
    curb(NOTCH, S, WELL_W, S+.3, 39.75)
    curb(WELL_E, S, 10.4, S+.3, 39.75)
    curb(NOTCH, S+.3, NOTCH+.3, -3.2, 39.75)
    curb(WELL_W-.3, S+.3, WELL_W, -3.2, 39.75)
    curb(WELL_E, S+.3, WELL_E+.3, -3.2, 39.75)

    # Rooftop rooms: broad raised centre, west rooms, elevator penthouse.
    m.prism([(-11.1, -3.2), (WELL_W, -3.2), (WELL_W, WELL_N), (WELL_E, WELL_N), (WELL_E, -3.2),
             (9, -3.2), (9, 7.1), (-11.1, 7.1)], DECK, 42.4, STUCCO, cap=WHITE)
    m.prism([(W+.4, SETBACK), (-11.1, SETBACK), (-11.1, 7.1), (W+.4, 7.1)], DECK, 43.55, STUCCO, cap=ROOF)
    m.box(-14, 5, 43.55, 5, 3.6, .65, CREAM, top=WHITE, bottom=False)
    m.box(-.3, .35, 42.4, 8.3, 6.1, 5.75, STUCCO, top='a68f7b', bottom=False)
    m.box(-.3, .35, 48.15, 8.6, 6.4, .2, SHADE, top='a68f7b')

    # Terrace canopy, planters and the two banks of mechanical plant.
    m.box(-2.2, 9.3, 42., 8.6, 2.5, .22, WHITE)
    for x in (-6.2, 1.8) if m.detail else ():
        for y in (8.3, 10.3):
            m.box(x, y, DECK, .2, .2, 3.1, BRONZE, top=False, bottom=False)
    for x, w in ((-10.6, 3.4), (5.5, 3.6), (11.8, 3.2)):
        m.box(x, 10.6, DECK, w, .9, .6, SHADE, top='6f8050', bottom=False)
        if m.detail:
            for i in range(4):
                m.ellipsoid(x-w*.36+w*.24*i, 10.6, DECK+.8, .42, .4, .45, '64784a', 6, 4)
    for x, y, w, d, h in ((-10.6, -9, 3.2, 3.1, 3.05), (-6.8, -9, 2.7, 3.1, 2.95),
                          (7.4, -9, 6, 3.2, 3.05), (12.3, -5.8, 1.4, 5.2, 2.4)):
        m.box(x, y, DECK+.25, w, d, h-.25, metal('9da2a2'), top=metal('b9bcba'))
        if m.detail:
            m.box(x, y, DECK, w*.8, d*.8, .25, DARK, top=False, bottom=False)
            for t in (-.25, .25):
                if w > 2:
                    m.column(x+w*t, y, DECK+h, .55, .16, BRONZE, 10)
            for k in range(4):
                m.box(x, y, DECK+.6+k*.45, w+.06, d+.06, .1, metal('747b7c'), top=False, bottom=False)
    if m.detail:
        for x in (-10.5, 7.):                                   # skylit rooms
            m.box(x, 3, 42.4, 2.2, 3.4, .35, metal('8f9695'), top=PANE, bottom=False)
        for s in (2, 4.1, 6.2):
            m.quad((3.85-s+.5, 3.45, 43.6), (3.85-s-.5, 3.45, 43.6),
                   (3.85-s-.5, 3.45, 45.4), (3.85-s+.5, 3.45, 45.4), PANE)

    # Street elevations. s starts at Battery on California, at the south on Battery.
    north = m.wall((E, N), (W, N))
    a, b = 2.1, north.length-1.05
    pitch = (b-a+1)/7
    lines = [(0, a)]+[(a-1+pitch*i, a+pitch*i) for i in range(1, 7)]+[(b, north.length)]
    street_front(m, north, lines, 2, 0)
    east = m.wall((E, S), (E, N))
    a, b = 1.25, east.length-2.1
    pitch = (b-a+1.05)/5
    piers = [(0, a)]+[(a-1.05+pitch*i, a+pitch*i) for i in range(1, 5)]+[(b, east.length)]
    street_front(m, east, piers, 3, 1)

    # The two-storey stone order continues beside the plaza.
    west = m.wall((W, N), (W, S))
    pitch = (west.length-1.1)/6
    for i in range(7):
        for z, w, d, h, tint in ((0, 1.1, .3, 8.45, CREAM), (7.45, 1.34, .4, .95, LIGHT)):
            m.box(*west.xy(.55+i*pitch, d/2), z, w, d, h, tint, west.angle,
                  top=None if m.detail else False, bottom=m.detail)
        if i < 6:
            c = .55+(i+.5)*pitch
            west.panel(c, .55, pitch-1.1, 7.85, SHOP if i != 3 else window('67737a'), .04)
            if m.detail:
                for z in (2.6, 4.2, 5.7, 6.4):
                    west.box(c, z, pitch-1.1, .14, .13, BRONZE, .08)
    west.box(west.length/2, 8.4, west.length, .4, .75, CREAM, .2)
    west.box(west.length/2, 9.15, west.length, .6, .8, LIGHT, .3)

    # Plain rear walls have simple punched windows.
    plain_windows(m, m.wall((NOTCH, SETBACK), (NOTCH, S)), 5, 8, 2, 10.8, .4)
    plain_windows(m, m.wall((W, SETBACK), (NOTCH, SETBACK)), 1, 8, 3, 10.8, .4)
    plain_windows(m, m.wall((WELL_W, S), (WELL_W, WELL_N)), 4, 7, 4, 14.35, .7)
    plain_windows(m, m.wall((WELL_E, WELL_N), (WELL_E, S)), 4, 7, 5, 14.35, .7)
    plain_windows(m, m.wall((WELL_W, WELL_N), (WELL_E, WELL_N)), 2, 7, 6, 14.35, .6)
    plain_windows(m, m.wall((NOTCH, S), (WELL_W, S)), 3, 5, 7, 21.45, .7)
    plain_windows(m, m.wall((WELL_E, S), (E-inset, S)), 4, 5, 8, 21.45, .8)
    if m.detail:
        corner = m.wall((W, N), (W, SETBACK))                   # plaster ribs
        for i in range(5):
            corner.box(1.2+i*2.95, BASE, .34, .16, DECK-BASE, CREAM, .08)

    # Three poles in the survey, plus the pair flanking the entrance.
    for x, y in ((-8.3, 11.3), (5.1, 11.3), (14.6, 8.2)):
        m.beam((x, y, DECK), (x, y, 50.5), .085, metal('d8d8d2'), 6 if m.detail else 4, .05)
        if m.detail:
            m.box(x, y, 50.45, .2, .2, .15, brass('c49b45'))
    stripes = ['b84a4c', 'eeeae0']*3+['b84a4c']
    flag(m, 5.1, 11.3, 50.1, stripes if m.detail else ['c26a69', 'e5cbc5', 'b84a4c'])
    flag(m, -8.3, 11.3, 50.1, ['c45c37'])
    for o in (-.03, .03):                                       # blue canton
        p = [(5.1, 11.3+o, 49.36), (4.15, 11.14+o, 49.22), (4.15, 11.14+o, 49.96), (5.1, 11.3+o, 50.1)]
        m.quad(*(p if o < 0 else p[::-1]), '374d72')
    for i, colors in ((3, ['b84a4c', 'eeeae0', 'b84a4c', 'eeeae0', 'b84a4c']), (4, ['efebdf', 'efebdf', 'b9484a'])):
        s = (lines[i][0]+lines[i][1])/2
        root, tip = north.pt(s, 4.6, .05), north.pt(s, 7.35, 1.9)
        m.beam(root, tip, .055, metal('b7bbb9'), 5 if m.detail else 3)
        k = len(colors)
        for j, tint in enumerate(colors):
            p, q = j/k, (j+1)/k
            def cloth(t, drop):
                return north.pt(s+.18*drop, 7.2-1.25*t-1.75*drop, 1.8-.84*t-.12*drop)
            v = [cloth(p, 0), cloth(p, 1), cloth(q, 1), cloth(q, 0)]
            m.quad(*v, tint)
            m.quad(*v[::-1], tint)
