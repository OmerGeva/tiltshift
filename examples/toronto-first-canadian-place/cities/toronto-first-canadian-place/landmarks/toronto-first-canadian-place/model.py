"""The office tower at 100 King Street West, Toronto, after its 2012 glass recladding."""
from math import cos, pi, sin, tau
from art import glass, lit, metal, rectangle, warm


# Outline measured from the City massing record. South is King Street.
X, Y = 29.1, 27.6          # outer half widths
U, V = 24.35, 22.85        # half widths at the recessed corners
PARAPET, DECK = 287.4, 284.0


def outline(d=0.):
    x, y, u, v = X-d, Y-d, U-d, V-d
    return [(-u, -y), (u, -y), (u, -v), (x, -v), (x, v), (u, v),
            (u, y), (-u, y), (-u, v), (-x, v), (-x, -v), (-u, -v)]


PLACE = dict(name="First Canadian Place", at=[-79.38169265, 43.64876614], angle=16.95,
             group="tower", view=[0, 0, 172, 16.42, 60, -44], detail=84,
             replace=[outline()],
             lot=dict(ground=outline(-1.), surface="plaza"))

FLOORS, PITCH, PANE = 69, 3.86, 1.42
FIRST = 12.3               # sill of the lowest repeated window row
BAY, END = 3.045, 1.5      # ten-foot panels between solid end strips
BASE = 10.4                # white fascia above the lobby
HEAD = FIRST+(FLOORS-1)*PITCH+PANE

WHITE = "e8ece8"
SOFFIT = "aeb5b3"
JOINT = "a9b1af"
GLASS = glass("35414a")
BRONZE = metal("3d322b")
BRONZE_GLASS = glass("2a2524")
MULLION = metal("6c665d")
ROOF = "aaa69d"
STEEL = metal("c3c6c2")
TAN = metal("ad9d78")


