"""Delta Center, a square arena set diagonally across its Salt Lake City block.

Local +X faces the northeast entrance plaza and +Y faces northwest. Plan and
roof levels come from the 2013 USGS point survey. The entrance canopy (2017),
solar fields and all facade divisions are later or finer than that survey and
are estimates.
"""
from art import glass, window, warm, metal, rectangle, display

PLACE = dict(name="Delta Center", group="arena", at=[-111.90110888, 40.7682547],
             angle=45, view=[8, 0, 15, 17.15, 46, -158], anchor=[0, 0, 41], detail=52,
             replace=[])

CONCRETE = "b9afa2"
SEAM = "a0978b"
BASE = "958d83"
COPING = "d3cdc3"
MEMBRANE = "e4e5e2"
SOLAR = "33445c"
SOLAR_LINE = "71829a"
GLASS = glass("4c8795")
DARK = glass("2f4b58")
MULLION = metal("b9c7c9")
LOUVER = "777570"
WHITE = "eceded"
STEEL = metal("9da7ad")

FOOT = -7.0                       # below the sunken southwest dock floor
PLAZA = 3.5                       # survey grade at three entrance sides
W, E, S, N = -59.4, 60.8, -54.4, 52.9      # main block
TOP, EAVE, RIDGE = 37.0, 34.85, 36.85
WING, WING_ROOF = 33.3, 32.0


def facing(m, side):
    """Outer face of each projecting wing, left to right from outside."""
    return m.wall(*{"ne": ((69.9, -33.8), (69.9, 32.5)),
                    "nw": ((38.6, 62.4), (-37.9, 62.4)),
                    "sw": ((-68.7, 32.5), (-68.7, -33.8)),
                    "se": ((-37.4, -63.6), (39, -63.6))}[side])


def glazing(w, s, z, wide, high, seed, rows, bay=2.25):
    """One recessed ribbon. The occupied bays match at both scales."""
    m = w.model
    w.panel(s, z, wide, high, GLASS, .05)
    n = max(2, round(wide/bay))
    step, rise = wide/n, high/rows
    for r in range(rows):
        for i in range(n):
            key = (i*37+r*53+seed*29+(i*i*7) % 31) % 23
            if key < 3:
                w.panel(s-wide/2+(i+.5)*step, z+r*rise+.16, step-.3, rise-.32,
                        window("5b919c" if key else "659aa2"), .1)
    if not m.detail:
        return
    for r in range(rows+1):
        w.box(s, z+r*rise-.07, wide, .22, .14, MULLION, .1)
    for i in range(0, n+1, 2):
        w.panel(s-wide/2+i*step, z, .12, high, MULLION, .13)


def panels(w, z0, z1):
    """Joints between the large precast wall panels."""
    if not w.model.detail:
        return
    n = max(1, round(w.length/4.6))
    for i in range(1, n):
        w.panel(i*w.length/n, z0, .09, z1-z0, SEAM, .025)
    k = max(1, round((z1-z0)/3))
    for i in range(1, k):
        w.panel(w.length/2, z0+i*(z1-z0)/k, w.length, .09, SEAM, .03)


