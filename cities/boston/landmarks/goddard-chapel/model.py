"""Goddard Chapel, Tufts University, 3 The Green, Medford.

+Y runs along the nave toward the Green, +X toward the spired apse.
Z=0 is 43.0 m in the 2021 USGS survey, close to grade at the north door.
Ridges, eaves, tower stages and spire axis were fitted to those returns.
Openings, masonry courses and trim are drawn by eye and simplified.
"""
from math import cos, sin, pi, tau
from random import Random
import numpy as np
import mapbox_earcut as earcut
from art import ashlar, shingle, glass, warm, metal, rectangle, circle
from details import shrub

PLACE = dict(name="Goddard Chapel", at=[-71.11947699084438, 42.40711207802249], angle=-28.3,
             group="civic", view=[1, 1, 11.5, 19.25, 60, -8], detail=75,
             anchor=[-9.7, -10.4, 30],
             replace=[[0, .4, 17.6, 25]],
             clear=[[0, .4, 18.8, 27.6], [-9.7, -10.4, 6.4, 6.4], [13, 4.6, 11, 11]])

STONE = ashlar("9b958b")
TOWER = ashlar("948f87")
DRESSED = "b0a48f"
TILES = ["7d7a77", "8a7f70", "aaa08e", "a68e6c", "747d80", "8f7968"]
ROOF = shingle("a25b4b")
RIDGE = "81473c"
TRIM = "6b4a3e"
DOOR = "9c4a40"
COPPER = metal("7fb3a0")
BRONZE = metal("94674a")
SHADE = "35343a"
DARK = glass("4a525d")
LEAD = "54413b"
GLOW = warm("866349")

RX, RZ = -1.35, 12.55          # nave ridge
WEST, EAST = -8.75, 8.75       # wall faces
NORTH, SOUTH = 13.7, -12.9
WING = 10.05                   # north bay reaches farther east
AX, AY, AR = 13.03, 4.6, 4.62  # centre and apothem of the octagonal apse
TX, TY, TW = -9.7, -10.42, 5.06


def roof_z(x):
    """Main roof: about 45 degrees, relaxing over the cloister."""
    if x < RX:
        return RZ - .93*(RX-x)
    return RZ - .97*(x-RX) if x < 5.55 else 5.86 - .42*(x-5.55)


def slab(m, poly, at, d0, d1, paint, side=None):
    """Extrude an upright polygon of (s, z). `at(s, d)` gives its plan position."""
    pts = np.array(poly, dtype=np.float64)
    tri = earcut.triangulate_float64(pts, np.array([len(poly)], dtype=np.uint32)).reshape(-1, 3)
    for d, flip in ((d0, False), (d1, True)):
        for t in tri:
            a, b, c = [(*at(poly[i][0], d), poly[i][1]) for i in (t[::-1] if flip else t)]
            m.tri(a, b, c, paint)
    for (s, z), (u, w) in zip(poly, poly[1:]+poly[:1]):
        if z == w == 0:
            continue
        m.quad((*at(s, d0), z), (*at(s, d1), z), (*at(u, d1), w), (*at(u, d0), w), side or paint)


def stepped(low, high, height, n, lift=.32):
    """Corbie steps climbing from s=low to s=high over the roof line."""
    out = []
    for i in range(n):
        a, b = (low+(high-low)*k/n for k in (i, i+1))
        z = max(height(a), height(b)) + lift
        out += [(a, z), (b, z)]
    return out


def ring(w, s, z, r, thick, paint, out, n):
    """Flat fan of radiating voussoirs around an arch head."""
    def pt(j, q):
        return w.pt(s+q*cos(pi*j/n), z+q*sin(pi*j/n), out)
    for j in range(n):
        tint = paint if j % 2 or not w.model.detail else "9a8a70"
        w.model.quad(pt(j, r), pt(j, r+thick), pt(j+1, r+thick), pt(j+1, r), tint)


