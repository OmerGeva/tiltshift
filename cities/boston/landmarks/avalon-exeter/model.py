"""Avalon Exeter, 77 Exeter Street. A stone grid between bowed sides, a glass
north end and a metal roof screen.

Local axes are true east and north. The Boston survey gives the outline, the
two south shoulders and the roof. Bays and floors are judged from photographs.
"""
from math import atan2, hypot
from art import ashlar, glass, metal, window, along, circle

PLACE = dict(name="Avalon Exeter", at=[-71.0793659, 42.3486364], angle=0,
             group="building", view=[0, 0, 50, 17.75, 52, -142], detail=60,
             replace=[[(-4.3, -24.9), (19.5, -16.8), (16.2, -8.2), (11.0, 5.5),
                       (2.9, 20.8), (-15.4, 14.2), (-11.2, -3.6), (-7.0, -14)]])

STONE = ashlar("ddd9d0")
BAND = "e4e1d9"
CAP = "c9c8c3"
PANE = glass("587877")
SKY = glass("86a9ab")
SPANDREL = glass("a3bfbf")
BAR = metal("b9c8c8")
PANEL = "c8ced4"
FRAME = "8d949b"
ROOF = "dfdfda"
DECK = "8b9090"
UNIT = "a9afb0"
INK = "3c4547"
ROOM = window("e3d3b0")
COOL = window("dfe0d6")

BASE, LOGGIA, LOW, HIGH, LEDGE, TOP = 13.9, 20.1, 69.4, 81.8, 94.7, 100.2
SE, SW, NE, NW = (18.9, -16.4), (-4.1, -24.3), (2.7, 20.2), (-14.8, 13.9)
MODULE = (LOW-LOGGIA)/8


def course(path, stops):
    """Points at the given distances along a polyline."""
    out = []
    for d in stops:
        for a, b in zip(path, path[1:]):
            n = hypot(b[0]-a[0], b[1]-a[1])
            if d <= n+.001:
                out.append(along(a, b, min(1, d/n)))
                break
            d -= n
    return out


def span(path):
    return sum(hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:]))


# Seven regular bays, a broad pier and three metres of glass on each long side.
_e = [(15.9, -10.2), (13, -2), (10.3, 5.2), (7.2, 12.1), NE]
_n = span(_e)-4.6
EAST = [SE, (17.6, -13.3)] + course(_e, [_n*i/7 for i in range(8)]+[_n+1.6, _n+4.6])
_w = [NW, (-12.4, 2.5), (-10.6, -3.3), (-6.6, -13.4), (-5.3, -18.3)]
_n = span(_w)-4.6
WEST = course(_w, [0, 3, 4.6]+[4.6+_n*i/7 for i in range(1, 8)]) + [(-4.9, -20.9), SW]
CROWN_S = [(-4.3, -18.1), (-.8, -17.1), (-.1, -18.8), (13, -14.4), (12, -12.3), (15.4, -11.2)]


def lamp_on(side, bay, floor):
    """The same scattered homes at both detail levels."""
    k = (side*37 + bay*53 + floor*29 + bay*floor*7 + (floor*floor*3) % 11) % 23
    return ROOM if k in (2, 9, 15) else COOL if k == 19 else None


def band(m, w, z, width, d, h, tint):
    """A projecting course. Its thin ends and underside only matter up close."""
    if m.detail:
        w.box(w.length/2, z, width, d, h, tint)
    else:
        w.panel(w.length/2, z, width, h, tint, d/2)
        a, b = w.pt(w.length/2-width/2, z+h, d/2), w.pt(w.length/2+width/2, z+h, d/2)
        m.quad(a, b, w.pt(w.length/2+width/2, z+h, 0), w.pt(w.length/2-width/2, z+h, 0), tint)


def room(w, z, side, bay, floor, width, h, out):
    tint = lamp_on(side, bay, floor)
    if tint:
        w.panel(w.length/2, z, width, h, tint, out)


