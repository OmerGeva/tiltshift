"""Pat Neff Hall · Baylor University, Waco.

Local x follows the long axis of the hall (northeast), y the short axis.
Roof planes, plan extents and tower stages come from USGS lidar returns.
"""
from math import cos, pi
from art import (brick, brass, circle, edges, glass, rectangle,
                 shingle, warm, washed, window)
from details import hip, roundel, sash

PLACE = dict(name="Pat Neff Hall", at=[-97.1213334, 31.5457314], angle=44.75,
             group="attraction", view=[0, 0, 17.5, 19.12, 60, -22], detail=60,
             anchor=[0, 0, 46.5], replace=[])

BRICK = brick("9c5140")
STONE = "eee5d2"
TRIM = "f8f1e2"
SHADE = "d9cfba"
TOWER = washed("e8dabd")
CROWN = washed("f1e6cf")
SLATE = shingle("8a9097")
DECK = "aaa79f"
GOLD = brass("e2ad3c")
PANE = glass("4d5f6d")
DARK = glass("2c353c")
IRON = "33383a"

EAVE, RIDGE = 12.5, 14.82          # wings and porticos
PAVILION = 22.5                    # centre of each end pavilion


def octagon(apothem):
    """Faces, not corners, look along the two axes of the building."""
    return circle(0, 0, apothem/cos(pi/8), 8, pi/8)


def pane(face, floor, bay):
    """A few occupied rooms. The same ones glow at both detail levels."""
    return warm("6d6f68") if (face*7+floor*5+bay*3+face*bay) % 9 == 1 else PANE


def urn(m, x, y, z, h):
    k = h/1.15
    shape = [(.17, 0), (.13, .2), (.34, .55), (.36, .78), (.16, .92), (.2, 1.0), (0, 1.15)]
    if not m.detail:
        shape = [(.2, 0), (.36, .7), (0, 1.15)]
    m.lathe(x, y, [(r*k, z+q*k) for r, q in shape], SHADE, 7 if m.detail else 4)


def balustrade(m, ring, z, h, tint, close=True):
    """Open stone railing. A coarser rhythm stands in for it far away."""
    pairs = list(edges(ring)) if close else list(zip(ring, ring[1:]))
    for a, b in pairs:
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .3, .2, tint)
        w.box(w.length/2, z+h-.2, w.length, .34, .2, tint)
        n = round(w.length/(.58 if m.detail else 3.6))
        for i in range(n):
            x, y = w.xy((i+.5)*w.length/n)
            m.box(x, y, z+.2, .2, .2, h-.4, tint, w.angle, top=False, bottom=False)


def column(m, x, y, z, top):
    """Giant order shaft with a simplified, flared leaf capital."""
    n = 12 if m.detail else 6
    h = top-z
    m.column(x, y, z, .52, h-1.2, TRIM, n, .44, cap=False)
    m.column(x, y, top-1.2, .45, 1.0, TRIM, n, .72, cap=False)
    m.box(x, y, top-.2, 1.42, 1.42, .2, STONE)
    if m.detail:
        m.box(x, y, z, 1.34, 1.34, .3, STONE)
        m.column(x, y, z+.3, .64, .2, STONE, n)
        m.column(x, y, top-1.3, .53, .13, STONE, n)
        m.column(x, y, top-.82, .66, .1, STONE, n)


