"""Founders Library, Howard University. Red brick ranges and a stone clock tower."""
from math import pi, hypot
from art import brick, ashlar, shingle, metal, washed, lit_stone, warm, glass, rectangle, circle, edges
from architecture import steps
from details import pediment, roundel

PLACE = dict(
    name="Founders Library",
    at=[-77.01968178, 38.92231471],
    angle=6.95,
    group="landmark",
    order=88,
    detail=60,
    # The survey joins this building to the lower Undergraduate Library deck.
    # Clip our part only. The middle cut stops at the wall to keep the link.
    buildingCut=[[(-35.4, .74), (34.4, .74), (34.4, 18.2), (-35.4, 18.2)],
                 [(-35.4, -8.4), (33.3, -8.4), (33.3, .74), (-35.4, .74)],
                 [(-35.4, -20.2), (34.4, -20.2), (34.4, -8.4), (-35.4, -8.4)]],
    # Two evergreens flank the front walk in place of generic round crowns.
    clear=[[0, 21, 19, 9]],
    view=[0, 3, 14, 18.95, 55, 152],
    anchor=[0, 10, 44],
)

RED = brick("9a5442")
STONE = ashlar("d8cdb7")
TRIM = "e9e0cd"
PALE = "ece5d6"
WHITE = lit_stone("f3f0e8")
SLATE = shingle("6c727a")
COPPER = metal("86aa9d")
FLAT = "b9b7b0"
DARK = glass("46545c")
ROOMS = [warm("5c5f58"), warm("665f50")]

G = .4                  # north doorstep above the ground at the origin
SILL, BELT = G+1.25, G+4.65
EAVE, ATTIC = G+11.35, G+16.2
FLAT_Z = G+15.2
W, I, T, P = 33.3, 22.4, 5.1, 7.9       # wing, inner wing, tower, pavilion
RIDGE = (W+I)/2
NORTH, SOUTH, PORCH = 16.6, -16.6, -18.7
PLAN = [(-W, SOUTH), (-I, SOUTH), (-I, -15.3), (-P, -15.3), (-P, PORCH),
        (P, PORCH), (P, -15.3), (I, -15.3), (I, SOUTH), (W, SOUTH),
        (W, NORTH), (I, NORTH), (I, 15), (T, 15), (T, 15.35),
        (-T, 15.35), (-T, 15), (-I, 15), (-I, NORTH), (-W, NORTH)]


