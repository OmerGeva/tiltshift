"""180 Montgomery Street, a 25-storey concrete office tower of 1978-79.

Metres in the street grid. +X runs east along Bush Street, +Y north to Bush.
Montgomery Street is on the west. See source.json for measured dimensions.
"""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="180 Montgomery Street", at=[-122.4020462, 37.7907707], angle=9.05,
             group="building", order=84, detail=54,
             view=[0, 0, 52, 17.85, 52, 158],
             replace=[[[-17.1, -17.6], [17.1, -17.6], [17.1, 17.6], [-17.1, 17.6]]])

X, Y = 17.3, 17.8                   # faces of the piers
SILL, FLOOR, FLOORS = 9.6, 4.11, 23
OPEN = 1.95                         # clear height of each window strip
BASE = 6.9                          # underside of the lowest spandrel
DECK, TOP = 103.8, 104.7
HOUSE = 109.65
FOOT = -2                           # walls continue below the sloping street

STONE, PIER, SHADE = "c4bbaa", "cdc4b3", "978e80"
JOINT, WHITE = "6f685e", "e2dfd6"
PANE, SHOP = glass("36404a"), glass("29323a")
BRONZE = metal("4a4540")
ROOF, GRAVEL, PLANT = "cfcac0", "bdb8ae", metal("9aa1a3")

# Pier centres and widths along each wall, walking counterclockwise.
LONG = [(.8, 1.6), (10.0, 1.5), (17.8, 1.5), (25.6, 1.5), (34.8, 1.6)]    # west and east
NORTH = [(.8, 1.6), (10.45, 1.6), (24.15, 1.6), (33.8, 1.6)]
SOUTH = [(22.9, 2.4), (33.8, 1.6)]  # the rest of this side is a blank wall


def strip(w, a, b, lo, hi, paint, out):
    w.panel((a+b)/2, lo, b-a, hi-lo, paint, out)


def ledge(w, a, b, z, back, front, paint, up=True):
    p = [w.pt(a, z, front), w.pt(b, z, front), w.pt(b, z, back), w.pt(a, z, back)]
    w.model.quad(*(p if up else p[::-1]), paint)


def pier(w, s, width, lo, hi):
    """Full-height concrete pier with the two open joints beside it."""
    a, b, m = s-width/2, s+width/2, w.model
    strip(w, a, b, lo, hi, PIER, 0)
    for t, back, front in ((a, -.65, 0), (b, 0, -.65)):
        m.quad(w.pt(t, lo, back), w.pt(t, lo, front), w.pt(t, hi, front), w.pt(t, hi, back), PIER)
    if m.detail:
        for t in (a+.32, b-.32):
            strip(w, t-.05, t+.05, BASE, hi-.9, JOINT, .025)


def room(side, bay, floor, unit):
    """The same scattered offices are occupied at both scales."""
    return (side*41 + bay*67 + floor*59 + unit*31 + floor*floor*7 + bay*floor*13) % 29 < 4


def bay(w, side, n, a, b):
    m = w.model
    strip(w, a, b, BASE, TOP-1, PANE, -.6)
    count = round((b-a)/1.45)
    step = (b-a)/count
    if m.detail:
        # One mullion runs behind all the spandrels.
        for i in range(1, count):
            strip(w, a+i*step-.045, a+i*step+.045, SILL, TOP-1.5, BRONZE, -.5)
    lo = BASE
    for f in range(FLOORS+1):
        sill = SILL + f*FLOOR
        hi = sill if f < FLOORS else TOP
        strip(w, a, b, lo, hi, STONE, -.07)
        if f < FLOORS:
            ledge(w, a, b, hi, -.6, -.07, STONE)
        if m.detail:
            ledge(w, a, b, lo, -.6, -.07, SHADE, False)
        if f < FLOORS:
            for unit in range(0, count, 2):
                if room(side, n, f, unit//2):
                    end = min(count, unit+2)
                    tint = ("8b7a5f", "7f786c", "7a6d59")[(f+n+unit) % 3]
                    strip(w, a+unit*step+.09, a+end*step-.09, sill+.1, sill+OPEN-.1, window(tint), -.55)
        lo = sill + OPEN


def canopy(w, a, b):
    """White tapered hood below the first spandrel of each street bay."""
    m = w.model
    path = [(-.07, BASE+.55), (1.05, BASE-.05), (1.05, BASE-.4), (.75, BASE-.62), (-.9, BASE-.62)]
    for (o, z), (p, y) in zip(path, path[1:]):
        m.quad(w.pt(a, y, p), w.pt(b, y, p), w.pt(b, z, o), w.pt(a, z, o), WHITE)
    for s, turn in ((a, 1), (b, -1)):
        p = [w.pt(s, z, o) for o, z in path][::turn]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], WHITE)


def shop(w, a, b, entry=False):
    m = w.model
    strip(w, a, b, FOOT, BASE, SHOP, -.9)
    canopy(w, a+.12, b-.12)
    if entry:
        c = (a+b)/2
        strip(w, c-2.4, c+2.4, .3, 4.7, warm("8d7a60"), -.84)
    if m.detail:
        count = max(3, round((b-a)/2.2))
        for i in range(1, count):
            s = a+(b-a)*i/count
            strip(w, s-.06, s+.06, FOOT, BASE, BRONZE, -.78)
        strip(w, a, b, 4.75, 4.93, BRONZE, -.75)
        strip(w, a, b, FOOT, .55, SHADE, -.72)


