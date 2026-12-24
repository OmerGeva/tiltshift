"""Skyloft · 507 West 23rd Street, Austin, Texas."""
from art import clear_glass, glass, metal, rectangle, standing_seam, warm, water

PLACE = {'name': 'Skyloft',
 'at': [-97.7435326, 30.2862089],
 'angle': -4.08,
 'group': 'building',
 'view': [-1, 3, 25, 18.5, 59, 158],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-15, 8, 58.3]}

# Surveyed envelope. Storeys divide the recorded roof elevation above the street.
W, E, S, N = -17.75, 17.75, -32.05, 32.05
STREET, RISE, TOP = 4.6, 2.88, 58.3
BAY = 3.2
CREAM, PALE, GREY, SLATE = "ded8ca", "c1c0bc", "989a9c", "7c8085"
ROOF, FRAME = "d2cfc6", "34383d"
CONCRETE = "cbc4b5"
WOOD = "a56f48"


def floor(n):
    """Elevation of a numbered storey. The street is 1 and the main roof is 19."""
    return 0 if n == 1 else STREET+(n-2)*RISE


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(*key):
    """The same scattered rooms stay lit at both levels of detail."""
    h = 17
    for k in key:
        h = (h*131+int(k)*37+11) % 9973
    return h % 100 < 23


def pane(*key):
    return warm("5d7588") if occupied(*key) else glass("3f5b70")


def shell(m, ring, z, top, paint, skip=()):
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if i not in skip:
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def parapet(m, ring, z, paint, skip=(), h=.62):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length/2, z, w.length, .28, h, paint, -.14)
            if m.detail:
                w.panel(w.length/2, z+h-.13, w.length, .13, SLATE, .04)


def opening(m, w, s, n, key, width=1.12, height=1.52, tall=False):
    """A dark sash with a lower transom, set into the stucco."""
    z = floor(n)+.78
    if m.detail:
        w.panel(s, z-.09, width+.2, height+.18, FRAME, .035)
    w.panel(s, z, width, height, pane(*key, n, round(s*10)), .075)
    if m.detail:
        w.panel(s, z+height*.4, width, .07, FRAME, .1)
        if width > 1.5:
            w.panel(s, z, .07, height, FRAME, .1)


def column_of(m, w, s, floors, key, width=1.12):
    for n in floors:
        opening(m, w, s, n, (key,), width)


def glazing(m, w, a, b, n, key, z=None, h=None, split=1.25):
    """Large panes between a slab edge and a low transom."""
    z = floor(n)+.3 if z is None else z
    h = RISE-.38 if h is None else h
    count = max(1, round((b-a)/split))
    step = (b-a)/count
    rooms = max(1, round((b-a)/4))
    for r in range(rooms):
        u, v = a+(b-a)*r/rooms, a+(b-a)*(r+1)/rooms
        w.panel((u+v)/2, z, v-u, h, pane(key, n, r), .06)
    if m.detail:
        for j in range(count+1):
            w.panel(min(b-.04, max(a+.04, a+j*step)), z, .08, h, FRAME, .1)
        w.panel((a+b)/2, z+h*.25, b-a, .07, FRAME, .1)


