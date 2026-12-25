"""1825 K Street: bronze blades, twin projecting bays and a stepped top floor."""
from zlib import crc32
from art import glass, lit, metal, warm, window

PLACE = dict(
    name="1825 K Street",
    at=[-77.042585, 38.9029213],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 2, 8, 8]],
    view=[0, -6, 24, 18.35, 47, -20],
)

# Storeys: a tall lobby, then eleven equal floors. The twelfth steps back.
LOBBY = 4.9
FLOOR = 3.345
STEP = LOBBY + 10*FLOOR
ROOF = LOBBY + 11*FLOOR
UPPER = 46.4
MAST = 52.4
FRONT = -16.5

bronze = "4b3c33"
blade = metal("76594a")
pane = glass("4b7188")
rooms = [window("5d7c8d"), window("6a8290"), window("8d8b80")]
buff = "aaa091"
sill = "cfc4b0"
gravel = "b5a78e"
steel = metal("b4b8b6")
unit = "a9afad"


def busy(*key, share):
    """A repeatable choice of occupied rooms, equal at both detail levels."""
    return crc32(repr(key).encode()) % 100 < share


def curtain_wall(m, w, floors, name, ends=(True, True)):
    """Narrow glazing between deep vertical blades on a dark bronze ground."""
    n = max(1, round(w.length/1.5))
    step = w.length/n
    top = LOBBY + floors*FLOOR
    for j in range(floors):
        z = LOBBY + j*FLOOR + .95
        w.panel(w.length/2, z, w.length, 2.12, pane, .04)
        for k in range(n):
            if busy(name, j, k//2, share=11):
                w.panel(step*(k+.5), z+.04, step-.16, 2.04,
                        rooms[(j+k//2) % 3], .075)
        if m.detail:
            w.panel(w.length/2, z+1.42, w.length, .07, bronze, .095)
    # Every blade up close, every second one from afar.
    for k in range(0, n+1, 1 if m.detail else 2):
        if (k == 0 and not ends[0]) or (k == n and not ends[1]):
            continue
        w.box(step*k, LOBBY-.1, .13 if m.detail else .2, .3, top-LOBBY+.45, blade, .15)


def punched(m, w, floors, name):
    """Plain side and court elevations with one window per structural half bay."""
    n = max(1, round(w.length/3.1))
    step = w.length/n
    for j in range(floors):
        z = LOBBY + j*FLOOR + .95
        for k in range(n):
            tint = rooms[(j+k) % 3] if busy(name, j, k, share=10) else pane
            w.panel(step*(k+.5), z, 1.95, 1.85, tint, .05)
            if m.detail:
                w.panel(step*(k+.5), z-.14, 2.15, .14, sill, .09)
                w.panel(step*(k+.5), z, .08, 1.85, bronze, .09)


def coping(m, a, b, z, tint):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .28, .35, tint, -.14)


def frame(m, x0, x1, y0, y1, z, h, r):
    """Open steel dunnage left standing above the roof."""
    n = 4 if m.detail else 3
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.edge(ring, z+h, r, steel, n)
    for p in ring:
        m.beam((*p, z), (*p, z+h), r, steel, n)


def mast(m, x, y, z, top):
    n = 5 if m.detail else 3
    m.beam((x, y, z), (x, y, top), .1, steel, n, .055)
    if m.detail:
        for dx, dy in ((1.1, .3), (-.8, .9), (-.3, -1.1)):
            m.beam((x+dx, y+dy, z), (x, y, z+1.9), .06, steel, 3)
        m.beam((x-.65, y, top-.8), (x+.65, y, top-.8), .04, steel, 4)
        m.beam((x, y-.5, top-1.5), (x, y+.5, top-1.5), .04, steel, 4)


def condenser(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, unit, bottom=False)
    if m.detail:
        m.column(x, y, z+h, min(w, d)*.36, .07, "4f585b", 10)


def build(m):
    # The T-shaped tower. Neighbours cover the two outer flanks.
    tower = [(-26.7, FRONT), (26.8, FRONT), (26.8, 2.7), (15.6, 2.7),
             (15.6, 21.5), (-15.6, 21.5), (-15.6, 2.7), (-26.7, 2.7)]
    south = m.wall(tower[0], tower[1])
    m.quad(south.pt(0, LOBBY), south.pt(53.5, LOBBY),
           south.pt(53.5, ROOF), south.pt(0, ROOF), bronze)
    for i, (a, b) in enumerate(zip(tower[1:], tower[2:]+tower[:1])):
        w = m.wall(a, b)
        low = STEP if i == 3 else -1.2
        m.quad(w.pt(0, low), w.pt(w.length, low),
               w.pt(w.length, ROOF), w.pt(0, ROOF), buff)
    m.cap(tower, ROOF, gravel)
    for a, b in zip(tower, tower[1:]+tower[:1]):
        coping(m, a, b, ROOF, bronze if a == tower[0] else sill)

    # Eleven storeys at the back, with a terrace beside the twelfth.
    rear = [(15.6, 21.5), (15.6, 24.7), (-15.6, 24.7), (-15.6, 21.5)]
    for a, b in zip(rear, rear[1:]):
        w = m.wall(a, b)
        m.quad(w.pt(0, -1.2), w.pt(w.length, -1.2),
               w.pt(w.length, STEP), w.pt(0, STEP), buff)
        coping(m, a, b, STEP, sill)
    m.cap(rear, STEP, "b9b3a5")

    punched(m, m.wall((26.8, 2.7), (15.6, 2.7)), 11, "ne")
    punched(m, m.wall((15.6, 2.7), (15.6, 21.5)), 11, "e")
    punched(m, m.wall((15.6, 24.7), (-15.6, 24.7)), 10, "n")
    punched(m, m.wall((-15.6, 21.5), (-15.6, 2.7)), 11, "w")
    punched(m, m.wall((-15.6, 2.7), (-26.7, 2.7)), 11, "nw")
    top = m.wall((15.6, 21.5), (-15.6, 21.5))
    for k in range(10):
        top.panel(3.12*(k+.5), STEP+.95, 1.95, 1.85,
                  rooms[k % 3] if k in (2, 7) else pane, .05)

    # K Street. Both bays stop one floor below the roof.
    bays = [(-21.15, -3.3), (3.3, 20.9)]
    for n, (a, b) in enumerate(bays):
        ring = [(a, FRONT), (a, -19.48), (b, -19.48), (b, FRONT)]
        for i, (p, q) in enumerate(zip(ring, ring[1:])):
            w = m.wall(p, q)
            m.quad(w.pt(0, LOBBY-.45), w.pt(w.length, LOBBY-.45),
                   w.pt(w.length, STEP), w.pt(0, STEP), bronze)
            curtain_wall(m, w, 10, ("bay", n, i), (i == 1, i == 1))
            coping(m, p, q, STEP, bronze)
        m.cap(ring, STEP, gravel)
        m.cap(ring[::-1], LOBBY-.45, "80776b")
        # Upper glazing of the setback floor behind each bay.
        w = m.wall((a, FRONT), (b, FRONT))
        w.panel(w.length/2, STEP+.95, w.length, 2.12, pane, .04)
        count = round(w.length/1.5)
        for k in range(count):
            if busy("top", n, k//2, share=12):
                w.panel(w.length*(k+.5)/count, STEP+.99, 1.3, 2.04, rooms[k % 3], .075)
        for k in range(0, count+1, 1 if m.detail else 2):
            w.box(w.length*k/count, STEP+.36, .13, .3, FLOOR, blade, .15)
        for k in range(4):
            m.box(a+.5+(b-a-1)*k/3, -19.05, -1.2, .62, .62, LOBBY+.75, bronze,
                  top=False, bottom=False)
    for n, (a, b) in enumerate([(-26.7, -21.15), (-3.3, 3.3), (20.9, 26.8)]):
        curtain_wall(m, m.wall((a, FRONT), (b, FRONT)), 11, ("recess", n),
                     (n != 1, n != 1))

    # Shopfronts sit back under the tower. The garage ramp is at the west end.
    shop = m.wall((-26.7, -15.6), (26.8, -15.6))
    m.quad(shop.pt(0, -1.2), shop.pt(53.5, -1.2),
           shop.pt(53.5, LOBBY), shop.pt(0, LOBBY), "5b5149")
    m.quad((-26.7, -15.6, LOBBY), (26.8, -15.6, LOBBY),
           (26.8, FRONT, LOBBY), (-26.7, FRONT, LOBBY), "80776b")
    for x in (-26.7, 26.8):
        a, b = ((x, -15.6), (x, FRONT)) if x < 0 else ((x, FRONT), (x, -15.6))
        w = m.wall(a, b)
        m.quad(w.pt(0, -1.2), w.pt(w.length, -1.2),
               w.pt(w.length, LOBBY), w.pt(0, LOBBY), bronze)
    shop.panel(2.9, -1, 4.6, 4.2, "292b2d", .05)
    for k in range(11):
        s = 7.8 + 4.25*k
        shop.panel(s, .35, 3.7, 3.45, warm("8a8375") if k in (1, 4, 8) else pane, .05)
        if m.detail:
            shop.panel(s, .35, .1, 3.45, bronze, .1)
            shop.panel(s, 2.85, 3.7, .1, bronze, .1)
    # A broad blank canopy marks the central door.
    m.box(0, -19.3, 3.5, 6.1, 5.6, .75, metal("393634"))
    m.box(0, -19.3, 3.42, 4.6, 3.9, .07, lit("ffdca6"), top=False)
    m.light(0, -20, 3.2, 7, "ffc98c")

    # Broad plant storey, flush with the rear wing and wider over the front.
    plant = [(-16.7, -7.3), (16.3, -7.3), (16.3, 2.7), (15.6, 2.7),
             (15.6, 10.4), (-15.6, 10.4), (-15.6, 2.7), (-16.7, 2.7)]
    m.prism(plant, ROOF, UPPER-.3, "a69a87", cap=gravel)
    for a, b in zip(plant, plant[1:]+plant[:1]):
        w = m.wall(a, b)
        if w.length > 2:
            w.box(w.length/2, UPPER-.3, w.length, .24, .3, sill, -.12)
    if m.detail:
        for a, b in ((0, 1), (4, 5)):
            w = m.wall(plant[a], plant[b])
            for k in range(1, 8):
                w.panel(w.length*k/8, ROOF+.4, .09, 4, "867b6b", .04)
            w.panel(w.length*.31, ROOF+.35, 1.1, 2.2, "655d53", .06)

    # Four-fan cooling tower in the north-east corner.
    z = UPPER-.3
    m.box(10.5, 7.1, z, 9.1, 5.3, .08, "4c4f4e", bottom=False)
    m.box(10.8, 6.8, z+.08, 7.8, 3, 1.9, unit, bottom=False)
    for k in range(4):
        x = 7.9 + 1.93*k
        m.column(x, 6.8, z+1.98, .86, .3, steel, 14 if m.detail else 6, cap="42494b")
        if m.detail:
            for d in ((.7, 0), (0, .7)):
                m.beam((x-d[0], 6.8-d[1], z+2.32), (x+d[0], 6.8+d[1], z+2.32), .05, steel, 4)
    m.rail([(6.7, 9.2, z+1.2), (13.8, 9.2, z+1.2)], .16, steel, 5 if m.detail else 3)
    if m.detail:
        m.rail([(6.8, 6.6, z+.3), (3.7, 6.6, z+.3), (.2, 5.5, z+.3),
                (-6.6, 5.5, z+.3), (-6.6, -3, z+.3)], .11, steel, 5)
    for x in (-1.7, 1.9):
        m.box(x, -5.4, z, 2.8, 1.3, .4, sill, top=glass("506d7b"), bottom=False)
    for x, y in ((-14.1, 8.5), (-1.6, 8)):
        m.column(x, y, z, .28, .6, steel, 8 if m.detail else 5)
        m.column(x, y, z+.6, .55, .4, steel, 10 if m.detail else 5, upper=.15)
    m.box(10.6, -2.3, z, 2, 2, .7, "585f60", bottom=False)
    for x, y, top in ((-9.7, -1, MAST), (8.3, -.9, MAST-.9), (-14.8, -2, MAST-2.6)):
        mast(m, x, y, z, top)
    mast(m, 20.8, -7.6, ROOF, ROOF+6)

    # Two exposed steel frames, one with splayed cross beams.
    m.box(-15.4, -10.8, ROOF, 14.4, 8.2, .1, "a5a097", bottom=False)
    frame(m, -21.3, -9.5, -13.9, -7.9, ROOF+.1, 2.1, .17)
    for a, b in (((-20.4, -13.9), (-19.2, -8.7)), ((-19.2, -8.7), (-15.4, -10)),
                 ((-15.4, -10), (-11.2, -8.7)), ((-11.2, -8.7), (-10.4, -13.9)),
                 ((-15.4, -10), (-15.4, -13.9))):
        m.beam((*a, ROOF+2.2), (*b, ROOF+2.2), .14, steel, 4 if m.detail else 3)
    frame(m, 3, 9.3, 12.5, 18.4, ROOF, 2.6, .15)
    m.beam((3, 14.5, ROOF+2.6), (9.3, 14.5, ROOF+2.6), .12, steel, 4 if m.detail else 3)

    for k in range(6):
        condenser(m, -4.2+1.55*k, -8.5, ROOF, 1.1, .8, 1.2)
    for x, y, w, d, h in ((17.4, -3.2, .8, 1.1, 1.3), (17.4, -5, .8, 1.1, 1.3),
                         (17.2, -11.7, 1.4, 1.2, 1.1), (-.2, -14.9, 1, .9, .8),
                         (-10.9, 15, 1.4, 1.7, 1.5), (-11.4, 12, 1.8, 1.1, 1.2),
                         (-6.9, 12.6, 1.1, 1.9, 1.5), (-9.2, 12, .9, .9, 1)):
        condenser(m, x, y, ROOF, w, d, h)