def opening(w, s, z, width, h, pane=DARK, bars=0, rows=0, thick=.3, out=0):
    """Arched opening with a slate voussoir ring, dark reveal and leaded glazing."""
    m, r = w.model, width/2
    n = 14 if width > 2 else 8
    if not m.detail:
        n = 8 if width > 2 else 5
    ring(w, s, z+h-r, r, thick, DRESSED, out+.05, n)
    w.arch(s, z, width, h, SHADE, out+.04, n)
    w.arch(s+.03, z+.08, width*.86, h*.96-.08, pane, out+.07, n)
    if m.detail:
        w.box(s, z-.14, width+.24, .3, .15, DRESSED, out+.1)
        for i in range(bars):
            t = width*.86*((i+1)/(bars+1)-.5)
            top = z+h-r+(max(0, (r*.86)**2-t*t))**.5
            w.panel(s+t, z+.08, .08, top-z-.08, LEAD, out+.1)
        for i in range(rows):
            q = z+(h-.1)*(i+1)/(rows+1)
            over = max(0, q-(z+h-r))
            w.panel(s, q, 2*(max(.01, (r*.86)**2-over**2))**.5, .07, LEAD, out+.1)


def rubble(w, count, z0, top, seed, skip=(), out=.022, peak=12):
    """A few long slate and rust stones break up the grey field."""
    if not w.model.detail:
        return
    rnd = Random(seed)
    for _ in range(count):
        width, h = rnd.uniform(.45, 1.25), rnd.uniform(.16, .38)
        s, z = rnd.uniform(width/2, w.length-width/2), rnd.uniform(z0, peak)
        if z+h > min(top(s-width/2), top(s+width/2)):
            continue
        if any(a-width/2 < s < b+width/2 and c-h < z < d for a, b, c, d in skip):
            continue
        w.panel(s, z, width, h, rnd.choice(TILES), out)


def nave(m):
    # Roof planes stop inside the two parapets. Each has one owner.
    n, s = NORTH-.6, SOUTH+.6
    we, ee = WEST-.28, EAST+.3
    bend, zb = 5.55, roof_z(5.55)
    m.quad((RX, n, RZ), (we, n, roof_z(we)), (we, s, roof_z(we)), (RX, s, RZ), ROOF)
    m.quad((RX, s, RZ), (bend, s, zb), (bend, n, zb), (RX, n, RZ), ROOF)
    m.quad((bend, s, zb), (ee, s, roof_z(ee)), (ee, n, roof_z(ee)), (bend, n, zb), ROOF)
    we2 = WING+.3
    y0 = 9.0
    m.quad((ee, y0, roof_z(ee)), (we2, y0, roof_z(we2)), (we2, n, roof_z(we2)), (ee, n, roof_z(ee)), ROOF)
    # Long walls. The cloister side is set back under the roof.
    z = roof_z(WEST)
    m.quad((WEST, NORTH, 0), (WEST, SOUTH, 0), (WEST, SOUTH, z), (WEST, NORTH, z), STONE)
    m.quad((WING, y0, 0), (WING, NORTH, 0), (WING, NORTH, roof_z(WING)), (WING, y0, roof_z(WING)), STONE)
    m.quad((EAST, y0, 0), (WING, y0, 0), (WING, y0, roof_z(WING)), (EAST, y0, roof_z(EAST)), STONE)
    # Fascia and gutter
    for x, a, b in ((we, s, n), (ee, s, -.2), (we2, y0, n)):
        m.box(x, (a+b)/2, roof_z(x)-.27, .16, b-a, .26, TRIM)
    if m.detail:
        m.box(RX, (n+s)/2, RZ-.05, .26, n-s, .16, RIDGE)

    # Crow-stepped north and south gables
    for y0g, y1g, east in ((NORTH, NORTH-.62, WING), (SOUTH, SOUTH+.62, EAST)):
        west = WEST-.12
        side = 9 if m.detail else 4
        line = [(west, 0), (east+.12, 0)]
        line += [(x, q) for x, q in stepped(east+.12, 5.55, roof_z, 5 if m.detail else 3, .28)]
        line += stepped(5.55, RX+.62, roof_z, side, .3)
        line += [(RX+.62, 13.65), (RX-.62, 13.65)]
        line += stepped(RX-.62, west, roof_z, side+1, .3)
        if y0g == NORTH:
            slab(m, line, lambda s, d: (s, d), y1g, y0g, STONE, DRESSED if m.detail else None)
        else:
            slab(m, line, lambda s, d: (s, d), y0g, y1g, STONE, DRESSED if m.detail else None)
        # Squared apex stone
        m.box(RX, (y0g+y1g)/2, 13.65, .82, .74, .62, DRESSED)


