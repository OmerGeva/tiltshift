"""85 Second Street, the former Wells Fargo building at Mission Street.

Local metres. +X runs southeast along Second Street, +Y northeast along
Mission Street. Zero is 7.0 m NAVD 88, the sidewalk beside the entrance.
Plan and heights are surveyed. Facade spacing is estimated. See source.json.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

X0, X1, Y0, Y1 = -25.1, 24.75, -17.84, 17.2      # finished wall faces
DEEP = .45                                       # window plane behind the piers
CX, CY = X1-DEEP, Y0+DEEP
ROOF, TOP = 37.9, 38.7
BASE, BELT, CROWN = 6.3, 11.0, 32.6              # stone base, second belt, upper belt
STOREY = (CROWN-11.5)/5

PLACE = {
    'name': '85 Second Street',
    'at': [-122.3998548, 37.788444],
    'angle': -45.329,
    'group': 'building',
    'order': 60,
    'view': [2, -2, 17, 18.55, 52, 2],
    'detail': 54,
    'replace': [[[-25.19, -17.84], [25.51, -17.84], [25.17, 17.93], [-25.5, 17.9]]],
}

BRICK = brick('cbab85')
TRIM = 'd3b793'
SHADE = 'ad8f6c'
STONE = ashlar('d8d7d0')
LEDGE = 'e3e1d9'
CORNICE = metal('5f706b')
COPING = metal('92a39e')
FRAME = metal('3d4a4c')
PANES = [glass('3f5059'), glass('48606a'), glass('364750')]
BLIND = 'b5beb8'
SHOP = glass('58727a')
IRON = metal('363b3b')
PLANT = metal('c9ccc9')
DUCT = metal('b3b9b9')
DARK = metal('7d8587')

# Bay openings measured from the left end of each street front.
SECOND = []
s = 2.75
for gap in (1.65, 1.65, 2.8, 2.8, 1.65, 1.65, 0):
    SECOND.append((s, s+4.6))
    s += 4.6+gap
MISSION = [(3.1+i*6.127, 3.1+i*6.127+4.33) for i in range(5)]


def seed(*v):
    n = 17
    for q in v:
        n = (n*131+q*37+11) % 9973
    return n


def slab(m, wall, a, b, z, top, near, far, paint, cap=True, bottom=True):
    """A block on a facade, between two distances out from the wall face."""
    x, y = wall.xy((a+b)/2, (near+far)/2)
    m.box(x, y, z, b-a, far-near, top-z, paint, wall.angle,
          None if cap else False, bottom and m.detail)


def ledge(m, z, top, out, paint, cap=True, bottom=True):
    """A course that turns the Mission Street corner in one piece."""
    m.prism([(X0, Y0-out), (X1+out, Y0-out), (X1+out, Y1), (CX, Y1), (CX, CY), (X0, CY)],
            z, top, paint, None if cap else False, bottom=bottom)


def corner(m, z, top, out, paint):
    a, b = X0+SECOND[-1][1], Y0+MISSION[0][0]
    m.prism([(a, Y0-out), (X1+out, Y0-out), (X1+out, b), (CX, b), (CX, CY), (a, CY)],
            z, top, paint, cap=False)


def gaps(wall, bays, last):
    """Solid piers between bays. The shared street corner is made separately."""
    stops = [0]+[v for bay in bays for v in bay]+[wall.length]
    pairs = list(zip(stops[::2], stops[1::2]))
    return pairs[:-1] if last else pairs[1:]


def pair(m, wall, side, floor, bay, a, b, z, height, post, paint):
    """Two sash windows either side of a small brick or stone pillar."""
    mid, w = (a+b)/2, (b-a-post)/2-.1
    room = seed(side, floor, bay) % 100
    for i, c in enumerate((a+.1+w/2, b-.1-w/2)):
        n = seed(side, floor, bay, i)
        on = room < 21 and (i == room % 2 or room < 9)
        pane = (warm('e2b87d') if n % 2 else window('d9b98a')) if on else PANES[n % 3]
        wall.panel(c, z, w, height, pane, -DEEP+.04)
        if not on and n % 5 < 2:
            wall.panel(c, z+height*.48, w-.16, height*.48, BLIND, -DEEP+.07)
        if m.detail:
            slab(m, wall, c-w/2, c+w/2, z+height*.47, z+height*.47+.1, -DEEP, -DEEP+.12, FRAME, bottom=False)
            for q in (c-w/2+.05, c, c+w/2-.05):
                wall.panel(q, z, .1 if q != c else .06, height, FRAME, -DEEP+.1)
            wall.panel(c, z+height-.1, w, .1, FRAME, -DEEP+.11)
    if m.detail:
        slab(m, wall, mid-post/2, mid+post/2, z, z+height, -DEEP, -.13, paint, False, False)
        slab(m, wall, mid-post/2-.07, mid+post/2+.07, z+height-.24, z+height, -DEEP, -.07, LEDGE if paint == STONE else TRIM)
    else:
        wall.panel(mid, z, post, height, paint, -.2)


def front(m, wall, bays, side):
    piers = gaps(wall, bays, side == 0)
    for a, b in piers:
        slab(m, wall, a, b, -1.5, BASE, -DEEP, .12, STONE, False, False)
        slab(m, wall, a, b, 6.9, BELT, -DEEP, .06, STONE, False, False)
        slab(m, wall, a, b, 11.5, CROWN, -DEEP, 0, BRICK, False, False)
        slab(m, wall, a, b, 33.25, 36.6, -DEEP, 0, BRICK, False, False)
        if m.detail:
            slab(m, wall, a-.06, b+.06, 11.5, 12.35, -DEEP, .1, LEDGE, bottom=False)
            slab(m, wall, a-.05, b+.05, 5.35, 5.8, -DEEP, .22, LEDGE)
            if .5 < a and b < wall.length-.5:
                slab(m, wall, a-.04, b+.04, 31.65, CROWN, -DEEP, .09, TRIM, False)
                for i in range(4):
                    wall.panel(a+(b-a)*(i+.5)/4, 31.82, .16, .58, SHADE, .11)
                wall.panel((a+b)/2, 34.05, b-a-.45, 2.05, TRIM, .035)
                wall.panel((a+b)/2, 34.2, b-a-.75, 1.75, BRICK, .06)
    for bay, (a, b) in enumerate(bays):
        mid = (a+b)/2
        gate = side == 0 and bay == 3
        if not gate:
            # Shop windows sit above a stone sill because both streets slope.
            slab(m, wall, a, b, -1.5, .75, -DEEP, -.05, STONE, bottom=False)
            busy = (side, bay) in ((0, 1), (0, 5), (1, 0))
            for i in range(3):
                c = a+(b-a)*(i+.5)/3
                wall.panel(c, .75, (b-a)/3, 3.25, window('c9b48b') if busy and i != 1 else SHOP, -DEEP+.04)
                wall.panel(c, 4.0, (b-a)/3, 1.55, glass('8ba5a4'), -DEEP+.04)
            if m.detail:
                for i in range(4):
                    c = a+.05+(b-a-.1)*i/3
                    slab(m, wall, c-.05, c+.05, .75, 5.55, -DEEP, -DEEP+.14, FRAME, False, False)
                slab(m, wall, a, b, 3.95, 4.09, -DEEP, -DEEP+.18, FRAME)
            slab(m, wall, a, b, 6.9, 7.35, -DEEP, -.02, STONE, bottom=False)
            pair(m, wall, side, 1, bay, a, b, 7.35, 2.95, .85, STONE)
        slab(m, wall, a, b, 5.55, BASE, -DEEP, .02, STONE, False)
        slab(m, wall, a, b, 10.3, BELT, -DEEP, 0, STONE, False)
        for f in range(5):
            z = 11.5+f*STOREY
            sill = z+(.55 if f == 0 else .9)
            slab(m, wall, a, b, z, sill, -DEEP, -.17, BRICK, bottom=False)
            slab(m, wall, a, b, z+3.42, z+STOREY, -DEEP, -.17, BRICK, False)
            pair(m, wall, side, f+2, bay, a, b, sill, z+3.42-sill, .78, BRICK)
            if m.detail:
                slab(m, wall, a, b, sill-.17, sill+.04, -DEEP, -.04, TRIM)
                slab(m, wall, a, b, z+3.42, z+3.64, -DEEP, -.06, TRIM)
        slab(m, wall, a, b, 33.25, 34.1, -DEEP, -.17, BRICK, bottom=False)
        slab(m, wall, a, b, 35.95, 36.6, -DEEP, -.17, BRICK, False)
        pair(m, wall, side, 7, bay, a, b, 34.1, 1.85, .78, BRICK)


def entrance(m, wall, c):
    """Columned doorway with an arched loggia and balustrade above it."""
    half, out = 3.72, .85
    for q in (-1, 1):
        a, b = sorted((c+q*1.95, c+q*half))
        slab(m, wall, a, b, -1.5, 5.45, -DEEP, .5, STONE, False, False)
        slab(m, wall, a-.05, b+.05, -1.5, .75, .4, out, LEDGE, bottom=False)
        x, y = wall.xy(c+q*2.3, .6)
        m.column(x, y, .75, .25, 4.55, LEDGE, 10 if m.detail else 6, upper=.21, cap=False)
        slab(m, wall, c+q*3.3-.3, c+q*3.3+.3, .75, 5.3, .5, out-.05, LEDGE, False, False)
    slab(m, wall, c-half, c+half, 5.3, 6.9, -DEEP, out, STONE)
    slab(m, wall, c-half-.12, c+half+.12, 6.5, 6.9, -DEEP, out+.22, LEDGE)
    # Recessed bronze doors behind a warm vestibule.
    wall.panel(c, .3, 3.8, 5.0, glass('4a4338'), -DEEP+.04)
    wall.panel(c, 3.9, 2.5, 1.0, warm('efc68c'), -DEEP+.08)
    if m.detail:
        for q in (-1.25, 0, 1.25):
            slab(m, wall, c+q-.06, c+q+.06, .3, 3.8, -DEEP, -.25, metal('75603f'), False, False)
        slab(m, wall, c-1.35, c+1.35, 3.72, 3.86, -DEEP, -.2, metal('75603f'))
    for i in range(3):
        slab(m, wall, c-1.95, c+1.95, -1.5, .3-i*.15, -DEEP if not i else .15+i*.3, .45+i*.3, LEDGE, bottom=False)

    # Arch face, made as strips from the opening to its rectangular surround.
    low, spring, r, top, n = 6.9, 8.05, 2.35, BELT, 14 if m.detail else 8
    f, back = out-.1, -DEEP+.05
    for q in (-1, 1):
        a, b = sorted((c+q*r, c+q*half))
        m.quad(wall.pt(a, low, f), wall.pt(b, low, f), wall.pt(b, top, f), wall.pt(a, top, f), STONE)
        end = c+q*half
        edge = [wall.pt(end, low, 0), wall.pt(end, low, f), wall.pt(end, top, f), wall.pt(end, top, 0)]
        m.quad(*(edge if q < 0 else edge[::-1]), STONE)
        jamb = [wall.pt(c+q*r, low, f), wall.pt(c+q*r, low, back), wall.pt(c+q*r, spring, back), wall.pt(c+q*r, spring, f)]
        m.quad(*(jamb if q < 0 else jamb[::-1]), LEDGE)
    arc = [(c-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, y) in zip(arc, arc[1:]):
        m.quad(wall.pt(a, z, f), wall.pt(b, y, f), wall.pt(b, top, f), wall.pt(a, top, f), STONE)
        m.quad(wall.pt(a, z, back), wall.pt(b, y, back), wall.pt(b, y, f), wall.pt(a, z, f), LEDGE)
        m.tri(wall.pt(c, spring, back), wall.pt(b, y, back), wall.pt(a, z, back), PANES[0])
    wall.panel(c, low, 2*r, spring-low, PANES[0], back)
    for q in (-.75, .75):
        slab(m, wall, c+q-.17, c+q+.17, low, 9.95, back, .15, LEDGE, False, False)
    if m.detail:
        # Voussoir joints, keystone, balcony rail.
        for i in range(1, 12):
            t = pi*i/12
            u, v = cos(t), sin(t)
            p, q = r+.08, min(r+.75, (top-.12-spring)/max(v, .01))
            w = .035
            m.quad(wall.pt(c+p*u+w*v, spring+p*v-w*u, f+.02), wall.pt(c+q*u+w*v, spring+q*v-w*u, f+.02),
                   wall.pt(c+q*u-w*v, spring+q*v+w*u, f+.02), wall.pt(c+p*u-w*v, spring+p*v+w*u, f+.02), 'b8b7b1')
        slab(m, wall, c-.24, c+.24, 10.25, 11.0, f, f+.18, LEDGE)
        for z in (7.02, 7.85):
            slab(m, wall, c-r, c+r, z, z+.07, f-.16, f-.08, IRON)
        for i in range(17):
            wall.panel(c-r+2*r*(i+.5)/17, 7.05, .06, .82, IRON, f-.1)
    else:
        wall.panel(c, 7.0, 2*r, .1, IRON, f-.1)
        wall.panel(c, 7.8, 2*r, .12, IRON, f-.1)
    slab(m, wall, c-half-.1, c+half+.1, BELT, 11.5, -DEEP, out+.25, LEDGE)
    slab(m, wall, c-half, c+half, 12.28, 12.48, out-.3, out+.05, LEDGE)
    for q in (-half+.35, 0, half-.35):
        slab(m, wall, c+q-.35, c+q+.35, 11.5, 12.6, out-.38, out+.1, LEDGE, bottom=False)
    if m.detail:
        for q in (-1.86, 1.86):
            for i in range(9):
                slab(m, wall, c+q-1.3+i*.325-.07, c+q-1.3+i*.325+.07, 11.5, 12.28, out-.2, out-.05, LEDGE, False, False)
    else:
        slab(m, wall, c-half+.4, c+half-.4, 11.5, 12.28, out-.2, out-.05, 'c9c7bf', False, False)


def rear(m):
    """Plain party and rear walls. Their window positions are estimates."""
    for side, (wall, count, first) in enumerate(((m.wall((X1, Y1), (X0, Y1)), 9, 1),
                                                 (m.wall((X0, Y1), (X0, Y0)), 6, 1))):
        for f in range(first, 8):
            z = 7.6 if f == 1 else 12.4+(f-2)*STOREY
            h = 1.8 if f == 7 else 2.35
            for i in range(count):
                c = wall.length*(i+.5)/count
                n = seed(side+2, f, i)
                wall.panel(c, z, 1.75, h, warm('ddb37a') if n % 100 < 15 else PANES[n % 3], .04)
                if m.detail:
                    slab(m, wall, c-1.0, c+1.0, z-.18, z, 0, .16, TRIM)
                    wall.panel(c, z+h*.47, 1.75, .1, FRAME, .07)


def roof(m):
    inner = [(-23., -17.), (23.75, -17.), (23.75, 15.2), (-23., 15.2)]
    outer = [(X0, Y0-1.25), (X1+1.2, Y0-1.25), (X1+1.2, Y1), (X0, Y1)]
    m.cap(outer, TOP, COPING, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, COPING)
    curb = [(-16.2, -1.), (13.4, -1.), (13.4, 3.75), (-16.2, 3.75)]
    m.cap(inner, ROOF, '8d9091', [curb[::-1]])

    # Five openings into the light court. Depths come from the laser survey.
    wells = []
    for a, b, floor in ((-14.9, -10.25, 12.2), (-9.3, -4.25, 12.2), (-2.75, 3.75, 7.1),
                        (5.2, 10.2, 12.1), (11.3, 12.9, 12.1)):
        ring = [(a, -.35), (a, 3.2), (b, 3.2), (b, -.35)]
        wells.append(ring)
        m.sides(ring, floor, ring, 39.7, 'bcbbb3')
        m.cap(ring[::-1], floor, '777d7d')
        if m.detail:
            for f in range(3):
                z = 26+f*STOREY
                m.quad((a+.4, 3.15, z), (b-.4, 3.15, z), (b-.4, 3.15, z+2.1), (a+.4, 3.15, z+2.1), PANES[f])
    m.sides(curb, ROOF, curb, 39.7, 'd0d1cb')
    m.cap(curb, 39.7, 'dcddd7', wells)

    def unit(a, b, y, v, top, paint, z=ROOF):
        m.box((a+b)/2, (y+v)/2, z, b-a, v-y, top-z, paint, bottom=False)

    # Lift house, straddling the southwest edge of the court.
    unit(-4., 4.4, -7.25, -1.02, 41.6, PLANT)
    unit(-3.4, -1.3, -2.7, -1.1, 42.85, DUCT, 41.6)
    unit(2., 4.1, -2.7, -1.1, 42.85, DUCT, 41.6)
    unit(-1.7, 2.3, -5.6, -3.7, 42.45, DUCT, 41.6)
    # Notched mechanical room and its rooftop units at the north corner.
    m.prism([(-22.95, 9.), (-16.75, 9.), (-16.75, 7.2), (-9.3, 7.2), (-9.3, 15.15), (-22.95, 15.15)],
            ROOF, 41.55, PLANT)
    unit(-22.4, -19.7, 12.1, 14., 42.3, DUCT, 41.55)
    unit(-22.5, -19.7, 9.4, 10.8, 42.5, DUCT, 41.55)
    unit(-19.2, -18.55, 8.2, 15.1, 43.9, DARK, 41.55)
    m.column(-13.6, 13.4, 41.55, .8, 1.6, DARK, 12 if m.detail else 8)
    for x, y in ((-11.3, 13.4), (-13.6, 11.1), (-11.4, 9.5)):
        m.column(x, y, 41.55, .45, .75, DUCT, 10 if m.detail else 6)
    # Tall box by the northwest parapet, with a lower unit behind.
    unit(-22.95, -19., .7, 4.7, 42.75, PLANT)
    unit(-22.2, -18.3, 4.75, 6.1, 40.1, DUCT)
    # Loose equipment and ducts.
    unit(-8.2, -7., -7., -1.75, 41.4, DUCT)
    unit(-7., -5.3, -7., -5.8, 41.1, DUCT)
    unit(-6.5, -5., -4., -1.4, 40.9, DARK)
    unit(6.2, 8.25, -3.4, -1.25, 39.8, DUCT)
    unit(4.5, 10.3, -6.7, -5.3, 39.4, DUCT)
    unit(12.4, 15.2, -9.6, -8., 39.9, PLANT)
    unit(-1.6, .6, 4.2, 5.6, 40.2, DUCT)
    unit(-.75, 1.6, 5.9, 7.6, 40., PLANT)
    unit(2.25, 3.9, 5.8, 8.6, 40.1, DUCT)
    if m.detail:
        for x in (-2.8, .2, 3.2):
            m.box(x, -7.28, 38.9, 1.7, .08, 1.4, DARK, bottom=False)
        for x, y in ((13.9, -8.8), (-2.35, -1.9), (3.05, -1.9)):
            z = 39.9 if x > 10 else 42.85
            m.column(x, y, z, .55, .12, DARK, 10)


def build(m):
    # Window plane, then solid walls on the two sides without a street front.
    m.quad((X0, CY, -1.5), (CX, CY, -1.5), (CX, CY, BELT), (X0, CY, BELT), STONE)
    m.quad((CX, CY, -1.5), (CX, Y1, -1.5), (CX, Y1, BELT), (CX, CY, BELT), STONE)
    m.quad((X0, CY, BELT), (CX, CY, BELT), (CX, CY, 37.3), (X0, CY, 37.3), BRICK)
    m.quad((CX, CY, BELT), (CX, Y1, BELT), (CX, Y1, 37.3), (CX, CY, 37.3), BRICK)
    m.quad((CX, Y1, -1.5), (X0, Y1, -1.5), (X0, Y1, TOP), (CX, Y1, TOP), BRICK)
    m.quad((X0, Y1, -1.5), (X0, CY, -1.5), (X0, CY, TOP), (X0, Y1, TOP), BRICK)

    second, mission = m.wall((X0, Y0), (X1, Y0)), m.wall((X1, Y0), (X1, Y1))
    front(m, second, SECOND, 0)
    front(m, mission, MISSION, 1)
    for z, top, out, paint in ((-1.5, BASE, .12, STONE), (6.9, BELT, .06, STONE),
                               (11.5, CROWN, 0, BRICK), (33.25, 36.6, 0, BRICK)):
        corner(m, z, top, out, paint)
    entrance(m, second, sum(SECOND[3])/2)

    ledge(m, BASE, 6.9, .34, LEDGE)
    ledge(m, BELT, 11.5, .42, LEDGE)
    ledge(m, CROWN, 33.0, .12, TRIM, cap=False)
    ledge(m, 33.0, 33.25, .32, TRIM)
    ledge(m, 36.6, 37.25, .1, TRIM, cap=False)
    ledge(m, 37.25, 37.85, .35, SHADE, cap=False)
    ledge(m, 37.85, 38.25, 1.05, CORNICE, cap=False)
    ledge(m, 38.25, TOP, 1.2, CORNICE, cap=False)
    if m.detail:
        for wall in (second, mission):
            n = round(wall.length/1.05)
            for i in range(n):
                c = wall.length*(i+.5)/n
                slab(m, wall, c-.17, c+.17, 37.4, 37.85, .35, .95, CORNICE, False)
                slab(m, wall, c-.13, c+.13, TOP, TOP+.26, 1.0, 1.16, CORNICE, bottom=False)
    rear(m)
    roof(m)