def wing(m, side, seed):
    w = facing(m, side)
    depth = {"ne": 69.9-E, "nw": 62.4-N, "sw": W+68.7, "se": S+63.6}[side]
    a, b = w.a, w.b
    c, d = w.xy(w.length, -depth), w.xy(0, -depth)
    faces = [m.wall(d, a), w, m.wall(b, c)]
    for f in faces:
        m.quad(f.pt(0, FOOT), f.pt(f.length, FOOT), f.pt(f.length, WING),
               f.pt(0, WING), CONCRETE)
        panels(f, 5 if side != "sw" else 9.5, WING-.3)
    # Roof set inside a parapet. The highest point is at the wing's centre.
    t, L = .65, w.length
    i0, i1 = t, L-t
    mid = L/2
    for s0, s1, z0, z1 in ((i0, mid, 31.35, 32.7), (mid, i1, 32.7, 31.35)):
        m.quad(w.pt(s0, z0, -t), w.pt(s1, z1, -t),
               w.pt(s1, z1, -depth), w.pt(s0, z0, -depth), MEMBRANE)
    outer = [d, a, b, c]
    inner = [w.xy(i0, -depth), w.xy(i0, -t), w.xy(i1, -t), w.xy(i1, -depth)]
    for j in range(3):
        o0, o1, p0, p1 = outer[j], outer[j+1], inner[j], inner[j+1]
        m.quad((*o0, WING), (*o1, WING), (*p1, WING), (*p0, WING), COPING)
        m.quad((*p1, 31.2), (*p0, 31.2), (*p0, WING), (*p1, WING), COPING)

    # Three divisions, held apart by broad solid piers.
    small = 11.2
    centre = L-2*small-2*1.7-2*1.6
    slots = [(1.6+small/2, small), (L/2, centre), (L-1.6-small/2, small)]
    for k, (s, wide) in enumerate(slots):
        glazing(w, s, 23.4, wide, 3.1, seed+k, 2)
        if side != "sw":
            low = 15.2 if side == "ne" else 12.5
            glazing(w, s, low, wide, 21.7-low, seed+4+k, 4 if side == "ne" else 6)
    for f, q in ((faces[0], 9), (faces[2], 11)):
        glazing(f, f.length/2, 23.4, f.length-2.6, 3.1, seed+q, 2)
        if side != "sw":
            glazing(f, f.length/2, 12.5, f.length-2.6, 9.2, seed+q+1, 6)
    for s in (L/2-centre/2+4.7, L/2+centre/2-4.7):
        w.panel(s, 28, 7.6, 3.7, LOUVER, .08)
        if m.detail:
            for i in range(8):
                w.box(s, 28.12+i*.46, 7.6, .16, .12, SEAM, .11)
    return w


def corners(m):
    """Glazed corners of the main block, visible either side of each wing."""
    parts = [((E, S), (E, -33.8)), ((E, 32.5), (E, N)),
             ((E, N), (38.6, N)), ((-37.9, N), (W, N)),
             ((W, N), (W, 32.5)), ((W, -33.8), (W, S)),
             ((W, S), (-37.4, S)), ((39, S), (E, S))]
    for k, (a, b) in enumerate(parts):
        w = m.wall(a, b)
        panels(w, 24, TOP-.4)
        s, wide = w.length/2, w.length-1.8
        glazing(w, s, 20.7, wide, 2.9, 31+k, 2)
        if k in (4, 5):               # the service side is mostly solid
            glazing(w, s, 15.9, wide, 2.9, 41+k, 2)
        else:
            glazing(w, s, 5.1, wide, 14.1, 41+k, 8)


