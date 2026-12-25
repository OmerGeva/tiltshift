"""Old Masonic Temple at 9th and F, joined to its 2001 addition by a glass atrium.

Local metres. The temple fills the south end of the plot, the entrance pavilion
and glass-topped office wing step north along 9th Street.
"""
from math import cos, pi, sin
from art import ashlar, brick, curtain, glass, metal, pavers, rectangle, window

PLACE = dict(
    name="Old Masonic Temple",
    at=[-77.0243479, 38.8977153],
    angle=0,
    group="landmark",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1, -4, 13, 18.75, 57, -42],
)

BROWN = ashlar("b07a66")      # Connecticut brownstone
BUFF = "d6c49c"               # freestone dressings
BUFF_WALL = ashlar("d0be96")
GRANITE = ashlar("ddd6c8")
LIME = ashlar("e3d9c5")       # addition
LEDGE = "d3c7b0"
TAN = brick("b99a72")
OLD_BRICK = brick("8d5546")
FRAME = metal("c3d2cf")
DARK = metal("4c4540")
PANE = glass("4d6672")
SHOP = glass("35393b")
ROOMS = window("5c7480")
CURTAIN = curtain("6f9bae")
SKYLIGHT = glass("5c8288")
WHITE = "e9e7e1"
GRAVEL = "c5b69b"

WEST, EAST, SOUTH, NORTH = -20.12, 19.85, -24.75, -9.0
TOP = 24.2
# Addition floor levels. The first five follow the temple.
FLOORS = (0, 5.3, 9.5, 13.7, 18.3, 23, 26.4, 29.8, 33.2)
ROOF = 36.3
CURVE = [(-11.5, -6), (-9, -3.5), (-6, -1.5), (-3, .5), (0, 1.8),
         (3.5, 2.7), (7, 3.2), (10.4, 3.3)]


def pane(i, j, side):
    """The same few occupied rooms at both levels of detail."""
    return ROOMS if ((i*37 + j*101 + side*53 + 11) * 2654435761 >> 13) % 100 < 24 else PANE


def slab(w, s, z, width, h, out, tint, back=0, top=True):
    """A projecting block without the face against the wall."""
    a, b = s-width/2, s+width/2
    q, p = w.model.quad, w.pt
    q(p(a, z, out), p(b, z, out), p(b, z+h, out), p(a, z+h, out), tint)
    q(p(a, z, back), p(a, z, out), p(a, z+h, out), p(a, z+h, back), tint)
    q(p(b, z, out), p(b, z, back), p(b, z+h, back), p(b, z+h, out), tint)
    q(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), tint)
    if top:
        q(p(a, z+h, out), p(b, z+h, out), p(b, z+h, back), p(a, z+h, back), tint)


def hood(w, s, z, width, rise, out, tint, curved):
    """Triangular or segmental pediment, solid, with its sloping top."""
    n = 6 if curved else 2
    crown = [(s-width/2+width*i/n, z+rise*(sin(pi*i/n)**.8 if curved else (0, 1, 0)[i]))
             for i in range(n+1)]
    for (a, za), (b, zb) in zip(crown, crown[1:]):
        w.model.tri(w.pt(s, z, out), w.pt(b, zb, out), w.pt(a, za, out), tint)
        w.model.quad(w.pt(a, za, out), w.pt(b, zb, out), w.pt(b, zb, 0), w.pt(a, za, 0), tint)


def temple_window(m, w, s, floor, i, side, base):
    z, width, h = ((6.15, 1.5, 4.5), (14.55, 1.35, 2.6), (18.95, 1.35, 2.35))[floor]
    paint = pane(i, floor, side)
    if not m.detail:
        w.panel(s, z-.3, width+.8, h+.9, BUFF, base+.08)
        w.panel(s, z, width, h, paint, base+.17)
        slab(w, s, z+h+.6, width+1.2, .42, base+.5, BUFF, base)
        return
    slab(w, s, z-.3, width+.85, h+.95, base+.2, BUFF, base, top=False)
    w.panel(s, z, width, h, paint, base+.25)
    w.panel(s, z, .09, h, BUFF, base+.3)
    w.panel(s, z+h*.52, width, .09, BUFF, base+.3)
    slab(w, s, z-.38, width+1.05, .2, base+.38, BUFF, base)
    head = z+h+.5
    if floor == 0:
        slab(w, s, head-.35, .5, .6, base+.42, BUFF, base)
        for j in (-1, 1):
            slab(w, s+j*(width/2+.28), head-.6, .24, .85, base+.42, BUFF, base)
        slab(w, s, head+.25, width+1.35, .2, base+.62, BUFF, base)
        hood(w, s, head+.45, width+1.35, .75, base+.62, BUFF, i in ((1, 3, 4, 6) if side == 0 else (1,)))
    elif floor == 1:
        slab(w, s, head, width+1.2, .18, base+.52, BUFF, base)
        hood(w, s, head+.18, width+1.2, .72, base+.52, BUFF, True)
    else:
        slab(w, s, head, width+1.2, .28, base+.52, BUFF, base)
        slab(w, s, head+.28, .5, .38, base+.42, BUFF, base)


