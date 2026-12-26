"""The Bellevue Hotel. Broad Street is on the negative Y side, Walnut Street on +X."""
from math import cos, sin, pi, copysign
from art import (ashlar, glass, warm, lit, metal, shingle, clear_glass, standing_seam,
                 rectangle)

PLACE = dict(
    name="The Bellevue Hotel", at=[-75.16486312, 39.94907981], angle=80.4,
    group="attraction", view=[0, -2, 43, 18.05, 60, -52], detail=62,
    replace=[[-28.4, -28.35, 28.5, 27.8]],
    lot=dict(ground=[-29.4, -31.6, 29.6, 28.6], surface="plaza"),
)

S, N, E, W = -28.4, 28.5, -28.35, 27.8       # wall faces, from lidar
STONE = ashlar("d8cdb7")
BASE = ashlar("c9bea8")
TRIM = "e6dcc8"
CREAM = "d5c9b4"
SLATE = shingle("4d565d")
LEAD = "868d8f"
RIB = metal("a9b3b8")
DECK = "8d918f"
PALE = "bdbeb8"
IRON = "2b3238"
PANE = glass("40505c")
ROOM = warm("b89c78")
ROOM2 = warm("93877a")
SHOP = warm("a98d68")
# Belt courses read from the lidar returns on the Broad and Walnut fronts.
SHAFT = [13.6, 18.4, 23.0, 27.1, 31.0, 34.8, 38.7, 42.5]
UPPER = [46.2, 50.1, 54.1, 58.0]
ATTIC = [62.4, 66.15]


def pane(i, j, k):
    """The same rooms are occupied at both detail levels."""
    n = (i*37+j*61+k*17+i*j*7+(i*i*5+j*j*3) % 11) % 23
    return ROOM if n in (3, 11, 17) else ROOM2 if n in (7, 20) else PANE


def opening(m, w, s, z, width, h, paint, out=0., sill=True):
    if not m.detail:
        key = (*w.a, *w.b, s, width, out)
        m.columns.setdefault(key, (w, []))[1].append((z, h, paint))
        return
    w.panel(s, z, width, h, paint, out+.06)
    if width > 1.6:
        w.panel(s, z, .2, h, TRIM, out+.1)
    w.panel(s, z+h*.52, width, .09, TRIM, out+.09)
    if sill:
        w.panel(s, z-.34, width+.45, .3, TRIM, out+.13)


def distant_windows(m):
    """Join pairs of dark panes, keeping their area. Lit rooms stay single."""
    for (*_, s, width, out), (w, panes) in m.columns.items():
        run = []

        def draw():
            if run:
                z0, z1 = run[0][0], run[-1][0]+run[-1][1]
                w.panel(s, z0, width*sum(h for _, h in run)/(z1-z0), z1-z0, PANE, out+.06)
                run.clear()
        for z, h, paint in sorted(panes, key=lambda p: p[0]):
            if paint != PANE:
                draw()
                w.panel(s, z, width, h, paint, out+.06)
                continue
            if len(run) == 2 or run and z-run[-1][0] > 5:
                draw()
            run.append((z, h))
        draw()


def belt(m, ring_of, z, h, out, tint=TRIM):
    a, b = ring_of(0), ring_of(out)
    m.sides(a, z-out*.5, b, z, tint)
    m.sides(b, z, b, z+h, tint)
    m.sides(b, z+h, a, z+h+.1, tint)


def block(t=0.):
    return [(S-t, E-t), (N+t, E-t), (N+t, W+t), (S-t, W+t)]


def notched(t=0.):
    # Two slots between the rear wings, open above the tenth floor.
    a, b, y = 6.6+t, 11.4-t, 24.4+t
    return [(S-t, E-t), (N+t, E-t), (N+t, W+t), (b, W+t), (b, y), (a, y), (a, W+t),
            (-a, W+t), (-a, y), (-b, y), (-b, W+t), (S-t, W+t)]


