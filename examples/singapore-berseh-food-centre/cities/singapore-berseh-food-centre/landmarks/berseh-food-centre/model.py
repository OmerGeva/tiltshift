"""Berseh Food Centre, 166 Jalan Besar. Five tiled gables over an open hawker hall.

X runs south along Jalan Besar, Y runs away from it. The street is on -Y,
Jalan Berseh on -X and Kelantan Road on +X. Signs stay blank.
"""
from math import cos, sin, tau
from art import glass, metal, shingle, warm


PLACE = dict(name="Berseh Food Centre", at=[103.856879, 1.307419], angle=-122.87,
             group="attraction", view=[0, -3, 4.2, 20.05, 56, 176], detail=62,
             replace=[[[-23.1, -12.3], [26.5, -12.3], [26.5, -3.4],
                       [30.5, -3.4], [30.5, 12.3], [-23.1, 12.3]]],
             lot=dict(ground=[[-25.7, -15.2], [31.3, -15.2], [31.3, 12.7], [-24.8, 12.7],
                             [-24.8, -2.9], [-25.7, -2.9]], surface="plaza"))

TILE = shingle("a94a42")
RIDGE = "bb5b50"
FASCIA = "94302d"
SOFFIT = "6b4a46"
WALL = "aaa7a3"
PALE = "c6c3be"
TRIM = "8a8885"
SLAT = "d3d1cc"
LOUVRE = "85847f"
SHADE = "3d3e40"
DECK = "8f8e8a"
RED = "bb3630"
RED_LIGHT = "cf4a38"
SIGN = "c23a33"
STEEL = metal("a9adae")
DARK = glass("34404a")
OCULUS = glass("6d8c84")

FRONT, BACK = -12.3, 12.3
CORE = -9.2
ROOF = 7.5
EAVE, PEAK = 8.0, 10.75

# Centre, width, rear end. Google's five rows, with hidden ends completed.
GABLES = [(-19.8, 7.4, 12.45), (-9.75, 6.9, 12.45), (.05, 6.9, -1.45),
          (9.85, 6.9, -1.45), (19.8, 7.3, 12.45)]
COLUMNS = [-22.3, -17.3, -12.2, -7.3, -2.4, 2.5, 7.4, 12.3, 17.3, 22.2, 26.1]


def slope(m, a, b, c, d, under=True):
    """One thin tiled plane. a-b is the low edge, c-d the high one."""
    drop = lambda p: (p[0], p[1], p[2]-.24)
    m.quad(a, b, c, d, TILE)
    m.quad(drop(a), drop(b), b, a, FASCIA)
    m.quad(drop(b), drop(c), c, b, FASCIA)
    m.quad(drop(d), drop(a), a, d, FASCIA)
    if under:
        m.quad(drop(d), drop(c), drop(b), drop(a), SOFFIT)


def disc(m, wall, s, z, r, tint, out, n):
    centre = wall.pt(s, z, out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(centre, wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), tint)


