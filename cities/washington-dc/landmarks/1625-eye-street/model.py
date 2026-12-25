"""Limestone street wall and glazed atrium below stepped glass office floors."""
from math import hypot
from zlib import crc32
from art import (ashlar, glass, metal, pavers, rectangle, window)

PLACE = dict(
    name='1625 Eye Street',
    at=[-77.037569, 38.9017035],
    angle=0,
    group='attraction',
    order=60,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[2, -8, 20, 18.45, 52, -22],
)

STONE = ashlar("d9cfbf")
TRIM = "e6ddce"
PLINTH = "aba193"
SPANDREL = "c0c5bb"
FRAME = metal("939b93")
PANE = glass("3e5c5e")
STONE_PANE = glass("344a4d")
LIT = [window("56706c"), window("5f7168"), window("4c686b")]
GRAVEL = "b9ab97"
PAVING = pavers("bdb5a4")
AQUA = glass("86aba0")
WOOD = "94775a"
GREEN = "718253"

BASE = -2.5
FIRST = 6.7      # floor above the double-height storefronts
STOREY = 3.3
STREET = 31.1    # limestone parapet
ROOF = 40.7      # survey median
TOWER = 44.1
CROWN = 49.7     # survey maximum is 49.98


def occupied(*key, share=18):
    """Same rooms at both detail levels."""
    n = crc32(repr(key).encode())
    return LIT[(n >> 8) % 3] if n % 100 < share else None


