"""Buff brick piers, stepped glass corners and two bowed fronts on Jay Street."""
from math import asin, cos, hypot, sin
from art import brick, curtain, edges, glass, metal, rectangle, warm

PLACE = dict(name="330 Jay Street", at=[-73.98770743, 40.69462151], angle=-2.108,
             group="tower", order=141, detail=84, view=[-1, 0, 74, 17.37, 58, -52],
             anchor=[-4, 0, 144.8], replace=[[0.0, 0.0, 9, 9]])

BAY = 3.75
STOREY = 4.07   # Matches the pitch of the curtain material's rooms.
FLOOR = 2.28    # A floor line in the same grid, above local ground.
PODIUM, WING, BOW, NOTCH, SHOULDER, LEDGE, ROOF = 25.8, 30.2, 52.2, 123.1, 127.2, 135.2, 141.7

BUFF = brick("e8cba9")
BAND = "e3c7a6"
STEEL = "cbd0c6"
FRAME = "c3c9be"
SPANDREL = glass("a0cdbd")
PANE = curtain("2b5b55")
LOUVER = "aaa99b"
GRAVEL = "ddd1ba"
PAVER = "b8afa3"


def survey(*points):
    """Roof planes sit .2 m east and .9 m south of the footprint. Align them."""
    return [(x-.2, y+.9) for x, y in points]


def arc(x, half, rise, y, n):
    """Points on a shallow bow facing east, from south to north."""
    r = (half*half+rise*rise)/(2*rise)
    a = asin(half/r)
    return [(x+rise-r+r*cos(a*(2*i/n-1)), y+r*sin(a*(2*i/n-1))) for i in range(n+1)]


CROWN_BOW = arc(17.05, 17.05, 3.05, -.45, 9)
LOW_BOW = arc(21.15, 16.6, 5.05, -.7, 9)

WEST = [(-26.2, 23.6), (-26.2, 20.5), (-30.3, 20.5), (-30.3, -21.1), (-26.3, -21.1),
        (-26.3, -24.9), (-24.2, -24.9), (-24.2, -27), (-21, -27)]
NORTH = [(17, 20), (17, 23.6), (14.7, 23.6), (14.7, 25.5), (11.3, 25.5), (11.3, 30.5),
         (-20.7, 30.5), (-20.7, 25.5), (-23.8, 25.5), (-23.8, 23.6)]
SOUTH = [(-21, -32.3), (11.4, -32.3), (11.4, -27), (14.7, -27), (14.7, -24.9),
         (17.2, -24.9), (17.2, -21.3), (21.2, -21.3)]
SHAFT = survey(*SOUTH, (21.2, 20), *NORTH, *WEST)
# The middle five bays of the east front stop a storey below their neighbours.
NOTCHED = survey(*SOUTH, (21.2, -10), *[p for p in CROWN_BOW if -10 < p[1] < 8.7],
                 (21.2, 8.7), (21.2, 20), *NORTH, *WEST)
UPPER = survey((-17, -28.7), (7.7, -28.7), (7.7, -27), (14.7, -27), (14.7, -24.9), (17.1, -24.9),
               *CROWN_BOW, (17, 23.6), (14.7, 23.6), (14.7, 25.5), (7.9, 25.5), (7.9, 27.6),
               (-17.1, 27.6), (-17.1, 25.5), (-23.8, 25.5), (-23.8, 23.6), (-26.2, 23.6),
               (-26.2, 16.1), (-28.6, 16.1), (-28.6, -17.6), (-26.3, -17.6), (-26.3, -24.9),
               (-24.2, -24.9), (-24.2, -27), (-17, -27))
CROWN = survey((-17, -27), (7.7, -27), (7.7, -24.9), (17.1, -24.9), *CROWN_BOW, (17, 23.6),
               (7.8, 23.6), (7.8, 25.5), (-17.1, 25.5), (-17.1, 23.6), (-26.2, 23.6),
               (-26.2, 16.1), (-28.6, 16.1), (-28.6, -17.6), (-26.3, -17.6), (-26.3, -24.9),
               (-17, -24.9))
# Split at the shaft corners so the piers run unbroken from the street.
SITE = survey((-30.3, -32.3), (-21, -32.3), (11.4, -32.3), (30.7, -32.3), (30.7, -9.2), (30.7, 7.7),
              (30.7, 30.5), (11.3, 30.5), (-20.7, 30.5), (-30.3, 30.5), (-30.3, 20.5), (-30.3, -21.1))
