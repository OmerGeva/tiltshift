"""Royal Courts of Justice, Strand, London. G. E. Street, 1874 to 1882.

Coordinates run along the Strand front (X) and north from it (Y), measured
from a corner of the OS outline, then shift to the middle of the block.
Bay divisions and most heights are estimates. See source.json.
"""
from math import cos, pi, sin, tau
from zlib import crc32

from art import (ashlar, brass, brick, circle, glass, metal, setts, shingle, warm, washed)

SHIFT = (51.2, 69.8)

PLACE = dict(
    name="Royal Courts of Justice",
    at=[-0.11305354, 51.51423426],
    angle=18.3,
    group="attraction",
    view=[-14, -30, 16, 17.75, 58, -4],
    detail=90,
    replace=[[[-74.1, -69.4], [-38.6, -72.4], [-6.0, -72.4], [74.1, -69.6], [74.1, -56.9], [64.4, -56.6],
              [64.2, 69.7], [44.2, 69.7], [44.2, 57.4], [15.2, 57.4], [15.2, 69.7], [-74.1, 69.7]]],
    lot=dict(ground=[[-76.6, -73.6], [75.4, -73.6], [75.4, -55.6], [65.6, -55.6], [65.6, 71], [-76.6, 71]],
             surface="plaza"),
)

STONE = ashlar("d8cfbc")
PALE = "e4dccb"
SHADE = "b5ab98"
DARK = "39352f"
BRICK = brick("a4533f")
RED = "a9604c"
BANDS = "c9b49c"
CAP = "b9ad99"
SLATE = shingle("5b6067")
LEAD = "7f868b"
IRON = metal("2b2d30")
GOLD = brass("dca93f")
PANE = glass("35424d")
LAMP = warm("35424d")

AXIS = 22.4                         # centre line of the great hall
EAVE, RIDGE = 17.5, 26.4            # ordinary ranges
CLOCK = 30.5                        # about 100 feet above the pavement
TIP = 74.7                          # 245 feet, Strand to the tip of the fleche


def occupied(*key):
    return crc32(repr(key).encode()) % 100 < 23


def fan(m, w, pts, tint, out):
    p = [w.pt(s, z, out) for s, z in pts]
    for b, c in zip(p[1:], p[2:]):
        m.tri(p[0], b, c, tint)


def lancet(m, w, s, z, wide, h, tint, out=.06):
    """A pointed opening."""
    r = min(wide * .85, h * .6)
    k = wide / 2
    if m.detail:
        pts = [(s-k, z), (s+k, z), (s+k, z+h-r), (s+k*.62, z+h-r*.36), (s, z+h), (s-k*.62, z+h-r*.36), (s-k, z+h-r)]
    else:
        pts = [(s-k, z), (s+k, z), (s+k, z+h-r*.6), (s, z+h), (s-k, z+h-r*.6)]
    fan(m, w, pts, tint, out)


def facade(m, a, b, n, floors, seed, margin=.5):
    """Rows of windows. A floor is (z, height, width, lights)."""
    w = m.wall(a, b)
    bay = (w.length - 2*margin) / n
    for f, (z, h, wide, lights) in enumerate(floors):
        if not m.detail:               # dark panes merge in pairs, lit rooms stay put
            i = 0
            while z > 3 and i < n:
                on = occupied(seed, f, i)
                pair = not on and i + 1 < n and not occupied(seed, f, i + 1)
                w.panel(margin + bay*(i + (1 if pair else .5)), z, wide*(2 if pair else 1), h*.92, LAMP if on else PANE, .06)
                i += 2 if pair else 1
            continue
        for i in range(n):
            s = margin + bay*(i + .5)
            tint = LAMP if occupied(seed, f, i) else PANE
            w.panel(s, z - .22, wide + .5, .22, PALE, .12)
            if lights == 0:
                w.panel(s, z, wide, h, tint, .06)
                continue
            step = wide / lights
            for j in range(lights):
                lancet(m, w, s - wide/2 + step*(j + .5), z, step * .84, h, tint)
    return w


STRAND = [(1.0, 2.3, 1.3, 0), (5.0, 2.3, 1.5, 0), (9.4, 3.5, 2.6, 3), (14.0, 2.4, 2.3, 2)]
PLAIN = [(1.2, 2.4, 1.3, 0), (5.2, 2.6, 1.4, 1), (9.4, 3.0, 1.5, 1), (13.9, 2.4, 1.9, 2)]


def courses(m, a, b, levels=(8.5, 13.3), tint=PALE):
    w = m.wall(a, b)
    for z in levels:
        w.panel(w.length/2, z, w.length, .4, tint, .1)


def banded(m, a, b, z0, z1, step=2.8):
    """Flush stone bands across a brick wall."""
    w = m.wall(a, b)
    k = 1 if m.detail else 2
    n = int((z1 - z0) / (step * k))
    for i in range(n):
        w.panel(w.length/2, z0 + step*k*(i + .6), w.length, .4 if m.detail else .6, BANDS, .03)


