"""The Oval's members' pavilion. The pitch is on the positive Y side, the forecourt on negative Y."""

from math import cos, pi, sin

from art import ashlar, brick, glass, metal, seats, shingle, warm

PLACE = dict(
    name="The Oval Pavilion",
    at=[-0.114098, 51.48318],
    angle=39,
    group="attraction",
    view=[0, 2, 10, 18.95, 60, 121],
    detail=130,
    replace=[[(-25.9, -14.6), (25.9, -14.6), (25.9, 14.5), (-25.9, 14.5)]],
    lot=dict(ground=[-26.8, -15.5, 26.8, 15.4], surface="plaza"),
)

BRICK = brick("a9583f")
STONE = ashlar("dfd0b2")
CREAM = "d9c49a"
WHITE = "efece3"
TILE = shingle("7c4b3b")
LEAD = metal("5c6066")
FLAT = "77787a"
DECK = "a9a8a3"
LANDING = "a89c8b"
SEAT = seats("9da3a8")
CHAIR = "dfe3e5"
STEP = "8d9092"
DARK = glass("2f3d49")
BOARD = "293440"
SHADE = "4b3f39"
RAIL = metal("e6e4dc")


def lamp(on, dark=DARK):
    return warm("ffd296") if on else dark


def pane(m, x, y, z, w, h, side, tint):
    """One flat pane facing the pitch (side 1) or the forecourt (side -1)."""
    a, b = (x+w/2, x-w/2) if side > 0 else (x-w/2, x+w/2)
    m.quad((a, y, z), (b, y, z), (b, y, z+h), (a, y, z+h), tint)


def sash(m, x, y, z, w, h, on=False):
    """A stone-framed window on the forecourt side of a wall at y."""
    if m.detail:
        pane(m, x, y-.05, z-.18, w+.44, h+.36, -1, STONE)
    pane(m, x, y-.1, z, w, h, -1, lamp(on))
    if m.detail:
        pane(m, x, y-.14, z+h*.5, w, .07, -1, WHITE)
        if w > 1.4:
            pane(m, x, y-.14, z, .09, h, -1, WHITE)


def rail(m, x0, x1, y, z, h=1.0):
    if m.detail:
        m.box((x0+x1)/2, y, z+h-.07, x1-x0, .07, .07, RAIL)
        n = max(2, round((x1-x0)/.9))
        for i in range(n+1):
            m.box(x0+(x1-x0)*i/n, y, z, .06, .06, h-.07, RAIL, top=False, bottom=False)
    else:
        m.box((x0+x1)/2, y, z+h*.55, x1-x0, .06, h*.3, RAIL, bottom=False)


def hip(m, x0, x1, y0, y1, z, top, inset, tint=TILE):
    """Hipped roof. The ridge follows the longer side, set in from each end."""
    a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    if x1-x0 > y1-y0:
        y = (y0+y1)/2
        p, q = (x0+inset, y, top), (x1-inset, y, top)
        m.quad(a, b, q, p, tint)
        m.quad(c, d, p, q, tint)
        m.tri(b, c, q, tint)
        m.tri(d, a, p, tint)
    else:
        x = (x0+x1)/2
        p, q = (x, y0+inset, top), (x, y1-inset, top)
        m.quad(b, c, q, p, tint)
        m.quad(d, a, p, q, tint)
        m.tri(a, b, p, tint)
        m.tri(c, d, q, tint)
    m.beam(p, q, .12, tint, 4)


