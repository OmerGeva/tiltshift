"""156 Franklin Street: an 1874 iron storefront under an 1898 arched loft front."""
from math import cos, pi, sin, sqrt
from art import (ashlar, brick, glass, metal,
                 warm, window)

PLACE = dict(name="156 Franklin Street", at=[-74.0080137, 40.7194435], angle=-7.35,
             group="building", view=[0, -10, 15, 20.0, 47, 10],
             anchor=[0, -6, 29], detail=54,
             replace=[[0, 0, 6.6, 23.6]])

W, E, S, N = -3.86, 3.88, -12.42, 12.44      # surveyed plan, local axes
ROOF = 25.4
BUFF = brick("dcc09d")
SIDE = brick("ad8066")
STONE = ashlar("e2d3b6")
IRON = "7c8d7f"
DARK = "536158"
STEEL = metal("44474a")
COPING = "b9ad99"
PANES = ("5a6b72", "66787d", "50616a")

L = E - W
PIER = 1.24                                  # brick pier width
MID = L / 2
OPEN = L - 2*PIER
BACK = .42                                   # depth of the arched recess
SPRING, CROWN = 18.0, 19.25                  # segmental arch
RISE = CROWN - SPRING
RADIUS = ((OPEN/2)**2 + RISE**2) / (2*RISE)

# Occupied rooms, by (storey, bay). Same rooms in both levels of detail.
ROOMS = {(2, 2): warm("d9b27c"), (3, 0): window("b99f78"), (5, 1): warm("cfa873"),
         (6, 2): window("c0a47c"), (7, 0): warm("d3ac78")}


def pane(floor, bay, k=0):
    return ROOMS.get((floor, bay)) or glass(PANES[(floor*5 + bay*3 + k) % 3])


def arch_z(s):
    return CROWN - RADIUS + sqrt(RADIUS**2 - (s-MID)**2)


def sash(m, wall, s, z, w, h, tint, out):
    wall.panel(s, z, w, h, tint, out)
    if m.detail:
        wall.panel(s, z + h*.5 - .035, w, .07, DARK, out + .025)


def storefront(m, wall):
    """Two show windows and an eastern entrance between iron columns."""
    wall.panel(MID, 0, L, 5.0, IRON, -.28)
    for s in (.36, L - .36):
        wall.box(s, 0, .72, .62, 4.62, IRON, -.05)
        if m.detail:
            wall.box(s, 0, .8, .72, .28, IRON, -.03)
            wall.box(s, 1.62, .77, .7, .1, IRON, -.03)
            wall.box(s, 4.42, .82, .74, .2, DARK, -.03)
            for i in range(6):
                wall.box(s - .27 + i*.108, .34, .045, .05, 1.2, DARK, .28)
    cols = (2.72, 5.02)
    for s in cols:
        x, y = wall.xy(s, .02)
        m.column(x, y, .72, .2, 3.7, IRON, 12 if m.detail else 6, upper=.17, cap=False)
        wall.box(s, 0, .5, .5, .72, IRON, .02)
        if m.detail:
            wall.box(s, 4.4, .5, .5, .2, DARK, .02)
            m.column(x, y, 1.6, .225, .09, IRON, 12)
            m.column(x, y, 4.2, .21, .06, IRON, 12)
    for i, (a, b) in enumerate(((.72, 2.5), (2.94, 4.8))):
        s, w = (a+b)/2, b-a-.24
        wall.panel(s, 1.42, w, 1.75, warm("bd8d58") if i else glass("5b4b3b"), -.19)
        wall.panel(s, 3.46, w, .8, glass(PANES[i]), -.19)
        if m.detail:
            wall.box(s, 3.2, w+.2, .2, .16, IRON, -.18)
            wall.box(s, 1.24, w+.2, .24, .13, IRON, -.18)
            wall.panel(s, .66, w-.1, .42, DARK, -.2)
            for j in range(7):
                wall.panel(s, .7+j*.055, w-.18, .02, IRON, -.18)
    # Entry: a glazed leaf beside the darker open vestibule, under a transom.
    wall.panel(5.72, .72, .78, 2.45, metal("87968a"), -.19)
    wall.panel(5.72, 1.75, .42, 1.15, glass("33434a"), -.165)
    wall.panel(6.54, .72, .78, 2.45, glass("27333a"), -.19)
    wall.panel(6.13, 3.46, 1.6, .8, warm("e2b06e"), -.19)
    if m.detail:
        wall.box(6.13, 3.2, 1.75, .2, .16, IRON, -.18)
        wall.panel(6.13, .72, .07, 2.45, DARK, -.16)
    # Granite and plate platform with the entrance steps.
    wall.box(3.05, 0, 4.2, .42, .34, "8c8b85", .33)
    for j in range(4 if m.detail else 2):
        k = j if m.detail else j*2
        depth = 1.3 - k*.31
        wall.box(6.1, 0, 1.8, depth, .18*(k+1), "a09b91", .02 + depth/2)
    if m.detail:
        for s in (5.2, 7.0):
            m.rail([wall.pt(s, z, o) for z, o in ((.18, 1.2), (1.1, 1.2), (1.63, .2))],
                   .025, IRON, 4)
        wall.box(5.4, 3.9, .16, .22, .26, metal("7d827e"), .02)
        m.light(*wall.pt(6.1, 3.7, .5), 3.2, "ffbf84", True)
    # Frieze, dentils and crowning sheet-metal cornice.
    wall.box(MID, 4.6, L, .56, .48, IRON, 0)
    wall.box(MID, 5.08, L, .92, .12, IRON, .14)
    wall.box(MID, 5.2, L, 1.14, .12, DARK, .2)
    if m.detail:
        for i in range(27):
            wall.box(.2 + i*(L-.4)/26, 4.94, .13, .17, .13, IRON, .35)


