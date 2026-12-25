"""Sutter-Stockton Garage, 330-390 Sutter Street and 444 Stockton Street.

Metres. +x runs east along Sutter, +y north toward Bush. Heights in the recipe
are survey elevations (NAVD88) and `up` drops them to the map ground at the pin,
26.55 m. Bush Street stands 7 m above Sutter. See source.json for what is
measured and what is estimated.
"""
from math import cos, radians, sin

from art import glass, lit, metal, window

PLACE = dict(
    name="Sutter-Stockton Garage", at=[-122.4064071, 37.7899351], angle=9,
    group="building", order=98, view=[-4, -6, 14, 18.45, 50, -29], detail=54,
    replace=[[[-46.9, -32.2], [36.0, -32.4], [35.9, 2.2], [30.2, 2.2], [28.9, 27.8], [36.1, 27.8],
              [36.0, 48.2], [-46.9, 47.9]]],
    clear=[[[-54, -8], [-46, -8], [-46, 49], [-54, 49]]])

BEIGE, SHADE = "cdb291", "a68f75"           # painted Sutter Street wing
RAW, RAWSHADE = "b5a898", "8f8477"          # bare concrete, Bush Street wing
UPPER = "b9ad9c"
PEBBLE, GRANITE = "77716a", "8d8882"        # exposed aggregate, street piers
DECK, TOPDECK = "c9bda7", "d6cbb8"
DARK, FLOOR, SOFFIT = "2f3134", "6d6860", "56524c"
RAIL, SLAT, WHITE = metal("33363a"), "6a5a4c", "e9e5db"
LAMP = lit("ffd9a0")

W, E, S, N = -46.95, 36.3, -32.9, 47.65     # outer wall planes
UW, UE, US, UN = -41.5, 28.95, -14.07, 42.4  # upper garage
LOW, TOP = 46.45, 58.0                      # the two main decks
FOOT = 20.0
LEVELS = (31.95, 34.85, 37.75, 40.65, 43.55, LOW)
CX, CY = 18.55, -15.5                       # centre of the round ramps


def up(z):
    return z-26.55


def ring(points, z):
    return [(x, y, up(z)) for x, y in points]


def plane(m, corners, tint):
    m.quad(*[(x, y, up(z)) for x, y, z in corners], tint)


def side(m, a, b, z0, z1, tint):
    """An upright face. Its outside lies to the right of a to b."""
    m.quad((*a, up(z0)), (*b, up(z0)), (*b, up(z1)), (*a, up(z1)), tint)


