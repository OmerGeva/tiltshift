"""Downtown Los Angeles arena: a tilted drum in a teardrop podium.

Coordinates are metres in the pack's own east/north frame, so the USGS lidar
bounds can be compared directly. Heights are above the 73.1 m plaza grade.
"""
from math import cos, hypot, pi, radians, sin, tau
from art import edges, floodlit, glass, glow, metal, warm

PLACE = dict(
    name="Crypto.com Arena",
    group="stadium",
    at=[-118.267, 34.043],
    angle=0,
    order=1,
    detail=110,
    replace=[],
    view=[16, 0, 16, 17.75, 57, -42],
)

CX, CY, R = -11.95, 6.49, 71.0          # least-squares fit to the roof rim
AXIS = radians(30.5)                    # long axis of the blue sail
DECK, PARAPET, TERRACE = 22.5, 24.2, 15.6
UPPER, LOWER, CROWN = 24.0, 19.9, 24.2  # the office prow and its louvred tip

WHITE = "e9e9e4"
PANEL = "d9dbd9"
SEAM = "bcc1c2"
STONE = "bdb7a9"
DECKING = "b9b7ae"
ROOF = "f1f2ef"
SILVER = metal("b9bec4")
STEEL = metal("8d969d")
DARK = "27313a"
LOUVRE = "59636a"
SAIL = "2f7497"
SAIL_SIDE = "24617f"
SOLAR = metal("35465a")
GREEN = glass("6f9c98")
LOBBY = glass("5e8a93")
FLOOD = floodlit("3447b2")
BAND = glow("2c479f")

# Outlines read from the 0.4 m lidar raster, counterclockwise.
NORTHWEST = [(48, 70.6), (36.8, 76.1), (22.7, 81), (12, 83.6), (-2, 86.2),
             (-17, 87), (-25.9, 86.4), (-33.2, 85.7), (-40.3, 84.5),
             (-47.2, 82.2), (-53.7, 78.8), (-59.6, 74.5), (-65.6, 70),
             (-70.6, 64.8), (-75.2, 58.9), (-79, 53), (-82.2, 46.7),
             (-85.1, 40.3), (-87.5, 33.5), (-89.5, 26), (-90.8, 18),
             (-91.6, 10), (-91.8, 2), (-91, -6), (-87.8, -19.4)]
SOUTH = [(-67, -53), (-55.5, -61.5), (-44, -69), (-33.9, -75.6),
         (-27, -78.9), (-19.6, -81), (-12, -81.9), (-4.2, -82), (3.4, -81),
         (10.8, -78.8), (17.8, -75.3), (24.2, -71), (29.6, -66),
         (34.5, -60.7), (43.5, -50.2), (52.4, -38.3), (62, -22.8), (67, -15.5)]
NW_GLASS, S_GLASS = range(6, 11), range(4, 12)      # glazed segments

# Sail: distance along the axis, right edge, left edge, top elevation.
BLADE = [(-66, -7, 1.3, 42.9), (-50, -8.9, 4.6, 42.6), (-35, -10, 7, 41.9),
         (-20, -10.4, 8.7, 41), (0, -10.2, 10.2, 39.5), (20, -8.9, 10.6, 37.7),
         (35, -7.1, 10.3, 36), (50, -5, 9.4, 34.1), (65, -2.2, 7.8, 31.9),
         (72, -.8, 7, 30.9), (80, 1.1, 6, 29.6), (91.5, 4, 4.2, 28)]


def roof(x, y):
    """Quadratic fit to the drum roof. It falls 11.8 m from southwest to northeast."""
    x, y = x-CX, y-CY
    u, v = x*cos(AXIS)+y*sin(AXIS), y*cos(AXIS)-x*sin(AXIS)
    return 34.61-.08307*u-.00421*v-1.223e-4*u*u+2.77e-5*v*v+2.46e-5*u*v


def polar(r, a):
    return CX+r*cos(a), CY+r*sin(a)


def sail_at(u, v):
    return CX+u*cos(AXIS)-v*sin(AXIS), CY+u*sin(AXIS)+v*cos(AXIS)


def arc(start, stop, r=68.6, n=14):
    return [polar(r, radians(start+(stop-start)*i/n)) for i in range(n+1)]