def gable(m, w, s, depth, half, wall_out):
    """Portico: four giant columns, entablature, pediment and gabled roof.

    depth is the measured roof edge from this wall. The roof runs back along
    -wall_out so that it dies into the roof or the block behind."""
    face = depth-.32
    w.box(s, 10.2, 2*half-.8, face, 1.75, STONE, face/2)
    w.box(s, 11.95, 2*half, depth, EAVE-11.95, TRIM, depth/2)
    if m.detail:
        w.box(s, 10.85, 2*half-.6, face+.2, .12, TRIM, face/2)
        for i in range(20):
            w.panel(s+(i-9.5)*(2*half-.9)/20, 11.74, .3, .2, SHADE, face+.04)
    left, right, peak = s-half, s+half, s
    for sign, edge in ((-1, left), (1, right)):
        a, b = w.pt(edge, EAVE, depth), w.pt(edge, EAVE, wall_out)
        c, d = w.pt(peak, RIDGE, wall_out), w.pt(peak, RIDGE, depth)
        m.quad(*((a, d, c, b) if sign < 0 else (a, b, c, d)), SLATE)
        # Raking cornice, drawn as one white band on the front plane.
        lo = [w.pt(edge, EAVE, depth), w.pt(edge-sign*1.15, EAVE, depth),
              w.pt(peak, RIDGE-.44, depth), w.pt(peak, RIDGE, depth)]
        m.quad(*(lo if sign < 0 else lo[::-1]), TRIM)
        # Underside of that band.
        su = [w.pt(edge-sign*1.15, EAVE, depth), w.pt(edge-sign*1.15, EAVE, face),
              w.pt(peak, RIDGE-.44, face), w.pt(peak, RIDGE-.44, depth)]
        m.quad(*(su if sign < 0 else su[::-1]), SHADE)
    m.tri(w.pt(left+1.15, EAVE, face), w.pt(right-1.15, EAVE, face),
          w.pt(peak, RIDGE-.44, face), STONE)
    roundel(w, s, 13.35, .5, DARK, TRIM, face+.05, .13, 16 if m.detail else 8)
    if m.detail:
        # Plain swags either side of the round light.
        for sign in (-1, 1):
            pts = [w.pt(s+sign*(.75+i*.42), 13.2-.3*(1-((i-2)/2)**2)-i*.07, face+.07)
                   for i in range(5)]
            m.rail(pts, .07, TRIM, 4)
    for i in range(4):
        column(m, *w.xy(s+(i-1.5)*3.36, depth-1.05), .6, 10.2)


def rooms(w, face, spots, *, belt=True):
    """Three storeys of white sash windows on a brick front."""
    m = w.model
    for bay, s in enumerate(spots):
        for floor, (z, h) in enumerate(((1.2, 1.95), (4.65, 2.0), (7.85, 1.75))):
            sash(w, s, z, 1.12, h, pane(face, floor, bay), TRIM, arched=False)
            if m.detail and floor == 1:
                w.box(s, z+h+.05, .3, .2, .34, TRIM, .06)
        if m.detail and belt:
            w.box(s, 3.24, 1.0, .1, .36, STONE, .05)


def shelter(w, face, s, door):
    """The three bays behind a portico, with pedimented windows and balconies."""
    m = w.model
    for bay in (-1, 0, 1):
        u = s+bay*3.36
        mid = bay == 0
        tall = pane(face, 1, bay+1)
        if mid and door:
            # Arched centre window above the main double doors.
            sash(w, u, 4.75, 1.45, 2.95, tall, TRIM)
            for e in (-1, 1) if m.detail else ():
                w.panel(u+e*1.12, 4.75, .5, 2.1, PANE, .1)
            w.box(u, .6, 2.5, .36, 2.85, TRIM, .1)
            w.panel(u, .62, 1.7, 2.4, warm("7a5a41"), .3)
            if m.detail:
                w.box(u, .62, .09, .1, 2.4, IRON, .32)
        else:
            sash(w, u, 4.75, 1.25, 2.15, tall, TRIM, arched=False)
            sash(w, u, .95, 1.2, 2.3, pane(face, 0, bay+1), TRIM, arched=False)
            if m.detail:
                w.box(u, 7.0, 1.85, .3, .16, TRIM, .12)
                for e in (-1, 1):
                    w.box(u+e*.82, 4.7, .2, .16, 2.3, TRIM, .08)
                m.tri(w.pt(u-.95, 7.16, .27), w.pt(u+.95, 7.16, .27), w.pt(u, 7.66, .27), TRIM)
                m.quad(w.pt(u-.95, 7.16, .27), w.pt(u, 7.66, .27), w.pt(u, 7.66), w.pt(u-.95, 7.16), TRIM)
                m.quad(w.pt(u+.95, 7.16, .27), w.pt(u+.95, 7.16), w.pt(u, 7.66), w.pt(u, 7.66, .27), TRIM)
        width = 3.0 if mid and door else 1.9
        if m.detail:
            w.box(u, 4.2, width, .75, .2, STONE, .38)
            w.panel(u, 5.05, width, .07, IRON, .72)
            for i in range(round(width/.25)+1):
                w.panel(u-width/2+i*width/round(width/.25), 4.4, .045, .65, IRON, .7)
        sash(w, u, 7.98, 1.12, 1.65, pane(face, 2, bay+1), TRIM, arched=False)