def terrace(m, x0, x1, back, zb, front, zf, base, aisles):
    """Raked seating falling towards the pitch, closed at the sides and front."""
    if m.detail:
        # concrete treads, with a line of white seats per row between the aisles
        n = round((front-back)/.8)
        d, h = (front-back)/n, (zb-zf)/n
        stops = [x0, *aisles, x1]
        for i in range(n):
            y, z = front-i*d, zf+i*h
            m.quad((x1, y, z), (x0, y, z), (x0, y-d, z), (x1, y-d, z), STEP)
            m.quad((x1, y-d, z), (x0, y-d, z), (x0, y-d, z+h), (x1, y-d, z+h), STEP)
            for a, b in zip(stops, stops[1:]):
                a, b = a+(.1 if a == x0 else .55), b-(.1 if b == x1 else .55)
                m.quad((b, y-.2, z+.4), (a, y-.2, z+.4), (a, y-.62, z+.4), (b, y-.62, z+.4), CHAIR)
                m.quad((b, y-.2, z+.08), (a, y-.2, z+.08), (a, y-.2, z+.4), (b, y-.2, z+.4), CHAIR)
    else:
        m.quad((x1, front, zf), (x0, front, zf), (x0, back, zb), (x1, back, zb), SEAT)
    m.quad((x1, front, base), (x0, front, base), (x0, front, zf), (x1, front, zf), WHITE)
    for x in (x0, x1):
        p = [(x, back, base), (x, front, base), (x, front, zf), (x, back, zb)]
        m.quad(*(p if x == x1 else p[::-1]), DECK)
    for x in () if m.detail else aisles:
        m.quad((x+.55, front, zf+.06), (x-.55, front, zf+.06),
               (x-.55, back, zb+.06), (x+.55, back, zb+.06), "75777a")


def finial(m, x, y, z):
    """Small stone corner chimney."""
    m.box(x, y, z, .85, .85, 1.5, STONE)
    m.box(x, y, z+1.5, 1.1, 1.1, .2, STONE)
    m.column(x, y, z+1.7, .4, .8, STONE, 6, upper=.08)


def cupola(m, x, y):
    """Square brick shaft, open white lantern, ribbed dome and spike."""
    n = 8
    m.box(x, y, 17, 1.9, 1.9, 5.0, BRICK, top=False, bottom=False)
    if m.detail:
        for z in (19.3, 20.6):
            m.box(x, y, z, 2.0, 2.0, .18, STONE)
    m.box(x, y, 22, 2.25, 2.25, .3, STONE)
    m.column(x, y, 22.3, .62, 1.5, glass("50565a"), n, cap=False)
    posts = n if m.detail else 4
    for i in range(posts):
        a = 2*pi*(i+.5)/posts
        m.box(x+.82*cos(a), y+.82*sin(a), 22.3, .26, .26, 1.5, WHITE, a, top=False, bottom=False)
    m.column(x, y, 23.8, 1.12, .25, WHITE, n)
    m.dome(x, y, 24.05, 1.0, 1.0, metal("c9ccc6"), n, 4 if m.detail else 2)
    m.beam((x, y, 24.9), (x, y, 27), .07, WHITE, 4, .03)


def tower(m, s):
    """Tiled end tower with a white timber bay looking over the ground."""
    x = s*15.3
    m.box(x, -1.9, 0, 7.4, 12.8, 17.9, BRICK, top=False, bottom=False)
    m.box(x, -1.9, 17.75, 8.0, 13.4, .3, STONE)
    hip(m, x-4.0, x+4.0, -8.6, 4.8, 18.05, 22.2, 4.2)
    for px, py in ((x+s*3.4, 4.2), (x-s*3.4, 4.2), (x+s*3.4, -7.9)):
        finial(m, px, py, 17.9)
    cupola(m, s*12.4, 1.1)
    if m.detail:
        for z in (8.0, 11.3, 14.7):
            m.box(x, -1.9, z, 7.52, 12.92, .2, STONE)
    # timber bay, two window rows and two blank boards
    m.box(x, 5.0, 7.3, 6.7, 1.6, .5, CREAM)
    m.box(x, 4.95, 7.8, 5.5, 1.3, 7.4, WHITE)
    for z in (9.9, 13.2):
        pane(m, x, 5.66, z, 4.7, 1.45, 1, BOARD)
    for row, z in enumerate((8.2, 11.6)):
        for i, dx in enumerate((-1.25, 1.25)):
            on = (row, i, s) in ((0, 1, 1), (1, 0, -1))
            pane(m, x+dx, 5.66, z, 2.1, 1.3, 1, lamp(on))
            if m.detail:
                pane(m, x+dx, 5.7, z, .08, 1.3, 1, WHITE)
                pane(m, x+dx, 5.7, z+.8, 2.1, .07, 1, WHITE)
    rail(m, x-3.3, x+3.3, 5.75, 7.8, .9)
    rail(m, x-2.7, x+2.7, 5.55, 15.2, .8)
    # small arched lights below the eaves
    pane(m, x, 4.57, 15.4, 5.9, 2.1, 1, STONE)
    for i, dx in enumerate((-2.2, -.95, .95, 2.2)):
        pane(m, x+dx, 4.63, 15.75, .9, 1.35, 1, lamp(i == 1 and s > 0))
    # doors from the deck under the bay
    for i, dx in enumerate((-2.2, 0, 2.2)):
        pane(m, x+dx, 4.58, 4.9, 1.5, 2.1, 1, lamp(i == (0 if s > 0 else 2)))