def stone_side(m, side, points, proud, top_of):
    """A run of bays. top_of(i) is where bay i ends at its shoulder."""
    n = len(points)-1
    for i in range(n):
        w = m.wall(points[i], points[i+1])
        top = top_of(i)
        z = LOGGIA
        d = .5+.5*proud(i)
        # Spandrels every second storey, with a pale coping at the shoulder.
        band(m, w, BASE, w.length, d+.1, .75, BAND)
        while z < top+.1:
            last = z > top-.1
            band(m, w, z-.95, w.length, d+.06, .95+(.55 if last else 0), BAND)
            z += MODULE
        for f in range(int(round((top-LOGGIA)/MODULE))*2):
            z = LOGGIA+f*MODULE/2
            room(w, z+.25, side, i, f, w.length-1.95, 2.25, .05)
        if m.detail:
            z = LOGGIA
            while z < top-1:
                for h in (2.62, 3.12):
                    w.panel(w.length/2, z+h, w.length-1.7, .1, BAR, .09)
                z += MODULE
            w.panel(w.length*.62, LOGGIA, .09, top-LOGGIA-.9, BAR, .08)
    for i in range(n+1):
        a, b = points[max(0, i-1)], points[min(n, i+1)]
        turn = atan2(b[1]-a[1], b[0]-a[0])
        k = min(i, n-1)
        top = max(top_of(k), top_of(max(0, i-1)))
        if side != 1 or 0 < i < n:
            d = .62+.5*max(proud(k), proud(max(0, i-1)))
            m.box(*points[i], BASE, 1.72, d, top-BASE-.5, STONE, turn, bottom=False)


def glazed(m, side, a, b, z, top, n, bright=True):
    """Storey-high panes between thin rails."""
    w = m.wall(a, b)
    floors = max(1, round((top-z)/3.08))
    step = (top-z)/floors
    for f in range(floors):
        y = z+f*step
        w.panel(w.length/2, y, w.length, .72, SPANDREL, .03)
        if bright:
            for j in range(n):
                tint = lamp_on(side, j, f+5)
                if tint and (j+f) % 2:
                    w.panel((j+.5)*w.length/n, y+.8, w.length/n-.16, step-.95, tint, .045)
        if m.detail:
            for h in (.0, .72):
                w.panel(w.length/2, y+h, w.length, .09, BAR, .075)
    if m.detail:
        for j in range(n+1):
            w.panel(min(w.length-.05, max(.05, j*w.length/n)), z, .08, top-z, BAR, .085)
    return w


def core(m, ring, z, top):
    """Dark panes behind the stone, paler glass around the north end."""
    pale = {(EAST[-2], NE), (NE, NW), (NW, WEST[1])}
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), SKY if (a, b) in pale else PANE)
    m.cap(ring, top, ROOF)


def shaft(m):
    e, w = EAST, WEST
    low = [SW, *e, *w[:-1]]
    high = [w[-2], *e[1:], *w[:-2]]
    core(m, low, LOGGIA-.9, LOW)
    core(m, high, LOW, HIGH)
    # The first tall storey is set back behind the frame.
    inset = [(.9*x+.15, .9*y-.2) for x, y in low]
    m.prism(inset, BASE, LOGGIA-.9, PANE, cap=False)
    south = lambda i: LOW if i == 0 else HIGH
    # The photographs show the seven southern bays standing slightly forward.
    stone_side(m, 0, e[:10], lambda i: i < 7, south)
    stone_side(m, 2, w[2:], lambda i: i > 1, lambda i: LOW if i == 8 else HIGH)
    stone_side(m, 1, [along(SW, SE, i/6) for i in range(7)], lambda i: True, lambda i: LOW)
    # The upper shoulder has its own south front, two modules tall.
    a, b = w[-2], e[1]
    s = m.wall(a, b)
    for z in (LOW+MODULE, HIGH):
        band(m, s, z-.95, s.length, .7, .95+(.55 if z == HIGH else 0), BAND)
    for i in range(7):
        s.box(s.length*i/6, LOW, 1.72, .8, HIGH-LOW-.5, STONE)
    for i in range(6):
        v = m.wall(along(a, b, i/6), along(a, b, (i+1)/6))
        for f in range(4):
            room(v, LOW+f*MODULE/2+.25, 3, i, f+16, v.length-1.95, 2.2, .05)
        if m.detail:
            for k in (0, 1):
                for h in (2.62, 3.12):
                    v.panel(v.length/2, LOW+k*MODULE+h, v.length-1.7, .1, BAR, .09)


def north(m):
    """Glass end wall, its two short returns and the narrow metal fin."""
    e, w = EAST, WEST
    n = glazed(m, 4, NE, NW, BASE, LEDGE, 12)
    n.box(n.length*.5, BASE, 1.15, .7, LEDGE-BASE, PANEL)
    glazed(m, 5, e[-2], NE, BASE, HIGH, 2)
    glazed(m, 6, NW, w[1], BASE, HIGH, 2)
    # The glass ends stand on the metal-framed base.
    for a, b in ((e[-2], NE), (NW, w[1]), (NE, NW)):
        m.quad((*a, BASE), (*b, BASE), (*b, LOGGIA-.9), (*a, LOGGIA-.9), SKY)