def wing(side, e=0.):
    """Outline of the linking range and end pavilion, grown by e."""
    ring = [(8, -7.6-e), (17.1-e, -7.6-e), (17.1-e, -10-e), (27.9+e, -10-e),
            (27.9+e, 10+e), (17.1-e, 10+e), (17.1-e, 7.6+e), (8, 7.6+e)]
    return ring if side > 0 else [(-x, y) for x, y in ring[::-1]]


def wings(m):
    for side in (-1, 1):
        ring = wing(side)
        m.prism(ring, -.8, 10.2, BRICK, cap=False)
        m.prism(wing(side, .1), -.8, .85, STONE)
        if m.detail:
            m.prism(wing(side, .09), 3.72, 3.98, STONE, bottom=True)
        else:
            for w in m.walls(ring):
                w.panel(w.length/2, 3.72, w.length, .26, STONE, .04)
        m.prism(wing(side, .07), 10.2, 11.75, STONE, bottom=True)
        m.prism(wing(side, .38), 11.75, 12.1, TRIM, cap=False, bottom=True)
        m.prism(wing(side, .62), 12.1, EAVE, TRIM, bottom=True)
        if m.detail:
            m.prism(wing(side, .13), 10.72, 10.84, TRIM, bottom=True)

        # The link roof has a narrow level top between two slate slopes.
        a, b = side*8.2, side*PAVILION
        for s in (-1, 1):
            q = [(a, s*8.22, EAVE), (b, s*8.22, EAVE), (b, s*2.15, RIDGE+.03), (a, s*2.15, RIDGE+.03)]
            m.quad(*(q if side*s < 0 else q[::-1]), SLATE)
        m.cap(rectangle((a+b)/2, 0, abs(b-a), 4.3), RIDGE+.03, "858b92")
        hip(m, b, 0, EAVE, 12.0, 21.24, RIDGE-EAVE, SLATE)

        base = 0 if side > 0 else 40
        for w in m.walls(ring):
            nx, ny = w.sn, -w.cs
            if abs(ny) > .9:
                outer = abs(w.a[1]) > 9
                pick = [(i+.5)*w.length/4 for i in range(4)]
                if not outer:
                    # The first metre at the block is hidden by its corner.
                    pick = [(1.0 if ny*side < 0 else .3)+(i+.5)*2.0 for i in range(4)]
                rooms(w, base+(1 if ny > 0 else 2)+(4 if outer else 0), pick)
            elif nx*side > 0 and w.length > 15:
                mid = w.length/2
                rooms(w, base+9, [mid-8.65, mid-6.45, mid+6.45, mid+8.65])
                shelter(w, base+11, mid, False)
                w.box(mid, -.8, 11.9, 2.75, 1.4, STONE, 1.37)
                gable(m, w, mid, 2.55, 6.2, -(27.9-PAVILION))
                for j in range(3 if m.detail else 1):
                    w.box(mid, -.8, 3.2, .4, 1.2-.2*j, STONE, 2.9+.4*j)
        for y in (-9.86, 9.86) if m.detail else ():
            m.box(side*27.76, y, .85, .42, .42, 9.35, STONE, top=False, bottom=False)


