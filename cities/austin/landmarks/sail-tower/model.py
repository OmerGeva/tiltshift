"""Sail Tower at Block 185 · Austin, Texas."""
from math import hypot
from zlib import crc32
from art import along, circle, curtain, glass, metal, turf, warm, window

PLACE = {'name': 'Sail Tower at Block 185',
 'at': [-97.75045313, 30.26557895],
 'angle': -18.31,
 'group': 'building',
 'order': 24,
 'view': [2, 0, 80, 17.42, 55, 62],
 'detail': 67,
 'replace': [[3.27, -1.33, 3, 3]],
 'anchor': [10, 2, 175.9]}

# Lobby, nine glazed parking decks, then five tiers of five office floors.
FOOT, SKIRT, ROOF, SCREEN, TIP = 9.2, 38.6, 147.6, 159.4, 175.9
EAST, NORTH = 31.7, 41.3
FLOORS = [FOOT+(SKIRT-FOOT)*i/9 for i in range(9)]+[SKIRT+(ROOF-SKIRT)*i/25 for i in range(26)]
BOW = [0, -.95, -1.25, -.9, 0]


def rise(z):
    return max(0, (z-FOOT)/(TIP-FOOT))


def luff(z):
    """South edge of the sail. It leans off the lake and curls east as it climbs."""
    t = rise(z)
    return -32.1+42*t**2.15, -42.2+44.2*t**1.05


def sail(u, z, out=0):
    """Point on the west skin. u runs from the south edge to Second Street."""
    x, y = luff(z)
    run = NORTH-y
    i = min(3, int(u*4))
    f = u*4-i
    return (x+.127*run*u+BOW[i]*(1-f)+BOW[i+1]*f-out, y+run*u, z)


def skin(y, z):
    """The west skin's x on a given east-west line."""
    south = luff(z)[1]
    return sail(min(1, max(0, (y-south)/(NORTH-south))), z)[0]


def crest(u):
    return TIP-(TIP-SCREEN)*u**.92