def crown(m):
    ring = CROWN_S+EAST[3:]+WEST[:-3]
    m.prism(ring, HIGH, LEDGE, SKY, cap=CAP)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if (a, b) == (NE, NW):
            continue
        n = hypot(b[0]-a[0], b[1]-a[1])
        if n > 1.3:
            glazed(m, 7+i, a, b, HIGH+.4, LEDGE, max(2, round(n/1.6)))
    for i in range(len(ring)):
        a, b = ring[i], ring[(i+1) % len(ring)]
        w = m.wall(a, b)
        w.box(w.length/2, LEDGE-.3, w.length, .5, .55, PANEL)
    # Slender fins continue the piers past the ledge.
    if m.detail:
        for x, y in EAST[3:10]+WEST[2:9]:
            m.box(x, y, HIGH, .42, .42, LEDGE-HIGH+1.05, PANEL, .35, bottom=False)
    outer = [(1.7, 19.2), (-13.4, 13.9), (-12.3, 8), (-9.3, -3.5), (-4.9, -14.1), (-2.9, -17.8),
             (-.8, -17), (-.1, -18.7), (13, -14.4), (12, -12.3), (13.9, -11.7), (13, -7.4),
             (11, -.4), (8.4, 6.5), (6.4, 10.7)]
    inner = [(1.4, 17.9), (-12.4, 13.2), (-11.4, 8.2), (-8.3, -3.4), (-6.9, -7.4), (-2.7, -16.4),
             (-.5, -15.8), (.2, -17.6), (11.7, -13.8), (10.7, -11.6), (13, -10.9), (10.4, -.8),
             (5.9, 10.2)]
    m.prism(outer, LEDGE, TOP, PANEL, cap=False)
    m.cap(outer, TOP, PANEL, [inner[::-1]])
    m.sides(inner[::-1], LEDGE, inner[::-1], TOP, CAP)
    if m.detail:
        for a, b in zip(outer, outer[1:]+outer[:1]):
            w = m.wall(a, b)
            for z in (96.5, 98.35):
                w.panel(w.length/2, z, w.length, .06, "9aa3ab", .04)
            for j in range(1, round(w.length/3.2)):
                w.panel(j*w.length/round(w.length/3.2), LEDGE, .06, TOP-LEDGE, "9aa3ab", .04)


def roof(m):
    deck = [(-7.5, 6.5), (-6.4, 2.9), (-4.5, 3.6), (.6, -9.9), (-4.9, -11.8), (-2.7, -16.3),
            (-.5, -15.7), (.2, -17.5), (11.6, -13.7), (10.6, -11.5), (12.9, -10.8), (10.3, -.8),
            (5.8, 10.1), (1.3, 17.8), (-7.6, 14.8), (-6.9, 12.7), (-7.6, 12.5), (-6.8, 9.5)]
    # West of the deck, an open well holds the cooling plant.
    m.cap([(1.4, 17.9), (-12.4, 13.2), (-11.4, 8.2), (-8.3, -3.4), (-6.9, -7.4), (-2.7, -16.4),
           (.2, -17.6), (.6, -9.9), (-4.5, 3.6)], LEDGE+.25, DECK)
    m.prism(deck, LEDGE+.2, 98.1, "c4c7c4", cap=ROOF)
    m.prism([(.3, 1.4), (-3.1, .1), (-.8, -6.1), (2.6, -4.9)], 98.1, 100.1, "d5d7d3", cap="f0f0ec")
    m.prism([(-3.3, 10.5), (-7.5, 9.2), (-6.4, 2.9), (-1.4, 4.4)], 98.1, 100, "d5d7d3", cap="f0f0ec")
    m.prism([(-8.4, 13.5), (-10.6, 13.3), (-10.1, 5.2), (-7.9, 5.4)], LEDGE+.25, 98.8, metal("7fb9b2"))
    for ring in ([(-5.1, 1.9), (-8.3, .9), (-7.3, -2.6), (-4, -1.6)],
                 [(-3, -4.6), (-5.9, -5.5), (-4.8, -9.1), (-1.8, -8)]):
        m.prism(ring, LEDGE+.25, 99.8, UNIT)
        if m.detail:
            x, y = (sum(p[k] for p in ring)/4 for k in (0, 1))
            for u in (-.72, .72):
                for v in (-.8, .8):
                    p = circle(x+u*.95-v*.33, y+u*.33+v*.95, .62, 10)
                    m.cap(p, 99.84, INK)
    # The resting window-cleaning rig. Its size is estimated.
    m.box(4.6, -3.6, 98.1, 1.7, 1.7, 1.9, UNIT, .35)
    m.beam((5.9, 3.4, 100.35), (3.4, -10.2, 100.6), .28, metal("e3e6e6"), 4)
    if m.detail:
        for x, y, r in ((-3.3, 14.4, .55), (-.9, 15.2, .55), (1.4, 13.6, .5), (4.3, 9.3, .45),
                        (7.6, 2.2, .55), (9, -3.3, .55), (8.4, -8.6, .6), (5.4, -12.4, .5), (1.8, -13.6, .5)):
            m.box(x, y, 98.1, 2*r, 1.6*r, .95, UNIT, .35, bottom=False)