def block(m):
    """Taller central mass, with a frieze, deep cornice, balustrade and urns."""
    m.box(0, 0, -.8, 16.6, 17.4, 14.4, BRICK, top=False, bottom=False)
    m.box(0, 0, -.8, 16.8, 17.6, 1.65, STONE, bottom=False)
    m.box(0, 0, 3.72, 16.78, 17.58, .26, STONE)
    m.box(0, 0, 10.2, 16.76, 17.56, .42, STONE)
    m.box(0, 0, 13.6, 16.74, 17.54, 2.3, STONE, top=False)
    m.box(0, 0, 15.9, 17.4, 18.3, .5, TRIM, top=False)
    outer = rectangle(0, 0, 18.2, 19.1)
    inner = rectangle(0, 0, 15.6, 16.5)
    m.prism(outer, 16.4, 16.98, TRIM, cap=False, bottom=True)
    m.cap(outer, 16.98, TRIM, [inner[::-1]])
    m.sides(inner[::-1], 16.62, inner[::-1], 16.98, STONE)
    m.cap(inner, 16.62, DECK)
    if m.detail:
        m.box(0, 0, 13.95, 16.9, 17.7, .14, TRIM)

    x, y = 8.02, 8.47
    balustrade(m, rectangle(0, 0, 2*x, 2*y), 16.98, 1.24, STONE)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*x, sy*y, 16.98, .82, .82, 1.32, TRIM)
            # Each corner carries a close pair. Another urn marks each side.
            for px, py in ((x-.62, y), (x, y-.62)):
                if m.detail:
                    m.box(sx*px, sy*py, 16.98, .7, .7, 1.32, TRIM)
                urn(m, sx*px, sy*py, 18.3, 1.15)
            for px, py in ((x-2.45, y), (x, y-2.5)):
                m.box(sx*px, sy*py, 16.98, .62, .62, 1.32, TRIM)
                urn(m, sx*px, sy*py, 18.3, 1.1)

    for k, w in enumerate(m.walls(rectangle(0, 0, 16.6, 17.4))):
        if k % 2:
            continue                       # the wings meet these two faces
        s = w.length/2
        spots = [s-7.05, s+7.05]
        rooms(w, 21+k, spots)
        for i, u in enumerate(spots):
            sash(w, u, 11.35, 1.12, 1.65, pane(25+k, 0, i), TRIM, arched=False)
            if m.detail:
                roundel(w, u, 7.2, .24, STONE, TRIM, .07, .07, 10)
        if m.detail:
            for i in range(5):              # shallow swags on the frieze
                c = s+(i-2)*2.55
                m.rail([w.pt(c-.95+j*.475, 15.3-.42*(1-((j-2)/2)**2), .13) for j in range(5)],
                       .08, TRIM, 4)
        shelter(w, 31+k, s, True)
        w.box(s, -.8, 11.9, 5.1, 1.4, STONE, 2.55)
        gable(m, w, s, 5.35, 6.04, 0)
        # Low railing across the podium and steps at its two ends.
        balustrade(m, [w.xy(s-5.6, 4.95), w.xy(s+5.6, 4.95)], .6, .85, TRIM, close=False)
        for sign in (-1, 1):
            for j in range(3 if m.detail else 1):
                w.box(s+sign*(6.15+.4*j), -.8, .42, 2.3, 1.2-.2*j, STONE, 2.6)
            m.light(*w.pt(s+sign*3.3, 3.0, 2.6), 6, "ffd39a")