def barrel(m, w, s, z, width, h, depth, face, roof, out=0., n=8):
    """An arched front carried back as a vault. h includes the arch rise."""
    r = width/2
    rise = min(r, h)
    pts = [(s+r*cos(pi*i/n), z+h-rise+rise*sin(pi*i/n)) for i in range(n+1)]
    c = w.pt(s, z+h-rise, out)
    if h > rise:
        w.panel(s, z, width, h-rise, face, out)
        for q in (s-r, s+r):
            a, b = w.pt(q, z, out), w.pt(q, z, out-depth)
            c2, d = w.pt(q, z+h-rise, out-depth), w.pt(q, z+h-rise, out)
            m.quad(*((b, a, d, c2) if q < s else (a, b, c2, d)), face)
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.tri(c, w.pt(a, za, out), w.pt(b, zb, out), face)
        m.quad(w.pt(a, za, out), w.pt(a, za, out-depth), w.pt(b, zb, out-depth), w.pt(b, zb, out), roof)


def segment(m, w, s, z, width, rise, depth, out, tint, roof):
    """A shallow curved hood, as on the chimneys and the middle dormers."""
    n = 6 if m.detail else 4
    pts = [(s+width/2*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.tri(w.pt(s, z, out), w.pt(a, za, out), w.pt(b, zb, out), tint)
        m.tri(w.pt(s, z, out-depth), w.pt(b, zb, out-depth), w.pt(a, za, out-depth), tint)
        m.quad(w.pt(a, za, out), w.pt(a, za, out-depth), w.pt(b, zb, out-depth), w.pt(b, zb, out), roof)


def pediment(m, w, s, z, width, rise, depth, out, tint=TRIM):
    a, b, c = s-width/2, s+width/2, s
    m.tri(w.pt(a, z, out), w.pt(b, z, out), w.pt(c, z+rise, out), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z, out-depth), w.pt(c, z+rise, out-depth), w.pt(c, z+rise, out), LEAD)
    m.quad(w.pt(a, z, out-depth), w.pt(a, z, out), w.pt(c, z+rise, out), w.pt(c, z+rise, out-depth), LEAD)


def dormer(m, w, s, width, top, seed, curved=False, out=.1, n=1):
    z, eave = 70.1, top-1.15
    small(m, w, s, z, width, 2.7, eave-z, CREAM, out-1.35, False)
    step = width/n
    for i in range(n):
        q = s+(i-(n-1)/2)*step
        opening(m, w, q, z+.65, min(1.35, step*.62), 2.25, pane(seed+i, 15, 3), out, False)
        if m.detail:
            for d in (-1, 1):
                w.box(q+d*(step/2-.14), z+.2, .28, .3, eave-z-.2, TRIM, out+.12)
    if curved:
        segment(m, w, s, eave, width+.5, 1.15, 2.9, out+.3, TRIM, LEAD)
    else:
        pediment(m, w, s, eave, width+.5, 1.15, 2.9, out+.3)


def grand_dormer(m, w, s, seed):
    dormer(m, w, s-3.1, 2.3, 74.4, seed)
    dormer(m, w, s+3.1, 2.3, 74.4, seed+1)
    small(m, w, s, 70.1, 3.7, 3.6, 6.6, CREAM, -1.6, False)
    for i in (-.85, .85):
        opening(m, w, s+i, 70.75, 1.2, 2.3, pane(seed+4, 15, int(i > 0)), .2, False)
    w.panel(s, 74.35, 1.25, 1.9, pane(seed, 16, 2), .27)
    pediment(m, w, s, 76.7, 4.3, 1.75, 4.2, .5)
    if m.detail:
        w.box(s, 73.55, 4, .5, .4, TRIM, .3)
        for d in (-1.25, 1.25):
            w.box(s+d, 74, .5, .4, 2.7, TRIM, .35)


def oriel(m, w, s, wide, narrow, out, floors, top, key, z0=None):
    z0 = floors[0] if z0 is None else z0
    p = [w.xy(s-wide, -.05), w.xy(s-narrow, out), w.xy(s+narrow, out), w.xy(s+wide, -.05)]
    m.prism(p, z0, top, STONE)
    under = [w.xy(s-wide*.72, -.05), w.xy(s-narrow*.72, .12), w.xy(s+narrow*.72, .12), w.xy(s+wide*.72, -.05)]
    if m.detail or z0 < 40:
        m.sides(under, z0-.9, p, z0, TRIM)
    faces = [m.wall(p[0], p[1]), m.wall(p[1], p[2]), m.wall(p[2], p[3])]
    for j, z in enumerate(floors):
        for i, f in enumerate(faces):
            width = f.length*(.7 if i == 1 else .6)
            paint = pane(key*3+i, j+int(z0 > 40)*9, 1)
            if m.detail or i == 1 or paint != PANE:
                opening(m, f, f.length/2, z+.95, width, 2.45, paint, 0, False)
        if m.detail and j:
            for f in faces:
                f.panel(f.length/2, z-.05, f.length, .34, TRIM, .09)
    return faces


def small(m, w, s, z, width, depth, h, tint, out, top=None):
    m.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)