def occupied(side, floor, bay):
    n = (side*7919+floor*104729+(bay//2)*1299709) & 0xffffffff
    n = ((n ^ (n >> 13))*1274126177) & 0xffffffff
    n = (n ^ (n >> 16)) & 1023
    return n < 118+(70 if floor % 11 == side*2 else 0)


def rooms(face, side, floor, bays, start, width, z, out):
    """Neighbouring lit bays share one small panel."""
    i = 0
    while i < bays:
        j = i
        while j < bays and j-i < 3 and occupied(side, floor, j):
            j += 1
        if j > i:
            tint = ("8f7c5d", "85755f", "978869")[(floor*3+i+side) % 3]
            face.panel(start+(i+j)/2*width, z+.12, (j-i)*width-.24, PANE-.24, warm(tint), out)
        i = max(j, i+1)


def main_face(m, face, side):
    s = face.length/2
    bays = round((face.length-2*END)/BAY)
    width = (face.length-2*END)/bays
    span = face.length-2*END
    back = -.24 if m.detail else 0
    # Solid strips run unbroken up both edges and join the blank top band.
    for t in (END/2, face.length-END/2):
        face.panel(t, BASE, END, PARAPET-BASE, WHITE, 0)
    if m.detail:
        face.panel(s, FIRST, span, HEAD-FIRST, GLASS, back)
    for f in range(FLOORS+1):
        low = BASE if f == 0 else FIRST+(f-1)*PITCH+PANE
        high = PARAPET if f == FLOORS else FIRST+f*PITCH
        face.panel(s, low, span, high-low, WHITE, 0)
        if m.detail and f < FLOORS:
            m.quad(face.pt(END, high, back), face.pt(face.length-END, high, back),
                   face.pt(face.length-END, high, 0), face.pt(END, high, 0), SOFFIT)
        if m.detail and f:
            m.quad(face.pt(END, low, 0), face.pt(face.length-END, low, 0),
                   face.pt(face.length-END, low, back), face.pt(END, low, back), SOFFIT)
        if f < FLOORS:
            if not m.detail:
                face.panel(s, high, span, PANE, GLASS, 0)
            rooms(face, side, f, bays, END, width, high, back+.06)
    if m.detail:
        for i in range(bays+1):
            face.panel(END+i*width, BASE, .11, PARAPET-BASE, JOINT, .035)
        for i in range(bays):
            face.panel(END+(i+.5)*width, FIRST, .13, HEAD-FIRST, MULLION, back+.12)
        for z in (HEAD+2.8, HEAD+5.6, HEAD+8.4):
            face.panel(s, z, face.length, .08, JOINT, .03)


def corner_face(m, face, side):
    """Bronze glass in the four recessed corners, continuous to the roof."""
    s = face.length/2
    face.panel(s, 0, face.length, PARAPET, BRONZE, 0)
    if not m.detail:
        # A long pane keeps the sheen of the glass at a distance.
        face.panel(s, FIRST, face.length-.7, HEAD-FIRST, BRONZE_GLASS, .06)
    else:
        for f in range(FLOORS):
            face.panel(s, FIRST+f*PITCH, face.length-.5, PANE, BRONZE_GLASS, .05)
        for t in (.36, .68):
            face.panel(face.length*t, FIRST, .1, HEAD-FIRST, MULLION, .09)
    for f in range(FLOORS):
        if occupied(side+4, f, side) and f % 2:
            face.panel(s*1.04, FIRST+f*PITCH+.13, 1.35, PANE-.26, warm("86693f"), .12)


def base(m, face, side):
    """Lobby glass behind white piers. The shared podium stays on the map."""
    s, n = face.length/2, 8
    face.panel(s, 0, face.length, BASE-1.1, GLASS, -.9)
    face.box(s, BASE-1.1, face.length, .9, 1.1, WHITE, -.45)
    for i in range(n+1):
        face.box(.5+(face.length-1)*i/n, 0, 1., .9, BASE-1.1, WHITE, -.45, top=False)
    for i in range(n):
        if (i+side) % 3 == 1:
            face.panel(.5+(face.length-1)*(i+.5)/n, 4.95, 4.2, 2.6, warm("a8895f"), -.82)
    if m.detail:
        for z in (4.6, 7.9):
            face.panel(s, z, face.length, .16, MULLION, -.76)
        for t in (.2, .5, .8):
            m.light(*face.xy(face.length*t, .8), 3.4, 6, "ffd6a0")


def mast(m, x, y, bottom, lattice, tip, r, tint):
    legs = [(x+r*cos(tau*i/3+.5), y+r*sin(tau*i/3+.5)) for i in range(3)]
    if m.detail:
        for a in legs:
            m.beam((*a, bottom), (x+(a[0]-x)*.6, y+(a[1]-y)*.6, lattice), .13, tint, 3)
        n = round((lattice-bottom)/3.2)
        for k in range(n):
            z, top = (bottom+(lattice-bottom)*(k+j)/n for j in (0, 1))
            p, q = (1-.4*(k+j)/n for j in (0, 1))
            for i in range(3):
                a, b = legs[i], legs[(i+1) % 3]
                m.wire((x+(a[0]-x)*p, y+(a[1]-y)*p, z),
                       (x+(b[0]-x)*q, y+(b[1]-y)*q, top), .07, tint)
    else:
        m.beam((x, y, bottom), (x, y, lattice), r*.62, tint, 3, r*.4)
    m.beam((x, y, lattice-.2), (x, y, tip-.45), .27, tint, 4, .11)
    m.column(x, y, tip-.45, .3, .45, lit("ff4b3e"), 5)


def roof(m):
    inner = outline(.45)
    m.cap(inner, DECK, ROOF)
    m.cap(outline(), PARAPET, WHITE, holes=[inner[::-1]])
    # The inside of the parapet faces the deck.
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, "c5c8c3")
    # Central block, 29.8 by 27.8 m in the City record.
    m.box(0, 0, DECK, 29.8, 27.8, 7.5, "c8c3b7", top="b4aea2", bottom=False)
    for y in (-18.9, 18.9):
        m.box(0, y, DECK, 29.8, 9.4, 1.5, "756f65", top="5c5a55", bottom=False)
        for x in (-7.1, 0, 7.1):
            m.column(x, y, DECK+1.5, 2.8, .75, STEEL, 16 if m.detail else 8, cap="3d4244")
            if m.detail:
                for k in range(3):
                    m.box(x, y, DECK+2.27, 5.1, .5, .12, "e4e6e2", angle=k*pi/3+.2, bottom=False)
                m.column(x, y, DECK+2.27, .5, .35, STEEL, 8)
        if m.detail:
            for x in (-14.6, -10.65, -3.55, 3.55, 10.65, 14.6):
                m.box(x, y, DECK+1.5, .4, 9.4, .7, TAN, bottom=False)
            for t in (-4.5, 4.5):
                m.box(0, y+t, DECK+1.5, 29.8, .4, .7, TAN, bottom=False)
    if m.detail:
        top = DECK+7.5
        for a in m.walls(rectangle(0, 0, 29.8, 27.8)):
            a.box(a.length/2, top, a.length, .4, .7, "dcdad2", -.2)
            for i in range(1, 10):
                a.panel(a.length*i/10, DECK, .16, 7.5, "a49e92", .05)
        for i in range(9):
            m.column(-8+i*1.9, 7.2, top, .42, 1.15, metal("7e7b75"), 7)
        for d in (2.1, 3.3):
            ring = outline(d)
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.wire((*a, DECK+.3), (*b, DECK+.3), .09, STEEL)
        for x, y, w, d, h in ((21, 8, 3.4, 4.6, 2.1), (20.4, -5, 2.1, 3.4, 1.7), (20, 16, 2.2, 3.4, 1.8),
                              (-21, 14, 4.3, 2.4, 1.8), (-20.4, -9, 2.8, 2.8, 1.8)):
            m.box(x, y, DECK, w, d, h, "d3d3cc", bottom=False)
        for y in (6.2, 9.8):
            m.column(-23, y, DECK, 1., 1.2, STEEL, 10, .6)
        for x, y in ((15.6, 12), (-15.6, -11), (15.6, -11)):
            m.wire((x, y, DECK), (x, y, top+5.5), .12, STEEL)
    # The window cleaning rig parks by the southwest corner.
    m.box(-18.8, -21.6, DECK, 4.2, 3.2, 3.1, "e3e4de", bottom=False)
    m.beam((-18.8, -21.6, DECK+3.2), (-10.8, -23.6, DECK+3.7), .4, STEEL, 4)
    mast(m, 3.2, -12.9, DECK+7.5, 327, 344.3, 1.25, metal("d7d8d4"))
    mast(m, 3.2, 16.4, DECK+1.5, 325, 334.5, 1.15, metal("4b4d4f"))
    # Stacked broadcast elements thicken the upper north mast.
    m.column(3.2, 16.4, 304, 1.5, 17, metal("5a5b5a"), 6)


def build(m):
    main = corner = 0
    for i, face in enumerate(m.walls(outline())):
        if i % 3 == 0:
            main_face(m, face, main)
            base(m, face, main)
            main += 1
        else:
            corner_face(m, face, corner)
            corner += 1
    # Close the narrow slot behind the lobby piers.
    m.cap(outline(), BASE-1.1, SOFFIT)
    roof(m)