def gable(m, x, width, rear):
    h, front = width/2, -12.5
    pitch = (PEAK-EAVE)/h
    slope(m, (x-h, rear, EAVE), (x-h, front, EAVE), (x, front, PEAK), (x, rear, PEAK))
    slope(m, (x+h, front, EAVE), (x+h, rear, EAVE), (x, rear, PEAK), (x, front, PEAK))
    # Pediment, clerestory and rear wall sit well inside the overhangs.
    k = h-.78
    y0, y1 = front+1, rear-.55
    shoulder = EAVE-.22+pitch*.78
    top = PEAK-.22
    for wall in (m.wall((x-k, y0), (x+k, y0)), m.wall((x+k, y1), (x-k, y1))):
        wall.panel(k, ROOF, 2*k, shoulder-ROOF, WALL, 0)
        m.tri(wall.pt(0, shoulder), wall.pt(2*k, shoulder), wall.pt(k, top), WALL)
    for wall in (m.wall((x-k, y1), (x-k, y0)), m.wall((x+k, y0), (x+k, y1))):
        n = round(wall.length/2.45)
        wall.panel(wall.length/2, ROOF, wall.length, shoulder-ROOF, SHADE, 0)
        for i in range(n+1):
            s = .12+(wall.length-.24)*i/n
            if m.detail:
                wall.box(s, ROOF, .2, .2, shoulder-ROOF-.1, PALE, .08, top=False)
                if i < n:
                    m.wire(wall.pt(s, ROOF+.1, .06), wall.pt(s+wall.length/n/2, shoulder-.15, .06), .05, PALE)
                    m.wire(wall.pt(s+wall.length/n/2, shoulder-.15, .06),
                           wall.pt(s+wall.length/n, ROOF+.1, .06), .05, PALE)
    face = m.wall((x-k, y0), (x+k, y0))
    base, tip = 7.94, top-.42
    half = k-.42
    reach = lambda z: half if z < 8.32 else half*(tip-z)/(tip-8.32)
    m.quad(face.pt(k-half, base, .05), face.pt(k+half, base, .05),
           face.pt(k+half, 8.32, .05), face.pt(k-half, 8.32, .05), LOUVRE)
    m.tri(face.pt(k-half, 8.32, .05), face.pt(k+half, 8.32, .05), face.pt(k, tip, .05), LOUVRE)
    if m.detail:
        for i in range(12):
            z = base+.05+i*.175
            w = reach(z+.08)
            if w > .15:
                face.panel(k, z, 2*w, .085, SLAT, .085)
        for s in (-.52, .52):
            face.panel(k+s, base, .07, 1.62, PALE, .11)
    disc(m, face, k, 8.47, .55, PALE, .13, 16 if m.detail else 8)
    disc(m, face, k, 8.47, .43, OCULUS, .16, 16 if m.detail else 8)
    m.beam((x, front-.03, PEAK+.02), (x, rear+.03, PEAK+.02), .13, RIDGE, 5 if m.detail else 3)
    if m.detail:
        # Pantile courses along the slope, and brackets under the verge.
        n = round((rear-front)/.82)
        for i in range(1, n):
            y = front+(rear-front)*i/n
            for side in (-1, 1):
                m.wire((x+side*h, y, EAVE+.035), (x, y, PEAK+.035), .045, RIDGE)
        for side in (-1, 1):
            d = h*.62
            m.beam((x+side*d, front+1, PEAK-.5-pitch*d-.35), (x+side*d, front+.1, PEAK-.3-pitch*d), .07, FASCIA, 4)


def railing(m, a, b, z, h=1.02):
    """Thin roof and balcony rail. The overview keeps the top line."""
    m.wire((*a, z+h), (*b, z+h), .045, STEEL)
    if not m.detail:
        return
    m.wire((*a, z+h*.5), (*b, z+h*.5), .026, STEEL)
    n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/2))
    for i in range(n+1):
        x, y = (p+(q-p)*i/n for p, q in zip(a, b))
        m.wire((x, y, z), (x, y, z+h), .034, STEEL)


def slats(m, wall, s, z, w, h, count):
    wall.panel(s, z, w, h, LOUVRE, .04)
    if m.detail:
        for i in range(count):
            wall.panel(s, z+h*(i+.18)/count, w, h*.55/count, SLAT, .09)


def parapet(m, wall, s0, s1, z, h, phase=0):
    """Plain red balcony panels. The painted mural is left out."""
    w = s1-s0
    wall.box((s0+s1)/2, z, w, .2, h, RED, 0, PALE)
    n = max(1, round(w/2.45))
    for i in range(n):
        if (i+phase) % 2:
            wall.panel(s0+w*(i+.5)/n, z+.04, w/n-.1, h-.08, RED_LIGHT, .13)
    if m.detail:
        for i in range(n+1):
            wall.panel(min(max(s0+w*i/n, s0+.06), s1-.06), z, .12, h, PALE, .15)


