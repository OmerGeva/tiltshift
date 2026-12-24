"""University Co-op Garage · 2214 San Antonio Street, Austin, Texas."""
from math import asin, cos, sin

from art import brick, glass, metal, warm, window

PLACE = dict(name="University Co-op Garage", at=[-97.7430929, 30.2861756], angle=-4.8,
             group="building", view=[5, 0, 8, 19.05, 57, -52], detail=60,
             replace=[[0, 0, 30, 54]], anchor=[11.5, 24, 25.3])

# The building's own axes. +X faces San Antonio Street and +Y faces 23rd.
W, E, S, N = -18.4, 18.5, -32.0, 32.0
SPLIT = .75                      # long wall between the two roof decks
BASE, RISE = 5.45, 3.0           # first raised deck, storey height
EAST, WEST = 17.45, 18.95        # the two roof decks
LIP = 1.13                       # parapet above either deck
TOE, HEAD = 11.0, -14.5          # ends of the west roof ramp
RIBS = (-29.35, -24.6, -12.25, -7.6, -3, 1.6, 6.2, 10.8, 15.4, 20)

cream = "d6cab3"
pale = "e2d8c5"
tan = brick("b8835d")
dark = "35383a"
floor = "b3a591"
steel = "b4b6b0"
bronze = metal("54534e")


def slope(y):
    """Height of the west deck, which climbs toward the south."""
    return EAST+(WEST-EAST)*min(1, max(0, (TOE-y)/(TOE-HEAD)))


def coping(m, a, b, lows, decks, t=.26):
    """Parapet from a to b. The right side is the outer face."""
    w = m.wall(a, b)
    L = w.length
    p, q = decks
    m.quad(w.pt(0, lows[0]), w.pt(L, lows[1]), w.pt(L, q+LIP), w.pt(0, p+LIP), cream)
    m.quad(w.pt(L, q, -t), w.pt(0, p, -t), w.pt(0, p+LIP, -t), w.pt(L, q+LIP, -t), cream)
    m.quad(w.pt(0, p+LIP), w.pt(L, q+LIP), w.pt(L, q+LIP, -t), w.pt(0, p+LIP, -t), pale)


def lamp(i, j, k):
    """A few ceiling fixtures. The choice is shared by both detail levels."""
    return (i*7+j*5+k*3+i*j) % 9 < 2


def levels(m, wall, a, b, bays, face, first=0):
    """Open parking storeys between solid spandrels, over the dark interior."""
    step = (b-a)/bays
    for j in range(first, 4):
        z = BASE+j*RISE
        wall.box((a+b)/2, z-.35, b-a, .3, 1.3, cream, .15)
        for i in range(bays):
            if lamp(i, j, face):
                wall.panel(a+(i+.5)*step, z+2.2, 1.1, .16, warm("e8c795"), .05)
    wall.box((a+b)/2, EAST-.35, b-a, .3, .35+LIP, cream, .15)


def screen(m, y):
    """A curved metal plate in front of the open decks."""
    n = 10 if m.detail else 4
    radius, half, centre, width = 6.4, 3.95, 12.55, .95
    reach = asin(half/radius)
    path = []
    for i in range(n+1):
        t = reach*(2*i/n-1)
        path.append((E+1.62-radius*(1-cos(t)), centre+radius*sin(t)))
    for (x, z), (u, v) in zip(path, path[1:]):
        m.quad((x, y-width, z), (x, y+width, z), (u, y+width, v), (u, y-width, v), steel)
        m.quad((x-.14, y+width, z), (x-.14, y-width, z),
               (u-.14, y-width, v), (u-.14, y+width, v), steel)
        for s in (-1, 1):
            q = [(x-.14, y+s*width, z), (x, y+s*width, z),
                 (u, y+s*width, v), (u-.14, y+s*width, v)]
            m.quad(*(q if s < 0 else q[::-1]), steel)
    # The mast carries the plate and rises onto the parapet.
    m.box(E+.42, y, 8.1, .16, .16, 10, bronze, bottom=False)
    if m.detail:
        for z in (10.2, 14.9):
            m.box(E+.85, y, z, .9, .12, .12, bronze)