def drum(m):
    n = 72
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        mid = (i+.5)*360/n
        c, d = polar(R, a), polar(R, b)
        zc, zd = roof(*c)+.18, roof(*d)+.18

        def skin(t, z, top):             # one batter for the whole wall
            f = (z-15.3)/(top-16.3)
            return (*polar(69.1+(R-69.1)*f, t), z)
        lo = 21 if 192 < mid < 234 else TERRACE-.3 if 330 < mid or mid < 54 else DECK-.3
        p, q = skin(a, lo, zc), skin(b, lo, zd)
        if lo == 21:                     # the drum reaches the service yard
            u, v = p[:2], q[:2]
            m.quad((*u, -1.8), (*v, -1.8), (*v, 5), (*u, 5), STONE)
            m.quad((*u, 5), (*v, 5), (*v, 21), (*u, 21), GREEN)
            if m.detail:
                w = m.wall(u, v)
                for z in (9, 13, 17):
                    w.panel(w.length/2, z, w.length, .7, SILVER, .08)
        m.quad(p, q, (*d, zd-1), (*c, zc-1), FLOOD)
        m.quad((*c, zc-1), (*d, zd-1), (*d, zd), (*c, zc), SILVER)
        if m.detail:                     # shadow joints in the metal cladding
            for t in (.5,):
                m.wire(skin(a, 22+(zc-23)*t, zc), skin(b, 22+(zd-23)*t, zd), .05, "8f9ac0")
        # Rim, recessed gutter and the shallow white roof.
        e, f = polar(69.9, a), polar(69.9, b)
        g, h = polar(66, a), polar(66, b)
        m.quad((*c, zc), (*d, zd), (*f, zd), (*e, zc), SILVER)
        ge, gf = roof(*e)-.55, roof(*f)-.55
        zg, zh = roof(*g), roof(*h)
        if m.detail:
            m.quad((*e, zc), (*f, zd), (*f, gf), (*e, ge), SEAM)
        else:
            ge, gf = zc, zd
        m.quad((*e, ge), (*f, gf), (*h, zh), (*g, zg), SEAM if m.detail else ROOF)
        if i % 2 == 0:
            h = polar(66, tau*(i+2)/n)
            k = polar(66, b)
            s, t = polar(34, a), polar(34, tau*(i+2)/n)
            m.tri((*g, zg), (*k, roof(*k)), (*s, roof(*s)), ROOF)
            m.tri((*k, roof(*k)), (*h, roof(*h)), (*t, roof(*t)), ROOF)
            m.tri((*k, roof(*k)), (*t, roof(*t)), (*s, roof(*s)), ROOF)
            m.tri((*s, roof(*s)), (*t, roof(*t)), (CX, CY, roof(CX, CY)), ROOF)


# Inner limits of the photovoltaic fields, local to the drum centre.
FIELDS = [
    (radians(96.5), [(-57, -6), (-46.5, 12.8), (-31.5, 29), (-15.8, 39),
                     (0, 45.8), (16.5, 49.5), (41, 49)],
     [(-28.5, -4.5), (-13.2, 5.3), (2.3, 17.3), (18, 27.8), (35, 36)]),
    (radians(-32), [(61.5, 18), (57.8, 9), (50, -6.8), (41, -16.5), (28.5, -30),
                    (13.5, -40.5), (-6, -46.5), (-28.5, -49.5)],
     [(-34.5, -30.8), (-16.5, -23.3), (0, -13.5), (15, -3.8), (30, 6.8), (43.5, 19.5)]),
]


def exits(limit, o, d):
    """Where a row crosses the inner field limit, as distance along the row."""
    for (ax, ay), (bx, by) in zip(limit, limit[1:]):
        ex, ey = bx-ax, by-ay
        det = d[0]*-ey+ex*d[1]
        if abs(det) < 1e-9:
            continue
        rx, ry = ax-o[0], ay-o[1]
        t, s = (rx*-ey+ex*ry)/det, (d[0]*ry-d[1]*rx)/det
        if 0 <= s <= 1:
            return t
    return None