def railing(m, w, s, width, z, out, h=.95):
    """Cast iron balcony front, drawn as a dark band with a clear foot gap."""
    if not m.detail:
        w.panel(s, z+.12, width, h, IRON, out)
        return
    small(m, w, s, z+.12, width, .1, h, IRON, out)
    for d in (-1, 1):
        a, b = w.pt(s+d*width/2, z+.12, 0), w.pt(s+d*width/2, z+.12, out)
        c, e = (a, b) if d < 0 else (b, a)
        m.quad(c, e, (*e[:2], z+.12+h), (*c[:2], z+.12+h), IRON)


def range_roof(m, side):
    """The long slate roofs behind Walnut and Chancellor fronts."""
    prof = [(24.3, 82.2), (22, 83.3), (20, 84.2), (18, 85.1), (16, 84.0), (14, 83.0), (12, 81.6)]
    y0, y1 = -14.5, 12.
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        q = [(side*a, y0, za), (side*b, y0, zb), (side*b, y1, zb), (side*a, y1, za)]
        m.quad(*(q if side < 0 else q[::-1]), SLATE)
    for x, face in ((24.3, 1), (12, -1)):
        lo, hi = (75.2, 82.2) if x > 20 else (78.4, 81.6)
        a, b = (side*x, y0), (side*x, y1)
        w = m.wall(*((a, b) if side*face > 0 else (b, a)))
        w.panel(w.length/2, lo, w.length, hi-lo, CREAM, 0)
        if x > 20:
            for i in range(7):
                y = -12.7+i*2.35
                if not -8 < y < -4 and y < 3.4:
                    s = y-y0 if side > 0 else y1-y
                    opening(m, w, s, 77.6, 1.75, 2.6, pane(i, 17, 5+side), 0, False)


def tower(m, side):
    """Truncated mansard at each Broad Street corner."""
    def r(x0, x1, y0, y1):
        a, b = sorted((side*x0, side*x1))
        return [(a, y0), (b, y0), (b, y1), (a, y1)]
    low, high = r(28, 12.7, -28, -12.8), r(24.8, 15.7, -24.7, -15.4)
    m.sides(low, 70.1, high, 82.4, SLATE)
    crown = r(25.3, 15.2, -25.2, -14.9)
    m.sides(high, 82.2, crown, 82.7, LEAD)
    m.prism(crown, 82.7, 84.3, metal("5d6a70"), PALE)
    m.box(side*20.25, -20.05, 84.3, 7.9, 8.1, .8, metal("7d878a"), top=PALE, bottom=False)
    if m.detail:
        for a, b in zip(low, high):      # pale terra cotta hip rolls
            m.beam((*a, 70.2), (*b, 82.4), .24, TRIM, 5)


