"""Commerce Court North, 25 King Street West, Toronto.

Model north is King Street: the front faces -Y and +X points west.
Setback plans follow the City massing record. Storey levels are estimates.
"""
from math import cos, pi, sin
from art import ashlar, brass, glass, metal, rectangle, standing_seam, warm


PLACE = dict(name="Commerce Court North", at=[-79.379051892, 43.648658292],
             group="attraction", angle=196.78, view=[0, 2, 68, 17.75, 55, 215],
             detail=60,
             replace=[[(-22.4, -16.7), (22.7, -16.7), (22.6, 34.6), (-22.4, 34.6)]],
             lot=dict(ground=[-23.6, -17.9, 23.8, 35.7], surface="plaza"))

STONE = ashlar("d8cbb0")
LIGHT = ashlar("e6dbc3")
SHADE = ashlar("b9aa8d")
DEEP = ashlar("8b7f6b")
GRANITE = ashlar("8a8782")
COPPER = metal("74998a")
ROOF = standing_seam("86b8a2")
PAVER = ashlar("a5988a")
FLAT = ashlar("b9bcb3")
TAR = ashlar("938a83")
GLASS = glass("35424c")
FRAME = metal("37393a")
BRONZE = brass("7a603f")
ROOMS = ("f0c98d", "e9bd7d", "f4d5a2")

FLOOR = 3.78


def storey(n):
    """Floor level of the regular tower storeys, counted from the street."""
    return 38 + (n-9)*FLOOR


SIDE, SHOULDER, ROUNDEL = storey(24)+.9, storey(25)+1.6, storey(26)+.8
CORNER, GALLERY, CROWN = storey(29)+.6, 126.1, 138.3


def room(s, z, key):
    return (key*37 + int(z*3)*19 + int((s+40)*2)*23 + int(z)*key) % 41


def slab(m, w, s, z, wide, depth, high, tint, out=0):
    """A projecting strip without its hidden back and bottom faces."""
    a, b, f = s-wide/2, s+wide/2, out+depth/2
    w.panel(s, z, wide, high, tint, f)
    m.quad(w.pt(a, z, -.05), w.pt(a, z, f), w.pt(a, z+high, f), w.pt(a, z+high, -.05), tint)
    m.quad(w.pt(b, z, f), w.pt(b, z, -.05), w.pt(b, z+high, -.05), w.pt(b, z+high, f), tint)
    m.quad(w.pt(a, z+high, f), w.pt(b, z+high, f), w.pt(b, z+high, -.05), w.pt(a, z+high, -.05), tint)


def pair(m, w, s, q, z, wide, high, key, arched=False, sill=False):
    """Two sashes either side of a mullion that hides the seam at a distance."""
    if not m.detail and all(room(s+t, z, key) >= 5 for t in (-q, q)):
        w.panel(s, z, 2*q+wide, high, GLASS, .13)
    else:
        for t in (-q, q):
            pane(m, w, s+t, z, wide, high, key, arched, sill=sill)


def pane(m, w, s, z, wide, high, key, arched=False, out=.13, sill=True):
    """One window. The same rooms are lit at both levels of detail."""
    n = room(s, z, key)
    tint = warm(ROOMS[n % 3]) if n < 5 else GLASS
    if arched and m.detail:
        w.arch(s, z, wide, high, tint, out, 6)
    elif arched:
        # A clipped head reads as round from far away.
        r = wide/2
        w.panel(s, z, wide, high-r, tint, out)
        m.quad(w.pt(s-r, z+high-r, out), w.pt(s+r, z+high-r, out),
               w.pt(s+r*.5, z+high-.1, out), w.pt(s-r*.5, z+high-.1, out), tint)
    else:
        w.panel(s, z, wide, high, tint, out)
    if m.detail:
        if sill:
            w.panel(s, z-.2, wide+.24, .2, LIGHT, out+.07)
        w.panel(s, z+high*.5-.05, wide, .09, FRAME, out+.05)