def podium(m):
    ground = rect(W+1.35, E-.12, S+.1, N-2.6)
    shell(m, ground, -3, STREET, "6f6d69")
    for i, w in enumerate(m.walls(ground)):
        if i in (2, 3):
            count = round(w.length/4.4)
            for j in range(count):
                a, b = w.length*j/count+.24, w.length*(j+1)/count-.24
                p = warm("6b7b80") if (j*5+i) % 7 in (0, 3, 5) else glass("3a4b55")
                w.panel((a+b)/2, .25, b-a, 3.75, p, .05)
                if m.detail:
                    for q in (.33, .67):
                        w.panel(a+(b-a)*q, .25, .07, 3.75, FRAME, .08)
                    w.panel((a+b)/2, 2.95, b-a, .08, FRAME, .08)
    # Alley service doors, sized by eye.
    alley = m.walls(ground)[1]
    for s, wide in ((8, 6.2), (19, 3.4)):
        alley.panel(s, 0, wide, 3.5, SLATE, .05)
    ring = rect(W, E, S, N)
    z, top = STREET, floor(7)
    shell(m, ring, z, top, PALE)
    m.quad((W, N, z), (E, N, z), (E, S, z), (W, S, z), WOOD)
    m.cap(ring, top, ROOF)
    parapet(m, ring, top, GREY)
    south, east, north, west = m.walls(ring)
    h = top-z

    # 23rd Street, measured from the alley corner. A blank fin marks the entry.
    north.panel(10.6, z, 12.2, h, GREY, .02)
    north.panel(23.0, z, 5.2, h, GREY, .02)
    for n in range(2, 7):
        glazing(m, north, .25, 3.5, n, 1)
        glazing(m, north, 31.35, 35.32, n, 2)
        for k, s in enumerate((6.1, 9.2, 13.2, 16.6)):
            opening(m, north, s, n, (3, k), 1.9 if n == 2 and k == 3 else 1.12)
        opening(m, north, 22.6, n, (4,), 1.9 if n == 2 else 1.12)
        opening(m, north, 26.7, n, (5,))
    north.box(19.6, z, .36, 1.75, h+2.7, metal("8e9699"), .86)

    # Nueces Street, measured from the 23rd Street corner.
    west.panel(15.9, z, 3.3, h, SLATE, .02)
    west.panel(38.05, z, 15.3, h, SLATE, .02)
    west.panel(53.6, z, 6.3, h, GREY, .02)
    for n in range(2, 7):
        glazing(m, west, .18, 3.9, n, 2)
        glazing(m, west, 60.1, 63.7, n, 6)
        for k, s in enumerate((6.1, 9.3, 12.5, 15.8, 32.2, 35.4, 38.6, 41.8, 45, 48.2, 51.8, 55, 58.2)):
            opening(m, west, s, n, (7, k))
        for k in range(18):
            opening(m, east, 2.7+k*3.45, n, (8, k))
        for k in range(8):
            opening(m, south, 3+k*4.2, n, (9, k))
    if m.detail:
        for n in range(3, 7):
            for w in (north, west):
                w.panel(w.length/2, floor(n), w.length, .045, "8f9092", .03)
    # Deep dark slab edges tie the two glazed street corners together.
    for n in range(2, 8):
        north.panel(33.4, floor(n)-.1, 4.2, .36, FRAME, .12)
        west.panel(2.05, floor(n)-.1, 4.1, .36, FRAME, .12)

    # The timber soffit continues outside as a canopy around the corner.
    for x0, x1, y0, y1 in ((W-1.9, -.6, N, N+2.1), (W-1.9, W, 19.2, N)):
        x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        m.box(x, y, STREET-.18, w, d, .42, metal(FRAME), top="5b5e60")
        m.box(x, y, STREET-.25, w-.2, d-.2, .065, WOOD, top=False)
    for x in (-17.2, -10.4, -3.6, 3.2, 10, 17):
        m.box(x, N-.6, -3, .62, .62, STREET+3, CONCRETE, top=False, bottom=False)
    for y in (23.4, 17, -4.8, -11.6, -18.4, -25.2, -31.4):
        m.box(W+.5, y, -3, .55, .62, STREET+3, CONCRETE, top=False, bottom=False)
    for x in (-14, -7, 0):
        m.light(x, N-.8, 3.9, 4.8, "ffc282")
    m.light(W+.4, 20.8, 3.9, 4.2, "ffc282")
    # Young trees along both walks. Species and spacing are approximate.
    with m.drape():
        for j, y in enumerate((23, 13.5, 4, -6, -15.5, -25)):
            m.tree(W-3, y, .1, 4.9+j % 3*.45, "oak")
        for j, x in enumerate((-9, 4, 13)):
            m.tree(x, N+4, .1, 5+j % 2*.5, "oak")