def wing(m, s):
    """Lower flat-roofed bay beside each tower. The north-east one is recent."""
    x = s*22.35
    m.box(x, -1.9, 0, 6.7, 11.4, 14.9, BRICK, top=FLAT, bottom=False)
    if s > 0:  # open balconies at two levels
        for i, z in enumerate((7.3, 10.9)):
            m.box(x, 5.0, z, 6.7, 2.4, .4, CREAM)
            rail(m, x-3.3, x+3.3, 6.1, z+.4)
            pane(m, x-.5, 3.87, z+.45, 3.6, 2.5, 1, lamp(i == 0, glass("41525e")))
            if m.detail:
                for dx in (-1.7, -.5, .7):
                    pane(m, x+dx, 3.92, z+.45, .1, 2.5, 1, WHITE)
        m.box(x, 3.6, 14.6, 6.8, .6, .5, STONE)
        rail(m, x-3.2, x+3.2, 3.6, 15.1)
        m.box(x+.4, 2.5, 14.9, 4.6, .8, .7, "6d7f4e", bottom=False)
    else:  # recessed joint, then a second white bay
        m.box(x-.6, 4.6, 7.3, 5.5, 2.2, .5, CREAM)
        m.box(x-.7, 4.6, 7.8, 4.5, 1.8, 7.1, WHITE)
        for z in (9.9, 13.0):
            pane(m, x-.7, 5.56, z, 3.4, 1.3, 1, BOARD)
        for z in (8.2, 11.5):
            for dx in (-1.65, .25):
                pane(m, x+dx, 5.56, z, 1.6, 1.3, 1, lamp(z > 9 and dx > 0))
        rail(m, x-3.3, x+2.1, 5.65, 7.8, .9)
        rail(m, x-3.2, x+3.2, 3.6, 14.9)
        # plant crowded on this roof
        for dx, y, w, d, h in ((-1.6, -4.5, 1.8, 2.2, 1.3), (1.0, -4.2, 1.5, 1.8, 1.1),
                               (-1.2, -1.0, 2.2, 1.5, .9), (1.4, .4, 1.2, 1.4, 1.2)):
            m.box(x+dx, y, 14.9, w, d, h, metal("aeb2b1"), bottom=False)
    for i, dx in enumerate((-2.3, 0, 2.3)):
        pane(m, x+dx, 3.88, 4.9, 1.5, 2.1, 1, lamp(i == 1 and s < 0))
    for i, z in enumerate((5.2, 8.7, 12.9)):
        sash(m, x+s*1.6, -7.62, z, 1.1, 1.4, i == 1 and s < 0)


def clock(m):
    """Round clock in a stone surround at the foot of the roof."""
    m.box(0, 1.2, 18.0, 2.9, .7, .6, STONE)
    m.box(0, 1.2, 18.6, 2.1, .6, 1.2, STONE)
    n, r, z = 16 if m.detail else 8, 1.15, 19.45
    rim = [(r*cos(2*pi*i/n), 1.55, z+r*sin(2*pi*i/n)) for i in range(n)]
    for i in range(n):
        p, q = rim[i], rim[(i+1) % n]
        m.tri((0, 1.55, z), q, p, STONE)
        m.quad(p, q, (q[0], .3, q[2]), (p[0], .3, p[2]), STONE)
    if m.detail:
        m.wall((1.3, 1.5), (-1.3, 1.5)).clock(1.3, z, .82, .11)
    else:
        for i in range(8):
            a, b = pi*i/4, pi*(i+1)/4
            m.tri((0, 1.63, z), (.8*cos(b), 1.63, z+.8*sin(b)),
                  (.8*cos(a), 1.63, z+.8*sin(a)), "f2ead4")


