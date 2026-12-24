"""PPG Paints Arena, Pittsburgh. A barrel roof on a brick drum with an undulating glass atrium.

Plan positions are site-pack metres (east, north of the pack origin). Heights
are survey elevations. X(), Z() move both onto the object's anchor. See
source.json for what is measured and what is estimated.
"""
from math import cos, sin, radians, hypot
from art import brick, curtain, edges, glass, metal, warm
from architecture import mechanical

PLACE = dict(
    name='PPG Paints Arena',
    at=[-79.98958931, 40.43960337],
    angle=0,
    group='stadium',
    order=20,
    detail=62,
    replace=[],
    view=[-16, -6, 14, 17.72, 58, 72],
    anchor=[0, 0, 44],
)
ORIGIN = (-50, 67)
GRADE = 245.34          # terrain elevation below the anchor

TAN = brick("d4b78f")
BAND = "ba9269"
STONE = "d9cfbd"
WHITE = metal("e3e7e8")
ROOF = "eceeed"
FASCIA = metal("c3cacf")
FRAME = metal("9fafb7")
DARK = metal("4b545b")
LOUVER = metal("6d767b")
PANE = glass("3f6478")
ATRIUM = curtain("34566a")

# Main brick drum, counterclockwise from the southwest tower.
DRUM = [(-120.3, 11.5), (-109, -6.4), (-102, -8), (-20, -12.2), (-19.4, -13.6),
        (-3.9, -13.6), (-3.9, -10.6), (.7, -10.4), (.7, -3), (4.6, -2.2), (9, 12),
        (13.3, 26), (17.6, 38), (19.9, 47), (21.1, 68), (22.4, 92), (23.3, 106),
        (24.8, 131), (-28, 148), (-79, 137), (-91.7, 98), (-105.1, 58)]
# A taller band wraps the southeast stair tower and the east side.
EAST = [(-20, -12.2), (-19.4, -13.6), (-3.9, -13.6), (-3.9, -10.6), (.7, -10.4),
        (.7, -3), (4.6, -2.2), (9, 12), (13.3, 26), (16.2, 36.5), (10.9, 38), (13.5, 46),
        (16, 54), (18.6, 62), (21.1, 68), (22.4, 92), (23.3, 106), (24.8, 131),
        (11.8, 135), (11, 131.5), (16.6, 129), (11.2, 103), (4, 80), (-6, 30), (-20, 6)]
# Edges of the three atrium roofs, north to south, then their hidden backs.
NORTH = [(-73.4, 138.8), (-77, 144.6), (-81, 145), (-84.3, 143.7), (-87, 141.3), (-89.5, 138),
         (-93.6, 130), (-97.6, 122), (-101.3, 111), (-104.6, 98), (-106.2, 90), (-107.8, 82),
         (-109.5, 74), (-111.6, 67.5)]
MIDDLE = [(-111.6, 67.5), (-113.8, 58), (-116.8, 50), (-121.3, 39)]
SOUTH = [(-121.3, 39), (-126.2, 30), (-129.2, 24.4), (-120.6, 11.6)]
# Outline and cross-section of the barrel vault, whose axis bears 18 degrees.
VAULT = [(-98.7, 29), (-18, 1.4), (-11.6, 6), (-5.2, 14), (-.4, 22), (2.3, 30), (7.4, 46),
         (13.1, 62), (17.1, 78), (17.5, 86), (15.6, 101), (-66, 127.2), (-71.3, 122),
         (-78.5, 114), (-82.7, 106), (-87, 94), (-92.2, 78), (-97.2, 62), (-100.7, 46), (-100.1, 38)]
ARCH = [(-112, 281.6), (-107.5, 282.53), (-102.5, 283.45), (-97.5, 284.28), (-92.5, 285.02),
        (-87.5, 285.66), (-82.5, 286.19), (-77.5, 286.61), (-72.5, 286.93), (-67.5, 287.14),
        (-62.5, 287.25), (-57.5, 287.26), (-52.5, 287.19), (-47.5, 287.0), (-42.5, 286.72),
        (-37.5, 286.32), (-32.5, 285.82), (-27.5, 285.23), (-22.5, 284.52), (-17.5, 283.71),
        (-12.5, 282.83), (-7.5, 281.99), (0, 280.7)]


def X(p): return p[0]-ORIGIN[0], p[1]-ORIGIN[1]
def Z(z): return z-GRADE
def site(points): return [X(p) for p in points]


