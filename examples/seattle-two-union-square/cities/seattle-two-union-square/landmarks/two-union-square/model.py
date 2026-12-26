"""Two Union Square, 601 Union Street, Seattle. Local metres, see source.json.

+X runs along the block towards the freeway, +Y faces Union Street and -Y the
terrace towards One Union Square. Zero is the Union Street grade.
A sharp glass body carries three shallow, banded bays that stop below its crown.
"""
from math import hypot, sqrt
from art import glass, metal, pavers, warm, window

CROWN, TOP, PITCH = 210.4, 198.8, 3.66
FLOORS, BAND = 53, 2.2
SHORT = 3                       # storeys the southwest bay stops below the others
LOBBY = TOP-(FLOORS-1)*PITCH-BAND


def freeway(y, r=48.67):
    """The long curved end wall."""
    return -17.19+sqrt(r*r-(y-13.19)**2)


SOUTH, NORTH, WEST = -20.1, 13.9, -24.
EAST = [(freeway(y), y) for y in (SOUTH, -16.6, -12.8, -8.8, -4.5, 0, 4.6, 9.2, NORTH)]
BODY = [(WEST, SOUTH)] + EAST + [(WEST, NORTH)]
# Bay fronts, each walked with the outside on the right.
UNION = [(29.7, 17.9), (22, 17.75), (15, 17.77), (8, 18.17), (2, 18.68), (-3.5, 18.87),
         (-9, 18.6), (-14, 18.07), (-19.5, 17.05)]
TERRACE = [(-19, -23.6), (-13.8, -24.53), (-8.4, -25.03), (-3.2, -25.2), (2.2, -24.95),
           (7.6, -24.38), (13.4, -23.05)]
SOUTHWEST = [(-26.1, 6.9), (-26.98, 2.7), (-27.36, -2.6), (-27.12, -7.4), (-26.05, -13.9)]
BAYS = [(UNION, [(29.7, NORTH)], [(-19.5, NORTH)], 0, .41, (7, 47), .95),
        (TERRACE, [(-19, SOUTH)], [(13.4, SOUTH)], 0, .37, (7, 47), .95),
        (SOUTHWEST, [(WEST, 6.9)], [(WEST, -13.9)], SHORT, .36, (0, 0), .4)]

PLACE = dict(name="Two Union Square", at=[-122.332086931, 47.610437118], angle=31.5,
             group="building", view=[0, 0, 112, 16.75, 58, 212], detail=45,
             replace=[[(-24, -20.1), (-19, -20.1), (-19, -23.6), (-8.4, -25.03), (2.2, -24.95),
                       (13.4, -23.05), (13.4, -20.1), (18.2, -20.1), (26.3, -8.8), (29.7, 0),
                       (31.4, 13.9), (29.7, 17.9), (-3.5, 18.87), (-19.5, 17.05), (-19.5, 13.9),
                       (-24, 13.9), (-24, 6.9), (-26.1, 6.9), (-27.36, -2.6), (-26.05, -13.9),
                       (-24, -13.9)]],
             lot=dict(surface="plaza",
                      ground=[(-25, -21.1), (-20, -24.5), (-8.4, -26.1), (2.4, -26), (14.4, -24),
                              (19, -20.7), (27.4, -8.9), (30.8, 0), (32.4, 14), (30.3, 18.4),
                              (-3.5, 19.35), (-20.2, 17.5), (-25, 14.9), (-28.4, -2.6),
                              (-27, -14.6)]))

SKY = glass("567386")
DARK = glass("303f4a")
SHADE = glass("202a32")
WHITE = "c9cccb"
GREY = "93a0a7"          # spandrels seen through the end wall glass
MULLION = metal("8397a3")
COPPER = metal("bd8061")
DRUM = "d3d5d0"
DECK = "a4a7a5"
ROOF = "d0d1cb"


