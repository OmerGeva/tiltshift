"""505 Sansome Street (Two Transamerica Center). Local metres. See source.json.

Local +Y follows Sansome Street north, +X faces Sansome. The footprint fixes the
seven by eleven bay rhythm. Bows, sills and rails are original simplified forms.
"""
from art import edges, glass, metal, rectangle, warm, window

PLACE = dict(name='505 Sansome Street', at=[-122.4018152, 37.7950797], angle=8.973,
             group='building', view=[0, 0, 37, 17.75, 52, 232], detail=54,
             replace=[[(-13.3, -19.1), (13.3, -19.1), (13.3, 19.1), (-13.3, 19.1)]])

X, Y = 12.7, 18.45          # flat wall plane
BOW = .47                   # projection of each bay beyond it
BASE, TOP = 10.3, 73.0      # head of the two-storey base, head of the last window
DECK, RIM = 74.05, 74.5
FLOORS = 18
STEP = (TOP - BASE) / FLOORS
SILL = 1.72                 # height of the bowed panel below every window

STONE = 'e6e2d9'
PIER = 'd9d5cc'
COPING = metal('f0eee8')
PANE = glass('3b4a57')
FRAME = metal('4b5257')


def bays(length):
    n = 11 if length > 30 else 7
    pitch = 2.92
    first = length / 2 - pitch * (n - 1) / 2
    return [first + i * pitch for i in range(n)], pitch


def occupied(face, floor, bay):
    """A scattered set of rooms, some of them two bays wide."""
    seed = (face * 7919 + floor * 104729 + (bay // 2) * 1299709) % 1009
    if seed % 100 < 13:
        return True
    return (face * 31 + floor * 57 + bay * 83 + floor * bay * 13) % 100 < 9


def bow(m, w, s, z, h, top=True, under=True):
    """Half-octagon panel in front of the wall plane."""
    p = [w.xy(s - 1.06, -.3), w.xy(s - 1.06, .02), w.xy(s - .56, BOW),
         w.xy(s + .56, BOW), w.xy(s + 1.06, .02), w.xy(s + 1.06, -.3)]
    for a, b in zip(p[1:4], p[2:5]):
        m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), STONE)
    if top:
        m.quad(*[(*q, z + h) for q in (p[1], p[2], p[3], p[4])], STONE)
        m.quad(*[(*q, z + h) for q in (p[0], p[1], p[4], p[5])], STONE)
    if under:
        m.quad(*[(*q, z) for q in (p[4], p[3], p[2], p[1])], PIER)


def scallop(walls):
    ring = []
    for w in walls:
        ring.append(w.xy(0))
        for s in bays(w.length)[0]:
            ring += [w.xy(s - 1.06, .02), w.xy(s - .56, BOW), w.xy(s + .56, BOW), w.xy(s + 1.06, .02)]
    return ring


def tower(m, walls):
    inner = rectangle(0, 0, 2 * X - .7, 2 * Y - .7)
    m.sides(inner, BASE, inner, TOP, PANE)
    for face, w in enumerate(walls):
        centres, pitch = bays(w.length)
        # Continuous flush piers between the recessed windows.
        for i in range(len(centres) + 1):
            s = centres[0] + (i - .5) * pitch
            wide = pitch - 2.12
            w.panel(s, BASE, wide, TOP - BASE, PIER, 0)
            if m.detail:
                for e, d in ((-wide / 2, 1), (wide / 2, -1)):
                    a, b = w.xy(s + e, -.35), w.xy(s + e, 0)
                    if d < 0:
                        a, b = b, a
                    m.quad((*a, BASE), (*b, BASE), (*b, TOP), (*a, TOP), PIER)
        for f in range(FLOORS):
            z = BASE + f * STEP
            for i, s in enumerate(centres):
                if m.detail:
                    bow(m, w, s, z, SILL)
                    w.panel(s, z + SILL + .42, 1.7, .07, FRAME, .12)
                else:
                    w.panel(s, z, 2.12, SILL, STONE, .28)
                if occupied(face, f, i):
                    room = warm('c9a878') if (f + i) % 3 else window('8b9aa0')
                    w.panel(s, z + SILL + .06, 1.86, STEP - SILL - .14, room, -.31)


def corners(m):
    """Glazed corners turn without a post, over plain grooved panels."""
    size = X - 10.62
    for sx in (-1, 1):
        for sy in (-1, 1):
            ring = rectangle(sx * (X - size / 2 + .04), sy * (Y - size / 2 + .04), size, size)
            pane = rectangle(sx * (X - size / 2 - .1), sy * (Y - size / 2 - .1), size, size)
            keep = [i for i, (a, b) in enumerate(edges(ring))
                    if (a[0] == b[0] and a[0] * sx > X) or (a[1] == b[1] and a[1] * sy > Y)]
            for i in keep:
                a, b = pane[i], pane[(i + 1) % 4]
                m.quad((*a, BASE), (*b, BASE), (*b, TOP), (*a, TOP), PANE)
            for f in range(FLOORS):
                z = BASE + f * STEP
                for i in keep:
                    a, b = ring[i], ring[(i + 1) % 4]
                    m.quad((*a, z), (*b, z), (*b, z + SILL), (*a, z + SILL), STONE)
                    if m.detail:
                        w = m.wall(a, b)
                        w.panel(w.length / 2, z + SILL - .42, w.length, .09, FRAME, .02)
                if m.detail:
                    m.cap(ring, z + SILL, STONE)
                    m.cap(ring[::-1], z, PIER)
                if (f * 5 + sx * 3 + sy * 7) % 11 == 0:
                    for i in keep:
                        w = m.wall(pane[i], pane[(i + 1) % 4])
                        w.panel(w.length / 2, z + SILL + .06, w.length - .24, STEP - SILL - .14,
                                warm('c9a878'), .03)