def shell(m):
    """Dark interior volumes, roof decks, sunken ramp and parapets."""
    m.prism([(W, S), (E, S), (E, N), (W, N)], -2, BASE, dark, "bdb2a0")
    body = [(W, S), (E, S), (E, 22.8), (14.4, 22.8), (14.4, 28.8), (SPLIT, 28.8),
            (SPLIT, N), (W, N)]
    m.sides(body, BASE, body, EAST, dark)
    # An open well carries the ramp under the west deck.
    a, b, c, d = -4.9, 4.5, -22.4, -14.2
    m.cap([(SPLIT, S), (E, S), (E, 22.8), (14.4, 22.8), (14.4, 28.8), (SPLIT, 28.8),
           (SPLIT, d), (b, d), (b, c), (SPLIT, c)], EAST, floor)
    m.cap([(W, TOE), (SPLIT, TOE), (SPLIT, N), (W, N)], EAST, floor)
    def west(x0, x1, y0, y1):
        m.quad((x0, y0, slope(y0)), (x1, y0, slope(y0)),
               (x1, y1, slope(y1)), (x0, y1, slope(y1)), floor)
    west(W, SPLIT, HEAD, TOE)
    west(W, SPLIT, S, c)
    west(W, a, c, HEAD)
    m.quad((a, c, 16), (b, c, EAST), (b, d, EAST), (a, d, 16), "9f9484")
    m.quad((a, d, 16), (a, c, 16), (a, c, WEST), (a, d, WEST), dark)
    for y, turn in ((c, 1), (d, -1)):
        low = [(a, y, 16), (SPLIT, y, 16.87), (SPLIT, y, slope(y)), (a, y, slope(y))]
        tip = [(SPLIT, y, 16.87), (b, y, EAST), (SPLIT, y, EAST)]
        # Each side faces into the well.
        m.quad(*(low[::-1] if turn > 0 else low), cream)
        m.tri(*(tip[::-1] if turn > 0 else tip), cream)
    for p, q in (((SPLIT, c-.26), (a-.26, c-.26)), ((a, d+.26), (SPLIT, d+.26))):
        coping(m, q, p, (WEST, WEST), (WEST, WEST))
    coping(m, (a-.26, d), (a-.26, c), (WEST, WEST), (WEST, WEST))

    # Perimeter. West and south follow the higher roof deck.
    coping(m, (W, TOE), (W, HEAD), (EAST-.5, EAST-.5), (EAST, WEST))
    coping(m, (W, HEAD), (W, S), (EAST-.5, EAST-.5), (WEST, WEST))
    coping(m, (W, N), (W, TOE), (EAST-.5, EAST-.5), (EAST, EAST))
    coping(m, (W, S), (0, S), (EAST-.5, EAST-.5), (WEST, WEST))
    flat = [((5.3, S), (E, S)), ((E, S), (E, 22.8)), ((E, 22.8), (14.4, 22.8)),
            ((5, 28.8), (SPLIT, 28.8)), ((SPLIT, 28.8), (SPLIT, N)), ((SPLIT, N), (W, N))]
    for p, q in flat:
        coping(m, p, q, (EAST-.5, EAST-.5), (EAST, EAST))
    # The wall between decks drops to the lower east side.
    coping(m, (SPLIT, HEAD), (SPLIT, TOE), (EAST, EAST), (WEST, EAST))
    coping(m, (SPLIT, -28.8), (SPLIT, -22.4), (EAST, EAST), (WEST, WEST))


def towers(m):
    # North-east lift and stair tower, exposed down to the low shop roof.
    m.box(11.4, 24, BASE, 6, 9.6, 16.8, tan, top="b6a88f", bottom=False)
    m.box(11.5, 24.15, 22.25, 5.6, 3.7, 3.05, tan, top="b6a88f", bottom=False)
    for x, y, w, d in ((9.45, 20.15, 9.9, 4.3), (9.45, 27.65, 9.9, 3.2), (6.5, 24.18, 4, 3.75)):
        m.box(x, y, 22.25, w, d, .24, steel)
    for y in (18.5, 28.4):
        m.box(5, y, EAST, .2, .2, 4.8, bronze, top=False, bottom=False)
    south = m.wall((8.4, 19.2), (14.4, 19.2))
    south.panel(1.9, EAST, 1.7, 2.4, bronze, .05)
    east = m.wall((14.4, 19.2), (14.4, 28.8))
    for j in range(4):
        z = BASE+1+j*3.6
        east.panel(6.6, z, 1.5, 2.2, window("8c8068") if j == 1 else glass("44565c"), .06)
        if m.detail:
            east.panel(6.6, z-.16, 1.8, .16, pale, .1)
    if m.detail:
        south.panel(4.3, EAST+2.75, .34, .26, warm("ffd9a0"), .06)
        m.box(2.65, -30.45, 22.3, 5.7, 3.75, .16, pale)
    # South stair between the two decks.
    m.box(2.65, -30.45, EAST, 5.3, 3.3, 4.85, cream, top="c9bfae", bottom=False)
    m.wall((5.3, -32.1), (5.3, -28.8)).panel(1.7, EAST, 1.1, 2.2, bronze, .05)


