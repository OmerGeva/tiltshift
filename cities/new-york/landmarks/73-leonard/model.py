"""73 Leonard Street, a three-bay marble store and loft building of 1864-66."""
from math import sin, cos, pi

from art import brick, glass, metal, warm, window

PLACE = dict(name="73 Leonard Street", at=[-74.00518759, 40.71764135], angle=-30.9,
             group="building", detail=60, view=[0, -13, 14, 20.3, 54, -30],
             anchor=[0, 0, 26], replace=[[0, 0, 4, 10]])

W, FRONT, MAIN, REAR = 3.66, -14.63, 11.72, 14.63
FACE = FRONT+.34                      # glazing plane behind the marble order
MARBLE, LIGHT, SHADE = "cbc6b9", "d8d3c6", "b3ada0"
IRON = "c2beb1"
CORNICE = "b9b4a7"
SIDE = brick("8f6f60")
ROOF = "5a5b60"
COPING = "a9a59c"
BLACK = metal("33373a")
SASH = "3f4344"
PANES = [glass(c) for c in ("3e4c57", "475763", "36434d")]
BAYS = (-2.06, 0, 2.06)
OPEN = 1.6
# Sill course elevation and window head for the second to fifth stories.
FLOORS = [(5.35, 9.55), (10.1, 13.9), (14.4, 17.95), (18.4, 21.65)]
LIT = {(0, 2): warm("e4b777"), (2, 0): window("a88f6b"), (3, 1): warm("d8a765")}
REAR_LIT = {(1, 0), (2, 2)}


def deck(y):
    """Surveyed fall of the main roof, from the street to the rear."""
    return 23.75-(y-FRONT)*1.35/(MAIN-FRONT)


def shell(m):
    a, b = deck(FACE), deck(MAIN)
    front, back = [(-W, FACE), (W, FACE)], [(W, MAIN), (-W, MAIN)]
    m.quad((*front[0], 0), (*front[1], 0), (*front[1], a), (*front[0], a), MARBLE)
    m.quad((*front[1], 0), (*back[0], 0), (*back[0], b), (*front[1], a), SIDE)
    m.quad((*back[0], 0), (*back[1], 0), (*back[1], b), (*back[0], b), SIDE)
    m.quad((*back[1], 0), (*front[0], 0), (*front[0], a), (*back[1], b), SIDE)
    m.quad((*front[0], a), (*front[1], a), (*back[0], b), (*back[1], b), ROOF)
    for x in (-W+.03, W-.03):
        m.box(x, FRONT+.9, 0, .08, 1.2, deck(FACE)+.4, MARBLE, bottom=False)
    # Low party walls follow the roof fall.
    for x in (-W+.14, W-.14):
        p, q = x-.14, x+.14
        for u, v, reverse in ((p, p, True), (q, q, False)):
            path = [(u, FACE, a), (v, MAIN, b), (v, MAIN, b+.42), (u, FACE, a+.42)]
            m.quad(*(path[::-1] if reverse else path), SIDE)
        m.quad((p, FACE, a+.42), (q, FACE, a+.42), (q, MAIN, b+.42),
               (p, MAIN, b+.42), COPING)
    m.box(0, MAIN-.12, b-.02, 2*W-.56, .24, .24, COPING, bottom=False)


def opening(m, wall, s, z, head):
    """Rounded upper corners cut from the flat marble lintel."""
    r, n = .34, 4 if m.detail else 2
    for side in (-1, 1):
        x, top = s+side*OPEN/2, head
        arc = [(x-side*r*(1-cos(pi/2*i/n)), top-r*(1-sin(pi/2*i/n)))
               for i in range(n+1)]
        for (a, b), (c, d) in zip(arc, arc[1:]):
            points = [wall.pt(x, top), wall.pt(a, b), wall.pt(c, d)]
            m.tri(*(points if side < 0 else points[::-1]), LIGHT)
            soffit = [wall.pt(a, b), wall.pt(a, b, -.3), wall.pt(c, d, -.3), wall.pt(c, d)]
            m.quad(*(soffit if side < 0 else soffit[::-1]), SHADE)


