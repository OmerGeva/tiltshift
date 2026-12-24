"""180-190 O'Farrell Street, a six-storey residential hotel over shops.

Local metres. +X runs east along O'Farrell Street and -Y faces the street.
The outline is the city footprint, levels follow the laser survey, and facade
spacing is estimated by eye. See source.json.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, window

PLACE = dict(name="180 O'Farrell Street", at=[-122.40779337, 37.78667179], angle=9.782,
             group='building', order=140, view=[0, -9, 11.5, 19.4, 55, 18], detail=54,
             replace=[[[-8.7, -11.5], [8.7, -11.5], [8.7, 11.5], [-8.7, 11.5]]])

F = -11.7                               # street wall
L, R = -8.83, 8.83                      # lot lines
STREET = -.6                            # sidewalk below the ground at the anchor
LOW, ROOF = 5.8, 23.2                   # shop roof and main roof, above the sidewalk
FLOORS = [6.25, 9.45, 12.7, 15.95, 19.2]
BAYS = (-2.95, 2.95)
BAY = [(-1.45, 0), (-.78, .88), (.78, .88), (1.45, 0)]
# Main floors, notched by a light court on either lot line and a rear yard.
PLAN = [(L, F), (R, F), (R, -.8), (3.95, -.8), (3.95, 1.25), (R, 1.25), (R, 11.7),
        (6.3, 11.7), (4.9, 10.15), (3.1, 10.15), (2.2, 11.0), (2.05, 10.2), (-3.4, 10.2),
        (-4.8, 11.7), (L, 11.7), (L, 1.25), (-3.5, 1.25), (-3.5, -.8), (L, -.8)]
# Occupied rooms as (floor, column). Columns run west to east across the front.
LIT = {(0, 1), (0, 8), (1, 5), (2, 0), (2, 6), (3, 2), (3, 8), (4, 5)}

WALL = ashlar('dfc7b0')
SIDE = 'c3b5a2'
CREAM = 'ece4d0'
SAGE = '9baba4'
TRIM = 'b39a83'
IRON = metal('d2c5aa')
PANE = glass('52636a')
SASH = '49625d'
ROOM = window('d3bd9c')
TAR = '77747a'


def build(m):
    up = lambda z: z+STREET
    front = m.wall((0, F), (1, F))      # s is simply x, out is toward the street

    def sash(wall, s, z, w, h, lit, out=.05):
        if m.detail:
            wall.panel(s, z-.09, w+.18, h+.18, SASH, out)
            wall.panel(s, z, w, h, ROOM if lit else PANE, out+.03)
            wall.box(s, z+h*.5-.035, w, .05, .07, SASH, out+.05)
        else:
            wall.panel(s, z, w, h, ROOM if lit else PANE, out+.03)

    # Volumes. One owner for each visible face.
    lot = [(L, F), (R, F), (R, 11.7), (L, 11.7)]
    m.prism(lot, -2, up(LOW), SIDE, cap=TAR)
    m.sides(PLAN, up(LOW), PLAN, up(ROOF), SIDE)
    m.cap(PLAN, up(ROOF), TAR)
    front.panel(0, up(LOW), R-L, ROOF-LOW, WALL, .02)
    m.box(L+.15, .225, up(LOW), .3, 2.05, 14.1, SIDE)
    m.box(R-.15, .225, up(LOW), .3, 2.05, 13.1, SIDE)

    # Parapets. The centre is lower and carries the main cornice.
    for sgn in (-1, 1):
        m.box(sgn*7.06, F+.18, up(ROOF), 3.5, .4, 2.0, WALL, bottom=False)
        m.box(sgn*7.06, F+.18, up(ROOF+2), 3.62, .52, .14, CREAM)
        for y, d in ((-6.05, 10.4), (6.47, 10.4)):
            m.box(sgn*8.68, y, up(ROOF), .3, d, .85, SIDE, bottom=False, top=CREAM)
        m.box(sgn*7.5, 11.55, up(ROOF), 2.3, .3, .6, SIDE, bottom=False)
    m.box(0, F+.18, up(ROOF), 10.62, .4, 1.0, CREAM, bottom=False)

    front.box(0, up(22.85), 10.4, 1.0, .28, SAGE, .5)
    front.box(0, up(23.13), 10.7, 1.28, .62, CREAM, .64)
    front.box(0, up(23.75), 10.95, 1.42, .35, CREAM, .71, metal('b9b7ab'))

    # Five floors of rooms. A plain window at each end, two bays and a stair window.
    for i, z in enumerate(FLOORS):
        for s, col in ((-6.75, 0), (0, 4), (6.75, 8)):
            w = 1.3 if s else 1.0
            sash(front, s, up(z+.8), w, 1.75, (i, col) in LIT)
            if m.detail:
                front.box(s, up(z+2.68), w+.62, .3, .2, TRIM, .15)
                front.box(s, up(z+.5), w+.5, .24, .18, TRIM, .12)
    for n, x in enumerate(BAYS):
        ring = [(x+a, F-b) for a, b in BAY]
        m.prism(ring+[(x+1.45, F+.05), (x-1.45, F+.05)], up(5.95), up(22.86), CREAM, bottom=True)
        for j in range(3):
            face = m.wall(ring[j], ring[j+1])
            mid = face.length/2
            w = 1.18 if j == 1 else .68
            for i, z in enumerate(FLOORS):
                sash(face, mid, up(z+.85), w, 1.75, (i, 1+4*n+j) in LIT, .03)
                if m.detail and i:
                    # Raised spandrel motif, simplified to a sage shield.
                    q = w*.36
                    top, low = up(z+.5), up(z-.12)
                    a, b = (1, .68) if i % 2 else (.68, 1)
                    m.quad(face.pt(mid-q*b, low, .04), face.pt(mid+q*b, low, .04),
                           face.pt(mid+q*a, top, .04), face.pt(mid-q*a, top, .04), SAGE)
                    q -= .08
                    m.quad(face.pt(mid-q*b, low+.08, .06), face.pt(mid+q*b, low+.08, .06),
                           face.pt(mid+q*a, top-.08, .06), face.pt(mid-q*a, top-.08, .06), CREAM)
        if m.detail:
            for sx in (-.78, .78):
                front.box(x+sx, up(6.1), .13, .13, 16.1, SAGE, .87)
            # Leafy crown below the cornice, reduced to a few curling ribs.
            for sx in (-1, 1):
                for r in (.27, .42):
                    path = [front.pt(x+sx*(.46+r*cos(t)), up(22.2+r*sin(t)), .98)
                            for t in (0, pi/3, 2*pi/3, pi)]
                    m.rail(path, .045, 'fff8e6', 3)
            front.box(x, up(22.05), .34, .14, .62, 'fff8e6', .96)

    # Belt over the shops and the storefronts. Blank sign panels only.
    front.box(0, up(5.45), R-L, .36, .42, CREAM, .18)
    front.box(0, up(5.02), R-L, .14, .43, SAGE, .07)
    shops = ((-7.55, 1.75, '6f3f3a'), (-4.3, 4.2, '3d5a50'), (.35, 4.3, '4b5563'), (5.55, 5.3, '2f3437'))
    for k, (s, w, sign) in enumerate(shops):
        front.panel(s, up(.1), w, 4.8, 'a08b7b' if k % 2 else '8f7f74', .03)
        front.panel(s, up(.5), w-.4, 2.75, glass('43555e'), .07)
        if k in (1, 3):                 # one warm display in each of two shops
            front.panel(s+(-1 if k == 1 else 1.1), up(.9), 1.35, 1.7, window('dcbf98'), .1)
        front.box(s, up(3.5), w-.2, .22, .95, sign, .11)
        if m.detail:
            count = 1 if w < 2 else 3
            for j in range(count+1):
                front.box(s-(w-.4)/2+(w-.4)*j/count, up(.1), .1, .1, 3.35, '5a5551', .1)
            front.box(s, up(2.55), w-.4, .07, .08, '5a5551', .11)
    for s, w in ((-7.55, 1.75), (6.85, 2.7)):
        m.quad(front.pt(s-w/2, up(3.05), 1.0), front.pt(s+w/2, up(3.05), 1.0),
               front.pt(s+w/2, up(3.55), .2), front.pt(s-w/2, up(3.55), .2), '4d5b57')
        m.quad(front.pt(s-w/2, up(3.52), .2), front.pt(s+w/2, up(3.52), .2),
               front.pt(s+w/2, up(3.02), 1.0), front.pt(s-w/2, up(3.02), 1.0), '3c4744')

    # Roof: stair house, two low plant enclosures and raised light-court curbs.
    m.box(-7.3, -4.35, up(ROOF), 2.7, 2.7, 2.2, 'b9b3a8', top='d8d5cc', bottom=False)
    m.box(-.25, 8.4, up(ROOF), 2.3, 2.2, 1.35, 'b4b1aa', top='dad8d0', bottom=False)
    m.box(4.0, 9.0, up(ROOF), 3.8, 1.2, 1.7, 'b4b1aa', top='dad8d0', bottom=False)
    for sgn, inner in ((-1, 3.5), (1, 3.95)):
        w = 8.53-inner
        for y in (-.95, 1.4):
            m.box(sgn*(inner+w/2), y, up(ROOF), w, .26, .7, CREAM, bottom=False)
        m.box(sgn*(inner-.13), .225, up(ROOF), .26, 2.61, .7, CREAM, bottom=False)
    m.quad((L+.35, F+.4, up(ROOF)+.04), (R-.35, F+.4, up(ROOF)+.04),
           (R-.35, F+4.2, up(ROOF)+.04), (L+.35, F+4.2, up(ROOF)+.04), 'c9c8c5')

    # Plain rear and light-court windows. Their positions are estimates.
    walls = [(m.wall((2.05, 10.2), (-3.4, 10.2)), (1.2, 4.1)),
             (m.wall((-3.5, -.8), (L, -.8)), (1.5, 3.7)), (m.wall((L, 1.25), (-3.5, 1.25)), (1.5, 3.7)),
             (m.wall((R, -.8), (3.95, -.8)), (1.4, 3.4)), (m.wall((3.95, 1.25), (R, 1.25)), (1.4, 3.4))]
    for k, (wall, spots) in enumerate(walls):
        for i, z in enumerate(FLOORS):
            for j, s in enumerate(spots):
                occupied = (i*3+j*5+k*2) % 11 == 0
                if occupied or m.detail:
                    wall.panel(s, up(z+.85), .9, 1.55, ROOM if occupied else PANE)

    if not m.detail:
        # One mass for each fire-escape landing keeps the rhythm at distance.
        for z in FLOORS:
            front.box(0, up(z+.1), 3.9, 1.3, .1, IRON, .66)
        return

    # Paired scroll brackets, single ones over each bay.
    for s in (-5.0, -4.62, -2.95, -1.4, -1.0, 1.0, 1.4, 2.95, 4.62, 5.0):
        out = 1.0 if abs(s) == 2.95 else .42
        front.box(s, up(22.4), .2, .84 if out < 1 else .3, .46, CREAM, out)
        front.box(s, up(21.95), .17, .36, .45, 'd8ccb4', out-.22 if out < 1 else out)
    for s in (-3.5, 0, 3.5):
        front.box(s, up(23.36), 2.9, .05, .2, SAGE, 1.3)

    # End parapet ornament: a disc, three drops and short piers.
    for s in (-6.95, 6.95):
        c = front.pt(s, up(24.35), .12)
        rim = [front.pt(s+.52*cos(2*pi*j/14), up(24.35)+.52*sin(2*pi*j/14), .12) for j in range(14)]
        for a, b in zip(rim, rim[1:]+rim[:1]):
            m.tri(c, a, b, CREAM)
        m.rail(rim, .07, 'fff8e6', 3, True)
        for dx, h in ((-.36, .85), (0, 1.1), (.36, .85)):
            front.box(s+dx, up(23.85-h), .2, .16, h, CREAM, .08)
        for dx in (-1.45, 1.45):
            front.box(s+dx, up(24.3), .3, .3, 1.4, CREAM, .1)

    # Oval fire-escape landings and stairs.
    def oval(z, k=1):
        pts = [(2.1, 0)]
        pts += [(1.3+.8*k*cos(t), .55+.85*k*sin(t)) for t in (0, pi/6, pi/3, pi/2)]
        pts += [(-a, b) for a, b in pts[::-1]]
        return [front.pt(a, z, b) for a, b in pts]
    for i, z in enumerate(FLOORS):
        z = up(z+.12)
        edge = oval(z)
        # The landing outline runs clockwise from above, so flip it.
        m.prism([p[:2] for p in edge[::-1]], z-.07, z, IRON, bottom=True)
        for h in (.5, .98):
            m.rail([(x, y, z+h) for x, y, _ in edge], .03, IRON, 3)
        for a, b in zip(edge[1:-1], edge[2:-1]):
            for t in ((0,) if abs(a[0]-b[0]) < 1 else (0, .17, .33, .5, .67, .83)):
                x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.wire((x, y, z), (x, y, z+.98), .018, 'd2c5aa')
        if i:
            for out in (.72, 1.18):
                m.beam(front.pt(-.1, z, out), front.pt(1.45, z-3.2, out), .05, IRON, 4)
            for j in range(1, 10):
                t = j/10
                front.box(-.1+1.55*t, z-3.2*t, .22, .46, .04, IRON, .95)
    for s in (-.2, .2):
        m.beam(front.pt(s, up(19.3), .3), front.pt(s, up(22.8), .3), .025, IRON, 3)
    m.beam(front.pt(-1.42, up(5.9), .3), front.pt(-1.42, up(22.8), .3), .075, CREAM, 6)

    for x, y, h in ((-2.2, -5.5, .9), (2.6, -3.2, .7), (5.8, 5.2, 1.0), (-5.6, 5.4, .8), (.6, 3.2, .6)):
        m.column(x, y, up(ROOF), .13, h, metal('a9a9a6'), 6)
