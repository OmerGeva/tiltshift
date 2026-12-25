"""1050 17th Street NW. A glazed office slab over a recessed corner lobby."""
from math import cos, pi, sin

from art import ashlar, glass, leaf, metal, window

PLACE = dict(
    name="1050 17th Street NW",
    at=[-77.0388289, 38.9033587],
    angle=0,
    group="landmark",
    view=[1, 0, 21, 18.35, 57, 214],
    # Just inside the survey outline, so party-wall neighbours stay.
    replace=[[(10.5, -31.8), (10.7, 27.8), (-11, 27.2), (-11.8, -10.8), (-7.5, -11.8), (-7.5, -31.7)]],
)

# Survey roof outline in metres, counterclockwise from the southeast corner.
PLAN = [(10.96, -32.27), (11.21, 28.36), (6.34, 28.25), (6.28, 27.61), (5.58, 27.62),
        (5.48, 29.91), (-11.38, 29.8), (-11.27, 27.59), (-12.24, 27.55),
        (-12.25, -11.33), (-7.88, -11.37), (-8.01, -32.11)]
SOFFIT, STOREY, FLOORS = 7.7, 3.5, 9
DECK, COPING = SOFFIT+STOREY*FLOORS, 39.9
BAND = .62

pane = glass("6c8797")
pane_deep = glass("5c7685")
lobby = glass("66716f")
rooms = [window("7793a6"), window("8499a3"), window("6d8ba3")]
spandrel = metal("35404d")
fin = metal("8194a1")
reveal = metal("aeb5bd")
bronze = metal("a9805a")
soffit = metal("c0b19b")
travertine = ashlar("cdbfa8")
precast = "d3d0c8"
white = "e6e5df"
granite = "8d8c8a"
grass = leaf("62734a")
timber = "8a6049"


def lit_room(side, floor, bay):
    """Stable scatter of occupied rooms, shared by both detail levels."""
    h = (side*7919+floor*104729+bay*1299709) & 0xffff
    h = ((h ^ h >> 7)*40503) & 0xffffffff
    return (h >> 11) % 100 < 11


def curtain_wall(m, a, b, side, z0, floors, room, glazing=pane):
    """Storey-high glass between thin floor bands, with shifting fins."""
    w = m.wall(a, b)
    n = max(1, round(w.length/room))
    step = w.length/n
    for f in range(floors):
        z = z0+f*STOREY
        lo, hi = z+BAND, z+STOREY
        m.quad(w.pt(0, z, .1), w.pt(w.length, z, .1),
               w.pt(w.length, lo, .1), w.pt(0, lo, .1), spandrel)
        if m.detail:
            m.quad(w.pt(0, lo, .1), w.pt(w.length, lo, .1), w.pt(w.length, lo), w.pt(0, lo), fin)
        i = 0
        while i < n:
            on = lit_room(side, f, i)
            j = i+1
            while not on and j < n and not lit_room(side, f, j):
                j += 1
            m.quad(w.pt(i*step, lo), w.pt(j*step, lo), w.pt(j*step, hi), w.pt(i*step, hi),
                   rooms[(f+i) % 3] if on else glazing)
            i = j
        if m.detail:
            for i in range(n):
                s = (i+.2+.2*((f*5+i*3) % 4))*step
                p, q = w.xy(s-.05, .2), w.xy(s+.05, .2)
                r, t = w.xy(s+.05), w.xy(s-.05)
                for c, d in ((t, p), (p, q), (q, r)):
                    m.quad((*c, lo), (*d, lo), (*d, hi), (*c, hi), fin)


def ribbon_wall(m, a, b, side):
    """Precast court elevations with ribbon windows."""
    w = m.wall(a, b)
    n = max(1, round(w.length/3.9))
    step = w.length/n
    m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, DECK), w.pt(0, DECK), precast)
    for f in range(FLOORS):
        z = SOFFIT+f*STOREY+1
        w.panel(w.length/2, z, w.length-1.2, 1.75, pane_deep, .05)
        for i in range(n):
            if lit_room(side, f, i):
                w.panel(min(max((i+.5)*step, 2), w.length-2), z+.08, 2.3, 1.59, rooms[i % 3], .1)
        if m.detail:
            for i in range(1, n):
                w.panel(i*step, z, .16, 1.75, fin, .13)


def parapet(m):
    """Broad pale coping. The deck lies behind it."""
    n = len(PLAN)
    inner = []
    for i, p in enumerate(PLAN):
        a, b = m.wall(PLAN[i-1], p), m.wall(p, PLAN[(i+1) % n])
        # Mitre two outward normals. All plan corners are nearly square.
        inner.append((p[0]-.75*(a.sn+b.sn), p[1]+.75*(a.cs+b.cs)))
    inner[4] = (inner[4][0], inner[1][1])
    # Tiny reveal steps would fold after insetting. Bridge them.
    inner = [q for i, q in enumerate(inner) if i not in (2, 3, 7)]
    m.sides(PLAN, DECK, PLAN, COPING, white)
    m.cap(PLAN, COPING, white, [inner[::-1]])
    back = inner[::-1]
    m.sides(back, DECK, back, COPING, white)
    m.cap(inner, DECK, "bab8b1")