def hall(m):
    """Lower floor, open upper floor and their stalls."""
    m.box(1.7, (CORE+BACK)/2, 0, 48.8, BACK-CORE, 7.2, WALL, top=False, bottom=False)
    m.box(1.7, 0, 7.2, 49.4, BACK-FRONT, .3, PALE, top=DECK)
    # Tall pale band above the canopy.
    m.box(1.7, FRONT+.2, 6.55, 49.4, .4, 1.1, WALL)
    stalls = m.wall((-22.7, CORE), (26.1, CORE))
    lower = m.wall((-17.3, FRONT), (17.3, FRONT))
    lower.box(17.3, 0, 34.6, .25, 1.0, WALL, -.12)
    m.box(0, (FRONT+CORE)/2, .02, 34.6, CORE-FRONT, .06, DECK, bottom=False)
    # Deep front bays under the solid parapet, a set-back gallery elsewhere.
    m.box(4.95, (FRONT+CORE)/2, 2.85, 14.7, CORE-FRONT, .3, PALE)
    for x0, x1 in ((-17.3, -2.4), (12.3, 22.2)):
        m.box((x0+x1)/2, CORE-.75, 2.85, x1-x0, 1.5, .3, PALE)
        edge = m.wall((x0, CORE-1.5), (x1, CORE-1.5))
        parapet(m, edge, 0, x1-x0, 2.55, .82)
        railing(m, (x0, CORE-1.5), (x1, CORE-1.5), 3.35, .85)
    front = m.wall((-2.4, FRONT), (12.3, FRONT))
    parapet(m, front, .02, 14.68, 2.72, 1.5, 1)
    for i, (a, b) in enumerate(zip(COLUMNS, COLUMNS[1:])):
        for level, z in enumerate((.35, 3.3)):
            if level == 0 and (i == 0 or i > 7):
                continue
            for j in range(2):
                s = a+(b-a)*(.27+.46*j)+22.7
                w = (b-a)*.4
                on = (i*7+j*3+level*5+i*j) % 11 < 4
                stalls.panel(s, z+.75, w, 1.35, warm("9c8469") if on else DARK, .06)
                if m.detail:
                    stalls.panel(s, z, w, .72, PALE, .08)
                    # Blank stall fascias in muted colours.
                    tint = ("6f8790", "a08b58", "8b5550", "71866f")[(i*3+j+level) % 4]
                    stalls.box(s, z+2.16, w+.12, .16, .42, tint, .1)
    # Stair bays at both ends, open to the street and dark inside.
    for x0, x1 in ((-22.2, -17.5), (17.5, 22), (22.4, 25.9)):
        c, w = (x0+x1)/2+22.7, x1-x0
        stalls.panel(c, .1, w, 6.4, SHADE, .05)
        if x0 != 22.4:
            for k in range(9 if m.detail else 3):
                n = 9 if m.detail else 3
                stalls.panel(c-w/2+w*(k+.5)/n, .3+2.7*k/n, w/n, .3, PALE, .09)
    m.box(21.7, FRONT, 0, 8.4, .25, 1, WALL, top=PALE)
    m.box(-19.8, FRONT, 0, 4.8, .25, 1, WALL, top=PALE)
    slats(m, m.wall((22.4, FRONT), (25.9, FRONT)), 1.75, 4, 3.5, 2.2, 10)
    for x in COLUMNS:
        m.box(x, FRONT, 0, .46, .46, 6.6, PALE, top=False, bottom=False)
        if m.detail:
            m.box(x, CORE-.4, 0, .4, .4, 7.2, WALL, top=False, bottom=False)
    if m.detail:
        for x in (-12.2, -2.4, 7.4, 17.3):
            m.beam((x+.4, FRONT-.12, .1), (x+.4, FRONT-.12, 6.3), .1, TRIM, 6)
        # Pendant lamps, a few of the many rows inside.
        for x in (-14.7, -9.7, -4.9, .05, 4.95, 9.85, 14.8, 19.7):
            for y in (-11.3, -10):
                m.wire((x, y, 7.2), (x, y, 6.35), .015, SHADE)
                m.column(x, y, 6.12, .13, .26, SHADE, 6)
                m.box(x, y, 6.09, .15, .15, .03, warm("ffe3b4"), top=False)
        # Dining tables on the open floor.
        for x in (-.9, 1.4, 3.7, 6, 8.3, 10.6):
            m.box(x, -10.9, 3.86, 1.25, .75, .07, SLAT)
            m.box(x, -10.9, 3.15, .12, .12, .71, TRIM, top=False, bottom=False)
        # Exposed services along the balcony.
        m.beam((-2.2, FRONT-.25, 2.55), (12.2, FRONT-.25, 2.55), .085, RED, 6)
        m.beam((-2.2, FRONT-.25, .1), (-2.2, FRONT-.25, 2.55), .085, RED, 6)
    for x in (-14.7, -4.9, 4.95, 14.8):
        m.light(x, -11, 3.5, 2.9, "ffd9a4")