def centre(m):
    m.box(0, -3.6, 0, 23.2, 8.2, 18.0, BRICK, top=False, bottom=False)
    m.box(0, 2.6, 0, 23.2, 4.2, 10.3, CREAM, top=False, bottom=False)
    # five arched long-room windows
    for i in range(5):
        x = (i-2)*3.7
        w = m.wall((x+1.5, 4.7), (x-1.5, 4.7))
        n = 8 if m.detail else 4
        w.arch(1.5, 7.3, 3.0, 2.8, STONE, .04, n)
        w.arch(1.5, 7.3, 2.5, 2.5, lamp(i in (1, 4), glass("3d4b55")), .1, n)
        if m.detail:
            w.panel(1.5, 7.3, .1, 2.4, WHITE, .14)
            w.panel(1.5, 8.7, 2.5, .1, WHITE, .14)
    for x in (-10.1, 10.1):
        pane(m, x, 4.77, 7.4, 1.4, 2.1, 1, lamp(x < 0))
    # balcony along the long room, with a blank fascia
    m.box(0, 5.4, 6.7, 21.5, 1.5, .35, CREAM)
    pane(m, 0, 6.21, 6.55, 16.5, .85, 1, "67463a")
    rail(m, -10.7, 10.7, 6.12, 7.05, .95)
    for i in range(6):
        pane(m, -9+i*3.6, 4.77, 4.9, 1.7, 1.6, 1, lamp(i == 3))
    # projecting upper terrace, its dark fascia and seats
    m.box(0, 5.4, 10.1, 23.0, 1.8, .55, CREAM)
    m.box(0, 6.25, 10.45, 19.5, .35, .95, BOARD)
    rail(m, -11.3, 11.3, 6.1, 10.65, 1.0)
    terrace(m, -11.5, 11.5, -.2, 15.0, 5.6, 10.75, 10.3, (-6.2, 6.2))
    # glazed back row below the eaves
    pane(m, 0, .56, 15.0, 22.8, 2.6, 1, SHADE)
    for i in range(8):
        pane(m, -9.8+i*2.8, .63, 15.3, 2.35, 1.9, 1,
             lamp(i in (2, 6), glass("4b5a62") if i % 3 else WHITE))
    # long tiled roof between the cupolas
    m.box(0, -2.5, 17.7, 23.6, 8.4, .32, STONE)
    hip(m, -11.6, 11.6, -6.8, 1.9, 18.0, 22.0, 2.4)
    clock(m)
    # rear flat roof carrying three flagstaffs
    m.box(0, -7.4, 0, 9.8, 1.8, 17.6, BRICK, top=FLAT, bottom=False)
    rail(m, -4.8, 4.8, -8.2, 17.6, .8)
    for x, z in ((-3.4, 27.6), (0, 29.0), (3.4, 27.6)):
        m.beam((x, -7.5, 17.6), (x, -7.5, z), .08, "f3f2ec", 5 if m.detail else 3, .05)
    for x, z, tint in ((0, 27.2, "7b2f3c"), (3.4, 26.1, "5c2a35")):
        a, b = (x+.08, -7.5), (x+2.1, -7.2)
        for u, v in ((a, b), (b, a)):
            m.quad((*u, z), (*v, z), (*v, z+1.25), (*u, z+1.25), tint)