def bay_window(m, wall):
    """The shallow three-sided show bay on the second storey."""
    pts = [(PIER+.05, -.3), (PIER+.05, -.08), (2.66, .3), (L-2.66, .3),
           (L-PIER-.05, -.08), (L-PIER-.05, -.3)]
    ring = [wall.xy(*p) for p in pts]
    m.prism(ring, 5.32, 8.72, IRON, DARK)
    if m.detail:
        for z, h, grow in ((5.32, .22, .05), (8.36, .13, .05), (8.62, .16, .1)):
            m.prism([wall.xy(s, o+grow) for s, o in pts], z, z+h, IRON, bottom=True)
    for j in range(3):
        face = m.wall(ring[j+1], ring[j+2])
        n = 2 if j == 1 else 1
        for k in range(n):
            w = face.length/n - .28
            s = face.length*(k+.5)/n
            sash(m, face, s, 5.82, w, 2.36, pane(2, j, k), .025)
    if m.detail:
        for s in (2.66, L-2.66):
            wall.box(s, 5.55, .15, .12, 2.75, IRON, .34)
            wall.box(s, 8.1, .28, .28, .34, IRON, .36)
            for i in range(9):
                wall.box(s, 5.72+i*.25, .09, .06, .13, DARK, .42)
    # Iron fascia between the bay and the third storey.
    wall.panel(MID, 8.7, OPEN, 1.02, IRON, -BACK+.06)
    wall.box(MID, 9.44, OPEN, .5, .16, DARK, -.22)