def ring(m, w, s, z, r0, r1, tint, out, n):
    """Flat half-round band around an arch springing at z."""
    def at(r, i):
        a = pi*i/n
        return w.pt(s+r*cos(a), z+r*sin(a), out)
    for i in range(n):
        m.quad(at(r0, i), at(r1, i), at(r1, i+1), at(r0, i+1), tint)


def roundel(m, w, s, z, r, out=.12):
    if not m.detail:
        return
    n = 10
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(w.pt(s, z, out), w.pt(s+r*cos(a), z+r*sin(a), out),
              w.pt(s+r*cos(b), z+r*sin(b), out), SHADE)


def great_window(m, w, s, z, wide, high, key):
    """Tall banking hall window with a stone archivolt and bronze grid."""
    r, n = wide/2, 14 if m.detail else 6
    spring = z+high-r
    ring(m, w, s, spring, r, r+1.05, LIGHT, .1, n)
    w.arch(s, z, wide, high, GLASS, .1, n)
    # A few occupied panes, not a glowing wall.
    for i, j in ((0, 1), (1, 2), (2, 0), (3, 2), (1, 4)):
        if (i+j+key) % 3:
            w.panel(s-r+(i+.5)*wide/4, z+.2+j*(high-r)/5, wide/4-.2, (high-r)/5-.2,
                    warm("d9b173"), .17)
    if m.detail:
        for i in range(1, 4):
            t = -r+i*wide/4
            w.panel(s+t, z, .13, high-r+(r*r-t*t)**.5, FRAME, .23)
        for j in range(1, 6):
            w.panel(s, z+j*(high-r)/5, wide, .13, FRAME, .24)
        w.box(s, z-.45, wide+1.2, .5, .45, LIGHT, .2)
        for t in (-1, 1):
            w.box(s+t*(r+.55), spring-.9, 1.25, .4, .9, SHADE, .15)


def corbels(m, w, s, z, wide):
    """Arcaded corbel course under a coping."""
    w.panel(s, z+.42, wide, .3, LIGHT, .2)
    if m.detail:
        n = max(3, round(wide/.72))
        for i in range(n):
            w.panel(s-wide/2+(i+.5)*wide/n, z, .3, .44, DEEP, .16)


def coping(m, path, z, out=.22):
    """Thin copper cap over a parapet. Drawn along the listed outline."""
    for w in m.walls(path):
        if not m.detail:
            if w.length > 1.5:
                w.panel(w.length/2, z-.16, w.length+out, .34, COPPER, .22)
                m.quad(w.pt(0, z+.18, .22), w.pt(w.length, z+.18, .22),
                       w.pt(w.length, z+.18, -.48), w.pt(0, z+.18, -.48), COPPER)
            continue
        w.box(w.length/2, z-.16, w.length+out, .7, .34, COPPER, -.13)


def parapet_roof(m, path, z, deck):
    m.cap(path, z, deck)
    coping(m, path, z)


def spot(w, axis, value):
    """Distance along a wall to a model coordinate."""
    a, b = w.a[axis], w.b[axis]
    return (value-a)/(b-a)*w.length


def faces(m, x0, y0, x1, y1):
    """North, east, south, west walls of a rectangle in model space."""
    return m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


# ---------------------------------------------------------------- podium

BASE = [(-22.3, -16.8), (-9.2, -16.8), (-9.2, -16.2), (9.1, -16.2), (9.1, -16.8), (22.8, -16.8),
        (22.6, 34.6), (-22.3, 34.6), (-22.3, 28.1), (-22.3, 13.5), (-22.3, 7.2), (-22.3, -7.4)]
CORNICE, PODIUM = 21.4, 34.0


