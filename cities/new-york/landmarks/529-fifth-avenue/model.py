"""529 Fifth Avenue. Fifth faces local -X, East 44th faces local +Y."""
from math import ceil
from art import glass, metal, window, warm, brick, ashlar

PLACE = dict(name="529 Fifth Avenue", at=[-73.97967681, 40.75444155],
             angle=-28.93, group="tower", replace=[[0, 0, 36, 20]],
             view=[0, 0, 40, 18.2, 36, 152], detail=45)

W, E, S, N, J = -22.75, 22.75, -13.73, 13.7, 10.8
BASE = 8.7
FLOOR = (45.7-BASE)/11
SILL = 1.42
STONE = ashlar("8d8c89")
ALU = "aeb2b1"
SPANDREL = "2f3133"
PANE = glass("6d8795")
REAR = brick("aaa294")
SCREEN = metal("a5adb1")
DARK = metal("23282c")
BRONZE = metal("b08b4a")
DECK = "777c7e"


def tier(x, y, east=None):
    if east is None:
        return [(x, S), (E, S), (E, y), (x, y)]
    return [(x, S), (E, S), (E, east), (J, east), (J, y), (x, y)]


# West edge, north edge, stepped northeast edge, roof elevation.
STEPS = [(-21.17, 11.53, 8.57, 52.6), (-17.38, 8.23, 5.7, 59.3),
         (-14.38, 5.0, 3.4, 65.6), (-11.22, 1.4, None, 72.35)]