def offset(line, d):
    """Move an open polyline to its left."""
    out = []
    for i, p in enumerate(line):
        a, b = line[max(0, i-1)], line[min(len(line)-1, i+1)]
        l = hypot(b[0]-a[0], b[1]-a[1])
        out.append((p[0]-(b[1]-a[1])/l*d, p[1]+(b[0]-a[0])/l*d))
    return out


def ribs(m, w, base, top, tint, step=4.35, depth=.07):
    """Courses of darker brick, at the same heights around the drum."""
    if not m.detail:
        return
    z = Z(239.6)
    while z < top-1.2:
        if z > base+.3:
            w.panel(w.length/2, z, w.length, .34, tint, depth)
        z += step


def atrium(m, edge, back, base, top, lowest):
    """One glazed bay of the west front under its own flat roof."""
    roof = site(edge)
    wall = offset(roof, .75)
    inner = site(back)
    m.prism(wall+inner, Z(base), Z(top)-1.05, ATRIUM, cap=False)
    m.prism(roof+inner, Z(top)-1.05, Z(top), FASCIA, ROOF, bottom=True)
    # Vertical mullions keep their 3.66 m rhythm across the small bends.
    s, target = 0, 0
    for a, b in zip(wall, wall[1:]):
        w = m.wall(a, b)
        while target <= s+w.length:
            m_width = .15 if m.detail else .2
            if m.detail or round(target/3.66) % 2 == 0:
                w.panel(min(max(target-s, .08), w.length-.08), Z(base), m_width,
                        Z(top)-1.05-Z(base), FRAME, .06)
            target += 3.66
        s += w.length
        z, i = Z(top)-1.05-1.22, 1
        while z > Z(lowest):
            if m.detail or i % 3 == 0:
                w.panel(w.length/2, z, w.length, .085 if m.detail else .13, FRAME, .05)
            z -= 1.22
            i += 1


def vault(m):
    a = radians(18)
    turn = lambda p: (p[0]*cos(a)-p[1]*sin(a), p[0]*sin(a)+p[1]*cos(a))
    back = lambda u, v: X((u*cos(a)+v*sin(a), -u*sin(a)+v*cos(a)))
    ring = [turn(p) for p in VAULT]

    def height(u):
        for (p, z), (q, t) in zip(ARCH, ARCH[1:]):
            if u <= q:
                return Z(z+(t-z)*(u-p)/(q-p))
        return Z(ARCH[-1][1])

    def span(u):
        hits = []
        for (p, q), (r, s) in zip(ring, ring[1:]+ring[:1]):
            if min(p, r) <= u <= max(p, r) and abs(r-p) > 1e-9:
                hits.append(q+(s-q)*(u-p)/(r-p))
        return min(hits), max(hits)

    lo, hi = min(p[0] for p in ring)+.02, max(p[0] for p in ring)-.02
    cuts = sorted([lo, lo+1.2, lo+3, hi-3, hi-1.2, hi]+[p for p, _ in ARCH if lo+3.5 < p < hi-3.5])
    rows = []
    for u in cuts:
        s, n = span(u)
        rows.append((back(u, s), back(u, n), height(u)))
    foot = Z(277.4)
    for (a0, b0, z0), (a1, b1, z1) in zip(rows, rows[1:]):
        m.quad((*a0, z0), (*a1, z1), (*b1, z1), (*b0, z0), ROOF)
        m.quad((*a0, foot), (*a1, foot), (*a1, z1), (*a0, z0), WHITE)
        m.quad((*b1, foot), (*b0, foot), (*b0, z0), (*b1, z1), WHITE)
        # A dark shadow line where the curved deck meets each gable.
        for p, q, d in ((a0, a1, 1), (b1, b0, 1)):
            zp, zq = (z0, z1) if p == a0 else (z1, z0)
            w = m.wall(p, q)
            m.quad(w.pt(0, zp-.95, .08), w.pt(w.length, zq-.95, .08),
                   w.pt(w.length, zq-.55, .08), w.pt(0, zp-.55, .08), LOUVER)
        if m.detail:
            m.wire((*a1, z1+.03), (*b1, z1+.03), .05, "cfd4d5")
    for (p, q, z), flip in ((rows[0], True), (rows[-1], False)):
        if flip:
            p, q = q, p
        m.quad((*p, foot), (*q, foot), (*q, z), (*p, z), WHITE)
        w = m.wall(p, q)
        w.panel(w.length/2, z-.95, w.length, .4, LOUVER, .08)


def louvers(m, w, s, z, width, h, count):
    w.panel(s, z, width, h, DARK, .12)
    if m.detail:
        for i in range(count):
            w.panel(s, z+h*(i+.35)/count, width, h/count*.38, "aab2b5", .2)
        w.panel(s, z, .22, h, FRAME, .26)