def crown(m, walls):
    outline = scallop(walls)
    if not m.detail:
        outline = rectangle(0, 0, 2 * X + .56, 2 * Y + .56)
    inside = rectangle(0, 0, 2 * X - .8, 2 * Y - .8)
    m.sides(outline, TOP, outline, RIM, STONE)
    m.cap(outline, RIM, COPING, [inside[::-1]])
    m.sides(inside[::-1], DECK, inside[::-1], RIM, PIER)
    m.cap(inside, DECK, metal('b3aca3'))
    m.cap(outline[::-1], TOP, PIER)


def penthouse(m):
    """Chamfered screen: a north plant deck, a raised centre and an open south well."""
    x0, x1, y0, y1, c = -5.4, 6.2, -14.6, 14.3, 1.5
    ring = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c),
            (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    mid = (x0 + x1) / 2, (y0 + y1) / 2
    inner = [(mid[0] + (x - mid[0]) * .94, mid[1] + (y - mid[1]) * .976) for x, y in ring]
    m.sides(ring, DECK, ring, 78.9, STONE)
    m.cap(ring, 78.9, COPING, [inner[::-1]])
    m.sides(inner[::-1], DECK + .1, inner[::-1], 78.9, PIER)
    m.cap(inner, DECK + .1, metal('565b5e'))
    w = x1 - x0 - .8
    # Plant deck and raised block, a little below and above the screen.
    m.box(mid[0], 9.0, 77.6, w, 9.2, .6, metal('a9a7a1'))
    m.box(mid[0], 2.7, 76, w, 9.6, 3.6, STONE, top=metal('c9c5bc'))
    m.box(mid[0], -4.2, 76, w, 3.6, 2.2, metal('bdb8ae'))
    # Cooling plant in the open well.
    for x in (-2.7, 2.0):
        m.box(x + .4, -10.2, DECK + .1, 3.3, 5.4, 3.9, metal('747c80'))
    if m.detail:
        for x in (-2.7, 2.0):
            for y in (-11.6, -8.8):
                m.column(x + .4, y, DECK + 4, 1.05, .35, metal('4d5559'), 10)
        m.box(1.9, 11.0, 78.2, 5.6, 2.9, .75, metal('8d7069'))
        m.box(-3.4, 11.0, 78.2, 1.7, 2.2, 1.2, metal('c5c1b8'))
        for x in (-2.3, .4, 3.1):
            m.box(x, -17.1, DECK, 1.1, .8, .5, COPING, bottom=False)


def base(m, walls):
    core = rectangle(0, 0, 2 * X - 1.3, 2 * Y - 1.3)
    m.sides(core, -1, core, BASE, PANE)
    for face, w in enumerate(walls):
        centres, pitch = bays(w.length)
        groups = (2, 2, 3, 2, 2) if len(centres) == 11 else (2, 3, 2)
        cuts, k = [centres[0] - pitch / 2], 0
        for n in groups:
            k += n
            cuts.append(centres[0] + (k - .5) * pitch)
        for s in cuts:
            w.box(s, -1, .95, .75, BASE + 1, PIER, out=-.3)
        # Belt over the shops, and the head that carries the tower.
        w.box(w.length / 2, 5.0, w.length, .7, 1.05, STONE, out=-.31)
        w.box(w.length / 2, 9.7, w.length, .7, .62, STONE, out=-.31)
        for g, (a, b) in enumerate(zip(cuts, cuts[1:])):
            s, wide = (a + b) / 2, b - a - .95
            entry = face == 1 and g == 2
            if entry or (face + g * 2) % 3 == 0:
                part = wide if entry else wide * .46
                w.panel(s - (wide - part) / 2, .5, part, 3.4, warm('c39c68'), -.6)
            if (face * 3 + g) % 4 == 1:
                w.panel(s + wide * .25, 6.4, wide * .46, 3.0, warm('c9a878'), -.6)
            if m.detail:
                for t in range(1, 4):
                    w.panel(a + .475 + wide * t / 4, 0, .09, 9.7, FRAME, -.57)
                w.panel(s, 3.95, wide, .1, FRAME, -.56)
                for z in (6.55, 6.9, 7.2):
                    w.panel(s, z, wide, .05, FRAME, -.02)
        if face == 1:
            m.light(*w.xy(w.length / 2, 1.5), 3.6, 6, 'ffcf94')


def build(m):
    walls = m.walls(rectangle(0, 0, 2 * X, 2 * Y))   # south, east, north, west
    base(m, walls)
    tower(m, walls)
    corners(m)
    crown(m, walls)
    penthouse(m)