def terraces(m, front):
    """Three stepped tiers toward 23rd Street, each with an open lounge deck."""
    # Seven and eight, then nine and ten.
    for low, high, x0, x1, y1, key in ((7, 9, W+3.0, E-.1, N-BAY, 20),
                                       (9, 11, W+3.15, E-.2, N-2*BAY, 30)):
        z, top = floor(low), floor(high)
        ring = rect(x0, x1, front, y1)
        shell(m, ring, z, top, CREAM, (0,))
        m.cap(ring, top, ROOF)
        parapet(m, ring, top, CREAM, (0,))
        _, east, north, west = m.walls(ring)
        for n in range(low, high):
            opening(m, north, 2.2, n, (key,))
            opening(m, north, 4.9, n, (key+1,))
            glazing(m, north, 7.1, 14.1 if low == 9 else 21.4, n, key+2)
            if low == 9:
                glazing(m, north, 14.8, 21.4, n, key+3)
            opening(m, north, 23.3, n, (key+4,))
            if low == 9:
                opening(m, north, 26.2, n, (key+5,), .8)
            opening(m, north, north.length-1.9, n, (key+6,), 1.75)
            for k in range(int((west.length-1)/3.4)):
                opening(m, west, 2.2+3.4*k, n, (key+7, k))
                opening(m, east, east.length-2.2-3.4*k, n, (key+8, k))
        # Dark shade frame across the terrace between the paired storeys.
        z = floor(low+1)+.02
        north.box(15.2, z, 17.2, 1.75, .2, metal("675850"), .88)
        if m.detail:
            for s in (6.8, 12.4, 18, 23.6):
                north.box(s, floor(low), .13, .13, RISE, FRAME, 1.65)

    x0, x1, y1 = W+3.4, E-.3, N-4*BAY
    split = (-2.2, 3.3)
    z, mid, top = floor(11), floor(13), floor(16)
    base = rect(x0, x1, front, y1)
    shell(m, base, z, mid, CREAM, (0,))
    m.quad((split[0], front, mid), (split[1], front, mid), (split[1], y1, mid), (split[0], y1, mid), ROOF)
    for a, b in ((x0, split[0]), (split[1], x1)):
        ring = rect(a, b, front, y1)
        shell(m, ring, mid, top, CREAM, (0,))
        m.cap(ring, top, ROOF)
        parapet(m, ring, top, CREAM, (0,))
    _, east, north, west = m.walls(base)
    for n in range(11, 16):
        opening(m, north, 2.1, n, (40,))
        opening(m, north, north.length-1.8, n, (41,))
        opening(m, north, 27, n, (42,), .62, .74)
        opening(m, west, 2.5, n, (43,))
        opening(m, east, east.length-2.5, n, (44,))
        if n > 12:
            for k, s in enumerate((8.2, 11.4)):
                opening(m, north, s, n, (45, k), 1.5)
            opening(m, north, 22.6, n, (46,), 1.5)
    lounge = rect(-7.9, 10.5, y1, y1+1.25)
    shell(m, lounge, z, mid+.4, CREAM, (0,))
    m.cap(lounge, mid+.4, ROOF)
    face = m.walls(lounge)[2]
    for n in (11, 12):
        glazing(m, face, .35, 18.05, n, 47, split=1.5)
    return split