def roof(m):
    t = .75
    outer = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (W+t, N-t)]
    m.sides(outer, FOOT, outer, TOP, CONCRETE)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*outer[i], TOP), (*outer[j], TOP), (*inner[j], TOP), (*inner[i], TOP), COPING)
        m.quad((*inner[j], EAVE-.1), (*inner[i], EAVE-.1), (*inner[i], TOP), (*inner[j], TOP), COPING)
    for y0, y1, z0, z1 in ((S+t, 0, EAVE, RIDGE), (0, N-t, RIDGE, EAVE)):
        m.quad((W+t, y0, z0), (E-t, y0, z0), (E-t, y1, z1), (W+t, y1, z1), MEMBRANE)

    def deck(y):
        return RIDGE-(RIDGE-EAVE)*(y/(S+t) if y < 0 else y/(N-t))

    def field(x0, x1, y0, y1):
        a, b = sorted((y0, y1))
        za, zb = deck(a)+.3, deck(b)+.3
        ring = [(x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb)]
        m.quad(*ring, SOLAR)
        for p, q in zip(ring, ring[1:]+ring[:1]):
            m.quad((*p[:2], p[2]-.26), (*q[:2], q[2]-.26), q, p, SOLAR)
        if m.detail:
            n = round((x1-x0)/2.05)
            for i in range(1, n):
                x = x0+(x1-x0)*i/n
                m.quad((x-.055, a, za+.03), (x+.055, a, za+.03),
                       (x+.055, b, zb+.03), (x-.055, b, zb+.03), SOLAR_LINE)
    for side in (-1, 1):
        edge = 47.5 if side > 0 else 49
        field(20.5, 55.5, side*6.2, side*edge)
        field(-54, -19, side*6.2, side*edge)
        field(1.9, 17.3, side*22, side*(edge-2))
        field(-15.8, -.5, side*22, side*(edge-2))

    # Penthouse and mast heights are direct survey returns.
    ring = [(-6.4, -6.5), (8.3, -6.5), (8.3, 5.4), (-6.4, 5.4)]
    m.prism(ring, 34.6, 40.1, COPING, cap=False)
    m.cap(ring, 40.1, MEMBRANE)
    if m.detail:
        for w in m.walls(ring):
            w.panel(w.length/2, 37.7, w.length-2, 1.5, LOUVER, .06)
    m.column(6.6, -5.9, 40.1, .13, 5, STEEL, 5)

    # Receiving dishes at the southwest parapet, grouped as in the survey.
    for x, y, top, r in ((-59.9, -.5, 39.8, 1.0), (-59.5, -4.7, 39.2, 1.25)):
        m.column(x+.5, y, 35, .14, top-r-35, STEEL, 6)
        m.beam((x+.45, y, top-r), (x-.1, y, top-r), .2, WHITE, 12, r2=r)
        m.beam((x-.1, y, top-r), (x+.12, y, top-r), r, WHITE, 12, r2=.12)


def doors(w, s, z, count, wide, high):
    for i in range(count):
        w.panel(s+(i-(count-1)/2)*wide, z, wide-.35, high,
                warm("a9a28e") if i % 3 == 1 else DARK, .1)


def atrium(m):
    """Broad thin canopy and glass lobby, sized from the published floor area."""
    x0, x1, y0, y1, top = 69.9, 97.2, -33.8, 32.5, 14.2
    mid = (y0+y1)/2
    root, lip = 2.7, 1.05
    # Tapered slab, level roof and soffit rising to its fine outer edge.
    m.quad((x0, y0, top), (x1, y0, top), (x1, y1, top), (x0, y1, top), WHITE)
    m.quad((x0, y1, top-root), (x1, y1, top-lip), (x1, y0, top-lip), (x0, y0, top-root), "c5c9c8")
    m.quad((x1, y0, top-lip), (x1, y1, top-lip), (x1, y1, top), (x1, y0, top), metal("d5dadb"))
    m.quad((x0, y0, top-root), (x1, y0, top-lip), (x1, y0, top), (x0, y0, top), metal("d5dadb"))
    m.quad((x1, y1, top-lip), (x0, y1, top-root), (x0, y1, top), (x1, y1, top), metal("d5dadb"))
    fx, half = 91.8, 24
    ring = [(x0, mid-half), (fx, mid-half), (fx, mid+half), (x0, mid+half)]
    lid = lambda x: top-root+(root-lip)*(x-x0)/(x1-x0)-.02
    for k in range(3):
        w = m.wall(ring[k], ring[k+1])
        za, zb = lid(ring[k][0]), lid(ring[k+1][0])
        m.quad(w.pt(0, FOOT+6), w.pt(w.length, FOOT+6), w.pt(w.length, zb), w.pt(0, za), GLASS)
        n = round(w.length/3)
        for i in range(n):
            if (i*7+k*5) % 11 in (1, 6):
                w.panel((i+.5)*w.length/n, 7.1, w.length/n-.4, 2.1, window("6d9c9f"), .06)
        if m.detail:
            for i in range(n+1):
                s = i*w.length/n
                w.box(min(max(s, .1), w.length-.1), 2.5, .15, .22, lid(w.xy(s)[0])-2.5, MULLION, .06)
            for z in (6.8, 9.4):
                w.box(w.length/2, z, w.length, .2, .14, MULLION, .08)
    front = m.wall(ring[1], ring[2])
    # Entrance portal and the reported 75 by 10 foot board. It stays blank.
    front.box(half, 2.6, 27, 1.5, 4.5, STEEL, .5)
    front.panel(half, 3.4, 25.4, 3.1, DARK, 1.28)
    m2 = m.wall(front.xy(0, 1.2), front.xy(front.length, 1.2))
    doors(m2, half, 3.5, 12, 2.1, 2.7)
    front.box(half, 7.35, 22.9, .5, 3.05, "28343f", .9)
    front.panel(half, 7.5, 22.5, 2.75, display("27415f"), 1.2)
    for y in (mid-29, mid+29):
        for x in (77.5, 93):
            m.column(x, y, 1.5, .62, lid(x)-1.5, BASE, 12 if m.detail else 7, cap=False)
    for y in (mid-19, mid, mid+19):
        m.light(95.2, y, 5.2, 5.5, "ffd5a0")