def shop(m, wall, a, b, z, n, face):
    """Brick-framed storefronts with unlettered bands."""
    step = (b-a)/n
    wall.box((a+b)/2, 4.35, b-a, .3, 1.35, tan, .15)
    for i in range(n+1):
        s = a+i*step
        wall.box(min(max(s, a+.35), b-.35), -1.5, .7, .42, 5.85, tan, .21)
    for i in range(n):
        s = a+(i+.5)*step
        pane = window("9a8a6b") if (i*3+face) % 4 == 0 else glass("40545b")
        wall.panel(s, z, step-.7, 4.35-z, pane, .07)
        if m.detail:
            wall.box(s, z-.3, step-.7, .2, .55, pale, .1)
            wall.panel(s, z, .09, 4.35-z, bronze, .12)
            wall.panel(s, 3.45, step-.7, .1, bronze, .13)


def build(m):
    shell(m)
    towers(m)

    # San Antonio Street, measured from the south corner.
    street = m.wall((E, S), (E, N))
    at = lambda y: y-S
    levels(m, street, 0, at(-21.6), 2, 1)
    levels(m, street, at(-14.6), at(22.8), 8, 1)
    a, b = at(-21.6), at(-14.6)
    street.box((a+b)/2, -1.5, b-a, .5, EAST+LIP+1.5, pale, .25)
    for s in (a+1.5, a+3.3, a+5.1):
        street.panel(s, 15.7, .8, .9, dark, .54)
    for j in range(3):
        street.panel(b-1, 6.6+j*3, .85, 1, dark, .54)
    street.box(.3, -1.5, .6, .5, EAST+LIP+1.5, pale, .25)
    street.box(at(22.5), BASE, .6, .5, EAST+LIP-BASE, pale, .25)
    for y in RIBS:
        screen(m, y)
        street.box(at(y), BASE, 1.35, .42, 2.75, pale, .24)
    for y in (-26.95, -9.9, -5.3, -.7, 3.9, 8.5, 13.1, 17.7):
        street.box(at(y), BASE, 1.5, .36, 2.35, tan, .2)

    # Vehicle entry below the southern canopy, then shops toward 23rd.
    for y in (-29.4, -24.5):
        street.panel(at(y), -.6, 3.8, 4.5, "222527", .06)
    for y in (-26.95, -22.1):
        street.box(at(y), -1.5, .9, .5, 5.7, tan, .25)
    street.panel(at(-27), 4.1, 10, 1.3, tan, .08)
    m.box(E+.85, -27.3, 4.12, 1.7, 9.3, .24, pale)
    shop(m, street, at(-14.6), at(N), .5, 11, 1)
    m.box(E+.7, 17.4, 5.45, 1.4, 10.4, .2, pale)

    # Quieter elevations.
    for p, q in (((E, 22.8), (14.4, 22.8)), ((SPLIT, 28.8), (SPLIT, N))):
        w = m.wall(p, q)
        w.panel(w.length/2, BASE, w.length, EAST-BASE, pale, .04)
    north = m.wall((E, N), (W, N))
    levels(m, north, E-SPLIT, E-W, 4, 2)
    shop(m, north, 0, E-W, 1.1, 8, 2)
    inner = m.wall((SPLIT+7.6, 28.8), (SPLIT, 28.8))
    levels(m, inner, 0, 7.6, 2, 3, 1)
    south = m.wall((W, S), (E, S))
    west = m.wall((W, N), (W, S))
    for wall, n, k in ((south, 8, 4), (west, 13, 5)):
        wall.box(wall.length/2, -7 if wall is west else -1.5, wall.length, .3,
                 12.1 if wall is west else 6.6, cream, .15)
        levels(m, wall, 0, wall.length, n, k)
        for i in range(n+1):
            s = min(max(i*wall.length/n, .35), wall.length-.35)
            wall.box(s, BASE, .6, .42, EAST-BASE, pale, .21, top=False)
    for i in range(1, 4):
        north.box(E-SPLIT+i*(SPLIT-W)/4, BASE, .6, .42, EAST-BASE, pale, .21, top=False)

    # Small pools below the canopies and at the roof entrance.
    for x, y, z, r in ((E+1.1, -29, 3.9, 4), (E+1.1, -24.5, 3.9, 4),
                       (E+1.1, 15, 5.2, 4), (E+1.1, 20, 5.2, 4), (9, 17.6, 21.9, 5)):
        m.light(x, y, z, r, "ffd3a0", False)