def grow(ring, d):
    """Offset a right-angled counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            n = hypot(b[0]-a[0], b[1]-a[1])
            dx += d*(b[1]-a[1])/n
            dy -= d*(b[0]-a[0])/n
        out.append((x+dx, y+dy))
    return out


def ledge(m, ring, z, top, out, paint):
    """A projecting band with mitred corners, open where the wall stands."""
    rim = grow(ring, out)
    m.sides(rim, z, rim, top, paint)
    for (a, b), (c, d) in zip(edges(ring), edges(rim)):
        m.quad((*c, top), (*d, top), (*b, top), (*a, top), paint)
        if m.detail:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), paint)


def blocks(wall, z, gap, size, out, start=0, end=None):
    """Modillions beneath a cornice."""
    end = wall.length if end is None else end
    n = max(1, round((end-start)/gap))
    for i in range(n):
        wall.box(start+(i+.5)*(end-start)/n, z, size, out, size*.85, TRIM, out/2, top=False)


def pane(face, floor, bay):
    """Scattered occupied rooms, identical at both levels of detail."""
    k = (face*37+floor*23+bay*bay*11+bay*5+face*floor*7) % 17
    return ROOMS[k % 2] if k in (2, 7, 11) else DARK


def sash(w, s, z, width, h, paint, arched=False, key=False):
    shape = w.arch if arched else w.panel
    more = dict(n=8 if m_detail(w) else 5) if arched else {}
    shape(s, z-.12, width+.34, h+.29, TRIM, .05, **more)
    shape(s, z, width, h, paint, .09, **more)
    if not m_detail(w):
        return
    w.box(s, z-.2, width+.55, .22, .17, TRIM, .1)
    for u in (-width/6, width/6):
        w.panel(s+u, z, .05, h-(width*.14 if arched else 0), TRIM, .115)
    for t in (.25, .5, .75) if h > 2.6 else (.33, .67):
        w.panel(s, z+h*t, width, .1 if t == .5 else .05, TRIM, .12)
    if key:
        if not arched:
            w.panel(s, z+h+.1, width+.75, .42, TRIM, .07)
        w.box(s, z+h-(.02 if arched else 0), .34, .26, .72, TRIM, .1)


def m_detail(w):
    return w.model.detail


def quoins(w, s, z, top, width):
    """Dressed limestone strips, coursed in the near view."""
    w.panel(s, z, width, top-z, STONE, .1)
    if m_detail(w):
        n = round((top-z)/.62)
        for i in range(1, n):
            w.panel(s, z+(top-z)*i/n, width, .055, "b9ad98", .125)


def finial(m, x, y, z, h):
    m.box(x, y, z, h*.36, h*.36, h*.3, TRIM, bottom=False)
    m.lathe(x, y, [(h*.09, z+h*.3), (h*.2, z+h*.55), (h*.07, z+h*.78), (h*.1, z+h*.86), (0, z+h)],
            TRIM, 7 if m.detail else 4)


def ranges(m):
    m.prism(PLAN, SILL-.4, EAVE, RED, cap=False)
    base = grow(PLAN, .13)
    m.prism(base, -5.2, SILL-.35, STONE, cap=False)
    ledge(m, PLAN, SILL-.35, SILL-.2, .2, TRIM)
    ledge(m, PLAN, BELT, BELT+.34, .11, TRIM)
    ledge(m, PLAN, EAVE-1.05, EAVE-.42, .15, TRIM)
    ledge(m, PLAN, EAVE-.42, EAVE, .62, TRIM)
    walls = m.walls(PLAN)

    # Two-window gabled wing ends, facing the yard and the hill.
    for i in (0, 8, 10, 18):
        w = walls[i]
        for j, u in enumerate((3.75, w.length-3.75)):
            sash(w, u, SILL+.08, 1.5, 2.45, pane(i, 0, j))
            sash(w, u, G+5.75, 1.5, 3.05, pane(i, 1, j), key=True)
        for u in (.72, w.length-.72):
            quoins(w, u, SILL-.2, EAVE-1.05, 1.44)
        pediment(w, w.length/2, EAVE+.02, w.length+1.24, 4.0, RED, TRIM, .12)
        roundel(w, w.length/2, EAVE+1.42, .78, DARK, TRIM, .2, .2, 16 if m.detail else 8)
        if m.detail:
            # A plain flowing band stands in for the carved swags.
            for side in (-1, 1):
                swag(w, w.length/2+side*.8, w.length/2+side*2.9, EAVE+1.45, .5, .22)
            for side in (-1, 1):
                for k in range(7):
                    t = (k+.6)/7.4
                    w.box(w.length/2+side*6.05*(1-t), EAVE-.38+3.9*t, .24, .36, .24, TRIM, .2, top=False)

    # Nine bays along each wing. The west doorway is fourth from the north.
    for i in (9, 19):
        w = walls[i]
        for j in range(9):
            s = 1.75+(w.length-3.5)*(j+.5)/9
            if i == 9 or j != 3:
                sash(w, s, SILL+.08, 1.55, 2.45, pane(i, 0, j))
            sash(w, s, G+5.75, 1.55, 3.05, pane(i, 1, j), key=True)
        for u in (.72, w.length-.72):
            quoins(w, u, SILL-.2, EAVE-1.05, 1.44)

    # Tall arched reading-room windows to the north, flat arches to the south.
    for i in (12, 16):
        w = walls[i]
        for j in range(5):
            s = .75+(w.length-1.5)*(j+.5)/5
            sash(w, s, SILL+.08, 1.5, 2.45, pane(i, 0, j))
            sash(w, s, G+5.45, 1.85, 4.0, pane(i, 1, j), True, True)
    for i in (2, 6):
        w = walls[i]
        for j in range(6):
            s = .25+(w.length-.5)*(j+.5)/6
            sash(w, s, SILL+.08, 1.3, 2.45, pane(i, 0, j))
            sash(w, s, G+5.75, 1.3, 3.3, pane(i, 1, j), key=True)

    w = walls[4]
    c = w.length/2
    for j in range(5):
        s = c+(j-2)*2.55
        if j != 2:
            sash(w, s, SILL+.08, 1.35, 2.45, pane(4, 0, j))
        sash(w, s, G+5.75, 1.35, 3.05, pane(4, 1, j), key=True)
    for u in (.68, w.length-.68):
        quoins(w, u, SILL-.2, EAVE-1.05, 1.36)
    # The blank panel and its surround replace a doorway on this side.
    w.box(c, SILL-.2, 2.7, .3, 3.45, TRIM, .12)
    w.panel(c, SILL+.45, 1.6, 2.35, "f1ece2", .29)
    if m.detail:
        for u in (-1.12, 1.12):
            w.box(c+u, SILL-.1, .32, .22, 3.05, TRIM, .34)
        w.box(c, SILL+3.2, 3.0, .5, .28, TRIM, .3)
        m.rail([w.pt(c+u, SILL+3.42+.55*(1-(u/1.5)**2), .36) for u in (-1.5, -.9, -.3, .3, .9, 1.5)],
               .12, TRIM, 4)
    pediment(w, c, EAVE+.02, w.length+1.24, 4.05, "ddd3c0", TRIM, .12)
    if m.detail:
        for side in (-1, 1):
            swag(w, c+side*.35, c+side*2.1, EAVE+2.0, .65, .2)
            swag(w, c+side*2.1, c+side*3.7, EAVE+1.6, .5, .2)

    if m.detail:
        for i, w in enumerate(walls):
            if w.length > 4:
                blocks(w, EAVE-.68, 1.05, .3, .5)
        # Basement lights behind the railed wells.
        for i in (2, 4, 6):
            w = walls[i]
            n = 5 if i == 4 else 6
            for j in range(n):
                w.panel(.25+(w.length-.5)*(j+.5)/n, -.75, 1.15, .85, DARK, .16)
        for x in (-1, 1):
            a, b = sorted((x*6.2, x*21.8))
            fence(m, a, b, 17.3)


def swag(w, a, b, z, drop, out):
    """A plain hanging curve in place of carved garlands."""
    pts = [w.pt(a+(b-a)*k/6, z-drop*(1-(k/3-1)**2), out) for k in range(7)]
    w.model.rail(pts, .09, TRIM, 4)


def fence(m, a, b, y):
    """Iron rail around the north light wells, kept to a few solid bars."""
    iron = "30383a"
    for z in (G+.18, G+1.0):
        m.box((a+b)/2, y, z, b-a, .06, .07, iron)
    n = round((b-a)/.6)
    for i in range(n+1):
        m.box(a+(b-a)*i/n, y, G-.5, .05, .05, 1.5, iron, bottom=False)


def roofs(m):
    e, n, s, o = EAVE, 17.2, -17.2, W+.6
    top = e+4.02
    # Central deck, one plane between the wing ridges.
    m.cap([(-RIDGE, -10.9), (RIDGE, -10.9), (RIDGE, 9.6), (-RIDGE, 9.6)], top, FLAT)
    for q in (-1, 1):
        def face(*pts):
            pts = [(q*x, y, z) for x, y, z in pts]
            if q < 0:
                pts.reverse()
            (m.tri if len(pts) == 3 else m.quad)(*pts, SLATE)
        face((o, s, e), (o, n, e), (RIDGE, n, top), (RIDGE, s, top))
        # Short inner slopes run into valleys at the central block.
        face((RIDGE, n, top), (I-.6, n, e), (I-.6, 15, e), (RIDGE, 9.6, top))
        face((RIDGE, 9.6, top), (I-.6, 15, e), (I-.6, 9.6, top))
        face((I-.6, s, e), (RIDGE, s, top), (RIDGE, -10.9, top), (I-.6, -15.9, e))
        # Dormered south slope.
        face((P, -15.9, e), (I-.6, -15.9, e), (RIDGE, -10.9, top), (P, -10.9, top))
        if m.detail:
            m.beam((q*RIDGE, s, top+.03), (q*RIDGE, n, top+.03), .11, "8d9294", 4)
        for j in range(6):
            x = q*(P+.25+(I-P-.5)*(j+.5)/6)
            dormer(m, x, -14.7)

    # Attic storey, its north roof and the stepped chimney gables.
    for q in (-1, 1):
        x0, x1 = sorted((q*T, q*I))
        ring = [(x0, 5), (x1, 5), (x1, 15), (x0, 15)]
        m.prism(ring, EAVE, ATTIC, RED, cap=False)
        w = m.wall((x1, 15), (x0, 15))
        for j in range(5):
            u = .75+(w.length-1.5)*(j+.5)/5
            sash(w, u, G+12.45, 1.45, 2.05, pane(20+q, 2, j))
        w.box(w.length/2, ATTIC-.42, w.length, .62, .42, TRIM, .24)
        quoins(w, .55 if q > 0 else w.length-.55, EAVE, ATTIC-.42, 1.1)
        if m.detail:
            blocks(w, ATTIC-.6, .7, .18, .4)
        peak = ATTIC+2.75
        m.quad((x1, 15.55, ATTIC), (x0, 15.55, ATTIC), (x0, 10, peak), (x1, 10, peak), SLATE)
        m.quad((x0, 4.6, ATTIC), (x1, 4.6, ATTIC), (x1, 10, peak), (x0, 10, peak), SLATE)
        gable(m, q*(I-.05), peak)


def gable(m, x, peak):
    """One stepped parapet carrying a linked pair of chimney stacks."""
    for y, d, z in ((10, 10.4, ATTIC+.75), (10, 7.8, peak-.35), (10, 6.2, peak+1.65)):
        m.box(x, y, ATTIC-1.1, 1.0, d, z-ATTIC+1.1, RED, bottom=False, top=TRIM)
    for y in (7.75, 12.25):
        m.box(x, y, ATTIC, 1.4, 2.1, peak-ATTIC+2.75, RED, bottom=False)
        m.box(x, y, peak+2.75, 1.6, 2.3, .26, TRIM)
        if m.detail:
            m.box(x, y, peak+3.01, .7, 1.3, .12, "4a4541", bottom=False)
    if m.detail:
        for y in (5.45, 14.55):
            m.box(x, y, ATTIC+.75, 1.2, 1.35, .16, TRIM)


def dormer(m, x, y):
    e = EAVE+.95
    m.box(x, y+1.0, e-.3, 1.35, 2.2, 1.85, TRIM, bottom=False, top=False)
    w = m.wall((x-.67, y-.1), (x+.67, y-.1))
    w.panel(.67, e+.2, .85, 1.12, DARK, .05)
    if m.detail:
        w.panel(.67, e+.72, .85, .07, TRIM, .08)
        w.panel(.67, e+.2, .05, 1.12, TRIM, .08)
    a, b, z, r = x-.83, x+.83, e+1.55, e+2.25
    m.tri((a, y-.25, z), (b, y-.25, z), (x, y+.45, r), SLATE)
    m.quad((b, y-.25, z), (b, y+2.3, z), (x, y+2.6, r), (x, y+.45, r), SLATE)
    m.quad((a, y+2.3, z), (a, y-.25, z), (x, y+.45, r), (x, y+2.6, r), SLATE)


def rooftop(m):
    """Pavilion attic and the equipment seen in the District's 2023 photo."""
    z = EAVE+4.02
    ring = [(-P, -17.9), (P, -17.9), (P, -10.6), (-P, -10.6)]
    m.prism(ring, EAVE, G+16.3, RED, cap=FLAT)
    ledge(m, ring, G+16.05, G+16.5, .12, TRIM)
    front = m.wall(*ring[:2])
    for u in (.6, 2*P-.6):
        quoins(front, u, EAVE, G+16.05, 1.2)
    for x, w, h in ((-4.0, 2.6, 2.3), (0, 5.4, 1.7), (4.0, 2.6, 2.3)):
        m.box(x+.8, -9.6, z, w, 3.1, h, RED, bottom=False, top="aaa9a3")
    # Shallow skylight wells with raised curbs.
    for x in (-12.8, 13.4):
        m.box(x, -3, z, 11.9, 4.4, .45, "777b7b", bottom=False, top="9b9c98")
        if m.detail:
            m.box(x, -3, z+.45, 11.3, 3.8, .04, "a9aaa5", bottom=False)
            for k in range(1, 5):
                m.box(x-5.65+k*2.26, -3, z+.49, .09, 3.8, .05, "868b8b", bottom=False)
    m.box(-24.0, -1, z+.25, 1.5, 12.6, 1.0, "d5d8d6")
    m.box(.3, -3.6, z+.5, 2.6, 2.7, 2.0, "9aa9a4")
    if m.detail:
        m.box(-24.0, 3.8, z+.2, 2.8, 2.2, 1.3, "cdd1cf")
        m.column(.3, -3.6, z+2.5, 1.08, .22, "3c4549", 14)
        for k in range(3):
            m.box(.3, -3.6, z+2.74, 1.9, .24, .05, "d8dcda", k*pi/3)
        for y in (-7.3, -7.8):
            m.beam((3.4, y, z+.5), (25, y, z+.5), .13, "a9b1b2", 5)
        for k in range(8):
            m.box(4.2+k*2.9, -7.55, z, .12, 1.0, .5, "7e8586", bottom=False)
        for x, y in ((-19.3, .9), (20.7, 1.1)):
            m.box(x, y, z, .95, .95, .8, RED, bottom=False, top="5b5450")
        m.column(26, 1.3, z, .55, .9, "dfe2e0", 8)
        for x, y in ((25.6, 8.2), (-19.5, -6.8), (26.2, -4.4)):
            m.column(x, y, z, .22, .7, "d0d3d0", 6)