def solar(m):
    """Rows and expansion joints follow the chevron seen in the lidar returns."""
    for a, limit, joints in FIELDS:
        d, side = (cos(a), sin(a)), (-sin(a), cos(a))
        seams = sorted(x*side[0]+y*side[1] for x, y in joints)
        if m.detail:
            for x, y in joints:
                b = x*d[0]+y*d[1]
                end = -b+(b*b-x*x-y*y+65.8**2)**.5
                p, q = (CX+x, CY+y), (CX+x+end*d[0], CY+y+end*d[1])
                m.wire((*p, roof(*p)+.09), (*q, roof(*q)+.09), .09, "aab1b5")
        gap = (seams[-1]-seams[0])/(len(seams)-1)
        lines = [seams[0]-gap*j for j in (2, 1)]+seams+[seams[-1]+gap*j for j in (1, 2)]
        n = 6 if m.detail else 2
        for lo, hi in zip(lines, lines[1:]):
            pitch = (hi-lo-1.6)/n
            for j in range(n):
                c = lo+.8+(j+.5)*pitch
                half = pitch*(.34 if m.detail else .42)
                ends = []
                for k in (c-half, c+half):
                    o = (side[0]*k, side[1]*k)
                    near = exits(limit, o, d)
                    if near is None or abs(k) > 63:
                        break
                    far = (65.2**2-k*k)**.5
                    if far-near < 2.5:
                        break
                    ends.append([(CX+o[0]+t*d[0], CY+o[1]+t*d[1]) for t in (near, far)])
                if len(ends) == 2:
                    (p, q), (s, t) = ends
                    m.quad(*[(*w, roof(*w)+h) for w, h in ((p, .28), (q, .28), (t, .5), (s, .5))], SOLAR)


def sail(m):
    rows = []
    for u, r, l, z in BLADE:
        p, q = sail_at(u, r), sail_at(u, l)
        if u < 70:
            f, g = roof(*p)-.05, roof(*q)-.05
        else:                            # the beak hangs clear of the drum
            t = (u-72)/19.5
            f = g = z-7.5*(1-t)**1.3-.35
        rows.append(((*p, z), (*q, z), (*p, f), (*q, g)))
    for (a, b, c, d), (e, f, g, h) in zip(rows, rows[1:]):
        m.quad(a, e, f, b, SAIL)
        m.quad(c, g, e, a, SAIL_SIDE)
        m.quad(h, d, b, f, SAIL_SIDE)
    for (a, b, c, d), (e, f, g, h) in zip(rows[8:], rows[9:]):
        m.quad(c, d, h, g, FLOOD)
    a, b, c, d = rows[0]
    m.quad(a, b, d, c, SAIL_SIDE)
    a, b, c, d = rows[-1]
    m.quad(c, d, b, a, SAIL_SIDE)
    # Broadcast window tucked below the projecting point.
    x, y = sail_at(73, 3)
    m.box(x, y, 18.6, 7.5, 7, 5.7, PANEL, AXIS)
    w = m.wall(sail_at(76.75, -.2), sail_at(76.75, 6.2))
    w.panel(w.length/2, 20.2, 5.8, 3, GREEN, .06)
    if m.detail:                         # plain edge strips, no roof lettering
        for k in (0, 1):
            for p, q in zip(rows, rows[1:]):
                m.wire(p[k], q[k], .1, "8fb9cb")


