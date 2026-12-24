"""Harvard Art Museums. The 1927 brick Fogg faces Quincy Street. The 2014
cedar wing faces Prescott Street, and two hipped glass lanterns join them.

Axes follow the building: +X towards Prescott Street, +Y towards Broadway.
Heights are lidar elevations less 9.05 m, the map's ground at the origin.
"""
from art import (ashlar, brick, circle, clear_glass, glass, metal, pavers,
                 rectangle, shingle, warm)

PLACE = dict(
    name="Harvard Art Museums", at=[-71.11412373, 42.37413199], angle=-10.7,
    group="attraction", view=[2, -1, 9, 18.15, 56, -128], detail=90, frame=205,
    # The generated museum is one polygon anchored at the origin.
    replace=[[0, 0, 24, 24]],
    # The survey joins the museum's low ramp to the Carpenter Center as a
    # 15 m wall. Trim that arm and leave the rest of the neighbour in place.
    buildingCut=[[(24.2, -42.5), (30, -42.5), (30, -25.1), (24.2, -25.1)],
                 [(8.2, -55.9), (27.4, -46.8), (30, -42.5), (24.2, -42.5), (6.5, -51.3)]])

BRICK = brick("a8604b")
PALE = brick("99543f")
STONE = ashlar("e2d6bd")
TRIM = "eee4cd"
SLATE = shingle("8d9391")
FLAT = "dcdcd5"
CEDAR = ("b9aa98", "ad9e8c", "c1b3a1", "b4a593")
JOINT = "ddd6c9"
WHITE = metal("c6cdcc")
PANE = glass("8d9fa2")
DARK = glass("455760")
SOLAR = glass("2c3a4c")
CONCRETE = ashlar("c4c1b8")
GRANITE = ashlar("b7b4ac")
LAWN = "86975a"
IVY = "5d7d47"
IRON = "3f4545"
LAMP = warm("5b5a50")


