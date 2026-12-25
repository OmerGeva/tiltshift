"""Gates Dell Complex · Austin, Texas. Two brick wings and a stepped glass atrium."""
from zlib import crc32

from art import ashlar, brick, clear_glass, curtain, glass, metal, rectangle, window

PLACE = dict(name='Gates Dell Complex', at=[-97.73645, 30.28626], angle=-4.95,
             group='attraction', order=80, view=[-8, -3, 12, 18.45, 56, 62], detail=67,
             replace=[[-6.3, .9, 6, 6]], anchor=[-6, -3, 33])

# Surveyed terrace and roof levels, metres above the Speedway side.
FLOORS = [0, 5.4, 9.7, 13.9, 18.2, 22.5]
EAVE, INNER, SCREEN, PLANT = 26.8, 27.9, 29.0, 31.4
SOFFIT = EAVE - .52
BASE = -3

BRICK = brick("b87a55")
STONE = ashlar("e2d1ae")
PANE = glass("3a4c54")
SLOT = "4b342b"
FRAME = metal("59605f")
BRONZE = metal("5b463c")
ROOF = "dcdad2"
FASCIA = metal("e6e2d8")
LOUVRE = metal("b9a294")
LOUVRE_DARK = metal("9d877b")
WOOD = "b07b49"
ROOMS = ("6f6a58", "77705c", "62645a")

# Counterclockwise walls. Shallow bays step out from the Speedway fronts.
NORTH = [(-41.8, 3.9), (46, 3.9), (46, 26), (-41.4, 26), (-41.4, 19.8),
         (-42.4, 19.8), (-42.4, 9.1), (-41.8, 9.1)]
SOUTH = [(-41.4, -32.4), (14.8, -32.4), (14.8, -10.3), (-41.4, -10.3), (-41.4, -16.5),
         (-42.4, -16.5), (-42.4, -28.2), (-41.4, -28.2)]


def occupied(wing, wall, floor, bay):
    """A fixed, sparse scatter of rooms, identical at both scales."""
    h = crc32(bytes((wing, wall, floor, bay)))
    return h % 100 < 16, ROOMS[(h >> 9) % 3]


def pier(m, w, s, z, top, width, paint, out=.3):
    a, b = s-width/2, s+width/2
    w.panel(s, z, width, top-z, paint, out)
    if m.detail:
        m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top), paint)
        m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, top), w.pt(b, top, out), paint)


def belt(m, w, z, h, paint, out):
    """A projecting course that closes neatly around outside corners."""
    if m.detail:
        w.box(w.length/2, z, w.length+2*out, out, h, paint, out/2)
    else:
        w.panel(w.length/2, z, w.length+2*out, h, paint, out)


def wing(m, plan, index, hidden):
    m.prism(plan, BASE, SOFFIT, PANE, cap=False)
    for k, w in enumerate(m.walls(plan)):
        n = round(w.length/2.95) if w.length > 2 else 0
        step = w.length/max(n, 1)
        inside = lambda s, i: i < 5 and k == hidden and -15.2 < w.xy(s)[0] < -3.6
        belt(m, w, BASE, .55-BASE, STONE, .34)
        for i, z in enumerate(FLOORS):
            low = z+(.85 if i else .55)
            high = FLOORS[i+1]-.55 if i < 5 else SOFFIT
            if i:
                belt(m, w, z-.55, 1.4, BRICK, .3)
                if m.detail:
                    belt(m, w, z-.55, .19, STONE, .43)
                belt(m, w, z+.66, .19, STONE, .43)
            for j in range(n+1):
                s = j*step
                if inside(s, i):
                    continue
                # Keep the corners glazed at the Speedway end.
                if (j == 0 and w.a[0] < -41) or (j == n and w.b[0] < -41):
                    continue
                wide = 1.12 if i else .92
                if j in (0, n):
                    s += (.5 if j == 0 else -.5)*wide
                pier(m, w, s, low, high, wide, BRICK if i else STONE)
            for j in range(n):
                s = (j+.5)*step
                if inside(s, i):
                    continue
                on, tint = occupied(index, k, i, j)
                if on:
                    w.panel(s, low+.08, step-1.3, high-low-.2, window(tint), .06)
                if m.detail and step > 3.5:
                    w.box(s, low, .13, .14, high-low, FRAME, .1)
                elif m.detail and not on and (j*5+i*3+k) % 7 == 0:
                    w.panel(s, high-1.05, step-1.3, 1, "a9aaa1", .06)  # drawn shade
        if m.detail:
            for j in range(1, n):
                foot = FLOORS[5]+.4 if inside(j*step, 0) else FLOORS[1]-.36
                for d in (-.23, .23):
                    w.panel(j*step+d, foot, .13, SOFFIT-foot, SLOT, .345)
        # Dark head frame below the eave.
        w.panel(w.length/2, SOFFIT-.2, w.length+.7, .2, FRAME, .37)


