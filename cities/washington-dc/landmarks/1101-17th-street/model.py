"""1101 17th Street NW: a splayed precast window grid over a recessed shopfront."""
from math import pi
from art import glass, window, warm, metal

PLACE = dict(
    name='1101 17th Street NW',
    at=[-77.0381165, 38.9042725],
    angle=0,
    group='building',
    order=80,
    detail=62,
    # 1125 17th Street shares this survey outline. Clip only the south lot.
    buildingCut=[[-3.95, -17.6, 28.3, 53.0], [15.35, -28.8, 10.7, 30.8]],
    view=[1.5, -17.0, 19.0, 18.35, 57, 38],
)

W, E, COURT = -15.85, 20.55, 9.58          # surveyed roof edges
S, NOTCH, N = -43.05, -13.98, 9.2
BASE, ROOF, RIM = 4.65, 39.05, 39.55
FLOORS = 12
STEP = (ROOF-BASE)/FLOORS
DEEP = .55                                 # window reveal

precast = "d2c8b7"
joint = "8d8373"
buff = "b3a58f"
stone = "57504a"
white = "ddd9cf"
gravel = "b8a78d"
paver = "cfc4b0"
pane = glass("2b3237")
rooms = [window("51493c"), window("59503f"), window("4b4a45")]
steel = metal("9aa3a5")