def iron_front(m, wall):
    """Storeys three to five in the recess: three bays of paired sash."""
    inner = -BACK + .04
    bays = [PIER + OPEN*(j+.5)/3 for j in range(3)]
    span = OPEN/3
    for floor, z, h in ((3, 9.68, 2.62), (4, 13.12, 2.6), (5, 16.72, 2.5)):
        wall.panel(MID, z, OPEN, h, IRON if m.detail else glass(PANES[floor % 3]), inner)
        for j, s in enumerate(bays):
            if not m.detail:
                if (floor, j) in ROOMS:
                    wall.panel(s, z+.1, span-.3, min(h-.2, 1.7 if floor == 5 else 9),
                               ROOMS[floor, j], inner+.03)
                continue
            for k in (-1, 1):
                sash(m, wall, s + k*span*.225, z+.08, span*.45-.13,
                     h-.12, pane(floor, j, k), inner+.03)
        for j in (1, 2):
            s = PIER + span*j
            wall.box(s, z, .2, .2, h, IRON, inner+.1)
            if m.detail and floor < 5:
                wall.box(s, z+h-.52, .23, .34, .5, IRON, inner+.17)
                wall.box(s, z+h-.66, .14, .2, .16, DARK, inner+.14)
    for z, h in ((12.3, .82), (15.72, 1.0)):
        wall.box(MID, z, OPEN, .3, h, IRON, -BACK+.12)
        wall.box(MID, z+h-.1, OPEN, .44, .12, DARK, -BACK+.18)
        if not m.detail:
            continue
        wall.box(MID, z, OPEN, .4, .09, DARK, -BACK+.17)
        for j, s in enumerate(bays):
            wall.box(s, z+.25, span-.5, .06, h-.5, "8b9b8c", -BACK+.29)
            if z < 13:
                x, y = wall.xy(s, -BACK+.33)
                m.ellipsoid(x, y, z+.41, .2, .07, .15, IRON, 8, 4, wall.angle)
        for s in (PIER+.12, L-PIER-.12):
            wall.box(s, z+.12, .22, .2, h-.2, IRON, -BACK+.34)
    if m.detail:                               # through-window air conditioners
        for s, z in ((3.05, 9.72), (6.05, 13.16), (5.45, 18.0)):
            wall.box(s, z, .62, .5, .4, metal("c1c3bd"), -.12)


def masonry_front(m, wall):
    """Brick piers, stone blocks, segmental arch and two attic storeys."""
    mid = -BACK/2
    for s in (PIER/2, L-PIER/2):
        wall.box(s, 5.32, PIER, BACK, SPRING-5.32, BUFF, mid, top=False)
        for z, h in ((5.32, .62), (9.35, .8), (13.05, .75), (16.3, 1.0)):
            wall.box(s, z, PIER, .05, h, STONE, .018)
        wall.box(s, 17.3, PIER+.1, .2, .2, STONE, .07)
        if m.detail:                           # simplified carved capital
            x, y = wall.xy(s, .12)
            m.ellipsoid(x, y, 17.04, .2, .17, .25, STONE, 8, 5, wall.angle)
            for k in range(5):
                a = pi*(k+.5)/5
                x, y = wall.xy(s + .36*cos(a), .1)
                m.ellipsoid(x, y, 16.78-.27*sin(a), .15, .12, .14, "cfbe9e", 6, 4, wall.angle)
    # The wall above the opening follows the arch and has a real soffit.
    top = 19.95
    n = 16 if m.detail else 8
    ss = [PIER + OPEN*i/n for i in range(n+1)]
    for s in (PIER/2, L-PIER/2):
        wall.panel(s, SPRING, PIER, top-SPRING, BUFF, 0)
    for a, b in zip(ss, ss[1:]):
        za, zb = arch_z(a), arch_z(b)
        m.quad(wall.pt(a, za), wall.pt(b, zb), wall.pt(b, top), wall.pt(a, top), BUFF)
        m.quad(wall.pt(a, za, -BACK), wall.pt(b, zb, -BACK), wall.pt(b, zb), wall.pt(a, za), SIDE)
        m.quad(wall.pt(a, za, .035), wall.pt(b, zb, .035),
               wall.pt(b, zb+.34, .035), wall.pt(a, za+.34, .035), STONE)
        if m.detail:
            m.beam(wall.pt(a, za+.38, .05), wall.pt(b, zb+.38, .05), .06, STONE, 4)
    if m.detail:
        x, y = wall.xy(MID, .1)                # blank cartouche and scrolls
        m.ellipsoid(x, y, 19.48, .4, .17, .33, STONE, 12, 6, wall.angle)
        for k in (-1, 1):
            path = [wall.pt(MID+k*(.35+.62*t), 19.55+.25*sin(t*pi*1.4), .13)
                    for t in (0, .2, .4, .6, .8, 1)]
            m.rail(path, .07, "cfbe9e", 5)
            path = [wall.pt(MID+k*(L/2-.34+.26*cos(t)), 19.55+.24*sin(t), .1)
                    for t in (i*pi/4 for i in range(-3, 4))]
            m.rail(path, .06, "cfbe9e", 5)
    # Sixth and seventh storeys, each with three openings.
    wall.box(MID, top, L, .74, .14, STONE, .05)
    wall.box(MID, top+.14, L, .9, .12, STONE, .1)
    wall.box(MID, 20.2, L, BACK, ROOF-20.2, BUFF, mid, top=False)
    if m.detail:
        for i in range(30):
            wall.box(.18+i*(L-.36)/29, top-.1, .1, .12, .1, STONE, .08)
    for floor, z, h in ((6, 20.42, 1.62), (7, 23.72, 1.0)):
        for j in range(3):
            s = L*(.215+.285*j)
            wall.panel(s, z-.04, 1.3, h+.08, DARK, .02)
            if m.detail:
                for k in (-1, 1):
                    sash(m, wall, s+k*.3, z+.03, .54, h-.06, pane(floor, j, k), .045)
                wall.box(s, z-.14, 1.44, .2, .1, STONE, .06)
                wall.box(s, z+h+.04, 1.44, .12, .2, STONE, .03)
            else:
                wall.panel(s, z+.03, 1.14, h-.06, pane(floor, j), .045)
    if m.detail:
        for s in (.38, L*.357, L*.643, L-.38):
            wall.box(s, 20.3, .5, .12, 1.72, BUFF, .05)
            wall.box(s, 22.02, .6, .2, .16, STONE, .08)
    # The bracketed cornice breaks where the fire escape climbs through.
    for a, b in ((0, 2.45), (4.55, L)):
        s, w = (a+b)/2, b-a
        wall.box(s, 22.3, w, .16, .82, IRON, .08)
        wall.box(s, 23.06, w, .74, .13, IRON, .3)
        wall.box(s, 23.19, w, .92, .14, DARK, .36)
        if m.detail:
            for i in range(4):
                q = a+.3+i*(w-.6)/3
                wall.box(q, 22.72, .17, .5, .34, IRON, .3)
                wall.box(q, 22.42, .14, .26, .32, DARK, .2)
    # Stone band and coping, stepped at both ends.
    wall.box(MID, 25.0, L, .12, .3, STONE, .03)
    wall.box(MID, ROOF, L, .36, .34, BUFF, -.18, top=False)
    wall.box(MID, ROOF+.34, L, .5, .12, COPING, -.17)


