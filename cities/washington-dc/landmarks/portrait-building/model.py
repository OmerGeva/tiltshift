"""701 8th Street NW: buff brick bays, a curved stone corner and a roof rotunda.

The outline follows the District footprint survey. Storey divisions, setbacks
above the sixth floor and roof equipment are proportioned by eye.
"""
from math import cos, sin, pi, radians
from art import brick, clear_glass, glass, metal, window

PLACE = dict(
    name="The Portrait Building",
    at=[-77.0226104, 38.8988373],
    angle=0,
    group="attraction",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-4, -6, 13, 18.75, 56, 42],
)

buff = brick("dfc19c")
stone = "e8dcc3"
trim = "f0e8d8"
granite = "6d6c6c"
steel = metal("8f979b")
gravel = "cdc2a8"
pane = glass("41565c")
shop = glass("37484e")
glow = [window("4b6064"), window("55676a"), window("475b62")]

# Floor levels in metres. The surveyed median roof is 27.6.
FLOOR = [0, 4.3, 7.65, 11.0, 14.35, 17.7, 21.05, 24.4]
ROOF = 27.6
NORTH, WEST, SOUTH = 25.0, -13.8, -25.45
CX, CY, R = -6.2, -17.88, 7.6          # curved corner
RX, RY, RR = -7.4, -18.6, 3.9          # rotunda


def lit_room(side, bay, floor):
    """The same scattered rooms glow at both levels of detail."""
    k = (side*37 + bay*bay*11 + bay*29 + floor*floor*17 + floor*53) % 23
    return glow[k % 3] if k in (2, 7, 11, 18, 21) else None


def arc(r, a, b, n, x=CX, y=CY):
    return [(x+r*cos(radians(a+(b-a)*i/n)), y+r*sin(radians(a+(b-a)*i/n)))
            for i in range(n+1)]


def light(m, wall, s, z, w, h, room, out):
    """One bay of glazing. Only half of the bay glows when it is occupied."""
    wall.panel(s, z, w, h, pane, out)
    if room:
        wall.panel(s-w*.25, z+.06, w*.44, h-.12, room, out+.05)


def street_front(m, wall, n, side):
    bay = wall.length/n
    open_w = bay-1.72
    wall.panel(wall.length/2, 0, wall.length, FLOOR[6], buff, 0)
    # Two-storey base, string course and the stone cornice over floor six.
    for z, h, d in ((7.3, .42, .62), (20.55, .5, .55)):
        wall.box(wall.length/2, z, wall.length, d, h, trim, d/2)
    if m.detail:
        wall.box(wall.length/2, 4.12, wall.length, .5, .24, trim, .25)
    for i in range(n+1):
        s = min(max(i*bay, .43), wall.length-.43)
        w = .86 if i in (0, n) else 1.72
        wall.box(s, .95, w, .42, 6.35, buff, .21)
        wall.box(s, 0, w, .5, .95, granite, .25)
        wall.box(s, 7.72, w, .32, 12.83, buff, .16)
        if m.detail:
            wall.box(s, 18.9, .42, .5, 2.2, trim, .3)
    for i in range(n):
        s = (i+.5)*bay
        wall.panel(s, .35, open_w, 3.35, shop, .05)
        light(m, wall, s, 4.85, open_w, 2.15, lit_room(side, i, 1), .05)
        wall.panel(s, 7.72, open_w, 12.83, stone, .05)
        for f in range(2, 6):
            light(m, wall, s, FLOOR[f]+.92, open_w-.12, 2.05,
                  lit_room(side, i, f), .1)
        if m.detail:
            wall.panel(s, 3.05, open_w, .1, steel, .1)
            for j in (-1, 0, 1):
                t = s+j*open_w*.32
                wall.panel(t, .35, .08, 3.35, steel, .12)
                if j == 0:
                    wall.panel(t, 4.85, .08, 2.15, steel, .17)
                wall.box(t, 7.9, .1, .14, 12.4, steel, .2, top=False)
            for f in range(2, 6):
                wall.box(s, FLOOR[f]+.78, open_w, .2, .14, trim, .12)


def attic(m, wall, n, side, floor=6):
    """Broad stone bays with ribbon windows above the brick order."""
    bay = wall.length/n
    z = FLOOR[floor]
    for i in range(n):
        s = (i+.5)*bay
        light(m, wall, s, z+.75, bay-.95, 1.8, lit_room(side, i, floor), .05)
        if m.detail:
            for j in (-1, 0, 1):
                wall.panel(s+j*(bay-.95)*.27, z+.75, .08, 1.8, steel, .14)


