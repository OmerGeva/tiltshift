"""J. P. Schneider Store · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, brick, edges, glass, lit, metal, rectangle, standing_seam, warm

PLACE = {'name': 'J. P. Schneider Store',
 'at': [-97.74792286, 30.26515087],
 'angle': -17.6,
 'group': 'building',
 'view': [.8, 1.2, 4.1, 20.55, 61, -137],
 'detail': 60,
 'replace': [[0, 1, 3, 3]],
 'anchor': [0, 0, 11.4]}

# Half width and length of the wall plane. Pilasters stand proud of it.
X, Y = 4.72, 10.82
TOP, COPE, RIDGE, EAVE = 9.43, 9.10, 8.96, 8.2
FOOT = -.9
EAST = [-10.62, -7.1, -3.5, -.15, 3.45, 7.1, 10.62]
NORTH = [-4.52, -1.5, 1.52, 4.52]

BUFF = brick("c7a56f")
PALE = brick("d2b37f")
SHADE = brick("aa8757")
CAP = ashlar("9c9180")
SILL = ashlar("d0c4a8")
TEAL = "29504c"
DARK = glass("2d3a40")
WOOD = "4b2a22"
IRON = metal("2f3331")
SEAM = standing_seam("b3b0a4")


def bow(w, s, z, span, rise, thick, tint, out, n=6):
    """A segmental brick band. z is the springing line of its lower edge."""
    def at(i, dz):
        t = 2*i/n-1
        return w.pt(s+t*span/2, z+dz+rise*(1-t*t), out)
    for i in range(n):
        w.model.quad(at(i, 0), at(i+1, 0), at(i+1, thick), at(i, thick), tint)


def leaf(w, s, z, span, h, rise, tint, out, n=6):
    """A panel with a segmental top. h includes the rise."""
    w.panel(s, z, span, h-rise, tint, out)
    if w.model.detail:
        hub = w.pt(s, z+h-rise, out)
        def at(i):
            t = 2*i/n-1
            return w.pt(s+t*span/2, z+h-rise+rise*(1-t*t), out)
        for i in range(n):
            w.model.tri(hub, at(i), at(i+1), tint)


def upper(w, s, on=False, z=5.36, hood=True, span=.96, h=2.42):
    """Tall sash under a segmental hood with short drops at each end."""
    pane = warm("776852") if on else DARK
    if not w.model.detail:
        w.panel(s, z, span, h, pane, .03)
        return
    leaf(w, s, z, span, h, .15, TEAL, .03)
    leaf(w, s, z+.09, span-.18, h-.18, .13, pane, .05)
    w.panel(s, z+h*.49, span-.1, .075, TEAL, .07)
    w.panel(s, z+.09, .045, h-.16, TEAL, .065)
    w.box(s, z-.15, span+.3, .2, .15, SILL, .08)
    if hood:
        bow(w, s, z+h-.11, span+.36, .16, .2, PALE, .1)
        for side in (-1, 1):
            w.panel(s+side*(span/2+.18), z+h-.42, .17, .4, PALE, .1)


def door(w, s, z, span=1.42, h=3.56, on=False):
    """Paired leaves below a divided transom."""
    light = warm("9b7a4e") if on else DARK
    if not w.model.detail:
        w.panel(s, z, span, h, TEAL, .03)
        w.panel(s, z+h-.81, span-.22, .58, light, .05)
        w.panel(s, z+.1, span-.22, 2.45, WOOD, .05)
        return
    leaf(w, s, z, span, h, .19, TEAL, .03)
    leaf(w, s, z+h-.83, span-.22, .7, .15, light, .05)
    for i in (-1, 0, 1):
        w.panel(s+i*.3, z+h-.83, .04, .64, TEAL, .065)
    for side in (-1, 1):
        a = s+side*(span-.22)/4
        w.panel(a, z+.08, (span-.22)/2-.03, 2.5, WOOD, .05)
        w.panel(a, z+.88, (span-.22)/2-.2, 1.5, light if on else DARK, .07)
    w.box(s, z-.12, span+.24, .34, .13, SILL, .12)
    bow(w, s, z+h-.16, span+.4, .2, .23, PALE, .1)


def eyelet(w, s, z=2.86, on=False):
    """Small round-headed opening within a moulded surround."""
    pane = warm("8d7550") if on else DARK
    if not w.model.detail:
        w.panel(s, z, .68, .95, pane, .04)
        return
    w.arch(s, z-.05, .98, 1.22, PALE, .04, 8)
    w.arch(s, z, .7, 1.03, TEAL, .06, 8)
    w.arch(s, z+.06, .56, .9, pane, .08, 8)
    w.panel(s, z+.06, .04, .86, TEAL, .095)


def cornice(w, a, b):
    """Dentils and shallow linked corbels fill the bay below the coping."""
    mid, span = (a+b)/2, b-a-.44
    w.box(mid, TOP-.2, span, .15, .2, PALE, .075)
    if not w.model.detail:
        return
    n = round(span/.29)
    for i in range(n):
        w.box(a+.22+span*(i+.5)/n, TOP-.34, .13, .1, .14, PALE, .05)
    w.panel(mid, TOP-.44, span, .08, PALE, .05)
    third = span/3
    for i in range(3):
        s = mid+(i-1)*third
        bow(w, s, TOP-1.0, third*.66, .2, .1, PALE, .05, 4)
        for side in (-1, 1):
            w.panel(s+side*third*.415, TOP-1.0, third*.17, .1, PALE, .05)
    for i in (1, 2):
        w.panel(a+.22+third*i, TOP-1.13, .17, .13, PALE, .05)


def pilasters(w, stations):
    for i, s in enumerate(stations):
        corner = i in (0, len(stations)-1)
        w.box(s, FOOT, .42, .2, TOP+.02-FOOT, BUFF, .02)
        # Weathered brick finials. The corners read larger from the street.
        if not corner:
            w.box(s, TOP, .46, .5, .27, BUFF, -.08)
            w.box(s, TOP+.27, .6, .62, .15, CAP, -.08)


def shell(m):
    ring = rectangle(0, 0, 2*X, 2*Y)
    inner = rectangle(0, 0, 2*X-.62, 2*Y-.62)
    m.prism(ring, FOOT, COPE, BUFF, cap=False)
    # Taller street parapets, lower coping at the west and rear.
    m.sides(inner[::-1], 8, inner[::-1], COPE, SHADE)
    m.cap(ring, COPE, CAP, [inner])
    m.box(X-.155, 0, COPE, .31, 2*Y, TOP-COPE, BUFF, top=CAP, bottom=False)
    m.box(-.155, Y-.155, COPE, 2*X-.31, .31, TOP-COPE, BUFF, top=CAP, bottom=False)
    m.box(-.155, -Y+.155, COPE, 2*X-.31, .31, .22, BUFF, top=CAP, bottom=False)
    # The membrane has a very low ridge along the building.
    x, y = X-.31, Y-.31
    pale = "d6d5ce"
    m.quad((-x, -y, EAVE), (0, -y, RIDGE), (0, y, RIDGE), (-x, y, EAVE), pale)
    m.quad((0, -y, RIDGE), (x, -y, EAVE), (x, y, EAVE), (0, y, RIDGE), pale)
    for a, b in ((X, Y), (X, -Y), (-X, Y)):
        sx, sy = (1 if a > 0 else -1), (1 if b > 0 else -1)
        u, v = a-sx*.2, b-sy*.2
        m.box(u, v, COPE, .62, .62, .72, BUFF, top=False)
        m.box(u, v, COPE+.72, .78, .78, .16, CAP)


def roof(m):
    # Flue at the western parapet, exhaust housing and small plumbing vents.
    m.box(-4.42, -3.9, 8, .62, .8, 2.62, BUFF, top=False)
    m.box(-4.42, -3.9, 10.62, .76, .94, .13, CAP)
    m.box(-3.2, 4.4, 8.2, 1.5, .9, 1.35, metal("a4a7a4"))
    m.box(-3.35, -8.3, 8.15, 1.25, 1.7, 1.0, metal("969b99"))
    if m.detail:
        m.column(-3.35, -8.3, 9.15, .42, .1, IRON, 10)
        for x, y in ((.7, 7.2), (.65, -5.8), (2, -7.8)):
            m.column(x, y, 8.4, .09, .85, metal("878d8c"), 6)
        for y in (-7.2, -3.6, 0, 3.6, 7.2):
            for side in (-1, 1):
                m.beam((0, y, RIDGE+.015), (side*(X-.33), y, EAVE+.015), .022, "a9aaa6", 4)


def patio(m):
    """The lean-to over the rear terrace, open toward the store."""
    lo, hi, back, front = -5.5, 4.35, -17.85, -12.2
    m.box(-.57, (back+front)/2, -.6, hi-lo, front-back, .5, "9b8776", bottom=False)
    a, b = 4.32, 4.83
    m.quad((lo, back, a), (hi, back, a), (hi, front, b), (lo, front, b), SEAM)
    m.quad((lo, front, b-.13), (hi, front, b-.13), (hi, back, a-.13), (lo, back, a-.13), "79685a")
    m.quad((lo, front, b), (hi, front, b), (hi, front, b-.13), (lo, front, b-.13), IRON)
    m.quad((hi, back, a-.13), (hi, front, b-.13), (hi, front, b), (hi, back, a), IRON)
    posts = [lo+.2+(hi-lo-.4)*i/3 for i in range(4)]
    for x in posts:
        m.box(x, front-.15, -.6, .13, .13, b+.46, IRON)
    for y in (back+.15, (back+front)/2):
        m.box(hi-.12, y, -.6, .13, .13, a+.6, IRON)
    m.box(hi-.08, (back+front)/2, -.6, .16, front-back, 1.65, SHADE)
    if m.detail:
        for i in range(1, 9):
            x = lo+(hi-lo)*i/9
            m.beam((x, back, a-.19), (x, front, b-.19), .045, "6b5748", 4)
        for x in (-3.4, -.6, 2.2):
            m.light(x, -14.8, 3.6, 4.2, "ffbd78", True)
        for x in (-3.7, -.8, 2.1):
            m.box(x, -15.4, -.1, 1.5, .75, .78, "66442f")


def build(m):
    shell(m)
    ring = rectangle(0, 0, 2*X, 2*Y)
    south, east, north, west = m.walls(ring)

    # Guadalupe Street: tall end openings, four small ones between them.
    e = [Y+v for v in EAST]
    pilasters(east, e)
    for i, (a, b) in enumerate(zip(e, e[1:])):
        c = (a+b)/2
        upper(east, c, on=i in (1, 4))
        cornice(east, a, b)
        if i in (0, 5):
            door(east, c, .1, on=i == 5)
        else:
            eyelet(east, c, on=i == 3)
    # Second Street: three equal bays.
    n = [X-v for v in NORTH[::-1]]
    pilasters(north, n)
    for i, (a, b) in enumerate(zip(n, n[1:])):
        c = (a+b)/2
        upper(north, c, on=i == 1)
        cornice(north, a, b)
        door(north, c, .16, on=i != 1)
    # The two hidden sides are plain, with openings in the recorded order.
    for i, (a, b) in enumerate(zip(e, e[1:])):
        upper(west, 2*Y-(a+b)/2, hood=False)
    for i in range(3):
        upper(south, X+(i-1)*2.9, on=i == 2, hood=False)
        if i != 1:
            leaf(south, X+(i-1)*2.9, 1.0, 1.2, 2.3, .16, DARK, .04)
    door(south, X, .0, on=True)

    # A string course marks the floor. The painted fascia is intentionally blank.
    for w, stations in ((east, e), (north, n)):
        for a, b in zip(stations, stations[1:]):
            w.box((a+b)/2, 4.72, b-a-.42, .13, .16, PALE, .065)
            if m.detail:
                w.panel((a+b)/2, 4.62, b-a-.42, .06, SHADE, .04)
    s0, s1 = e[1]-.2, e[5]+.62
    east.box((s0+s1)/2, 4.14, s1-s0, .06, .54, "e3dcc5", .17)
    east.panel((s0+s1)/2, 4.2, s1-s0-.12, .42, "252b2b", .215)

    # Entry canopy on the side street, and an unlettered blade at the corner.
    c = (e[5]+e[6])/2
    east.box(c, 2.92, 3.05, 1.2, .1, IRON, .64)
    if m.detail:
        for side in (-1, 1):
            m.wire(east.pt(c+side*1.2, 4.3, .1), east.pt(c+side*1.2, 3.02, 1.15), .025, IRON)
        m.light(*east.pt(c, 2.8, .7), 3.4, "ffbf80", True)
        m.beam(east.pt(e[6]-.25, 5.2, .1), east.pt(e[6]-.25, 5.2, 1.35), .035, IRON, 5)
        north.panel(.72, 1.35, .5, .92, IRON, .06)
        for s in n[1:3]:
            m.light(*north.pt(s, 3.3, .35), 2.6, "ffc284", True)
    east.box(e[6]-.25, 4.5, .1, 1.0, .5, "6d2d25", .8)

    roof(m)
    patio(m)