def fire_escape(m, wall):
    """Switchback stair on the street front, reaching the roof."""
    left, right = (.12, 1.45), (4.45, 5.5)
    levels = [(5.62, left), (9.3, right), (12.95, left), (16.6, right),
              (20.12, left), (23.45, right)]
    d0, d1 = .5, 1.3
    for i, (z, (a, b)) in enumerate(levels):
        s, w = (a+b)/2, b-a
        if m.detail:
            for k in range(6):
                o = d0 + (d1-d0)*k/5
                m.beam(wall.pt(a, z, o), wall.pt(b, z, o), .025, STEEL, 4)
            for q in (a, s, b):
                m.beam(wall.pt(q, z-.03, 0), wall.pt(q, z-.03, d1), .032, STEEL, 4)
                m.beam(wall.pt(q, z-.65, .02), wall.pt(q, z-.05, d1-.1), .025, STEEL, 4)
            for h in (.5, 1.0):
                m.rail([wall.pt(q, z+h, o) for q, o in ((a, .05), (a, d1), (b, d1), (b, .05))],
                       .02, STEEL, 4)
            for k in range(int(w/.16)+1):
                q = a + k*w/int(w/.16)
                m.wire(wall.pt(q, z, d1), wall.pt(q, z+1, d1), .011, "44474a")
        else:
            wall.box(s, z-.04, w, d1-d0, .07, STEEL, (d0+d1)/2)
        # One flight to the next landing. The last one is the roof gooseneck.
        if i+1 < len(levels):
            z2, (c, d) = levels[i+1]
        else:
            z2, (c, d) = ROOF+.75, (1.5, 2.4)
        p, q = (b, c) if c > a else (a, d)
        lane = .72 if i % 2 else 1.08
        for o in ((lane-.2, lane+.2) if m.detail else (lane,)):
            m.beam(wall.pt(p, z, o), wall.pt(q, z2, o), .045 if m.detail else .1, STEEL, 4)
        if m.detail:
            n = 14
            for k in range(1, n):
                t = k/n
                wall.box(p+(q-p)*t, z+(z2-z)*t, .2, .4, .025, STEEL, lane)
                if k % 2:
                    e = wall.pt(p+(q-p)*t, z+(z2-z)*t, lane+.2)
                    m.wire(e, (e[0], e[1], e[2]+.85), .011, "44474a")
            m.beam(wall.pt(p, z+.85, lane+.2), wall.pt(q, z2+.85, lane+.2), .02, STEEL, 4)
    if m.detail:                               # raised drop ladder at the west pier
        for s in (.2, .55):
            m.beam(wall.pt(s, 4.3, 1.2), wall.pt(s, 8.8, 1.2), .022, STEEL, 4)
        for k in range(15):
            m.beam(wall.pt(.2, 4.45+k*.3, 1.2), wall.pt(.55, 4.45+k*.3, 1.2), .014, STEEL, 3)