def temple_front(m, w, count, side):
    edge = 1.8
    bay = (w.length-2*edge)/count
    centres = [edge+bay*(i+.5) for i in range(count)]
    # Granite shop storey, dark openings and awnings between broad piers.
    for i, s in enumerate(centres):
        arched = side == 0 and i in (1, 6)
        if arched:
            w.arch(s, 0, 2.1, 4.35, SHOP, .1, 6)
            if m.detail:
                for j in (-1, 1):
                    x, y = w.xy(s+j*1.65, .5)
                    m.column(x, y, 0, .34, 4.7, GRANITE, 8, upper=.29, cap=False)
                    slab(w, s+j*1.65, 4.7, .95, .5, .95, GRANITE)
                    slab(w, s+j*1.65, 5.75, .6, .8, .6, BROWN)
                slab(w, s, 4.1, 2.4, .16, 1.5, DARK)
            else:
                slab(w, s, 4.1, 2.4, .2, 1.5, DARK)
        else:
            w.panel(s, .1, bay-1.15, 4.2, SHOP, .1)
            a, b = s-bay/2+.6, s+bay/2-.6
            m.quad(w.pt(a, 3.2, 1.25), w.pt(b, 3.2, 1.25), w.pt(b, 4.35, .16), w.pt(a, 4.35, .16), "343638")
            if m.detail:
                for j in (-1, 0, 1):
                    w.panel(s+j*(bay-1.15)/3.1, .15, .12, 3.3, metal("7a5236"), .16)
                w.panel(s-.55*(1 if i % 2 else -1), .7, .95, 1.9, window("9a8465"), .14)
    # Entablature over the shops and the incised band above the great hall.
    slab(w, w.length/2, 4.95, w.length+.5, .25, .22, GRANITE)
    slab(w, w.length/2, 5.2, w.length+.9, .4, .45, LEDGE)
    # Corner piers and, on F Street, the central pair carried forward.
    for s in (edge/2, w.length-edge/2):
        slab(w, s, 5.6, edge, 16.7, .3, BUFF_WALL, top=False)
        if m.detail:
            slab(w, s, 21.35, edge+.2, .75, .46, BUFF)
            slab(w, s, 12.85, edge+.1, .16, .42, BUFF)
    forward = 0
    if side == 0:
        forward = .42
        slab(w, w.length/2, 5.6, bay*2, 16.7, forward, BUFF_WALL, top=False)
    for a, b, out in ([(edge, centres[2]+bay/2, 0), (centres[3]-bay/2, centres[4]+bay/2, forward),
                       (centres[5]-bay/2, w.length-edge, 0)] if side == 0 else [(edge, w.length-edge, 0)]):
        s, width = (a+b)/2, b-a
        slab(w, s, 12.95, width, 1.05, out+.13, BUFF, out)
        if m.detail:
            w.panel(s, 10.35, width, .65, BUFF, out+.05)
            w.panel(s, 16.95, width, .55, BUFF, out+.05)
            slab(w, s, 12.85, width, .16, out+.3, BUFF, out)
            slab(w, s, 14, width, .14, out+.26, BUFF, out)
            slab(w, s, 18.45, width, .14, out+.18, BUFF, out)
    if m.detail:
        for i in range(count):
            # Shallow recessed tablets of the band, without lettering.
            for j in (-1, 1):
                out = forward if side == 0 and i in (3, 4) else 0
                w.panel(centres[i]+j*bay*.25, 13.25, bay*.36, .48, "b7a57d", out+.17)
    for i, s in enumerate(centres):
        for floor in range(3):
            temple_window(m, w, s, floor, i, side, forward if side == 0 and i in (3, 4) else 0)
    if side == 0:
        # Plain tablet where the building has a carved relief.
        slab(w, w.length/2, 19.1, 1.45, 2.3, forward+.18, BROWN, forward)
    # Bracketed frieze, one pair of consoles on every pier.
    slab(w, w.length/2, 22.2, w.length+.7, .28, .5, BUFF)
    w.panel(w.length/2, 22.45, w.length, .95, BUFF, .32 if side else .44)
    if m.detail:
        marks = [.35, 1.3, w.length-1.3, w.length-.35]
        for i in range(count+1):
            marks += [edge+bay*i+(d if 0 < i < count else d*(1 if (i == 0) == (d > 0) else 0))
                      for d in (-.42, .42) if 0 < i < count]
        for s in centres:
            marks += [s-.42, s+.42]
        for s in marks:
            slab(w, s, 22.48, .27, .95, .82, BUFF, top=False)