def slab(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, up(z0), x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def band(w, s0, s1, za, zb, h, depth, out, tint, under=None):
    """Horizontal member along a wall. za and zb are its bottom at each end."""
    m, a, b = w.model, up(za), up(zb)
    m.quad(w.pt(s0, a, out), w.pt(s1, b, out), w.pt(s1, b+h, out), w.pt(s0, a+h, out), tint)
    m.quad(w.pt(s0, a+h, out), w.pt(s1, b+h, out), w.pt(s1, b+h, out-depth), w.pt(s0, a+h, out-depth), tint)
    if under:
        m.quad(w.pt(s0, a, out-depth), w.pt(s1, b, out-depth), w.pt(s1, b, out), w.pt(s0, a, out), under)


def storey(w, s0, s1, za, zb, depth):
    """Floor and ceiling of a parking level, seen through the open side."""
    m, a, b = w.model, up(za), up(zb)
    m.quad(w.pt(s0, a, -.2), w.pt(s1, b, -.2), w.pt(s1, b, -depth), w.pt(s0, a, -depth), FLOOR)
    if m.detail:
        m.quad(w.pt(s0, a-.6, -depth), w.pt(s1, b-.6, -depth), w.pt(s1, b-.6, -.2), w.pt(s0, a-.6, -.2), SOFFIT)


def pier(w, s, width, z0, z1, tint, depth=.95, out=.06):
    w.box(s, up(z0), width, depth, z1-z0, tint, out=out-depth/2, top=False)


def rail(w, s0, s1, z, out=-.18, posts=True):
    """Black guard rail on an open deck edge."""
    m = w.model
    m.wire(w.pt(s0, up(z)+1.05, out), w.pt(s1, up(z)+1.05, out), .045, "2b2d30")
    if m.detail:
        m.wire(w.pt(s0, up(z)+.55, out), w.pt(s1, up(z)+.55, out), .02, "2b2d30")
        if posts:
            n = max(1, round((s1-s0)/2.1))
            for i in range(n+1):
                s = s0+(s1-s0)*i/n
                m.wire(w.pt(s, up(z), out), w.pt(s, up(z)+1.05, out), .03, "2b2d30")


def fixture(w, s, z, depth=2.2, width=1.5):
    """A tube light under the slab. Most bays have none lit."""
    w.panel(s, up(z), width, .17, LAMP, out=-depth)


def lit_floor(w, s, z, slope=0):
    """The patch of deck under a tube light, plain gray by day."""
    m, a, b = w.model, up(z)+.04, up(z+slope*2.4)+.04
    m.quad(w.pt(s-1.2, a, -.65), w.pt(s+1.2, b, -.65), w.pt(s+1.2, b, -2.1), w.pt(s-1.2, a, -2.1), window(FLOOR))


def rises(z, y):
    """The Bush Street wing's upper levels climb gently to the south."""
    return z+(47.6-y)*.0225


def cores(m):
    """Dark interiors set back from the open fronts, and the plain party walls."""
    for a, b in (((W+4.2, S+4.4), (17.6, S+4.4)), ((-6.2, N-4), (W+4.2, N-4)),
                 ((W+4.2, N-4), (W+4.2, S+4.4))):
        side(m, a, b, FOOT, LOW, DARK)
    side(m, (28.6, N-3.6), (-6.2, N-3.6), FOOT, LOW, DARK)
    side(m, (W+4.2, 47), (W+4.2, 5.7), LOW, 55.6, DARK)
    side(m, (-6, N-4), (W+4.2, N-4), LOW, 54.6, DARK)
    side(m, (17.6, S+4.4), (E-3.2, S+4.4), FOOT, 43.6, DARK)
    side(m, (-5.7, 39.4), (-5.7, N), LOW, 55.95, RAW)
    # Walls against the neighbours to the east.
    side(m, (E, S), (E, 2.4), FOOT, LOW, RAW)
    side(m, (E, 2.4), (30.6, 2.4), FOOT, LOW, RAW)
    side(m, (30.6, 2.4), (UE, 27.6), FOOT, LOW, RAW)
    side(m, (UE, 27.6), (E, 27.6), FOOT, LOW, RAW)
    side(m, (E, 27.6), (E, N), FOOT, 47.5, RAW)


def sutter(m):
    """Cantilevered decks with rails above a line of stepped shop canopies."""
    w = m.wall((W, S), (E, S))
    at = lambda x: x-W
    turn = at(18.55)
    for i, z in enumerate(LEVELS):
        band(w, 0, turn if i < 5 else w.length, z-.9, z-.9, .95, .5, 0, BEIGE, SHADE)
        if i < 5:
            storey(w, .3, w.length-.3, z, z, 4.4)
            # East of here the decks open onto the round ramps, half a level up.
            band(w, turn, w.length-3.4, z+.05, z+.05, .95, .45, 0, BEIGE, SHADE)
        rail(w, 0, turn if i < 5 else at(33), z)
    for x in (-37, -28.5, -20, -11.5, -3, 5.5, 14):
        pier(w, at(x), .75, 31.0, LOW-.8, SHADE, .75, -3.0)
    for x in (18.55, 27.2):
        pier(w, at(x), .8, 31.0, LOW-.8, BEIGE, .8, -.45)
    slab(m, E-3.4, E-.02, S+.02, S+4, FOOT, LOW, BEIGE, top=False)
    for i, z in enumerate(LEVELS[1:]):
        for k in range(8):
            if (k*3+i*5) % 11 in (0, 4, 7):
                fixture(w, at(-40+k*8.4), z-1.05, 2.8)
                lit_floor(w, at(-40+k*8.4), LEVELS[i])

    # Shops. Each roof steps down with the hill.
    edges = (-44.1, -24.1, -15.5, -7.1, 1.3, 9.9, 18.7, 27.4, E-.1)
    tops = (31.4, 30.7, 30.06, 29.4, 28.76, 28.1, 27.44, 26.8)
    ground = (27.4, 26.2, 25.5, 24.9, 24.4, 23.9, 23.3, 22.8)
    for k, (a, b, z, g) in enumerate(zip(edges, edges[1:], tops, ground)):
        slab(m, a, b, S-3.1, S+.6, z-.72, z, WHITE, top="bdb7ab", bottom=True)
        front = m.wall((a, S-.6), (b, S-.6))
        # Alternate shops stay lit in the evening, as separate panes.
        n = max(2, round((b-a)/2.9))
        front.panel((b-a)/2, up(FOOT), b-a, z-.7-FOOT, "5b5752", 0)
        for j in range(n):
            s = (b-a)*(j+.5)/n
            shop = window("b7a184") if (k*2+j) % 5 in (0, 2) else glass("4a5a61")
            front.panel(s, up(g+.45), (b-a)/n-.3, z-g-1.95, shop, .05)
            if m.detail:
                front.panel(s, up(z-1.32), (b-a)/n-.3, .5, glass("38444a"), .05)
                front.box(s-(b-a)/n/2, up(g), .16, .16, z-.7-g, metal("a9a69d"), out=.1)
        side(m, (b, S-.6), (b, S+.6), FOOT, z-.72, WHITE)
        slab(m, b-.35, b, S-.7, S+.2, FOOT, 31.1 if k < 7 else z, GRANITE, top=False)
        front.panel((b-a)/2, up(z), b-a, 31.6-z, SOFFIT, -1.2)
    side(m, (-44.1, S+4), (-44.1, S-.6), FOOT, 31.1, WHITE)


def stockton_low(m):
    """The painted grid on Stockton. Entry lanes pass between granite piers."""
    w = m.wall((W, 3.6), (W, S))
    at = lambda y: 3.6-y
    columns = (1.1, -9.1, -18.2, -28.3)
    for i, z in enumerate(LEVELS):
        band(w, 0, w.length, z-.9, z-.9, 1.05, .5, 0, BEIGE, SHADE)
        if i < 5:
            storey(w, .3, w.length-.3, z, z, 4.2)
            for a, b in zip(columns, columns[1:]):
                band(w, at(a)+.85, at(b)-.85, z+.27, z+.27, .62, .2, -.42, PEBBLE, SHADE)
            rail(w, at(-29.2), w.length, z)
    rail(w, .2, w.length, LOW)
    for y in columns:
        pier(w, at(y), 1.7, 31.0, LOW+.05, BEIGE)
        pier(w, at(y), 1.8, FOOT, 31.05, GRANITE, 1.3, .02)
    for i, z in enumerate(LEVELS[1:]):
        for k, y in enumerate((-4, -13.6, -23.2)):
            if (k*2+i*3) % 4 == 1:
                fixture(w, at(y), z-1.05)
                lit_floor(w, at(y), LEVELS[i])
    # Street storey: two entry lanes, then a shop wall under a dark awning.
    back = m.wall((W+4.1, 3.6), (W+4.1, S))
    back.panel(at(-23), up(FOOT), 9.2, 11, "857d72", .05)
    back.panel(at(-23), up(28.2), 7.6, 2.0, window("b7a184"), .1)
    back.panel(at(-23), up(30.2), 8.4, .8, "39463f", .9 if m.detail else .12)
    back.panel(at(-31), up(FOOT), 3.6, 11, WHITE, .05)
    for y in (-11.8, -15.6):
        back.panel(at(y), up(30.35), 1.6, .2, LAMP, 1.4)
    if m.detail:
        w.box(at(-13.6), up(27.2), .55, 3, 1.0, "c4a441", out=-2)
        w.box(at(-13.6), up(27.2), 1.1, 1.5, 2.3, metal("8b8f90"), out=-2.6)


def bush_wing(m):
    """Bare concrete grid to the northwest. The three lowest bays are blank."""
    w = m.wall((W, N), (W, 5.7))
    at = lambda y: N-y
    columns = (46.6, 43.7, 32.2, 23.0, 12.0)
    levels = [(37.75, 0), (40.65, 0), (43.55, 0), (47.15, 1), (50.05, 1), (52.95, 1)]
    ends = lambda z, k: (rises(z, N) if k else z, rises(z, 5.7) if k else z)
    for i, (z, k) in enumerate(levels):
        a, b = ends(z, k)
        # Fourth storey carries the deep beam where the two grids part.
        drop = 2.4 if i == 3 else .95
        band(w, 0, w.length, a-drop, b-drop, drop+.05, .5, 0, RAW, RAWSHADE)
        storey(w, .3, w.length, a, b, 4.2)
        for y0, y1 in zip(columns, columns[1:]+(5.7,)):
            s0, s1 = at(y0)+.8, at(y1)-(.8 if y1 > 6 else 0)
            p = lambda s: a+(b-a)*s/w.length
            blank = i < 3 and y0 == 43.7
            band(w, s0, s1, p(s0)+.25, p(s1)+.25, 1.75 if blank else .65, .2, -.35, PEBBLE, None if blank else RAWSHADE)
        for j, y in enumerate((38, 27.6, 17.5, 9)):
            if (j*3+i*2) % 5 == 1 and not (i < 4 and j == 0):
                fixture(w, at(y), rises(z, y)+1.85 if k else z+1.75)
                lit_floor(w, at(y), rises(z, y+1.2) if k else z, .0225*k)
    w.panel(w.length/2, up(FOOT), w.length, 36.9-FOOT, PEBBLE, -.3)
    band(w, 0, w.length, 54.95, 55.9, 2.02, .4, 0, RAW, RAWSHADE)
    for y in columns[1:]:
        pier(w, at(y), 1.65, FOOT, rises(56.0, y), RAW)
    # One pier turns the corner for both streets.
    slab(m, W-.06, W+1.7, N-1.9, N+.06, FOOT, 55.3, RAW, top=False)

    n = m.wall((-5.7, N), (W, N))
    marks = (-7.1, -12.6, -23.5, -34.8, -46.1)
    for i, z in enumerate((37.75, 40.65, 43.55, 47.1, 50.0, 52.9)):
        band(n, 0, n.length, z-.95, z-.95, 1.0, .5, 0, RAW, RAWSHADE)
        storey(n, 0, n.length-.3, z, z, 3.9)
        for a, b in zip(marks, marks[1:]):
            band(n, -5.7-a+.8, -5.7-b-.8, z+.25, z+.25, .65, .2, -.35, PEBBLE, RAWSHADE)
        for j, x in enumerate((-18, -29, -40.5)):
            if (j*2+i*3) % 5 == 2:
                fixture(n, -5.7-x, z+1.75)
                lit_floor(n, -5.7-x, z)
    band(n, 0, n.length, 54.15, 54.95, 2.0, .4, 0, RAW, RAWSHADE)
    for x in marks[:-1]:
        pier(n, -5.7-x, 1.6, FOOT, 54.6, RAW)
    # Shop on Bush Street. The remaining street bays are plain.
    n.panel(n.length/2, up(FOOT), n.length, 36.8-FOOT, PEBBLE, -.3)
    for j in range(3):
        n.panel(10.3+j*2.7, up(33.0), 2.4, 2.9, window("b7a184") if j == 1 else glass("4a5a61"), -.2)
    if m.detail:
        n.box(13, up(36.0), 8.6, 1.0, .16, "39463f", out=.35)
        n.panel(3.6, up(32.4), 1.3, 2.2, "4d5150", -.2)


def bush_east(m):
    """The lower northeast front, with the garage doors to Bush Street."""
    w = m.wall((E, N), (-5.7, N))
    at = lambda x: E-x
    marks = (35.6, 28.6, 17.6, 8.85, -1.3)
    for i, z in enumerate(LEVELS):
        band(w, 0, w.length, z-.95, z-.95, 1.0 if i < 5 else 2.0, .5, 0, RAW, RAWSHADE)
        if i < 5:
            storey(w, .3, w.length, z, z, 3.6)
            for a, b in zip(marks, marks[1:]):
                band(w, at(a)+.85, at(b)-.85, z+.25, z+.25, .65, .2, -.35, PEBBLE, RAWSHADE)
        for j, x in enumerate((23, 13.2, 3.8)):
            if i and (j*2+i*3) % 5 == 0:
                fixture(w, at(x), z-1.05)
                lit_floor(w, at(x), LEVELS[i-1])
    for x in marks:
        pier(w, at(x), 1.7, FOOT, LOW, RAW)
    for a, b in zip(marks, marks[1:]):
        door = b in (17.6, 8.85)
        if not door:
            w.panel(at((a+b)/2), up(FOOT), a-b-1.6, 31.1-FOOT, PEBBLE, -.3)
        else:
            fixture(w, at((a+b)/2), 30.6, 1.2)
    w.panel(at(-3.7), up(FOOT), 3.4, 33.7-FOOT, PEBBLE, -.2)
    # Upper strip that oversails the low roof.
    side(m, (24, 42.45), (24, 45.4), LOW, 56.1, UPPER)
    side(m, (-2.6, 45.4), (-2.6, 42.45), LOW, 56.1, UPPER)
    n = m.wall((24, 45.4), (-2.6, 45.4))
    n.panel(n.length/2, up(LOW), n.length, 8.6, DARK, -2.4)
    for z, h in ((49.0, 1.4), (51.9, 1.4), (54.7, 1.4)):
        band(n, 0, n.length, z, z, h, .35, 0, UPPER, SHADE)
    for s in (.5, 6.5, 15.3, 26.1):
        pier(n, s, .8, LOW, 54.8, UPPER, .8, -.3)
    plane(m, [(-2.6, 42.4, 55.15), (24, 42.4, 55.15), (24, 45.1, 55.15), (-2.6, 45.1, 55.15)], TOPDECK)


def upper(m):
    """Three set-back levels and the roof deck, on braced columns."""
    tiers = ((49.0, 1.4), (51.9, 1.37), (54.75, 1.4), (57.62, 1.43))
    side(m, (UW+4.5, US+4.8), (UE-1.4, US+4.8), LOW-3, 57.6, DARK)
    side(m, (UW+4.5, 3.6), (UW+4.5, US+4.8), LOW, 57.6, DARK)
    south = m.wall((UW, US), (27.5, US))
    west = m.wall((UW, 3.6), (UW, US))
    east = m.wall((UE, -10), (UE, 3))
    for w, depth in ((south, 4.8), (west, 4.5), (east, 3)):
        for z, h in tiers:
            band(w, 0, w.length, z, z, h, .35, 0, UPPER, SHADE)
            if z < 57:
                storey(w, 0, w.length, z+.5, z+.5, depth)
    south.panel(south.length/2, up(48.95), south.length, .1, SHADE, -4.7)
    m.quad(south.pt(0, up(49), -4.8), south.pt(69, up(49), -4.8), south.pt(69, up(49), 0),
           south.pt(0, up(49), 0), SOFFIT)
    marks = (-40.6, -33, -24.5, -16, -7.5, 1, 9.6, 18, 26.4)
    for x in marks:
        pier(south, x-UW, .7, LOW, 57.7, UPPER, .7, -.9)
    for y in (-11.5, -4, 2.8):
        pier(west, 3.6-y, .7, LOW, 57.7, UPPER, .7, -.7)
    for y in (-9.6, 2.5):
        pier(east, y+10, .7, LOW, 57.7, RAW, .7, -.3)
    # Steel braces in two bays, turned the other way on each level.
    if m.detail:
        for i, z in enumerate((LOW+.1, 49.6, 52.4, 55.3)):
            for x in (-28.75, -11.75):
                for k in (-1, 1):
                    lo, hi = (4.0, .35) if i % 2 == 0 else (.35, 4.0)
                    m.beam((x+k*lo, US+1.3, up(z)), (x+k*hi, US+1.3, up(z+2.4)), .13, SHADE, 4)
    for i in range(3):
        for k in range(8):
            if (k*3+i*4) % 9 in (1, 5):
                fixture(south, 4.6+k*8.5, 51.55+i*2.87, 2.6)
                lit_floor(south, 4.6+k*8.5, tiers[i][0]+.5)
    # Solid sides.
    side(m, (27.5, US), (27.5, -10), LOW, 59.05, UPPER)
    side(m, (27.5, -10), (UE, -10), LOW, 59.05, UPPER)
    side(m, (UE, 3), (UE, UN), LOW-1, 59.05, UPPER)
    side(m, (UE, UN), (-2.6, UN), LOW, 59.05, UPPER)
    side(m, (-2.6, UN), (-2.6, 39.4), LOW, 59.05, UPPER)
    side(m, (-2.6, 39.4), (-5.7, 39.4), LOW, 59.05, UPPER)
    if m.detail:
        for z in (49.0, 51.9, 54.75, 57.62):
            side(m, (UE+.05, 3), (UE+.05, UN), z, z+.12, SHADE)


def parapet(m, a, b, z0, z1, tint=UPPER, thick=.3):
    """The inner face and coping behind an outer wall."""
    w = m.wall(a, b)
    band(w, 0, w.length, z0, z0, z1-z0, thick, -thick, tint)
    m.quad(w.pt(w.length, up(z0), -thick), w.pt(0, up(z0), -thick),
           w.pt(0, up(z1), -thick), w.pt(w.length, up(z1), -thick), tint)
    m.quad(w.pt(0, up(z1), 0), w.pt(w.length, up(z1), 0), w.pt(w.length, up(z1), -thick),
           w.pt(0, up(z1), -thick), "cfc5b4")


def wall_between(m, x0, x1, y0, y1, z0, z1):
    slab(m, x0, x1, y0, y1, z0, z1, "c6bba9")


def arc(r, a0, a1, n):
    return [(CX+r*cos(radians(a0+(a1-a0)*i/n)), CY+r*sin(radians(a0+(a1-a0)*i/n))) for i in range(n+1)]


def low_roof(m):
    k = 2 if m.detail else 1
    inner = [(E, S), (E, -6.9), (28.6, -6.9)] + arc(10.7, 20, 20.1, 1)[:1] + arc(15.8, 20, -92, 7*k)
    inner += arc(10.7, -92, -130, 2*k) + arc(4, -130, -180, 2*k) + [(14.55, -9), (UW+4.4, -9), (UW+4.4, 3.6), (W, 3.6), (W, S)]
    m.cap([(x, y) for x, y in inner], up(LOW), DECK)
    m.cap([(-5.7, 39), (UE, 39), (UE, 27.6), (E, 27.6), (E, N-.45), (-5.7, N-.45)], up(LOW), DECK)
    plane(m, [(27.4, -7, LOW), (E, -7, LOW), (E, 2.4, LOW), (27.4, 2.4, LOW)], DECK)
    parapet(m, (E, 27.6), (E, N), LOW, 47.5, RAW)
    side(m, (-5.7, N-.5), (E, N-.5), LOW, 47.5, RAW)

    # Two round lanes leave the roof side by side and drop beneath it.
    for r0, r1, a0, a1, z0, z1 in ((10.7, 15.8, 20, -92, LOW, 43.95), (4, 10.7, -130, 24, LOW, 44.1)):
        n = 7*k
        p, q = arc(r0, a0, a1, n), arc(r1, a0, a1, n)
        for i in range(n):
            u, v = z0+(z1-z0)*i/n, z0+(z1-z0)*(i+1)/n
            c = [(*p[i], u), (*q[i], u), (*q[i+1], v), (*p[i+1], v)]
            plane(m, c if a1 > a0 else c[::-1], "b5a994")
    m.cap([(14.4, -26), (33.8, -26), (33.8, -7), (14.4, -7)], up(43.75), "5d5850")
    side(m, (UE, -9.3), (33.8, -9.3), 43.7, LOW, DARK)
    a, b = arc(10.7, -92, -92, 1)[0], arc(15.8, -92, -92, 1)[0]
    side(m, a, b, 43.9, LOW, DARK)
    for r, a0, a1, base, crest in ((4, -180, 10, 44, 47.5), (10.7, -128, 14, 43.9, 47.2), (15.8, -88, 16, 43.9, 47.45)):
        n = 7*k
        p, q = arc(r-.14, a0, a1, n), arc(r+.14, a0, a1, n)
        for i in range(n):
            side(m, q[i], q[i+1], base, crest, "ddd3c1")
            side(m, p[i+1], p[i], base, crest, "c6bba9")
            m.quad(*ring((q[i], q[i+1], p[i+1], p[i]), crest), "ebe3d4")
    m.cap(arc(4, -180, 180, 7*k)[:-1], up(46.95), "726f55")

    # Stair and plant rooms along the east edge.
    slab(m, 31, 36.25, -7, 2.4, FOOT, 54.5, RAW, top="aaa395")
    slab(m, 33.1, 36.2, -31.2, -26, LOW, 49.0, "8c6f62", top="9c8073")
    if m.detail:
        side(m, (32.4, -7.05), (33.5, -7.05), LOW, 48.6, "4d5150")
        for i in range(21):                      # south rows
            x = -38.5+i*2.62
            for y0, y1 in ((-32.2, -27.6), (-20.4, -15.6)):
                if y0 > -25 and x > 12:
                    continue
                plane(m, [(x-.07, y0, LOW+.04), (x+.07, y0, LOW+.04), (x+.07, y1, LOW+.04), (x-.07, y1, LOW+.04)], "e9e1d0")
        for x, y, tint in ((-32, -30, "dcdcd8"), (-24.1, -30, "45505c"), (-21.5, -30, "8a3b35"), (-8.4, -30, "b3b7b8"),
                           (-.5, -30, "e4e2dc"), (4.7, -30, "3a3f42"), (-18.9, -18, "a7abac"), (-3.1, -18, "586878")):
            car(m, x-.05, y, LOW, "y", tint)
        for i in range(8):                       # slanted stalls beside Stockton
            y = -23+i*2.9
            plane(m, [(-46.3, y, LOW+.04), (-42.4, y-1.7, LOW+.04), (-42.4, y-1.56, LOW+.04), (-46.3, y+.14, LOW+.04)], "e9e1d0")


def car(m, x, y, z, along, tint):
    """A parked car, two plain boxes."""
    a = 0 if along == "x" else radians(90)
    m.box(x, y, up(z)+.3, 4.3, 1.75, .62, tint, angle=a)
    m.box(x, y, up(z)+.92, 2.3, 1.5, .5, "3b444a", angle=a, top=tint, bottom=False)


def decks(m):
    # The Bush Street roof is one slow ramp around the well, up to the top deck.
    grid = {-46.9: (56.65, 56.45, 56.25, 56.1), -32: (57.0, 56.7, 56.3, 55.95),
            -20: (57.15, 57.15, 57.35, 57.85), -5.7: (57.3, 57.45, 57.7, 58.0)}
    ys = (5.6, 15, 25, 33)
    for x0, x1 in zip(list(grid), list(grid)[1:]):
        for i in range(3):
            plane(m, [(x0, ys[i], grid[x0][i]), (x1, ys[i], grid[x1][i]),
                      (x1, ys[i+1], grid[x1][i+1]), (x0, ys[i+1], grid[x0][i+1])], TOPDECK)
    for x0, x1, a, b, c, d in ((-46.9, -32, 56.1, 55.95, 55.7, 56.25), (-32, -14, 55.95, 55.05, 55.2, 55.7),
                               (-14, -5.7, 55.05, 55.05, 55.2, 55.2)):
        plane(m, [(x0, 33, a), (x1, 33, b), (x1, N-.3, c), (x0, N-.3, d)], TOPDECK)
    m.cap([(UW, US), (27.5, US), (27.5, -10), (UE, -10), (UE, UN), (-2.6, UN), (-2.6, 39.4), (-5.7, 39.4),
           (-5.7, 5.6), (-34, 5.6), (-34, -4), (-40, -4), (-40, 3.6), (UW, 3.6)], up(TOP), TOPDECK)
    plane(m, [(-40, -4, TOP), (-34, -4, TOP), (-34, 5.7, 57.0), (-40, 5.7, 56.8)], TOPDECK)

    for a, b in (((UW, US), (27.5, US)), ((27.5, US), (27.5, -10)), ((UE, -10), (UE, UN)), ((UE, UN), (-2.6, UN)),
                 ((UW, 3.6), (UW, US)), ((-2.6, 39.4), (-5.7, 39.4))):
        parapet(m, a, b, TOP, 59.05)
    # Inner sides of the sloping parapets.
    plane(m, [(W+.4, 5.7, 56.6), (W+.4, N, 56.1), (W+.4, N, 56.97), (W+.4, 5.7, 57.92)], RAW)
    plane(m, [(W, N-.4, 56.1), (-5.7, N-.4, 55.2), (-5.7, N-.4, 56.15), (W, N-.4, 56.95)], RAW)
    # Barriers between the ramped roof and the level deck.
    plane(m, [(-5.7, 33, 55.0), (-20, 33, 55.0), (-20, 33, 58.9), (-5.7, 33, 59.05)], "a49a8b")
    plane(m, [(-20, 33, 55.0), (-32, 33, 55.8), (-32, 33, 56.0), (-20, 33, 57.9)], "a49a8b")
    m.tri((-34, 5.7, up(56.9)), (-34, -4, up(TOP)), (-34, 5.7, up(TOP)), "c6bba9")
    wall_between(m, -22, -5.5, 32.75, 33.02, 57.4, 59.05)
    wall_between(m, -34, -13.6, 5.3, 5.6, 56.8, 59.1)
    wall_between(m, -5.85, -5.55, 14.6, 27.4, 57.2, 59.1)
    wall_between(m, -12, -5.55, 27.1, 27.4, 57.4, 59.1)
    wall_between(m, -14, -13.7, .3, 5.3, TOP, 59.1)
    wall_between(m, -33.1, -32.8, .4, 5.3, TOP, 59.1)
    wall_between(m, -39.2, -38.9, -4.6, 9, 56.8, 59.1)
    side(m, (-5.72, 39.4), (-5.72, 33), 55, 59.05, UPPER)

    if m.detail:
        for i in range(12):                      # stalls on the ramped roof
            x = -40.4+i*2.6
            a, b = ((56.1, 56.25) if x < -46.9 else
                    (55.95+(-32-x)*.0101, 55.7+(-32-x)*.0369) if x < -32 else
                    (55.95-(x+32)*.05, 55.7-(x+32)*.0278) if x < -14 else (55.05, 55.2))
            p = lambda y: a+(b-a)*(y-33)/(N-33.3)+.2
            plane(m, [(x-.07, 42.4, p(42.4)), (x+.07, 42.4, p(42.4)), (x+.07, 47, p(47)), (x-.07, 47, p(47))], "efe8d8")
            if i in (1, 2, 5, 7, 10):
                car(m, x+1.3, 44.6, p(44.6), "y", ("d8d9d6", "4b5560", "8f3f38", "b9bdbf")[i % 4])
        for i in range(9):
            y = 11+i*2.65
            j = 0 if y < 15 else 1 if y < 25 else 2
            t = (y-ys[j])/(ys[j+1]-ys[j])
            p = lambda x: sum(k*(grid[u][j]*(1-t)+grid[u][j+1]*t) for u, k in
                              ((-46.9, (-32-x)/14.9), (-32, (x+46.9)/14.9)))+.17
            plane(m, [(-46.4, y-.07, p(-46.4)), (-42, y-.07, p(-42)), (-42, y+.07, p(-42)), (-46.4, y+.07, p(-46.4))], "efe8d8")
            if i in (0, 3, 4, 7):
                car(m, -44.1, y+1.3, p(-44), "x", ("5c6a78", "e2e1dc", "2f3336", "a9acab")[i % 4])
        # Planted corners.
        for pts, z in (([(-46.4, 41.6), (-42.6, 41.6), (-41.4, 43), (-41.4, 47.2), (-46.4, 47.2)], 56.5),
                       ([(22, 42), (28.6, 36), (28.6, 42)], 58.35), ([(-5.5, 33.2), (-2.4, 33.2), (-1, 35), (-2.8, 39), (-5.5, 39)], 58.3)):
            m.prism(pts, up(z-.6), up(z), "c6bba9", cap="6f8255")


def trellis(m, x0, x1, y0, y1, base, wells):
    """Dark slatted screens over the vent wells."""
    z = 60.9
    for a, b, za, zb, zc, zd in wells:
        plane(m, [(x0+.5, a, za), (x1-.5, a, zb), (x1-.5, b, zc), (x0+.5, b, zd)], "4a4743")
    n = round((y1-y0)/.65) if m.detail else round((y1-y0)/1.95)
    d = .26 if m.detail else .85
    for i in range(n+1):
        y = y0+(y1-y0)*i/n
        slab(m, x0, x1, y-d/2, y+d/2, z-.12, z, SLAT)
    for x in (x0+.6, (x0+x1)/2, x1-.6):
        slab(m, x-.1, x+.1, y0, y1, z-.4, z-.13, "54483e", bottom=True)
        for y in ((y0+.3, (y0*2+y1)/3, (y0+2*y1)/3, y1-.3) if m.detail else (y0+.3, y1-.3)):
            slab(m, x-.1, x+.1, y-.1, y+.1, base, z-.4, "54483e", top=False)


def shed(m, x0, x1, y0, y1, base, corners, tint, cap):
    """A room with a sloping top. Corner heights run counterclockwise from x0, y0."""
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        j = (i+1) % 4
        plane(m, [(*p[i], base), (*p[j], base), (*p[j], corners[j]), (*p[i], corners[i])], tint)
    plane(m, [(*a, z) for a, z in zip(p, corners)], cap)


def rooftop(m):
    trellis(m, -32.1, -22.3, 21.5, 34.3, 55.4,
            ((22, 25, 56.7, 57.45, 57.45, 56.6), (25, 32.7, 56.6, 57.45, 57.8, 56.3)))
    trellis(m, 7.9, 18.9, -2.2, 27, TOP, ((-1.7, 26.5) + (TOP+.08,)*4,))
    roof = metal("a9a7a0")
    # Elevator tower, with a low glazed corner to the northwest.
    shed(m, -13.4, -5.6, 5.6, 11.5, 56.9, (65.9, 65.85, 66.2, 66.4), RAW, roof)
    shed(m, -9.4, -5.6, 11.5, 14.6, 56.9, (66.4, 65.9, 65.9, 66.4), RAW, roof)
    shed(m, -13.2, -9.4, 11.5, 14.9, 56.9, (61.2, 65.0, 60.5, 60.2), RAW, glass("66757b"))
    # Stockton stair tower and its two sloping metal roofs.
    shed(m, -46.6, -40.1, 5.6, 9.3, FOOT, (59.4, 59.4, 61.95, 61.95), RAW, roof)
    shed(m, -46.5, UW, 2.4, 5.6, LOW, (48.7, 48.7, 51.9, 51.9), RAW, roof)
    side(m, (W, 5.8), (W, 3.6), FOOT, LOW+.05, RAW)
    side(m, (W, 3.55), (W+4.4, 3.55), FOOT, LOW, RAW)
    slab(m, UW, -39.9, 3.4, 5.7, 50, 58.05, UPPER, top=TOPDECK)
    # Bush Street stair, east stair.
    shed(m, -9.5, -5.5, 39.7, 45.6, 55, (60.6, 58.1, 58.1, 60.6), RAW, roof)
    shed(m, 23.4, 27.6, 1.6, 7.4, TOP, (63.3, 60.75, 60.75, 63.3), RAW, roof)
    shed(m, -5.5, -2.7, 39.5, 46.0, LOW, (51.8, 49.6, 49.6, 51.8), RAW, roof)
    if m.detail:
        wall = m.wall((-46.62, 9.3), (-46.62, 5.6))
        for z in (48.6, 51.6, 54.6, 57.4):
            wall.panel(1.85, up(z), 3.7, .14, RAWSHADE, .04)
        side(m, (-9, 5.55), (-7.6, 5.55), TOP, 60.2, "4d5150")
        side(m, (-11.9, 5.55), (-10.5, 5.55), TOP, 60.2, window("cba97b"))
        side(m, (26, 1.55), (27.1, 1.55), TOP, 60.1, "4d5150")
        slab(m, -8.9, -6.2, 4.3, 5.5, 60.8, 61, UPPER, bottom=True)
    for x, y, z, top in ((-26, -13.3, TOP, 62.2), (1.6, -13.3, TOP, 62.2), (26.6, -9.4, TOP, 62.2),
                         (-24, 6.8, 56.9, 61), (-6.8, 23.6, 57.5, 61.4), (-5, 7.9, TOP, 61.3)):
        m.column(x, y, up(z), .1, top-z, RAIL, 6 if m.detail else 3)
        m.column(x, y, up(top), .55, .22, metal("8c8d88"), 8 if m.detail else 4)
        m.light(x, y, up(top)-.1, 8, "ffd19a", True)


def exit_ramp(m):
    """The exit lane that crosses above the Stockton sidewalk to Bush Street."""
    road = 34.88
    outer = [(-53.1, N+.3), (-53.1, 3), (-52.7, -1.6), (-51.4, -5.4), (-49.4, -7.9), (W, -9)]
    m.cap([(W, N+.3)]+outer, up(road), "a39d92")
    for a, b in zip(outer, outer[1:]):
        side(m, a, b, road-1.15, road+.82, "c3b49f")
        w = m.wall(a, b)
        m.quad(w.pt(w.length, up(road), -.3), w.pt(0, up(road), -.3), w.pt(0, up(road+.82), -.3),
               w.pt(w.length, up(road+.82), -.3), "b3a591")
        m.quad(w.pt(0, up(road+.82), 0), w.pt(w.length, up(road+.82), 0), w.pt(w.length, up(road+.82), -.3),
               w.pt(0, up(road+.82), -.3), "d5c8b4")
        m.wire(w.pt(0, up(road+1.05), -.15), w.pt(w.length, up(road+1.05), -.15), .05, "2b2d30")
    slab(m, -47.75, -47.45, 5, N+.3, road, road+.75, "c3b49f")
    m.cap([(W, N+.3)]+outer, up(road-1.15), "7e766b")
    for y in (6, 16, 26, 36):
        slab(m, -51.6, -50.5, y-.45, y+.45, FOOT, road-1.1, GRANITE, top=False)
    if m.detail:
        for i in range(9):                       # round wall lamps along the kerb
            y = 7+i*4.6
            plane(m, [(-52.78, y-.2, road+.25), (-52.78, y+.2, road+.25),
                      (-52.78, y+.2, road+.62), (-52.78, y-.2, road+.62)][::-1], lit("ffe0b0") if i % 2 else metal("c9c8c2"))


def sign(m):
    """The box sign at Sutter and Stockton, left blank."""
    slab(m, -48.9, -47.0, -35.4, -33.5, 35.2, 39.35, "2c3137", bottom=True)
    slab(m, -47.4, -46.6, -33.6, -32.7, 37.7, 37.95, RAIL, bottom=True)


def build(m):
    cores(m)
    sutter(m)
    stockton_low(m)
    bush_wing(m)
    bush_east(m)
    upper(m)
    low_roof(m)
    decks(m)
    rooftop(m)
    exit_ramp(m)
    sign(m)