def ridge(m, x0, y0, x1, y1, z, top, along, wall=STONE, hips=(0, 0), tint=SLATE, over=.35):
    """A pitched roof. `along` names the axis of the ridge."""
    if along == "x":
        def p(s, t, h): return (s, t, h)
        a, b, c, d = x0, x1, y0 - over, y1 + over
    else:
        def p(s, t, h): return (t, s, h)
        a, b, c, d = y0, y1, x0 - over, x1 + over
    mid = (c + d) / 2
    ra, rb = a + hips[0], b - hips[1]
    faces = [([p(a, c, z), p(b, c, z), p(rb, mid, top), p(ra, mid, top)], tint),
             ([p(b, d, z), p(a, d, z), p(ra, mid, top), p(rb, mid, top)], tint),
             ([p(a, d, z), p(a, c, z), p(ra, mid, top)], tint if hips[0] else wall),
             ([p(b, c, z), p(b, d, z), p(rb, mid, top)], tint if hips[1] else wall)]
    for q, paint in faces:
        if along == "y":
            q = q[::-1]
        if len(q) == 4:
            m.quad(*q, paint)
        else:
            m.tri(*q, paint)
    if m.detail:                       # iron cresting on the ridge
        m.beam(p(ra, mid, top + .1), p(rb, mid, top + .1), .16, IRON, 3)


def body(m, x0, y0, x1, y1, z, tint=STONE, cornice=True):
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, z, tint, top=False, bottom=False)
    if cornice and m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, z - .55, x1-x0+.5, y1-y0+.5, .55, PALE, top=False)


def chimney(m, x, y, z, top, w=1.7, d=1.1, tint=RED):
    if not m.detail:
        m.box(x, y, z, w + .2, d + .2, top + .4 - z, tint, bottom=False, top=CAP)
        return
    m.box(x, y, z, w, d, top - z, tint, bottom=False)
    if m.detail:
        for k in (.35, .6):
            m.box(x, y, z + (top-z)*k, w+.06, d+.06, .5, BANDS, top=False, bottom=False)
    m.box(x, y, top - .1, w + .35, d + .35, .5, CAP)


def tourelle(m, x, y, z0=11.2, z1=20.4, top=28.5, r=1.15):
    """A corbelled turret with a stone candle-snuffer roof."""
    n = 8 if m.detail else 4
    m.column(x, y, z0 - 2, .25, 2, SHADE, n, upper=r, cap=False)
    m.column(x, y, z0, r, z1 - z0, STONE, n, cap=False)
    if m.detail:
        m.column(x, y, z1, r + .22, .6, PALE, n, cap=False)
    m.column(x, y, z1 + (.6 if m.detail else 0), r + .22, top - z1 - (.6 if m.detail else 0), PALE, n, upper=0, cap=False)
    if m.detail:
        for k in range(8):
            a = tau * (k + .5) / 8
            m.box(x + (r*.95)*cos(a), y + (r*.95)*sin(a), z1 - 1.7, .1, .4, 1.4, DARK, a, top=False, bottom=False)
        m.beam((x, y, top - .2), (x, y, top + .9), .09, IRON, 3)


def rose(m, w, s, z, r, out=.1):
    """A round traceried window."""
    n = 16 if m.detail else 6
    ring = [(s + r*cos(tau*i/n), z + r*sin(tau*i/n)) for i in range(n)]
    if m.detail:
        fan(m, w, [(s + (a-s)*1.18, z + (b-z)*1.18) for a, b in ring], PALE, out)
    fan(m, w, ring, PANE, out + .05)
    if m.detail:
        for i in range(8):
            a = tau * i / 8
            u, v = -sin(a)*.07, cos(a)*.07
            fan(m, w, [(s-u, z-v), (s+u, z+v), (s+r*cos(a)+u, z+r*sin(a)+v), (s+r*cos(a)-u, z+r*sin(a)-v)][::-1],
                PALE, out + .1)
        fan(m, w, [(s + r*.3*cos(tau*i/8), z + r*.3*sin(tau*i/8)) for i in range(8)], PALE, out + .12)


def gable(m, a, b, z, top, back=.7, eye=1.1, statue=False):
    """A coped gable standing at a wall's face, with a small round window."""
    w = m.wall(a, b)
    L = w.length
    f = [w.pt(0, z, .25), w.pt(L, z, .25), w.pt(L/2, top, .25)]
    g = [w.pt(0, z, -back), w.pt(L, z, -back), w.pt(L/2, top, -back)]
    m.tri(*f, STONE)
    deep = back > 2
    if not deep:
        m.tri(*g[::-1], STONE)
    m.quad(f[1], g[1], g[2], f[2], SLATE if deep else PALE)
    m.quad(f[2], g[2], g[0], f[0], SLATE if deep else PALE)
    if m.detail:
        m.beam(f[0], f[2], .2, PALE, 4)
        m.beam(f[2], f[1], .2, PALE, 4)
    if eye:
        rose(m, w, L/2, z + (top - z)*.36, eye, .3)
    x, y = w.xy(L/2, -.2)
    if statue:                         # a plain figure in the round
        n = 6 if m.detail else 4
        if m.detail:
            m.column(x, y, top - .1, .45, 1.0, PALE, n)
        m.column(x, y, top + (.9 if m.detail else -.1), .5, 1.9 if m.detail else 2.9, SHADE, n, upper=.2)
    else:
        m.beam((x, y, top - .1), (x, y, top + 1.2), .14, PALE, 3)
    return w


