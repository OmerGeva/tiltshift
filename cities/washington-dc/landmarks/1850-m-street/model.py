"""1850 M Street NW. Granite piers and glass strips on the corner of 19th Street."""
from zlib import crc32

from art import glass, lit, metal, rectangle, warm

PLACE = dict(
    name="1850 M Street",
    at=[-77.0429415, 38.9053726],
    angle=0,
    group="building",
    order=88,
    detail=60,
    replace=[[0, 0, 6, 6]],
    anchor=[0, 0, 47.5],
    view=[-1, 1, 17, 18.45, 57, 139],
)

BASE, SHOP, ROOF, RIM, HOUSE = -2.5, 4.95, 40.2, 40.95, 44.2
FLOORS = 11
STEP = (ROOF-SHOP)/FLOORS
SET = .48                      # glass behind the granite face

# Roof outline from the survey, with the two glazed recesses added.
PLAN = [(-27.1, -19.2), (22.8, -19.2), (22.8, -9.3), (26.5, -9.3), (26.5, 18.3),
        (5, 18.3), (5, 13.3), (-2.7, 13.3), (-2.7, 18.3), (-27.1, 18.3),
        (-27.1, 3), (-25.3, 3), (-25.3, -3.6), (-27.1, -3.6)]
# Bays along each side. Zero marks the walls of a recess.
BAYS = [16, 3, 1, 9, 7, 0, 0, 0, 8, 5, 0, 0, 0, 5]
STREET = (4, 8, 9, 13)

granite = "7b706a"
joint = "544c48"
pane = glass("5aa6b8")
spandrel = glass("43899b")
shop = glass("2c3f47")
mullion = "263a41"
gravel = "c9b893"
screen = "9d8f7a"
bronze = metal("4a433c")
rooms = [warm("62aab9"), warm("59a2b2"), warm("6cb0bd")]