def stands(m):
    """Members' deck on posts above the ground tier."""
    m.box(0, 4.5, 4.0, 51.4, 1.4, .9, DECK)
    terrace(m, -25.7, 25.7, 5.2, 5.5, 11.0, 4.4, 4.0, (-18.5, -10.4, -2, 6.5, 14.8, 21))
    m.quad((-25.7, 11, 4.0), (25.7, 11, 4.0), (25.7, 4, 4.0), (-25.7, 4, 4.0), SHADE)
    m.box(0, 11.05, 3.9, 51.4, .3, .6, CREAM)
    rail(m, -25.6, 25.6, 11.05, 4.5, .9)
    terrace(m, -25.7, 25.7, 5.2, 3.3, 14.1, .9, 0, (-22, -14, -5.5, 3.5, 11, 19.5))
    m.box(0, 14.3, 0, 51.4, .16, 1.15, WHITE)
    m.quad((25.7, 5.21, 0), (-25.7, 5.21, 0), (-25.7, 5.21, 4.0), (25.7, 5.21, 4.0), SHADE)
    for x in (-21, -14, -7, 0, 7, 14, 21):
        m.box(x, 10.4, 1.0, .3, .3, 3.0, WHITE, top=False, bottom=False)
    # blank matte sight board, west of centre
    m.box(-9.3, 11.45, 3.3, 11.2, .3, 2.7, WHITE)
    pane(m, -9.3, 11.65, 3.45, 10.9, 2.4, 1, "252a2e")


def shaped(m, x, y, w, d, z):
    """Edwardian parapet raised at both ends, with a stone coping."""
    m.box(x, y, z, w+.16, d+.16, .2, STONE, top=FLAT)
    for t in (-1, 1):
        m.box(x+t*(w/2-.45), y, z+.2, .9, d, .65, BRICK, bottom=False)
        m.box(x+t*(w/2-.45), y, z+.85, 1.06, d+.16, .16, STONE)
        if m.detail:
            m.box(x+t*(w/2-1.15), y, z+.2, .5, d-.05, .3, STONE, bottom=False)


def stair_tower(m, s):
    """Brick block rising above the forecourt, taller on its inner side."""
    x = s*9.1
    m.box(x, -7.9, 0, 8.6, 3.0, 18.5, BRICK, top=FLAT, bottom=False)
    shaped(m, x, -7.9, 8.6, 3.0, 18.5)
    # the taller inner half breaks forward
    m.box(s*6.4, -8.1, 13.2, 3.3, 3.3, 6.3, BRICK, top=False)
    m.box(s*6.4, -8.1, 19.5, 3.5, 3.5, .2, STONE, top=FLAT)
    sash(m, s*10.6, -9.4, 16.0, 2.2, .95, s > 0)
    sash(m, s*11.7, -9.4, 10.7, 1.4, .8)
    sash(m, s*11.7, -9.4, 6.6, 1.5, 1.1, s < 0)
    if m.detail:
        for z in (9.9, 12.3, 15.4):
            m.box(x, -7.9, z, 8.72, 3.12, .16, STONE)
        for dx in (-1.2, 1.2):
            m.box(s*6.4+dx, -9.8, 15.2, .22, .14, 3.7, STONE)
    sash(m, s*17.2, -8.3, 14.0, 1.1, 1.1, s < 0)


def side_block(m, s):
    x = s*17.8
    m.box(x, -9.6, 0, 8.4, 3.6, 11.9, BRICK, top=FLAT, bottom=False)
    shaped(m, x, -9.6, 8.4, 3.6, 11.9)
    if m.detail:
        for z in (6.0, 9.0):
            m.box(x, -9.6, z, 8.52, 3.72, .16, STONE)
    for i, z in enumerate((3.9, 6.6, 9.5)):
        sash(m, x+s*2.4, -11.4, z, 1.05, 1.5, (i+s) % 3 == 1)
        sash(m, x-s*1.6, -11.4, z, 1.05, 1.5, i == 1 and s > 0)