def dome(m, side):
    cx, cy = side*20.15, 19.3
    n = 32 if m.detail else 12

    def ring(h, p):
        out = []
        for i in range(n):
            a = 2*pi*(i+.5)/n
            c, s = cos(a), sin(a)
            out.append((cx+h*copysign(abs(c)**p, c), cy+h*copysign(abs(s)**p, s)))
        return out
    prof = [(7.6, 78.9), (7.5, 81.6), (7.1, 83.9), (6.4, 85.8), (5.3, 87.3), (4.1, 88.2), (2.7, 88.8)]
    if not m.detail:
        prof = [prof[i] for i in (0, 2, 3, 4, 6)]
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.sides(ring(a, .5+.05*(za > 86)), za, ring(b, .5+.05*(zb > 86)), zb, SLATE)
    for q in range(4):                   # broad pale ribs on the four hips
        a = pi/4+q*pi/2
        pts = [(cx+copysign(h*(.5**.5)**(.5+.05*(z > 86)), cos(a)),
                cy+copysign(h*(.5**.5)**(.5+.05*(z > 86)), sin(a)), z+.02) for h, z in prof]
        for u, v in zip(pts, pts[1:]):
            m.beam(u, v, .42, RIB, 4 if m.detail else 3)
    m.column(cx, cy, 88.7, 2.8, 1.3, RIB, 8, phase=pi/8, cap=False)
    m.column(cx, cy, 90.0, 3.15, .65, TRIM, 8, phase=pi/8, cap=PALE)
    street = m.wall((N, 0), (N, 1)) if side > 0 else m.wall((S, 1), (S, 0))
    fronts = [(street, cy if side > 0 else 1-cy), (m.wall((1, W), (0, W)), 1-cx)]
    for k, (w, s) in enumerate(fronts):  # great arched windows with balconies
        barrel(m, w, s, 77.3, 7.4, 7.9, 4.6, TRIM, LEAD, .15, 12 if m.detail else 6)
        w.arch(s, 77.6, 5.7, 6.5, pane(3+k, 5+side, 2), .22, 10 if m.detail else 6)
        w.box(s, 76.8, 7.6, 2.1, .5, TRIM, .95)
        if m.detail:
            w.box(s, 76.2, 5.2, 1.3, .6, TRIM, .55)
        railing(m, w, s, 7.4, 77.2, 1.9)
        if m.detail:
            for d in (-1, 0, 1):
                w.box(s+d*1.3 if d else s, 77.6, .2, .16, 6.2 if not d else 5.6, TRIM, .3)
            w.box(s, 80.9, 5.4, .16, .2, TRIM, .3)
            w.box(s, 84.3, 1.3, .7, 1.5, TRIM, .3)
    for dx in (-1, 1):
        for dy in (-1, 1):               # corner urns
            if m.detail:
                m.lathe(cx+dx*7.1, cy+dy*7.1, [(.35, 79.3), (.6, 80.2), (.3, 80.9), (.1, 81.6)], TRIM, 6)


def upper_works(m):
    body = [(-28.05, -28.0), (28.15, -28.0), (28.15, 12), (-28.05, 12)]
    m.prism(body, 62.2, 70.1, STONE, DECK)
    lip = [(x+copysign(.5, x), y-.5 if y < 0 else y) for x, y in body]
    m.sides(body, 69.4, lip, 69.7, TRIM)
    m.sides(lip, 69.7, lip, 70.15, TRIM)
    m.sides(lip, 70.15, body, 70.3, TRIM)
    # Lower slate slopes behind the dormers.
    for a, b, c, d in [((-13, -28), (13, -28), (13, -25.4), (-13, -25.4)),
                       ((28.1, -13), (28.1, 12), (25.3, 12), (25.3, -13)),
                       ((-28, 12), (-28, -13), (-25.2, -13), (-25.2, 12))]:
        m.quad((*a, 70.1), (*b, 70.1), (*c, 75.4), (*d, 75.4), SLATE)
    m.box(0, -20.4, 70.1, 50.5, 10, 5.3, DECK, bottom=False)
    for side in (-1, 1):
        m.box(side*22, 0, 70.1, 6.5, 25, 5.3, DECK, bottom=False)
    # Middle of Broad Street: a glazed attic between the two mansards.
    m.prism([(-15.2, -24.4), (15.2, -24.4), (15.2, -16), (-15.2, -16)], 75.3, 81.4, CREAM, PALE)
    m.box(0, -17.4, 81.4, 14, 3.2, .9, PALE, bottom=False)
    att = m.wall((-15.2, -24.4), (15.2, -24.4))
    for i, x in enumerate((-12.6, -10.2, -2.6, 0, 2.6, 10.2, 12.6)):
        opening(m, att, x+15.2, 77.3, 2, 2.8, pane(i, 17, 4), 0, False)
    if m.detail:
        att.box(15.2, 80.9, 30.4, .8, .55, TRIM, .2)
    # Broad skylit deck over the former light courts, then the raised spine.
    m.box(0, -2, 70.1, 25, 29, 8.5, CREAM, top=PALE, bottom=False)
    for side in (-1, 1):
        for y, d in ((.6, 6), (-7.8, 3.1)):
            m.box(side*9.9, y+1, 78.6, 4.1, d, .35, clear_glass("9ab8c0"), bottom=False)
        for y in (-4.4, -13.9):
            m.box(side*9.6, y, 78.6, 5.4, 3.0 if y > -10 else 4.4, 2.7, CREAM, top=PALE, bottom=False)
    m.box(-.6, -10.2, 78.6, 15.2, 12.4, 10.1, CREAM, top=PALE, bottom=False)
    m.box(6.0, -9.6, 78.6, 6.6, 9.6, 11.6, PALE, top=DECK, bottom=False)
    m.box(0, 1.8, 78.6, 13.4, 11.6, 10.7, CREAM, top=DECK, bottom=False)
    for y in (-.3, 4.5):                 # cooling towers
        m.box(.6, y, 89.3, 9.2, 4.1, 3.6, metal("a6adae"), top="7d8587", bottom=False)
        if m.detail:
            for x in (-2.4, .6, 3.6):
                m.column(x, y, 92.9, 1.15, .05, IRON, 10)
    m.box(-20.7, 8.8, 78, 11.4, 6.8, 10.9, CREAM, top=PALE, bottom=False)
    m.box(16.6, -6.6, 80, 4.2, 11.5, 8.9, PALE, top=DECK, bottom=False)
    for side in (-1, 1):
        range_roof(m, side)
        tower(m, side)