def entrance(m):
    """Paired columns and a deep arch below the three-part stair window."""
    w = m.wall((T, 15.35), (-T, 15.35))
    c = w.length/2
    for u in (.55, w.length-.55):
        quoins(w, u, SILL-.2, ATTIC, 1.1)
    z = G+.72
    w.box(c, z-.05, 5.7, .5, 4.35, STONE, .22)
    w.arch(c, z, 2.45, 3.7, "b9ad97", .5, 10 if m.detail else 5)
    w.arch(c, z, 2.0, 3.4, warm("d6b67e"), .53, 10 if m.detail else 5)
    w.panel(c, z, 2.0, 2.4, "e4dfd3", .56)
    for u in (-2.4, -1.62, 1.62, 2.4):
        x, y = w.xy(c+u, .82)
        m.column(x, y, z, .29, 3.75, TRIM, 10 if m.detail else 6, .25)
        if m.detail:
            m.box(x, y, z, .72, .72, .16, TRIM)
            m.box(x, y, z+3.7, .7, .7, .14, TRIM)
    w.box(c, z+3.84, 5.9, 1.15, .8, TRIM, .56)
    w.box(c, z+4.64, 6.5, 1.5, .28, TRIM, .66)
    if m.detail:
        w.panel(c, z, .07, 2.4, "8c8475", .585)
        for u in (-.5, .5):
            for v, h in ((.25, .75), (1.2, .95)):
                w.panel(c+u, z+v, .62, h, "cbc4b5", .585)
        w.panel(c, z+2.42, 2.0, .12, TRIM, .585)
        w.box(c, z+3.35, .4, .35, .5, TRIM, .6)
    # Three-part window above the door, then the triple light at the attic.
    w.box(c, G+5.65, 5.0, .22, 3.05, STONE, .1)
    w.arch(c, G+5.75, 2.75, 4.55, TRIM, .24, 10 if m.detail else 5)
    w.arch(c, G+5.8, 2.0, 4.1, ROOMS[0], .28, 10 if m.detail else 5)
    for u in (-1.9, 1.9):
        w.panel(c+u, G+5.95, .55, 2.35, DARK, .24)
    for u, width in ((-1.5, .8), (0, 1.55), (1.5, .8)):
        sash(w, c+u, G+12.45, width, 2.05, DARK)
    if m.detail:
        for t in (.22, .44, .66):
            w.panel(c, G+5.8+4.1*t, 2.0, .07, TRIM, .31)
        for u in (-.5, 0, .5):
            w.panel(c+u, G+5.8, .06, 3.5, TRIM, .31)
        w.box(c, G+10.1, .5, .3, .7, TRIM, .3)
    steps(w, c, z, 7.6, 3.1, z-G+.6, STONE, count=6 if m.detail else 3, out=.4)
    m.light(*w.xy(c, 1.4), z+3.2, 7, "ffc887")

    # West doorway with its small pediment.
    w = m.wall((-W, NORTH), (-W, SOUTH))
    s = 1.75+(w.length-3.5)*3.5/9
    w.box(s, z-.1, 3.5, .5, 3.75, STONE, .22)
    w.panel(s, z, 1.75, 3.1, "dcd6c9", .5)
    w.panel(s, z+2.5, 1.6, .5, ROOMS[1], .54)
    for u in (-1.35, 1.35):
        m.column(*w.xy(s+u, .9), z, .24, 3.4, TRIM, 9 if m.detail else 5, .2)
    w.box(s, z+3.4, 3.6, 1.35, .45, TRIM, .62)
    a, b, p = w.pt(s-2, z+3.85, 1.4), w.pt(s+2, z+3.85, 1.4), w.pt(s, z+4.85, 1.4)
    c0, c1, c2 = w.pt(s-2, z+3.85, 0), w.pt(s+2, z+3.85, 0), w.pt(s, z+4.85, 0)
    m.tri(a, b, p, TRIM)
    m.quad(b, c1, c2, p, "86aa9d")
    m.quad(c0, a, p, c2, "86aa9d")
    if m.detail:
        w.panel(s, z, .06, 2.5, "8f8878", .54)
    steps(w, s, z, 4.6, 2.9, z-G+1.4, STONE, count=6 if m.detail else 3, out=.4)
    m.light(*w.xy(s, 1.5), z+2.8, 5, "ffc887")


