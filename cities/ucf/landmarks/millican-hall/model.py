"""Millican Hall: a square two-storey office block with arched white upper bays.

u runs along the drive and pond fronts, v from the drive (-) to the pond (+).
Levels are metres from grade at the centre of the block (24.0 m in the survey).
"""
from art import brick, glass, metal, window, washed

PLACE = dict(name="Millican Hall", at=[-81.20228, 28.599102], angle=-28.5,
             group="attraction", view=[0, -8, 4, 18.85, 63, 8], replace=[])

W, D = 30.5, 27.0                 # half extents, lidar
DECK, EDGE = 10.85, 11.1          # roof deck and rim, lidar
BASE, SOFFIT, LEDGE, SILL, SPRING, CROWN = -2.6, 4.9, 6.1, 7.05, 8.75, 9.55
NOTCH = 1.8                       # recess in each end wall
EAST, WEST = (2.2, 13.2), (-12.8, -1.5)

WHITE, SHADE = "f0ede4", "dcd8cd"
BRICK = brick("9c5b43")
BRONZE, AMBER = glass("3a322b"), glass("8b6638")
LIT, DOOR = window("b98a4c"), window("c79a5c")
ROOF, SEAM, STEEL = "c9cbca", "aeb2b2", metal("a9aeb0")


def outline(d):
    """The block inset by d. Both end walls keep their recess."""
    n = NOTCH+d if d < .5 else max(NOTCH, d+.05)
    return [(-W+d, -D+d), (W-d, -D+d),
            (W-d, EAST[0]-d), (W-n, EAST[0]-d), (W-n, EAST[1]+d), (W-d, EAST[1]+d),
            (W-d, D-d), (-W+d, D-d),
            (-W+d, WEST[1]+d), (-W+n, WEST[1]+d), (-W+n, WEST[0]-d), (-W+d, WEST[0]-d)]


def bay(m, w, s, width, code):
    """One upper bay: a shallow arch over fins, with two broad bronze panes."""
    a, b = s-width/2, s+width/2
    n = 10 if m.detail else 6
    def head(i):
        t = 2*i/n-1
        return a+width*i/n, SPRING+(CROWN-SPRING)*(1-t*t)
    for i in range(n):
        (x, z), (X, Z) = head(i), head(i+1)
        m.quad(w.pt(x, z), w.pt(X, Z), w.pt(X, CROWN), w.pt(x, CROWN), WHITE)
        if m.detail:
            m.quad(w.pt(x, z, -.85), w.pt(X, Z, -.85), w.pt(X, Z), w.pt(x, z), SHADE)
    gaps = [.6, .55, 1.25, .5, .5, 1.25, .55, .6]
    fin = .24*width/7.3
    k = (width-7*fin)/sum(gaps)
    x, pane = a, 0
    for i, gap in enumerate(gaps):
        gap *= k
        if gap > k:
            occupied = (code*7+pane*5) % 11 in (1, 6)
            w.panel(x+gap/2, SILL, gap, CROWN-SILL, LIT if occupied else AMBER, -.82)
            pane += 1
        x += gap
        if i < 7:
            if m.detail:
                w.box(x+fin/2, SILL, fin, .55, CROWN-SILL, WHITE, -.5, top=False)
            else:
                w.panel(x+fin/2, SILL, fin, CROWN-SILL, WHITE, -.23)
            x += fin


def storefront(m, w, s, width, code):
    """Tall ground-floor glazing, set back under the ledge."""
    if m.detail:
        for i in range(1, 5):
            w.panel(s-width/2+width*i/5, BASE, .1, SOFFIT-BASE, "24211f", -2.15)
        for z in (.55, 2.65):
            w.panel(s, z, width, .1, "24211f", -2.14)
    if code % 5 == 2:
        w.panel(s+width*.1, 2.75, width*.18, 1.7, LIT, -2.12)


def front(m, a, b, bays, first, white=()):
    w = m.wall(a, b)
    edge = 1.5
    step = (w.length-2*edge)/bays
    for i in range(bays+1):
        s = edge+step*i
        lo = .02 if i == 0 else s-.8
        hi = w.length-.02 if i == bays else s+.8
        w.box((lo+hi)/2, SILL, hi-lo, .86, CROWN-SILL, WHITE, -.43, top=False)
        if i in white:
            w.box(s, BASE, .95, 1.0, LEDGE-BASE, WHITE, -.75, top=False)
        else:
            w.box(s, BASE, 1.35, 2.3, 9.0-BASE, BRICK, -1.0)
        for q in (s-1.25, s+1.25):       # slim white posts on the glass line
            if .4 < q-2.2 and q < w.length-2.6:
                w.panel(q, BASE, .6, SOFFIT-BASE, SHADE, -2.02)
        w.box(s, 10.45, .75, .75, .8, WHITE, .12)
        if i < bays:
            bay(m, w, s+step/2, step-1.6, first+i)
            if i+1 not in white or i not in white:
                storefront(m, w, s+step/2, step-3.1, first+i)
    return w, step