def screen(m, x0, y0, x1, y1, lo, hi, floor, wall, deck, t=.3):
    """Open-topped roof enclosure, with its floor visible from above."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(outer, lo, outer, hi, wall)
    m.sides(inner[::-1], floor, inner[::-1], hi, wall)
    m.cap(outer, hi, wall, [inner[::-1]])
    m.cap(inner, floor, deck)


def rooftop(m):
    rim = rectangle(0, 0, 2*X, 2*Y)
    inside = rectangle(0, 0, 2*X-2.8, 2*Y-2.8)
    m.cap(rim, TOP, PIER, [inside[::-1]])
    m.sides(inside[::-1], DECK, inside[::-1], TOP, STONE)
    m.cap(inside, DECK, ROOF)
    # Service core on the south side stands just above the parapet.
    m.box(-6.25, -Y-.25, FOOT, 21.3, 2.5, 105.9-FOOT, STONE, bottom=False)

    # Plant house: solid southwest roof and three sunken equipment courts.
    screen(m, -7.2, -11.4, 7.2, 11.4, DECK, HOUSE, 108.05, STONE, GRAVEL)
    m.box(-1.95, -5.35, 108.05, 9.9, 11.5, 1.5, STONE, top=ROOF, bottom=False)
    m.box(3.05, 6.2, 108.05, .3, 9.8, 1.5, STONE, bottom=False)
    m.box(5.0, 2.65, 108.05, 3.6, 2.9, .5, PLANT, bottom=False)
    m.box(5.0, 7.6, 108.05, 3.4, 5.2, .25, "596067", bottom=False)
    m.box(-1.3, 2.9, 108.05, 1.9, 2.4, 1.45, PLANT, bottom=False)
    # Louvred enclosures east of the house and one small unit to the west.
    for y, d in ((-9.2, 4.4), (-1.6, 5.3)):
        screen(m, 7.2, y-d/2, 11.6, y+d/2, DECK, 106.4, 104.6, PLANT, "596067", .25)
    m.box(-8.2, -4.1, DECK, 1.9, 2.3, 3.0, PLANT, bottom=False)
    m.beam((2.1, .5, 109.5), (2.1, .5, 120.4), .13, metal("c9cccd"), 4, .07)
    # Window-washing rig parked behind the south parapet.
    m.box(1.9, -13.4, DECK+.75, 11.6, .55, .55, PLANT)
    if m.detail:
        for x in (-3.2, 7.0):
            m.box(x, -13.4, DECK, .5, 1.5, .75, PLANT, bottom=False)
            m.beam((x, -13.4, 105.1), (x-1.9, -16.9, 107), .13, PLANT, 4)
        for inset in (2.1, 2.7):
            ring, gap = (rectangle(0, 0, 2*(X-k), 2*(Y-k)) for k in (inset, inset+.14))
            m.cap(ring, DECK+.06, "77736b", [gap[::-1]])
        for i in range(5):
            m.box(5.0, 5.5+i*1.05, 108.3, 3.2, .22, .35, PLANT, bottom=False)
        for y in (-10.2, -9.2, -8.2, -3.1, -1.6, -.1):
            m.box(9.4, y, 105.7, 3.8, .28, .3, PLANT)


def build(m):
    corners = rectangle(0, 0, 2*X, 2*Y)
    south, east, north, west = m.walls(corners)
    pier(south, .5, 1.0, FOOT, TOP)
    for side, (w, piers) in enumerate(((west, LONG), (north, NORTH), (east, LONG), (south, SOUTH))):
        for s, width in piers:
            pier(w, s, width, FOOT, TOP)
        for n, ((s, u), (t, v)) in enumerate(zip(piers, piers[1:])):
            a, b = s+u/2, t-v/2
            bay(w, side, n, a, b)
            if side < 2:
                shop(w, a, b, side == 0 and n == 2)
            else:
                strip(w, a, b, FOOT, BASE, STONE, -.3)
    rooftop(m)

    # Low link beside 225 Bush, then the raised terrace behind the tower.
    m.box(20.25, -3.0, FOOT, 5.8, 21.6, 9.55-FOOT, STONE, top=GRAVEL, bottom=False)
    m.box(20.25, 11.3, FOOT, 5.8, 7.0, 4.6-FOOT, STONE, top=GRAVEL, bottom=False)
    m.box(14.1, -23.35, FOOT, 18.2, 8.9, 5.5-FOOT, STONE, top=GRAVEL, bottom=False)
    # Service gate in the narrow gap on Montgomery Street.
    m.box(-15.6, -20.0, FOOT, 1.5, 1.0, 4.4-FOOT, STONE, bottom=False)
    if m.detail:
        m.box(-16.37, -20.0, .0, .06, .8, 3.2, BRONZE)
        for x0, x1, y0, y1, z in ((17.4, 23.1, -13.75, 7.75, 9.55), (5.1, 23.1, -27.7, -19.0, 5.5)):
            m.box((x0+x1)/2, y0+.12, z, x1-x0, .24, .8, PIER, bottom=False)
            m.box(x1-.12, (y0+y1)/2+.12, z, .24, y1-y0-.24, .8, PIER, bottom=False)
