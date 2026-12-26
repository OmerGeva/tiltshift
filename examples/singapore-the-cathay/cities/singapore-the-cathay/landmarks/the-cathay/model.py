"""The Cathay, 2 Handy Road, Singapore.

The kept 1939 cinema front, the 2006 glass drum behind it and the apartment
slab on its roof deck. X runs along the front. Y runs in from Handy Road.
"""
from math import cos, pi, sin

from art import (clear_glass, edges, glass, lit, metal,
                 warm, washed, water)

# Tower outline from Open Buildings 6PH57RXX+W25W, in the frame of its long side,
# squared at the rear and moved 2 m south for the dataset's usual offset here.
TOWER = [(-23, 34.2), (23, 34.2), (23, 71.3), (11.9, 71.3), (11.9, 62.7), (4.8, 62.7), (4.8, 71.3), (-10.5, 71.3),
         (-10.5, 62.7), (-13.8, 62.7), (-13.8, 49.1), (-23, 49.1)]
CX, CY, R = 13.5, 37.5, 50.4          # the drum, estimated by eye
WEST, EAST = pi+.19, 2*pi-1.174       # its two ends, as angles
DECK, SCREEN, TOP = 28.4, 33, 60.4
N = 26


def arc(r, n=N, a=WEST, b=EAST):
    return [(CX+r*cos(a+(b-a)*i/n), CY+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


OUTLINE = arc(R) + [(33, -9.6), (38.1, -9.6), (38.1, 34.2), (23, 34.2)] + TOWER[2:] + [(-36.8, 34.2)]
# West to east: left, right, front, corner radius, height of each cinema bay.
# A half-metre module, proportioned from the 16.5 m entrance block in photos.
BAYS = [(-10, -6.5, -12, 1.1, 13.5), (-6.5, -3, -12, 1.1, 13.5), (-3, 3, -15, 2.1, 14.5),
        (3, 10, -19, .3, 15), (10, 16, -20.5, 2.1, 14.5), (31, 37, -18, 2.1, 14.5)]
FRONT = -22
FOOT = [(-10, -6), (-10, -12), (-3, -12), (-3, -15), (3, -15), (3, -19), (10, -19), (10, -20.5),
        (16, -20.5), (16, -22), (31, -22), (31, -18), (37, -18), (37, -9.6)]

PLACE = dict(name="The Cathay", at=[103.8476664, 1.2992969], angle=10.131,
             group="attraction", view=[2, 14, 24, 18.6, 62, -24], detail=70,
             replace=[OUTLINE, FOOT + [(33, -8.8), (13, -11)]],
             lot=dict(ground=[(-37.4, 34.9), (-37.4, 30.4), (-36.4, 23), (-32, 12), (-25, 3), (-17, -4.6),
                              (-10.6, -9), (-10.6, -12.8), (-3.6, -13.2), (-3.6, -15.8), (2.4, -16),
                              (2.4, -20.8), (15.4, -21.6), (17, -26.3), (30.2, -26.3), (31.8, -22.4),
                              (37.8, -18.6), (38.6, -10), (38.6, 34.9), (24.9, 34.9), (24.9, 71.7),
                              (-11.2, 71.7), (-14.6, 63.9), (-14.6, 50), (-24.4, 50), (-24.4, 34.9)],
                      surface="plaza"))

STONE = "d9cfbc"
FLOOD = washed("d9cfbc")
LEDGE = "e6ddcc"
SHADE = "ab9f8c"
WHITE = metal("dfe3e4")
STEEL = metal("9aa3a6")
CAP = metal("7d8587")
PANE = glass("4d6c78")
TEAL = glass("3b5866")
DARK = glass("26323a")
DRUM = glass("6d97a3")
PALE = washed("d5dfdc")
DECKING = "a5917a"
ROOM = warm("6f7873")
SHOP = warm("7d999c")


def bay(u0, u1, front, r, back, grow=0):
    """A bay with rounded front corners. Growth is outward only."""
    n = 5 if r > 1 else 1
    f, r = front-grow, r+grow
    left = [(u0+r-r*cos(pi/2*i/n), f+r-r*sin(pi/2*i/n)) for i in range(n+1)]
    right = [(u1-r+r*sin(pi/2*i/n), f+r-r*cos(pi/2*i/n)) for i in range(n+1)]
    return left + right + [(u1, back), (u0, back)]


def drum(m):
    ring = arc(R)
    # Set the shopfronts in below the western half. The glass sails over them.
    m.prism(arc(R-3.2, 13) + [(37.5, -5), (37.5, 34.2), (-33.6, 34.2)], 0, 6.4, TEAL, cap=False)
    body = ring + [(33, -5), (37.5, -5), (37.5, 34.2), (-36.8, 34.2)]
    m.prism(body, 6.4, DECK, DRUM, cap=DECKING, bottom=True)
    for i, (a, b) in enumerate(edges(ring[:])):
        if i == N:
            break
        wall = m.wall(a, b)
        s, w = wall.length/2, wall.length
        # The big cinema wall behind the glass, pale and softly lit.
        if 9 <= i < 16:
            wall.panel(s, 18.1, w, 9.9, PALE, .1)
        # A glass parapet around the terrace, seen from both sides.
        wall.panel(s, DECK, w, SCREEN-DECK, clear_glass("a9c9cf"), 0)
        m.wall(b, a).panel(s, DECK, w, SCREEN-DECK, clear_glass("a9c9cf"), 0)
        for z in ((6.4, 14.3, 21.9, DECK) if m.detail else (6.4, DECK)):
            wall.box(s, z-.15, w+.06, .34, .3, STEEL, .1)
        if m.detail:
            for z in (10.3, 18, 25.4, 30.7):
                wall.panel(s, z, w, .14, WHITE, .16)
            wall.box(0, 6.4, .12, .24, SCREEN-6.4, WHITE, .12, top=False)
            wall.panel(s, 6.6, .07, SCREEN-6.6, WHITE, .14)
        # Occupied bays, scattered by level. Both levels of detail share them.
        for f, z in enumerate((6.9, 10.6, 14.6, 18.3, 22.2)):
            if (i*7+f*5+i*f*3) % 13 < 3 and not (9 <= i < 16 and z > 17):
                wall.panel(s, z, w*.88, 2.7, SHOP, .06)
    m.prism(arc(R+.55) + arc(R-.7)[::-1], SCREEN, SCREEN+.55, CAP, bottom=True)
    for i, (x, y) in enumerate(arc(R-1.3, 13)):
        if 0 < i < 13:
            m.column(x, y, DECK, .36, SCREEN-DECK, WHITE, 8 if m.detail else 4, cap=False)
        if 0 < i < 7:
            m.column(x, y, 0, .5, 6.4, WHITE, 8 if m.detail else 4, cap=False)
    # White fin closing the west end of the glass.
    m.box(-36.7, 31.1, 0, 1, 7.4, SCREEN+1.4, WHITE)


def terrace(m):
    m.box(17, 13, DECK, 24, 9.5, .5, "8f7f6b", bottom=False)
    m.box(17, 13, DECK+.5, 22, 7.4, .12, water("3f9db4"), bottom=False)
    for x, y, w, d in ((-6, 30.7, 20, 2.2), (17, 30.7, 11, 2.2), (-13, 14, 13, 2)):
        m.box(x, y, DECK, w, d, 1.1, "567a4a", bottom=False)
    for x, y in ((-24, 24), (-17, 15), (-6, 6)):
        m.tree(x, y, DECK, 4.2, "palm")
    if m.detail:
        for i in range(6):
            m.box(8+i*3.2, 19.6, DECK, .8, 1.9, .45, SHADE, bottom=False)


def core(m):
    """Lift core at the east end, with its tilted, overhanging roof."""
    x0, x1, y0, y1 = 33, 38.1, -9.6, 3
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, 35.4, WHITE, cap=False)
    a = [(x0-2.6, y0-.3), (x1+.1, y0-.3), (x1+.1, y1+.3), (x0-2.6, y1+.3)]
    low, high = (37.3, 35.4, 35.4, 37.3), (39.6, 37, 37, 39.6)
    p = [(*q, z) for q, z in zip(a, low)]
    q = [(*q, z) for q, z in zip(a, high)]
    m.quad(*q, WHITE)
    m.quad(*p[::-1], STEEL)
    for (b, c), (d, e) in zip(edges(p), edges(q)):
        m.quad(b, c, e, d, WHITE)
    # Small aerial with three crosspieces, set askew on the high side.
    m.beam((33, -6, 38.4), (33, -6, 41), .09, CAP, 4)
    m.beam((32.2, -7, 41), (34, -4.8, 41), .06, CAP, 4)
    for k in (0, .5, 1):
        x, y = 32.2+1.8*k, -7+2.2*k
        m.beam((x-.5, y+.4, 41), (x+.5, y-.4, 41), .05, CAP, 4)
    if m.detail:
        for z in range(18, 35, 4):
            m.wall((x0, y0), (x1, y0)).panel(2.55, z, 5.1, .07, STEEL, .03)
            m.wall((x1, y0), (x1, y1)).panel(6.3, z, 12.6, .07, STEEL, .03)


def tower(m):
    m.prism(TOWER, 0, TOP-2.2, TEAL, cap=False)
    # White frame: a solid west end and a deep roof edge over the south and east.
    m.box(-23.35, 41.65, 0, .9, 15.7, TOP-2.2, WHITE, top=False)
    eave = [(-23.8, 32.6), (24.6, 32.6), (24.6, 71.4), (12.4, 71.4),
            (12.4, 63.2), (4.3, 63.2), (4.3, 71.4), (-11, 71.4), (-11, 63.2), (-14.3, 63.2),
            (-14.3, 49.6), (-23.8, 49.6)]
    m.prism(eave, TOP-2.2, TOP, WHITE, cap=metal("b9bdbb"), bottom=True)
    m.box(4, 47, TOP, 15, 8, 2.4, STEEL, bottom=False)
    m.box(-15, 41.5, TOP, 6, 5, 1.7, STEEL, bottom=False)
    walls = m.walls(TOWER)
    step = (TOP-2.2-DECK-.4)/9
    # Projecting balcony stacks on the south and east faces.
    for f in range(9):
        z = DECK+.4+f*step
        for k, (s, w) in {0: (12.2, 18.4), 1: (11, 15)}.items():
            walls[k].box(s, z, w, 1.3, .95 if m.detail else 1.1, WHITE, .65)
        walls[0].panel(34.3, z, 23.2, .55, WHITE, .06)
        walls[1].panel(30.8, z, 13, .9, WHITE, .06)
        for k in (2, 4, 6, 8, 10):
            if m.detail:
                walls[k].panel(walls[k].length/2, z, walls[k].length, .8, WHITE, .06)
        # A scatter of occupied rooms, the same at both levels of detail.
        for k, count in ((0, 11), (1, 9), (6, 4), (10, 2)):
            wall = walls[k]
            for i in range(count):
                if (i*13+f*17+k*7+i*f*3) % 11 < 2:
                    s = wall.length*(i+.5)/count
                    wall.panel(s, z+1.15, wall.length/count*.62, step-1.5, ROOM, .1)
        if m.detail:
            for s in range(2, 23, 4):
                walls[0].panel(s+.9, z+.95, .12, step-.95, STEEL, .08)
            for i in range(8):
                walls[0].panel(24+i*2.9, z+.55, .11, step-.55, STEEL, .08)
            walls[0].panel(39, z+.55, 8.5, .75, clear_glass("9fc0c8"), .5)
            for i in range(11):
                walls[1].panel(2+i*3.4, z+.95, .12, step-.95, STEEL, .08)
    # Storeys on the hill side, behind the mall.
    if m.detail:
        for f in range(8):
            for k in (1, 2, 4, 6, 8, 10):
                walls[k].panel(walls[k].length/2, 3+f*3.2, walls[k].length, .9, WHITE, .05)
    m.wall((23, 34.2), (23, 71.3)).box(20.6, DECK, 2.2, .7, TOP-2.2-DECK, DARK, .1)


def cinema(m):
    for u0, u1, front, r, h in BAYS:
        back = -5 if u0 < -8 else -6.5
        m.prism(bay(u0, u1, front, r, back), 0, h, STONE)
        for z in (7.7, 11.4):
            m.prism(bay(u0, u1, front, r, back, .75 if r > 1 else .5), z, z+.26, LEDGE, bottom=True)
        wall = m.wall((u0, front), (u1, front))
        s = wall.length/2
        if r > 1:
            for z in (6.2, 9.9):
                wall.panel(s, z, min(2.4, wall.length-2*r+.3), 1.4, PANE, .06)
                if m.detail:
                    for i in range(3):
                        wall.panel(s, z+.32+i*.35, min(2.4, wall.length-2*r+.3), .07, LEDGE, .1)
        wall.panel(s, .1, 1.7 if u1-u0 < 5 else 2.2, 2.9, DARK, .07)
        if m.detail:
            wall.panel(s, 4.05, wall.length-2*r, .1, SHADE, .04)
    # Entrance block, open below the canopy.
    m.box(23.5, -14.5, 4.4, 15, 15, 12.1, FLOOD, top=STONE)
    for x in (18.1, 28.9):
        m.box(x, -14.5, 0, 4.2, 15, 4.4, STONE, top=False, bottom=False)
    m.box(23.5, -13, 0, 6.6, 12, 4.4, TEAL, top=False, bottom=False)
    front = m.wall((16, FRONT), (31, FRONT))
    front.panel(7.5, .2, 6, 3.9, warm("a5946c"), -3.55)
    # Stepped pilasters around the centre spire. The spire carries no letters.
    for d, z1, out in ((3.55, 16.9, .35), (2.35, 17.8, .75)):
        for s in (-d, d):
            front.box(7.5+s, 7, 1.12, 1.2, z1-7, FLOOD, out-.35)
            for z in (8.3, 12.1):
                front.panel(7.5+s, z, 1.02, 1.35, PANE, out+.3)
                if m.detail:
                    for i in range(3):
                        front.panel(7.5+s, z+.3+i*.36, 1.02, .08, LEDGE, out+.34)
    front.box(7.5, 7, 1.5, 2.4, 14, LEDGE, .3)
    front.panel(7.5, 11, .95, 9.5, washed("cfd9e2"), 1.56)
    for s in (-1.5, 1.5):
        front.box(7.5+s, 16.5, 1.3, 1.3, 2.5, washed("c9d8d2"), .1)
    # Canopy with a blank, lit fascia.
    front.box(7.5, 4.4, 11.8, 4, .4, LEDGE, 2)
    front.box(7.5, 4.8, 11.4, 3.8, 1.05, lit("d9dfcf"), 1.9)
    front.box(7.5, 5.85, 11.8, 4, .3, LEDGE, 2)
    for x in (18.1, 28.9):
        m.light(x, FRONT-1.4, 3.6, 7, "ffcf8f")
    if m.detail:
        front.panel(7.5, 4.36, 6, .03, lit("ffe3b0"), 3.9)
        for s in (1.7, 13.3):
            front.box(s, 1, 1.9, .14, 2.6, SHADE, .06)
            front.panel(s, 1.15, 1.6, 2.3, DARK, .16)
        for z in (4.4, 10.6):
            for s in (1.4, 13.6):
                front.panel(s, z, 2.7, .08, SHADE, .03)
        m.beam((15.7, -21.3, 0), (15.7, -21.3, 13.2), .12, LEDGE, 5)
        m.box(15.6, -21.3, 13, .8, .7, .8, LEDGE)


def build(m):
    drum(m)
    terrace(m)
    core(m)
    tower(m)
    cinema(m)