def upper(m, wall, glazing):
    mid = wall.length/2
    for floor, (z, head) in enumerate(FLOORS):
        nxt = FLOORS[floor+1][0] if floor < 3 else 22.05
        # Lintel zone in line with the pilasters, then the continuous sill.
        wall.box(mid, head, 2*W-.02, .3, nxt-head, MARBLE, -.15)
        for bay, x in enumerate(BAYS):
            s = mid+x
            glazing.panel(s, z+.3, OPEN, head-z-.3,
                          LIT.get((floor, bay), PANES[(floor*2+bay) % 3]), .035)
            opening(m, wall, s, z, head)
            half = z+.3+(head-z-.3)*.52
            glazing.box(s, half, OPEN, .1, .11, SASH, .09)
            if m.detail:
                glazing.box(s, z+.3, .06, .07, head-z-.32, SASH, .075)
                for side in (-1, 1):
                    glazing.box(s+side*(OPEN/2-.06), z+.3, .12, .12, head-z-.3, SASH, .08)
        for s in (mid-1.03, mid+1.03, mid-2.98, mid+2.98):
            w = .46 if abs(s-mid) < 2 else .24
            wall.box(s, z+.2, w, .3, head-z-.2, MARBLE, -.15)
            if m.detail:
                wall.box(s, z+.24, w+.06, .14, .3, LIGHT, .03)
                wall.box(s, z+.54, w*.6, .1, head-z-1.35, LIGHT, .03)
                wall.box(s, head-.72, w+.06, .18, .1, LIGHT, .04)
                wall.box(s, head-.62, w+.16, .26, .2, LIGHT, .05)
        # Sill courses return over the quoins with small end consoles.
        wall.box(mid, z-.12, 2*W, .56, .18, LIGHT, .1)
        wall.box(mid, z+.06, 2*W-.1, .42, .16, MARBLE, .05)
        if m.detail:
            wall.box(mid, z-.27, 2*W-.15, .34, .15, SHADE, .06)
            for s in (.24, wall.length-.24):
                wall.box(s, z-.52, .28, .3, .4, LIGHT, .1)
        for s in (.28, wall.length-.28):
            wall.box(s, z+.2, .54, .3, nxt-z-.3, SHADE, -.15)
            count = 7 if m.detail else 4
            pitch = (nxt-z-.5)/count
            for i in range(count):
                w = .54 if i % 2 == 0 else .42
                edge = w/2 if s < mid else wall.length-w/2
                wall.box(edge, z+.24+i*pitch, w, .16, pitch*.76, LIGHT, .05)


def storefront(m, wall, glazing):
    mid = wall.length/2
    wall.box(mid, 0, 2*W-.04, .42, .34, "8b8a84", -.12)
    wall.box(mid, 4.35, 2*W-.02, .34, .62, IRON, -.13)
    wall.box(mid, 4.93, 2*W, .62, .16, IRON, .1)
    if m.detail:
        wall.box(mid, 4.78, 2*W-.1, .4, .15, SHADE, .02)
        wall.box(mid, 4.43, 2*W-.6, .06, .07, LIGHT, .05)
    for s in (.27, wall.length-.27):
        wall.box(s, .34, .5, .36, 4.02, IRON, -.14)
        if m.detail:
            wall.box(s, .34, .56, .46, .4, SHADE, -.12)
            wall.box(s, .95, .3, .1, 2.9, LIGHT, .05)
            wall.box(s, 4.1, .58, .46, .16, LIGHT, -.1)
    # Two plain iron columns divide shop, loft door and service door.
    for x in (-1.03, 1.03):
        px, py = wall.xy(mid+x, -.05)
        m.column(px, py, .34, .19, 3.92, IRON, 12 if m.detail else 6, upper=.165, cap=False)
        if m.detail:
            m.column(px, py, .34, .26, .16, SHADE, 12)
            m.column(px, py, 4.1, .24, .14, LIGHT, 12)
    dark = glass("35414a")
    west, door, east = (mid+x for x in BAYS)
    glazing.panel(west, 1.05, 1.62, 2.05, dark, .04)
    glazing.panel(west, 3.2, 1.62, 1.1, window("9a8260"), .04)
    glazing.box(west, .34, 1.66, .16, .7, "596062", .08)
    glazing.box(west, 3.08, 1.66, .14, .13, SASH, .08)
    for s in (door, east):
        glazing.panel(s, .34, 1.62, 2.7, "454c4e", .04)
        glazing.panel(s, 3.2, 1.55, 1.08, dark, .04)
        glazing.box(s, 3.04, 1.66, .16, .15, SASH, .08)
    if m.detail:
        glazing.box(west, 1.05, .07, .1, 3.25, SASH, .07)
        for s in (door, east):
            glazing.box(s, .34, .05, .06, 2.68, "25292b", .06)
            for side in (-.38, .38):
                glazing.panel(s+side, 1.35, .5, 1.45, dark, .075)
                glazing.box(s+side, .55, .5, .05, .55, "555d5f", .065)
        for i in range(2):
            wall.box((door+east)/2, 0, 3.5, .3, .32-.15*i, "9b9992", .24+.28*i)