def inset(ring, d):
    """Offset a counterclockwise rectilinear ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        dx = dy = 0
        for (p, q), (r, s) in ((a, (x, y)), ((x, y), b)):
            if abs(r-p) > abs(s-q):
                dy = d if r > p else -d
            else:
                dx = -d if s > q else d
        out.append((x+dx, y+dy))
    return out


def shell(m, ring, low, top, deck=.55, tint=REAR):
    """Walls plus a pale parapet and a slightly sunken terrace."""
    m.sides(ring, low, ring, top, tint)
    inner = inset(ring, .32)
    m.cap(ring, top, ALU, [inner[::-1]])
    m.sides(inner[::-1], top-deck, inner[::-1], top, tint)
    m.cap(inner, top-deck, DECK)


def grid(m, a, b, low, top, pitch, seed, start=0, end=0, foot=SILL):
    """Aluminium grid, dark ribbed spandrels and separately lit offices.
    start and end are solid stone piers. foot is the first spandrel height."""
    w = m.wall(a, b)
    span = w.length-start-end
    mid = start+span/2
    bays = max(1, round(span/1.53))
    bay = span/bays
    w.panel(mid, low, span, top-low, PANE, .03)
    w.panel(mid, low, span, foot, SPANDREL, .055)
    for i in range(ceil((top-low)/pitch-.05)):
        z = low+i*pitch
        head = z+pitch
        glaze = z+max(foot, .02)
        # A spandrel meets the next sill, and always caps the parapet.
        band = min(head, top-.85) if foot else head-SILL
        w.panel(mid, band, span, min(head+foot, top)-band, SPANDREL, .055)
        for j in range(bays):
            key = (seed*7+i*53+j*29+i*j*13+j*j*5+(j//3)*31) % 97
            if key < 13 and band-glaze > .8:
                tint = warm("a5a596") if key < 5 else window("91a7af")
                w.panel(start+(j+.5)*bay, glaze+.06, bay-.16,
                        band-glaze-.12, tint, .07)
            elif m.detail and key > 76 and band-glaze > .8:
                w.panel(start+(j+.5)*bay, glaze+.06, bay-.16,
                        band-glaze-.12, glass("8ba2ad"), .065)
        if m.detail:
            for level in (glaze, band):
                w.panel(mid, level-.045, span, .09, ALU, .09)
    for j in range(0, bays+1, 1 if m.detail else 2):
        w.panel(start+j*bay, low, .13 if m.detail else .17, top-low, ALU, .12)
    w.panel(mid, top-.2, span, .2, ALU, .13)


def rear(m, low, top, west, pitch):
    """Restrained rear windows. No clear photograph shows this side."""
    w = m.wall((west, S), (E, S))
    count = max(3, round(w.length/3.6))
    for i in range(round((top-low)/pitch)):
        z = low+i*pitch+1.05
        for j in range(count):
            key = (i*41+j*23+i*j*11+round(low)) % 53
            if key < 6 or m.detail:
                w.panel((j+.5)*w.length/count, z, 1.55, 1.7,
                        window("91a7af") if key < 6 else glass("4a6271"), .05)


def street(m):
    m.prism([(W, S), (E, S), (E, N), (W, N)], -1.8, BASE, STONE, False)
    fifth = m.wall((W, N), (W, S))
    side = m.wall((E, N), (W, N))
    # Tall shop bays with a continuous clerestory between stone piers.
    openings = [(fifth, 1.7+(j+.5)*4.76, 4.45, j == 2) for j in range(5)]
    openings += [(side, 14.1+(j+.5)*4.95, 4.55, False) for j in range(6)]
    for k, (w, s, width, portal) in enumerate(openings):
        w.panel(s, .35, width, 3.8, DARK if portal else glass("425b69"), .05)
        w.panel(s, 4.75, width, 2.5, glass("4f6977"), .05)
        if k in (1, 3, 6, 9):
            w.panel(s-width/4, 4.85, width/2-.2, 2.3, warm("aaa38e"), .07)
        if portal:
            w.panel(s, .35, width-1.2, 2.8, warm("bcb196"), .08)
        elif k % 3 != 2:
            w.panel(s+width/4, .6, width/2-.25, 3.1, warm("b2a68d"), .07)
        w.panel(s, 4.15, width, .6, DARK, .09)
        if m.detail:
            for t in (-.5, 0, .5):
                w.panel(s+t*(width-.1), .35, .1, 6.9, ALU, .12)
            for z in (.35, 4.72, 7.2):
                w.panel(s, z, width, .09, ALU, .13)
    # East 44th Street office entrance with vertical bronze fins.
    s, width = 7.05, 11.6
    side.panel(s, .1, width, 4.35, DARK, .05)
    side.panel(s, 4.5, width, 1.85, glass("4f6977"), .05)
    side.panel(s, 6.4, width, .85, DARK, .06)
    side.panel(s, .1, 4.2, 2.75, warm("c9b48b"), .08)
    side.box(s, 3.0, 5.2, 1.7, .3, DARK, .85, ALU)
    if m.detail:
        for j in range(20):
            t = s-width/2+(j+.5)*width/20
            inside = abs(t-s) < 2.4
            side.panel(t, 3.35 if inside else .15, .24,
                       1.05 if inside else 4.25, BRONZE, .16)
        for j in range(4):
            side.panel(s, 6.47+j*.2, width, .07, ALU, .1)
        for j in range(7):
            side.panel(s-width/2+j*width/6, 4.45, .1, 2.8, ALU, .12)
        for j in range(3):
            side.panel(s-1.4+j*1.4, .1, .09, 2.75, ALU, .13)
    else:
        for t in (-4.2, 4.2):
            side.panel(s+t, .15, 1.6, 4.25, metal("7b653e"), .1)


def penthouse(m):
    ring = [(8.6, S), (E, S), (E, -1.9), (8.6, -1.9)]
    shell(m, ring, 71.8, 79.64, 1.35, SCREEN)
    for i in (2, 3):
        w = m.walls(ring)[i]
        w.panel(w.length/2, 72.6, w.length-1.2, 1.5, DARK, .05)
        if m.detail:
            count = round(w.length/.9)
            for j in range(1, count):
                w.panel(j*w.length/count, 74.3, .07, 5.1, metal("7f898f"), .05)
    # Three-fan cooling tower beside the north parapet.
    m.box(15.6, -4.1, 78.29, 11.2, 3.2, 1.2, metal("b7c0c3"), bottom=False)
    for x in (12, 15.6, 19.2):
        m.column(x, -4.1, 79.49, 1.35, .1, DARK, 14 if m.detail else 8)
        if m.detail:
            for k in range(3):
                m.box(x, -4.1, 79.6, 2.45, .22, .035, ALU, k*1.0472, bottom=False)
    m.box(11.4, -9.3, 78.29, 2.2, 2.2, .8, SCREEN, bottom=False)


def equipment(m):
    # Main roof bulkhead and duct run seen from above.
    m.box(1.2, -4.7, 71.8, 2.3, 2.1, 1.7, SCREEN, bottom=False)
    m.box(3.6, -7.2, 71.8, 8.6, .9, .9, metal("949ea3"), bottom=False)
    m.box(2.9, -10, 71.8, .75, 4.7, .75, metal("949ea3"), bottom=False)
    if m.detail:
        # Planted amenity terrace on the northeast shoulder.
        m.box(16.8, 13.05, 34.35, 10.8, .55, .75, "765f50",
              top="5f7d4c", bottom=False)
        for j in range(5):
            m.box(12.6+j*2.1, 11.6, 34.35, 1.1, .8, .72, ALU, bottom=False)
        for j in range(4):
            m.box(12.8+j*1.75, 7.15, 52.05, 1.15, .7, .75, ALU, bottom=False)
        m.box(2, 6.6, 58.75, 1.3, .8, .8, ALU, bottom=False)


def build(m):
    street(m)
    # Lower block. Its northeast shoulder stops three floors early.
    full = [(W, S), (E, S), (E, N), (W, N)]
    notch = tier(W, N, 10.0)
    m.sides(full, BASE, full, 34.9, STONE)
    shoulder = [(J, 10.0), (E, 10.0), (E, N), (J, N)]
    inner = inset(shoulder, .32)
    m.cap(shoulder, 34.9, ALU, [inner[::-1]])
    m.sides(inner[::-1], 34.35, inner[::-1], 34.9, STONE)
    m.cap(inner, 34.35, DECK)
    shell(m, notch, 34.35, 45.7, tint=STONE)
    grid(m, (W, N), (W, S), BASE, 45.7, FLOOR, 5, 1.35, 1.35)
    grid(m, (J, N), (W, N), BASE, 45.7, FLOOR, 11, 0, 1.7)
    grid(m, (E, N), (J, N), BASE, 34.9, FLOOR, 19, 1.25, 0)
    grid(m, (E, 10.0), (J, 10.0), 34.9, 45.7, 3.6, 23, foot=0)
    grid(m, (J, 10.0), (J, N), 34.9, 45.7, 3.6, 29, foot=0)
    rear(m, BASE, 45.7, W, FLOOR)
    low = 45.7
    for k, (x, y, east, top) in enumerate(STEPS):
        ring = tier(x, y, east)
        shell(m, ring, low-.55, top)
        pitch = (top-low)/2
        for i, (a, b) in enumerate(zip(ring[2:], ring[3:]+ring[:1])):
            grid(m, a, b, low, top, pitch, 37+k*13+i*7, foot=0)
        rear(m, low, top, x, pitch)
        low = top
    penthouse(m)
    equipment(m)