def tower(m):
    """Three tower stages fitted between the attic and the surveyed summit."""
    cy = 10.35
    d = 2*T
    base = rectangle(0, cy, d, 10)
    m.prism(base, EAVE, ATTIC, RED, cap=False)
    ledge(m, base, ATTIC-.45, ATTIC, .3, TRIM)
    z1 = G+22.6
    m.prism(base, ATTIC, z1, RED, cap=COPPER)
    ledge(m, base, ATTIC+.95, ATTIC+1.3, .12, TRIM)
    ledge(m, base, z1-1.1, z1-.45, .15, STONE)
    ledge(m, base, z1-.45, z1, .6, TRIM)
    for i, w in enumerate(m.walls(base)):
        c = w.length/2
        w.box(c, ATTIC+1.35, 2.3, .2, 3.6, TRIM, .08)
        w.panel(c, ATTIC+1.75, 1.45, 2.65, ROOMS[0] if i == 2 else DARK, .21)
        if m.detail:
            w.panel(c, ATTIC+3.05, 1.45, .1, TRIM, .24)
            for u in (-.24, .24):
                w.panel(c+u, ATTIC+1.75, .05, 2.65, TRIM, .24)
            for u in (.6, 2.55, w.length-2.55, w.length-.6):
                w.box(u, ATTIC+1.3, .9, .24, z1-1.1-ATTIC-1.3, RED, .1, top=False)
            blocks(w, z1-.66, .75, .24, .45)
    for sx in (-1, 1):
        for sy in (-1, 1):
            finial(m, sx*4.75, cy+sy*4.6, z1, 1.45)
            if m.detail:
                finial(m, sx*3.75, cy+sy*4.6, z1, 1.1)

    # Limestone clock room.
    z2 = G+28.45
    room = rectangle(0, cy, 6.7, 6.7)
    m.prism(rectangle(0, cy, 7.5, 7.5), z1, z1+.75, PALE)
    m.prism(room, z1+.75, z2, PALE, cap=COPPER)
    ledge(m, room, z2-1.0, z2-.5, .12, PALE)
    ledge(m, room, z2-.5, z2, .5, PALE)
    for w in m.walls(room):
        c = w.length/2
        for u in (.5, w.length-.5):
            w.box(u, z1+.75, .72, .2, z2-1.75-z1, PALE, .08, top=False)
        y = z1+2.95
        roundel(w, c, y, 1.62, PALE, "d3c8b2", .06, .2, 24 if m.detail else 12)
        if m.detail:
            w.clock(c, y, 1.32, .15, ink="33393c", hour=10, minute=9)
            blocks(w, z2-.68, .6, .2, .36)
        else:
            roundel(w, c, y, 1.32, washed("fff2d0"), "6a6c69", .15, .14, 12)
    deck = rectangle(0, cy, 6.9, 6.9)
    for w in m.walls(deck):
        w.box(w.length/2, z2, w.length, .28, .2, PALE, -.14)
        w.box(w.length/2, z2+.92, w.length, .32, .17, PALE, -.14)
        if m.detail:
            for k in range(1, 18):
                w.box(w.length*k/18, z2+.2, .15, .15, .72, PALE, -.14, top=False)
        else:
            w.panel(w.length/2, z2+.2, w.length, .72, "cfc8ba", -.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*3.25, cy+sy*3.25, z2, .62, .62, 1.15, PALE, bottom=False)
            finial(m, sx*3.25, cy+sy*3.25, z2+1.15, 1.15)

    # Octagonal cupola, copper dome, open lantern and vane.
    a = pi/8
    m.box(0, cy, z2, 5.3, 5.3, 1.1, WHITE, bottom=False)
    drum = circle(0, cy, 2.42, 8, a)
    z3 = z2+5.25
    m.prism(drum, z2+1.1, z3, WHITE, cap=False)
    m.prism(circle(0, cy, 2.62, 8, a), z2+1.1, z2+1.5, WHITE)
    m.prism(circle(0, cy, 2.72, 8, a), z3-.35, z3, WHITE, bottom=True)
    for w in m.walls(drum):
        c = w.length/2
        w.arch(c, z2+1.85, .95, 2.65, DARK, .05, 6 if m.detail else 4)
        if m.detail:
            w.panel(c, z2+1.85, .06, 2.45, WHITE, .08)
            for t in (.3, .6):
                w.panel(c, z2+1.85+2.65*t, .95, .06, WHITE, .08)
            w.box(0, z2+1.5, .34, .3, z3-z2-1.85, WHITE, .04, top=False)
    m.lathe(0, cy, [(2.5, z3), (2.36, z3+.55), (1.9, z3+1.15), (1.2, z3+1.6), (.78, z3+1.78)],
            COPPER, 16 if m.detail else 8)
    z4 = z3+1.75
    m.column(0, cy, z4, .85, .3, WHITE, 8)
    for x, y in circle(0, cy, .58, 8 if m.detail else 4, a):
        m.column(x, y, z4+.3, .1, 1.15, WHITE, 5, cap=False)
    m.column(0, cy, z4+1.45, .82, .2, WHITE, 8)
    m.lathe(0, cy, [(.72, z4+1.65), (.55, z4+2.05), (.16, z4+2.45)], COPPER, 8)
    tip = G+43.07
    gold = metal("c8a65d")
    m.column(0, cy, z4+2.4, .16, tip-z4-2.4, gold, 6, .035)
    m.ellipsoid(0, cy, z4+3.0, .27, .27, .27, gold, 7, 4)
    if m.detail:
        v = tip-.95
        m.box(0, cy, v, 1.7, .06, .09, gold, .4)
        m.box(.55, cy+.23, v-.12, .55, .06, .4, gold, .4)
    m.light(0, cy, z2+2.2, 8, "ffe0b0")


def build(m):
    ranges(m)
    roofs(m)
    rooftop(m)
    entrance(m)
    tower(m)
    for x, h in ((-6.9, 14), (7.1, 14.6)):
        m.tree(x, 20.6, G-.1, h, "spruce")