def temple(m):
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    south, east, north, west = m.walls(ring)
    for w, upper in ((south, BROWN), (east, BROWN), (north, OLD_BRICK), (west, OLD_BRICK)):
        street = w in (south, east)
        z = 5.2 if street else -2
        if street:
            m.quad(w.pt(0, -2), w.pt(w.length, -2), w.pt(w.length, z), w.pt(0, z), GRANITE)
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, 23.4), w.pt(0, 23.4), upper)
    temple_front(m, south, 8, 0)
    temple_front(m, east, 3, 1)
    # Close the corner where the two street piers meet.
    m.box(EAST+.15, SOUTH-.15, 5.6, .3, .3, 16.7, BUFF_WALL, top=False, bottom=False)
    m.box(EAST+.16, SOUTH-.22, 22.45, .32, .44, .95, BUFF, top=False)
    if m.detail:
        m.box(EAST+.23, SOUTH-.23, 21.35, .46, .46, .75, BUFF)
    # Deep cornice on the two streets, square with the surveyed roof line.
    x0, x1, y0, y1 = -20.5, 20.9, -25.8, -8.5
    m.box((x0+x1)/2-.12, (y0+NORTH)/2+.1, 23.35, x1-x0-.6, NORTH-y0-.35, .38, BUFF, top=False)
    m.box((x0+x1)/2, (y0+NORTH)/2, 23.73, x1-x0, NORTH-y0, .47, BUFF, top="e4e2dc")
    m.box(19.95, -8.75, 23.73, 1.9, .5, .47, BUFF, top="e4e2dc")
    if m.detail:
        m.box((x0+EAST)/2-.3, NORTH-.15, TOP, 38.4, .3, .35, WHITE, bottom=False)
        m.box(18.4, -17.2, TOP, .3, 15.8, .16, WHITE, bottom=False)
        m.column(-15.4, -12.2, TOP, .75, .9, metal("d5d7d5"), 10)


def grid(m, w, z, top, columns, levels, out=.1, bar=.12):
    """Pale curtain wall framing."""
    if not m.detail:
        return
    for i in range(columns+1):
        s = w.length*i/columns
        w.panel(min(max(s, bar/2), w.length-bar/2), z, bar, top-z, FRAME, out)
    for level in levels:
        w.panel(w.length/2, level, w.length, bar*1.25, FRAME, out+.03)


def rim(m, ring, z, width=.34, height=.42, tint=WHITE):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, width, height, tint, -width/2)


def stone_window(m, w, s, z, width, h, lights, i, j, side, out=0):
    """Dark opening set between stone, divided into metal-framed lights."""
    w.panel(s, z, width, h, pane(i, j, side), out+.05)
    if m.detail:
        for k in range(1, lights):
            w.panel(s-width/2+width*k/lights, z, .16, h, FRAME, out+.1)
        w.panel(s, z+h*.7, width, .1, FRAME, out+.1)
        slab(w, s, z-.24, width+.25, .22, out+.22, LEDGE, out)