def portal(m, w, s, z, wide, h, rings=4, door=DARK, top=None):
    """A recessed doorway drawn as nested pointed orders under a gablet."""
    if top:
        fan(m, w, [(s - wide*.68, z), (s + wide*.68, z), (s + wide*.68, z + h*.74), (s, top), (s - wide*.68, z + h*.74)],
            PALE, .3)
    rings = rings if m.detail else 2
    for i in range(rings):
        k = 1 - .08*i
        lancet(m, w, s, z, wide*k, h*(1 - .045*i), SHADE if i % 2 == 0 else PALE, .34 + .03*i)
    k = 1 - .08*rings
    lancet(m, w, s, z, wide*k, h*(1 - .045*rings), door, .34 + .03*rings)


def arcade(m, w, s0, s1, z, h, n):
    """The miniature arcade that runs above the entrances."""
    if not m.detail:
        w.panel((s0+s1)/2, z, s1 - s0, h, SHADE, .08)
        n //= 2
    for i in range(n):
        lancet(m, w, s0 + (s1-s0)*(i+.5)/n, z, (s1-s0)/n*.74, h, DARK, .13)


def octagon(m, x, y, seed):
    """The large angled bays either side of the entrance."""
    r = 5.15
    ring = circle(x, y, r, 8, pi/8)
    m.prism(ring, 0, 19.4, STONE, cap=False)
    for z, k in ((0, 1.05), (4.9, 1.03), (10.9, 1.05), (19.0, 1.07)):
        q = circle(x, y, r*k, 8, pi/8)
        if m.detail or z > 15:
            m.prism(q, z, z + (.9 if z == 0 else .45), PALE)
    for k, w in enumerate(m.walls(ring)):
        if k in (0, 1, 2):             # the faces built into the ranges
            continue
        s = w.length/2
        tint = LAMP if occupied(seed, k) else PANE
        if m.detail:
            fan(m, w, [(s-1.6, 12.0), (s+1.6, 12.0), (s+1.6, 16.9), (s, 20.4), (s-1.6, 16.9)], PALE, .1)
            for d in (-.62, .62):
                lancet(m, w, s+d, 12.2, 1.05, 5.0, tint, .16)
            if k in (4, 6):
                for d in (-.5, .5):
                    lancet(m, w, s+d, 6.0, .75, 3.0, PANE, .06)
        else:
            lancet(m, w, s, 12.2, 2.3, 5.4, tint, .08)
    if m.detail:
        for a, b in circle(x, y, r + .12, 8, pi/8):
            m.column(a, b, 11.3, .26, 7.2, PALE, 5, cap=False)
            m.column(a, b, 18.5, .42, 1.0, PALE, 5, cap=False)
            m.column(a, b, 19.5, .42, 2.2, PALE, 5, upper=0, cap=False)
    m.column(x, y, 19.45, r*1.1, 11.2, SLATE, 8, upper=0, cap=False, phase=pi/8)
    m.beam((x, y, 30.4), (x, y, 32.4), .14, IRON, 3)


def stair(m, x, y):
    """Small polygonal stair turrets inside the entrance recess."""
    m.column(x, y, 0, 1.9, 14.4, STONE, 8, cap=False, phase=pi/8)
    m.column(x, y, 14.4, 2.15, .4, PALE, 8, phase=pi/8)
    m.column(x, y, 14.8, 2.1, 3.6, SHADE, 8, upper=0, cap=False, phase=pi/8)
    if m.detail:
        for i, w in enumerate(m.walls(circle(x, y, 1.9, 8, pi/8))):
            if i > 2:
                lancet(m, w, w.length/2, 11.9, .7, 1.7, DARK)
                lancet(m, w, w.length/2, 3 + (i % 3)*1.4, .4, 1.4, DARK)


def screen(m, x0, x1, y=-2.3):
    """The arcaded stone screen along the pavement."""
    m.box((x0+x1)/2, y, 0, x1-x0, .5, .8, PALE, bottom=False)
    m.box((x0+x1)/2, y, 3.5, x1-x0, .5, .6, PALE)
    n = round((x1-x0)/(1.9 if m.detail else 5))
    for i in range(n+1):
        x = x0 + (x1-x0)*i/n
        if m.detail:
            m.column(x, y, .8, .15, 2.1, RED, 5, cap=False)
            m.column(x, y, 2.9, .15, .6, PALE, 5, upper=.55, cap=False)
            if i < n:
                xm = x + (x1-x0)/n/2
                m.quad((xm-.85, y, .8), (xm+.85, y, .8), (xm+.85, y, 1.9), (xm-.85, y, 1.9), IRON)
        else:
            m.box(x, y, .8, .4, .4, 2.7, RED, top=False, bottom=False)