def roof(m):
    """Paved deck, party parapets and the two surveyed bulkheads."""
    m.cap([(W, S+.36), (E, S+.36), (E, N), (W, N)], ROOF, "a5a39c")
    for x in (W+.13, E-.13):
        m.box(x, (S+N)/2+.18, ROOF, .26, N-S-.36, .3, SIDE, top=COPING, bottom=False)
    m.box(0, N-.13, ROOF, L-.52, .26, .3, SIDE, top=COPING, bottom=False)

    def shed(x0, x1, y0, y1, h0, h1, tint, cover):
        a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
        lo, hi = ROOF+h0, ROOF+h1
        m.quad((*a, ROOF), (*b, ROOF), (*b, lo), (*a, lo), tint)
        m.quad((*b, ROOF), (*c, ROOF), (*c, hi), (*b, lo), tint)
        m.quad((*c, ROOF), (*d, ROOF), (*d, hi), (*c, hi), tint)
        m.quad((*d, ROOF), (*a, ROOF), (*a, lo), (*d, hi), tint)
        m.quad((*a, lo), (*b, lo), (*c, hi), (*d, hi), cover)
    shed(-3.58, -1.95, -2.3, 1.5, 2.6, .75, metal("858985"), metal("5f6567"))
    shed(2.15, 3.6, 1.6, 5.5, 1.5, 2.6, "9b9389", metal("777b7b"))
    if m.detail:
        m.box(-2.76, -2.33, ROOF, .85, .05, 2.05, DARK)
        m.box(2.12, 4.7, ROOF, .05, .85, 2.0, DARK)
        for i in range(3):
            x = 1.25 + i*.85
            m.box(x, .35, ROOF+.12, .62, .55, .62, metal("c9cbc7"))
            m.column(x, .35, ROOF+.74, .2, .03, DARK, 10)
        m.column(-3.2, -6.2, ROOF, .07, 1.0, metal("8e9290"), 8)
        m.column(3.2, 8.3, ROOF, .09, .8, metal("8e9290"), 8)


def rear(m):
    wall = m.wall((E, N), (W, N))
    for floor in range(2, 8):
        z = 5.75 + (floor-2)*3.35
        for j in range(3):
            s = L*(.2+.3*j)
            light = floor*7+j*5
            tint = warm("cda671") if light in (26, 45) else glass(PANES[light % 3])
            sash(m, wall, s, z, 1.25, 1.95, tint, .04)
            if m.detail:
                wall.box(s, z-.13, 1.45, .16, .13, STONE, .06)
                wall.box(s, z+1.95, 1.45, .1, .2, STONE, .03)


def build(m):
    core = S + BACK
    m.prism([(W, core), (E, core), (E, N), (W, N)], 0, ROOF, SIDE, cap=False)
    front = m.wall((W, S), (E, S))
    storefront(m, front)
    masonry_front(m, front)
    iron_front(m, front)
    bay_window(m, front)
    fire_escape(m, front)
    roof(m)
    rear(m)