def doors(m, w, s, z, count, pitch, h=2.6):
    """Pairs of glazed doors. The lobby behind is lit."""
    for i in range(count):
        u = s+(i-(count-1)/2)*pitch
        w.panel(u, z, pitch*.76, h, warm("6d7a7c") if i % 3 != 1 else PANE, .12)
        if m.detail:
            for k in (-.38, 0, .38):
                w.panel(u+k*pitch, z, .13, h+.12, FRAME, .17)
            w.panel(u, z+h, pitch*.88, .16, FRAME, .17)


def drum(m):
    base, top = Z(234.5), Z(277.5)
    ring = site(DRUM)
    # The east band owns its own upper wall, so the drum stops below it there.
    for i, (a, b) in enumerate(edges(ring)):
        rim = top if 3 <= i <= 10 or 14 <= i <= 16 else top+.3
        m.quad((*a, base), (*b, base), (*b, rim), (*a, rim), TAN)
    m.cap(ring, top, ROOF)
    m.prism(site(EAST), top, Z(280.42), TAN, ROOF)
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        if i not in (2, 19, 20, 21):       # panel wall, then brick hidden by the atrium
            ribs(m, w, base, top+(3 if 3 <= i <= 8 or 14 <= i <= 16 else 0), BAND)
        if i in (19, 20, 21):
            w.panel(w.length/2, top-.75, w.length, .3, BAND, .06)
    # Pale copings read as a fine roof edge from above.
    for w in walls[17:]+walls[:3]:
        w.box(w.length/2, top+.3, w.length, .5, .14, STONE)
    for w in m.walls(site(EAST))[:18]:
        w.box(w.length/2, Z(280.42), w.length, .45, .42, STONE)

    # Southwest tower: a raised brick frame around stacked louvers.
    w = walls[0]
    s = w.length/2
    for side in (-1, 1):
        w.box(s+side*6.1, Z(247), 1.5, .7, Z(275)-Z(247), TAN, .3)
    w.box(s, Z(273.4), 13.7, .7, 1.6, TAN, .3)
    for z, h, n in ((251.3, 5.2, 8), (261.6, 4.7, 7)):
        louvers(m, w, s, Z(z), 9.2, h, n)
    w.panel(s, Z(249.7), 9.2, 1.6, WHITE, .14)
    w.panel(s, Z(246.6), 9.2, 3.1, PANE, .12)
    w.panel(s-2.3, Z(246.8), 4.2, 2.7, warm("61757f"), .16)
    w.box(s, Z(249.7), 9.8, 1.1, .16, FRAME, .5)
    if m.detail:
        for z in (266.9, 267.8, 268.7):
            w.panel(s, Z(z), 9.2, .17, FRAME, .16)
        for u in (-2.3, 0, 2.3):
            w.panel(s+u, Z(246.6), .13, 3.1, FRAME, .2)
    # Ticket windows below a thin metal canopy.
    w.box(s+.6, Z(235), 13.2, .3, 6.5, WHITE, .1)
    w.box(s+.6, Z(240), 14, 2, .38, FASCIA, 1)
    for i in range(5):
        w.panel(s-3.9+i*1.75, Z(237.7), .85, 1.75, warm("6b8490") if i != 2 else PANE, .3)
    w.panel(s+5.4, Z(237), 1.9, 2.5, PANE, .3)
    m.light(*w.xy(s, 3), Z(239.5), 9, "ffe0b0")

    # Fifth Avenue: pale metal cladding with one long, offset window.
    w = walls[2]
    a, b = 6, w.length-1.4
    if m.detail:
        for k in range(9):
            w.panel(a/2, Z(239.6)+k*4.35, a, .34, BAND, .07)
    w.panel((a+b)/2, Z(254), b-a, top-.2-Z(254), WHITE, .1)
    w.panel(48, Z(268.6), 42, 2.05, PANE, .16)
    for i in (1, 4, 5, 8, 11):
        w.panel(28.8+i*3.5, Z(268.75), 3.1, 1.75, warm("5f7887"), .2)
    for u, z in ((11, 269), (11, 262.5), (20, 262.5), (72, 262.5), (76, 269)):
        w.panel(u, Z(z), 2.6, 1.3, DARK, .16)
    if m.detail:
        for i in range(13):
            w.panel(27+i*3.5, Z(268.6), .16, 2.05, FRAME, .24)
        for i in range(1, 10):
            w.panel((a+b)/2, Z(254)+i*2.33, b-a, .07, "c0c8ca", .13)
    # The corner tower is folded into narrow brick piers.
    w = walls[4]
    for u in (2.1, w.length-2.1):
        w.box(u, Z(255.5), 1.7, .5, Z(279.3)-Z(255.5), TAN, .2)

    # Centre Avenue and the east flank. Openings here are interpreted.
    for i, count, z in ((17, 5, 262), (18, 5, 263)):
        w = walls[i]
        for k in range(count):
            u = w.length*(k+.5)/count
            w.box(u-w.length/count/2+.8, Z(248), 1.1, .5, Z(276.4)-Z(248), TAN, .2)
            if i == 18 or k < 2:
                louvers(m, w, u+.5, Z(z), 5, 3.4, 5)
            if i == 18:
                w.panel(u+.5, Z(257.4), 5, 2.4, warm("687a83") if k in (1, 4) else PANE, .12)
    for i in (13, 14, 15, 16):
        w = walls[i]
        n = max(1, round(w.length/11))
        for k in range(n):
            u = w.length*(k+.5)/n
            w.box(u-w.length/n/2+.6, Z(243), 1.1, .5, Z(277.2 if i == 13 else 279)-Z(243), TAN, .2)
            w.panel(u+.4, Z(268), 5.2, 2.2, warm("687a83") if (i+k) % 3 == 0 else PANE, .12)