def hall(m):
    x0, x1, y0, y1 = AXIS-8.7, AXIS+8.7, 14.0, 88.0
    z, top = 28.5, 41.5
    body(m, x0, y0, x1, y1, z)
    ridge(m, x0, y0+.3, x1, y1, z, top, "y", over=.3)
    w = m.wall((x0, y0), (x1, y0))
    s = w.length/2
    gable(m, (x0, y0), (x1, y0), z, top + .6, eye=2.5, statue=True)
    lancet(m, w, s, 13.5, 10.2, 12.2, PALE, .08)
    for i, h in enumerate((8.0, 9.7, 11.0, 9.7, 8.0)):
        lancet(m, w, s + (i-2)*1.8, 13.8, 1.45, h, LAMP if m.detail or i % 2 == 0 else PANE, .16)
    gable(m, (x1, y1), (x0, y1), z, top + .6, eye=1.8)
    for x in (x0, x1):
        for y in (y0 + .6, y1 - .6):
            n = 8 if m.detail else 6
            m.column(x, y, 0, 1.75, 31, STONE, n, cap=False)
            m.column(x, y, 31, 1.95, 2.8, PALE, n, cap=False)
            m.column(x, y, 33.8, 1.95, 8.2, PALE, n, upper=0, cap=False)
            if m.detail:
                for ww in m.walls(circle(x, y, 1.95, 8)):
                    lancet(m, ww, ww.length/2, 31.3, .7, 2.1, DARK)
    for side, a, b in ((0, (x1, y0), (x1, y1)), (1, (x0, y1), (x0, y0))):
        facade(m, a, b, 9, [(18.6, 7.2, 3.6, 2)], ("hall", side), 1.8)
        w = m.wall(a, b)
        for i in range(1, 9):
            s = 1.8 + (w.length - 3.6)*i/9
            w.box(s, 0, 1.2, 1.5, 27, STONE, .7, PALE)
            if m.detail:
                m.column(*w.xy(s, .7), 27, .7, 3.6, PALE, 4, upper=0, cap=False, phase=pi/4)
    # The slender lead and timber fleche on the ridge.
    y, n = 44, 8 if m.detail else 5
    m.column(AXIS, y, top - 2.2, 2.1, 4.2, LEAD, n, cap=False)
    m.column(AXIS, y, top + 2, 1.35, 5.2, "565c5f", n, cap=False)
    m.column(AXIS, y, top + 7.2, 1.95, .7, LEAD, n, upper=1.5, cap=False)
    m.column(AXIS, y, top + 7.9, 1.5, TIP - 3 - top - 7.9, "8b9396", n, upper=.12 if m.detail else .3, cap=False)
    if m.detail:
        for a, b in circle(AXIS, y, 1.8, 8):
            m.column(a, b, top + 2, .2, 5.6, LEAD, 4, cap=False)
            m.column(a, b, top + 7.6, .3, 2.6, LEAD, 4, upper=0, cap=False)
    m.beam((AXIS, y, TIP - 3.6), (AXIS, y, TIP), .13, GOLD, 4, .05)


def entrance(m):
    """The stepped recess and great portal on the Strand."""
    x0, x1, y = 9.6, 35.2, 6.3
    m.box(AXIS, (y+14)/2, 0, x1-x0, 14-y, 12.6, STONE, top=LEAD, bottom=False)
    w = m.wall((x0, y), (x1, y))
    s = AXIS - x0
    portal(m, w, s, .7, 8.8, 9.4, top=12.2)
    arcade(m, w, 2.4, s - 3.2, 9.4, 2.7, 4)
    arcade(m, w, s + 3.2, w.length - 2.4, 9.4, 2.7, 4)
    w.panel(w.length/2, 12.3, w.length, .5, PALE, .3)
    for d in (-7.5, 7.5):
        lancet(m, w, s + d, 2.0, 1.7, 4.8, PANE, .1)
    if m.detail:
        for i in range(4):
            m.box(AXIS, y - .55 - .4*i, 0, 8.6 + .5*i, .5, .7 - .17*i, PALE, bottom=False)
        for i in range(12):
            t = x0 + 1.2 + (x1 - x0 - 2.4)*i/11
            m.column(t, y + .1, 12.8, .22, 1.3, PALE, 4, upper=0, cap=False)
    m.light(AXIS, y - 2, 4.6, 8, "ffc987")
    # Paired traceried gables over the side walls.
    for x in (AXIS - 9.0, AXIS + 9.0):
        for d in (-1.75, 1.75):
            a, b = (x + d - 1.7, 9.2), (x + d + 1.7, 9.2)
            m.box(x + d, 9.8, 12.6, 3.4, 1.2, 2.4, STONE, top=False, bottom=False)
            g = gable(m, a, b, 15, 18.6, back=1.2, eye=0)
            lancet(m, g, 1.7, 13.2, 2.0, 3.6, PANE, .32)
    stair(m, 11.9, 5.4)
    stair(m, 32.9, 5.4)
    octagon(m, 4.2, 4.0, "west bay")
    octagon(m, 40.6, 4.0, "east bay")


def strand_range(m, x0, x1, bays, seed):
    body(m, x0, 0, x1, 13, EAVE)
    ridge(m, x0, 0, x1, 13, EAVE, RIDGE, "x")
    a, b = (x0, 0), (x1, 0)
    w = facade(m, a, b, bays, STRAND, seed, .4)
    courses(m, a, b)
    if m.detail:
        for i in range(bays*4 + 1):    # red shafts of the upper colonnade
            w.panel(.4 + (w.length-.8)*i/(bays*4), 13.9, .2, 2.7, RED, .14)