def chimneys(m, fE, fN, fS):
    for (w, at), spots, back in ((fE, (-6.25, 6.25), 5.6), (fN, (-5.9,), 4.3), (fS, (-5.9,), 4.3)):
        for c in spots:
            s = at(c)
            out = -2.
            small(m, w, s, 70.1, 2.7, back, 11.2, CREAM, out-back/2, False)
            small(m, w, s, 81.2, 3.3, back+.5, .5, TRIM, out-back/2)
            segment(m, w, s, 81.7, 3.5, 2.35, back+.6, out+.3, TRIM, LEAD)
            if m.detail:
                w.box(s, 80.1, 3., back+.2, .3, TRIM, out-back/2)
                w.panel(s, 74.5, 1.3, 4.5, "c8bca6", out+.06)
                for d in (-1.05, 1.05):
                    w.box(s+d, 78.9, .5, .7, 1.4, TRIM, out+.2)


def rear(m):
    """Domed west pavilions and the ballroom wing between them."""
    for side in (-1, 1):
        a, b = sorted((side*12.3, side*28.1))
        ring = [(a, 11.6), (b, 11.6), (b, W-.2), (a, W-.2)]
        m.prism(ring, 62.2, 78.7, STONE, DECK)
        big = [(a-.4, 11.2), (b+.4, 11.2), (b+.4, W+.2), (a-.4, W+.2)]
        if m.detail:
            m.sides(ring, 78, big, 78.3, TRIM)
        m.prism(big, 78.3, 79, TRIM, DECK)
        dome(m, side)
    ring = rectangle(0, 17.3, 13.2, 20.2)
    m.prism(ring, 62.2, 84.4, STONE, cap=False)
    eave = rectangle(0, 17.3, 14, 21)
    m.prism(eave, 84.2, 84.7, TRIM)
    roof = rectangle(0, 16.6, 11.9, 18.6)
    m.sides(eave, 84.7, roof, 88.8, standing_seam("4d565d"))
    m.cap(roof, 88.8, "626b72")
    # Plain infill set back in the two slots, uneven in height as surveyed.
    m.box(-9.45, 19, 62.2, 6, 10.8, 24.5, CREAM, top=PALE, bottom=False)
    m.box(9.45, 18.2, 62.2, 6, 12.4, 19.8, CREAM, top=PALE, bottom=False)
    w = m.wall((1, W-.4), (0, W-.4))
    bay = [w.xy(1-5.7, -.1), w.xy(1-5, 1.45), w.xy(1+5, 1.45), w.xy(1+5.7, -.1)]
    m.prism(bay, 76.8, 82.2, CREAM, cap=False)
    m.sides(bay, 82.2, [w.xy(1-5.7, -.15), w.xy(1-5, -.1), w.xy(1+5, -.1), w.xy(1+5.7, -.15)], 84.1, SLATE)
    m.sides([w.xy(1-4.6, -.1), w.xy(1-4.2, .2), w.xy(1+4.2, .2), w.xy(1+4.6, -.1)], 75.6, bay, 76.8, TRIM)
    for i in (-1, 0, 1):
        w.arch(1+i*3.2, 77.9, 2.2, 3.7, pane(i+4, 6, 6), 1.52, 8 if m.detail else 5)
        if m.detail:
            for d in (-1.35, 1.35):
                w.box(1+i*3.2+d, 77.6, .3, .3, 3.2, TRIM, 1.6)
    if m.detail:
        w.box(1, 81.9, 10.2, .4, .4, TRIM, 1.5)
        w.box(1, 77.1, 10.2, .3, .55, TRIM, 1.55)