def retail(m):
    """The three-storey frontage held low against Fifth Avenue."""
    ring = site([(-89.5, -7.2), (-89.5, -12.6), (-18.5, -16.6), (-18.5, -11)])
    m.prism(ring, Z(234.5), Z(256.1), TAN, cap=False)
    m.cap(ring, Z(255.53), "dfe1de")
    w = m.wall(ring[1], ring[2])
    n = 10
    pitch = w.length/n
    for i in range(n):
        u = pitch*(i+.5)
        grade = Z(237.6+1.9*i/n)
        width = pitch-1.65
        louvers(m, w, u, Z(251.1), width, 3.1, 5)
        w.panel(u, Z(249.7), width, 1.4, WHITE, .12)
        w.panel(u, Z(246), width, 3.2, PANE, .12)
        if i in (1, 2, 5, 8):
            w.panel(u-width*.24, Z(246.2), width*.44, 2.8, warm("647a84"), .16)
        w.box(u, Z(249.3), width+.2, 1, .14, FRAME, .5)
        w.panel(u, grade+.3, width, 4.3, PANE, .12)
        if i in (0, 3, 4, 7, 9):
            w.panel(u, grade+.5, width*.9, 2.9, warm("7c7f79"), .16)
        if m.detail:
            for z, h in ((Z(246), 3.2), (grade+.3, 4.3)):
                for k in (-.5, -.17, .17, .5):
                    w.panel(u+k*(width-.12), z, .12, h, FRAME, .21)
            w.panel(u, grade+3.5, width, .13, FRAME, .22)
            w.panel(pitch*i, Z(234.5), .5, Z(256)-Z(234.5), BAND, .07)
    w.panel(w.length/2, Z(244.7), w.length, .4, BAND, .06)
    w.box(w.length/2, Z(256.1), w.length, .5, .15, STONE)
    for i in (1, 4, 7):
        m.light(*w.xy(pitch*(i+.5), 2), Z(241.5), 8, "ffd9a0")