def recess(m, a, b, code):
    w = m.wall(a, b)
    for s in (1.7, w.length-1.7):
        w.box(s, BASE, 3.2, .5, LEDGE-BASE, BRICK, -.3, top=False)
    n = 9
    for i in range(n+1):
        w.panel(.2+(w.length-.4)*i/n, SILL, .3, CROWN-SILL, WHITE, .06)
    step = (w.length-.4)/n
    w.panel(.2+step*(3.5 if code else 5.5), SILL, step-.3, CROWN-SILL, LIT, .04)


def canopy(m):
    """Drop-off roof on the drive front, 9.3 m deep."""
    x0, x1, y0, y1, top, low = -7.9, 6.1, -36.3, -D+.02, 5.9, 4.55
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(ring, top, ROOF)
    m.cap(ring[::-1], 5.05, SHADE)
    n = 12 if m.detail else 6
    for a, b in ((ring[3], ring[0]), (ring[0], ring[1]), (ring[1], ring[2])):
        w = m.wall(a, b)
        for i in range(n):
            def low_at(j):
                t = 2*j/n-1
                return low-.2+.7*(1-t*t)
            s, e = w.length*i/n, w.length*(i+1)/n
            m.quad(w.pt(s, low_at(i)), w.pt(e, low_at(i+1)), w.pt(e, top+.12), w.pt(s, top+.12), WHITE)
    for a, b in ((0, 1), (1, 2), (3, 0)):
        w = m.wall(ring[a], ring[b])
        w.box(w.length/2, top, w.length, .3, .12, WHITE, -.16)
    for x in (x0+1.0, x1-1.0):
        m.box(x, y0+1.0, BASE, 1.5, 1.5, 5.05-BASE, BRICK, top=False)
    for x in (-3.6, 1.8):                 # small downlights
        m.box(x, -31.6, 4.97, .7, .7, .07, washed("ffe0ac"))
        m.light(x, -31.6, 4.6, 6, "ffc98d")


def flags(m):
    """Three poles beyond the drive. Plain cloth, no emblems."""
    for x, top, tint in ((-1.6, 12.6, "c9774f"), (.9, 13.6, "4a628c"), (3.4, 12.6, "e9e4d6")):
        y = -43.8
        m.column(x, y, 0, .11, top, STEEL, 8 if m.detail else 5, upper=.06)
        a, b = (x+.08, y, top-1.5), (x+1.0, y+.18, top-1.6)
        c = (x+2.0, y-.05, top-1.45)
        up = lambda p: (p[0], p[1], p[2]+1.25)
        for p, q in ((a, b), (b, c)):
            m.quad(p, q, up(q), up(p), tint)
            m.quad(q, p, up(p), up(q), tint)


def roof(m):
    outer, inner = outline(0), outline(.45)
    m.cap(outer, EDGE, WHITE, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], EDGE, SHADE)
    m.cap(inner, DECK, ROOF)
    # A low seam frames the middle of the roof, square to the walls.
    for x, y, w, d in ((0, 12.2, 31, .32), (0, -12.2, 31, .32), (-15.5, 0, .32, 24), (15.5, 0, .32, 24)):
        m.box(x, y, DECK, w, d, .06, SEAM, bottom=False)
    # Raised strips behind each recess, and the equipment the survey picked up.
    m.box(27.5, 10.3, DECK, 2.3, 8.0, .85, SHADE, bottom=False)
    m.box(-27.5, -10.3, DECK, 2.3, 8.0, .85, SHADE, bottom=False)
    for x, y, w, h in ((25.0, 3.6, 1.1, 1.0), (22.6, 4.4, .9, .95), (16.2, -17.3, .8, .6),
                       (13.4, -12.9, .7, .6), (-25.2, -3.4, .9, .8)):
        m.box(x, y, DECK, w, w, h, STEEL, bottom=False)
    if m.detail:
        for x, y in ((-14.6, 11.3), (14.6, 11.3), (-14.6, -11.3), (14.6, -11.3), (-3, 17), (6, -4)):
            m.column(x, y, DECK, .16, .4, STEEL, 8)


def build(m):
    low, mid, outer = outline(2.2), outline(.9), outline(0)
    m.sides(low, BASE, low, SOFFIT, BRONZE)
    m.sides(low, SOFFIT, outer, LEDGE, SHADE)
    m.sides(outer, LEDGE, outer, SILL, WHITE)
    m.cap(outer, SILL, WHITE, holes=[mid[::-1]])
    m.sides(mid, SILL, mid, CROWN, BRONZE)
    m.sides(outer, CROWN, outer, EDGE, WHITE)
    roof(m)

    front(m, outer[0], outer[1], 7, 0)                       # drive
    pond, step = front(m, outer[6], outer[7], 7, 9, (3, 4))  # pond
    front(m, outer[1], outer[2], 3, 18)
    front(m, outer[5], outer[6], 1, 23)
    front(m, outer[7], outer[8], 3, 26)
    front(m, outer[11], outer[0], 1, 31)
    recess(m, outer[3], outer[4], 0)
    recess(m, outer[9], outer[10], 1)

    # Lobby doors: the pond door sits lower because the ground falls 2.4 m.
    c = pond.length/2
    for s in (c-1.15, c+1.15):
        pond.panel(s, -1.2, 1.9, 2.7, DOOR, -2.1)
    drive = m.wall(outer[0], outer[1])
    for s in (W-2.1, W+.3):
        drive.panel(s, 1.15, 1.9, 2.6, DOOR, -2.1)
    canopy(m)
    flags(m)