def strand_gable(m, x0, x1, seed):
    """Gabled bays flanked by tourelles."""
    y = -.5
    m.box((x0+x1)/2, (y+.6)/2, 0, x1-x0, .6-y, EAVE, STONE, top=False, bottom=False)
    a, b = (x0, y), (x1, y)
    facade(m, a, b, 2, STRAND[:3] + [(14.0, 3.0, 2.8, 2)], seed, 1.4)
    courses(m, a, b)
    gable(m, a, b, EAVE, RIDGE + .9)
    for x in (x0, x1):
        tourelle(m, x, y + .1)


def gateway(m):
    """The carriage arch to the quadrangle, on the Strand and inside."""
    x0, x1 = 68.2, 80.0
    body(m, x0, .4, x1, 13, 14)
    ridge(m, x0, .4, x1, 13, 14, 22.5, "x")
    for a, b in (((x0, .4), (x1, .4)), ((93, 13.05), (67.3, 13.05))):
        w = m.wall(a, b)
        s = w.length/2 if a[1] < 1 else 93 - 74.1
        portal(m, w, s, .1, 5.0, 6.8, 3)
        for d in (-4.2, 4.2):
            portal(m, w, s + d, .1, 2.1, 4.9, 2)
        for d in (-3.5, 0, 3.5):
            lancet(m, w, s + d, 8.2, 2.7, 4.6, PALE, .1)
            lancet(m, w, s + d, 8.4, 2.1, 4.0, LAMP if d else PANE, .16)
    gable(m, (71.2, .3), (77, .3), 14, 20.5, eye=.9)
    m.light(74.1, -1.2, 4, 5, "ffc987")


def tower(m):
    """The clock tower and its lower stair turret at the east corner."""
    x0, x1, y0, y1 = 112, 121.2, -.6, 9.6
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, 0, x1-x0, y1-y0, 33.2, STONE, top=False, bottom=False)
    m.box(x, y, 33.2, x1-x0+.5, y1-y0+.5, .7, SHADE, top=False)
    m.box(x, y, 33.9, x1-x0+1.1, y1-y0+1.1, 2.7, PALE)
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for k, w in enumerate(m.walls(corners)):
        s = w.length/2
        for z in (8.5, 13.3, 19.2, 25.4) if m.detail else (8.5, 25.4):
            w.panel(s, z, w.length, .45, PALE, .1)
        for d in (-1.9, 1.9):
            if k:
                lancet(m, w, s + d, 26.6, 1.7, 5.4, DARK, .06)
            else:
                lancet(m, w, s + d*1.4, 26.6, 1.3, 5.4, DARK, .06)
            lancet(m, w, s + d, 20.6, 1.3, 3.4, LAMP if occupied("tower", k, d) else PANE, .06)
            if k in (0, 3):
                lancet(m, w, s + d, 14.6, 1.3, 3.4, PANE, .06)
        if m.detail:
            for i in range(7):
                w.panel(1 + (w.length - 2)*i/6, 34.4, .5, 1.2, DARK, .6)
    w = m.wall((x0, y0), (x1, y0))
    portal(m, w, 2.8, .1, 3.0, 5.4, 3)
    facade(m, (x0+4.6, y0), (x1, y0), 1, STRAND[1:3], "tower front", .6)
    # Steep pavilion roof, iron crown and flagstaff.
    base = [(x0-.55, y0-.55), (x1+.55, y0-.55), (x1+.55, y1+.55), (x0-.55, y1+.55)]
    crown = [(x-1.5, y-1.5), (x+1.5, y-1.5), (x+1.5, y+1.5), (x-1.5, y+1.5)]
    m.prism(base, 36.6, 46.4, SLATE, cap=IRON, roof=crown)
    for a, b in crown:
        m.beam((a, b, 46.3), (a, b, 48.6), .13, IRON, 3)
    if m.detail:
        m.edge(crown, 47.6, .09, IRON, 3)
        for i in range(4):
            a, b = crown[i], crown[(i+1) % 4]
            for t in (.25, .5, .75):
                q = (a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t)
                m.beam((*q, 46.4), (*q, 48.1), .06, IRON, 3)
    m.beam((x, y, 46.4), (x, y, 55), .11, PALE, 4)
    for side in (-1, 1):
        chimney(m, x + side*3.7, y + .8, 37, 44, 1.5, 2.6, STONE)
    # Stair turret.
    a0, a1, b0, b1 = x1, 125.3, .6, 6.8
    m.box((a0+a1)/2, (b0+b1)/2, 0, a1-a0, b1-b0, 27, STONE, top=False, bottom=False)
    m.box((a0+a1)/2, (b0+b1)/2, 27, a1-a0+.5, b1-b0+.5, 1.8, PALE)
    p = [(a0, b0-.25), (a1+.25, b0-.25), (a1+.25, b1+.25), (a0, b1+.25)]
    q = [(a0, 2.6), (a0+1.6, 2.6), (a0+1.6, 4.8), (a0, 4.8)]
    m.prism(p, 28.8, 34.6, SLATE, cap=IRON, roof=q)
    for i, z in enumerate((4, 9, 14, 19, 23.5) if m.detail else (9, 19)):
        for a, b in (((a0, b0), (a1, b0)), ((a1, b0), (a1, b1))):
            w = m.wall(a, b)
            lancet(m, w, w.length/2, z, .9, 2.4, LAMP if i == 2 else PANE)
    # The bracket clock, whose two dials face along the street.
    cx, cy, h = x, y0 - 2.6, 1.65
    black = metal("23211f")
    m.box(cx, y0 - .9, CLOCK - 3.0, 1.0, 1.8, .9, STONE)
    m.box(cx, cy + .3, CLOCK - 2.1, 1.7, 2.9, .5, black)
    m.box(cx, cy, CLOCK - 1.65, 2.1, 2*h, 3.3, black)
    for ring in ([(cx-1.05, cy-h), (cx+1.05, cy-h), (cx+1.05, cy+h), (cx-1.05, cy+h)],):
        m.prism(ring, CLOCK + 1.65, CLOCK + 3.7, brick("8b3428"), cap=False,
                roof=[(cx-.12, cy-.12), (cx+.12, cy-.12), (cx+.12, cy+.12), (cx-.12, cy+.12)])
    m.beam((cx, cy, CLOCK + 3.5), (cx, cy, CLOCK + 4.8), .13, GOLD, 4)
    for a, b in (((cx+1.05, cy-h), (cx+1.05, cy+h)), ((cx-1.05, cy+h), (cx-1.05, cy-h))):
        w = m.wall(a, b)
        if m.detail:
            r = 1.3
            face = [(h + r*cos(tau*i/20), CLOCK + r*sin(tau*i/20)) for i in range(20)]
            fan(m, w, [(h + (s-h)*1.12, CLOCK + (z-CLOCK)*1.12) for s, z in face], GOLD, .04)
            fan(m, w, face, washed("fff2d0"), .08)
            for i in range(12):
                t = tau*i/12
                m.beam(w.pt(h + sin(t)*.92, CLOCK + cos(t)*.92, .12), w.pt(h + sin(t)*1.18, CLOCK + cos(t)*1.18, .12),
                       .045, "2b2a2a", 3)
            for t, r in ((tau*(10 + 9/60)/12, .62), (tau*9/60, 1.0)):
                m.beam(w.pt(h, CLOCK, .15), w.pt(h + sin(t)*r, CLOCK + cos(t)*r, .15), .06, "2b2a2a", 3)
        else:
            fan(m, w, [(h + 1.3*cos(tau*i/8), CLOCK + 1.3*sin(tau*i/8)) for i in range(8)], washed("fff2d0"), .08)