def pins(m, wall, n, z, top, out):
    """Slender stone masts with ribbed heads mark every pier."""
    bay = wall.length/n
    for i in range(n+1):
        s = min(max(i*bay, .3), wall.length-.3)
        wall.box(s, z, .3, .34, top-z, trim, out)
        if m.detail:
            for k in range(3):
                wall.box(s, top-.25-k*.32, .46, .5, .13, trim, out)


def railing(m, wall, z, out, step=1.6):
    if not m.detail:
        return
    for h in (.5, .95):
        wall.box(wall.length/2, z+h, wall.length, .06, .06, steel, out)
    n = max(2, round(wall.length/step))
    for i in range(n+1):
        wall.box(wall.length*i/n, z-.5, .08, .08, 1.75, steel, out, top=False)


def corner(m):
    """Three glazed stone bays turn 8th Street into G Street."""
    curve = arc(R, 180, 270, 6)
    for i, (a, b) in enumerate(zip(curve, curve[1:])):
        w = m.wall(a, b)
        c = w.length/2
        w.panel(c, 0, w.length, FLOOR[6], stone, 0)
        side = 1 if i % 2 == 0 else -1
        # Paired facets meet at a mullion, with a stone pilaster outside.
        w.panel(c+side*.16, .35, w.length-.36, 3.35, shop, .05)
        for f in range(1, 6):
            z = FLOOR[f]+(.6 if f == 1 else .92)
            room = lit_room(3, i, f)
            w.panel(c+side*.16, z, w.length-.36, 2.05, room or pane, .05)
        if m.detail:
            for f in range(1, 6):
                w.box(c, FLOOR[f]+(.42 if f == 1 else .74), w.length, .2, .16, trim, .1)
                w.box(c, FLOOR[f]+(2.72 if f == 1 else 3.04), w.length, .16, .12, trim, .08)
            w.panel(c, 4.0, w.length, .1, steel, .08)
        w.box(c, 20.7, w.length+.1, .5, .4, trim, .2)
        railing(m, w, 21.1, .05, 1)
    for k, a in enumerate((180, 210, 240, 270)):
        t = radians(a)
        x, y = CX+(R+.12)*cos(t), CY+(R+.12)*sin(t)
        m.box(x, y, 0, .5, .62, 23.4, trim, t)
        if m.detail:
            for q in range(3):
                m.box(x, y, 23.05-q*.32, .66, .78, .13, trim, t)
            # Raking struts tie the masts to the rotunda.
            m.beam((x, y, 22.7), (RX+RR*cos(t), RY+RR*sin(t), 24.9), .11, trim, 4)
    if m.detail:
        for a in (195, 225, 255):
            t = radians(a)
            r = R+.05
            m.box(CX+r*cos(t), CY+r*sin(t), 4.4, .12, .12, 16.3, steel, t, top=False)


def rotunda(m):
    n = 16
    m.column(RX, RY, FLOOR[6], RR, 1.35, stone, n, cap=False)
    m.column(RX, RY, 22.4, RR-.06, 3.1, pane, n, cap=False)
    m.column(RX, RY, 25.5, RR, 3.0, stone, n, cap=False)
    m.column(RX, RY, 28.5, RR, .001, gravel, n)
    ring = [(RX+RR*cos(2*pi*i/n), RY+RR*sin(2*pi*i/n)) for i in range(n)]
    for i in (8, 11):
        w = m.wall(ring[i], ring[i+1])
        w.panel(w.length/2, 22.5, w.length-.2, 2.9, glow[i % 3], .08)
    if m.detail:
        m.edge(ring, 28.5, .13, trim, 4)
        for i, (x, y) in enumerate(ring):
            if 6 <= i <= 15:
                t = 2*pi*i/n
                m.box(x+.1*cos(t), y+.1*sin(t), 22.4, .14, .1, 6.8, steel, t)


def canopy(m, ring, z=3.95):
    m.prism(ring, z, z+.12, clear_glass("a9bcc0") if m.detail else steel, bottom=True)
    if m.detail:
        m.edge(ring, z+.02, .07, steel, 4)


def roofscape(m):
    # A long plant room with an open well at its north end.
    x0, x1, y0, y1, y2, top = -4.2, 7.9, -15.2, 13.2, 24.7, 31.8
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], ROOF, top, stone, gravel)
    t = .3
    for x, y, w, d in ((x0+t/2, (y1+y2)/2, t, y2-y1), (x1-t/2, (y1+y2)/2, t, y2-y1),
                       ((x0+x1)/2, y2-t/2, x1-x0-2*t, t)):
        m.box(x, y, ROOF, w, d, top-ROOF, stone, bottom=False)
    m.box(3.1, 19.6, ROOF+.3, 4.4, 5.2, 2.7, steel, bottom=False)
    for y in (18.3, 20.9):
        m.column(2.2, y, ROOF+3, 1.0, .25, metal("5c6468"), 12)
    if m.detail:
        m.box(-2.3, -1, top, .28, 28, .22, metal("b9bfc0"), bottom=False)
        m.box(0, -16.1, ROOF, 1.7, 1.5, 1.3, steel, bottom=False)
        m.box(4, -16.1, ROOF, 2.4, 1.4, 1.1, steel, bottom=False)
        m.box(4.1, -3.3, top, .9, .9, .35, granite, bottom=False)
    # Rooftop antennas account for the highest survey return.
    m.box(.8, 10.5, top, 3.4, .12, .12, steel)
    m.column(3.1, 10.5, top, .08, 2.25, steel, 6)
    for a in range(3):
        q = a*2*pi/3
        m.box(3.1+.75*cos(q), 10.5+.75*sin(q), top+.5, .16, .34, 1.4, "dedfda", q)