def shift(path, out):
    """Offset an open path to its right, mitred at the joints."""
    if not out:
        return path
    n = []
    for (a, b), (c, d) in zip(path, path[1:]):
        k = hypot(c-a, d-b)
        n.append(((d-b)/k, (a-c)/k))
    res = []
    for i, (x, y) in enumerate(path):
        p, q = n[max(i-1, 0)], n[min(i, len(n)-1)]
        k = 1+p[0]*q[0]+p[1]*q[1]
        res.append((x+out*(p[0]+q[0])/k, y+out*(p[1]+q[1])/k))
    return res


def length(path):
    return sum(hypot(c-a, d-b) for (a, b), (c, d) in zip(path, path[1:]))


def part(path, s0, s1):
    """The stretch of a path between two distances."""
    res, s = [], 0
    for (a, b), (c, d) in zip(path, path[1:]):
        k = hypot(c-a, d-b)
        lo, hi = max(s0, s), min(s1, s+k)
        if hi-lo > .01:
            at = lambda t: (a+(c-a)*(t-s)/k, b+(d-b)*(t-s)/k)
            res += ([at(lo)] if not res else [])+[at(hi)]
        s += k
    return res


def strip(m, path, z, top, tint, out=0., ledge=False):
    p = shift(path, out)
    for a, b in zip(p, p[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    if ledge:
        q = shift(path, 0)
        for a, b, c, d in zip(p, p[1:], q[1:], q):
            m.quad((*d, z), (*c, z), (*b, z), (*a, z), tint)
            m.quad((*a, top), (*b, top), (*c, top), (*d, top), tint)


def upright(m, path, s, width, z, top, tint, out):
    strip(m, part(path, s-width/2, s+width/2), z, top, tint, out)


def mullions(m, path, step, z, top, tint, out=.05, width=.09):
    n = round(length(path)/step)
    for i in range(1, n):
        upright(m, path, length(path)*i/n, width, z, top, tint, out)


def rooms(m, path, seed, first, last, share):
    """Occupied rooms, the same ones near and far. Two to a facet."""
    for f in range(first, last):
        z = TOP-f*PITCH-PITCH+.12
        busy = (f*7+seed*5) % 11 < 4
        for i, (a, b) in enumerate(zip(path, path[1:])):
            for j in (0, 1):
                h = (f*f*31+f*(17+seed*6)+(2*i+j)*(43+f*3)+seed*59) % 101
                if h >= share*(2.3 if busy else .5):
                    continue
                w = m.wall(a, b)
                w.panel(w.length*(.27+.46*j), z, w.length*.36, PITCH-BAND-.24,
                        warm("a58a63") if h % 3 else window("8d9890"), .1)


def bay(m, index, front, start, end, drop, slot, span, gap):
    top = TOP-drop*PITCH
    size = length(front)
    strip(m, front, 0, top, DARK)
    for side in (start+front[:1], front[-1:]+end):
        strip(m, side, 0, top, SHADE)
    m.cap(start+front+end, top, DECK)
    cut = size*slot
    for f in range(drop, FLOORS):
        z = TOP-f*PITCH
        pieces = ([part(front, 0, cut-gap/2), part(front, cut+gap/2, size)]
                  if span[0] <= f < span[1] else [front])
        for p in pieces:
            strip(m, p, z-BAND, z, WHITE, .2, m.detail)
        if m.detail:
            for side in (start+front[:1], front[-1:]+end):
                strip(m, side, z-BAND, z, "3b464d", .05)
    if span[1] == 0:            # a hairline slot, laid over the bands
        upright(m, front, cut, gap, LOBBY, top, DARK, .23)
    rooms(m, front, index, drop, FLOORS-1, 9)
    if m.detail:
        mullions(m, front, 1.55, LOBBY-.2, top, MULLION)
        mullions(m, front, 4.65, .3, LOBBY, WHITE, .12, .55)


def body(m):
    for a, b in ((BODY[-1], BODY[0]), (BODY[0], EAST[0]), (EAST[-1], BODY[-1])):
        strip(m, [a, b], 0, CROWN, SKY)
    strip(m, EAST, 0, CROWN, SKY)
    m.cap(BODY, CROWN, DECK)
    size = length(EAST)
    # Pale bands wrap the foot. Above, muted ones sit behind the glass, broken
    # by a clear corner and one clear slot.
    for f in range(43, FLOORS):
        z = TOP-f*PITCH
        strip(m, EAST, z-BAND, z, WHITE, .2, m.detail)
    for f in range(7, 43):
        z = TOP-f*PITCH
        for s0, s1 in ((.13, .5), (.55, .985)):
            strip(m, part(EAST, size*s0, size*s1), z-BAND, z, GREY, .07)
    rooms(m, EAST, 3, 7, FLOORS-1, 9)
    # Copper lattice, one line every fourth storey.
    ring = BODY+BODY[:1]
    faces = [ring[:2], EAST, [EAST[-1], BODY[-1]], [BODY[-1], BODY[0]]]
    levels = [CROWN-.5]+[194.45-4*PITCH*i for i in range(13)]
    for i, z in enumerate(levels):
        strip(m, EAST, z, z+.3, COPPER, .24)
        if m.detail or i < 2:
            for p in (faces[0], faces[2], faces[3]):
                strip(m, p, z, z+.3, COPPER, .1)
    for t in (.012, .26, .505, .75, .988):
        upright(m, EAST, size*t, .3, 0, CROWN, COPPER, .26)
    for p, low, at in ((faces[0], TOP, (11, 22, 33)), (faces[2], TOP, (11, 24, 37, 48)),
                       (faces[3], TOP-SHORT*PITCH, (8.5, 25.5))):
        k = length(p)
        for s in at:
            upright(m, p, s, .3, low, CROWN, COPPER, .12)
        for s in (.16, k-.16):
            upright(m, p, s, .3, 0, CROWN, COPPER, .12)
        if m.detail:
            mullions(m, p, 1.55, low, CROWN, MULLION)
            for j in range(1, 6 if low == TOP else 12):
                z = low+j*PITCH/2
                if z < CROWN-.6:
                    strip(m, p, z, z+.08, MULLION, .06)
    if m.detail:
        mullions(m, EAST, 1.55, 0, CROWN, MULLION, .1)
        for f in range(-6, 14):
            z = TOP-f*PITCH/2
            strip(m, EAST, z, z+.08, MULLION, .11)
        mullions(m, EAST, 4.65, .3, LOBBY, WHITE, .14, .55)


def slope(x):
    return 220.4+(x+10.6)*.0878


def slab(m, x, y, w, d, tint, up=.07):
    """A flat patch on the sloping plant roof."""
    m.quad(*[(a, b, slope(a)+up) for a, b in ((x-w/2, y-d/2), (x+w/2, y-d/2),
                                              (x+w/2, y+d/2), (x-w/2, y+d/2))], tint)


def crown(m):
    # Low drum around the west end.
    drum = [(-9, 8.4), (-12.7, 8.2), (-15.7, 6.6), (-17.9, 3.8), (-19.4, .5), (-19.95, -3.3),
            (-19.1, -6.9), (-17.3, -10.1), (-14.9, -12.8), (-11.8, -14.6), (-7.8, -15.8),
            (-3, -16.4), (5, -15.9)]
    strip(m, drum, CROWN, 216.4, DRUM)
    m.cap(drum, 216.05, ROOF)
    if m.detail:
        strip(m, shift(drum, -.35)[::-1], 216.05, 216.4, DRUM)
        for p, q, r, s in zip(shift(drum, 0), drum[1:], shift(drum, -.35)[1:], shift(drum, -.35)):
            m.quad((*p, 216.4), (*q, 216.4), (*r, 216.4), (*s, 216.4), DRUM)
    # Plant block, its roof rising to a curved crest towards the freeway.
    end = [(freeway(y, 44.2), y) for y in (-17.8, -13, -7, -.5, 6, 11.7)]
    ring = [(-10.6, -12.6)]+end+[(-10.6, 5.7)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*a, CROWN), (*b, CROWN), (*b, slope(b[0])), (*a, slope(a[0])), DRUM)
    for a, b in zip(ring[1:], ring[2:]):
        m.tri(*[(*p, slope(p[0])) for p in (ring[0], a, b)], ROOF)
    # Open wells, drawn as dark recesses.
    for x, y, w, d in ((1, 3, 4, 3.8), (-2.1, -2.8, 1.9, 7.8), (1.6, -5.8, 5.5, 1.9),
                       (10, .4, 2, 9.4)):
        slab(m, x, y, w, d, "3f474c")
        if m.detail:
            for i in range(1, 4):
                if w > d:
                    slab(m, x-w/2+w*i/4, y, .16, d, "8d9494", .1)
                else:
                    slab(m, x, y-d/2+d*i/4, w, .16, "8d9494", .1)
    for x, y in ((16.5, 3.4), (16.5, -.6), (20.6, 5.2), (20.6, 1.2)):
        slab(m, x, y, 1.7, 1.9, "9c9079")
    if m.detail:
        path = [(x, y, slope(x)+.9) for x, y in shift(ring[1:-1], -.8)]
        for a, b in zip(path, path[1:]):
            m.wire(a, b, .05, MULLION)
        for a in path:
            m.wire((a[0], a[1], a[2]-.9), a, .05, MULLION)


def turret(m):
    """Half round lookout under the flagpole, over the southwest bay."""
    y = -3.1
    nose = [(WEST, y+2.4), (-25.5, y+2.05), (-26.5, y+.95), (-26.5, y-.95), (-25.5, y-2.05),
            (WEST, y-2.4)]
    strip(m, nose, 195.8, CROWN, SHADE)
    for a, b in zip(nose[1:], nose[2:]):
        m.tri((*nose[0], 195.8), (*b, 195.8), (*a, 195.8), WHITE)
    for z, h in ((195.8, 1.35), (199.6, .5), (201.8, .5), (204, .5), (206.2, .5), (208.4, .5)):
        strip(m, nose, z, z+h, WHITE, .1, m.detail)
    ring = nose+[(-18.5, y-2.4), (-18.5, y+2.4)]
    m.prism(ring, CROWN, 213.6, DRUM)
    m.column(-23.8, y, 213.6, .55, .5, DRUM, 8)
    m.column(-23.8, y, 214.1, .2 if m.detail else .36, 26.6, metal("dadcda"), 6, .1 if m.detail else .28)
    if m.detail:
        m.column(-23.8, y, 240.7, .2, .25, COPPER, 6, .05)
    # A plain flag, streaming east.
    x, w, z, h = -23.65, 5.7, 236.8, 3.5
    bars = 7 if m.detail else 3
    fold = [(x+w*t, y+s) for t, s in ((0, 0), (.35, .35), (.7, -.15), (1, .2))]
    for i in range(bars):
        a, b = z+h*i/bars, z+h*(i+1)/bars
        tint = "eeeae2" if i % 2 else "b5383f"
        strip(m, fold, a, b, tint)
        strip(m, fold[::-1], a, b, tint)
    for o, p in ((.03, fold[:2]), (.03, fold[1::-1])):
        strip(m, p, z+h*.48, z+h, "35466f", o)


def street(m):
    m.cap([tuple(p) for p in PLACE["lot"]["ground"]], .05, pavers("aaa69d"))
    # Occupied lobby panes on the Union Street side, dark glass elsewhere.
    for i in (2, 3, 4):
        w = m.wall(UNION[i], UNION[i+1])
        for t in (.27, .73):
            w.panel(w.length*t, .4, w.length*.36, 4.2, warm("ad956f"), .09)
    x, y = UNION[4]
    m.light(x, y+1.5, 3.2, 9, "ffcf94")


def build(m):
    street(m)
    body(m)
    for i, b in enumerate(BAYS):
        bay(m, i, *b)
    crown(m)
    turret(m)