def office(m):
    # The tall wing. Brick to the alleys, glass towards 9th and the atrium.
    ring = [(WEST, -3.7), (-12.8, -3.7), (-12.8, -6)] + CURVE + [
        (18.5, 3.3), (18.5, 25.75), (WEST, 25.75)]
    walls = m.walls(ring)
    last = len(walls)-1
    for i, w in enumerate(walls):
        solid = i in (0, 1, 2) or i >= last-1
        z = -2 if i >= last-1 else 22.8
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, ROOF), w.pt(0, ROOF),
               TAN if i >= last-1 else LIME if solid else
               glass("557f92") if i == last-2 else CURTAIN)
        if not solid:
            grid(m, w, 23.4 if i < last-3 else 26.4, ROOF, max(2, round(w.length/1.25)),
                 (27.35, 29.8, 30.75, 33.2, 34.15, ROOF-.18))
    # A few separate occupied rooms on the broad glass face to 9th Street.
    for s, z in ((4.4, 26.6), (11.9, 30), (6.9, 33.4)):
        walls[last-2].panel(s, z, 2.3, 2.5, ROOMS, .05)
    m.cap(ring, ROOF, GRAVEL)
    if m.detail:
        rim(m, ring, ROOF)
    north, west = walls[last-1], walls[last]
    # Punched windows to the service alleys. Their spacing is illustrative.
    for floor, z in enumerate(FLOORS[1:]):
        for i in range(11):
            s = 7.3+i*2.95
            north.panel(s, z+.95, 1.25, 1.95, pane(i, floor, 2), .05)
            if m.detail:
                slab(north, s, z+.76, 1.5, .18, .14, LEDGE)
        for i in range(8):
            if i < 5 or z > 15:
                west.panel(1.9+i*3.05, z+.95, 1.25, 1.95, pane(i, floor, 3), .05)
    if m.detail:
        for z in (5.1, 13.5, 26.2):
            slab(north, north.length/2+2.7, z, north.length-5.4, .22, .1, "a58a67")

    # Stone base, framed middle bays and the set-back sixth floor on 9th.
    m.box(14.75, 14.85, -2, 9.5, 22.6, 15.7, LIME, top=LEDGE)
    m.box(14.75, 11.2, 13.7, 9.2, 15.4, 8.8, LIME, top=LEDGE)
    m.box(14.55, 11.2, 22.5, 8.9, 15.4, 3.8, LIME, top=LEDGE)
    base = m.wall((19.5, 3.55), (19.5, 26.15))
    front = m.wall((19.35, 3.9), (19.35, 18.9))
    attic = m.wall((19.0, 3.9), (19.0, 18.9))
    slab(base, base.length/2, 5.0, base.length, .28, .16, LEDGE)
    for i in range(3):
        s = 3.05+i*4.55
        base.panel(s+.35, .1, 2.45, 4.1, SHOP, .05)
        for j in range(2):
            stone_window(m, base, s+.35, (6.0, 9.95)[j], 2.45, 2.7, 2, i, j+1, 4)
        for j in range(2):
            stone_window(m, front, s, (14.6, 18.5)[j], 2.15, 2.75, 2, i, j+3, 4)
        stone_window(m, attic, s, 23.75, 2.7, 1.7, 3, i, 5, 4)
        # Stepped stone frame around the paired upper windows.
        for d, out in ((1.95, .42), (1.5, .24)):
            for j in (-1, 1):
                if out > .3 or m.detail:
                    slab(front, s+j*d, 14.15, .45, 8.2-(1.95-d)*.6, out, LIME)
            if m.detail:
                slab(front, s, 21.75 if out < .3 else 22.1, d*2, .3, out, LIME)
    # North tower with its projecting glass bay under a dark flared eave.
    m.box(15.75, 22.45, 13.7, 5.9, 7.2, 23.5, LIME, top=GRAVEL)
    tower = m.wall((18.7, 18.85), (18.7, 26.05))
    corner = m.wall((18.7, 26.05), (12.8, 26.05))
    low = m.wall((19.5, 26.15), (12.8, 26.15))
    base.panel(18.55, .05, 5.2, 3.7, "4a4641", .05)
    for j, z in enumerate((6.0, 9.95)):
        stone_window(m, base, 18.55, z, 4.8, 2.7, 3, 3, j, 4)
        stone_window(m, low, 3.2, z, 2.2, 2.6, 2, 5, j, 4)
    for j, z in enumerate(FLOORS[3:]):
        stone_window(m, corner, 3.0, z+.85, 2.5, 2.1, 2, 6, j, 4)
    stone_window(m, tower, 3.6, 34.35, 4.4, 1.75, 3, 1, 2, 4)
    m.box(19.2, 22.45, 13.9, 1.3, 4.3, 19.2, CURTAIN, top=False)
    bay = m.wall((19.85, 20.3), (19.85, 24.6))
    levels = [z+d for z in FLOORS[3:-1] for d in (.25, 1.15)]
    grid(m, bay, 13.9, 33.1, 4, levels)
    if m.detail:
        for w in (m.wall((18.7, 20.3), (19.85, 20.3)), m.wall((19.85, 24.6), (18.7, 24.6))):
            grid(m, w, 13.9, 33.1, 1, levels[::2])
    inner = rectangle(19.3, 22.45, 1.5, 4.5)
    outer = rectangle(19.75, 22.45, 2.1, 5.3)
    m.prism(inner, 33.05, 33.75, DARK, cap=metal("5d6a66"), roof=outer)
    if m.detail:
        rim(m, rectangle(15.75, 22.45, 5.9, 7.2), 37.2, .3, .3)