BULKHEAD = survey((-14.3, 5.5), (-18, 5.5), (-18.1, -5.8), (-20.8, -5.9), (-20.8, -13.9),
                  (-15.6, -13.9), (-15.5, -1.6), (-14.3, -1.6))


def inset(ring, d):
    """Mitred offset toward the interior of a counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        k, n = hypot(x-a, y-b), hypot(c-x, e-y)
        u, v, p, q = (x-a)/k, (y-b)/k, (c-x)/n, (e-y)/n
        s = d/(1+u*p+v*q)
        out.append((x-(v+q)*s, y+(u+p)*s))
    return out


def tub(m, ring, z, top, deck, side, floor, holes=(), t=.45):
    """Walls, coping and a sunken roof deck behind the parapet."""
    inner = inset(ring, t)
    m.sides(ring, z, ring, top, side)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), FRAME)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), FRAME)
    m.cap(inner, deck, floor, holes)


def rib(w, s, z, top, width, tint, out):
    """A pier with two reveals. The top is closed only on the near mesh."""
    if top-z < .05:
        return
    w.panel(s, z, width, top-z, tint, out)
    if w.model.detail:
        a, b = s-width/2, s+width/2
        m = w.model
        m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top), tint)
        m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, top), w.pt(b, top, out), tint)
        m.quad(w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top), w.pt(a, top), tint)


def spandrels(w, z, top):
    """Pale panels between the dark panes, on the floor grid of the rooms."""
    k = 0
    while FLOOR+STOREY*k-.9 < top:
        a, b = max(z, FLOOR+STOREY*k-.9), min(top, FLOOR+STOREY*k+.9)
        if b-a > .2:
            w.panel(w.length/2, a, w.length, b-a, SPANDREL, .05)
        k += 1 if w.model.detail else 3


def piers(w, z, top, metal_from, *, bow=False):
    """Paired panes between brick piers that turn to metal near the top."""
    n = 1 if bow else max(1, round(w.length/BAY))
    wide = .95 if bow else 1.85
    lap = .022 if bow else 0             # Meet the next facet at its corner.
    change = min(max(z, metal_from), top)
    for j in range(n+1):
        s = wide/2-lap+(w.length-wide+2*lap)*j/n
        rib(w, s, z, change, wide, BUFF, .32)
        rib(w, s, change, top, wide-.12, STEEL, .26)
        if w.model.detail and j < n:
            w.panel(s+(w.length-wide)/n/2, z, .17, top-z, FRAME, .12)


def glazed(w, z, top, *, module=1.9, first=None, last=None):
    """Glass corner with slim mullions, and brick where it meets a pier front."""
    n = max(1, round(w.length/module))
    for j in range(n+1):
        brickwork = first if j == 0 else last if j == n else None
        wide = 1.15 if brickwork else .34
        # Neighbouring walls share a corner post in the overview.
        if not (w.model.detail or j == 0 or brickwork):
            continue
        s = wide/2 if j == 0 else w.length-wide/2 if j == n else w.length*j/n
        if brickwork:
            rib(w, s, z, min(top, brickwork), wide, BUFF, .2)
            rib(w, s, max(z, brickwork), top, wide, STEEL, .16)
        else:
            w.panel(s, z, wide, top-z, FRAME, .13)


def coping(m, ring, top, height=.8, out=.36, tint=STEEL):
    """A closed, mitred band around the head of a tier."""
    outer = inset(ring, -out)
    m.sides(outer, top-height, outer, top, tint)
    for (a, b), (c, d) in zip(edges(outer), edges(ring)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)


def tier(m, ring, z, top, metal_from, main=20, head=True):
    m.prism(ring, z, top, PANE, PAVER)
    walls = m.walls(ring)
    front = [w.length > main for w in walls]
    for i, w in enumerate(walls):
        if m.detail or w.length > 12:
            spandrels(w, z, top)
        if front[i]:
            piers(w, z, top, metal_from)
        elif w.length > .6:
            glazed(w, z, top, first=metal_from if front[i-1] else None,
                   last=metal_from if front[(i+1) % len(front)] else None)
    if head:
        coping(m, ring, top)


def podium(m):
    m.prism(SITE, -3.4, PODIUM, PANE, GRAVEL)
    for i, w in enumerate(m.walls(SITE)):
        c = w.length/2
        spandrels(w, 2.8, PODIUM-1)
        piers(w, -3.4, PODIUM, PODIUM)
        for z, h in ((-3.4, 4.3), (11.7, 1.9)):
            w.panel(c, z, w.length, h, BAND, .22)
        if i == 4:                       # Three public doors under the bow.
            for s in (c-3.75, c, c+3.75):
                w.panel(s, .1, 1.7, 2.9, warm("8a7a5c"), .27)
    coping(m, SITE, PODIUM, 1.5, .35, BAND)
    # Glass top storey, open in the middle of the Jay Street front.
    for x, y, u, v, top, sides in ((11.4, -32.3, 30.7, -9.2, WING, (0, 1, 2)),
                                   (11.3, 7.7, 30.7, 30.5, WING, (0, 1, 2)),
                                   (-30.3, 20.5, -20.7, 30.5, 29.2, (2, 3)),
                                   (-30.3, -32.3, -21, -21.1, 29.3, (0, 3))):
        ring = survey((x, y), (u, y), (u, v), (x, v))
        if not m.detail:
            m.prism(ring, PODIUM, top, PANE, STEEL)
            continue
        tub(m, ring, PODIUM, top, top-.8, PANE, GRAVEL)
        for i, w in enumerate(m.walls(ring)):
            if i not in sides:
                continue
            n = max(1, round(w.length/BAY))
            w.panel(w.length/2, PODIUM, w.length, .95, SPANDREL, .05)
            for j in range(n+1):
                rib(w, .3+(w.length-.6)*j/n, PODIUM, top, .6, STEEL, .2)
        coping(m, ring, top, .75, .24)
    (x, south), (_, north) = survey((30.4, -9.2), (30.4, 7.7))
    middle, length = (south+north)/2, north-south
    m.box(x, middle, WING-.7, .6, length, .7, STEEL)
    for j in range(1, 5):
        y = south+length*j/5
        if m.detail:
            m.box(x, y, PODIUM, .5, .5, WING-.7-PODIUM, STEEL, bottom=False, top=False)
        m.box(x-2.45, y, WING-.65, 4.6, .4, .5, STEEL)


def low_bow(m):
    curve = survey(*LOW_BOW)
    ring = curve+survey((20, 15.9), (20, -17.3))
    m.prism(ring, PODIUM, BOW, PANE, GRAVEL)
    coping(m, ring, BOW, 1.1, .4)
    for w in [m.wall(a, b) for a, b in zip(curve, curve[1:])]:
        spandrels(w, PODIUM, BOW)
        piers(w, PODIUM, BOW, 43.8, bow=True)


def crown(m):
    x, y, u, v = 2.6, -12, 14.4, 9
    pit = [(x, y), (u, y), (u, v), (x, v)]
    deck = ROOF-.8
    tub(m, CROWN, LEDGE, ROOF, deck, LOUVER, PAVER, [pit[::-1]])
    for w in m.walls(CROWN):
        if not m.detail and w.length < 3:
            continue
        n = max(1, round(w.length/BAY))
        for j in range(n+1):
            s = .2+(w.length-.4)*j/n
            w.panel(s, LEDGE, .4, ROOF-LEDGE, FRAME, .22)
            if j < n and w.length > 1.6:
                # A narrow glass strip separates each pair of louver panels.
                w.panel(s+w.length/n/2, LEDGE, .5, ROOF-LEDGE-.9, SPANDREL, .08)
        if m.detail:
            for z in (LEDGE+1.4, LEDGE+2.8, LEDGE+4.2):
                w.panel(w.length/2, z, w.length, .16, FRAME, .13)
    coping(m, CROWN, ROOF, .9, .26)
    # The bow finishes slightly above the flat fronts.
    curve = survey(*CROWN_BOW)
    for a, b in zip(curve, curve[1:]):
        w = m.wall(a, b)
        c, t = w.length, ROOF+.7
        w.panel(c/2, ROOF, c, .7, STEEL, 0)
        m.quad(w.pt(0, t), w.pt(c, t), w.pt(c, t, -.4), w.pt(0, t, -.4), STEEL)
        if m.detail:
            m.quad(w.pt(c, ROOF, -.4), w.pt(0, ROOF, -.4), w.pt(0, t, -.4), w.pt(c, t, -.4), STEEL)

    # Free-standing frames on the three narrow ledges.
    for a, b, depth in (((-17, -28.5), (7.7, -28.5), 1.5), ((7.9, 27.4), (-17.1, 27.4), 1.9),
                        ((-30.0, 14.9), (-30.0, -16.4), 1.4)):
        w = m.wall(*survey(a, b))
        z = LEDGE if depth != 1.4 else SHOULDER
        n = round(w.length/BAY)
        w.box(w.length/2, z+3.7, w.length, .35, .4, STEEL)
        for j in range(n+1):
            s = .2+(w.length-.4)*j/n
            if not m.detail:
                w.panel(s, z, .36, 3.7, STEEL, .1)
            else:
                w.box(s, z, .32, .35, 3.7, STEEL)
                w.box(s, z+3.72, .25, depth, .3, STEEL, -depth/2)

    # Gravel field inside the paved track, wrapped around the sunken plant.
    field = [(-24, -17), (-21, -20.5), (9, -20.5), (12.5, -17), (13, -14.2), (.8, -14.2),
             (.8, 11), (13, 11), (11.5, 17), (8, 20.5), (-21, 20.5), (-24, 17)]
    m.cap(field, deck+.07, GRAVEL)
    for a, b in edges(pit):
        m.quad((*b, deck-3), (*a, deck-3), (*a, deck), (*b, deck), "a5a69e")
    m.cap(pit, deck-3, GRAVEL)
    for a, b in edges(pit) if m.detail else ():
        w = m.wall(a, b)
        w.box(w.length/2, deck, w.length+.35, .35, .45, FRAME)
    m.box(11, -1.5, deck-3, 5.4, 19.6, 3.1, metal("b3babb"), bottom=False)
    for j in range(5):
        yy = -9.2+3.85*j
        m.column(11, yy, deck+.1, 1.68, .35, "d5d9d6", 14 if m.detail else 6, cap="46525a")
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(11, yy, deck+.47, 2.9, .36, .06, "aab3b5", a, bottom=False)
            m.column(11, yy, deck+.53, .34, .12, "dfe3e0", 8)
    m.prism(BULKHEAD, deck, 144.8, "d3c8b4", GRAVEL)
    # Window-cleaning rig parked on the northwest side of its track.
    m.box(-25, 12, deck, 1.7, 3.2, 1.6, "d8dcda", bottom=False)
    m.box(-25.4, 7.5, deck+1.6, .55, 9, .5, "d8dcda")
    if m.detail:
        for a, b, s in ((-14.5, 15.6, 1.5), (-11, 15.6, 1.8), (-1.5, 9.8, 1.5), (-8.5, 5.8, 1.5),
                        (-1.5, 4.8, 1.3), (-9.5, -2.5, 1.9), (-1.8, -5.5, 1.2), (-1.8, -10, 1.7),
                        (-13, -7.5, 1.4), (-9, -15.6, 1.3), (-20, -16.6, 1.1)):
            m.box(a, b, deck+.07, s, s, .8, "ced2cf", bottom=False)
        path = [(-26, -18), (-22, -22.4), (10, -22.4), (14.6, -18), (16.6, -11), (17.5, -1),
                (16.6, 10), (13.4, 18.5), (9, 22), (-22, 22), (-25.7, 18)]
        for a, b in edges(path):
            w = m.wall(a, b)
            m.quad(w.pt(0, deck+.06, .12), w.pt(w.length, deck+.06, .12),
                   w.pt(w.length, deck+.06, -.12), w.pt(0, deck+.06, -.12), "7f8480")


def build(m):
    podium(m)
    low_bow(m)
    tier(m, SHAFT, PODIUM, NOTCH, 114.4, head=False)
    # Only the lower middle of the east front has a coping at this level.
    a, b = survey((21.2, -10), (21.2, 8.7))
    m.wall(a, b).box((b[1]-a[1])/2, NOTCH-.8, b[1]-a[1], .5, .85, STEEL, .16)
    tier(m, NOTCHED, NOTCH, SHOULDER, 0, main=9)
    tier(m, UPPER, SHOULDER, LEDGE, 0, main=999)
    crown(m)