def north_front(m):
    w = m.wall((WING, NORTH), (WEST, NORTH))
    c = WING-RX
    opening(w, c, 3.55, 3.7, 4.5, GLOW, 3, 3, .5)
    w.panel(c, 10.2, .9, .5, SHADE, .05)
    w.box(c, 10.72, 1.5, .3, .18, DRESSED, .05)
    opening(w, 2.75, .25, 1.0, 2.9, "50352f", 0, 0, .28)
    for s in (5.2, 6.05, 13.7, 14.55):
        w.panel(s, 1.25, .46, 1.25, SHADE, .045)
        if m.detail:
            w.box(s, 2.5, .72, .24, .2, DRESSED, .05)
    if m.detail:
        w.box(2.75, .11, 1.7, .9, .16, DRESSED, .4)
        w.box(c, 3.35, 4.6, .34, .2, DRESSED, .1)
    rubble(w, 210, .3, lambda s: roof_z(WING-s)-.2, 3,
           [(c-2.5, c+2.5, 3.2, 8.7), (2, 3.5, 0, 3.6), (4.8, 6.5, 1, 2.8), (13.3, 15, 1, 2.8), (c-.8, c+.8, 10, 11)])
    # Red side door on the short return
    e = m.wall((WING, 9), (WING, NORTH))
    opening(e, 2.1, .12, 1.3, 2.65, DOOR, 0, 0, .3)
    rubble(e, 26, .3, lambda s: 3.8, 4, [(1.1, 3.1, 0, 3.2)], peak=4)


def south_front(m):
    w = m.wall((WEST, SOUTH), (EAST, SOUTH))
    c = RX-WEST
    opening(w, c, 3.55, 4.5, 4.35, DARK, 2, 3, .52)
    for i in range(4):
        opening(w, c+(i-1.5)*1.18, 1.05, .78, 1.95, GLOW if i == 2 else DARK, 0, 1, .2)
    if m.detail:
        w.box(c, 3.36, 5.4, .36, .2, DRESSED, .1)
        # wrought tie plate below the peak
        w.box(c, 9.55, .15, .12, 1.25, SHADE, .06)
        w.box(c, 10.05, .75, .12, .16, SHADE, .07)
        w.box(1.8, .2, .14, .16, 6.3, TRIM, .08)
    # Open end of the cloister
    opening(w, 16.05, .4, 1.7, 2.9, SHADE, 0, 0, .3)
    rubble(w, 200, .3, lambda s: roof_z(WEST+s)-.2, 7,
           [(c-2.9, c+2.9, .8, 8.6), (14.9, 17.2, 0, 3.8), (0, 1.9, 0, 9), (c-.5, c+.5, 9.4, 11)])