def portico(m):
    n = 8 if m.detail else 4
    for i, x in enumerate((-4.4, -2.2, 0, 2.2, 4.4)):
        sash(m, x, -8.3, 8.1, 1.0, 1.7, i in (1, 4))
        sash(m, x, -8.3, 5.0, 1.4, 1.5, i == 2)
    # raised landing behind a brick front
    m.box(0, -10.4, 0, 31, 4.2, 4.5, BRICK, top=LANDING, bottom=False)
    m.box(0, -12.4, 4.5, 31.1, .3, .55, BRICK)
    m.box(0, -12.4, 5.05, 31.2, .45, .14, STONE)
    for s in (-1, 1):
        # end lodge with an arched opening
        m.box(s*13.4, -13.45, 0, 4.2, 1.9, 4.6, BRICK, top=False, bottom=False)
        m.box(s*13.4, -13.42, 4.6, 4.35, 1.96, .18, STONE)
        m.wall((s*13.4-1.2, -14.4), (s*13.4+1.2, -14.4)).arch(1.2, .3, 1.9, 3.3, glass("37545a"), .05, n)
        # flight rising outwards behind a sloping stone coping
        x0, x1, front = 4.4, 11.3, -14.35
        steps = 12 if m.detail else 5
        for i in range(steps):
            a, b = x0+(x1-x0)*i/steps, x0+(x1-x0)*(i+1)/steps
            m.box(s*(a+b)/2, -13.28, 0, b-a, 1.5, 4.5*(i+1)/steps, STONE, bottom=False)
        low, high = 1.0, 5.0
        ring = [(s*x0, front, 0), (s*x1, front, 0), (s*x1, front, high), (s*x0, front, low)]
        m.quad(*(ring if s > 0 else ring[::-1]), BRICK)
        back = [(x, front+.3, z) for x, _, z in ring]
        m.quad(*(back[::-1] if s > 0 else back), BRICK)
        m.beam((s*x0, front+.15, low), (s*x1, front+.15, high), .24, STONE, 4)
        m.box(s*x0, front+.25, 0, .6, .6, 1.35, STONE)
        # brick pier with a blind arch, framing the columns
        x = s*8.4
        m.box(x, -10.55, 4.5, 3.6, 3.9, 8.2, BRICK, top=False, bottom=False)
        m.box(x, -10.55, 11.1, 3.9, 4.2, .35, STONE)
        shaped(m, x, -10.55, 3.6, 3.9, 12.7)
        m.wall((x-.9, -12.5), (x+.9, -12.5)).arch(.9, 5.6, 1.5, 3.6, brick("8c4632"), .06, n)
        # urn
        m.box(s*2.2, -12, 12.7, .75, .75, .9, STONE, bottom=False)
        m.lathe(s*2.2, -12, [(.2, 13.6), (.42, 14.1), (.42, 14.8), (.1, 15.4)],
                STONE, 8 if m.detail else 5)
    # doorway
    m.box(0, -12.65, 0, 4.4, .5, 3.6, STONE)
    w = m.wall((-1.6, -12.9), (1.6, -12.9))
    w.panel(1.6, 0, 1.7, 2.6, lamp(True), .06)
    w.arch(1.6, 2.6, 4.2, 2.3, STONE, .03, n)
    # four stone columns below a deep entablature
    for x in (-6.1, -2.2, 2.2, 6.1):
        k = 12 if m.detail else 6
        m.box(x, -12, 4.5, 1.0, .9, .25, STONE)
        m.column(x, -12, 4.75, .42, 5.5, STONE, k, upper=.36, cap=False)
        m.column(x, -12, 10.25, .36, .65, STONE, k, upper=.6)
        m.box(x, -12, 10.9, 1.2, 1.1, .15, STONE)
    m.box(0, -10.4, 11.05, 13.3, 4.0, .85, STONE)
    m.box(0, -10.4, 11.9, 13.3, 4.4, .25, STONE)
    m.box(0, -10.4, 12.15, 13.3, 3.8, .85, STONE, top=FLAT)
    # long shallow bay and four sashes over the portico
    m.box(0, -8.9, 13.4, 9.4, 1.3, 1.5, STONE)
    for i in range(7):
        pane(m, (i-3)*1.3, -9.61, 13.65, 1.05, 1.05, -1, lamp(i in (1, 2, 5)))
    m.quad((-4.7, -9.75, 14.85), (4.7, -9.75, 14.85), (4.7, -8.25, 15.4), (-4.7, -8.25, 15.4), LEAD)
    for i, x in enumerate((-3.3, -1.3, 1.3, 3.3)):
        sash(m, x, -8.3, 15.75, 1.0, 1.25, i == 3)


def build(m):
    centre(m)
    stands(m)
    for s in (-1, 1):
        tower(m, s)
        wing(m, s)
        stair_tower(m, s)
        side_block(m, s)
    portico(m)
    if m.detail:
        m.light(0, -14.8, 2.6, 5, "ffbf84")