def upper_pair(m, w, s, key, double=True):
    """Three storeys above the cornice: square, tall round, small round."""
    if not double:
        pane(m, w, s, 22.75, 1.25, 2.1, key)
        pane(m, w, s, 26.0, 1.25, 2.75, key+1, True)
        pane(m, w, s, 30.0, 1.1, 1.6, key+2, True)
    else:
        pair(m, w, s, .95, 22.75, 1.25, 2.1, key, sill=True)
        pair(m, w, s, .95, 26.0, 1.25, 2.75, key+1, True, True)
        pair(m, w, s, .95, 30.0, 1.1, 1.6, key+2, True, True)
        if m.detail:
            corbels(m, w, s, 32.2, 4.1)
            w.box(s, 22.5, .32, .32, 9.0, LIGHT, .12)


def entrance(m):
    """Deep round arch on King Street. The carved tympanum stays plain."""
    r, back, front, spring, n = 4.7, -13.7, -16.2, 9.6, 16 if m.detail else 8
    w = m.wall((-9.2, front), (9.1, front))
    c = spot(w, 0, 0)
    arc = [(r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    top = 15.0
    for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
        # Stone above the opening, then the curved soffit.
        m.quad((x1, front, z1), (x0, front, z0), (x0, front, top), (x1, front, top), STONE)
        m.quad((x0, front, z0), (x1, front, z1), (x1, back, z1), (x0, back, z0), SHADE)
    ring(m, w, c, spring, r, r+.75, LIGHT, .1, n)
    if m.detail:
        ring(m, w, c, spring, r+.95, r+1.5, SHADE, .1, n)
        for t in (-1, 1):
            w.box(c+t*(r+.72), spring-1.1, 1.5, .5, 1.1, SHADE, .15)
    d = m.wall((-r, back), (r, back))
    d.panel(r, 4.2, 6.2, 4.7, GLASS, .1)
    d.panel(r, .3, 6.2, 3.0, GLASS, .1)
    for t in (-2, 1):
        d.panel(r+t, .4, 1.1, 2.6, warm("e8bd7c"), .16)
    d.panel(r+.6, 4.6, 1.3, 3.6, warm("d9b173"), .16)
    d.box(r, 3.3, 7.2, .9, .75, FRAME, .5)     # blank canopy fascia
    d.box(r, 9.0, 9.3, .5, .55, LIGHT, .2)     # lintel below the plain tympanum
    if m.detail:
        for t in (-3.1, -1.05, 1.05, 3.1):
            d.box(r+t, .2, .2, .3, 8.7, BRONZE, .2)
        for t in (-4.1, 4.1):
            d.box(r+t, .2, .75, .75, 8.8, LIGHT, .4)
    m.light(0, front-1.2, 3.2, 8.5, "ffcf8e")


def podium(m):
    r, back = 4.7, -13.7
    notch = BASE[:3] + [(-r, -16.2), (-r, back), (r, back), (r, -16.2)] + BASE[3:]
    m.prism(notch, 0, 15.0, STONE, cap=False)
    m.prism(BASE, 15.0, PODIUM, STONE, cap=False)
    m.cap(BASE, PODIUM-.35, PAVER)
    coping(m, BASE, PODIUM)
    entrance(m)

    north_e, north_c, north_w = (m.wall((-22.3, -16.8), (-9.2, -16.8)),
                                 m.wall((-9.2, -16.2), (9.1, -16.2)),
                                 m.wall((9.1, -16.8), (22.8, -16.8)))
    west = m.wall((22.8, -16.8), (22.6, 34.6))
    south = m.wall((22.6, 34.6), (-22.3, 34.6))
    east = m.wall((-22.3, 34.6), (-22.3, -16.8))

    for w in (north_e, north_c, north_w, west, south, east):
        s, n = w.length/2, w.length
        w.box(s, CORNICE-.45, n+.5, .75, .6, LIGHT, .12)
        if w is not north_c:
            w.box(s, 0, n+.2, .5, 1.75, GRANITE, .02)
        if m.detail:
            w.box(s, CORNICE+.15, n+.8, .95, .22, SHADE, .14)
            count = int(n/.9)
            for i in range(count):
                w.panel((i+.5)*n/count, CORNICE-.85, .42, .4, DEEP, .1)

    # King Street, centre bay: a small colonnade over the arch.
    c = spot(north_c, 0, 0)
    for i in range(8):
        pane(m, north_c, c+(i-3.5)*1.7, 17.0, 1.2, 2.5, 3+i)
        if m.detail and i:
            north_c.box(c+(i-4)*1.7, 16.9, .34, .34, 2.75, LIGHT, .2)
    for i in (-1, 0, 1):
        upper_pair(m, north_c, c+i*5.1, 11+i)
    for t in (-7.3, 7.3):
        roundel(m, north_c, c+t, 14.6, .85)
    for i, w in enumerate((north_e, north_w)):
        s = w.length/2
        ring(m, w, s, 6.6, 2.5, 3.25, LIGHT, .1, 12 if m.detail else 5)
        w.arch(s, 3.4, 5, 5.7, GLASS, .1, 12 if m.detail else 5)
        w.panel(s+(1.2 if i else -1.2), 3.6, 1.0, 1.9, warm("e3b777"), .17)
        if m.detail:
            for t in (-1.25, 0, 1.25):
                w.panel(s+t, 3.4, .13, 5.1, FRAME, .22)
            w.panel(s, 6.1, 5, .13, FRAME, .23)
        for j, t in enumerate((-3.3, 3.3)):
            pane(m, w, s+t, 12.4, 1.35, 2.7, 20+j+i*3)
            pair(m, w, s+t, .95, 17.2, 1.25, 2.3, 24+j+i, sill=True)
            upper_pair(m, w, s+t, 31+j+i*5)

    # Jordan Street and the court side share the same measured rhythm.
    for k, w in enumerate((east, west)):
        def at(y, w=w):
            return spot(w, 1, y)
        great_window(m, w, at(20.8), 4.6, 7.2, 12.2, k)
        for t in (15.4, 26.2):
            roundel(m, w, at(t), 17.4, .9)
        for i, y in enumerate((-4.9, 0, 4.9)):
            w.arch(at(y), 2.9, 2.5, 5.4, GLASS, .12, 8 if m.detail else 4)
            if m.detail:
                ring(m, w, at(y), 7.05, 1.25, 1.8, LIGHT, .1, 8)
            if (i+k) % 2:
                w.panel(at(y), 3.2, .95, 2.3, warm("e3b777"), .18)
            if m.detail:
                w.panel(at(y), 2.9, .12, 5.2, FRAME, .24)
            pair(m, w, at(y), .95, 12.4, 1.2, 2.7, 40+i+k*4, sill=True)
            pair(m, w, at(y), .95, 17.3, 1.2, 2.3, 47+i+k*4, sill=True)
            upper_pair(m, w, at(y), 53+i+k*6)
        for i, y in enumerate((-12.1, 10.4)):
            pane(m, w, at(y), 12.4, 1.3, 2.7, 61+i+k)
            pane(m, w, at(y), 17.3, 1.3, 2.3, 65+i+k)
            upper_pair(m, w, at(y), 70+i*2+k, False)
        for i, y in enumerate((15.9, 20.8, 25.7)):
            upper_pair(m, w, at(y), 77+i+k*3)
        pane(m, w, at(31.3), 12.4, 1.3, 3.0, 82+k)
        pane(m, w, at(31.3), 17.3, 1.3, 2.3, 85+k)
        upper_pair(m, w, at(31.3), 88+k, False)
        # Flat pilasters mark the bay breaks in the survey outline.
        for y in (-16.0, -7.9, 7.7, 13.0, 28.6, 33.8):
            slab(m, w, at(y), 1.75, .9, .3, CORNICE-2.3, LIGHT, .04)
            slab(m, w, at(y), CORNICE+.4, .8, .3, PODIUM-CORNICE-.9, LIGHT, .04)

    # Three great windows light the banking hall from the courtyard.
    for i, x in enumerate((-12.4, 0, 12.4)):
        great_window(m, south, spot(south, 0, x), 4.6, 7.2, 12.2, i+1)
        pair(m, south, spot(south, 0, x), .95, 18.1, 1.2, 1.9, 93+i, sill=True)
    for i, x in enumerate((-12.4, -6.2, 0, 6.2, 12.4)):
        upper_pair(m, south, spot(south, 0, x), 98+i)
    for i, x in enumerate((-19.6, 19.8)):
        s = spot(south, 0, x)
        south.panel(s, .3, 1.7, 4.2, FRAME, .32)
        upper_pair(m, south, s, 105+i, False)
        for t in (-2.2, 2.2):
            slab(m, south, s+t, 1.75, .5, .3, CORNICE-2.3, LIGHT, .04)
    for x in (-9.3, -3.1, 3.1, 9.3):
        slab(m, south, spot(south, 0, x), CORNICE+.4, .9, .35, PODIUM-CORNICE-.9, LIGHT, .04)

    # Rear roof: hall roof, raised slab and two plant rooms, all sized by eye above the survey slab.
    m.box(0, 21.05, 33.6, 21, 14.9, 2.2, STONE, top=FLAT, bottom=False)
    m.box(0, 22.85, 35.8, 21, 11.3, 1.1, COPPER, top=FLAT, bottom=False)
    m.box(-16.7, 24.4, 33.6, 9.8, 17.4, 3.0, LIGHT, top=TAR, bottom=False)
    m.box(13.9, 25.4, 33.6, 5.6, 15.4, 2.6, LIGHT, top=TAR, bottom=False)
    m.box(20.25, 16.6, 33.6, 3.8, 5.8, 1.9, STONE, top=COPPER, bottom=False)
    if m.detail:
        m.column(-17.2, 21.3, 36.6, .45, .9, metal("a9aaa5"), 8)
        for x in (-5.5, 4.2):
            m.box(x, 30.9, 33.6, 1.1, .8, .8, metal("a9aaa5"), bottom=False)


# ----------------------------------------------------------------- tower

def bay_strip(m, w, s, wide, z0, z1):
    w.panel(s, z0, wide, z1-z0, SHADE, .05)


def shaft_side(m, w, k, mid, half, side_wall):
    """Three bays of paired windows for the fifteen plain storeys."""
    pitch = half*2/3
    for b in (-1, 0, 1):
        s = mid+b*pitch
        bay_strip(m, w, s, 3.5, 38.7, storey(24)-.5)
        for f in range(9, 24):
            pair(m, w, s, .92, storey(f)+.95, 1.3, 2.05, k*9+b*3+f)
        slab(m, w, s, 38.2, .54, .3, storey(24)-38.2, LIGHT, .08)
    for b in (-1.5, -.5, .5, 1.5):
        edge = abs(b) > 1
        if edge and side_wall:
            continue
        slab(m, w, mid+b*pitch, 38.2, 1.0, .42, storey(24)-38, LIGHT, .1)


def tower(m):
    # Terrace stage at the full podium width.
    stage = [(-20.2, -13.6), (-9.7, -13.6), (-9.7, -14.5), (9.7, -14.5), (9.7, -13.6), (20.2, -13.6),
             (20.2, 13.6), (-20.2, 13.6)]
    m.prism(stage, 33.6, 38.0, STONE, cap=PAVER)
    coping(m, stage, 38.35)

    # Corner towers and recessed middles, one continuous stepped outline.
    plus = [(-13.9, -13.6), (-7.65, -13.6), (-7.65, -12.8), (7.65, -12.8), (7.65, -13.6), (13.8, -13.6),
            (13.8, -7.2), (13.0, -7.2), (13.0, 7.2), (13.8, 7.2), (13.8, 13.6),
            (7.65, 13.6), (7.65, 12.7), (-7.65, 12.7), (-7.65, 13.6), (-13.9, 13.6),
            (-13.9, 7.2), (-13.1, 7.2), (-13.1, -7.2), (-13.9, -7.2)]
    m.prism(plus, 38, SHOULDER, STONE, cap=FLAT)
    coping(m, plus, SHOULDER)
    for sx in (-1, 1):
        x = sx*14.65
        m.box(x, -.3, 38, 3.4, 18, SIDE-38, STONE, top=FLAT, bottom=False)
        coping(m, rectangle(x, -.3, 3.4, 18), SIDE)

    north = m.wall((-13.9, -13.6), (13.8, -13.6))
    south = m.wall((13.8, 13.6), (-13.9, 13.6))
    west = m.wall((13.8, -13.6), (13.8, 13.6))
    east = m.wall((-13.9, 13.6), (-13.9, -13.6))
    shaft_side(m, m.wall((-7.65, -12.8), (7.65, -12.8)), 1, 7.65, 7.65, True)
    shaft_side(m, m.wall((7.65, 12.7), (-7.65, 12.7)), 2, 7.65, 7.65, True)
    shaft_side(m, m.wall((16.35, -9.3), (16.35, 8.7)), 3, 9, 8.4, False)
    shaft_side(m, m.wall((-16.35, 8.7), (-16.35, -9.3)), 4, 9, 8.4, False)
    for k, w in enumerate((north, east, south, west)):
        for j, s in enumerate((2.3, w.length-2.3)):
            for f in range(9, 25):
                pane(m, w, s, storey(f)+.95, 1.2, 2.05, 13*k+5*j+f)

    # Arcaded band where the middle steps forward, storeys 24 and 25.
    low = storey(24)-.1
    for sx, sy, w, d in ((0, -1, 18, 2), (0, 1, 18, 2), (-1, 0, 2, 18), (1, 0, 2, 18)):
        m.box(sx*12.6, sy*12.65, low, w, d, ROUNDEL-low, STONE, top=FLAT)
        coping(m, rectangle(sx*12.6, sy*12.65, w, d), ROUNDEL)
    band = faces(m, -13.6, -13.65, 13.6, 13.65)
    for k, w in enumerate(band):
        c = w.length/2
        for b in (-1, 0, 1):
            s = c+b*5.2
            pair(m, w, s, .92, storey(24)+.8, 1.3, 2.5, 120+k*3+b, True, True)
            for q in (-1.25, 0, 1.25):
                pane(m, w, s+q, storey(25)+.8, .8, 1.75, 130+k*3+b, True, sill=False)
            corbels(m, w, s, storey(26)-.65, 3.9)
        for t in (-7.9, 7.9):
            roundel(m, w, c+t, storey(26)-.2, .62)
        for b in (-2.6, 2.6):
            slab(m, w, c+b, low, 1.0, .5, ROUNDEL-low+.3, LIGHT, .1)

    # Next pair of steps.
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*10.05, sy*10.05, SHOULDER, 4.9, 4.9, CORNER-SHOULDER, STONE, top=FLAT, bottom=False)
            coping(m, rectangle(sx*10.05, sy*10.05, 4.9, 4.9), CORNER)
    m.box(0, 0, SHOULDER, 22.2, 22.2, GALLERY-SHOULDER, STONE, top=PAVER, bottom=False)
    coping(m, rectangle(0, 0, 22.2, 22.2), GALLERY)
    for k, w in enumerate(faces(m, -12.5, -12.5, 12.5, 12.5)):
        for j, s in enumerate((2.3, w.length-2.3)):
            for f in (26, 27, 28):
                pane(m, w, s, storey(f)+.9, 1.2, 2.05, 140+5*k+3*j+f)
    for k, w in enumerate(faces(m, -11.1, -11.1, 11.1, 11.1)):
        c = w.length/2
        for j, s in enumerate((1.25, w.length-1.25)):
            for f in (29, 30, 31):
                pane(m, w, s, storey(f)+1.0, 1.0, 1.95, 150+5*k+3*j+f, f == 31)
        for b in (-1, 0, 1):
            s = c+b*5.4
            bay_strip(m, w, s, 3.7, ROUNDEL, GALLERY-1.6)
            for f in (26, 27, 28):
                pane(m, w, s, storey(f)+.95, 2.1, 2.05, 160+k*4+b+f)
            pane(m, w, s, storey(29)+.8, 2.1, 3.0, 170+k*4+b, True)
            if m.detail:
                ring(m, w, s, storey(29)+2.75, 1.05, 1.5, LIGHT, .15, 8)
            pair(m, w, s, .85, storey(30)+.95, 1.1, 1.8, 180+k*4+b, sill=True)
            pair(m, w, s, .85, storey(31)+.6, 1.1, 2.0, 190+k*4+b, True, True)
            corbels(m, w, s, GALLERY-1.35, 3.7)
        # Piers end in plain tapered blocks. The carved heads are left out.
        for b in (-8.3, -2.7, 2.7, 8.3):
            slab(m, w, c+b, ROUNDEL-.4, 1.45, 1.5, GALLERY-ROUNDEL+.9, LIGHT)
            x, y = w.xy(c+b, 0)
            m.prism(rectangle(x, y, 1.7, 1.6, w.angle), GALLERY+.5, GALLERY+4.0, STONE, bottom=True,
                    roof=rectangle(*w.xy(c+b, -.25), 1.05, 1.0, w.angle))


def crown(m):
    m.box(0, 0, GALLERY, 17.8, 17.8, CROWN-GALLERY, STONE, top=False, bottom=False)
    for k, w in enumerate(faces(m, -8.9, -8.9, 8.9, 8.9)):
        c = w.length/2
        for b in (-1, 0, 1):
            s = c+b*5.4
            w.arch(s, GALLERY+.5, 2.5, 5.9, DEEP, .1, 10 if m.detail else 4)
            if m.detail:
                ring(m, w, s, GALLERY+5.15, 1.25, 1.75, LIGHT, .14, 10)
            corbels(m, w, s, GALLERY+7.9, 3.9)
            if m.detail:
                for i in range(7):
                    w.panel(s+(i-3)*.55, CROWN-2.3, .27, 1.35, DEEP, .1)
            else:
                w.panel(s, CROWN-2.3, 3.6, 1.35, SHADE, .1)
        for b in (-2.7, 2.7):
            w.box(c+b, GALLERY, 1.2, 1.1, CROWN-GALLERY-1.6, LIGHT, .25)
            w.box(c+b, CROWN-1.6, 1.1, .7, 2.4, LIGHT, 0)
        w.box(c, CROWN-.16, 17.8, .6, .34, COPPER, -.25)
        m.light(*w.xy(c, 1.4), GALLERY+1.5, 11, "ffd8a0")
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*8.55, sy*8.55, GALLERY, 2.2, 2.2, CROWN-GALLERY-1.6, LIGHT, bottom=False)
            m.box(sx*8.35, sy*8.35, CROWN-1.6, 1.75, 1.75, 2.4, LIGHT, bottom=False)
    # Low hipped copper roof with its round vent. The vent tops out at 142.9 m.
    m.prism(rectangle(0, 0, 16.9, 16.9), CROWN-1.0, 141.2, ROOF, roof=rectangle(0, 0, .9, .9))
    m.column(0, 0, 140.7, .8, 1.4, metal("c3c9c4"), 12 if m.detail else 6)
    m.column(0, 0, 142.1, 1.0, .8, metal("d5d9d5"), 12 if m.detail else 6, upper=.35)
    if m.detail:
        for x, y in rectangle(0, 0, 16.9, 16.9):
            m.wire((x, y, CROWN-.95), (0, 0, 141.25), .1, metal("9cc7b4"))


def build(m):
    podium(m)
    tower(m)
    crown(m)