def rect(u0, u1, v0, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def slab(m, u0, u1, v0, v1, z0, z1, tint, top=None, bottom=False):
    m.box((u0+u1)/2, (v0+v1)/2, z0, u1-u0, v1-v0, z1-z0, tint, top=top, bottom=bottom)


def sash(m, w, s, z, wide, tall, lit=False, rows=4, cols=2, head=None):
    """Stone surround, a dark or occupied pane and white glazing bars."""
    w.panel(s, z-.22, wide+.56, tall+.44, TRIM, .07)
    w.panel(s, z, wide, tall, LAMP if lit else DARK, .13)
    if m.detail:
        for i in range(1, cols):
            w.panel(s-wide/2+wide*i/cols, z, .07, tall, TRIM, .17)
        for i in range(1, rows):
            w.panel(s, z+tall*i/rows-.03, wide, .06, TRIM, .17)
        w.box(s, z-.36, wide+.7, .3, .17, TRIM, .12)
    if head == "pediment":
        top = z+tall+.22
        w.box(s, top, wide+.95, .5, .24, TRIM, .2)
        m.tri(w.pt(s-wide/2-.47, top+.24, .3), w.pt(s+wide/2+.47, top+.24, .3),
              w.pt(s, top+.95, .3), TRIM)
    elif head and m.detail:
        w.box(s, z+tall+.22, wide+.75, .36, .24, TRIM, .14)


def balustrade(m, w, z, tall, bays, margin=0):
    """Brick piers alternating with open stone balusters."""
    step = (w.length-2*margin)/bays
    for i in range(bays):
        s = margin+(i+.5)*step
        w.panel(s, z, step*.5, tall, TRIM, .06)
        if m.detail:
            for k in range(5):
                w.panel(s+(k-2)*step*.09, z+.08, step*.04, tall-.16, "8f8776", .1)


# ---- 1927 Fogg Museum ----------------------------------------------------

def fogg_ring(i=0.):
    """Two pavilions and the recessed range between them, set in by i."""
    w, e, r, n, s = -29.4+i, -10.25-i, -27.9+i, 35.9-i, 18.3+i
    return [(w, -n), (e, -n), (e, -19.5), (-16.5, -19.5), (-16.5, 19.5), (e, 19.5),
            (e, n), (w, n), (w, s), (r, s), (r, -s), (w, -s)]


def fogg(m):
    ring = fogg_ring()
    m.prism(ring, -2.4, 14.3, BRICK, cap=False)
    m.prism(fogg_ring(-.12), -2.4, 1.75, GRANITE, cap=False)
    # Gutter, slate slopes and flat roof. The profile follows the lidar.
    m.cap(ring, 14.1, FLAT)
    m.sides(fogg_ring(1.45), 14.1, fogg_ring(5.2), 16.95, SLATE)
    m.cap(fogg_ring(5.2), 16.95, FLAT)
    if m.detail:
        for j in range(9):
            m.column(-22.2, -26+j*6.5, 16.95, .5, .22, "b9c1c1", 8)
    walls = m.walls(ring)
    # South, south court, north court, north, west pavilions and recessed front.
    faces = {0: 4, 1: 3, 5: 3, 6: 4, 7: 3, 9: 9, 11: 3}
    for i, w in enumerate(walls):
        if i in (2, 3, 4):
            continue
        mid, size = w.length/2, w.length
        if i in (8, 10):
            size += .4
        w.box(mid, 11.75, size, .32, .34, STONE, .1)
        w.box(mid, 12.3, size+.5, .75, .28, STONE, .3)
        w.box(mid, 12.58, size+.9, 1.1, .3, STONE, .45)
        w.box(mid, 14.18, size+.25, .5, .27, STONE, .02)
        if i not in faces:
            continue
        n = faces[i]
        step = w.length/n
        balustrade(m, w, 12.95, 1.2, n)
        if m.detail:
            for k in range(round(w.length/.82)):
                w.box((k+.5)*w.length/round(w.length/.82), 12.09, .32, .5, .21, TRIM, .22)
        for j in range(n):
            s = (j+.5)*step
            if i == 9 and j == 4:
                continue
            north = i in (5, 6)
            sash(m, w, s, 3.0, 1.85, 3.5, (i*5+j*3) % 8 == 1, 6, 4, "pediment")
            w.panel(s, 8.75, 1.95, 1.7, PALE, .06)
            if m.detail:
                w.panel(s, 10.45, 2.05, .09, "71402f", .09)
            if north:
                sash(m, w, s, -.3, 1.6, 1.35, False, 2, 4)
    entrance(m, walls[9])


def entrance(m, w):
    s = w.length/2
    # Limestone doorcase with a plain, unlettered tablet above it.
    w.panel(s, 1.7, 5.0, 6.1, STONE, .1)
    for side in (-1, 1):
        w.box(s+side*1.95, 1.7, .8, .55, 5.15, STONE, .3)
        w.box(s+side*1.95, 1.7, 1.0, .75, .75, TRIM, .3)
    w.box(s, 6.85, 5.4, .95, .5, TRIM, .4)
    for side in (-1, 1):
        a, b, c = s+side*2.7, s+side*.75, s+side*.75
        pts = [w.pt(a, 7.35, .6), w.pt(b, 7.35, .6), w.pt(c, 8.75, .6), w.pt(s+side*1.5, 8.35, .6)]
        if side > 0:
            pts.reverse()
        m.quad(*pts, TRIM)
    w.box(s, 7.35, 1.15, .5, 1.85, TRIM, .45)
    w.panel(s, 1.8, 2.3, 4.6, TRIM, .32)
    w.panel(s, 1.85, 1.75, 2.75, LAMP, .37)
    w.arch(s, 4.85, 1.75, 1.2, DARK, .37, 8)
    w.panel(s, 9.5, 4.7, .85, STONE, .08)
    if m.detail:
        w.panel(s, 1.85, .12, 2.75, TRIM, .42)
        for z in (2.5, 3.2, 3.9):
            w.panel(s, z, 1.75, .06, TRIM, .42)
        for side in (-1, 1):
            w.box(s+side*2.7, 3.5, .3, .4, 1.7, IRON, .3)
            m.light(*w.xy(s+side*2.7, 1.0), 4.2, 5.5, "ffbf84")
    # Granite flight from the brick sidewalk up to the door.
    for k in range(10):
        u = -28.0-.62*(k+1)
        slab(m, u, -27.8, -4.2, 4.2, -.6, 1.7-.155*k, GRANITE)
    for v in (-4.55, 4.55):
        a, b = (-34.4, v, 1.2), (-28.4, v, 2.65)
        slab(m, -34.5, -28, v-.22, v+.22, -.6, .5, GRANITE)
        if m.detail:
            m.beam(a, b, .06, IRON, 4)
            for p in (0, .33, .66, 1):
                x = a[0]+(b[0]-a[0])*p
                m.beam((x, v, .4), (x, v, a[2]+(b[2]-a[2])*p), .04, IRON, 4)


# ---- Courtyard block and the roof lanterns --------------------------------

def court(m):
    ring = rect(-16.6, 9.4, -20.1, 20.1)
    m.prism(ring, -2.4, 20.1, BRICK, cap=FLAT)
    for i, w in enumerate(m.walls(ring)):
        L, mid = w.length, w.length/2
        w.box(mid, 18.15, L+.6, .7, .3, STONE, .3)
        w.box(mid, 18.45, L+1.0, 1.0, .32, STONE, .4)
        w.box(mid, 20.05, L+.3, .55, .4, STONE, .05)
        if i in (0, 2):
            # Only the bays clear of the Fogg wing are exposed.
            first = 6.6 if i == 0 else .3
            span = 19.0
            w.box(first+span/2, 10.75, span, .3, .42, STONE, .1)
            for j in range(7):
                s = first+(j+.5)*span/7
                k = i*11+j
                if i == 0 and j == 0:
                    w.panel(s, 1.95, 1.9, 3.3, TRIM, .07)
                    w.arch(s, 2.0, 1.25, 2.9, "f1ead9", .13)
                else:
                    sash(m, w, s, 2.6, 1.5, 3.5, k % 9 == 4, 6, 4, "lintel")
                if i == 2:
                    sash(m, w, s, -1.0, 1.4, 1.9, False, 3, 4)
                sash(m, w, s, 7.6, 1.4, 2.35, k % 7 == 2, 4, 4)
                sash(m, w, s, 12.0, 1.4, 2.35, k % 8 == 5, 4, 4)
                sash(m, w, s, 16.05, 1.3, 1.5, k % 6 == 3, 2, 1)
                w.panel(s, 18.85, 1.5, 1.12, TRIM, .07)
                if m.detail:
                    for q in range(5):
                        w.panel(s+(q-2)*.28, 18.93, .12, .96, "8f8776", .1)


def lantern(m, low, high, half, z0, ridge, z1, across, along, lit):
    """A half hip. One long slope climbs from low to high, two end slopes meet
    it, and the tall side towards the other lantern is upright."""
    flip = high < low

    def face(*p):
        tint = p[-1]
        p = list(p[:-1])
        if flip:
            p.reverse()
        if len(p) == 3:
            m.tri(*p, tint)
        else:
            m.quad(*p, tint)

    a, b = (low, -half, z0), (low, half, z0)
    c, d = (high, half, z0), (high, -half, z0)
    p, q = (high, -ridge, z1), (high, ridge, z1)
    face(b, a, p, q, PANE)
    face(a, d, p, PANE)
    face(c, b, q, PANE)
    face(d, c, q, p, PANE)

    def slope(t, v, up=0.):
        return (low+(high-low)*t, v, z0+(z1-z0)*t+up)

    def end(t, u, side, up=0.):
        return (u, side*(half-(half-ridge)*t), z0+(z1-z0)*t+up)

    # Occupied conservation studios behind a few individual panes.
    for row, col in lit:
        t0, t1 = row/across, (row+1)/across
        dv = 2*ridge/along
        v0 = -ridge+col*dv
        face(slope(t0, v0+dv, .09), slope(t0, v0, .09),
             slope(t1, v0, .09), slope(t1, v0+dv, .09), warm("a3b9bb"))
    for e, f in ((a, p), (b, q), (p, q), (a, b), (a, d), (b, c), (d, p), (c, q)):
        m.beam(e, f, .15, WHITE, 4)
    rows = range(1, across) if m.detail else range(2, across, 3)
    for i in rows:
        t = i/across
        v = half-(half-ridge)*t
        u = low+(high-low)*t
        m.wire(slope(t, -v, .12), slope(t, v, .12), .055, WHITE)
        for side in (-1, 1):
            m.wire(end(t, u, side, .12), end(t, high, side, .12), .055, WHITE)
    if not m.detail:
        return
    n = round(2*half/1.75)
    for i in range(1, n):
        v = -half+2*half*i/n
        t = min(1, (half-abs(v))/(half-ridge))
        m.wire(slope(0, v, .12), slope(t, v, .12), .055, WHITE)
    n = round(abs(high-low)/1.75)
    for i in range(1, n):
        t = i/n
        u = low+(high-low)*t
        for side in (-1, 1):
            m.wire(end(0, u, side, .12), end(t, u, side, .12), .055, WHITE)


def roof(m):
    slab(m, -15.9, 9.15, -19.4, 19.4, 20.1, 22.15, PANE, top=WHITE)
    lantern(m, -15.8, 8.9, 19.3, 22.3, 7.9, 33.15, 12, 9,
            [(1, 2), (1, 6), (2, 4), (3, 7), (4, 1)])
    # Glazed slot and catwalk between the brick and the cedar.
    # Its ends lean in with the lanterns.
    side = [(-18.2, 18), (18.2, 18), (11.6, 27.6), (-11.6, 27.6)]
    slab(m, 9.4, 11.25, -18.2, 18.2, -2.4, 18, DARK, top=False)
    for (v0, z0), (v1, z1) in zip(side[1:], side[2:]+side[:1]):
        m.quad((9.4, v0, z0), (11.25, v0, z0), (11.25, v1, z1), (9.4, v1, z1),
               "aab0af" if z0 == z1 else DARK)
    for u, turn in ((9.4, -1), (11.25, 1)):
        m.quad(*[(u, v, z) for v, z in side[::turn]], DARK)
    if m.detail:
        for v in (-6, -2.4, 2, 5.6):
            slab(m, 9.5, 11.1, v-.9, v+.9, 27.6, 28.9, metal("c3c9c8"))
    slab(m, 11.3, 21.5, -17.8, 17.8, 17.35, 19.85, PANE, top=False)
    slab(m, 11.2, 21.75, -18.05, 18.05, 19.85, 20.05, WHITE)
    lantern(m, 20.3, 12.1, 16.6, 20.1, 8.7, 33.45, 9, 8, [(1, 1), (1, 5), (2, 3)])


# ---- 2014 cedar wing -------------------------------------------------------

def cedar(m, w, z0, z1, joints=0):
    """Long weathered boards. Broad courses keep the grain at a distance."""
    n = max(2, round((z1-z0)/(.62 if m.detail else 2.5)))
    for i in range(n):
        a, b = z0+(z1-z0)*i/n, z0+(z1-z0)*(i+1)/n
        w.panel(w.length/2, a, w.length, b-a, CEDAR[i*3 % 4], 0)
    for i in range(1, joints+1):
        w.panel(w.length*i/(joints+1), z0, .1, z1-z0, JOINT, .05)


def clad(m, u0, u1, v0, v1, z0, z1, skip=(), joints=0):
    ring = rect(u0, u1, v0, v1)
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            cedar(m, w, z0, z1, joints if i == 1 else 0)
    m.cap(ring, z1, FLAT)
    m.quad(*[(*p, z0) for p in ring[::-1]], "a39786")


def garden(m, u0, u1, v0, v1, z0, z1, bars):
    """A winter garden, a clear glass box held in a white steel frame."""
    outward = 1 if v1 > 0 else -1
    back = v0 if outward > 0 else v1
    slab(m, u0, u1, v0, v1, z0-.35, z0, "9b9c97", bottom=True)
    slab(m, u0, u1, v0, v1, z1, z1+.3, "c4c8c5", bottom=True)
    inner = m.wall((u1, back), (u0, back)) if outward > 0 else m.wall((u0, back), (u1, back))
    inner.panel(inner.length/2, z0, inner.length, z1-z0, glass("5d7178"), .12)
    for f in (.28, .72):
        inner.panel(inner.length*f, z0+.3, 1.3, 2.5, LAMP, .2)
    for i, w in enumerate(m.walls(rect(u0, u1, v0, v1))):
        if (i == 0 and outward > 0) or (i == 2 and outward < 0):
            continue
        w.panel(w.length/2, z0, w.length, z1-z0, clear_glass("b5d3d8"), -.05)
        n = bars if i in (0, 2) else 2
        for k in range(n+1):
            w.box(.09+(w.length-.18)*k/n, z0, .16, .2, z1-z0, WHITE)
        if m.detail:
            w.box(w.length/2, z0+(z1-z0)*.62, w.length, .14, .12, WHITE)


def prescott(m):
    # Concrete podium under the overhang, widening along Broadway.
    podium = [(9.4, -26.4), (28.7, -26.4), (28.7, 1.5), (26.9, 1.5), (26.9, 22.6),
              (23.4, 25.6), (14.2, 31.2), (11.1, 31.2), (11.1, 20.1), (9.4, 20.1)]
    m.prism(podium, -2.4, 1.95, CONCRETE, cap=pavers("bdb9b0"))
    # Ramp from the Broadway corner to the Prescott Street doors.
    a, b = (21.5, -.75), (1.5, 1.95)
    m.quad((26.9, b[0], b[1]), (28.7, b[0], b[1]), (28.7, a[0], a[1]), (26.9, a[0], a[1]), "c9c5bb")
    m.quad((28.7, b[0], -2.4), (28.7, a[0], -2.4), (28.7, a[0], a[1]), (28.7, b[0], b[1]), CONCRETE)
    m.quad((28.7, a[0], -2.4), (26.9, a[0], -2.4), (26.9, a[0], a[1]), (28.7, a[0], a[1]), CONCRETE)
    if m.detail:
        rails = [[(28.55, -26, 1.95), (28.55, 1.5, 1.95), (28.55, 21.4, -.72)],
                 [(26.8, 2, 1.95), (26.8, 22.5, 1.95), (23.3, 25.45, 1.95), (14.2, 31.0, 1.95), (11.3, 31.0, 1.95)]]
        for path in rails:
            for z in (.55, 1.05):
                m.rail([(u, v, h+z) for u, v, h in path], .035, "8c9393", 3)
            for (x0, y0, h0), (x1, y1, h1) in zip(path, path[1:]):
                n = max(1, round(((x1-x0)**2+(y1-y0)**2)**.5/2.6))
                for k in range(n):
                    t = k/n
                    x, y, h = x0+(x1-x0)*t, y0+(y1-y0)*t, h0+(h1-h0)*t
                    m.beam((x, y, h), (x, y, h+1.05), .035, "8c9393", 3)
    # Recessed glass at street level, with the doors on the entrance axis.
    ring = rect(11.1, 25.4, -25.2, 21.6)
    m.prism(ring, 1.95, 4.95, DARK, cap=False)
    for i, w in enumerate(m.walls(ring)):
        if i == 3:
            continue
        n = round(w.length/2.6)
        for k in range(n):
            s = (k+.5)*w.length/n
            if i == 1 and k in (0, 1, 2, 5, 6, 12, 13):
                w.panel(s, 1.95, w.length/n-.02, 3.0, "a89d8d", .05)
            elif (k*5+i) % 4 == 1:
                w.panel(s, 2.1, 1.7, 2.45, LAMP, .06)
            if m.detail:
                w.panel(s-w.length/n/2, 1.95, .1, 3.0, WHITE, .1)
        if i == 1:
            w.box(25.2, 1.95, 4.2, 1.5, 2.75, glass("6f8f98"), .75)
            w.panel(25.2, 2.0, 1.9, 2.4, LAMP, 1.55)
            if m.detail:
                for side in (-2.05, -.98, 0, .98, 2.05):
                    w.panel(25.2+side, 1.98, .09, 2.7, WHITE, 1.6)
                m.light(*w.xy(25.2, 2.4), 3.6, 7, "ffcf98")

    clad(m, 11.1, 29.4, -26.4, 23, 4.95, 17.35, joints=2)
    # The west board fin on Broadway and the projecting panel to the south.
    clad(m, 11.1, 13.9, 23, 29.8, 1.95, 17.35, (0,))
    fin = m.wall((13.9, 29.8), (11.1, 29.8))
    fin.panel(1.4, 8.0, .55, 5.4, glass("6d848b"), .06)
    garden(m, 13.95, 22.5, 23, 27, 6.1, 12.05, 4)
    garden(m, 11.5, 16.8, -30.2, -26.4, 5.4, 12.45, 2)
    clad(m, 16.8, 22.2, -30.3, -26.4, 3.9, 13.1, (2,))
    if m.detail:
        for u in (14.6, 21.9):
            m.beam((u, 23, 4.95), (u, 26.8, 5.8), .1, WHITE, 4)
        for u in (22.5, 13.95):
            m.beam((u, 27.2, 6), (u, 27.2, 12.9), .09, WHITE, 4)
        m.beam((13.95, 27.2, 12.9), (22.5, 27.2, 12.9), .1, WHITE, 4)
        m.beam((13.95, 27.2, 6), (22.5, 27.2, 6), .1, WHITE, 4)
    # Low solar panels on the flat roof.
    for u in (24.6, 26.7):
        if m.detail:
            for k in range(13):
                v = -17.2+k*2.85
                m.box(u, v, 17.42, 1.65, 2.6, .16, SOLAR, bottom=False)
        else:
            m.box(u, -.1, 17.42, 1.65, 37, .16, SOLAR, bottom=False)
    for v in (-20.6, -23.2):
        m.box(19.6, v, 17.42, 14, 1.7, .16, SOLAR, bottom=False)
    for w in m.walls(rect(11.1, 29.4, -26.4, 23)):
        w.box(w.length/2, 17.35, w.length, .22, .2, JOINT, -.11)


# ---- Ground, neighbouring edges and the shared ramp ------------------------

def grounds(m):
    # Raised lawn over the lower level, falling south to the Carpenter Center.
    top = [(-10.2, 1.9), (9.4, 1.95), (26, 1.95)]
    for (u0, z0), (u1, z1) in zip(top, top[1:]):
        m.quad((u0, -31, z0), (u1, -31, z1), (u1, -20, z1), (u0, -20, z0), LAWN)
        m.quad((u0, -38, .94-.012*u0), (u1, -38, .94-.012*u1), (u1, -31, z1), (u0, -31, z0), LAWN)
    m.quad((-10.2, -38, .2), (-10.2, -38, 1.06), (-10.2, -31, 1.9), (-10.2, -31, .2), GRANITE)
    if m.detail:
        # Round skylights in the lawn.
        for u, v in ((-7.6, -23), (-3.2, -22.6), (-.4, -24.6), (-4.4, -27.2),
                     (-7.4, -28.6), (1.8, -28.4), (4.6, -26.6), (6.8, -24.4), (6.2, -29.6)):
            m.column(u, v, 1.9, .62, .24, "cfd6d2", 10, cap=glass("a9bcbb"))
    # Ivy bank behind a granite curb on either side of the Quincy Street steps.
    for v0, v1 in ((-35.9, -4.8), (4.8, 35.9)):
        def curb(v): return .72-.018*v
        def bank(v): return 1.62-.01*v
        m.quad((-35.2, v1, curb(v1)), (-35.2, v0, curb(v0)),
               (-27.9, v0, bank(v0)), (-27.9, v1, bank(v1)), IVY)
        m.quad((-35.45, v1, -1.6), (-35.45, v0, -1.6),
               (-35.45, v0, curb(v0)+.1), (-35.45, v1, curb(v1)+.1), GRANITE)
        m.quad((-35.45, v1, curb(v1)+.1), (-35.45, v0, curb(v0)+.1),
               (-35.15, v0, curb(v0)+.1), (-35.15, v1, curb(v1)+.1), GRANITE)
        for v, sign in ((v0, 1), (v1, -1)):
            p = [(-35.45, v, -1.6), (-27.9, v, -1.6), (-27.9, v, bank(v)), (-35.45, v, curb(v)+.1)]
            m.quad(*(p if sign > 0 else p[::-1]), GRANITE)


RAMP = [(28, -26.4, 1.98), (28, -38, 3.3), (27.9, -41, 3.65), (26.9, -43.9, 3.9),
        (24.9, -46, 4.15), (22, -47.6, 4.45), (16.5, -50.1, 5.0), (7.3, -53.85, 5.6)]


def ramp(m):
    """The concrete walk continues Prescott Street's curve to its neighbour."""
    left, right = [], []
    for i, (x, y, z) in enumerate(RAMP):
        a, b = RAMP[max(0, i-1)], RAMP[min(len(RAMP)-1, i+1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = 1.75/(dx*dx+dy*dy)**.5
        left.append((x-dy*k, y+dx*k, z))
        right.append((x+dy*k, y-dx*k, z))

    def drop(p, z):
        return p[0], p[1], p[2]+z
    for i in range(len(RAMP)-1):
        a, b, c, d = right[i], right[i+1], left[i+1], left[i]
        deep = -5.5 if i < 2 else -.55
        m.quad(a, b, c, d, "cfcabd")
        m.quad(drop(d, deep), drop(c, deep), drop(b, deep), drop(a, deep), CONCRETE)
        for p, q in ((b, a), (d, c)):
            m.quad(drop(p, deep), drop(q, deep), drop(q, .95), drop(p, .95), CONCRETE)
            m.quad(drop(q, 0), drop(p, 0), drop(p, .95), drop(q, .95), CONCRETE)
    for x, y, z in (RAMP[3], RAMP[5], RAMP[6]):
        m.column(x, y, -1, .42, z+.5, CONCRETE, 10, cap=False)
    # Close the trimmed edge of the neighbour with a plain concrete wall.
    m.box(7.05, -53.55, -.5, 4.3, .3, 16.85, "b7b5b4", angle=-1.12, bottom=False)


def build(m):
    fogg(m)
    court(m)
    roof(m)
    prescott(m)
    grounds(m)
    ramp(m)