def crown(m, wall):
    mid = wall.length/2
    wall.box(mid, 22.05, 2*W-.02, .34, 1.45, CORNICE, -.13)
    wall.box(mid, 22.05, 2*W, .5, .13, LIGHT, .04)
    wall.box(mid, 23.45, 2*W, 1.1, .22, CORNICE, .3)
    wall.box(mid, 23.67, 2*W, 1.32, .16, LIGHT, .38)
    wall.box(mid, 23.83, 2*W, 1.44, .2, CORNICE, .42, top=COPING)
    brackets = (.24, 2.63, 4.69, wall.length-.24)
    for s in brackets:
        wall.box(s, 22.5, .3, .62, .95, LIGHT, .32)
        if m.detail:
            wall.box(s, 22.15, .22, .34, .35, CORNICE, .2)
            wall.box(s, 23.83, .36, 1.52, .3, LIGHT, .42)
    if m.detail:
        # Pendant fretwork frieze between the four larger brackets.
        for i in range(25):
            s = .54+i*(wall.length-1.08)/24
            if min(abs(s-b) for b in brackets) > .22:
                wall.box(s, 22.3, .12, .12, .3, SHADE, .09)
        for a, b in zip(brackets, brackets[1:]):
            wall.box((a+b)/2, 22.66, b-a-.34, .12, .1, SHADE, .1)
            n = 2 if b-a < 2.2 else 3
            for i in range(n):
                wall.box(a+(b-a)*(i+1)/(n+1), 23.0, .16, .5, .45, CORNICE, .26)
    # Blank segmental pediment, closed at the back where it shows from above.
    n = 12 if m.detail else 6
    arc = [(-1.3*cos(pi*i/n), 24.03+.94*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(arc, arc[1:]):
        for out, reverse in ((.88, True), (.5, False)):
            p = [wall.pt(mid, 24.03, out), wall.pt(mid+a, b, out), wall.pt(mid+c, d, out)]
            m.tri(*(p[::-1] if reverse else p), CORNICE)
        m.quad(wall.pt(mid+a, b, 1.06), wall.pt(mid+c, d, 1.06),
               wall.pt(mid+c, d, .5), wall.pt(mid+a, b, .5), LIGHT)
        if m.detail:
            e, f, g, h = a*.86, 24.03+(b-24.03)*.84, c*.86, 24.03+(d-24.03)*.84
            m.quad(wall.pt(mid+e, f, 1.06), wall.pt(mid+g, h, 1.06),
                   wall.pt(mid+c, d, 1.06), wall.pt(mid+a, b, 1.06), LIGHT)


def escape(m, wall):
    """Slim iron balconies on the west and centre bays."""
    left, right = .95, 4.45
    for i, (z, _) in enumerate(FLOORS):
        z += .3
        wall.box((left+right)/2, z, right-left, .85, .07, BLACK, .82)
        corners = [(left, .4), (left, 1.24), (right, 1.24), (right, .4)]
        for h in (.5, .95):
            for a, b in zip(corners, corners[1:]):
                m.wire(wall.pt(a[0], z+h, a[1]), wall.pt(b[0], z+h, b[1]), .025, BLACK)
        if m.detail:
            for j in range(15):
                s = left+(right-left)*j/14
                m.wire(wall.pt(s, z, 1.24), wall.pt(s, z+.95, 1.24), .014, BLACK)
            for s in (left+.2, right-.2):
                m.wire(wall.pt(s, z-.7, .12), wall.pt(s, z, 1.15), .025, BLACK)
        if i < 3:
            top = FLOORS[i+1][0]+.3
            for out in (.72, 1.08):
                m.wire(wall.pt(1.6, z, out), wall.pt(3.7, top, out), .035, BLACK)
            for j in range(1, 12 if m.detail else 0):
                t = j/12
                m.wire(wall.pt(1.6+2.1*t, z+(top-z)*t, .72),
                       wall.pt(1.6+2.1*t, z+(top-z)*t, 1.08), .022, BLACK)
    if m.detail:
        for s in (1.4, 1.75):
            m.wire(wall.pt(s, 2.9, 1.28), wall.pt(s, 6.5, 1.28), .025, BLACK)
        for j in range(11):
            m.wire(wall.pt(1.4, 3.05+j*.32, 1.28), wall.pt(1.75, 3.05+j*.32, 1.28), .016, BLACK)


def rear(m):
    # One low rear extension leaves the light court open above it.
    m.box(0, (MAIN+REAR)/2, 0, 2*W, REAR-MAIN, 6.65, SIDE, top=ROOF, bottom=False)
    m.box(0, REAR-.12, 6.65, 2*W, .24, .7, SIDE, top=COPING, bottom=False)
    wall = m.wall((W, MAIN), (-W, MAIN))
    for floor, z in enumerate((7.6, 11.4, 15.2, 18.9)):
        for bay in range(3):
            s = wall.length*(bay+.5)/3
            lit = (floor, bay) in REAR_LIT
            wall.panel(s, z, 1.15, 2.2, window("a68c67") if lit else PANES[bay], .05)
            wall.box(s, z-.16, 1.4, .2, .16, COPING, .06)
            if m.detail:
                wall.box(s, z+2.2, 1.4, .14, .22, COPING, .03)
                wall.box(s, z+1.08, 1.15, .08, .08, SASH, .08)


def rooftop(m):
    # A quiet dark membrane with a slightly raised repair field and short pipes.
    z = deck(-1.5)
    m.box(-.9, -4.4, deck(-4.4), 1.5, .13, .22, "d5d5cf", bottom=False)
    m.box(-.2, -4.9, deck(-4.9), .13, 1.1, .22, "d5d5cf", bottom=False)
    m.box(2.35, 3.4, deck(3.4)-.04, 1.1, 1.5, .5, "6c6d70", top="777a7d", bottom=False)
    if m.detail:
        for y in (-4.1, 3.3):
            m.box(-.3, y, deck(y)-.02, 4.7, .1, .07, "6b6c70", bottom=False)
        for y in (-9, -6.6, -3.8, -1, 2, 5):
            m.box(-W+.38, y, deck(y)-.02, .24, .34, .62, "d0cec7", bottom=False)
        x0, x1, y0, y1 = 1.75, 2.95, 2.6, 4.2
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for x, y in ring:
            m.wire((x, y, deck(y)), (x, y, z+.9), .025, BLACK)
        for (a, b), (c, d) in zip(ring, ring[1:]):
            m.wire((a, b, z+.9), (c, d, z+.9), .025, BLACK)


def build(m):
    shell(m)
    wall = m.wall((-W, FRONT), (W, FRONT))
    glazing = m.wall((-W, FACE), (W, FACE))
    storefront(m, wall, glazing)
    upper(m, wall, glazing)
    crown(m, wall)
    escape(m, wall)
    rear(m)
    rooftop(m)