def pavilion(m):
    """Entrance block. A broad eave wraps the roof terrace."""
    m.box(15.4, -.4, -2, 8.2, 7.9, 28.6, LIME, top=False)
    w = m.wall((19.5, -4.35), (19.5, 3.55))
    s = w.length/2
    slab(w, s, 13.55, w.length+.2, .3, .24, LEDGE)
    w.panel(s, 14.3, 5.2, 11.9, CURTAIN, .06)
    front = m.wall(w.xy(s-2.6), w.xy(s+2.6))
    grid(m, front, 14.3, 26.2, 4, [z+d for z in (13.7, 16, 18.3, 20.7, 23) for d in (.7, 1.6)], .11)
    # Arched window over the door, and a shallow bowed canopy.
    if m.detail:
        w.arch(s, 6.1, 3.9, 5.1, LEDGE, .1, 10)
    w.arch(s, 6.3, 3.1, 4.5, PANE, .16, 10)
    w.panel(s, .1, 2.7, 3.6, SHOP, .06)
    if m.detail:
        for d in (-.85, .85):
            w.panel(s+d, 6.3, .14, 3.7, FRAME, .21)
        w.panel(s, 9.1, 3.1, .13, FRAME, .22)
        w.panel(s, .3, 1.3, 2.4, window("8f7b5e"), .11)
        slab(w, s, 26.2, 5.3, .3, .14, FRAME)
    bow = [w.xy(s+1.75*cos(pi*i/8), 1.9*sin(pi*i/8)) for i in range(9)]
    m.prism(bow[::-1], 4.2, 4.5, LEDGE, bottom=True)
    south = m.wall((11.3, -4.35), (19.5, -4.35))
    south.panel(4.6, 21.6, 4.4, 4.4, CURTAIN, .05)
    grid(m, m.wall(south.xy(2.4), south.xy(6.8)), 21.6, 26, 4, (22.6, 24, 25), .1)

    wall = rectangle(15.4, -.4, 8.2, 7.9)
    eave = [(10.4, -5.3), (20.8, -5.3), (20.8, 4.4), (10.4, 4.4)]
    inside = [(11.6, -4.0), (19.5, -4.0), (19.5, 3.2), (11.6, 3.2)]
    m.sides(wall, 26.4, eave, 27.35, DARK)
    m.sides(eave, 27.35, eave, 27.55, metal("5d6a66"))
    m.sides(eave, 27.55, inside, 27.8, metal("71807a"))
    m.cap(inside, 27.05, pavers("cbbda6"))
    m.sides(inside[::-1], 27.05, inside[::-1], 27.8, LEDGE)
    if m.detail:
        for x, y in ((13.2, -2.4), (17.6, -2.3), (15.4, .2), (18.1, 1.9), (13.1, 2)):
            m.box(x, y, 27.05, 1.2, .9, .45, "8b9180", bottom=False)


