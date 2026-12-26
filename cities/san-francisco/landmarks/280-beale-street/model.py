"""280 Beale Street, Transbay Block 6. Local metres, x along Folsom, y along Beale.

Wall lines, eave and equipment levels follow public laser returns. Window bays,
finishes, the street level and night rooms are an original interpretation.
See source.json.
"""
from zlib import crc32
from art import edges, glass, metal, pavers, turf, warm, window

YELLOW = 'eadb95'
TAN = 'c19c74'
RED = 'a23b2e'
RUST = 'b4532f'
STEEL = metal('858c90')
PALE = metal('b9bfc0')
FRAME = metal('74848c')
DARK = glass('47636f')
SHOP = glass('4d6a70')
CONCRETE = '96938a'
SOFFIT = '8b8469'
ROOF = 'cfd0ca'
CREAM = 'd8cfb3'
CURB = 'c3b795'

FLOOR, FIRST, FLOORS = 2.8, 3.7, 7
SKIN, ROOFTOP, FASCIA, EAVE = 3.85, 24.5, 25.1, 25.65

# Counterclockwise from the south corner. The Beale front bends at (8.7, 2.9).
WALLS = [(-8.8, -17.5), (11.35, -14.6), (8.7, 2.9), (8.7, 14.9),
         (-11.65, 14.9), (-11.65, -5.6), (-10.7, -5.6), (-10.7, -12.5)]
RIM = [(-9.25, -18.25), (11.95, -15.0), (9.25, 3.0), (9.25, 15.4),
       (-12.15, 15.4), (-12.15, -6.1), (-11.2, -6.1), (-11.2, -12.6)]
INNER = [(-8.35, -16.95), (10.75, -14.15), (8.2, 2.8), (8.2, 14.4),
         (-11.1, 14.4), (-11.1, -5.1), (-10.15, -5.1), (-10.15, -12.4)]
BASE = [(-8.2, -16.75), (-6.7, -16.95), (8.55, -16.95), (8.55, -13.95),
        (10.2, -13.7), (7.75, 2.8), (8.3, 3.6), (8.3, 14.5),
        (-11.25, 14.5), (-11.25, -5.9), (-10.3, -5.9), (-10.3, -12.4)]

PLACE = dict(name='280 Beale Street', at=[-122.3931968, 37.7887582], angle=45,
             group='building', order=70, view=[0, -1, 11, 18.95, 56, -114], detail=48,
             replace=[[[x*1.02, y*1.02] for x, y in WALLS]])


def level(k):
    return FIRST+FLOOR*k


def room(face, floor, bay, share=17):
    n = crc32(f'280-beale/{face}/{floor}/{bay}'.encode())
    if n % 100 >= share:
        return None
    return warm('5d6b70') if n >> 9 & 1 else window('52646c')


def spread(widths, start, end, first=.75, last=.75):
    """Centre each opening, leaving equal piers between them."""
    gap = (end-start-first-last-sum(widths))/max(1, len(widths)-1)
    out, s = [], start+first
    for w in widths:
        out.append((s+w/2, w))
        s += w+gap
    return out


def punched(wall, face, bays, vents=()):
    """Seven storeys of framed windows, with a tan band between the top ones."""
    fine = wall.model.detail
    top = level(FLOORS-1)+.75
    wall.panel(wall.length/2, top-.06, wall.length, 2.07, TAN, .04 if fine else .14)
    for i, (s, w) in enumerate(bays):
        for k in range(FLOORS):
            z = level(k)+.75
            if fine:
                wall.panel(s, z-.07, w+.14, 2.09, FRAME, .08)
            wall.panel(s, z, w, 1.95, room(face, k, i) or DARK, .12 if fine else .3)
            if fine:
                off = w*.2 if w > 2 else (w*.12 if i % 2 else -w*.12)
                wall.panel(s+off, z, .07, 1.95, FRAME, .16)
                a, b = (off, w/2) if w > 2 else ((-w/2, off) if off > 0 else (off, w/2))
                wall.panel(s+(a+b)/2, z+.62, b-a, .06, FRAME, .16)
    if fine:
        for s in vents:
            for k in range(1, FLOORS):
                wall.panel(s, level(k)+.3, .42, .2, metal('6b6455'), .06)


def shell(m):
    m.sides(WALLS, SKIN, WALLS, FASCIA, YELLOW)
    # Underside of the homes, over the set-back street level.
    low = len(m.faces)
    m.cap(WALLS, SKIN, SOFFIT)
    m.faces[low:] = [(a, c, b, t) for a, b, c, t in m.faces[low:]]
    # Red eave, flat on top, returning to a pale parapet.
    m.sides(RIM, FASCIA, RIM, EAVE, RED)
    for (a, b), (c, d), (e, f) in zip(edges(RIM), edges(WALLS), edges(INNER)):
        m.quad((*c, FASCIA), (*d, FASCIA), (*b, FASCIA), (*a, FASCIA), RED)
        m.quad((*a, EAVE), (*b, EAVE), (*f, EAVE), (*e, EAVE), RED)
        m.quad((*f, ROOFTOP), (*e, ROOFTOP), (*e, EAVE), (*f, EAVE), ROOF)
    m.cap(INNER, ROOFTOP, ROOF)