def inset(ring, d):
    """Move every side of a right-angled plan inward by the same distance."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        for (a, b), (c, e) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % n])):
            size = abs(c-a)+abs(e-b)
            x -= d*(e-b)/size
            y += d*(c-a)/size
        out.append((x, y))
    return out


def pier(w, s, width, z, top):
    """Three exposed faces and a cap. The back stays inside the glass."""
    m = w.model
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, top), w.pt(a, top), granite)
    m.quad(w.pt(a, z, -SET), w.pt(a, z), w.pt(a, top), w.pt(a, top, -SET), joint)
    m.quad(w.pt(b, z), w.pt(b, z, -SET), w.pt(b, top, -SET), w.pt(b, top), joint)
    m.quad(w.pt(a, top), w.pt(b, top), w.pt(b, top, -SET-.3), w.pt(a, top, -SET-.3), granite)


def occupied(side, bay, floor):
    """A fixed scatter of late offices, about one bay in eight."""
    return crc32(f"{side}/{bay}/{floor}".encode()) % 100 < 13


def facades(m):
    shell = inset(PLAN, SET)
    m.sides(shell, BASE, shell, SHOP, shop)
    m.sides(shell, SHOP, shell, RIM, pane)
    # Roof deck behind a thin parapet.
    inner = inset(shell, .34)
    m.cap(shell, RIM, metal("6f8a90"), holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, screen)
    m.cap(inner, ROOF, gravel)

    for i, (w, g) in enumerate(zip(m.walls(PLAN), m.walls(shell))):
        n = BAYS[i]
        if m.detail:
            for k in range(FLOORS+1):
                z = SHOP+k*STEP
                h = .86 if k < FLOORS else RIM-ROOF
                g.panel(g.length/2, z, g.length, h, spandrel, .03)
                g.panel(g.length/2, z+h-.04, g.length, .08, mullion, .055)
                if k:
                    g.panel(g.length/2, z-.04, g.length, .08, mullion, .055)
        if not n:
            # Curtain wall in the recess, with closer upright mullions.
            c = max(1, round(g.length/1.5))
            if m.detail:
                for j in range(1, c):
                    g.panel(g.length*j/c, SHOP, .08, RIM-SHOP, mullion, .06)
            for j in range(c):
                for k in range(FLOORS):
                    if occupied(i, j, k):
                        g.panel(g.length*(j+.5)/c, SHOP+k*STEP+.9, g.length/c-.12,
                                STEP-1, rooms[(j+k) % 3], .045)
            continue
        step = w.length/n
        width = step*.56
        for j in range(n):
            s = (j+.5)*step
            pier(w, s, width, BASE, RIM+.45)
            if m.detail:
                for k in range(FLOORS+1):
                    w.panel(s, SHOP+k*STEP-.03, width, .06, joint, .015)
        # Glass strips run between piers and turn each corner.
        shift = (w.length-g.length)/2 if i not in (1, 2) else SET*(1 if i == 2 else -1)
        for j in range(n+1):
            a = 0 if j == 0 else (j-.5)*step+width/2-shift
            b = g.length if j == n else (j+.5)*step-width/2-shift
            a, b = max(a, 0)+.06, min(b, g.length)-.06
            if b-a < .3:
                continue
            for k in range(FLOORS):
                if occupied(i, j, k):
                    g.panel((a+b)/2, SHOP+k*STEP+.9, b-a, STEP-1, rooms[(j+k) % 3], .045)
            if i in STREET and (j*5+i) % 3:
                g.panel((a+b)/2, .45, b-a, 3.4, warm("6b6a5c"), .045)


def street(m):
    # A slim projecting band above the shops on both streets.
    for i, w in enumerate(m.walls(PLAN)):
        if i not in STREET:
            continue
        w.box(w.length/2, 4.2, w.length+.5, 1.15, .66, bronze, .3)
        if m.detail:
            w.panel(w.length/2, 4.27, w.length+.5, .1, metal("b8975a"), .89)
            for j in range(BAYS[i]):
                w.panel((j+.5)*w.length/BAYS[i], 4.42, .16, .4, metal("8c8379"), .89)
    # M Street lobby and its canopy.
    m.box(1.15, 14.6, BASE, 7.6, 3.6, SHOP-BASE, shop, top=bronze, bottom=False)
    m.box(.85, 18.15, 3.85, 4.5, 3.7, .42, bronze)
    lobby = m.wall((4.95, 16.4), (-2.65, 16.4))
    for s in (1.1, 6.5):
        lobby.panel(s, .1, 1.7, 3.5, warm("83785f"), .04)
    lobby.panel(3.8, .1, 3.2, 3.1, warm("8d8068"), .04)
    if m.detail:
        for s in (.12, 2.1, 3.8, 5.5, 7.48):
            lobby.panel(s, 0, .1, 3.75, mullion, .07)
        m.quad((-1.2, 16.6, 3.83), (-1.2, 19.8, 3.83), (2.9, 19.8, 3.83), (2.9, 16.6, 3.83),
               lit("ffdca6"))
        m.light(.85, 18.6, 3.5, 6, "ffc57e")
    # 19th Street door, inside the shallower recess.
    door = m.wall((-25.3, 3), (-25.3, -3.6))
    door.box(3.3, 3.85, 6.5, 2.2, .4, bronze, .62)
    door.panel(3.3, .1, 3, 3.1, warm("83785f"), .04-SET)
    # Low roof over the service side, up to the neighbouring wall.
    m.box(29.7, 9.05, BASE, 6.5, 8.1, 4.2-BASE, "6b655f", top="8a857c", bottom=False)


def lattice(m, x, y, z, size, height, angle=0):
    """Open steel antenna frame."""
    steel = "8d979a"
    low = rectangle(x, y, size, size, angle)
    high = rectangle(x, y, size*.82, size*.82, angle)
    for i in range(4):
        j = (i+1) % 4
        m.beam((*low[i], z), (*high[i], z+height), .09, steel, 4)
        m.beam((*high[i], z+height), (*high[j], z+height), .08, steel, 4)
        if m.detail:
            m.beam((*low[i], z), (*high[j], z+height), .055, steel, 4)
            m.beam((*low[j], z), (*high[i], z+height), .055, steel, 4)


def rooftop(m):
    # Lower ledge north and south of the broad penthouse.
    m.box(1, -1.5, ROOF, 32.6, 29, 1.5, screen, top=gravel, bottom=False)
    house = rectangle(1, -1.5, 32, 24.8)
    pit = rectangle(12.9, -7.7, 5.2, 10.6)
    low = HOUSE-2
    m.sides(house, ROOF+1.5, house, HOUSE, screen)
    m.cap(house, HOUSE, gravel, holes=[pit[::-1]])
    m.sides(pit[::-1], low, pit[::-1], HOUSE, "4c4a47")
    m.cap(pit, low, "3b3b3b")
    m.box(12.9, -7.7, low, 3, 7.4, 1.45, metal("a9afb0"), bottom=False)
    for y in (-9.5, -5.9):
        m.column(12.9, y, low+1.45, 1.38, .3, "40464a", 14 if m.detail else 8)
        if m.detail:
            for a in (0, 1.5708):
                m.box(12.9, y, low+1.76, 2.5, .2, .06, "b9bfc0", a+.5)
            m.column(12.9, y, low+1.76, .28, .16, "c4c9c9", 8)
    m.box(4.2, -.8, HOUSE, 2.7, 8.6, .55, "a8906f", top="b59e7b", bottom=False)
    m.box(6.9, -11.4, HOUSE, 4, 1.9, .35, "d3cfc4", top="55595a", bottom=False)
    lattice(m, .5, .3, HOUSE, 4, 2.12)
    lattice(m, -.4, 8.2, HOUSE, 2.5, 1.5, .25)
    if m.detail:
        # Metal coping, plus platforms and dishes beside the antenna frame.
        m.edge(house, HOUSE+.04, .1, "ddd7c8", 4)
        m.box(-4.3, .2, HOUSE, 2.4, 3.6, .9, "5b5d5c", bottom=False)
        for x, y in ((-5.2, -2.6), (-4.6, 3.4)):
            m.column(x, y, HOUSE, .07, .8, "aeb2b0", 5)
            m.column(x, y, HOUSE+.8, .22, .3, "eeece4", 10, .68)
        # Window-washing anchors behind the parapet.
        for i, w in enumerate(m.walls(PLAN)):
            n = BAYS[i]//2
            for j in range(n):
                w.box((j+.5)*w.length/n, ROOF, .28, .8, 1.1, "77736b", -1.5)


def build(m):
    facades(m)
    street(m)
    rooftop(m)