def build(m):
    curve = arc(R, 180, 270, 6)
    east = [(13.6, 5.5), (15.15, 5.5), (15.15, NORTH)]
    lower = curve+[(13.6, SOUTH)]+east+[(WEST, NORTH)]
    seven = [(-6, -23.4), (13.6, -23.4)]+east+[
        (-13.5, NORTH), (-13.5, -17), (-10.1, -17), (-10.1, -18.4), (-6, -18.4)]
    eight = [(-6, -21.2), (13.6, -21.2)]+east+[
        (-10.1, NORTH), (-10.1, -17.5), (-6, -17.5)]
    west = m.wall((WEST, NORTH), (WEST, CY))
    south = m.wall((CX, SOUTH), (13.6, SOUTH))

    # Alley side and party walls. Upper storeys step back from both streets.
    for p, q in zip(lower[7:], lower[8:]):
        w = m.wall(p, q)
        w.panel(w.length/2, 0, w.length, FLOOR[6], buff, 0)
    m.cap(lower, FLOOR[6], gravel)
    m.prism(seven, FLOOR[6], FLOOR[7], stone, gravel)
    m.prism(eight, FLOOR[7], ROOF, stone, gravel)

    street_front(m, west, 9, 0)
    street_front(m, south, 4, 1)
    corner(m)

    west7 = m.wall((-13.5, NORTH), (-13.5, -17))
    south7 = m.wall((-3.4, -23.4), (13.6, -23.4))
    attic(m, west7, 9, 0)
    attic(m, south7, 4, 1)
    west8 = m.wall((-10.1, NORTH), (-10.1, -14.5))
    south8 = m.wall((-3.4, -21.2), (13.6, -21.2))
    attic(m, west8, 9, 2, 7)
    attic(m, south8, 4, 4, 7)
    for w in (west7, south7):
        w.box(w.length/2, 24.2, w.length, .3, .4, trim, .1)
        railing(m, w, 24.6, .05)
    for w in (west8, south8):
        w.box(w.length/2, 27.4, w.length, .4, .5, trim, 0)
    pins(m, west, 9, 21.05, 26.1, -.05)
    pins(m, south, 4, 21.05, 24.6, -.05)
    if m.detail:
        railing(m, south, 21.1, -.05)
        for i in range(5):
            x = min(CX+i*4.95, 13.3)
            if i:
                m.beam((x, SOUTH+.1, 23.5), (x, -23.4, 23.5), .1, trim, 4)

    # The alley elevation rises above low neighbours to the east.
    for x, a, b, n, floors in ((13.6, -24, 3, 5, (5, 6, 7)), (15.15, 6.5, 24, 4, range(1, 8))):
        w = m.wall((x, a), (x, b))
        for i in range(n):
            for f in floors:
                if x == 13.6 and i == 0 and f > 5:
                    continue
                w.panel((i+.5)*w.length/n, FLOOR[f]+.95, 1.7, 1.75,
                        lit_room(5, i, f) or pane, .06)
    for x, y, w, d in ((13.45, -7.85, .3, 26.7), (15, 15.25, .3, 19.5), (14.3, 5.65, 1.4, .3)):
        m.box(x, y, ROOF, w, d, .4, trim, bottom=False)

    rotunda(m)
    # Surveyed street canopies: corner, office entrance and north shop.
    outer, inner = arc(9.2, 184, 266, 6), arc(R, 184, 266, 6)
    if m.detail:
        for i in range(6):
            canopy(m, [outer[i], outer[i+1], inner[i+1], inner[i]])
    else:
        canopy(m, outer+inner[::-1])
    canopy(m, [(-15.4, -11.6), (WEST, -11.6), (WEST, -4.2), (-15.4, -4.2)])
    canopy(m, [(-15.4, 6.5), (WEST, 6.5), (WEST, 9.6), (-15.4, 9.6)])
    m.light(-15.2, -7.9, 3.6, 6, "ffc58a")
    m.light(CX-6.2, CY-6.2, 3.6, 7, "ffc58a")
    roofscape(m)