def atrium(m):
    """Sloping skylight against the curve, and the folded glass link to 9th."""
    def z(y):
        return 23.1+(y-NORTH)*.17
    for (a, c), (b, d) in zip(CURVE, CURVE[1:]):
        m.quad((a, NORTH, z(NORTH)), (b, NORTH, z(NORTH)), (b, d, z(d)), (a, c, z(c)), SKYLIGHT)
    if m.detail:
        for x, y in CURVE:
            m.beam((x, NORTH, z(NORTH)+.16), (x, y, z(y)+.16), .13, WHITE, 4)
        for t in (-6.5, -4, -1.5, 1):
            left = next(a+(b-a)*(t-c)/(d-c) for (a, c), (b, d) in zip(CURVE, CURVE[1:]) if c <= t <= d) \
                if t > CURVE[0][1] else CURVE[0][0]
            m.beam((left, t, z(t)+.12), (10.4, t, z(t)+.12), .07, FRAME, 3)
    end = m.wall((10.6, NORTH), (10.6, 3.3))
    m.quad(end.pt(0, 19.5), end.pt(end.length, 19.5), end.pt(end.length, z(3.3)), end.pt(0, z(NORTH)), CURTAIN)
    fold = [(17.4, NORTH), (18.15, -6.7), (17.4, -4.35)]
    for k, (a, b) in enumerate(zip(fold, fold[1:])):
        w = m.wall(a, b)
        m.quad(w.pt(0, -2), w.pt(w.length, -2), w.pt(w.length, 20.8-.5*k), w.pt(0, 20.3+.5*k), CURTAIN)
        grid(m, w, 0, 20.2, 2, (.1, 4.2, 7.4, 10.6, 13.8, 17), .08, .1)
    for a, b, lo, hi in ((NORTH, -6.7, 20.3, 20.8), (-6.7, -4.35, 20.8, 20.3)):
        xa, xb = (17.4, 18.15) if a == NORTH else (18.15, 17.4)
        m.quad((10.6, a, lo), (xa, a, lo), (xb, b, hi), (10.6, b, hi), SKYLIGHT)
    if m.detail:
        for x in (11, 13.2, 15.4, 17.3):
            m.beam((x, NORTH, 20.36), (x, -6.7, 20.86), .07, WHITE, 4)
            m.beam((x, -6.7, 20.86), (x, -4.35, 20.36), .07, WHITE, 4)
    # Service stair behind the west end of the temple.
    m.box(-15.85, -6.35, -2, 8.54, 5.3, 27.6, "ddd8cc", top="efeee9")
    m.column(-15.6, -6.3, 25.6, .95, .85, metal("8e8a83"), 10)


def rooftop(m):
    """Angular plant enclosure following the curve, with an open fan well."""
    ring = [(-12, 6), (-9, 6), (-6, 1.5)] + [(x, y+1.8) for x, y in CURVE[3:7]] + [
            (9, 5), (9, 19), (-12, 19)]
    top = 39.2
    well = [(3, 6), (8.5, 6), (8.5, 13), (2, 13)]
    m.sides(ring, ROOF, ring, top, WHITE)
    m.cap(ring, top, GRAVEL, [well[::-1]])
    m.sides(well[::-1], 37.3, well[::-1], top, "bdbab2")
    m.cap(well, 37.3, "44494a")
    for y in (8, 11):
        m.box(5.7, y, 37.3, 4, 2.6, 1.35, metal("7c8584"), top=metal("454c4d"), bottom=False)
    # Louvred plant west of the enclosure.
    for x, width, h in ((-13.6, 2.7, 2), (-17.7, 3.1, 1.1)):
        m.box(x, 12.2, ROOF, width, 8, h, metal("888c8a"), top=metal("50585b"), bottom=False)
    if m.detail:
        rim(m, ring, top, .3, .25)
        for y in (8, 11):
            m.column(5.7, y, 38.65, .95, .12, metal("2f3536"), 10)
        for x, y, w, d, h in ((7.4, 15.8, 1.4, 1.4, .9), (-3.9, 23.2, 1.3, 1.3, 1.3),
                              (-14.6, 21.6, 2.3, 2.9, 1), (-14.9, 1.2, 1.5, 1.8, .9)):
            z = top if x > 0 else ROOF
            m.box(x, y, z, w, d, h, metal("a9aba6"), bottom=False)
        for i in range(7):
            m.box(-13.6, 8.9+i*1.1, ROOF+2, 2.4, .12, .1, FRAME, bottom=False)
        # Cable trays crossing the enclosure roof.
        m.beam((-11.4, 17.2, top+.16), (8, 18.3, top+.16), .11, WHITE, 4)
        m.beam((-11.4, 17, top+.16), (8.4, 14.3, top+.16), .11, WHITE, 4)


def build(m):
    temple(m)
    office(m)
    pavilion(m)
    atrium(m)
    rooftop(m)
    m.light(11.3, -26.3, 3.6, 6, "ffbe82")
    m.light(-11.4, -26.3, 3.6, 6, "ffbe82")
    m.light(21, -.4, 3.8, 6, "ffd0a0")