def tower(m):
    # Lower octagon: tall round-headed windows only on the axial faces.
    m.prism(octagon(5.7), 16.62, 17.5, TOWER)
    m.prism(octagon(5.45), 17.5, 23.8, TOWER, cap=False)
    if m.detail:
        m.prism(octagon(5.62), 23.35, 23.55, CROWN, bottom=True)
    m.prism(octagon(5.85), 23.8, 24.35, CROWN, cap=False, bottom=True)
    m.prism(octagon(6.32), 24.35, 25.0, CROWN, cap=DECK, bottom=True)
    for k, w in enumerate(m.walls(octagon(5.45))):
        if k % 2:                           # faces 1, 3, 5, 7 look along x and y
            s = w.length/2
            if m.detail:
                w.arch(s, 18.75, 2.5, 4.35, CROWN, .06, 12)
            w.arch(s, 18.95, 1.9, 3.85, PANE, .11, 12 if m.detail else 6)
            if m.detail:
                for e in (-.32, .32):
                    w.panel(s+e, 18.95, .06, 3.6, TRIM, .15)
                for j in range(1, 5):
                    w.panel(s, 18.95+j*.62, 1.9, .06, TRIM, .155)
                w.box(s, 22.75, .42, .3, .55, CROWN, .1)
                w.box(s, 18.6, 2.75, .4, .17, CROWN, .1)
    rail = octagon(5.42)
    balustrade(m, rail, 25.0, 1.3, CROWN)
    for x, y in rail:
        m.column(x, y, 25.0, .38, 1.42, CROWN, 8 if m.detail else 4)
        urn(m, x, y, 26.42, 1.05)

    # Open bell stage. Dark grilles stand between paired corner piers.
    m.prism(octagon(3.95), 25.0, 27.1, TOWER)
    m.prism(octagon(3.8), 27.1, 28.3, TOWER, roof=octagon(3.45))
    m.prism(octagon(3.2), 28.3, 35.0, TOWER, cap=False)
    m.prism(octagon(3.5), 34.75, 35.3, CROWN, cap=False, bottom=True)
    m.prism(octagon(3.86), 35.3, 36.05, CROWN, bottom=True)
    for w in m.walls(octagon(3.2)):
        s = w.length/2
        if m.detail:
            w.arch(s, 28.9, 1.85, 4.95, CROWN, .06, 12)
        w.arch(s, 29.0, 1.5, 4.65, DARK, .11, 12 if m.detail else 5)
        if m.detail:
            for e in (-.38, 0, .38):
                w.panel(s+e, 29.0, .05, 4.2, IRON, .15)
            for j in range(1, 7):
                w.panel(s, 29.0+j*.6, 1.5, .05, IRON, .155)
            w.box(s, 33.6, .34, .26, .5, CROWN, .1)
    for i in range(8):
        x, y = circle(0, 0, 3.43, 8, pi/8)[i]
        m.box(x, y, 28.3, .5, .62, 6.45, CROWN, pi/8+i*pi/4, top=False, bottom=False)
        if m.detail:
            m.box(x, y, 28.3, .62, .76, .35, CROWN, pi/8+i*pi/4)
            m.box(x, y, 34.3, .62, .76, .45, CROWN, pi/8+i*pi/4)

    # Attic, gold-leaf dome, lit lantern and finial.
    m.prism(octagon(3.28), 36.05, 37.45, TOWER, cap=False)
    m.prism(octagon(3.42), 37.45, 37.72, CROWN, bottom=True)
    dome = [(3.5, 37.72), (3.46, 38.35), (3.22, 39.1), (2.78, 39.8), (2.15, 40.4), (1.3, 40.86)]
    m.lathe(0, 0, dome if m.detail else dome[::2]+dome[-1:], GOLD, 16 if m.detail else 8)
    m.prism(octagon(1.25), 40.7, 41.25, CROWN)
    m.prism(octagon(.98), 41.25, 43.1, CROWN, cap=False)
    m.prism(octagon(1.24), 43.1, 43.55, CROWN, bottom=True)
    for w in m.walls(octagon(.98)):
        w.arch(w.length/2, 41.38, .52, 1.5, window("fff0c4"), .04, 8 if m.detail else 4)
    m.lathe(0, 0, [(1.12, 43.55), (.88, 43.95), (.36, 44.3), (.2, 44.5), (.24, 44.7), (0, 45.06)],
            GOLD, 8)
    m.light(0, 0, 42.2, 7, "ffe3a6")


def build(m):
    wings(m)
    block(m)
    tower(m)