def inset(ring, d):
    """Offset a rectilinear counterclockwise plan inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            size = hypot(c-a, e-b)
            dx -= (e-b)/size*d
            dy += (c-a)/size*d
        out.append((x+dx, y+dy))
    return out


def shell(m, ring, z, top, paint, roof, rim, lip=.8, thick=.45, bottom=False):
    """Walls, a flat coping and a sunken roof, with one face per surface."""
    m.prism(ring, z, top, paint, cap=False, bottom=bottom)
    inner = inset(ring, thick)
    n = len(ring)
    for i in range(n):
        j = (i+1) % n
        a, b, c, d = ring[i], ring[j], inner[j], inner[i]
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), rim)
        m.quad((*c, top-lip), (*d, top-lip), (*d, top), (*c, top), rim)
    m.cap(inner, top-lip, roof)


def ribbons(m, a, b, floors, key, stop=None, pitch=1.62):
    """Office glazing between metal spandrels. Pairs of panes form rooms."""
    w = m.wall(a, b)
    length = w.length if stop is None else stop
    rooms = max(1, round(length/(2*pitch)))
    step = length/rooms
    for k in floors:
        z = FIRST+STOREY*k+.48
        w.panel(length/2, z, length-.16, 2.28, PANE, .05)
        for i in range(rooms):
            paint = occupied(key, k, i)
            if paint:
                w.panel(step*(i+.5), z+.5, step-.12, 1.78, paint, .085)
        if m.detail:
            w.panel(length/2, z+.4, length, .1, FRAME, .12)
    if m.detail:
        low = FIRST+STOREY*floors[0]
        high = FIRST+STOREY*(floors[-1]+1)
        for i in range(2*rooms+1):
            s = min(length-.05, max(.05, step*i/2))
            w.panel(s, low, .1, high-low, FRAME, .14)


def punched(m, a, b, count, key):
    """Seven rows of paired sashes in coursed limestone."""
    w = m.wall(a, b)
    step = w.length/count
    for k in range(7):
        z = FIRST+STOREY*k+.75
        for i in range(count):
            s = step*(i+.5)
            w.panel(s, z, 1.82, 1.75, occupied(key, k, i, share=24) or STONE_PANE, .05)
            if m.detail:
                w.panel(s, z, .09, 1.75, FRAME, .09)
                w.box(s, z-.16, 2.06, .2, .16, TRIM, .1)
        if m.detail:
            w.panel(w.length/2, z-.46, w.length, .09, PLINTH, .03)
            w.panel(w.length/2, z+2.02, w.length, .07, PLINTH, .03)


def storefronts(m, x0, x1, key):
    """Three tall shopfronts set back between limestone piers."""
    y, step = -26.3, (x1-x0)/3
    w = m.wall((x0, y+1.05), (x1, y+1.05))
    w.panel(w.length/2, BASE, w.length, 8.7, glass("405455"), 0)
    for i in range(4):
        width = 1.0 if i in (0, 3) else 1.9
        x = x0+.5 if i == 0 else x1-.5 if i == 3 else x0+step*i
        m.box(x, y+.53, BASE, width, 1.06, 8.7, STONE, top=False, bottom=False)
        if m.detail:
            m.box(x, y+.5, BASE, width+.16, 1.16, BASE*-1+.75, PLINTH, bottom=False)
            m.box(x, y-.1, 2.75, .26, .2, .8, window("b9a27a"))
            m.light(x, y-.3, 3.1, 2.6, "ffc98d")
    for i in range(3):
        s = step*(i+.5)
        if occupied(key, i, share=66):
            w.panel(s, .35, step-2.5, 2.7, window("736450"), .05)
        if m.detail:
            w.panel(s, 3.25, step-1.7, .75, metal("665044"), .1)
            for u in (-.25, .25):
                w.panel(s+step*u, 0, .12, 6.2, FRAME, .12)


def atrium(m):
    """Three glazed bays recessed in a tall stone portal."""
    a, b, y = -12.3, 5.3, -25
    w = m.wall((a, y), (b, y))
    bay = w.length/3
    w.panel(w.length/2, BASE, w.length, 28.7-BASE, glass("425a5f"), .04)
    # Lobby doors, then the interior visible through the upper glazing.
    for i in range(3):
        s = bay*(i+.5)
        w.panel(s, .2, bay-1.1, 2.7, window("8a7455"), .07)
        for k in range(7):
            z = FIRST+.65+3.04*k
            for j in range(3):
                n = crc32(repr(("atrium", i, k, j)).encode()) % 100
                if n < (92, 84, 62, 34, 14, 6, 0)[k]:
                    w.panel(s+(j-1)*(bay-.7)/3, z+.2, (bay-.7)/3-.1, 2.55,
                            window(("5d6771", "586976", "6c6860")[n % 3]), .07)
    for i in range(4):
        s = min(w.length-.24, max(.24, bay*i))
        w.box(s, BASE, .48, .62, 28.7-BASE, FRAME, .31)
    for k in range(8):
        w.box(w.length/2, FIRST+.5+3.04*k, w.length, .28, .22, FRAME, .14)
    if m.detail:
        for k in range(7):
            w.panel(w.length/2, FIRST+2.2+3.04*k, w.length, .08, FRAME, .18)
        for i in range(3):
            for j in range(1, 6):
                w.panel(bay*(i+j/6), BASE, .07, 28.2-BASE, FRAME, .2)
    # Stone lintel closes the recess at the same face as the street wall.
    m.box((a+b)/2, -25.65, 28.7, b-a, 1.3, STREET-28.7, STONE, top=False)
    if m.detail:
        for z, h in ((28.45, .25), (27.95, .2)):
            m.box((a+b)/2, -25.3 if z < 28 else -25.55, z, b-a, .6, h, FRAME)
    # Three shallow canopy trays reaching the surveyed projection.
    for i in range(3):
        x = a+bay*(i+.5)
        m.box(x, -27.55, 6.05, bay-.18, 4.5, .62, SPANDREL, top="c5c4ba")
        m.light(x, -27.4, 5.7, 5.2, "ffd49a")
        if m.detail:
            for j in range(1, 4):
                m.box(x+bay*(j/4-.5), -27.55, 6.67, .08, 4.3, .06, FRAME, bottom=False)
            m.box(x, -27.5, 6.67, bay-.3, .08, .06, FRAME, bottom=False)


def railing(m, path, z):
    if m.detail:
        m.rail([(x, y, z+1.05) for x, y in path], .04, FRAME, 3)
        for (a, b), (c, d) in zip(path, path[1:]):
            n = max(1, round(hypot(c-a, d-b)/2.4))
            for i in range(n):
                x, y = a+(c-a)*i/n, b+(d-b)*i/n
                m.box(x, y, z, .07, .07, 1.05, FRAME, top=False, bottom=False)


def pergola(m, x, y, z, w, d):
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*(w/2-.1), y+v*(d/2-.1), z, .18, .18, 2.8, "5e5b54", bottom=False)
        m.box(x, y+u*(d/2-.1), z+2.8, w, .2, .22, "5e5b54")
    n = 11 if m.detail else 5
    for i in range(n):
        m.box(x+(w-.4)*(i/(n-1)-.5), y, z+3.02, .17, d, .16, WOOD)


def rooftop(m):
    z = ROOF-.8
    # Penthouse: solid east range and an open cooling well at the west.
    m.prism(rectangle(3, 3.25, 20.0, 16.4), z, 46.1, "cfc4b1", GRAVEL)
    x0, x1, y0, y1, top = -19.0, -7.0, -4.95, 11.45, 46.1
    for x, y, w, d in ((x0+.2, 3.25, .4, 16.4), ((x0+x1)/2+.2, y0+.2, 11.6, .4),
                       ((x0+x1)/2+.2, y1-.2, 11.6, .4)):
        m.box(x, y, z, w, d, top-z, "cfc4b1", bottom=False)
    m.quad((x0+.4, y0+.4, z+.6), (x1, y0+.4, z+.6), (x1, y1-.4, z+.6), (x0+.4, y1-.4, z+.6), "59605f")
    m.box(-13.1, 5.2, z+.6, 6.4, 8.0, 4.6, metal("aab3b5"), bottom=False)
    for y in (3.3, 7.1):
        m.column(-13.1, y, z+5.2, 1.7, .55, "e0e0da", 16 if m.detail else 8, cap="4b5557")
        if m.detail:
            for k in range(3):
                m.box(-13.1, y, z+5.78, 3.0, .28, .06, "cbd0ce", angle=k*1.0472)
    m.box(-13, -1.9, z+.6, 5.2, 1.5, 2.0, metal("b8bfbe"), bottom=False)
    # Pale aqua canopy follows two sides of the roof pavilion.
    m.box(6, -6.35, 43.2, 19.2, 2.7, .16, AQUA)
    m.box(14.35, -3.3, 43.2, 2.5, 3.4, .16, AQUA)
    pavilion = m.wall((-3, -4.95), (13, -4.95))
    pavilion.panel(8, z+.15, 15.6, 2.7, PANE, .05)
    for i in (1, 4):
        pavilion.panel(16*(i+.5)/6, z+.2, 2.4, 2.5, LIT[1], .08)
    # Lift overrun, vents and access hatch.
    m.box(6.8, -2.6, 46.1, 7.2, 3.8, .55, "c5b9a6", top=GRAVEL, bottom=False)
    m.box(-28.4, .4, z, 2.8, 2.5, 1.5, metal("c4cbcc"), bottom=False)
    if m.detail:
        for x, y, w, d, h in ((4.3, 7.3, 1, 1, .8), (8.7, 6.6, 1.3, 1.7, 1.1), (8.8, 3.4, .7, 2.6, .6)):
            m.box(x, y, 46.1, w, d, h, metal("b8bfbe"), bottom=False)
        for x in (-7.7, -5.3):
            m.box(x, 13.2, z, 1.1, 1.0, .9, metal("c4cbcc"), bottom=False)
    # Main terrace, its east bay and the recessed paved court.
    d = z+.06
    m.quad((-10, -16.6, d), (9.1, -16.6, d), (9.1, -5, d), (-10, -5, d), PAVING)
    m.quad((9.1, -14.9, d), (28.8, -14.9, d), (28.8, -5.9, d), (9.1, -5.9, d), PAVING)
    m.quad((13.05, -5.9, d), (24.1, -5.9, d), (24.1, 11.4, d), (13.05, 11.4, d), pavers("aaa79c"))
    pergola(m, -.7, -10.1, z, 9.6, 4.0)
    pergola(m, 19, -6.6, z, 5.6, 8.6)
    railing(m, [(-10, -5.2), (-10, -16.6), (9.2, -16.6)], z)
    railing(m, [(14.3, -.9), (14.3, 11.3), (23.8, 11.3), (23.8, -.9), (14.3, -.9)], z)
    for x, y, w, l in ((-9, -10.6, 1.3, 9.4), (8.2, -13.1, 5.0, 1.5), (25.6, -7, 2.8, 1.1)):
        m.box(x, y, z, w, l, .65, "8e877a", top=GREEN, bottom=False)
    if m.detail:
        for x, y, w, l in ((-7, -15.4, 3, .9), (4.6, -15.4, 3, .9), (27.6, -10.6, .9, 4), (24.8, -13.9, 3.2, .8)):
            m.box(x, y, z, w, l, .65, "49577a", bottom=False)
        for x in (-3.4, .9):
            for y in (-11.1, -9.1):
                m.box(x, y, z, 2.4, .8, .6, "777a77", bottom=False)
        for x in (12, 16, 20.5):
            m.box(x, -13.6, z, 1.7, .9, .6, "d2cbbd", bottom=False)
    # Lower limestone terrace with raised beds and a planted edge.
    z = STREET-.8
    d = z+.06
    m.quad((-10.5, -25.7, d), (25.4, -25.7, d), (25.4, -19.4, d), (-10.5, -19.4, d), PAVING)
    m.quad((9.5, -19.4, d), (25.4, -19.4, d), (25.4, -15.6, d), (9.5, -15.6, d), PAVING)
    m.box(8, -25.2, z, 34, .75, 1.05, "8a7363", top=GREEN, bottom=False)
    m.box(24.9, -20.3, z, .7, 8.2, 1.05, "8a7363", top=GREEN, bottom=False)
    for i in range(6 if m.detail else 0):
        m.box(-5+2.9*i, -21.4, z, 2.1, 1.1, .62, "a1694b", top="86805a", bottom=False)
    for i in range(4 if m.detail else 0):
        m.box(17+1.9*i, -17, z, 1.2, 1.4, .62, "a1694b", top="86805a", bottom=False)


def tower(m):
    """Slim east bay with one more office floor and a pale glazed crown."""
    plan = [(29.4, -5.6), (38.55, -5.6), (38.6, 4.35), (29.4, 4.35)]
    shell(m, plan, BASE, TOWER, SPANDREL, "a9aaa3", SPANDREL, .6, .3)
    ribbons(m, plan[0], plan[1], range(11), "tower-s", pitch=1.16)
    ribbons(m, plan[1], plan[2], range(8, 11), "tower-e")
    ribbons(m, plan[2], plan[3], range(11), "tower-n")
    ribbons(m, plan[3], plan[0], range(10, 11), "tower-w")
    crown = inset(plan, .55)
    m.prism(crown, TOWER-.6, CROWN-.5, AQUA, "a4aba5")
    for w in m.walls(crown):
        for k in range(1, 8 if m.detail else 4):
            w.panel(w.length/2, TOWER+k*(.68 if m.detail else 1.36), w.length, .08, SPANDREL, .06)
        n = 8 if m.detail else 4
        for i in range(n+1):
            w.panel(min(w.length-.06, max(.06, w.length*i/n)), TOWER-.5, .1, CROWN-TOWER, SPANDREL, .08)
    # Translucent louver panels and paired outriggers seen from above.
    x0, x1 = 30.3, 37.7
    for i in range(3):
        y = -3.85+3.2*i
        m.box(34, y, CROWN-.5, x1-x0, 2.6, .16, "d1d5cc", bottom=False)
        if m.detail:
            m.box(34, y, CROWN-.34, x1-x0, .1, .1, FRAME, bottom=False)
    for x in (31.2, 36.8):
        m.box(x, -.6, CROWN-.34, .18, 9.4, .3, metal("e0e3df"))


def garage(m):
    """Low stone gatehouse carrying the open terrace beside the office wall."""
    plan = [(26, -26.15), (38.5, -26), (38.55, -5.6), (26, -5.6)]
    m.prism(plan, BASE, 7.5, STONE, cap=False)
    w = m.wall(plan[0], plan[1])
    inner = [(26, -25.6), (38.05, -25.6), (38.05, -5.6), (26, -5.6)]
    m.cap(inner, FIRST, PAVING)
    m.quad((*plan[0], 7.5), (*plan[1], 7.5), (*inner[1], 7.5), (*inner[0], 7.5), TRIM)
    m.quad((*plan[1], 7.5), (*plan[2], 7.5), (*inner[2], 7.5), (*inner[1], 7.5), TRIM)
    m.quad((*inner[1], FIRST), (*inner[0], FIRST), (*inner[0], 7.5), (*inner[1], 7.5), TRIM)
    m.quad((*inner[2], FIRST), (*inner[1], FIRST), (*inner[1], 7.5), (*inner[2], 7.5), TRIM)
    w.panel(1.6, 0, 1.5, 4.9, PANE, .05)
    w.panel(7.3, BASE, 7.4, 4.0-BASE, "39403f", .05)
    w.panel(7.3, 4.0, 7.4, 1.5, metal("77766d"), .06)
    m.light(33.3, -27, 3.6, 3.6, "ffd49a")
    if m.detail:
        for i in range(12):
            w.panel(3.9+6.8*i/11, 4.05, .06, 1.4, "4f514b", .09)
        for s in (2.95, 11.75):
            w.box(s, 2.7, .26, .2, .8, window("b9a27a"), .1)
        w.panel(w.length/2, 6.3, w.length, .08, PLINTH, .04)
        railing(m, [(26.5, -24.9), (37.5, -24.9), (37.5, -6)], FIRST)


def build(m):
    # Glass office block. Footprint edges come from the District outline.
    body = [(-32.45, -19.2), (-29.3, -19.2), (-29.3, -23.4), (-11, -23.4),
            (-11, -19.2), (9.3, -19.2), (9.3, -15.4), (29.4, -15.4),
            (29.4, -5.6), (24.65, -5.6), (24.65, 30.35), (6.6, 30.35),
            (6.6, 25.5), (-13.5, 25.5), (-13.5, 30.3), (-32.55, 30.3)]
    shell(m, body, BASE, ROOF, SPANDREL, GRAVEL, "d3d2c6")
    upper = range(7, 10)
    all_floors = range(10)
    for i in (2, 3, 4, 5):
        ribbons(m, body[i], body[i+1], upper, i)
    # The limestone meets this wall partway, leaving a full-height glass corner.
    ribbons(m, body[6], body[7], upper, 6)
    ribbons(m, (26, -15.4), body[7], range(7), "corner")
    ribbons(m, body[7], body[8], all_floors, 7)
    ribbons(m, (24.65, 4.35), body[10], all_floors, 9)
    for i in range(10, 15):
        ribbons(m, body[i], body[i+1], all_floors, i)
    ribbons(m, body[15], body[0], all_floors, 15, stop=27.5)
    # Loading entries in the alley and a low planted light court.
    m.prism([(-13.5, 25.5), (6.6, 25.5), (6.6, 30.33), (-13.5, 30.3)], BASE, 5.2, STONE, "8d907d")
    for a, b, spots in ((body[10], body[11], (4, 9.5, 14.8)), (body[14], body[15], (4.5, 13))):
        w = m.wall(a, b)
        for s in spots:
            w.panel(s, 0, 4.0, 4.2, "6c716d", .05)
    # Slightly lower link between the main roof and the east bay.
    m.quad((29.4, 4.35, BASE), (24.65, 4.35, BASE), (24.65, 4.35, 37.4), (29.4, 4.35, 37.4), SPANDREL)
    m.quad((24.65, -5.6, 37.4), (29.4, -5.6, 37.4), (29.4, 4.35, 37.4), (24.65, 4.35, 37.4), "8f9b98")
    ribbons(m, (29.4, 4.35), (24.65, 4.35), range(9), "link")
    railing(m, [(24.8, 4.2), (29.3, 4.2)], 37.4)

    # Limestone street wall with punched windows and a true recessed portal.
    street = [(-32.45, -26.3), (-12.3, -26.3), (-12.3, -25), (5.3, -25),
              (5.3, -26.3), (26, -26.2), (26, -15.4), (9.3, -15.4),
              (9.3, -19.2), (-32.45, -19.2)]
    m.prism(street, 6.2, STREET, STONE, cap=False, bottom=True)
    front = [(-32.45, -26.3), (5.3, -26.3), (26, -26.2), (26, -15.4)]
    back = [(-32.45, -25.8), (5.3, -25.8), (25.5, -25.7), (25.5, -15.4)]
    for i in range(3):
        a, b, c, d = front[i], front[i+1], back[i+1], back[i]
        m.quad((*a, STREET), (*b, STREET), (*c, STREET), (*d, STREET), TRIM)
        m.quad((*c, STREET-.8), (*d, STREET-.8), (*d, STREET), (*c, STREET), TRIM)
    m.cap([*back, (9.3, -15.4), (9.3, -19.2), (-32.45, -19.2)], STREET-.8, GRAVEL)
    punched(m, street[0], street[1], 6, "west")
    punched(m, street[4], street[5], 6, "east")
    punched(m, street[5], street[6], 3, "return")
    if m.detail:
        for a, b in ((street[0], street[1]), (street[4], street[5]), (street[5], street[6])):
            w = m.wall(a, b)
            w.box(w.length/2, STREET-.42, w.length, .22, .3, TRIM, .11)
            w.box(w.length/2, 6.25, w.length, .16, .28, TRIM, .08)
    storefronts(m, -32.45, -12.3, "west-shops")
    storefronts(m, 5.3, 26, "east-shops")
    # Solid portal jambs below the raised stone wall.
    m.quad((-12.3, -26.3, BASE), (-12.3, -25, BASE), (-12.3, -25, 6.2), (-12.3, -26.3, 6.2), STONE)
    m.quad((5.3, -25, BASE), (5.3, -26.3, BASE), (5.3, -26.3, 6.2), (5.3, -25, 6.2), STONE)
    atrium(m)
    garage(m)
    tower(m)
    rooftop(m)