def west_side(m):
    # The small cross gable carries its own broad round-headed window.
    y, half, face, peak = 4.1, 2.95, WEST-.42, 9.0
    base = 5.95

    def height(t):
        return peak - 1.0*abs(t-y)
    k = 5 if m.detail else 3
    line = [(y+half, 0), (y-half, 0)]
    line += stepped(y-half, y-.35, height, k, .22)
    line += [(y-.35, 9.55), (y+.35, 9.55)]
    line += stepped(y+.35, y+half, height, k, .22)
    slab(m, line, lambda s, d: (d, s), face, face+.55, STONE, DRESSED if m.detail else None)
    inner = RX-(RZ-peak)/.93
    foot = RX-(RZ-base)/.93
    for sign in (-1, 1):
        t = y+sign*(half+.05)
        q = [(face+.5, y, peak), (inner, y, peak), (foot, t, base), (face+.5, t, base)]
        m.quad(*(q if sign > 0 else q[::-1]), ROOF)
    w = m.wall((face, y+half), (face, y-half))
    opening(w, half, 1.9, 3.5, 3.9, DARK, 2, 2, .46)
    if m.detail:
        w.box(half, 1.72, 4.3, .34, .2, DRESSED, .1)
        for i in (-1, 0, 1):
            w.box(half+i*1.05, .95, .6, .14, .55, SHADE, .02)
    rubble(w, 40, .4, lambda s: height(y+half-s)-.3, 11, [(.6, 5.3, .8, 6.4)], peak=9)
    w = m.wall((WEST, NORTH), (WEST, TY+TW/2))
    for s, a, z, h, lit in ((2.1, .5, 1.5, 1.35, 0), (2.95, .5, 1.5, 1.35, 1),
                            (5.0, .5, 1.5, 1.35, 0), (5.85, .5, 1.5, 1.35, 0),
                            (14.3, .95, 1.6, 2.9, 0), (16.4, .95, 1.6, 2.9, 1),
                            (18.5, .95, 1.6, 2.9, 0)):
        opening(w, s, z, a, h, GLOW if lit else DARK, 0, 2 if h > 2 else 0, .2)
    rubble(w, 170, .5, lambda s: 5.0, 13,
           [(1.6, 3.5, 1.2, 3.2), (4.5, 6.4, 1.2, 3.2), (6.6, 12.6, 0, 9), (13.5, 19.4, 1.3, 4.9)], peak=5.2)


