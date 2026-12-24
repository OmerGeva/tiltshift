"""Thirteen-storey precast grid at 633 Indiana Avenue, stepped back on both streets."""
from math import cos, sin, pi, atan2, hypot
from art import glass, warm, metal, brick, standing_seam, pavers

PLACE = dict(
    name="633 Indiana Avenue",
    at=[-77.0211668, 38.8944736],
    angle=0,
    group="building",
    order=90,
    detail=60,
    replace=[[0, 0, 4, 4]],
    view=[-1, -2, 18.5, 18.55, 55, 24],
)

# Survey roof outline, counterclockwise from the southwest corner on Indiana Avenue.
SW, SE = (-15.42, -22.95), (20.55, -10.13)
BEND, NE, NW = (14.22, 7.42), (14.30, 25.83), (-2.52, 25.81)
INNER, REAR, WEST = (-2.50, 6.14), (-11.29, 3.10), (-23.34, -1.10)
NOTCH = (-17.68, .86)
OUTLINE = [SW, SE, BEND, NE, NW, INNER, REAR, NOTCH, WEST]

BASE = -1.2
SECOND, THIRD = 4.3, 7.6        # estimated storey lines
TERRACE, ROOF = 32.6, 38.2      # the upper two storeys recede
TOP = 45.67                     # highest surveyed rooftop point
SETBACK = 3.05                  # about ten feet
STOREY = (TERRACE-THIRD)/9
UPPER = (ROOF-TERRACE)/2

concrete, fin, joint = "ddd7ca", "ebe6da", "c0b9ab"
side = "d6cec1"
gravel, deck = "aea08a", pavers("bfae95")
steel, white = metal("7e868a"), "e9e7e0"
dark, spandrel = "33414b", "aaa699"

U = hypot(SE[0]-SW[0], SE[1]-SW[1])
A = atan2(SE[1]-SW[1], SE[0]-SW[0])


def P(u, v):
    """Metres along Indiana Avenue from the southwest corner, then into the block."""
    return SW[0]+u*cos(A)-v*sin(A), SW[1]+u*sin(A)+v*cos(A)


def block(u0, u1, v0, v1):
    return [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]


def pane(i, j, face):
    """The same few rooms stay occupied at both detail levels."""
    k = (i*37+j*61+face*23+i*j*7) % 29
    return warm("4b4d48") if k in (3, 11, 19, 24) else glass(("2f3e49", "374854", "2a3842")[k % 3])


def grid(m, w, count, z, floors, storey, face, first=0, skip=0):
    """Slender full-height mullions with recessed spandrels between the windows."""
    step = w.length/count
    for j in range(floors):
        b = z+j*storey
        if j >= skip:
            for i in range(count):
                w.panel(step*(i+.5), b+.62, step-.72, storey-.86, pane(i, j+first, face), .05)
        w.box(w.length/2, b, w.length, .16, .3, concrete, .06)
        if m.detail:
            w.panel(w.length/2, b+.36, w.length, .16, spandrel, .03)
    for i in range(count+1):
        s = min(max(step*i, .2), w.length-.2)
        w.box(s, z, .38, .42, floors*storey, fin, .16)


def punched(m, w, spots, z, floors, storey, face, first, width=2.05):
    for j in range(floors):
        b = z+j*storey
        for i, s in enumerate(spots):
            w.panel(s, b+.62, width, 1.82, pane(i, j+first, face), .05)
            if m.detail:
                w.box(s, b+.5, width+.16, .12, .12, fin, .05)
        if m.detail:
            w.panel(w.length/2, b, w.length, .06, joint, .02)


def coping(m, ring, z, h=.36, sides=None):
    for i, w in enumerate(m.walls(ring)):
        if sides is None or i in sides:
            w.box(w.length/2, z, w.length, .34, h, white, -.17)


def railing(m, w, z, out):
    m.beam(w.pt(.25, z+1.05, out), w.pt(w.length-.25, z+1.05, out), .055, steel, 4)
    if m.detail:
        m.beam(w.pt(.25, z+.55, out), w.pt(w.length-.25, z+.55, out), .03, steel, 3)
        n = round(w.length/1.9)
        for i in range(n+1):
            s = .25+(w.length-.5)*i/n
            m.beam(w.pt(s, z, out), w.pt(s, z+1.05, out), .035, steel, 3)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .55, "a9afb0", 14 if m.detail else 8, cap="3d464b")
    if m.detail:
        for k in range(3):
            m.box(x, y, z+.57, r*1.8, .24, .05, "8d979b", pi*k/3, bottom=False)
        m.column(x, y, z+.62, .24, .1, "c4c9c8", 8)