def occupied(face, floor, bay):
    """Small groups of rooms, the same ones at every distance."""
    k = (floor*37 + (bay//2)*53 + face*71 + (floor*bay)//3*11) % 29
    return k < 5 and (bay+floor+face) % 5 != 0


def pick(floor, bay):
    return rooms[(floor*2+bay) % 3]


def street(m, a, b, bays, face):
    """One street front. Its glass sits DEEP behind the wall line."""
    w = m.wall(a, b)
    step = w.length/bays
    for i in range(bays+1):
        s = i*step
        back, front = .38, .21
        lo = 0 if i == 0 else s-back
        hi = w.length if i == bays else s+back
        flo = 0 if i == 0 else s-front
        fhi = w.length if i == bays else s+front
        p, q, r, t = w.xy(lo, -DEEP), w.xy(flo), w.xy(fhi), w.xy(hi, -DEEP)
        for u, v, show in ((p, q, i > 0), (q, r, True), (r, t, i < bays)):
            if show:
                m.quad((*u, BASE), (*v, BASE), (*v, ROOF), (*u, ROOF), precast)
        if m.detail and 0 < i < bays:
            w.panel(s, BASE+.3, .07, ROOF-BASE-.3, joint, .05)
    for k in range(FLOORS+1):
        z = BASE+k*STEP
        # Sill below, head above. The sill has the longer slope.
        bottom = z-.2 if k else z-.42
        top = z+.27 if k < FLOORS else RIM
        o = .025
        L = w.length
        m.quad(w.pt(0, bottom, o), w.pt(L, bottom, o), w.pt(L, top, o), w.pt(0, top, o), precast)
        if k < FLOORS:
            m.quad(w.pt(0, top, o), w.pt(L, top, o),
                   w.pt(L, z+.56, -DEEP), w.pt(0, z+.56, -DEEP), precast)
        if k:
            m.quad(w.pt(0, z-.34, -DEEP), w.pt(L, z-.34, -DEEP),
                   w.pt(L, bottom, o), w.pt(0, bottom, o), precast)
        if m.detail and 0 < k < FLOORS:
            w.panel(L/2, z, L, .06, joint, .055)
    for k in range(FLOORS):
        for i in range(bays):
            if occupied(face, k, i):
                w.panel((i+.5)*step, BASE+k*STEP+.56, step-.76, STEP-.9,
                        pick(k, i), .05-DEEP)
            elif m.detail and (k*5+i*3+face) % 7 == 0:
                # A partly drawn blind.
                w.panel((i+.5)*step, BASE+(k+1)*STEP-1.04, step-.76, .7,
                        "6c6d69", .05-DEEP)


def court(m, a, b, bays, face):
    """Plain rear masonry with separate openings."""
    w = m.wall(a, b)
    step = w.length/bays
    for k in range(FLOORS):
        z = BASE+k*STEP+.95
        for i in range(bays):
            tint = pick(k, i) if occupied(face, k, i) else pane
            w.panel((i+.5)*step, z, 1.65, 1.45, tint, .05)


def shops(m, a, b, bays, face):
    """Recessed ground floor, transom, metal fascia and dark piers."""
    w = m.wall(a, b)
    step = w.length/bays
    for i in range(0, bays+1, 2):
        s = min(max(i*step, .45), w.length-.45)
        w.box(s, -1, .72, .72, BASE+.7, stone, -.45, top=False)
    w.box(w.length/2, 3.05, w.length, .3, .42, metal("6d655c"), -1.0)
    for i in range(bays):
        s = (i+.5)*step
        if s < 2.2:
            continue
        lit = (i*3+face) % 5 in (0, 2)
        w.panel(s, .35, step-.24, 2.6, warm("75604a") if lit else glass("39454a"), -1.75)
        if m.detail:
            w.panel(s, 3.55, step-.24, .85, glass("48565a"), -1.75)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, steel, 14 if m.detail else 8, cap="394247")
    if m.detail:
        for a in (0, pi/3, 2*pi/3):
            m.box(x, y, z+.52, 1.8*r, .28, .06, "c5cbc9", a)
        m.column(x, y, z+.52, .28, .16, "c5cbc9", 8)


def antenna(m, x, y, z, top):
    m.beam((x, y, z), (x, y, top), .1, steel, 4)
    n = 4 if m.detail else 2
    for i in range(n):
        dx, dy = ((1, 0), (-1, 0), (0, 1), (0, -1))[i]
        m.beam((x, y, top-1.3), (x+dx*1.05, y+dy*1.05, top-1.3), .06, steel, 3)
        m.box(x+dx*1.12, y+dy*1.12, top-2.1, .3, .3, 1.65, white)


def roof(m):
    z = ROOF
    plan = [(W+DEEP, S+DEEP), (E, S+DEEP), (E, NOTCH), (COURT, NOTCH), (COURT, N), (W+DEEP, N)]
    m.cap(plan, z, gravel)
    # Upstand. Street sides take the full reveal so the grid has a solid top.
    t = .32
    rim = [((W+E)/2, S+DEEP/2, E-W, DEEP), (W+DEEP/2, (S+DEEP+N)/2, DEEP, N-S-DEEP),
           (E-t/2, (S+DEEP+NOTCH)/2, t, NOTCH-S-DEEP),
           ((COURT+E-t)/2, NOTCH-t/2, E-t-COURT, t),
           (COURT-t/2, (NOTCH-t+N)/2, t, N-NOTCH+t),
           ((W+DEEP+COURT-t)/2, N-t/2, COURT-t-W-DEEP, t)]
    for x, y, w, d in rim:
        m.box(x, y, z-.02, w, d, RIM-z+.02, white, bottom=False)

    # Penthouse wrapped round an open cooling well in its southeast corner.
    top = 44.3
    x0, x1, x2, y0, y1, y2, y3 = -4.3, 4.3, 14.3, -31, -24.4, -14.7, 2.7
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x2, y1), (x2, y2), (9.2, y2), (9.2, y3), (x0, y3)],
            z, top, "cdc4b4", paver)
    m.box((x1+x2)/2, y0+.15, z, x2-x1, .3, top-z, "cdc4b4", bottom=False)
    m.box(x2-.15, (y0+.3+y1)/2, z, .3, y1-y0-.3, top-z, "cdc4b4", bottom=False)
    m.box(9.2, -27.6, z, 7.2, 4.9, 4.0, metal("83929a"), bottom=False)
    for x in (7.4, 11.0):
        fan(m, x, -27.6, z+4, 1.45)

    # Louvred intake, condensers and flues seen in both survey flights.
    m.box(2.9, -19.8, top, 2.9, 5.2, 1.1, metal("765b4f"), bottom=False)
    for x, y, w, d, h in ((.6, -12.2, 2.2, 1.6, 1.3), (4.2, -12.4, 1.2, 2.2, 1.4)):
        m.box(x, y, top, w, d, h, white, bottom=False)
    m.box(16.0, -19.9, z, 1.1, 4.6, 1.8, metal("55897a"), bottom=False)
    m.box(11.0, -32.0, z, 4.3, 1.4, 1.6, metal("4b5559"), bottom=False)
    for y, d in ((-9.6, 2.2), (-15.3, 3.4), (-22.1, 1.3)):
        m.box(-5.5, y, z, 1.3, d, 1.35, steel, bottom=False)
    for x, y in ((7.0, -7), (7.0, -11.8), (8.6, -18.7)):
        m.column(x, y, top, .42, .9, white, 8 if m.detail else 5)
    antenna(m, 4.0, -2.0, top, 48.1)
    antenna(m, -.2, -22.6, top, 47.4)
    for i in range(4 if m.detail else 1):
        m.box(-.2, -26.4+i*1.15, top, .8, .7, 1.7, white, bottom=False)
    for x in (.2, 2.4):
        m.beam((x, -32, z), (x, -32, z+4.2), .08, steel, 4)
        m.box(x, -32.25, z+2.6, .35, .25, 1.6, white)
    if m.detail:
        m.beam((1.1, -30.4, top+.25), (1.1, -10.8, top+.25), .13, steel, 4)
        m.beam((1.1, -10.8, top+.25), (4.3, -10.8, top+.25), .13, steel, 4)
        m.beam((4.3, -10.8, top+.25), (4.3, -3, top+.25), .13, steel, 4)
        for x, y in ((-10, -36.5), (13, -35.7), (-10.4, 0)):
            m.column(x, y, z, .35, .6, white, 8)
        for y in (-29, -25, -21, -17):
            m.box(x0-.03, y, z+.8, .06, 1.7, 1.9, metal("8b8579"))
    m.beam((-13.4, -20.3, z), (-13.4, -20.3, z+6), .09, white, 5)


