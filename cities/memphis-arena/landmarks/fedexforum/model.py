"""FedExForum, Memphis. A shallow white dome inside a floating silver canopy
ring, a red panel drum, the glass plaza lobby and the attached garage.

Points are written in the metres of the local survey frame, then moved to the
fitted centre of the round roof. Heights are above ground at that centre.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
from art import (brick, circle, curtain, edges, glass, metal, pavers, warm,
                 washed, window)

CX, CY = 47.92, 24.27
PLACE = dict(name="FedExForum", at=[-90.05047418, 35.13821876], angle=0,
             group="arena", view=[-40, 2, 10, 17.35, 56, 118],
             anchor=[0, 0, 42], detail=90, replace=[])

# Survey medians in rings around the fitted centre: radius, height.
DOME = [(63, 27.4), (59, 29.3), (55, 31), (50, 32.7), (45, 34.3), (40, 35.7),
        (35, 36.9), (30, 37.9), (24, 39), (17, 40), (9, 40.6)]
CROWN = 40.9
MAST = 48.
RIM = 72.2
RED_R, TAN_R = 66.6, 65.7
RED_TOP = 19.6

MEMBRANE = "e8e7e1"
SILVER = "aab1b5"
STEEL = metal("40464b")
SOFFIT = "8a8f91"
TAN = "b9ae90"
REDS = ("85372e", "7b322a", "8f3f35", "743029")
BRICK = brick("7e4f40")
DARK_BRICK = brick("654539")
REDBRICK = brick("99503d")
CONCRETE = "b3aea3"
DECK = "a9a69d"
ROOF = "a7a8a5"
PANE = glass("2e4350")
VOID = "343a3d"
PALE = "c5c9c8"

# Roof lights on the garage, each located by a separate high survey return.
POLES = [(-79, -76), (-59, -76), (-37, -72), (-101, -71), (-73, -61), (-27, -57),
         (-47, -55), (-5.5, -53), (-89, -51), (-109, -49), (-65, -45), (-19, -41),
         (-39, -39), (-79, -35), (-99, -33), (-55, -29), (-91, -23), (-69, -19),
         (-27, -19), (-107, -11), (-85, -11), (-43, -9), (-101, -1), (-57, -1),
         (-73, 9), (-89, 19)]


def loc(points):
    return [(x-CX, y-CY) for x, y in points]


def polar(r, a, z):
    return r*cos(a), r*sin(a), z


def arc(m, r, a, b, z, top, paint, n):
    """An outward facing strip of the drum. Angles are in degrees."""
    for i in range(n):
        u, v = (radians(a+(b-a)*(i+k)/n) for k in (0, 1))
        m.quad(polar(r, u, z), polar(r, v, z), polar(r, v, top), polar(r, u, top), paint)


def roof(m):
    n = 72 if m.detail else 48
    rings = DOME if m.detail else DOME[::2]
    m.lathe(0, 0, rings, MEMBRANE, n)
    r, z = rings[-1]
    ring = circle(0, 0, r, n)
    for a, b in edges(ring):
        m.tri((*a, z), (*b, z), (0, 0, CROWN), MEMBRANE)
    # The ring clears the drum. Its silver top rises gently to the outer edge.
    m.lathe(0, 0, [(64.4, 28.1), (RIM-.8, 28.95), (RIM, 29.25), (RIM, 30.25),
                   (RIM-.5, 30.3), (64.4, 28.85), (64.4, 28.1)], SILVER, n)
    m.lathe(0, 0, [(TAN_R, 27.1), (63, 27.4)], SOFFIT, n)
    m.beam((0, 0, CROWN-.1), (0, 0, MAST), .13, STEEL, 4)
    for i in range(48):
        a = tau*(i+.5)/48
        if m.detail:
            m.beam(polar(TAN_R, a, 25.4), polar(RIM-1.1, a, 28.75), .2, STEEL, 4)
            m.beam(polar(TAN_R+.12, a, 20.3), polar(TAN_R+.12, a, 27.3), .19, STEEL, 4)
        if i % 4 == 0:
            m.light(*polar(68.4, a, 26.2), 6.5, "ffe1ae")
    if m.detail:
        for i in range(96):
            a = tau*i/96
            m.beam(polar(65, a, 28.95), polar(RIM-.3, a, 30.31), .07, STEEL, 3)
        for i in range(24):
            a = tau*i/24
            m.beam(polar(62.7, a, 27.6), polar(59.4, a, 29.2), .16, PALE, 3)


def drum(m):
    n = 72 if m.detail else 48
    m.column(0, 0, -4, RED_R-.15, 9.6, DARK_BRICK, n, cap=False)
    m.column(0, 0, RED_TOP+.6, TAN_R, 27.1-RED_TOP-.6, TAN, n, cap=False)
    m.lathe(0, 0, [(RED_R, RED_TOP), (RED_R+.25, RED_TOP), (RED_R+.25, RED_TOP+.6),
                   (TAN_R, RED_TOP+.6)], SILVER, n)
    if m.detail:
        # Subtle courses in four reds. Panels behind the lobby stay plain.
        for i in range(72):
            hidden = 158 < i*5 < 212
            for j in range(1 if hidden else 4):
                h = (RED_TOP-5.6)/(1 if hidden else 4)
                arc(m, RED_R, i*5, i*5+5, 5.6+j*h, 5.6+(j+1)*h,
                    REDS[(i*7+j*5+(i*j) % 3) % 4], 1)
        for z in (21.9, 23.6, 25.3):
            m.lathe(0, 0, [(TAN_R+.05, z), (TAN_R+.05, z+.14)], "a0967c", n)
    else:
        m.column(0, 0, 5.6, RED_R, RED_TOP-5.6, REDS[0], n, cap=False)
    # Low windows under the red panels.
    for i in range(18):
        a = -27+i*3.2
        if a > 28:
            break
        arc(m, RED_R+.05, a, a+2.5, 2.1, 4.7, window("d8b880") if i in (3, 8, 9, 14) else PANE, 1)
    # Glazed stair and entry bays beside the square brick corners.
    for a in (-35.5, 32):
        arc(m, RED_R+.2, a-4.6, a+4.6, .2, 14.4, PANE, 3)
        arc(m, RED_R+.26, a-3.4, a+3.4, .3, 3.2, warm("d9b57e"), 2)
        for z, t in ((3.4, .42), (6.4, .2), (8.7, .5), (11.4, .2), (14.2, .45)):
            arc(m, RED_R+.42, a-4.7, a+4.7, z, z+t, SILVER, 3)
        for k in (-4.6, -1.55, 1.55, 4.6):
            u = radians(a+k)
            m.beam(polar(RED_R+.35, u, 0), polar(RED_R+.35, u, 14.6), .23, STEEL, 4)
        m.light(*polar(RED_R+2, radians(a), 3.5), 9, "ffd39a")
    for a in range(-20, 28, 10):
        m.light(*polar(RED_R+1.4, radians(a), 5.2), 7, "ffb47c")


def bays(m, ring, picks, z, top, step, paint, pier, skip=0):
    """Brick piers, tall pale upper panels and recessed lower panels."""
    for i, w in enumerate(m.walls(ring)):
        if i not in picks or w.length < 4:
            continue
        n = max(1, round((w.length-1)/step))
        d = w.length/n
        for j in range(n):
            s = d*(j+.5)
            w.panel(s, top-5.3, d*.64, 3.9, paint, .06)
            w.panel(s, z+.8, d*.64, top-z-7.4, "5b4037", .06)
        if m.detail:
            for j in range(n+1):
                w.box(min(max(d*j, .5), w.length-.5), z-3, 1.05, .5, top-z+3, pier, .22)


def corners(m):
    ne = loc([(70, 80), (94, 60), (94, 93.5), (70, 94.5)])
    m.prism(ne, -4, 15.6, DARK_BRICK, ROOF)
    bays(m, ne, (1, 2), 0, 15.6, 5.8, PALE, BRICK)
    m.box(31-CX, 94-CY, -4, 15, 11.5, 22.9, DARK_BRICK, top=ROOF)
    # South-west service range follows the outside of the round roof.
    sw = loc([(-9, -26), (24, -55.5), (31, -48), (38, -34), (0, 0)])
    m.prism(sw, -4, 15.4, DARK_BRICK, ROOF)
    bays(m, sw, (0, 1), 0, 15.4, 5.8, PALE, BRICK)
    # An open mechanical yard sits inside the square south-east corner.
    se = loc([(64, -54), (95.5, -54), (95.5, -15), (64, -34)])
    m.prism(se, -4, 6, DARK_BRICK, VOID)
    m.box(75-CX, -53.6-CY, 6, 42, .8, 9.7, DARK_BRICK)
    m.box(64.4-CX, -44-CY, 6, .8, 19, 9.7, DARK_BRICK)
    m.box(95.1-CX, -44-CY, 6, .8, 19, 9.7, DARK_BRICK)
    m.prism(loc([(85.5, -44), (95.5, -44), (95.5, -15), (85.5, -28)]), 5.9, 15.6, DARK_BRICK, ROOF)
    bays(m, loc([(64, -54.1), (95.6, -54.1), (95.6, -37), (64, -34)]), (0, 1), 0, 15.7, 5.6, PALE, BRICK)
    for x in (69.6, 80):
        m.box(x-CX, -47.4-CY, 6, 7.2, 8, 4.8, "959b9b", top=VOID)
        for y in (-49.4, -45.4):
            if m.detail:
                m.column(x-CX, y-CY, 10.75, 1.5, .55, SILVER, 10, cap=STEEL)
    for x in (75, 85.2):
        m.box(x-CX, -44-CY, 14.7, .8, 19, .9, DARK_BRICK)
    # Tall ribbed shaft beside the south-east entrance.
    m.box(95.6-CX, -32.6-CY, -4, 7.6, 7, 29.7, TAN)
    # Low north service range and canopy facing the side street.
    low = loc([(-5, 78), (22, 78), (22, 93.6), (-5, 93.6)])
    m.prism(low, -4, 10.5, BRICK, ROOF)
    m.prism(loc([(-15, 93), (22, 93), (22, 98.6), (-15, 98.6)]), 3.9, 4.5, SILVER, bottom=True)
    m.light(4-CX, 96-CY, 3.6, 8, "ffd9a0")


def wing(m):
    ring = loc([(-66.5, 24.5), (-41.5, 6.5), (-12, 6.5), (0, 62), (-4, 67), (-4, 95.5),
                (-16, 95.5), (-16, 98), (-31.3, 98), (-31.3, 92.4), (-60.2, 39.5), (-67, 30)])
    m.prism(ring, -4, 15.5, BRICK, ROOF)
    # Glass faces the plaza. Eight wide bays, dark frames, pale crossbars.
    w = m.wall(ring[9], ring[10])
    n, d = 8, w.length/8
    w.panel(w.length/2, .1, w.length, 15.3, PANE, .1)
    for j in range(n):
        s = d*(j+.5)
        w.panel(s, 5.2, d-.7, 9.3, curtain("38505d"), .16)
        if j < 6:
            w.panel(s, .5, d-1.3, 3.1, warm("e0bd86"), .17)
            if m.detail:
                for k in range(6):
                    w.panel(s+(d-1.3)*(k/5-.5), .3, .2, 3.3, PALE, .26)
        elif j == 6:
            w.panel(s, .5, d-1.3, 3.1, window("9f8564"), .17)
        if m.detail:
            w.panel(s, 3.7, d-.7, .32, PALE, .24)
            for k in range(8):
                w.panel(s, 5.6+k*1.17, d-.7, .16, PALE, .24)
    for j in range(n+1):
        w.box(min(max(d*j, .3), w.length-.3), -1, .62, .7, 16.6, STEEL, .3)
    w.box(d*3, 4.1, d*6, 3.4, .4, STEEL, 1.9)
    # Projecting silver roof, high along the plaza edge.
    outer = loc([(-33.6, 95.2), (-63.8, 40.4)])
    inner = loc([(-55.6, 35.9), (-25.4, 90.7)])
    a, b = outer
    c, e = inner
    m.quad((*a, 17.35), (*b, 17.35), (*c, 16), (*e, 16), SILVER)
    m.quad((*e, 15.5), (*c, 15.5), (*b, 16.4), (*a, 16.4), washed("d5d1c3"))
    m.quad((*a, 16.4), (*b, 16.4), (*b, 17.35), (*a, 17.35), SILVER)
    m.quad((*b, 16.4), (*c, 15.5), (*c, 16), (*b, 17.35), SILVER)
    m.quad((*e, 15.5), (*a, 16.4), (*a, 17.35), (*e, 16), SILVER)
    for j in range(n):
        m.light(*w.xy(d*(j+.5), 1.7), 15.1, 5.5, "ffe5b8")
        if j % 2 == 0:
            m.light(*w.xy(d*(j+1), 4.5), 3.8, 9, "ffd59b")
    # The paved forecourt between the lobby and the two streets.
    with m.drape():
        m.cap(loc([(-59, 41), (-30.5, 93), (-33, 99.5), (-84, 99.5), (-104, 62), (-88, 52),
                   (-86, 43), (-75, 35)]), .06, pavers("c3bcae"))
    for x, y in ((-49, 88), (-60, 90), (-57, 73), (-69, 76), (-66, 58), (-79, 62)):
        m.beam((x-CX, y-CY, -3), (x-CX, y-CY, 4.6), .11, PALE, 4 if m.detail else 3)
        m.light(x-CX, y-CY, 4.7, 8, "ffd07d", True)
        if m.detail:
            m.column(x-CX, y-CY, 4.75, .75, .14, SILVER, 8)
    # Curved box office with a red fascia, over the south end of the lobby.
    office = loc([(-60.8, 51), (-66, 49.4), (-70, 45.2), (-72.6, 40), (-73.8, 34), (-73.5, 28.5),
                  (-66, 26), (-60, 40)])
    m.prism(office, -4, 3.4, "b9ab91", False)
    crown = loc([(-60.4, 52.2), (-66.6, 50.5), (-71, 46), (-73.7, 40.3), (-75, 34), (-74.7, 28.5),
                 (-66, 26), (-60, 40)])
    m.prism(crown, 3.3, 4.7, "993a32", bottom=True)
    m.prism(crown, 4.7, 5.5, PALE, ROOF)
    for i, q in enumerate(m.walls(office)[:5]):
        for k in (.3, .7):
            m_paint = window("ebc48d") if (i+int(k*10)) % 3 else PANE
            q.panel(q.length*k, .5, 1.15, 1.4, m_paint, .06)
    # Penthouse bridging the wing and the arena roof, with a lower shelf.
    m.prism(loc([(-33.5, 15), (-38, 7), (-20, -6), (-14, 2.5)]), 12, 21.4, REDS[0], ROOF)
    m.prism(loc([(-33.5, 15), (-14, 2.5), (-8.3, 9.6), (-28, 22)]), 12, 33.4, TAN, MEMBRANE)
    # Rooftop units located by isolated returns above the flat roof.
    for x, y, u, v, z in ((-26, 88, 8, 5.5, 18.6), (-23.5, 82, 10, 5, 18.4),
                          (-43, 55.5, 9, 4.5, 19.4), (-25, 47, 6, 4.5, 18.2),
                          (-35, 36, 10, 4, 19.2), (-33.7, 90, 2, 9, 17.7),
                          (-8, 88, 2.2, 13, 18), (-37, 78, 5, 3, 17.4)):
        m.box(x-CX, y-CY, 15.4, u, v, z-15.4, "8c9191", radians(-29.4) if u > 2.5 else 0,
              top="b9bcba", bottom=False)


def museum(m):
    """The five-storey brick range on the west street, part of the complex."""
    ring = loc([(-110.5, 59), (-139.5, 8), (-121, -2), (-103.5, 33), (-97, 41), (-89, 50)])
    m.prism(ring, -6, 16.1, REDBRICK, ROOF)
    m.edge(ring, 16.1, .28, PALE, 4)
    # North end: a raised frame above the parapet, left blank.
    m.prism(loc([(-108.8, 59.2), (-109.3, 56.4), (-93.6, 50.4), (-92.4, 52.6)]), 16, 21.9, STEEL)
    m.prism(loc([(-128.5, 8), (-127, 1), (-121, -2.2), (-118.8, 7)]), 16, 20, REDBRICK, ROOF)
    for i, w in enumerate(m.walls(ring)):
        if i not in (0, 1, 5):
            continue
        n = max(2, round(w.length/4.9))
        for floor in range(4):
            z = -2+floor*4.5
            for j in range(n):
                on = (j*5+floor*7+i*3) % 11 in (0, 4)
                w.panel(w.length*(j+.5)/n, z, 2.35, 2.9,
                        window("e2bd86") if on else PANE, .07)
                if m.detail:
                    w.panel(w.length*(j+.5)/n, z+1.4, 2.35, .13, PALE, .11)
            if m.detail and floor:
                w.panel(w.length/2, z-.85, w.length, .32, "c4b7a1", .08)


def garage(m):
    ring = loc([(-122, -1.5), (-104, -16.5), (-92, -21.5), (-103.5, -42), (-119.5, -42),
                (-125, -53), (-119, -58), (-123.5, -76), (-112, -82.5), (-98, -80),
                (-88, -79.5), (-75, -78), (-61, -77), (-47, -75), (-34, -72.5), (-24, -70),
                (-14, -67.5), (-9, -67), (-5, -62), (-3.5, -57), (-2, -52), (0, -45),
                (0, -42), (-2, -20), (0, 0), (-12, 6.5), (-41.5, 6.5), (-66.5, 24.5),
                (-97, 41), (-103.5, 33)])
    m.prism(ring, -4, 13.1, CONCRETE, DECK)
    for i, w in enumerate(m.walls(ring)):
        if i > 21:
            break
        s = w.length/2
        # Open decks, shaded behind continuous concrete spandrels.
        for z in ((-.6, 2.6, 5.8, 9.1) if i < 9 else (-.3, 2.8)):
            w.panel(s, z+.9, w.length, 1.65, VOID, .05)
        if m.detail:
            w.box(s, 13.05, w.length, .3, 1, CONCRETE, -.15)
            for j in range(round(w.length/8)+1):
                w.panel(min(max(j*8., .45), w.length-.45), -3, .9, 16, BRICK if j % 2 == 0 else CONCRETE, .1)
    # A strip roof along the lobby edge, sloping shelf and two stair towers.
    m.prism(loc([(-92, 37), (-70, 23.5), (-67, 28), (-88, 41)]), 13, 17.3, BRICK, ROOF)
    shelf = loc([(-104, -16.5), (-119.5, -42), (-103.5, -42), (-92, -21.5)])
    m.sides(shelf, -4, shelf, 10.5, CONCRETE)
    m.quad(*[(*p, z) for p, z in zip(shelf, (10.4, 12.4, 12.4, 10.4))], DECK)
    for a, b, z in ((0, 1, 10.4), (1, 2, 12.4), (3, 0, 10.4)):
        w = m.wall(shelf[a], shelf[b])
        for q in (-.6, 2.6, 5.8):
            w.panel(w.length/2, q+.9, w.length-1, 1.65, VOID, .05)
    m.prism(loc([(-127, -54), (-119, -57), (-120, -65), (-128, -62)]), -4, 6.4, DARK_BRICK, ROOF)
    m.prism(loc([(-125.8, -75.5), (-117, -75.5), (-114.5, -66), (-123, -66)]), -4, 16.9, REDBRICK, ROOF)
    m.prism(loc([(-13, -66.5), (-6, -65), (-3.8, -58), (-10, -58)]), -4, 16.8, REDBRICK, ROOF)
    # The curved exit ramp unwinds down the south face to street level.
    # Triples hold the outer x, y, inner x, y and surveyed deck height.
    path = [(-108, -83.5, -106, -80, 13), (-99, -86, -98, -79.8, 12.6), (-88, -88.5, -88, -79.3, 11.6),
            (-75, -89.8, -75, -77.8, 10.6), (-61, -89.3, -61, -76.8, 9.5), (-47, -87.4, -47, -74.8, 8.1),
            (-34, -84.5, -34, -72.3, 7.2), (-22, -81.3, -24, -69.8, 6.3), (-8, -77.8, -14, -67.3, 5.8),
            (1, -74.6, -9, -66.8, 5.4), (6, -69, -5, -61.8, 4.9), (9, -61, -3.3, -57, 4.1),
            (9, -53, -1.8, -52, 3.5), (6, -44.5, .2, -45, 3.3)]
    for p, q in zip(path, path[1:]):
        a, b = loc([p[:2], q[:2]])
        c, d = loc([p[2:4], q[2:4]])
        m.quad((*a, p[4]), (*b, q[4]), (*d, q[4]), (*c, p[4]), DECK)
        ha, hb = (min(2, .9+max(0, v-9)*.4) for v in (p[4], q[4]))
        m.quad((*a, -4), (*b, -4), (*b, q[4]+hb), (*a, p[4]+ha), CONCRETE)
        m.quad((*b, q[4]), (*a, p[4]), (*a, p[4]+ha), (*b, q[4]+hb), CONCRETE)
        # Shadowed opening follows the falling deck.
        w = m.wall(a, b)
        if p[4] > 5:
            m.quad(w.pt(.5, p[4]-3.2, .06), w.pt(w.length-.5, q[4]-3.2, .06),
                   w.pt(w.length-.5, q[4]-1.2, .06), w.pt(.5, p[4]-1.2, .06), VOID)
    a, b = loc([(6, -44.5), (.2, -45)])
    m.quad((*a, -4), (*b, -4), (*b, 3.3), (*a, 3.3), CONCRETE)
    # Rooftop lights stay in both levels.
    for i, (x, y) in enumerate(POLES):
        x, y = x-CX, y-CY
        m.beam((x, y, 13), (x, y, 20.4), .12, STEEL, 4 if m.detail else 3)
        m.box(x, y, 20.4, 1.7, .5, .25, SILVER)
        m.light(x, y, 20.2, 8, "ffdca6")
    if m.detail:
        # Parking bay lines run with the light grid.
        u = (cos(radians(-29.4)), sin(radians(-29.4)))
        v = (-u[1], u[0])
        for row in range(3):
            for j in range(0, 20, 2):
                x, y = -82+u[0]*j*2.9+v[0]*(row*17-34), -20+u[1]*j*2.9+v[1]*(row*17-34)
                if hypot(x-CX, y-CY) > 78 and y > -70:
                    m.box(x-CX, y-CY, 13.13, .16, 9.6, .03, "cdcabf", radians(-29.4), bottom=False)


def build(m):
    drum(m)
    corners(m)
    wing(m)
    museum(m)
    garage(m)
    roof(m)