def facades(m):
    south, beale, beale_n, north, west, _, notch, corner = m.walls(WALLS)
    N, W = 1.5, 2.7
    punched(south, 'folsom', [(1.1, 1.25), (19.15, 1.45)])
    punched(beale, 'beale', spread([N, W, N, N, W, 1.4], 0, beale.length, .75, 0), (4.95, 11.0))
    punched(beale_n, 'beale-north', spread([1.4, N, W, N], 0, beale_n.length, 0, .85), (2.05,))
    punched(north, 'north', spread([N, W, N, N, W, N], 0, north.length, 1.0, 1.0), (6.7, 13.5))
    punched(west, 'garden', spread([N, W, N, W, W, N], 0, west.length, 1.3, .8), (10.0,))
    punched(notch, 'garden-step', spread([N, W], 0, notch.length, .8, .8))
    punched(corner, 'garden-south', [(corner.length/2, W)])


def bay(m):
    """The steel and glass bay stands square to Folsom, clear of the bent wall."""
    x0, x1, y = -6.6, 8.9, -17.3
    ring = [(x0, y), (x1, y), (x1, -14.8), (x0, -16.9)]
    m.prism(ring, 3.55, 24.55, STEEL, PALE, bottom=True)
    front, side = m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2])
    n = 10
    pitch = (front.length-.5)/n
    for k in range(FLOORS):
        z = level(k)+.55
        for i in range(n):
            s = .25+pitch*(i+.5)
            # Two panes share a room.
            front.panel(s, z, pitch-.14, 1.85, room('bay88', k, i//2, 22) or SHOP,
                        .06 if m.detail else .25)
        side.panel(1.12, z+.45, 1.75, 1.4, room('bay-side', k, 0) or SHOP, .06 if m.detail else .25)
        # Metal sun shade above every floor.
        a, b = front.pt(.1, z+2.12, .02), front.pt(front.length-.1, z+2.12, .02)
        c, d = front.pt(front.length-.1, z+1.98, .55), front.pt(.1, z+1.98, .55)
        m.quad(d, c, b, a, PALE)
        m.quad(*[(x, y, h-.07) for x, y, h in (a, b, c, d)], STEEL)
        if m.detail:
            front.panel(front.length/2, z+.55, front.length-.5, .07, PALE, .1)
            front.panel(front.length/2, z-.32, front.length-.3, .07, PALE, .05)
            # Rust-red frame around the panel on the return.
            side.panel(1.12, z-.6, 1.9, .95, RUST, .07)
            side.panel(1.12, z-.52, 1.74, .79, metal('8f8a80'), .11)
            side.panel(1.12, z+.45, .07, 1.4, FRAME, .1)
    if m.detail:
        for i in range(0, n+1, 2):
            front.box(.25+pitch*i, 3.6, .09, .16, 20.9, PALE, .1)


def street(m):
    m.prism(BASE, -3, SKIN, CONCRETE, False)
    # Storefront glass wraps the Folsom and Beale corner.
    w = m.walls(BASE)
    glazing = [(w[1], 9, .15, w[1].length-.15, 0), (w[2], 2, .15, w[2].length-.1, 11),
               (w[3], 1, .1, w[3].length-.1, 17), (w[4], 4, .15, 6.6, 23),
               (w[11], 2, .3, w[11].length-.2, 31)]
    for wall, n, a, b, seed in glazing:
        pitch = (b-a)/n
        for i in range(n):
            s = a+pitch*(i+.5)
            tint = warm('8d7f66') if (i+seed) % 3 == 1 else SHOP
            wall.panel(s, .5, pitch-.12, 2.95, tint, .06 if m.detail else .2)
            if m.detail:
                wall.panel(s, 2.45, pitch-.12, .09, FRAME, .1)
    if m.detail:
        w[1].box(10.9, 2.55, 6.5, .5, .12, RUST, .35)
        w[4].box(3.3, 2.55, 6.4, .5, .12, RUST, .35)
    for x, y in ((10.75, -14.15), (9.75, -7.6)):
        m.column(x, y, -1, .24, SKIN+1, CONCRETE, 10 if m.detail else 6, cap=False)

    # Homes entrance, set between concrete piers, and a service window.
    beale = w[4]
    beale.panel(8.6, .1, 2.2, 2.6, DARK, .08)
    beale.panel(12.0, .9, 2.1, 1.75, SHOP, .08)
    beale.panel(15.0, .9, 2.1, 1.75, warm('7c7466'), .08)
    # The skin drops lower over the parking door. The sign band stays blank.
    m.prism([(8.0, 2.9), (8.7, 2.9), (8.7, 14.9), (8.0, 14.9)], 2.85, SKIN, YELLOW, False, bottom=True)
    parking = w[6]
    parking.panel(6.9, 2.0, 6.6, .75, metal('4f5355'), .08)
    parking.panel(6.9, -.6, 5.9, 2.55, metal('9fa8a6'), .08)
    if m.detail:
        beale.panel(8.6, .1, .08, 2.6, PALE, .12)
        for j in range(5):
            parking.panel(6.9, -.35+j*.55, 5.9, .07, FRAME, .12)
        for i in range(1, 5):
            parking.panel(3.95+i*1.18, -.6, .07, 2.55, FRAME, .12)
        # Rust posts and rails along the raised entrance planting.
        for i in range(6):
            beale.box(10.6+i*1.15, -.6, .12, .12, 2.0, RUST, 1.2)
        for z in (.45, .8, 1.15):
            beale.box(13.5, z, 5.8, .05, .06, STEEL, 1.2)

    # Plain garden and lane walls.
    north, west = w[7], w[8]
    west.panel(6.4, .3, 1.1, 2.2, metal('8b8a82'), .08)
    west.panel(16.6, .5, 6.2, 2.8, SHOP, .08 if m.detail else .2)
    north.panel(4.6, .2, 1.1, 2.2, metal('6d6f6d'), .08)
    if m.detail:
        for s in (14.6, 16.6, 18.6):
            west.panel(s, .5, .1, 2.8, FRAME, .12)


def roof(m):
    z = ROOFTOP
    GREEN = turf('7c8054')
    # Planted roof around the lift and plant house.
    for x0, y0, x1, y1 in ((-9.3, .7, 6.5, 12.8), (-9.3, -8.2, -4.6, .7), (5.8, -8.2, 7.4, .7)):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, .15, GREEN, bottom=False)
    m.box(.6, -4.05, z, 10.0, 9.1, 3.35, CREAM, top='dcdcd5', bottom=False)
    for x, y, w, d in ((.6, .4, 10, .2), (.6, -8.5, 10, .2), (-4.3, -4.05, .2, 8.7), (5.5, -4.05, .2, 8.7)):
        m.box(x, y, z+3.35, w, d, .4, CREAM, bottom=False)
    # Three hot water tanks on the plant house.
    for y in (-2.95, -4.05, -5.15):
        m.column(2.45, y, z+3.35, .48, .95, metal('c8c9c6'), 12 if m.detail else 7)
    # Two banks of solar heating panels lean toward Folsom.
    for x0, x1 in ((-7.7, .15), (.4, 8.2)):
        a, b = (x0, -11.75, 25.2), (x1, -11.75, 25.2)
        c, d = (x1, -9.65, 26.75), (x0, -9.65, 26.75)
        m.quad(a, b, c, d, glass('2d3d4b'))
        # The backs sit just below, so the two faces never share a plane.
        m.quad(*[(x, y, h-.1) for x, y, h in (d, c, b, a)], STEEL)
        if m.detail:
            for i in range(1, 6):
                x = x0+(x1-x0)*i/6
                m.beam((x, -11.75, 25.23), (x, -9.65, 26.78), .035, PALE, 4)
        for i in range(4):
            x = x0+.3+(x1-x0-.6)*i/3
            m.beam((x, -9.7, z), (x, -9.7, 26.7), .06, STEEL, 4)
    # Exhaust duct, kitchen fans and pipe runs.
    m.box(-2.45, 8.9, z, 1.1, 4.6, 1.3, PALE, bottom=False)
    m.box(-1.9, 11.4, z, 2.2, 1.0, 1.5, PALE, bottom=False)
    m.box(4.5, 7.55, z, 3.0, .7, 1.1, PALE, bottom=False)
    for x, y, w, h in ((-4.75, 6.7, 1.1, .95), (-6.5, 5.7, .8, .85), (5.2, 13.2, .95, 1.2),
                       (2.5, 11.5, .7, 1.95), (-5.5, -13.2, .7, .85), (5.9, -13.2, .7, .85)):
        m.box(x, y, z, w, w, h, metal('d5d6d2'), bottom=False)
    if m.detail:
        for x, y in ((-6.4, 12.7), (3.6, 12.7), (-6.2, 1.75), (3.1, 2.0)):
            m.box(x, y, z, 1.4, 1.7, .3, CURB, bottom=False)
            for dy in (-.4, .4):
                m.column(x, y+dy, z+.3, .24, .16, metal('8d5b47'), 7)
        m.beam((-2.4, 6.5, 24.8), (-2.4, 1.3, 24.8), .07, PALE, 4)
    # Davit arms for facade access.
    for a, b in (((-10.7, -4.9), (-8.4, -4.1)), ((-10.0, -11.5), (-7.3, -11.7)), ((3.8, -15.1), (7.5, -14.3))):
        base = b
        m.beam((*base, z), (*base, 28.2), .07, PALE, 4)
        m.beam((*a, 28.2), (*b, 28.2), .07, PALE, 4)


def build(m):
    shell(m)
    facades(m)
    bay(m)
    street(m)
    roof(m)