def side_entry(m, w):
    """Smaller entry under a square porch in the middle of a side front."""
    s = w.length/2
    w.panel(s, PLAZA-1.5, w.length-4, 8.2, BASE, .04)
    for q in (s-24, s+24):
        w.panel(q, PLAZA, 17, 5.6, DARK, .08)
        for i in range(5):
            if i in (1, 3):
                w.panel(q-6.8+i*3.4, PLAZA+.1, 2.7, 2.6, warm("a9a28e"), .12)
        if m.detail:
            for i in range(6):
                w.panel(q-8.5+i*3.4, PLAZA, .16, 5.6, MULLION, .14)
            w.panel(q, PLAZA+2.9, 17, .16, MULLION, .15)
    w.panel(s, PLAZA, 19, 6.1, DARK, .08)
    doors(w, s, PLAZA+.05, 8, 2.2, 2.7)
    w.box(s, 9.8, 22, 8, 1.7, CONCRETE, 4.05, top=MEMBRANE)
    for q in (s-9.6, s+9.6):
        m.column(*w.xy(q, 7.1), 1.4, .55, 8.4, BASE, 12 if m.detail else 7, cap=False)
    for q in (s-24, s, s+24):
        m.light(*w.xy(q, 5 if q == s else 1.5), 5, 4, "ffcf96")


def dock(m):
    """Low service terrace above the truck court on the southwest."""
    ring = [(-79.8, -33.8), (-68.7, -33.8), (-68.7, 32.5), (-79.8, 32.5)]
    m.prism(ring, FOOT, 9.4, CONCRETE, cap="c9c6bf")
    w = m.wall(ring[3], ring[0])
    for i in range(7):
        w.panel(6.5+i*8.9, -6, 5.2, 5.4, "666b6d", .06)
        if m.detail:
            for j in range(1, 6):
                w.panel(6.5+i*8.9, -6+j*.9, 5.2, .07, "8b9091", .09)
    w.box(w.length/2, .4, w.length-2, 1.5, .45, STEEL, .75)
    if m.detail:
        panels(w, 1.4, 9.2)
    for s in (15, 33, 51):
        m.light(*w.xy(s, 1.6), -2, 5, "ffcf96")


def build(m):
    roof(m)
    corners(m)
    for k, side in enumerate(("ne", "nw", "sw", "se")):
        w = wing(m, side, 3+k*13)
        if side in ("nw", "se"):
            side_entry(m, w)
    atrium(m)
    dock(m)