def strand(m):
    entrance(m)
    strand_range(m, -10.6, 9.0, 4, "west range")
    strand_range(m, 35.8, 56.5, 5, "middle range")
    strand_range(m, 91, 112, 6, "east range")
    strand_gable(m, -22.9, -10.6, "gable a")
    strand_gable(m, 56.5, 68.0, "gable b")
    strand_gable(m, 80.0, 91.0, "gable c")
    body(m, 80, 0, 91, 13, EAVE)
    ridge(m, 80, 0, 91, 13, EAVE, RIDGE, "y")
    gateway(m)
    tower(m)
    screen(m, 46.5, 56)
    screen(m, 91.5, 111.5)
    for x, y in ((-5.8, 9), (50, 9), (98, 9), (106, 9)):
        chimney(m, x, y, 21, 31, 1.6, 1.4, STONE)
    for x in (9.0, 35.8):              # gable ends that look into the recess
        ends = ((x, 0), (x, 13)) if x < 20 else ((x, 13), (x, 0))
        gable(m, *ends, EAVE, RIDGE + .8, eye=0, statue=True)


def courts(m):
    """Courtrooms, lower than the ranges, on both sides of the hall."""
    m.quad((-9.5, 13, 9), (57, 13, 9), (57, 127, 9), (-9.5, 127, 9), LEAD)
    for x0, x1 in ((-6.5, 10.4), (34.4, 53.4)):
        for y in (17, 43.5, 70, 96.5):
            m.box((x0+x1)/2, y + 9.5, 9, x1-x0, 19, 6.4, brick("9c6a58"), top=False, bottom=False)
            ridge(m, x0, y, x1, y + 19, 15.4, 20.6, "y", hips=(6, 6))
            m.box((x0+x1)/2, y + 9.5, 19.6, 2.2, 6, 2.0, glass("8fa3ad"), top=LEAD, bottom=False)
    body(m, AXIS - 6.5, 88, AXIS + 6.5, 127, 19)
    ridge(m, AXIS - 6.5, 88, AXIS + 6.5, 127.2, 19, 26, "y")