def tower(m, front, split):
    x0, x1 = W+3.2, E-.02
    back = front-4.8
    deck = (7.2, -20.4)
    z, notch, pool, roof = floor(7), floor(13), floor(18), floor(19)
    whole = rect(x0, x1, S, front)
    cut = [(x0, S), (x1, S), (x1, front), (split[1], front), (split[1], back),
           (split[0], back), (split[0], front), (x0, front)]
    crown = [(x0, S), (deck[0], S), (deck[0], deck[1]), (x1, deck[1])]+cut[2:]
    shell(m, whole, z, notch, CREAM)
    m.quad((split[0], back, notch), (split[1], back, notch), (split[1], front, notch),
           (split[0], front, notch), ROOF)
    shell(m, cut, notch, pool, CREAM)
    shell(m, crown, pool, roof, CREAM)
    m.quad((deck[0], S, pool), (x1, S, pool), (x1, deck[1], pool), (deck[0], deck[1], pool), "d9d2c4")
    # An open light court continues well below the roof.
    well = rect(-2.5, 3.1, -14.2, -3)
    m.cap(crown, roof, ROOF, [well[::-1]])
    bottom = floor(11)
    shell(m, well[::-1], bottom, roof, "bbb6aa")
    m.cap(well, bottom, "77746d")
    parapet(m, crown, roof, CREAM)
    if m.detail:
        for w in m.walls(well[::-1]):
            for n in range(14, 19):
                for s in (w.length*.28, w.length*.72):
                    opening(m, w, s, n, (60,), .95)

    south, east, north, west = m.walls(whole)
    # Muted vertical bands organize the pale tower over Nueces Street.
    for s in (22.3, 38.3):
        west.panel(s, z+.7, 1.9, roof-z-.7, GREY, .018)
    for n in range(7, 19):
        for k in range(10):
            opening(m, west, 13+k*3.2-(.48 if k % 2 else 0), n, (61, k))
        for k in range(13):
            if n < 18 or 1.8+k*3.4 > 12.2:
                opening(m, east, 1.8+k*3.4, n, (62, k))
        for k in range(8):
            if n < 18 or 2.4+k*3.9 < 20:
                opening(m, south, 2.4+k*3.9, n, (63, k))
        if n > 15:
            opening(m, north, 2.2, n, (64,))
            opening(m, north, 7.8, n, (65,))
            opening(m, north, 11.8, n, (66,), 1.6)
            opening(m, north, 22.4, n, (67,), 1.5)
    inner = m.wall((split[1], back), (split[0], back))
    inner.panel(inner.length/2, notch, inner.length, roof-notch, PALE, .02)
    for n in range(13, 19):
        for s in (1.45, 4.05):
            opening(m, inner, s, n, (68,), 1.05)

    # Corner pool, one storey beneath the main roof.
    x, y = 13.1, -28.5
    m.box(x, y, pool+.02, 6.7, 4.1, .34, "f0eadb", bottom=False)
    m.quad(*[(*p, pool+.4) for p in rectangle(x, y, 5.9, 3.3)], water("3eb6b8"))
    ring = rect(deck[0], x1, S, deck[1])
    for i in (0, 1):
        w = m.walls(ring)[i]
        w.panel(w.length/2, pool, w.length, 1.25, clear_glass("a9c5cc"), -.06)
        w.box(w.length/2, pool+1.25, w.length, .1, .09, FRAME, -.06)
    m.light(x, y, pool+1.2, 6, "72dcdf")
    if m.detail:
        for j in range(5):
            m.box(8.6+j*1.75, -22.6, pool+.02, .72, 1.9, .34, "f8f3e8", bottom=False)
        # Slender shade frame on the alley edge of the deck.
        for yy in (-31.2, -26, -21.2):
            m.box(17.1, yy, pool, .14, .14, 2.65, FRAME)
            m.box(16.1, yy, pool+2.65, 2.1, .14, .14, FRAME)
        for xx in (15.1, 16.1, 17.1):
            m.box(xx, -26.2, pool+2.79, .12, 10.4, .12, FRAME)

    # Long roof room above the alley, condenser racks and exhaust runs.
    m.box(14.1, -9.6, roof, 6.5, 20.8, 2.35, CREAM, top=ROOF, bottom=False)
    m.box(14.1, 3.6, roof, 6.3, 4.6, .16, SLATE, bottom=False)
    for xs, y, length in (((-9.8, -8.4, -6.2, -4.9), -6.7, 8.6), ((-.6, .8, 2.7, 4.2), -21.6, 9.4)):
        for x in xs:
            if m.detail:
                m.box(x, y, roof, .62, length, .26, SLATE, bottom=False)
                n = round(length/1.2)
                for j in range(n):
                    m.box(x, y+length*((j+.5)/n-.5), roof+.26, .86, .88, .96, metal("9ba1a2"),
                          top="656b6e", bottom=False)
            else:
                m.box(x, y, roof, .84, length, 1.22, "8b9192", bottom=False)
    m.box(-7.2, 3, roof, 8.2, 1.1, .92, metal("bcc3c4"), bottom=False)
    m.box(8.5, -3.5, roof, .9, 9.5, .9, metal("b5bdbf"), bottom=False)
    m.box(7, -9.4, roof, 3.7, 1.8, 1.7, metal("858d90"), bottom=False)