def gates(m):
    # Plaza gate: a brick portal standing in front of the tall glass.
    ring = site([(-93.3, 136.2), (-103.4, 113), (-98, 110.8), (-88, 134)])
    m.prism(ring, Z(247), Z(256.65), TAN, "d6d3ca")
    w = m.wall(ring[0], ring[1])
    s, sill = w.length/2, Z(251)
    # A level landing keeps the doors usable where the plaza falls away.
    w.box(s, Z(246.5), 24.4, 6.4, sill-Z(246.5), TAN, 3.2, top="d6d2c6")
    w.panel(s, sill, 20.6, 4.5, DARK, .06)
    doors(m, w, s, sill, 8, 2.42)
    for i in range(7):
        w.panel(s+(i-3)*2.9, sill+3.35, 2.7, .95, PANE, .13)
    w.box(s, sill+2.85, 22.6, 2.3, .5, FASCIA, 1.1)
    w.panel(s, Z(256.05), w.length, .5, BAND, .07)
    for u in (-7, 0, 7):
        m.light(*w.xy(s+u, 6.6), sill+1.5, 8.5, "ffdca6")

    # Washington Place gate: silver blade and a glazed return.
    ring = site([SOUTH[2], SOUTH[3]])
    w = m.wall(*ring)
    w.box(1.1, Z(234.5), 1.9, 1.9, Z(265.5)-Z(234.5), WHITE, -.7)
    if m.detail:
        for i in range(10):
            w.panel(1.1, Z(238)+i*2.7, 1.92, .07, "a8b0b4", .28)
    doors(m, w, w.length/2+.9, Z(237.75), 4, 2.5)
    w.box(w.length/2+.9, Z(240.75), w.length-2.4, 1.9, .24, FASCIA, .75)
    m.light(*w.xy(w.length/2, 3), Z(240), 9, "ffdca6")

    # Upper gate at Centre Avenue, the lower triangular roof at the northeast.
    ring = site([(.8, 137.5), (.8, 148.2), (-28, 148.4)])
    m.prism(ring, Z(248), Z(269.6), TAN, cap=False)
    m.prism(ring, Z(269.6), Z(270.45), FASCIA, ROOF)
    w = m.wall(ring[1], ring[2])
    w.panel(11.5, Z(256.5), 18, 12.2, ATRIUM, .1)
    if m.detail:
        for i in range(6):
            w.panel(2.6+i*3.56, Z(256.5), .14, 12.2, FRAME, .17)
        for i in range(1, 10):
            w.panel(11.5, Z(256.5)+i*1.22, 18, .085, FRAME, .16)
    doors(m, w, 11.5, Z(256.6), 6, 2.6)
    w.box(11.5, Z(260), 18.6, 1.9, .3, FASCIA, .95)
    m.light(*w.xy(11.5, 3), Z(259.8), 9, "ffdca6")


def rooftop(m):
    for x0, x1, y0, y1, z, top in (
            (-89, -86, -6, 6, 277.5, 280.0), (-102, -99, -5, 3, 277.5, 279.5),
            (5, 9, 122, 133, 277.5, 280.1), (-52, -47, 130, 142, 277.5, 280.1),
            (-16, -4, -7.6, -2, 280.4, 282.45), (17.8, 21.2, 120, 128, 280.4, 282.45),
            (11.4, 15.6, 100.6, 104.8, 280.4, 282.7)):
        x, y = X(((x0+x1)/2, (y0+y1)/2))
        mechanical(m, x, y, Z(z), x1-x0, y1-y0, top-z, "b9bfc1", "d7dbdb",
                   vents=2 if x1-x0 > 9 else 1)


def build(m):
    drum(m)
    vault(m)
    atrium(m, NORTH, [(-100, 64), (-88, 98), (-76, 135)], 236, 275.35, 249)
    atrium(m, MIDDLE, [(-111, 34), (-100, 64)], 235, 270.45, 239)
    atrium(m, SOUTH, [(-117, 13), (-111, 34)], 234.5, 265.55, 237)
    retail(m)
    # Southeast service terrace, in two measured levels.
    for ring, top in (([(-.5, -11.2), (16.8, -11.2), (17.2, -3), (-.5, -3)], 257.55),
                      ([(2, -3), (17.2, -3), (18.4, 20), (19.4, 38), (15, 38)], 259.7)):
        ring = site(ring)
        m.prism(ring, Z(234.5), Z(top)+.3, TAN, cap=False)
        m.cap(ring, Z(top), "d8dad7")
        for w in m.walls(ring)[:3]:
            ribs(m, w, Z(236), Z(top), BAND)
    w = m.wall(*site([(-.5, -11.2), (16.8, -11.2)]))
    louvers(m, w, w.length/2+.4, Z(251), 12.5, 3.2, 5)
    for u in (4.6, 12.8):
        w.panel(u, Z(240.7), 6, 4.1, LOUVER, .12)
    gates(m)
    rooftop(m)
    # Four plain flags beside the plaza. Their tops reach 262.7 m.
    for i, tint in enumerate(("31456f", "2f3338", "d3a63c", "8f3e42")):
        x, y = X((-97.4+i*2.9, 145.2+i*1.1))
        top = Z(262.7-.35*i)
        m.column(x, y, Z(248.5), .11, top-Z(248.5), WHITE, 6 if m.detail else 4)
        m.quad((x, y, top-1.75), (x-2.4, y-.7, top-1.95), (x-2.4, y-.7, top-.4), (x, y, top-.2), tint)
        m.quad((x, y, top-.2), (x-2.4, y-.7, top-.4), (x-2.4, y-.7, top-1.95), (x, y, top-1.75), tint)
