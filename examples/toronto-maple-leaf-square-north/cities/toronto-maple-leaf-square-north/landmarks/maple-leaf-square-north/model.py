"""Maple Leaf Square north tower, 65 Bremner Boulevard, Toronto."""
from math import ceil
from zlib import crc32
from art import glass, metal, standing_seam, warm


PLACE = dict(
    name="Maple Leaf Square North Tower", at=[-79.3805891, 43.6428131], angle=16.7, group="attraction",
    view=[0, 0, 106, 17.55, 62, 214],
    replace=[[(-15.3, -14.2), (-2.6, -14.2), (-2.6, -12.8), (13.1, -12.8), (14.6, -5.85),
              (18.1, 9.15), (17, 9.6), (5.1, 15.4), (-9.5, 15.4), (-9.5, 13.4), (-13.9, 13.4),
              (-13.9, 3.4), (-15.3, 3.4)]],
    lot=dict(ground=[(-15.7, -14.6), (14.2, -14.6), (18.6, 9.5), (5.2, 15.8), (-15.7, 15.8)],
             surface="plaza"),
)

# City outline, local metres. +Y faces Bremner Boulevard, -X faces York Street.
BODY = [(-15.3, -14.2), (-2.6, -14.2), (-2.6, -12.8), (13.1, -12.8), (14.6, -5.85), (13.4, -5.8),
        (17, 9.6), (5.1, 15.4), (5.2, 13.4), (-13.9, 13.4), (-13.9, -7.1), (-15.3, -7.1)]
BASE, DECK, ROOF, TOP = 36.8, 40.1, 176.5, 186.3
FLOORS = 44
RISE = (ROOF-DECK)/FLOORS
# Edge, start, end, projection of each stack of balconies.
BALCONIES = {2: (0, 11, 1.4), 5: (0, 15.7, 1.2), 8: (0, 14.7, 2), 9: (10, 20.5, 1.4)}

GLASS = glass("4d605f")
PALE = glass("93aaa5")
DEEP = glass("35464a")
SPANDREL = metal("807f7b")
MULLION = metal("5d6462")
SLAB = metal("a5a5a0")
RAIL = glass("8fa9a6")
DARK = metal("43484a")
CLAD = standing_seam("a39c98")
CAP = metal("bdb9b3")
CROWN = glass("7aa39c")
DECKING = "c9c8c2"
ROOM = warm("b59d78")


def room(edge, floor, bay):
    """The same scattered homes are awake at both detail levels."""
    n = crc32(f"{edge}/{floor}/{bay}".encode()) % 1000
    return "lit" if n < 95 else "pale" if n < 330 else "dark"


def facade(m, index, wall):
    strip = BALCONIES.get(index)
    bays = max(1, round(wall.length/2.25))
    width = wall.length/bays
    for f in range(FLOORS):
        z = DECK+f*RISE
        if wall.length > 2.5:
            wall.panel(wall.length/2, z, wall.length, .72, SPANDREL, .06)
        for b in range(bays if wall.length > 2.5 else 0):
            kind = room(index, f, b)
            if kind == "lit" or (kind == "pale" and m.detail):
                wall.panel((b+.5)*width, z+.84, width*.82, RISE-1.02,
                           ROOM if kind == "lit" else PALE, .05)
        if strip:
            a, b, out = strip
            s, w = (a+b)/2, b-a
            if m.detail:
                wall.box(s, z-.12, w, out, .24, SLAB, out/2)
                wall.panel(s, z+.12, w, 1.02, RAIL, out-.04)
            else:
                m.quad(wall.pt(a, z+.12, .02), wall.pt(a, z+.12, out),
                       wall.pt(b, z+.12, out), wall.pt(b, z+.12, .02), SLAB)
                wall.panel(s, z-.12, w, 1.2, SLAB if f % 2 else RAIL, out)
    if m.detail and wall.length > 2.5:
        for b in range(bays+1):
            wall.panel(min(max(b*width, .07), wall.length-.07), DECK, .13, ROOF-DECK, MULLION, .1)


def base(m):
    """Plain lower shaft. The shared podium around it belongs to the map."""
    m.prism(BODY, 0, BASE, DARK, cap=False)
    m.prism(BODY, BASE, DECK, SPANDREL, cap=False)
    for index, wall in enumerate(m.walls(BODY)):
        if wall.length < 2.5:
            continue
        for f in range(9):
            wall.panel(wall.length/2, 1+f*3.58, wall.length-.9, 1.9, DEEP, .05)


def crown(m):
    # Outer parapet, then the raised metal plant box and the glazed south-east room.
    for wall in m.walls(BODY):
        wall.panel(wall.length/2, ROOF-.1, wall.length, 1.2, SPANDREL, .06)
        m.quad(wall.pt(0, ROOF+1.1, -.3), wall.pt(0, ROOF+1.1, .06),
               wall.pt(wall.length, ROOF+1.1, .06), wall.pt(wall.length, ROOF+1.1, -.3), CAP)
        m.quad(wall.pt(wall.length, ROOF, -.3), wall.pt(0, ROOF, -.3),
               wall.pt(0, ROOF+1.1, -.3), wall.pt(wall.length, ROOF+1.1, -.3), CAP)
    m.cap(BODY, ROOF, DECKING)
    plant = [(-13.9, -4.3), (5.2, -4.3), (5.2, 13.4), (-13.9, 13.4)]
    m.prism(plant, ROOF, TOP, CLAD, DECKING)
    room_ring = [(3.9, -12.8), (13.1, -12.8), (15.2, -2.6), (7.8, -2.3)]
    m.prism(room_ring, ROOF, 182.2, CROWN, DECKING)
    m.box(-3.8, -7.4, ROOF, 7.2, 3.6, 2.7, CLAD, top=DECKING, bottom=False)
    m.box(-9.6, 10.1, TOP-.02, 4.4, 1.9, .06, DARK, bottom=False)
    if m.detail:
        for wall in m.walls(plant):
            wall.panel(wall.length/2, 182.9, wall.length, .1, DARK, .04)
            wall.panel(wall.length/2, TOP-.28, wall.length, .28, CAP, .05)
        for wall in m.walls(room_ring):
            n = ceil(wall.length/1.8)
            for i in range(1, n):
                wall.panel(i*wall.length/n, ROOF+1.1, .1, 4.6, MULLION, .04)
        m.beam((3.2, -6.5, ROOF+1.1), (7.1, -6.2, ROOF+1.1), .55, CAP, 8)
        for x, y in ((-1.4, 9.6), (2.4, 7.4), (-10.9, .2), (-3.1, -1.6)):
            m.column(x, y, TOP, .34, .02, MULLION, 8)


def build(m):
    base(m)
    m.prism(BODY, DECK, ROOF, GLASS, cap=False)
    for index, wall in enumerate(m.walls(BODY)):
        facade(m, index, wall)
    crown(m)