def cloister(m):
    """Three open arches between the apse and the south gable, above a stair."""
    y0, y1, floor = SOUTH+.62, -.25, .42
    back, top = 5.95, roof_z(EAST)-.05
    m.quad((back, y0, floor), (EAST, y0, floor), (EAST, y1, floor), (back, y1, floor), "655e57")
    m.quad((back, y0, floor), (back, y1, floor), (back, y1, 5.5), (back, y0, 5.5), ashlar("6b645d"))
    m.quad((back, y1, floor), (EAST, y1, floor), (EAST, y1, top), (back, y1, top), STONE)
    m.quad((back, y0, 4.35), (back, y1, 4.35), (EAST, y1, 4.35), (EAST, y0, 4.35), "6c4d3e")
    w = m.wall((EAST, SOUTH), (EAST, .35))
    m.quad((EAST, SOUTH, 0), (EAST, .35, 0), (EAST, .35, floor), (EAST, SOUTH, floor), STONE)
    span, r, spring = 3.72, 1.42, 2.35
    first = 2.75
    n = 10 if m.detail else 6
    # Wall face with three real openings, given as one outline with teeth.
    poly = [(0, floor)]
    for i in range(3):
        s = first+i*span
        poly += [(s-r, floor), (s-r, spring)]
        poly += [(s-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(1, n)]
        poly += [(s+r, spring), (s+r, floor)]
    poly += [(w.length, floor), (w.length, top), (0, top)]
    slab(m, poly, lambda s, d: w.xy(s, d), 0, -.62, STONE)
    for i in range(3):
        s = first+i*span
        ring(w, s, spring, r, .42, DRESSED, .04, n)
        if m.detail:
            for sign in (-1, 1):
                w.box(s+sign*(r+.16), spring-.22, .42, .74, .22, DRESSED, -.28)
            m.light(7.5, SOUTH+s, 2.3, 2.7, "ffbd78")
    rubble(w, 70, .6, lambda s: top-.1, 17,
           [(first+i*span-1.9, first+i*span+1.9, 0, 4.3) for i in range(3)], peak=4.4)
    b = m.wall((back, SOUTH), (back, .35))
    opening(b, first+span, floor, 1.75, 3.0, DOOR, 1, 0, .28)
    for i in (0, 2):
        opening(b, first+i*span, 1.6, 1.0, 2.0, GLOW if i else DARK, 0, 1, .2)
    # Steps descend to the paved landing.
    y, width = SOUTH+first+1.5*span, 5.9
    for i in range(6 if m.detail else 3):
        q = i if m.detail else 2*i+.5
        run = .36 if m.detail else .72
        m.box(EAST+.02+(i+.5)*run, y, 0, run, width, .3-.19*q if abs(.3-.19*q) > .1 else .12, "b8b0a2", bottom=False)
    if m.detail:
        for sign in (-1, 1):
            a = y+sign*(width/2+.18)
            m.box(EAST+1.1, a, 0, 2.2, .34, .55, STONE, top=DRESSED, bottom=False)


def octagon(r):
    """Apothem radius, flat faces toward +X and +-Y."""
    return circle(AX, AY, r/cos(pi/8), 8, pi/8)


def apse(m):
    eave, peak = 4.32, 8.85
    walls = octagon(AR)
    for i, (a, b) in enumerate(zip(walls, walls[1:]+walls[:1])):
        if i in (2, 3, 4):
            continue        # joined to the arm
        m.quad((*a, 0), (*b, 0), (*b, eave), (*a, eave), STONE)
        w = m.wall(a, b)
        s = w.length/2
        for j in (-1, 1):
            opening(w, s+j*.62, 1.15, .82, 2.25, GLOW if (i, j) in ((0, 1), (6, -1), (1, -1)) else DARK, 1, 3, .22)
        rubble(w, 26, .4, lambda s: 4.1, 20+i, [(.7, w.length-.7, .9, 3.7)], peak=4.1)
        if m.detail:
            w.box(s, 4.08, w.length+.1, .2, .16, DRESSED, .06)
    # Straight arm back to the nave
    x1 = AX-AR*.414
    for sign in (-1, 1):
        y = AY+sign*AR
        a, b = ((EAST if sign > 0 else 8.1), y), (x1, y)
        a, b = (a, b) if sign < 0 else (b, a)
        m.quad((*a, 0), (*b, 0), (*b, eave), (*a, eave), STONE)
        # Keep the arm just under the bellcast so the two roofs meet in a valley.
        last = None
        for d, z in ((0, peak), (2.6, 6.2), (2.94, 5.86), (3.7, 5.12), (AR+.3, eave-.05)):
            west = RX+(RZ-z)/.97 if z >= 5.86 else 5.55+(5.86-z)/.42
            row = (west, AY+sign*d, z), (AX-.414*d+.12, AY+sign*d, z)
            if last:
                q = (last[0], last[1], row[1], row[0])
                m.quad(*(q[::-1] if sign > 0 else q), ROOF)
            last = row
    # Bellcast roof sweeps from the eaves into the slender spire.
    curve = [(AR+.3, eave-.05), (3.75, 5.3), (2.75, 6.35), (1.95, 7.45), (1.4, 8.6), (1.08, 9.75)]
    if not m.detail:
        curve = [curve[i] for i in (0, 2, 3, 5)]
    for (r, z), (q, t) in zip(curve, curve[1:]):
        m.sides(octagon(r), z, octagon(q), t, ROOF)
    m.sides(octagon(AR+.3), eave-.3, octagon(AR+.3), eave-.05, TRIM)
    m.sides(octagon(1.12), 9.7, octagon(1.12), 10.15, BRONZE)
    m.sides(octagon(.84), 10.15, octagon(.84), 10.95, SHADE)
    if m.detail:
        m.cap(octagon(1.12), 10.15, BRONZE)
        for x, y in octagon(.94):
            m.column(x, y, 10.15, .13, .8, BRONZE, 5)
    m.sides(octagon(1.22), 10.9, octagon(1.02), 11.45, ROOF)
    m.cap(octagon(1.22)[::-1], 10.9, TRIM)
    m.sides(octagon(1.02), 11.45, octagon(.3), 17.0, ROOF)
    m.sides(octagon(.34), 17.0, octagon(.02), 19.2, COPPER)


def tower(m):
    shaft = rectangle(TX, TY, TW, TW)
    m.prism(shaft, 0, 24.95, TOWER, cap="77736d")
    h = TW/2
    # Corner piers, sloping slate skirts and a stepped central block
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(TX+a*(h-.55), TY+b*(h-.55), 24.95, 1.1, 1.1, 1.4, TOWER, top=DRESSED, bottom=False)
            m.box(TX+a*1.24, TY+b*1.24, 24.95, .72, .72, 2.25, TOWER, top=DRESSED, bottom=False)
    m.box(TX, TY, 24.95, 1.76, 3.36, 2.98, TOWER, top=DRESSED, bottom=False)
    for sign in (-1, 1):
        m.box(TX+sign*1.28, TY, 24.95, .8, 1.76, 2.98, TOWER, top=DRESSED, bottom=False)
    m.box(TX, TY, 27.93, .46, .46, .45, DRESSED, bottom=False)
    m.box(TX, TY, 28.38, .16, .16, .8, SHADE, bottom=False)
    m.box(TX, TY, 28.68, .16, .62, .16, SHADE)
    for i, w in enumerate(m.walls(shaft)):
        s = w.length/2
        m.quad(w.pt(1.1, 24.98, .06), w.pt(w.length-1.1, 24.98, .06),
               w.pt(w.length-1.1, 26.0, -.84), w.pt(1.1, 26.0, -.84), shingle("80797a"))
        for j in (-1, 0, 1):
            opening(w, s+j*1.02, 20.75, .62, 3.35, SHADE, 0, 0, .19)
            if m.detail:
                # louvres
                for q in range(7):
                    w.panel(s+j*1.02, 21.0+q*.38, .5, .09, "66625f", .1)
                w.panel(s+j*.42, 26.75, .2, .42, SHADE, -.82)
        for z in ((8.7, 14.6) if i in (0, 3) else (14.6,)):
            opening(w, s, z, .5, 1.7, SHADE, 0, 0, .16)
        if m.detail:
            w.box(s, 20.35, w.length+.12, .16, .2, DRESSED, .03)
        rubble(w, 150, .5, lambda s: 24.6, 30+i,
               [(.9, 4.2, 20.3, 24.6), (s-.6, s+.6, 8.3, 10.8), (s-.6, s+.6, 14.2, 16.7), (1.2, 3.8, 0, 4.1)], peak=24.6)
    # Round-headed door on the west face, toward Ballou Hall
    w = m.wall(shaft[3], shaft[0])
    opening(w, w.length/2, .45, 1.6, 2.85, "5d3b32", 1, 0, .34)
    m.light(*w.xy(w.length/2, 1.2), 3.7, 6, "ffbf80")
    if m.detail:
        for i in range(2):
            w.box(w.length/2, 0, 2.5-.4*i, 1.3-.5*i, .26+.18*i, DRESSED, .4)


def build(m):
    nave(m)
    west_side(m)
    cloister(m)
    apse(m)
    north_front(m)
    south_front(m)
    tower(m)
    if m.detail:
        # Clipped planting along the apse and the south front
        for i in range(-3, 4):
            a = i*pi/8
            r = .62+.13*(i % 3)
            shrub(m, AX+6.0*cos(a), AY+6.0*sin(a), -.5, r, "5d8a50", 8)
        for i in range(5):
            shrub(m, -4.4+i*1.5, SOUTH-1.15, -.45, .5+.12*(i % 2), "6a9455", 7)
        for x in (1.2, 9.4):
            m.light(x, NORTH+1.2, 3.2, 7, "ffbf80")