def build(m):
    near = m.detail
    white = metal("e9f0f1")
    slab = "edf0ed"
    skinny = metal("cfdde2")
    pane = curtain("8fb3c6")
    south = curtain("5f8aa3")
    side = curtain("6b93a9")
    crown = glass("a5c3d0")
    levels = list(range(35)) if near else [0, 3, 6, 9, 14, 19, 24, 29, 34]
    rows = [FLOORS[i] for i in levels]
    pairs = list(zip(rows, rows[1:]))

    # An open colonnade carries the glass over the creek walk and the sidewalk.
    base = [(-32.1, -42.2), (30.8, -42.2), (EAST, NORTH), (-21.5, NORTH)]
    m.prism(base, -3.4, .3, "c9c5ba", "d6d1c5")
    lobby = [(-24.6, -36.4), (26.4, -36.4), (27.2, 37), (-15.4, 37)]
    m.prism(lobby, .3, FOOT, glass("446a7b"), cap=False)
    m.cap([sail(0, FOOT)[:2], (EAST, -42.2), (EAST, NORTH), sail(1, FOOT)[:2]], FOOT, slab)
    for i, w in enumerate(m.walls(lobby)):
        n = round(w.length/4.6)
        for j in range(n):
            s = w.length*(j+.5)/n
            if (j*5+i*3) % 7 < 3 and i != 2:
                w.panel(s, .7, w.length/n-.7, 4.5, warm("c9b48c"), .09)
            if near:
                w.panel(w.length*j/n, .3, .22, FOOT-.3, white, .12)
        if near:
            w.panel(w.length/2, 5.4, w.length, .28, white, .13)
    for a, b, n in [((-31, -41), (30.1, -41), 8), ((30.1, -41), (30.8, 40), 9),
                    ((-20.9, 40), (-31, -41), 9)]:
        for j in range(n):
            m.column(*along(a, b, j/n), .3, .62, FOOT-.3, "e6e7e2", 8 if near else 4, cap=False)

    # West sail. One continuous curved sheet, shared by both detail levels.
    for z, top in pairs:
        for i in range(4):
            a, b = i/4, (i+1)/4
            m.quad(sail(b, z), sail(a, z), sail(a, top), sail(b, top), pane)
    # It runs on past the roof as a freestanding fin with a raked, pointed top.
    def fin(u, v, out=0):
        return sail(u, ROOF+(crest(u)-ROOF)*v, out)
    for j in range(4):
        for i in range(8):
            a, b, v, w = i/8, (i+1)/8, j/4, (j+1)/4
            m.quad(fin(b, v), fin(a, v), fin(a, w), fin(b, w), crown)

    # Close white mullions with a stronger line every third bay.
    count = 27
    for i in range(1, count+1):
        major = i % 3 == 0
        if not near and not major:
            continue
        u = i/count
        path = rows[::2]+([rows[-1]] if len(rows) % 2 == 0 else []) if near else rows
        points = [sail(u, z, .16) for z in path]+[fin(u, v/3, .16) for v in (1, 2, 3)]
        for a, b in zip(points, points[1:]):
            m.wire(a, b, .19 if major else .1, white if major else skinny)
    lines = rows[1:]+[ROOF+4.36*i for i in range(1, 7)]
    for k, z in enumerate(lines):
        end = 1 if z <= SCREEN else ((TIP-z)/(TIP-SCREEN))**(1/.92)
        if end < .04:
            continue
        cuts = [u for u in (0, .25, .5, .75, 1) if u < end]+[end]
        for a, b in zip(cuts, cuts[1:]):
            if b-a > .002:
                m.wire(sail(a, z, .17), sail(b, z, .17), .17, white)
    # The pale leading edge and the rim make the outline read at every scale.
    edge = [sail(0, z, .1) for z in rows]+[fin(0, v/3, .1) for v in (1, 2, 3)]
    m.rail(edge, .48, white, 5 if near else 4)
    rim = [fin(i/8, 1) for i in range(9)]
    m.rail(rim, .36, white, 5 if near else 4)

    def shell(low, high, front, paint):
        """South, east and north glass, closed on the west by the sail."""
        for z, top in pairs:
            if z < low-.01 or top > high+.01:
                continue
            y, y2 = front(z), front(top)
            a, b = (skin(y, z), y), (skin(y2, top), y2)
            m.quad((*a, z), (EAST, y, z), (EAST, y2, top), (*b, top), paint)
            m.quad((EAST, y, z), (EAST, NORTH, z), (EAST, NORTH, top), (EAST, y2, top), side)
            m.quad((EAST, NORTH, z), sail(1, z), sail(1, top), (EAST, NORTH, top), side)

    # The parking levels sit behind a smooth raked skirt.
    shell(FOOT, SKIRT, lambda z: luff(z)[1], south)
    for z in FLOORS[:10] if near else rows[:4]:
        x, y = luff(z)
        m.wire((x, y-.12, z), (EAST, y-.12, z), .21, white)
    for i in range(1, 25 if near else 9):
        t = i/(24 if near else 8)
        (x, y), (p, q) = luff(FOOT), luff(SKIRT)
        m.wire((x+(EAST-x)*t, y-.1, FOOT), (p+(EAST-p)*t, q-.1, SKIRT), .1, skinny)

    previous = luff(SKIRT)[1]
    for k in range(5):
        low, high = SKIRT+21.8*k, SKIRT+21.8*(k+1)
        face = luff(high)[1]+.35
        shell(low, high, lambda z: face, south)
        # Roof terrace left by each five-storey setback.
        x, y = luff(low)
        m.cap([(x, y), (EAST, previous), (EAST, face), (skin(face, low), face)], low+.1, "e4e3dc")
        m.wire((x, y, low), (EAST, previous, low), .42, white)
        if near:
            m.wire((x, y, low+1.15), (EAST, previous, low+1.15), .07, skinny)
        for i in range(3):
            px = EAST-5.5-6.2*i
            py = (previous+face)/2-.5
            m.box(px, py, low+.1, 4.3, 1.3, .65, "bdb9ae", top=turf("729754"), bottom=False)
            m.tree(px, py, low+.7, 2.7+(i*5+k*3) % 4*.35, "oak")
        # Balconies taper from the sail toward a glass bay that widens each floor.
        for j in range(1, 5):
            z = low+4.36*j
            x, y = luff(z)
            wall = skin(face, z)
            turn = wall+(EAST-wall)*(.83-.17*j)
            lip = face-.62
            ring = [(x, y), (turn, lip), (EAST+.3, lip), (EAST+.3, face), (wall, face)]
            if near:
                m.prism(ring, z-.85, z, slab, bottom=True)
                m.wire((x, y, z+1.1), (turn, lip, z+1.1), .07, skinny)
            else:
                m.cap(ring, z, slab)
                for p, q in ((ring[0], ring[1]), (ring[1], ring[2])):
                    m.quad((*p, z-.85), (*q, z-.85), (*q, z), (*p, z), slab)
            # The projecting bay closes the balcony's east end.
            if near:
                m.quad((turn, face, z), (turn, lip+.05, z), (turn, lip+.05, z+3.51), (turn, face, z+3.51), white)
        if near:
            left = skin(face, high)
            for i in range(1, 15):
                s = left+(EAST-left)*i/15
                m.wire((s, face-.08, low), (s, face-.08, high), .085, skinny)
        previous = face

    # Plumb east and north elevations keep the same floor lines and white bays.
    for i, z in enumerate(FLOORS[1:], 1):
        if not near and i not in levels:
            continue
        tier = min(4, int((z-SKIRT-.01)//21.8))
        front = luff(z)[1] if z <= SKIRT else luff(SKIRT+21.8*(tier+1))[1]+.35
        m.wire((EAST+.1, front, z), (EAST+.1, NORTH, z), .16, white)
        m.wire((EAST, NORTH+.1, z), (sail(1, z)[0], NORTH+.1, z), .16, white)
    for i in range(0, 19 if near else 7):
        y = NORTH-(NORTH-luff(FOOT)[1])*i/(18 if near else 6)
        top = SKIRT if y < luff(SKIRT)[1] else ROOF
        for k in range(5):
            if y < luff(SKIRT+21.8*(k+1))[1]+.35:
                top = SKIRT+21.8*k
                break
        if y > luff(SKIRT)[1]:
            m.wire((EAST+.12, y, FOOT), (EAST+.12, y, top), .12, skinny)
    for i in range(1, 9 if near else 4):
        x = EAST-(EAST-sail(1, ROOF)[0])*i/(9 if near else 4)
        m.wire((x, NORTH+.12, FOOT), (x, NORTH+.12, ROOF), .12, skinny)

    # A few occupied rooms stay the same size and place at both detail levels.
    cool, amber = window("8fb4c8"), window("a9bfc4")
    def room(face, i, j):
        return crc32(f"{face}/{i}/{j}".encode()) % 100
    for i, z in enumerate(FLOORS[10:34], 10):
        for j in range(18):
            key = room('west', i, j)
            if key < 11:
                a, b, low, top = (j+.1)/18, (j+.9)/18, z+1.1, z+3.4
                m.quad(sail(b, low, .11), sail(a, low, .11), sail(a, top, .11), sail(b, top, .11),
                       amber if key % 3 == 0 else cool)
        tier = min(4, (i-9)//5)
        face = luff(SKIRT+21.8*(tier+1))[1]+.35
        for j in range(15):
            key = room('east', i, j)
            y = NORTH-2-j*5
            if key < 10 and y-3.8 > face:
                m.quad((EAST+.07, y-3.8, z+1.1), (EAST+.07, y, z+1.1), (EAST+.07, y, z+3.4),
                       (EAST+.07, y-3.8, z+3.4), amber if key % 3 == 0 else cool)
        for j in range(7):
            key = room('south', i, j)
            x = EAST-2-j*4.8
            if key < 10 and x-3.8 > skin(face, z+3.4):
                m.quad((x, face-.07, z+1.1), (x-3.8, face-.07, z+1.1), (x-3.8, face-.07, z+3.2),
                       (x, face-.07, z+3.2), amber if key % 3 == 0 else cool)
            key = room('north', i, j)
            if key < 10 and x-3.8 > sail(1, z+3.4)[0]:
                m.quad((x, NORTH+.07, z+1.1), (x-3.8, NORTH+.07, z+1.1), (x-3.8, NORTH+.07, z+3.4),
                       (x, NORTH+.07, z+3.4), amber if key % 2 == 0 else cool)

    # An open plant deck lies behind glass screens and the taller sail.
    front = luff(SCREEN)[1]+.4
    deck = ROOF+1.1
    west = skin(front, ROOF)
    m.cap([(skin(previous, ROOF), previous), (EAST, previous), (EAST, NORTH), sail(1, ROOF)[:2]],
          ROOF+.05, "d9dcd8")
    corners = [(skin(front, SCREEN), front), (EAST, front), (EAST, NORTH), (sail(1, SCREEN)[0], NORTH)]
    lower = [(west, front), (EAST, front), (EAST, NORTH), (sail(1, ROOF)[0], NORTH)]
    for i in range(3):
        a, b, c, d = lower[i], lower[i+1], corners[i+1], corners[i]
        m.quad((*a, ROOF), (*b, ROOF), (*c, SCREEN), (*d, SCREEN), crown)
        m.beam((*d, SCREEN), (*c, SCREEN), .36, white, 4)
        n = max(2, round(hypot(b[0]-a[0], b[1]-a[1])/3)) if near else 3
        for j in range(1, n):
            m.wire((*along(a, b, j/n), ROOF), (*along(d, c, j/n), SCREEN), .11, white)
    m.box(22.5, 27, deck, 14.4, 14.4, 7.1, "c2cbcb", top="dfe3df", bottom=False)
    for x in (19, 26):
        for y in (23.5, 30.5):
            m.column(x, y, deck+7.1, 3, .7, "e9ece8", 14 if near else 8, cap="455861")
            if near:
                m.column(x, y, deck+7.8, .7, .16, "d2d8d6", 8)
                for q in circle(x, y, 2.7, 6):
                    m.wire((x, y, deck+7.92), (*q, deck+7.92), .12, "a9b5b8")
    m.box(23, 9, deck, 11, 10, 5.4, "cfd3ce", top="e0e1dc", bottom=False)
    # White truss bracing holds up the free part of the sail.
    posts = range(0, 7) if near else range(0, 7, 3)
    last = None
    for i in posts:
        u = .02+i*.13
        head = fin(u, .97, -.5)
        foot = (min(EAST-2, head[0]+2.4), max(front+.6, head[1]), deck)
        mid = along(foot, head, .62)
        m.beam(foot, head, .27, white, 4)
        if last:
            m.beam(last[1], mid, .2, white, 4)
            if near:
                m.beam(last[1], head, .15, white, 4)
        last = head, mid

    for x in (-19, 0, 19):
        m.light(x, -40, 6.5, 10.5, "ffd09a")
    m.light(-26, -16, 6.5, 10.5, "ffd09a")
    m.light(-21, 14, 6.5, 10.5, "ffd09a")