def massing(m):
    m.prism(OUTLINE, BASE, TERRACE, side, deck)
    sw, se = P(0, SETBACK), P(U, SETBACK)
    ne, nw = (NE[0], NE[1]-SETBACK), (NW[0], NW[1]-SETBACK)
    upper = [sw, se, BEND, ne, nw, INNER, REAR, NOTCH, WEST]
    m.prism(upper, TERRACE, ROOF, side, gravel)
    coping(m, upper, ROOF)
    # Low green-roofed bay in the rear angle.
    low = [REAR, (-12.40, 6.07), (-18.16, 3.95), NOTCH]
    m.prism(low, BASE, 17.3, side, standing_seam("4f9c7c"))
    return upper


def indiana_avenue(m, w):
    n, step = 7, w.length/7
    grid(m, w, 14, THIRD, 9, STOREY, 0, 2)
    # Seven structural bays: storefronts below, shallow curved panels above.
    w.panel(w.length/2, BASE, w.length, SECOND-BASE, "3b4247", .03)
    w.box(w.length/2, SECOND-.15, w.length, .34, .3, concrete, .1)
    for i in range(n):
        s = step*(i+.5)
        shop = warm("6b604c") if i in (1, 2, 5) else glass("3a4b54")
        w.panel(s, .35, step-.95, 2.65, shop, .06)
        half, z0, z1, rise = step/2-.5, SECOND+.45, THIRD-.85, .42
        k = 8 if m.detail else 4
        arc = [(s+half*(1-2*j/k), z1+rise*(1-(1-2*j/k)**2)) for j in range(k+1)]
        rim = [(s-half, z0), (s+half, z0)]+arc
        for (a, b), (c, d) in zip(rim[1:], rim[2:]):
            m.tri(w.pt(*rim[0], .1), w.pt(a, b, .1), w.pt(c, d, .1), "f1ece1")
        if i == 5:      # entrance canopy
            w.box(s, 3.3, step-.3, 3.5, .22, "a9b1b4", 1.85)
            for e in (-1, 1):
                m.beam(w.pt(s+e*(step/2-.5), 0, 3.3), w.pt(s+e*(step/2-.5), 3.3, 3.3), .08, steel, 6)
            m.light(*w.xy(s, 1.9), 1.6, 2.6, "ffb870")
        else:           # fabric awnings
            l, r = s-step/2+.35, s+step/2-.35
            m.quad(w.pt(l, 2.75, 1.65), w.pt(r, 2.75, 1.65), w.pt(r, 3.6, .1), w.pt(l, 3.6, .1), "b9c4ca")
            m.quad(w.pt(l, 2.5, 1.65), w.pt(r, 2.5, 1.65), w.pt(r, 2.75, 1.65), w.pt(l, 2.75, 1.65), "9caab2")
        if m.detail:
            for e in (-1, 1):
                w.panel(s+e*step*.14, .35, .08, 2.65, steel, .1)
            w.panel(s, 2.35, step-.95, .08, steel, .1)
    for i in range(n+1):
        s = min(max(step*i, .36), w.length-.36)
        w.box(s, BASE, .7, .56, THIRD-BASE, fin, .2)


def d_street(m, w):
    step = w.length/8
    grid(m, w, 8, SECOND, 1, THIRD-SECOND, 1, 1, skip=1)
    # The wall runs east to west: garage first, louvred bays at the west end.
    for i in range(8):
        s = step*(i+.5)
        if i < 3:
            w.panel(s, SECOND+.7, step-.72, 2.2, pane(i, 1, 1), .05)
            continue
        w.panel(s, SECOND+.7, step-.72, 2.2, "59615f", .05)
        if m.detail:
            for j in range(5):
                w.panel(s, SECOND+.85+j*.42, step-.72, .13, "8c938f", .08)
    grid(m, w, 8, THIRD, 9, STOREY, 1, 2)
    w.panel(w.length/2, BASE, w.length, SECOND-BASE, "4a4d4c", .03)
    w.panel(step*2, 0, step*3.3, 3.3, "23292c", .06)
    w.panel(step*7.2, 0, 1.15, 2.3, metal("69767a"), .06)
    w.panel(step*5.3, 0, step*2.5, 3.6, "8a8a82", .06)
    for s in (.32, step*4, step*6.6, w.length-.32):
        w.box(s, BASE, .62, .5, SECOND-BASE, brick("e4e0d6"), .16)
    w.box(w.length/2, SECOND-.15, w.length, .34, .3, concrete, .1)
    m.light(*w.xy(step*2, .8), 3, 3.5, "ffd9a6")