def side_bay(m, w, s, top, key):
    """Projecting stair bay with its stack of iron landings."""
    small(m, w, s, 0, 5.5, 5.8, 13.6, BASE, -1.55, False)
    small(m, w, s, 13.6, 5.5, 5.8, top-13.6, STONE, -1.55, CREAM)
    for z in (13.2, 46.0, 62.0, top-.7) if m.detail else (62.0, top-.7):
        small(m, w, s, z, 6.1, 6.2, .6, TRIM, -1.5)
    for j, z in enumerate(SHAFT+UPPER+ATTIC+[70.1, 74.1]):
        for i in (-1.3, 1.3):
            paint = pane(key+int(i > 0), j, 8)
            if m.detail or paint != PANE:
                opening(m, w, s+i, z+.95, 1.2, 2.3, paint, 1.35, False)
        if m.detail and j:
            w.box(s, z+.3, 4, .95, .14, IRON, 1.85)
            railing(m, w, s, 4, z+.35, 2.3, .85)


def fronts(m, fE, fN, fS, fW):
    e, ate = fE
    # Broad Street. Oriel centers follow projecting lidar returns.
    for k, x in enumerate((-24.6, -16.4, -6.5, 6.5, 16.5, 24.7)):
        oriel(m, e, ate(x), 2.35, 1.4, .85, SHAFT, 46.4, k)
        railing(m, e, ate(x), 3.1, 46.4, .8)
        if abs(x) > 10:
            oriel(m, e, ate(x), 1.75, 1.15, .45, UPPER[1:], 61.2, k+7)
    oriel(m, e, ate(0), 3.2, 2.25, 1.2, SHAFT, 46.4, 12)
    pediment(m, e, ate(0), 46.4, 5.4, 1.5, 1.2, 1.25)
    flat = (-20.5, -13.4, -11.2, -9.6, -3.65, 3.65, 9.6, 11.2, 13.4, 20.5)
    for i, x in enumerate(flat):
        for j, z in enumerate(SHAFT+UPPER+ATTIC):
            opening(m, e, ate(x), z+.95 if z != ATTIC[0] else z+1.1, .85 if abs(x) in (20.5, 3.65) else 1.2,
                    2.3 if z != ATTIC[0] else 1.9, pane(i, j, 0), -.35 if z > 62 else 0)
    for i, x in enumerate((-24.6, -23., -16.4, -6.5, 0, 6.5, 16.5, 23., 24.7)):
        for j, z in enumerate(UPPER+ATTIC):
            if (z in UPPER[1:] and abs(x) > 10) or abs(x) == 23.:
                continue
            opening(m, e, ate(x), z+.95, 2.1, 2.1, pane(i, j+8, 11), -.35 if z > 62 else 0)
    # Walnut and Chancellor share one rhythm east of the stair bay.
    ys = (-25.7, -22.2, -19.6, -16.2, -12.6, -10.2, -6.6, -3.4, -.4)
    wide = (0, 1, 0, 1, 1, 0, 1, 0, 1)
    for k, (w, at) in enumerate((fN, fS)):
        for j, z in enumerate(SHAFT+UPPER+ATTIC):
            o = -.35 if z > 62 else 0
            for i, y in enumerate(ys):
                opening(m, w, at(y), z+.95, 1.95 if wide[i] else 1.15, 2.2, pane(i, j, 20+k), o)
        side_bay(m, w, at(6.2), 80.4 if k == 0 else 79.8, 40+k)
        small(m, w, at(-22.2), 45.7, 3.6, 1.4, .5, TRIM, .7)
        railing(m, w, at(-22.2), 3.6, 46.2, 1.35)
        for j, z in enumerate(SHAFT+UPPER+ATTIC+[70.1, 73.6]):
            for i, y in enumerate((12.6, 17.1, 19.3, 21.5, 25.7)):
                side = i in (0, 4)
                opening(m, w, at(y), z+.95, 1.85 if side else 1.15, 2.1, pane(i, j, 26+k), -.3 if z > 62 else 0)
    w, at = fW
    for i, x in enumerate((-25.9, -22.4, -20.2, -18, -14.4, -9, -4.4, -2.6, 2.6, 4.4, 9, 14.4, 18, 20.2, 22.4, 25.9)):
        for j, z in enumerate(SHAFT+UPPER+ATTIC+[70.1, 73.6]):
            if abs(x) == 9 and z > 42:
                continue
            side = abs(x) in (25.9, 14.4)
            opening(m, w, at(x), z+.95, 1.85 if side else 1.15, 2.1, pane(i, j, 31),
                    (-.4 if abs(x) < 6 else -.2) if z > 62 else 0)
    if m.detail:                         # rear fire landings below the ballroom bay
        w.box(at(0), 73.7, 9.4, 1.2, .16, IRON, .25)
        railing(m, w, at(0), 9.4, 73.8, .85)