def canopies(m):
    # The long pent roof shades the Jalan Besar walk.
    y0, y1 = -14.9, -12.05
    slope(m, (-24.6, y0, 5.85), (27.3, y0, 5.85), (27.3, y1, 7.15), (-24.6, y1, 7.15))
    for i in range(1, 63 if m.detail else 1):
        x = -24.6+51.9*i/63
        m.wire((x, y0, 5.885), (x, y1, 7.185), .045, RIDGE)
    if m.detail:
        for x in COLUMNS:
            m.beam((x, FRONT, 5.6), (x, y0+.25, 5.68), .07, FASCIA, 4)
    # A second pent roof covers the Jalan Berseh gallery behind the entrance.
    a, b = -3.3, 12.6
    slope(m, (-24.7, b, 6.25), (-24.7, a, 6.25), (-22.8, a, 7.1), (-22.8, b, 7.1))
    if m.detail:
        for i in range(1, 20):
            y = a+(b-a)*i/20
            m.wire((-24.7, y, 6.285), (-22.8, y, 7.135), .045, RIDGE)
    # Kelantan Road strip above the service wing.
    slope(m, (31.1, -3.6, 6.6), (31.1, 12.5, 6.6), (30.3, 12.5, 7.2), (30.3, -3.6, 7.2))


def entrance(m, wall, s, width):
    """Shared stair portal, red awning and blank sign, on either end."""
    wall.panel(s, .75, width-.7, 2.85, SHADE, .04)
    for side in (-1, 0, 1):
        wall.box(s+side*(width/2-.2), 0, .42, .42, 4.1, PALE, .14, top=False)
    # Upper flight glimpsed through one half, lower hall through the other.
    n = 8 if m.detail else 3
    for i in range(n):
        wall.panel(s-width*.24, .75+1.7*i/n, width*.34, 1.7/n*.62, TRIM, .09)
    for i in range(5 if m.detail else 1):
        depth = 1.75-i*.34
        rise = .15 if m.detail else .7
        wall.box(s, i*.15, width-.1, depth, rise, PALE, depth/2)
    wall.box(s, 3.62, width+.9, 1.7, .2, FASCIA, .8, RED)
    # Sign lettering intentionally omitted.
    wall.box(s, 4.12, width, .34, 3.18, TRIM, .12)
    wall.panel(s, 4.4, width-.5, 2.6, SIGN, .34)
    if m.detail:
        for side in (-1, 1):
            m.beam(wall.pt(s+side*width*.22, 3.9, .3), wall.pt(s+side*width*.22, 3.9, 1.5), .06, STEEL, 4)
            for t in (.3, 1.7):
                m.wire(wall.pt(s+side*(width/2-.55), .1, t), wall.pt(s+side*(width/2-.55), 1.55-t*.4, t), .035, STEEL)
            m.wire(wall.pt(s+side*(width/2-.55), 1.43, .3), wall.pt(s+side*(width/2-.55), .87, 1.7), .035, STEEL)
    for side in (-1, 1):
        wall.panel(s+side*width*.22, 3.58, 1.1, .05, warm("ffe0b0"), 1.67)
    m.light(*wall.xy(s, 1.1), 1.7, 2.7, "ffd2a0")