def rooftop(m):
    # Broad low mechanical tier with a taller lift house behind it.
    low = block(10.5, 31, 8, 18)
    m.prism(low, ROOF, ROOF+2.5, side, gravel)
    tall = block(24, 31, 13.5, 24.5)
    m.prism(tall, ROOF, ROOF+5.1, side, gravel)
    if m.detail:
        coping(m, low, ROOF+2.5, .16, (0, 1, 3))
        coping(m, tall, ROOF+5.1, .16)
        for j in range(3):
            m.box(*P(23.55, 19+j*1.9), ROOF+2.6, .8, .8, 1.1, "b9bcb8", A)
    # Two cooling-tower fans inside a screened well on the rear edge.
    a, b, c, d = 11.9, 21.6, 18.4, 22.8
    m.cap(block(a, b, c, d), ROOF+.12, "4b5254")
    for u, v, wide, deep in ((a, (c+d)/2, .3, d-c), (b, (c+d)/2, .3, d-c),
                             ((a+b)/2, d, b-a+.3, .3)):
        m.box(*P(u, v), ROOF, wide, deep, 1.9, "c9c4b8", A, bottom=False)
    for u in (14.7, 18.7):
        m.box(*P(u, 20.6), ROOF+.12, 3.4, 3.3, .9, "a4acad", A, bottom=False)
        fan(m, *P(u, 20.6), ROOF+1.02, 1.35)
    # Green sloped skylight beside the lift house.
    p, q, r, s = block(32, 33.3, 17, 23)
    m.quad((*p, ROOF+1.1), (*q, ROOF+.3), (*r, ROOF+.3), (*s, ROOF+1.1), glass("4d9381"))
    m.quad((*s, ROOF), (*p, ROOF), (*p, ROOF+1.1), (*s, ROOF+1.1), side)
    m.tri((*p, ROOF), (*q, ROOF+.3), (*p, ROOF+1.1), side)
    m.tri((*r, ROOF+.3), (*s, ROOF), (*s, ROOF+1.1), side)
    # Packaged unit in front of the lift house.
    m.box(*P(28.6, 11.5), ROOF+2.5, 3, 2, 1.3, "c8ccc8", A, bottom=False)
    # Steel dunnage and condensers above the D Street wing.
    x0, x1, y0, y1, z = -.9, 5.7, 12.9, 19, ROOF+1.1
    for x in (x0, x1):
        m.box(x, (y0+y1)/2, z, .26, y1-y0+.26, .28, steel)
    for y in (y0, (y0+y1)/2, y1):
        m.box((x0+x1)/2, y, z, x1-x0-.26, .26, .28, steel)
    if m.detail:
        for x in (x0, x1):
            for y in (y0, y1):
                m.box(x, y, ROOF, .22, .22, 1.1, steel, top=False, bottom=False)
    m.box(1.1, 17.9, z+.28, 3.2, 1.3, 1.1, "c5c8c1")
    m.box(4.6, 17.4, z+.28, 1.3, 3, 1.1, "c5c8c1")
    m.box(2.7, 14.3, z+.28, 1.4, 2.7, 1.7, "c58a5c")
    if m.detail:
        for x, y in ((.1, 17.9), (1.1, 17.9), (2.1, 17.9), (4.6, 16.4), (4.6, 17.4), (4.6, 18.4)):
            m.column(x, y, z+1.38, .4, .12, "545c5e", 10)
    # Whip aerial on the front edge of the low tier marks the surveyed maximum.
    x, y = P(20.5, 9)
    m.box(x, y, ROOF+2.5, 1.1, 1.1, .3, "8f9694", A, bottom=False)
    m.column(x, y, ROOF+2.8, .11, TOP-ROOF-2.8, steel, 6, .06)


def build(m):
    upper = massing(m)
    lower, high = m.walls(OUTLINE), m.walls(upper)
    indiana_avenue(m, lower[0])
    d_street(m, lower[3])
    grid(m, high[0], 14, TERRACE, 2, UPPER, 0, 11)
    grid(m, high[3], 8, TERRACE, 2, UPPER, 1, 11)
    railing(m, lower[0], TERRACE, -.2)
    railing(m, lower[3], TERRACE, -.2)
    # Square windows above the old row on 7th Street, starting at the fifth floor.
    w, h = lower[8], high[8]
    line = [1.75, 6.05, 10.35, 14.65, 18.95]
    punched(m, w, [w.length-v for v in line], THIRD+2*STOREY, 7, STOREY, 2, 4)
    punched(m, h, [w.length-v for v in line[1:]], TERRACE, 2, UPPER, 2, 11)
    # Light-well walls.
    w, h = lower[4], high[4]
    punched(m, w, [2.6, 7.4, 12.2, 17], THIRD, 9, STOREY, 3, 2)
    punched(m, h, [7.4-SETBACK, 12.2-SETBACK, 17-SETBACK], TERRACE, 2, UPPER, 3, 11)
    w = lower[5]
    punched(m, w, [2.5, 6.8], 18.713, 5, STOREY, 4, 6)
    punched(m, w, [2.5, 6.8], TERRACE, 2, UPPER, 4, 11)
    rooftop(m)