def base(m, fE, fN, fS):
    n = 6 if m.detail else 2
    for k, ((w, at), low) in enumerate((
            (fE, [-26.2, -23.3, -20.4, -17.5, -14.6, -11.7, 11.7, 14.6, 17.5, 20.4, 23.3, 26.2]),
            (fN, [-25.6, -22.4, -19.2, -16, -12.8, -9.6, 12, 15.2, 18.4, 21.6, 24.8]),
            (fS, [-25.6, -22.4, -19.2, -16, -12.8, -9.6, -6.4, -3.2, 0, 12, 15.2, 18.4, 21.6, 24.8]))):
        for i, c in enumerate(low):
            shop = i % 3 != 1 if k < 2 else i % 5 == 1
            w.panel(at(c), 1.5, 1.85, 4.9, SHOP if shop else PANE, .06)
            if m.detail:
                w.panel(at(c), 4.6, 1.85, .16, IRON, .1)
                w.box(at(c), 1.0, 2.3, .4, .45, TRIM, .15)
                w.box(at(c), 6.4, .75, .3, .95, TRIM, .12)
        upper = low+([-8.8, -6.4, 6.4, 8.8] if k == 0 else [-6.4, -3.2, 0] if k == 1 else [])
        for i, c in enumerate(upper):
            if m.detail:
                w.arch(at(c), 8.2, 2.15, 4.25, TRIM, .05, n)
                railing(m, w, at(c), 1.7, 8.1, .28, .8)
            w.arch(at(c), 8.35, 1.6, 3.8, pane(i, k, 50), .1, n)
        if m.detail:                     # rustication joints read as shallow shadow lines
            for z in (1.0, 2.6, 4.2, 5.8, 8.3, 9.8, 11.3):
                w.panel(w.length/2, z, w.length, .07, "9f9580", .025)


def portico(m, w, at):
    c = at(0)
    small(m, w, c, .05, 16.4, 2.7, .5, "a9a08e", 1.45)
    for x in (-7.5, -4.2, 4.2, 7.5):
        m.column(*w.xy(c+x, 2.1), .1, .5, 7.8, CREAM, 10 if m.detail else 6, cap=False)
        if m.detail:
            w.box(c+x, .1, 1.35, 1.35, 1.0, BASE, 2.1)
            w.box(c+x, 7.5, 1.3, 1.3, .4, TRIM, 2.1)
    w.box(c, 7.9, 16.9, 3., 1.2, CREAM, 1.5)
    small(m, w, c, 9.1, 17.4, 3.2, .35, TRIM, 1.6)
    if m.detail:
        for x in range(-8, 9):
            w.box(c+x*1.0, 9.45, .3, .3, .85, TRIM, 2.8)
        w.box(c, 10.3, 16.8, .5, .25, TRIM, 2.8)
        for x in (-8.3, -4.2, 4.2, 8.3):
            w.box(c+x, 9.45, .8, .8, 1.3, TRIM, 2.75)
        for i in range(4):
            w.box(c, .55+i*.16, 6.6, 1.5-i*.3, .16, "8d7468", .8)
    else:
        small(m, w, c, 9.45, 16.8, .4, 1.1, TRIM, 2.8)
    w.panel(c, 1.1, 5.7, 3.5, lit("ffc67c"), .1)
    w.panel(c, 4.9, 5.7, 2.2, warm("e5b26d"), .1)
    for x in (-5.8, 5.8):
        w.panel(c+x, 1.5, 2.1, 5.3, SHOP, .1)
    for x in (-1.9, 0, 1.9):
        w.panel(c+x, 9.6, 1.5 if x else 1.8, 3.2, PANE, .1)
        if m.detail:
            w.panel(c+x*.5, 1.1, .12, 3.5, IRON, .14)
    m.light(*w.xy(c, 3.4), 4, 9, "ffc27a")
    # Four angled staffs. The cloths are plain color fields without emblems.
    for x, tint in ((-6.8, "a64a4c"), (-2.5, "34517c"), (2.5, "7fb1ce"), (6.8, "34517c")):
        a, b = w.pt(c+x, 9.6, 1.2), w.pt(c+x, 14.2, 3.6)
        m.beam(a, b, .07, "d8d6cd", 4 if m.detail else 3)
        q = [w.pt(c+x, 13.9, 3.45), w.pt(c+x, 12.5, 2.7), w.pt(c+x+1.9, 11.8, 2.9), w.pt(c+x+1.9, 13.2, 3.6)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)