def stair(m):
    """Concrete and folded metal shaft under its tilted north visor."""
    x0, x1 = W-.18, W+5.7
    south, joint, north = 1.6, 9, 14.4
    zinc = standing_seam("89939b")
    under = TOP-1.25
    m.sides(rect(x0+.03, x1, joint, north), -3, rect(x0+.03, x1, joint, north), under, CONCRETE)
    m.sides(rect(x0, x1, south, joint), -3, rect(x0, x1, south, joint), under, zinc)
    # Profile in north and height, extruded between east and west.
    side = [(south, under), (north, under), (north+2.7, TOP-2.6), (north+2.7, TOP), (south, TOP)]
    a, b = x0-.04, x1+.04
    for i, j, k in ((0, 1, 4), (1, 3, 4), (1, 2, 3)):
        p, q, r = side[i], side[j], side[k]
        m.tri((a, *p), (a, *r), (a, *q), zinc)
        m.tri((b, *p), (b, *q), (b, *r), zinc)
    for (y, z), (v, t) in zip(side, side[1:]+side[:1]):
        m.quad((a, y, z), (a, v, t), (b, v, t), (b, y, z), ROOF if z == t == TOP else metal("69737b"))
    face = m.wall((x0+.03, north), (x0+.03, joint))
    end = m.wall((x1, north), (x0+.03, north))
    plate = m.wall((x0, joint), (x0, south))
    s, wide = 4.1, 2.45
    face.panel(s, .3, wide+.16, under-.5, FRAME, .035)
    for n in range(1, 20):
        z = floor(n)+.38
        h = (floor(n+1) if n < 19 else under)-z-.12
        p = warm("6d8794") if n % 5 not in (1, 3) else glass("496b7e")
        face.panel(s, z, wide-.1, h, p, .075)
        if m.detail:
            for q in (-.42, .42):
                face.panel(s+q, z, .06, h, FRAME, .1)
            face.panel(s, z+h*.28, wide, .06, FRAME, .1)
            face.panel(1.42, floor(n), 2.8, .055, "9c968a", .025)
            end.panel(end.length/2, floor(n), end.length, .055, "9c968a", .025)
    if m.detail:
        for u in (1.2, 2.45):
            face.panel(u, 0, .045, under, "a7a194", .027)
        for u in (1.9, 3.9):
            end.panel(u, floor(7), .045, under-floor(7), "a7a194", .027)
    offsets = (3.6, 5.8, 4.5, 5.4, 3.9, 5.5, 4.6)
    for n in range(2, 19):
        u = offsets[n % 7]
        plate.panel(u, floor(n)+.8, .3, 2.05, "5b4c47", .035)
        if m.detail:
            plate.panel(u, floor(n)+.8, .25, .75, glass("426176"), .06)


def build(m):
    front = N-6*BAY
    podium(m)
    split = terraces(m, front)
    tower(m, front, split)
    stair(m)