def ground(m):
    # Plinth fills the site and meets the pavement below the overhang.
    m.box(8.35, -2, -1, 5.1, 60.3, 1.12, granite, bottom=False)
    m.box(-1.9, 27.9, -1, 18.4, 3.2, 1.12, granite, bottom=False)
    if m.detail:
        for i in range(3):
            m.box(8.7, 25.8-.35*i, .12+i*.15, 4.6-.35*i, 4.6-.7*i, .15, granite, bottom=False)
    # Lobby glazing recedes from 17th Street and farther at the open corner.
    face = [(8.7, -5.2), (8.7, 23.4), (5.7, 23.4)]
    for a, b in zip(face, face[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, .1, w.length, SOFFIT-.1, lobby, 0)
        count = max(2, round(w.length/2.05))
        for i in range(0, count, 3):
            w.panel((i+.5)*w.length/count, .45, w.length/count-.3, 2.7, window("a48c70"), .04)
        if m.detail:
            for i in range(count+1):
                w.box(i*w.length/count, .1, .09, .14, SOFFIT-.1, spandrel, .08)
            for z in (2.75, 5.1):
                w.box(w.length/2, z, w.length, .14, .1, spandrel, .08)
    # Travertine wall turns the corner. Its address number is omitted.
    m.box(5.55, 25.7, 0, .9, 4.6, SOFFIT, travertine, top=False)
    # Bronze portal and the lower shopfronts to the south.
    m.box(8.55, -7, 0, 2.2, 3.6, SOFFIT, bronze, top=False)
    shop = m.wall((8.9, -29.8), (8.9, -8.8))
    shop.panel(10.5, .1, 21, 3.6, lobby, 0)
    shop.panel(10.5, 4.3, 21, SOFFIT-4.3, pane_deep, 0)
    shop.box(10.5, 3.7, 21, 1.5, .6, bronze, .6)
    for s in (3.5, 14):
        shop.panel(s, .5, 3.2, 2.7, window("a48c70"), .04)
    if m.detail:
        for i in range(9):
            shop.box(i*21/8, .1, .12, .16, 3.6, spandrel, .08)
            shop.box(i*21/8, 4.3, .12, .16, SOFFIT-4.3, spandrel, .08)
        for s in (4.2, 16.8):
            m.box(8.62, -5.2+s, .1, .3, 2.2, 2.6, bronze, bottom=False)
    m.box(9.9, -31, 0, 2.1, 2.5, SOFFIT, precast, top=False)
    # L Street shopfront below the lower west bay.
    front = m.wall((5.1, 28.7), (-11.3, 28.7))
    front.panel(8.2, .1, 16.4, 4.1, lobby, 0)
    for s in (2.8, 10.9):
        front.panel(s, .5, 2.4, 2.8, window("a48c70"), .04)
    if m.detail:
        for i in range(7):
            front.box(i*16.4/6, .1, .14, .18, 4.1, spandrel, .08)
        front.box(8.2, 3.1, 16.4, .16, .14, spandrel, .08)
    m.quad((5.48, 28.7, 4.2), (-11.38, 28.7, 4.2), (-11.38, 29.8, 4.2), (5.48, 29.91, 4.2), soffit)
    # Overhang above the 17th Street pavement, facing down.
    for x0, x1, y0, y1 in ((8.5, 11.08, -32.27, 23.3), (5.55, 11.2, 23.3, 28.25)):
        m.quad((x0, y0, SOFFIT), (x0, y1, SOFFIT), (x1, y1, SOFFIT), (x1, y0, SOFFIT), soffit)
    if m.detail:
        for i in range(10):
            x, y = 9.95, -27+i*5.5
            m.quad((x-.2, y-.2, SOFFIT-.04), (x-.2, y+.2, SOFFIT-.04),
                   (x+.2, y+.2, SOFFIT-.04), (x+.2, y-.2, SOFFIT-.04), window("e5d6bd"))


def fan(m, x, y, z):
    m.column(x, y, z, 1.25, .75, "b8bcbd", 14 if m.detail else 8, cap="4a4f52")
    if m.detail:
        for i in range(4):
            a = pi*i/2+.4
            p, q = (x+cos(a), y+sin(a)), (x+cos(a+.5), y+sin(a+.5))
            m.tri((x, y, z+.82), (*p, z+.82), (*q, z+.82), "a7adaf")
        m.column(x, y, z+.8, .24, .18, "8d9496", 8)


def green_roof(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .12, grass, bottom=False)


def roof(m):
    # South pavilion opens to a terrace and carries planted roofs.
    m.box(.7, -13, DECK, 11.6, 16, 3.6, pane, top=False, bottom=False)
    m.box(.7, -13, DECK+3.6, 12.6, 17, .5, white)
    top = DECK+4.1
    green_roof(m, .7, -7, top, 11.2, 3.4)
    green_roof(m, .7, -13.4, top, 11.2, 8)
    green_roof(m, .7, -19.8, top, 11.2, 2)
    # Lift core, the highest survey return, with another planted square.
    m.box(-.8, .7, DECK, 13.2, 10.4, 45.6-DECK, white, bottom=False)
    green_roof(m, -1.4, 1.1, 45.6, 10, 7.6)
    m.box(2.6, -2.9, 45.6, 4, 2, .27, pane_deep, bottom=False)
    # Screened plant enclosure. Low equipment floor inside.
    x0, x1, y0, y1, screen = -7.4, 6.2, 5.9, 21.6, 44.6
    m.box((x0+x1)/2, (y0+y1)/2, DECK, x1-x0, y1-y0, 2.6, "c9cac6", bottom=False)
    for x, y, w, d in ((x0+.15, (y0+y1)/2, .3, y1-y0), (x1-.15, (y0+y1)/2, .3, y1-y0),
                       ((x0+x1)/2, y1-.15, x1-x0-.6, .3)):
        m.box(x, y, DECK+2.6, w, d, screen-DECK-2.6, reveal, bottom=False)
    floor = DECK+2.6
    m.box(-3.5, 14.8, floor, 3.4, 10.8, 1.3, "9da3a4", bottom=False)
    for y in (11.4, 14.8, 18.2):
        fan(m, -3.5, y, floor+1.3)
    m.box(2.5, 18.9, floor, 5, 2.2, 1.5, "c8c3a7", bottom=False)
    m.box(2, 12.8, floor, 4.6, 6, 1.1, "e1e1dc", bottom=False)
    if m.detail:
        for y in (7.2, 8.8):
            m.box(-.6, y, floor, 8.5, .8, .9, "a9b0b2", bottom=False)
        m.box(.2, 12.8, floor+1.1, .7, 4.6, .5, "b0b6b8", bottom=False)
        for x, y, z in ((1.2, -2.2, 45.72), (.8, -10.6, top+.12), (.8, -16.4, top+.12)):
            m.box(x, y, z, .8, .8, .35, white, bottom=False)
    # Timber deck lines 17th Street and widens at the south end.
    m.box(8.25, -2.15, DECK, 3, 56.3, .1, timber, bottom=False)
    m.box(-.05, -26, DECK, 13.6, 8.6, .1, timber, bottom=False)
    for y, d in ((-14, 14), (13, 12)):
        m.box(9.25, y, DECK+.1, .75, d, .5, grass, bottom=False)
    m.box(-.1, -30.7, DECK, 13, 1, .8, leaf("8d8557"), bottom=False)
    m.box(-6.5, -26, DECK+.1, .9, 8, .7, leaf("8d8557"), bottom=False)
    if m.detail:
        for x, y, w, d in ((-1.8, -26.8, .9, 3.4), (.1, -24.9, 2.8, .9), (3.5, -27, 2.6, .9)):
            m.box(x, y, DECK+.1, w, d, .65, "b9cbd0", bottom=False)
        for x, y in ((-3, -23.4), (4, -23.3), (8, -24), (8, 19), (8, 23)):
            m.column(x, y, DECK+.75, .65, .08, "555c61", 8)
            m.column(x, y, DECK+.1, .09, .65, "555c61", 5, cap=False)
        w = m.wall((10.5, -31.5), (10.7, 27.5))
        w.box(w.length/2, COPING+.42, w.length, .06, .06, reveal, 0)
        for i in range(16):
            w.box(i*w.length/15, COPING, .06, .06, .42, reveal, 0)
        for x in (-5.1, -2.2, .7, 3.6, 6.5):
            m.box(x, -21.05, DECK, .15, .14, 3.6, reveal, top=False, bottom=False)
        for i in range(7):
            m.box(6.55, -20.5+i*2.5, DECK, .14, .15, 3.6, reveal, top=False, bottom=False)


def build(m):
    p = PLAN
    ground(m)
    curtain_wall(m, p[0], p[1], 0, SOFFIT, FLOORS, 1.52)
    curtain_wall(m, p[1], p[2], 1, SOFFIT, FLOORS, 1.62)
    # Continuous pale reveal divides the two L Street bays.
    for a, b in zip(p[2:5], p[3:6]):
        w = m.wall(a, b)
        w.panel(w.length/2, 0 if a != p[2] else SOFFIT, w.length,
                DECK-(0 if a != p[2] else SOFFIT), reveal, 0)
    # This bay reaches one storey lower than the corner.
    curtain_wall(m, p[5], p[6], 2, SOFFIT-STOREY, FLOORS+1, 1.53, pane_deep)
    for i in (6, 7):
        w = m.wall(p[i], p[i+1])
        w.panel(w.length/2, 0, w.length, DECK, precast, 0)
    ribbon_wall(m, p[8], p[9], 3)
    w = m.wall(p[9], p[10])
    w.panel(w.length/2, 0, w.length, DECK, precast, 0)
    ribbon_wall(m, p[10], p[11], 4)
    # South party wall, mostly hidden by the next building.
    w = m.wall(p[11], p[0])
    w.panel(w.length/2, 0, w.length, DECK, precast, 0)
    parapet(m)
    roof(m)