def roof(m, x0, x1, y0, y1, screen, plants, units):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    plan = rectangle(x, y, w, d)
    a, b, c, e = screen
    ring = rectangle((a+b)/2, (c+e)/2, b-a, e-c)
    m.sides(plan, SOFFIT, plan, EAVE, FASCIA)
    m.cap(plan, EAVE, ROOF, [ring])
    m.quad(*[(*p, SOFFIT) for p in plan[::-1]], WOOD)
    # Tan louvred enclosure around a lower service roof.
    inner = rectangle((a+b)/2, (c+e)/2, b-a-.5, e-c-.5)
    m.sides(ring, EAVE, ring, SCREEN, LOUVRE)
    m.cap(ring, SCREEN, LOUVRE, [inner])
    for p, q in zip(inner, inner[1:]+inner[:1]):
        m.quad((*q, INNER), (*p, INNER), (*p, SCREEN), (*q, SCREEN), LOUVRE_DARK)
    m.cap(inner, INNER, ROOF)
    if m.detail:
        for f in m.walls(ring):
            for z in (.5, 1.05, 1.6):
                f.panel(f.length/2, EAVE+z, f.length, .1, LOUVRE_DARK, .05)
    for u0, u1, v0, v1 in plants:
        u, v = (u0+u1)/2, (v0+v1)/2
        m.box(u, v, EAVE+.03, u1-u0, v1-v0, PLANT-EAVE-.03, LOUVRE, top="d2cfc6", bottom=False)
        if m.detail:
            for f in m.walls(rectangle(u, v, u1-u0, v1-v0)):
                for z in (2.7, 3.35, 4):
                    f.panel(f.length/2, EAVE+z, f.length, .1, LOUVRE_DARK, .05)
    if m.detail:
        for u, v, p, q, h in units:
            m.box(u, v, INNER, p, q, h, "a9adab", bottom=False)
        # Joists beneath the deep Speedway eave.
        for j in range(round(d/1.1)):
            m.box(x0+1.35, y0+.55+j*1.1, SOFFIT-.16, 2.1, .16, .15, "8d5d36", top=False)


def rail(m, a, b, z):
    w = m.wall(a, b)
    w.panel(w.length/2, z+.1, w.length, .85, clear_glass("a9c6c9"), 0)
    w.box(w.length/2, z+.98, w.length, .09, .08, FRAME)


def atrium(m):
    """Lounges retreat floor by floor above the Speedway entrance."""
    y0, y1, east = -10.3, 3.9, -3
    y, d = (y0+y1)/2, y1-y0
    edge = [-31.2, -27.4, -23.4, -19.7, -16.1]
    for i, x in enumerate(edge):
        z, top = FLOORS[i], FLOORS[i+1]
        front = x+.9
        w = m.wall((front, y1), (front, y0))
        skin = curtain("58757d")
        w.panel(d/2, z if i else BASE, d, top-.4-(z if i else BASE), skin, 0)
        # Edge beam and terrace, with the next storey set back behind it.
        back = edge[i+1]+.9 if i < 4 else east
        m.box((x+back)/2, y, top-.42, back-x, d, .42, BRONZE,
              top="cfc6b5" if i < 4 else ROOF)
        if i < 4:
            rail(m, (x+.15, y1), (x+.15, y0), top)
        if m.detail:
            for j in range(9):
                w.box(d*j/8, z, .13, .16, top-z-.42, FRAME, .08)
            w.box(d/2, z+2.75, d, .14, .1, FRAME, .08)
            if i:
                # Slim trellis over the outdoor tables.
                for j in range(4):
                    v = y0+1.6+j*(d-3.2)/3
                    m.box(x-1, v, z+2.76, 3.6, .09, .1, FRAME)
                    m.box(x-2.7, v, z, .09, .09, 2.76, FRAME)
                m.box(x-2.7, y, z+2.86, .09, d-3, .09, FRAME)
                for v in (y0+2.2, y1-2.2):
                    m.box(x-2.2, v, z, .6, 2, .48, "8d7f70")
                    m.box(x-2.2, v, z+.48, .5, 1.8, .42, "6d8551")
    # Courtyard elevation and the ends of the crossing bridges.
    w = m.wall((east, y0), (east, y1))
    w.panel(d/2, BASE, d, FLOORS[5]-.42-BASE, curtain("58757d"), 0)
    for z in FLOORS[1:5]:
        w.box(d/2, z-.4, d, .24, .5, BRONZE, .12)
    if m.detail:
        for j in range(9):
            w.box(d*j/8, 0, .13, .18, FLOORS[5]-.42, FRAME, .1)
    # Coping hides the join between the link roof and its glass.
    w.box(d/2, FLOORS[5], d, .3, .35, FASCIA, -.15)
    # Entry canopies and glazed doors on both approaches.
    for face, out in ((m.wall((edge[0]+.9, y1), (edge[0]+.9, y0)), 2.3), (w, 1.7)):
        face.box(d/2, 2.95, 6.4, out, .22, BRONZE, out/2+.18)
        if m.detail:
            for s in (-1.5, -.5, .5, 1.5):
                face.panel(d/2+s*1.02, .12, .94, 2.5, glass("2c3a40"), .2)
                face.panel(d/2+s*1.02+.33, 1, .05, .8, metal("c3c6c2"), .25)
        m.light(*face.pt(d/2, 2.7, out), 5.5, "ffd59a")


def build(m):
    wing(m, NORTH, 0, 0)
    wing(m, SOUTH, 1, 2)
    roof(m, -44.4, 46.3, 2.2, 27.2, (-38.5, 42.3, 6.3, 22.7),
         [(-14.4, -4, 5, 9.8), (36, 44, 6, 11.2)],
         [(-17, 14, 3.2, 3.4, .95), (30, 19.6, 2.8, 3, .95), (12, 14.5, 5, 2.6, .8)])
    roof(m, -44.4, 15.2, -34.3, -8.8, (-38.5, 11.4, -29.8, -13.7),
         [(-14.4, -4, -16, -12.2), (4, 12.2, -18, -12.2)],
         [(-22, -21, 3.4, 2.4, .9), (-5, -23, 4.4, 2.8, .8)])
    atrium(m)