def ends(m):
    # Jalan Berseh: sign bay, then the gallery with its solid parapet.
    north = m.wall((-22.8, BACK), (-22.8, FRONT))
    entrance(m, north, 20.2, 8.4)
    north.box(12.2, 6.35, 24.4, .3, 1.15, WALL, .02)
    north.panel(8, 3.95, 15.4, 2.3, SHADE, .05)
    for i in range(4):
        s = .3+i*5
        north.box(s, 0, .44, .44, 6.4, PALE, .3, top=False)
        if i < 3:
            for j in range(2):
                on = (i*2+j) in (1, 4)
                north.panel(s+1.5+2.1*j, 4.35, 1.7, 1.25, warm("9c8469") if on else DARK, .09)
                if m.detail:
                    north.panel(s+1.5+2.1*j, 5.7, 1.8, .35, ("71866f", "8b5550")[j], .1)
    north.box(5.7, 2.75, 11.4, .95, 1.4, RED, .5, PALE)
    parapet(m, m.wall((-23.78, BACK), (-23.78, .9)), .02, 11.38, 2.75, 1.4)
    railing(m, (-23.2, .8), (-23.2, -3.6), 3.05)
    north.box(7.7, 2.75, 15.4, .5, .3, PALE, .2)
    for s in (3, 8.4, 13.5):
        slats(m, north, s, 1.45, 3.2, .85, 5)

    # Kelantan Road: matching sign bay beside the projecting service wing.
    m.box(26.3, -7.85, 0, .4, 8.9, 7.5, WALL)
    south = m.wall((26.5, FRONT), (26.5, -3.4))
    entrance(m, south, 4.45, 8.2)
    m.box(28.4, 4.45, 0, 4.2, 15.7, 7.5, WALL, top=DECK)
    side = m.wall((26.7, -3.4), (30.5, -3.4))
    slats(m, side, 1.9, 4.5, 3.1, 1.9, 9)
    slats(m, side, 1.9, 1.3, 3.1, .95, 5)
    wing = m.wall((30.5, -3.4), (30.5, BACK))
    slats(m, wing, 2.9, 4.4, 5.2, 1.75, 9)
    wing.panel(10.6, 4.4, 9.4, 1.75, DARK, .05)
    wing.panel(12.2, 4.4, 2.3, 1.45, warm("9c8469"), .08)
    wing.panel(7.85, 6.18, 15.3, .4, SLAT, .08)
    parapet(m, wing, .1, 15.6, 2.75, 1.6, 1)
    slats(m, wing, 3.2, 1.35, 4.2, .9, 5)
    wing.panel(10.6, 1.35, 8.6, .9, SHADE, .05)
    if m.detail:
        pipe = [wing.pt(.3, .1, .3), wing.pt(.3, 2.45, .3), wing.pt(13.4, 2.45, .3)]
        m.rail(pipe, .12, RED, 6)
        for s in (2.2, 5.1, 8, 10.9):
            wing.box(s, 2.3, .16, .3, .3, SLAT, .3)
        for s in (6.4, 10.6, 14.8):
            wing.panel(s, 4.35, .3, 1.8, PALE, .12)

    # The rear is not visible in the references. Plain service wall, estimated.
    back = m.wall((30.5, BACK), (-22.8, BACK))
    for i in range(9):
        s = 3.4+i*5.85
        if i % 3 != 1:
            slats(m, back, s, 4.4, 3.6, 1.4, 7)
        else:
            back.panel(s, 4.4, 3.6, 1.4, DARK, .05)
        back.panel(s, 1.3, 3.2, .9, SHADE, .05)
    back.panel(26.65, 2.8, 53.2, .3, PALE, .06)


def roof(m):
    """Flat decks between the tiled rows, including estimated plant."""
    rear = 12.2
    for a, b in ((-15.9, -13.4), (-6.1, 15.9)):
        m.box((a+b)/2, rear-.1, ROOF, b-a, .25, .4, WALL)
        railing(m, (a, rear-.1), (b, rear-.1), ROOF+.4, .8)
    for a, b in ((-16, -13.3), (-6.2, -3.5), (3.6, 6.3), (13.4, 16.1), (23.6, 26.4)):
        railing(m, (a, FRONT+.2), (b, FRONT+.2), 7.65)
    railing(m, (26.4, FRONT+.2), (26.4, -3.3), ROOF)
    railing(m, (26.4, -3.3), (30.3, -3.3), ROOF)
    railing(m, (30.3, -3.3), (30.3, rear), ROOF)
    railing(m, (23.8, rear), (30.3, rear), ROOF)

    def screen(x, y, w, d, h):
        m.box(x, y, ROOF, w, d, h, LOUVRE, top=TRIM, bottom=False)
        if m.detail:
            ring = [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]
            for wall in m.walls(ring):
                for i in range(round(h/.26)):
                    wall.panel(wall.length/2, ROOF+.07+i*.26, wall.length-.12, .15, SLAT, .04)

    screen(28, 4.4, 3.4, 8.4, 2.35)
    screen(-1.5, 5.4, 4.8, 3.8, 1.9)
    for x, y in ((5.2, 4.2), (8, 4.2), (10.8, 4.2)):
        m.box(x, y, ROOF, 1.7, 1.5, 1.25, PALE, bottom=False)
        if m.detail:
            m.column(x, y, ROOF+1.25, .56, .1, SHADE, 12, cap=TRIM)
            m.box(x, y-.77, ROOF+.2, 1.3, .06, .8, SHADE)
    for x in (4.2, 12.6):
        m.beam((x, 9.4, ROOF), (x, 9.4, ROOF+2.1), .3, TRIM, 8 if m.detail else 4)
        if m.detail:
            m.column(x, 9.4, ROOF+2.05, .46, .28, TRIM, 8, .2)
            m.beam((x, 9.4, ROOF+.5), (x, 1.2, ROOF+.5), .24, TRIM, 6)


def build(m):
    hall(m)
    ends(m)
    canopies(m)
    for x, width, rear in GABLES:
        gable(m, x, width, rear)
    roof(m)