def base(m):
    """Three glazed storeys in a grey metal frame along Exeter Street."""
    body = [SW, *EAST, *WEST[:-1]]
    m.prism([(.95*x+.1, .95*y-.1) for x, y in body], 0, BASE, PANE, cap=False)
    # The metal frame wraps the northern two thirds of the street side.
    front = [EAST[3], EAST[6], EAST[8], (3.5, 20.4)]
    out = [(x+.95, y+.35) for x, y in front]
    for i, (a, b) in enumerate(zip(out, out[1:])):
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, 0, L, BASE, SKY, 0)
        w.box(L/2, 12.6, L+.1, 1.5, 1.45, FRAME, -.35)
        n = max(3, round(L/1.5))
        for z, h in ((4.05, .75), (8.75, .6)):
            w.panel(L/2, z, L, h, FRAME if z < 5 else SPANDREL, .05)
        for j in range(n):
            tint = ROOM if (j+2*i) % 4 == 1 else None
            if tint:
                w.panel((j+.5)*L/n, .45, L/n-.2, 3.2, tint, .06)
            if (3*j+i) % 7 == 2:
                w.panel((j+.5)*L/n, 5.1, L/n-.2, 3.2, COOL, .06)
        if m.detail:
            for j in range(n+1):
                w.panel(min(L-.05, max(.05, j*L/n)), 0, .1, 12.6, BAR, .09)
            m.light(*w.xy(L/2, 1.5), 3.4, 6, "ffd9a0")
    n = m.wall(out[-1], (-1.2, 19.2))
    n.panel(n.length/2, 0, n.length, 12.6, SKY, 0)
    n.box(n.length/2, 12.6, n.length, .9, 1.45, FRAME, -.2)
    n.box(n.length-.45, 0, .9, .8, 12.7, FRAME)
    n.box(n.length*.4, 8.7, n.length*.75, .3, 1.5, PANEL, .1)
    s = m.wall((out[0][0]-1.6, out[0][1]-.5), out[0])
    s.box(s.length/2, 0, s.length, .7, BASE, FRAME)
    m.cap([*out, (-1.2, 19.2), EAST[8], EAST[6], EAST[3]], BASE+.12, FRAME)
    w = m.wall(out[0], out[1])
    w.box(3.6, 3.75, 6.2, 2.1, .32, FRAME, 1)
    # Stone piers carry the grid to the ground around the plaza corner.
    south = [along(SW, SE, i/3) for i in range(4)]
    for x, y in south+EAST[1:4]+WEST[6:-1]:
        m.box(x, y, 0, 1.75, 1.45, BASE, STONE, .34, bottom=False)
    for a, b in ((SW, SE), (SE, EAST[3]), (WEST[6], SW)):
        w = m.wall(a, b)
        for z, h in ((4.2, .7), (8.8, .7), (13.2, .8)):
            band(m, w, z, w.length, .8, h, BAND)
        if a == SW:
            for j in (1, 4, 6, 9):
                w.panel((j+.5)*w.length/11, .4, 1.45, 3.4, ROOM, -.35)
    w = m.wall(WEST[1], WEST[6])
    w.box(w.length/2, 0, w.length, .6, BASE, STONE)


def build(m):
    base(m)
    shaft(m)
    north(m)
    crown(m)
    roof(m)