def west(m):
    """The front to West Green."""
    x0, x1 = -23.2, -9.5
    body(m, x0, 0, x1, 139.5, EAVE)
    ridge(m, x0, 0, x1, 139.5, EAVE, RIDGE, "y")
    a, b = (x0, 139.5), (x0, 0)
    facade(m, a, b, 32, PLAIN, "west", 1)
    courses(m, a, b)
    for y in (46, 96):
        m.box(x0 + 2.2, y, 0, 6.6, 9, 22, STONE, top=False, bottom=False)
        m.box(x0 + 2.2, y, 21.5, 7.1, 9.5, .6, PALE)
        q = [(x0 - 1.35, y - 4.75), (x0 + 5.75, y - 4.75), (x0 + 5.75, y + 4.75), (x0 - 1.35, y + 4.75)]
        p = [(x0 + 2.1, y - 1.2), (x0 + 2.3, y - 1.2), (x0 + 2.3, y + 1.2), (x0 + 2.1, y + 1.2)]
        m.prism(q, 22.1, 30.5, SLATE, roof=p)
        facade(m, (x0 - 1.1, y + 4.5), (x0 - 1.1, y - 4.5), 2, STRAND[1:3] + [(14.6, 5.0, 2.4, 2)], ("bay", y), .8)
    for y in (24, 70, 118):
        gable(m, (x0, y + 4), (x0, y - 4), EAVE, 24.5, back=6, eye=1.0)
    for y in (14, 34, 58, 82, 108, 130):
        chimney(m, -13.6, y, 21, 30.6, 1.4, 2.0, STONE)


def carey(m):
    """The Carey Street front, with the higher central block."""
    y0, y1 = 126.8, 139.5
    for x0, x1, seed in ((-9.5, 2.4, "carey w"), (42.4, 56.5, "carey e")):
        body(m, x0, y0, x1, y1 - .6, 20)
        ridge(m, x0, y0, x1, y1 - .6, 20, 29, "x")
        a, b = (x1, y1 - .6), (x0, y1 - .6)
        w = facade(m, a, b, 4, [(5.4, 2.4, 1.3, 0), (9.6, 2.6, 1.3, 0), (14.8, 3.2, 1.5, 1)], seed)
        courses(m, a, b, (8.4, 13.6))
        portal(m, w, w.length*.5, .3, 3.0, 4.6, 3)
        facade(m, (x0, y0), (x1, y0), 3, PLAIN[2:], seed + "court")
    x0, x1 = 2.4, 42.4
    body(m, x0, y0, x1, y1, 24)
    ridge(m, x0, y0, x1, y1, 24, 33, "x")
    a, b = (x1, y1), (x0, y1)
    w = m.wall(a, b)
    courses(m, a, b, (3.4, 11.6, 13.0))
    s = w.length/2
    portal(m, w, s, .4, 5.4, 9.2, top=12.2)
    for i in range(5):
        c = w.length*(i + .5)/5
        tint = LAMP if occupied("carey", i) else PANE
        lancet(m, w, c, 14.2, 3.9, 9.4, PALE, .12)
        for d in (-.78, .78) if m.detail else (0,):
            lancet(m, w, c + d, 14.4, 1.35 if m.detail else 2.8, 7.4, tint, .18)
        if i != 2:
            for z in (4.6, 8.4):
                for d in (-1.3, 0, 1.3) if m.detail else (0,):
                    lancet(m, w, c + d, z, 1.0 if m.detail else 3.4, 2.4,
                           LAMP if occupied("carey low", i, z) else PANE, .06)
    gable(m, (AXIS + 5.6, y1 + .1), (AXIS - 5.6, y1 + .1), 24, 35, back=5.5, eye=1.7, statue=True)
    for x in (x0, x1):
        gable(m, *(((x, y0), (x, y1)) if x > 20 else ((x, y1), (x, y0))), 24, 33.7, eye=0)
        chimney(m, x + (1.2 if x < 20 else -1.2), 133.1, 30, 38.6, 1.4, 2.4, STONE)
    for x in (-5, 50):
        chimney(m, x, 130, 24, 33, 1.8, 1.4, STONE)
    for x0, x1, seed in ((-22.9, -9.5, "nw"), (56.5, 66.6, "ne")):
        a, b = (x1, y1 + .1), (x0, y1 + .1)
        facade(m, a, b, 4, PLAIN, seed, 1)
        courses(m, a, b)
        gable(m, a, b, EAVE, RIDGE + .8)