def build(m):
    # Glass faces on the streets, plain masonry at the rear and party lines.
    a, b = (W+DEEP, N), (W+DEEP, S+DEEP)
    c = (E, S+DEEP)
    for p, q in ((a, b), (b, c)):
        m.quad((*p, BASE), (*q, BASE), (*q, ROOF), (*p, ROOF), pane)
    rear = [(E, S), (E, NOTCH), (COURT, NOTCH), (COURT, N), (W, N)]
    for p, q in zip(rear, rear[1:]):
        m.quad((*p, -1), (*q, -1), (*q, ROOF), (*p, ROOF), buff)
    # 1125 stands a little farther toward 17th Street. Close its clipped end.
    m.box(-16.45, 9.02, -1, 1.4, .3, 40.05, "cbc5c0")

    street(m, (W, N), (W, S), 17, 0)
    street(m, (W, S), (E, S), 12, 1)
    court(m, (E, NOTCH), (COURT, NOTCH), 3, 2)
    court(m, (COURT, NOTCH), (COURT, N), 7, 3)

    # Arcade soffit and the glazed wall behind it.
    r = 1.8
    m.quad((W, N, BASE-.42), (W+r, N, BASE-.42), (W+r, S+r, BASE-.42), (W, S, BASE-.42), "a59b8b")
    m.quad((W, S, BASE-.42), (W+r, S+r, BASE-.42), (E, S+r, BASE-.42), (E, S, BASE-.42), "a59b8b")
    for p, q in (((W+r, N), (W+r, S+r)), ((W+r, S+r), (E, S+r))):
        m.quad((*p, -1), (*q, -1), (*q, BASE), (*p, BASE), "4c4843")
    shops(m, (W, N), (W, S), 17, 0)
    shops(m, (W, S), (E, S), 12, 1)
    m.light(-14.5, -24.1, 3, 6, "ffcf96")
    m.light(6, -42, 3, 6, "ffcf96")
    roof(m)