def coping(m, path, z, top, tint=WHITE, width=.9):
    """Parapet upstand behind an outside wall."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        p, q = w.xy(0, -width), w.xy(w.length, -width)
        m.quad((*a, top), (*b, top), (*q, top), (*p, top), tint)
        m.quad((*q, z), (*p, z), (*p, top), (*q, top), tint)


def entrance(m, path, segments, sign):
    """Curved lobby glass with a dark head, a door band and rooftop outriggers."""
    count = len(segments)
    for j, i in enumerate(segments):
        w = m.wall(path[i], path[i+1])
        L, s = w.length, w.length/2
        w.panel(s, -.8, L, 5.6, glass("50737a"), 0)
        w.panel(s, 4.8, L, 1.5, DARK, 0)
        w.panel(s, 6.3, L, 13.4, LOBBY, 0)
        w.panel(s, 19.7, L, PARAPET-19.7, DARK, 0)
        w.box(s, 4.9, L, 1.7, .7, DARK, .8)
        # Selected landings glow. The rest of the lobby stays dark.
        for k, z in enumerate((6.8, 10.2, 13.6)):
            if (j*2+k*3) % 5 < 2:
                w.panel(L*(.3+.4*((j+k) % 2)), z+.4, L*.38, 1.7, warm("a78f69"), .05)
        if j % 2 == 0:
            w.panel(s, .1, L*.62, 2.9, warm("b09a78"), .05)
        if m.detail:
            for k in range(4):
                w.panel((k+.5)*L/4, 6.3, .17, 13.4, SILVER, .1)
            for k in range(1, 5):
                w.panel(s, 6.3+k*2.68, L, .13, SILVER, .09)
            w.box(0, 6.3, .55, .5, 13.4, DARK, .1)
            for k in range(3):
                w.panel((k+.5)*L/3, -.4, .16, 5.1, SILVER, .08)
        # Outriggers. The highest surveyed returns here are 29.8 m above grade.
        t = (j+.5)/count
        z = 26.4+3.4*sin(pi*t)
        for u in ((.25, .75) if m.detail else (.5,)):
            m.beam(w.pt(L*u, DECK, -5), w.pt(L*u, z-.12, -.4), .15, STEEL, 4)
            m.beam(w.pt(L*u, PARAPET, -.4), w.pt(L*u, z-.12, -.4), .13, STEEL, 4)
        z0, z1 = [26.4+3.4*sin(pi*q/count) for q in (j, j+1)]
        m.beam(w.pt(0, z0-.12, -.4), w.pt(L, z1-.12, -.4), .12, STEEL, 4)
        if sign and 0 < j < count-1:     # blank backing, deliberately unlettered
            a, b = w.xy(0, .1), w.xy(L, .1)
            m.quad((*a, 25), (*b, 25), (*b, z1), (*a, z0), BAND)
            c, d = w.xy(0, -.3), w.xy(L, -.3)
            m.quad((*d, 25), (*c, 25), (*c, z0), (*d, z1), DARK)
            m.quad((*a, z0), (*b, z1), (*d, z1), (*c, z0), DARK)
        if j % 2:
            m.light(*w.xy(s, 5), 3.8, 11, "ffd6a0")
    for i, u in ((segments[0], 0), (segments[-1], 1)):
        w = m.wall(path[i], path[i+1])
        w.box(w.length*u, 4.6, 1.1, 2.6, PARAPET-4.6, WHITE, .5)


def podium(m, path, glazed, start, stop, sign):
    outline = path+arc(stop, start)
    m.cap(outline, DECK, DECKING)
    m.quad((*outline[-1], -2), (*path[0], -2), (*path[0], PARAPET), (*outline[-1], PARAPET), PANEL)
    a, b = path[-1], arc(stop, start)[0]
    m.quad((*a, -2), (*b, -2), (*b, PARAPET), (*a, PARAPET), PANEL)
    coping(m, path, DECK, PARAPET)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        if i in glazed:
            continue
        w = m.wall(a, b)
        L, s = w.length, w.length/2
        w.panel(s, -2.2, L, 5.4, STONE, 0)
        w.panel(s, 3.2, L, 1.8, LOUVRE, 0)
        w.panel(s, 5, L, PARAPET-5, WHITE, 0)
        if m.detail:
            for z in (9.8, 14.6, 19.4):
                w.panel(s, z, L, .11, SEAM, .04)
            w.panel(0, 5, .1, PARAPET-5, SEAM, .045)
    entrance(m, path, glazed, sign)


def star_plaza(m):
    """Main northeast entrance: two balconies, a glass club and a blue fascia."""
    face = [(82.5, 42.5), (76.4, 48), (68.8, 53.3), (61.4, 58), (54.6, 62.6), (46.5, 68.4)]
    rim = arc(48, 8)
    m.cap(face+rim, TERRACE, "aaa99f")
    coping(m, face, TERRACE, 16.8, "456f9b", .5)
    for i, (a, b) in enumerate(zip(face, face[1:])):
        w = m.wall(a, b)
        L, s = w.length, w.length/2
        w.panel(s, -.5, L, 5.6, glass("58757a"), 0)
        w.panel(s, 5.1, L, 1.4, DARK, 0)
        w.panel(s, 6.5, L, 4.6, LOBBY, 0)
        # The fascia grows taller toward the drum, as in the plaza elevation.
        lo0, lo1 = 11.6-.25*i, 11.6-.25*(i+1)
        m.quad(w.pt(0, lo0, .5), w.pt(L, lo1, .5), w.pt(L, 16.8, .5), w.pt(0, 16.8, .5), BAND)
        m.quad(w.pt(0, 16.8, .5), w.pt(L, 16.8, .5), w.pt(L, 16.8, 0), w.pt(0, 16.8, 0), "456f9b")
        m.quad(w.pt(L, lo1, .5), w.pt(0, lo0, .5), w.pt(0, lo0, 0), w.pt(L, lo1, 0), DARK)
        for k in range(3):
            if (i+k) % 2 == 0:
                w.panel((k+.5)*L/3, .2, L*.25, 2.8, warm("c2a173"), .05)
            if (i*2+k) % 4 == 0:
                w.panel((k+.5)*L/3, 7.1, L*.25, 2.6, warm("a99069"), .05)
        if m.detail:
            for k in range(5):
                w.panel((k+.5)*L/5, 6.5, .14, 4.8, SILVER, .09)
                w.panel((k+.5)*L/5, -.3, .14, 5.4, SILVER, .09)
        if i % 2 == 0:
            m.light(*w.xy(s, 5), 4, 11, "ffd3a0")
    for ring in ([(68.6, 53.8), (71.4, 58.8), (59.5, 65.4), (47.3, 71), (46.8, 68.4), (54.8, 63)],
                 [(82, 44), (88, 48), (74.4, 56.2), (72.6, 51)]):
        m.prism(ring, 5.5, 6.5, WHITE, cap=DECKING, bottom=True)
        if m.detail:
            for a, b in edges(ring):
                m.wire((*a, 7.55), (*b, 7.55), .045, "b9bec4")
                for t in (0, .5):
                    x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                    m.wire((x, y, 6.5), (x, y, 7.55), .04, "b9bec4")
        cx, cy = sum(p[0] for p in ring)/len(ring), sum(p[1] for p in ring)/len(ring)
        for a, b in edges(ring):
            if hypot(b[0]-a[0], b[1]-a[1]) < 8:
                continue
            x, y = (a[0]+b[0])/2*.8+cx*.2, (a[1]+b[1])/2*.8+cy*.2
            m.beam((x*.93+cx*.07, y*.93+cy*.07, -.5), (x, y, 5.5), .28, DARK, 5)


def office(m):
    """The long prow beside Figueroa Street, a lower deck against a taller wing."""
    tip_n, tip_s = (106.5, 62.2), (124.5, 50.5)
    join, knee = (87, 46.4), (71.2, -17)
    low = [knee, (100.2, 18), tip_s, (130.6, 63), (124, 64), (118, 63.2), (112, 62.6), tip_n, join, (97, 37), (92, 26), (81, 5), (67.2, -15.8)]
    high = [(67.2, -15.8), (81, 5), (92, 26), (97, 37), join, (58.4, 18)]
    m.cap(low, LOWER, DECKING)
    m.cap(high+arc(6, -17, n=5), UPPER, "8f9698")
    for a, b in zip(high[:4], high[1:5]):
        m.quad((*a, LOWER), (*b, LOWER), (*b, UPPER), (*a, UPPER), PANEL)
    m.quad((*low[-1], -1), (*knee, -1), (*knee, LOWER), (*low[-1], UPPER), WHITE)

    for a, b in ((tip_s, low[3]), (low[3], low[4]), (low[5], low[6]), (low[6], tip_n)):
        m.quad((*a, -1), (*b, -1), (*b, LOWER), (*a, LOWER), WHITE)

    # Figueroa Street: three long glazed floors held in a pale metal frame.
    for part, (a, b) in enumerate(((knee, low[1]), (low[1], tip_s))):
        w = m.wall(a, b)
        L, s = w.length, w.length/2
        w.panel(s, -1, L, LOWER+1, WHITE, 0)
        near, far = (8, L) if part == 0 else (0, L-4)
        mid, wide = (near+far)/2, far-near
        for k, z in enumerate((7, 11.3, 15.6)):
            w.panel(mid, z-.8, wide, 3.7, DARK, .06)
            w.panel(mid, z, wide, 2.2, GREEN, .1)
            w.box(mid, z+2.9, wide, .5, .4, WHITE, .2)
            n = round(wide/3.2)
            for j in range(n):
                u = near+(j+.5)*wide/n
                if (j*5+k*7+part*3) % 9 == 1:
                    w.panel(u, z+.15, wide/n*.84, 1.9, warm("91a08e"), .13)
                if m.detail:
                    w.panel(near+j*wide/n, z, .13, 2.2, SILVER, .16)
        for u in (.26, .7):              # street-level shop glass
            w.panel(L*u, -.2, L*.3, 3.9, glass("608b8b"), .08)
            w.panel(L*u, .3, L*.1, 2.4, warm("b8a47f"), .12)
            if m.detail:
                for j in range(5):
                    w.panel(L*(u-.15+.3*j/4), -.2, .15, 3.9, SILVER, .14)

    # Plaza side: ribbon windows under a plain wall that steps up to the wing.
    w = m.wall(tip_n, high[-1])
    L = w.length
    edge = hypot(join[0]-tip_n[0], join[1]-tip_n[1])
    m.quad(w.pt(0, -1), w.pt(L, -1), w.pt(L, LOWER), w.pt(0, LOWER), WHITE)
    m.quad(w.pt(edge, LOWER), w.pt(L, LOWER), w.pt(L, UPPER), w.pt(edge, UPPER), WHITE)
    for k, z in enumerate((2.4, 7.5, 12.6)):
        w.panel(edge/2, z-1.1, edge-2, 4.4, DARK, .06)
        w.panel(edge/2, z, edge-2, 2.4, GREEN, .1)
        for j in range(8):
            if (j*3+k*5) % 7 == 2:
                w.panel(1+(j+.5)*(edge-2)/8, z+.2, 2.4, 1.9, warm("91a08e"), .13)
            if m.detail:
                w.panel(1+j*(edge-2)/8, z, .13, 2.4, SILVER, .15)
    if m.detail:
        for z in (17.4, 21):
            w.panel((edge+L)/2, z, L-edge, .11, SEAM, .05)


def crown(m):
    """The elliptical tip flares outward beneath a flat, open louvred collar."""
    a0, n = radians(42), 24

    def oval(k, trim=0):
        out = []
        for i in range(n):
            u, v = (15.6*k-trim)*cos(tau*i/n), (5.7*k-trim)*sin(tau*i/n)
            out.append((121.2+u*cos(a0)-v*sin(a0), 62.4+u*sin(a0)+v*cos(a0)))
        return out
    def size(z):
        return .84+.16*z/CROWN
    def band(z0, z1, tint):
        m.sides(oval(size(z0)), z0, oval(size(z1)), z1, tint)
    levels = [-1, 3.6, 6.1, 8, 10.6, 12.5, 15.1, 17, 19, 23.4, CROWN]
    paints = [glass("58777b"), PANEL, GREEN, PANEL, GREEN, PANEL, GREEN, SILVER, LOUVRE, SILVER]
    for z0, z1, tint in zip(levels, levels[1:], paints):
        band(z0, z1, tint)
    outer, inner = oval(1), oval(1, .7)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, CROWN), (*b, CROWN), (*d, CROWN), (*c, CROWN), SILVER)
        m.quad((*d, LOWER), (*c, LOWER), (*c, CROWN), (*d, CROWN), LOUVRE)
    m.cap(inner, LOWER+.2, "4f585d")
    for i in range(1, 12 if m.detail else 6):   # blades across the open top
        u = -15+30*i/(12 if m.detail else 6)
        v = 5*(1-(u/15)**2)**.5
        x, y = 121.2+u*cos(a0), 62.4+u*sin(a0)
        m.box(x, y, 23.6, .35 if m.detail else .7, 2*v, .4, STEEL, a0, bottom=False)
    if m.detail:
        for k in range(4):
            z = 19.9+k*.9
            for a, b in edges(oval(size(z)*1.004)):
                m.wire((*a, z), (*b, z), .1, "b4bbc0")


def rooftop(m):
    """Service blocks at the yard, broadcast dishes and deck plant."""
    for ring in ([(-83, -20), (-75, -17), (-73, -27), (-79, -29.4)],
                 [(-73, -41), (-64, -49.4), (-59, -44.5), (-67, -36)]):
        m.prism(ring, -2, 15.6, PANEL, cap=DECKING)
        if m.detail:
            for a, b in edges(ring):
                w = m.wall(a, b)
                w.panel(w.length/2, 6, w.length*.8, 5.5, LOUVRE, .06)
    for a, w, d, h in ((62, 9, 4, 1.7), (76, 8, 3.6, 1.6), (150, 9, 3, 1.6), (242, 8, 3, 1.5)):
        x, y = polar(75.6, radians(a))
        m.box(x, y, DECK, w, d, h, "9ea5a7", radians(a-90), bottom=False)
    if not m.detail:
        return
    for a in (246, 252, 258, 264):
        x, y = polar(75.2, radians(a))
        m.column(x, y, DECK, .12, 1.1, STEEL, 5)
        m.column(x, y, DECK+1.1, .25, .5, WHITE, 10, upper=1.25, cap=PANEL)


def build(m):
    drum(m)
    solar(m)
    sail(m)
    podium(m, NORTHWEST, NW_GLASS, 48, 197, False)
    podium(m, SOUTH, S_GLASS, 227, 343, True)
    star_plaza(m)
    office(m)
    crown(m)
    rooftop(m)