def quadrangle(m):
    """The office court to the east, in brick banded with stone."""
    x0, x1, n0, n1 = 67.3, 93.0, 112.0, 126.8
    m.quad((x0, 13, .12), (x1, 13, .12), (x1, n0, .12), (x0, n0, .12), setts("8e8a82"))
    # The long middle range.
    body(m, 56.5, 0, x0, 126.8, EAVE, BRICK)
    body(m, 56.5, 126.8, x0, 139.4, EAVE)      # Portland stone toward Carey Street
    ridge(m, 56.5, 0, x0, 139.4, EAVE, RIDGE, "y")
    a, b = (x0, 13), (x0, n0)
    banded(m, a, b, .4, EAVE)
    facade(m, a, b, 24, PLAIN, "quad west", 1)
    facade(m, (56.5, 126), (56.5, 14), 16, [(12.6, 3.2, 1.6, 2)], "court east", 1)
    for y in (36, 88):
        gable(m, (x0, y - 3.6), (x0, y + 3.6), EAVE, 24.5, back=5, eye=.9)
    # North side, with the pedestrian entrance off centre.
    body(m, x0, n0, x1, n1, EAVE, BRICK)
    ridge(m, x0, n0, x1 + 1, n1, EAVE, RIDGE, "x")
    a, b = (x0, n0), (x1, n0)
    banded(m, a, b, .4, EAVE)
    w = facade(m, (75.5, n0), (x1, n0), 5, PLAIN, "quad north", .8)
    m.box(71.2, n0 - .5, 0, 7.2, 1, EAVE, BRICK, top=False, bottom=False)
    w = gable(m, (67.6, n0 - 1), (74.8, n0 - 1), EAVE, 26.5, back=5)
    banded(m, (67.6, n0 - 1), (74.8, n0 - 1), .4, EAVE)
    for d in (-1.4, 1.4):
        portal(m, w, 3.6 + d, .3, 2.4, 5.0, 2)
    m.box(71.2, n0 - 1.6, 8.4, 4.2, 1.4, 6.6, PALE)
    facade(m, (69.1, n0 - 2.3), (73.3, n0 - 2.3), 1, [(9.2, 2.2, 3.4, 3), (12.0, 2.4, 3.4, 3)], "oriel", .2)
    m.box(81.2, n1 + .15, 0, x1 + 2.4 - x0, .3, EAVE, STONE, top=False, bottom=False)
    a, b = (95.4, n1 + .3), (x0, n1 + .3)
    facade(m, a, b, 7, PLAIN, "north recess", 1)
    for x in (73, 88):
        gable(m, (x + 4, n1 + .3), (x - 4, n1 + .3), EAVE, 25, back=5)
    # East wing: two parallel ranges with a chimney valley.
    body(m, x1, 13, 104.2, 127, 19.2, BRICK)
    ridge(m, x1, 13, 104.2, 127, 19.2, 28, "y")
    body(m, 104.2, 25.2, 115.3, 127.2, 19.2, BRICK)
    ridge(m, 104.2, 25.2, 115.3, 127.2, 19.2, 28, "y")
    five = [(1.0, 2.2, 1.3, 1), (4.8, 2.3, 1.3, 0), (8.3, 2.5, 1.3, 1), (12.0, 2.3, 1.3, 0), (15.6, 2.4, 1.9, 2)]
    for a, b, n, seed in (((x1, n0), (x1, 13), 24, "quad east"), ((115.3, 25.2), (115.3, 127), 26, "bell yard"),
                          ((104.2, 25.2), (115.3, 25.2), 3, "bell south"), ((104.2, 13), (104.2, 25.2), 3, "bell notch")):
        banded(m, a, b, .4, 19.2)
        facade(m, a, b, n, five, seed, 1)
    for y in (48, 76, 104):
        gable(m, (115.3, y - 4), (115.3, y + 4), 19.2, 26, back=5)
        gable(m, (x1, y + 3), (x1, y - 3), 19.2, 25, back=5, eye=.8)
        m.box(115.7, y, 7.6, 1.4, 4.4, 7.4, PALE)
        facade(m, (116.4, y - 2.2), (116.4, y + 2.2), 1, [(8.3, 2.5, 3.4, 3), (12.0, 2.3, 3.4, 3)], ("oriel", y), .2)
    # The Carey Street end, with a lower wing and a six-stage chequered tower.
    body(m, 95.4, 127, 104.6, 139.5, 15, BRICK)
    ridge(m, 95.4, 127, 104.6, 139.5, 15, 21.5, "y")
    banded(m, (104.6, 139.5), (95.4, 139.5), .4, 15)
    facade(m, (104.6, 139.5), (95.4, 139.5), 4, PLAIN[:3], "ne wing")
    m.box(110, 133.3, 0, 10.6, 12.4, 27, STONE, top=False, bottom=False)
    m.box(110, 133.3, 26.4, 11.2, 13, .7, PALE)
    m.prism([(104.4, 126.8), (115.6, 126.8), (115.6, 139.8), (104.4, 139.8)], 27.1, 35, SLATE, cap=LEAD,
            roof=[(108.6, 131.2), (111.4, 131.2), (111.4, 135.4), (108.6, 135.4)])
    for a, b in (((115.3, 139.5), (104.7, 139.5)), ((115.3, 127.1), (115.3, 139.5))):
        w = m.wall(a, b)
        if m.detail:
            for r in range(6):
                for c in range(6):
                    if (r + c) % 2:
                        w.panel(w.length*(c + .5)/6, 3.6 + 4*r, w.length/6, 1.0, RED, .04)
        facade(m, a, b, 3, [(z, 2.5, 1.4, 1) for z in (1, 5, 9, 13, 17, 21.6)], ("ne tower", a[1]), .8)
    for i, y in enumerate((22, 34, 46, 58, 70, 82, 94, 106, 118)):
        chimney(m, 62, y, 25, 32, 1.4, 2.0)
        if i % 2 == 0:
            chimney(m, 98.6, y, 25.5, 33, 1.4, 2.0)
        if y > 25:
            chimney(m, 109.7, y + 5, 25.5, 33, 1.4, 2.0)


def build(m):
    hall(m)
    courts(m)
    strand(m)
    west(m)
    carey(m)
    quadrangle(m)
    dx, dy = SHIFT
    m.faces = [(*[(x - dx, y - dy, z) for x, y, z in (a, b, c)], t) for a, b, c, t in m.faces]
    m.lights = [(x - dx, y - dy, *rest) for x, y, *rest in m.lights]