def build(m):
    m.columns = {}
    fE = m.wall((S, E), (N, E)), lambda x: x-S
    fN = m.wall((N, E), (N, W)), lambda y: y-E
    fW = m.wall((N, W), (S, W)), lambda x: N-x
    fS = m.wall((S, W), (S, E)), lambda y: W-y
    m.prism(block(), 0, 13.6, BASE, cap=False)
    m.prism(block(), 13.6, 46.2, STONE)
    m.prism(notched(), 46.2, 62.2, STONE, DECK)
    belt(m, block, 12.8, .75, .8)
    belt(m, block, 45.9, .4, .45)
    belt(m, notched, 61.1, 1.05, 1.1)
    if m.detail:
        belt(m, block, 7.35, .35, .28)
        belt(m, block, 18.0, .25, .16)
        belt(m, notched, 49.9, .35, .3)
        for w, _ in (fE, fN, fW, fS):    # modillions and the large paired consoles
            n = round(w.length/1.6)
            for i in range(n):
                if w is fW[0] and 6.2 < abs(N-(i+.5)*w.length/n) < 11.8:
                    continue             # open slots between the rear wings
                small(m, w, (i+.5)*w.length/n, 60.35, .45, .8, .5, TRIM, .4)
        for w, spots in ((fE, (-27.4, -21.9, -19.1, -14.3, -12.3, -8.4, -4.9, -2.1, 2.1, 4.9, 8.4, 12.3, 14.3, 19.1, 21.9, 27.4)),
                         (fN, (-27.3, -24, -20.9, -18, -14.4, -11.4, -8.5, -4.9, -1.9, 1.4, 10.5, 14.8, 23.6, 27)),
                         (fS, (-27.3, -24, -20.9, -18, -14.4, -11.4, -8.5, -4.9, -1.9, 1.4, 10.5, 14.8, 23.6, 27))):
            f, at = w
            for c in spots:
                small(m, f, at(c), 57.5, .7, .55, 2.9, TRIM, .25)
    upper_works(m)
    chimneys(m, fE, fN, fS)
    rear(m)
    # Dormer screen above the attic cornice.
    e, ate = fE
    w0 = m.wall((S, E+.25), (N, E+.25))
    dormer(m, w0, ate(0), 5, 75.5, 1, True, n=3)
    for s in (-1, 1):
        dormer(m, w0, ate(s*4.6), 2.9, 73.8, 5+s, n=2)
        dormer(m, w0, ate(s*10), 3.4, 74.2, 9+s, n=2)
        dormer(m, w0, ate(s*14.8), 2.5, 75.5, 13+s)
        dormer(m, w0, ate(s*26), 2.5, 75.4, 17+s)
        grand_dormer(m, w0, ate(s*20.5), 21+s)
    for k, (w, at) in enumerate(((m.wall((N-.25, E), (N-.25, W)), fN[1]), (m.wall((S+.25, W), (S+.25, E)), fS[1]))):
        dormer(m, w, at(-25.8), 2.5, 75.1, 30+k)
        grand_dormer(m, w, at(-20.5), 33+k)
        dormer(m, w, at(-15.2), 2.5, 75.1, 36+k)
        dormer(m, w, at(-10), 3.3, 74.3, 39+k, n=2)
        dormer(m, w, at(-2.5), 4.4, 75.5, 43+k, True, n=3)
    fronts(m, fE, fN, fS, fW)
    base(m, fE, fN, fS)
    portico(m, *fE)
    n, at = fN                           # Walnut Street marquee, blank fascia
    small(m, n, at(-.8), 4.15, 8, 4.1, .55, metal("4a4f4c"), 2.05, clear_glass("9ab4b0"))
    n.panel(at(-.8), .3, 5.6, 3.6, warm("ffc67c"), .1)
    m.light(*n.xy(at(-.8), 2.4), 3.4, 7, "ffc27a")
    distant_windows(m)
