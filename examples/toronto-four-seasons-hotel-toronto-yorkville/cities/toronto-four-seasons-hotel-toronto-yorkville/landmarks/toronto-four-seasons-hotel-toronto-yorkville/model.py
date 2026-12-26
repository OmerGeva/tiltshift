"""Four Seasons Hotel Toronto. A slim glass slab with finned fronts and corner
balconies, on a wider hotel block, a dark slate base and an eight-storey podium.
Local +Y runs up Bay Street from Yorkville Avenue."""
from art import ashlar, clear_glass, glass, lit, metal, warm, window

PLACE = dict(name="Four Seasons Hotel Toronto", at=[-79.38985008, 43.67172395], angle=15.747,
             group="tower", detail=60, view=[2, 6, 92, 16.95, 58, -46], anchor=[0, 0, 208],
             replace=[[(-18.1, -17.3), (17.05, -17.3), (17.05, 18.4), (29.6, 18.4),
                       (29.6, 48.2), (-19.6, 48.2), (-19.6, 12.8), (-18.1, 12.8)]],
             lot=dict(ground=[(-19.3, -18.7), (18.0, -18.7), (18.0, 17.4),
                              (30.2, 17.4), (30.2, 49.3), (-20.8, 49.3),
                              (-20.8, 11.7), (-19.3, 11.7)], surface="plaza"))

# Surveyed planes, metres above grade
PODIUM, SHOULDER, STRIP, SCREEN, PEAK = 36.9, 79.6, 196.7, 200.8, 206.9
# Estimated levels
BASE, SOFFIT, ROOF, PLANT = 13.2, 75.6, 196.4, 203.9
LOW, HIGH = (SOFFIT-BASE)/18, (ROOF-SHOULDER)/34

GLASS, FINNED, DEEP = glass("73919a"), glass("66838b"), glass("2a383e")
DRAPE = glass("a5b9ba")
ROOM, LAMP = warm("7d8c90"), window("84969b")
BLADE = glass("8da2a8")
BAND, FIN, FRAME, STEEL = metal("9db0b7"), metal("a9bcc2"), metal("3c474c"), metal("b7bcbd")
SLATE, SLATE_CAP = ashlar("484d52"), ashlar("5d6367")
SLAB, RAIL = "b9bdbb", clear_glass("a9cbd0")
GRAVEL, PALE, MACHINE = "8f8579", "d2cfc7", metal("9a9f9f")


def noise(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k) & 1023))*16777619) & 0xffffffff
    return ((n ^ (n >> 13))*1274126177 & 0xffffffff) >> 16


def floors(low, high):
    """Room storeys. The deep plant floor under the shoulder is skipped."""
    for k in range(18):
        yield k, BASE+k*LOW, LOW
    for k in range(34):
        yield k+19, SHOULDER+k*HIGH, HIGH


def facade(m, a, b, low, high, bays, tag, fins=False, vents=True):
    """One curtain wall. Occupied rooms are identical at both detail levels."""
    w = m.wall(a, b)
    step, mid = w.length/bays, w.length/2
    for k, z, h in floors(low, high):
        if z < low-.1 or z+h > high+.1:
            continue
        w.panel(mid, z, w.length, .42, BAND if not fins else FRAME, .09)
        for j in range(bays):
            s, r = step*(j+.5), noise(k, j, tag) % 100
            if r < 13:
                w.panel(s, z+.5, step*.86, h-.62, ROOM if r % 3 else LAMP, .07)
            elif m.detail and r < 42:
                w.panel(s+step*(.2 if r % 2 else -.2), z+.5, step*.42, h-.62, DRAPE, .07)
            if m.detail and vents and (j*3+tag) % 4 == 1:
                w.panel(s+step*.22, z+.55, step*.4, .5, FRAME, .11)
    if fins:
        n = bays*2 if m.detail else bays
        for i in range(n+1):
            s = .08+(w.length-.16)*i/n
            q0, p0, p1, q1 = w.xy(s-.08), w.xy(s-.08, .45), w.xy(s+.08, .45), w.xy(s+.08)
            for u, v in ((q0, p0), (p0, p1), (p1, q1)):
                m.quad((*u, low), (*v, low), (*v, high), (*u, high), BLADE)
    elif m.detail:
        n = bays*2
        for i in range(n+1):
            w.panel(.06+(w.length-.12)*i/n, low, .11, high-low, FRAME, .13)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def balconies(m, x0, x1, wall, out):
    """Open corner loggias. Slabs stop just inside the tall end screens."""
    y0, y1 = sorted((wall, wall+out))
    a, b = ((x0, wall), (x1, wall)) if out < 0 else ((x1, wall), (x0, wall))
    back = m.wall(a, b)
    back.panel(back.length/2, SHOULDER, back.length, ROOF-SHOULDER, DEEP, .05)
    edge = m.wall((a[0], wall+out), (b[0], wall+out))
    for k in range(1, 34):
        z = SHOULDER+k*HIGH
        m.box((x0+x1)/2, (y0+y1)/2, z-.24, x1-x0, y1-y0, .24, SLAB, bottom=m.detail)
        if noise(k, x0, out*10) % 100 < 13:
            back.panel(back.length*.5, z+.25, back.length*.6, 2.6, ROOM, .1)
        if m.detail:
            edge.panel(edge.length/2, z+.05, edge.length, 1.0, RAIL, -.04)
            edge.panel(edge.length/2, z+1.05, edge.length, .08, STEEL, -.03)


def shaft(m):
    # Main slab, with finned fronts standing forward to north and south
    m.prism(rect(-15.2, -13.4, 15.2, 13.4), SHOULDER, ROOF, GLASS, cap=GRAVEL)
    facade(m, (15.2, -13.4), (15.2, 13.4), SHOULDER, ROOF, 7, 1)
    facade(m, (-15.2, 13.4), (-15.2, -13.4), SHOULDER, ROOF, 7, 2)
    m.prism(rect(-10.2, -17.3, 9.9, -13.4), BASE, STRIP, FINNED, cap=PALE)
    facade(m, (-10.2, -17.3), (9.9, -17.3), BASE, STRIP, 7, 3, True, False)
    m.prism(rect(-11.2, 13.4, 10.35, 17.6), SHOULDER, STRIP, FINNED, cap=PALE)
    facade(m, (10.35, 17.6), (-11.2, 17.6), SHOULDER, STRIP, 7, 4, True, False)
    for x0, x1, wall, out in ((9.9, 15.05, -13.4, -2.3), (-15.05, -10.2, -13.4, -2.3),
                              (10.35, 15.05, 13.4, 2.3), (-15.05, -11.2, 13.4, 2.3)):
        balconies(m, x0, x1, wall, out)


def hotel(m):
    """Wider hotel floors. Four corner bays stop beneath thin terrace slabs."""
    m.prism(rect(-18.0, -12.2, 17.05, 12.8), BASE, SHOULDER, GLASS, cap=PALE)
    facade(m, (17.05, -12.2), (17.05, 12.8), BASE, SOFFIT, 6, 5)
    facade(m, (-18.0, 12.8), (-18.0, -12.2), BASE, SOFFIT, 6, 6)
    for a, b in (((17.05, -12.2), (17.05, 12.8)), ((-18.0, 12.8), (-18.0, -12.2))):
        w = m.wall(a, b)
        w.panel(w.length/2, SOFFIT+.5, w.length-2.4, 1.1, DEEP, .08)
        w.panel(w.length/2, SOFFIT, w.length, .4, BAND, .09)
    m.prism(rect(-11.1, 12.8, 10.3, 23.0), PODIUM-1, SHOULDER, FINNED, cap=PALE)
    facade(m, (10.3, 23.0), (-11.1, 23.0), PODIUM, SHOULDER, 7, 7, True, False)
    for n, (x0, y0, x1, y1) in enumerate(((-16.9, -16.9, -10.2, -12.2), (9.9, -16.8, 16.3, -12.2),
                                          (10.3, 12.8, 15.9, 22.3), (-17.0, 12.8, -11.1, 22.3))):
        north, east = n > 1, n in (1, 2)
        low = PODIUM-1 if north else BASE
        m.prism(rect(x0, y0, x1, y1), low, SOFFIT, GLASS, cap=PALE)
        inner = rect(x0+(0 if east else 2.2), y0+(0 if north else 1.9),
                     x1-(2.2 if east else 0), y1-(2.2 if north else 0))
        m.prism(inner, SOFFIT, SHOULDER-.7, DEEP, cap=False)
        m.box((x0+x1)/2, (y0+y1)/2, SHOULDER-.7, x1-x0, y1-y0, .7, SLAB)
        front = ((x1, y1), (x0, y1)) if north else ((x0, y0), (x1, y0))
        side = ((x1, y0), (x1, y1)) if east else ((x0, y1), (x0, y0))
        facade(m, *front, PODIUM if north else BASE, SOFFIT, 2, 10+n)
        facade(m, *side, PODIUM if north else BASE, SOFFIT, 3 if north else 2, 14+n)
        if m.detail:
            w = m.wall(*front)
            w.panel(w.length/2, SHOULDER, w.length, 1.05, RAIL, -.1)


def crown(m):
    """Open glass screens around the plant, a lift house and slender flues."""
    ring = rect(-15.2, -13.4, 15.2, 13.4)
    for n, w in enumerate(m.walls(ring)):
        w.box(w.length/2, ROOF, w.length, .1, SCREEN-ROOF, RAIL, -.06)
        w.box(w.length/2, SCREEN-.16, w.length, .2, .16, FIN, -.06)
        count = 14 if m.detail else 2
        for i in range(count+1):
            w.box(.1+(w.length-.2)*i/count, ROOF, .14, .24, SCREEN-ROOF, FIN, -.2)
    m.prism(rect(-7.1, -9.8, 6.5, 11.3), ROOF, PLANT, "b9b8b2", cap=PALE)
    if m.detail:
        m.prism(rect(-6.4, -9.1, 5.8, 10.6), PLANT, PLANT+.04, GRAVEL)
    # Cooling units west and north-east, duct runs east, flues at the south edge
    for x, y, r in ((-11, 7.2, 1.25), (-11, 4, 1.25), (-11, -5, 1.25), (-11, -8.2, 1.25), (10.6, 7.4, 1.9)):
        m.box(x, y, ROOF, 2.4*r, 2.3*r, 2.4, MACHINE)
        if m.detail:
            m.column(x, y, ROOF+2.4, r, .5, STEEL, 14, cap=FRAME)
            for a in (0, 1.05, 2.09):
                m.box(x, y, ROOF+2.92, 1.7*r, .22, .05, STEEL, a, bottom=False)
    m.box(9.4, -2.5, ROOF, 2, 8, 1.8, MACHINE)
    if m.detail:
        m.box(12, .6, ROOF, 1.2, 5, 1.1, STEEL)
        m.box(-10.8, -.5, ROOF, 3.4, 2.6, 2.2, PALE)
    for x in (-.8, .8, 2.4):
        m.column(x, -10.9, ROOF, .36, 7.9, STEEL, 8)
    m.column(-2.6, -9.0, PLANT, .3, PEAK-PLANT, metal("5b4a42"), 8)


def slits(m, w, spots):
    """Scattered narrow openings in the slate. About a third are lit."""
    for i, (s, z, h) in enumerate(spots):
        w.panel(s, z, .46, h, ROOM if i % 3 == 1 else DEEP, .1)
        if m.detail:
            for t in (-.29, .29):
                w.panel(s+t, z-.08, .1, h+.16, STEEL, .12)


def scatter(length, seed, start=2):
    s, i, out = start, 0, []
    while s < length-1.4:
        r = noise(i, seed, 5)
        out.append((s, 1.1+(r % 7)*1.35, 1.5+(r//7 % 3)*.9))
        s += 1.7+(r//21 % 5)*.42
        i += 1
    return out


def glazed(m, w, s0, s1, z0, z1, cols, tag, out=.4):
    """A steel-framed show window, three panes high, with a few glowing rooms."""
    mid, width = (s0+s1)/2, s1-s0
    w.box(mid, z0-.25, width+.5, out, z1-z0+.5, STEEL, out/2)
    w.panel(mid, z0, width, z1-z0, DEEP, out+.04)
    for i in range(cols):
        for j in range(3):
            q, hgt = width/cols, (z1-z0)/3
            bright = noise(i, j, tag) % 5 < 2 and j < 2
            w.panel(s0+q*(i+.5), z0+hgt*j+.07, q-.16, hgt-.14,
                    ROOM if bright else (DRAPE if (i+j) % 3 == 0 else FINNED), out+.08)


def base(m):
    x0, y0, x1, y1 = -18.1, -17.3, 17.05, 12.8
    m.prism(rect(x0, y0, x1, y1), 0, BASE, SLATE, cap=SLATE_CAP)
    south, east, west = m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0))
    for w in (south, east, west):
        w.panel(w.length/2, BASE-.55, w.length, .5, SLATE_CAP, .08)
        w.panel(w.length/2, 0, w.length, .6, DEEP, .06)
    # Corner restaurant glass on Bay and Yorkville, then a tall steel doorway
    glazed(m, south, .15, 11.2, .9, 12, 5, 21)
    glazed(m, west, west.length-4.2, west.length-.15, .9, 12, 1, 22)
    south.box(12.7, 0, 2.3, .9, 8.6, STEEL, .45)
    south.panel(12.7, .1, 1.7, 8.2, DEEP, .94)
    south.panel(12.7, .1, 1.5, 2.7, ROOM, .98)
    south.box(13.2, 3.3, 3.8, 2.0, .22, STEEL, 1.0)
    slits(m, south, scatter(south.length, 31, 15.3))
    glazed(m, west, 13.5, 17.6, .9, 11.2, 2, 23)
    slits(m, west, [q for q in scatter(west.length-5, 32) if not 12.5 < q[0] < 18.6])
    # Forecourt lobby below the open glass canopy
    glazed(m, east, 9.4, 24.4, .3, 8.4, 7, 24, .25)
    slits(m, east, scatter(9.6, 33))
    cy, deep, z = .5, 17.4, 4.5
    m.box(21.8, cy, z, 7.4, deep, .1, clear_glass("8fbcc2"))
    for i in range(11 if m.detail else 3):
        y = cy-deep/2+.15+(deep-.3)*i/(10 if m.detail else 2)
        m.box(21.6, y, z+.1, 8.4, .18, .3, STEEL)
    for y in (cy-7.6, cy, cy+7.6):
        m.box(25.3, y, 0, .3, .3, z, STEEL)
        m.light(22, y, z-.2, 7, "ffc98e")
    m.box(25.6, cy, z, .22, deep, .4, STEEL)
    m.light(-4, -18.4, 3.2, 8, "ffc98e")
    m.light(-14, -18.4, 3.2, 7, "ffc98e")


def podium(m):
    """Ballrooms, spa and pool: slate below, layered glass, then a dark cap."""
    ring = [(15.9, 18.4), (29.6, 18.4), (29.6, 48.2), (-19.6, 48.2), (-19.6, 12.8), (15.9, 12.8)]
    m.prism(ring, 0, BASE-.5, SLATE, cap=SLATE_CAP)
    m.prism(ring, BASE-.5, 31.4, FINNED, cap=False)
    m.prism(ring, 31.4, PODIUM, metal("30383c"), cap=False)
    m.cap(ring, PODIUM-.9, GRAVEL)
    visible = m.walls(ring)
    for n, w in enumerate(visible):
        w.box(w.length/2, PODIUM-.9, w.length-.1, .4, .8, PALE, -.26)
        w.box(w.length/2, PODIUM-.1, w.length, .75, .12, PALE, -.26)
        if n == 4:
            continue
        mid = w.length/2
        w.panel(mid, BASE-.5, w.length, .35, STEEL, .12)
        if n == 0:
            w.panel(mid, BASE-.1, w.length-.6, .22, lit("e8bd83"), .14)
        for k in range(5):
            z = BASE+.4+k*3.6
            w.panel(mid, z, w.length, .3, FRAME, .09)
            for j in range(max(2, round(w.length/4.2))):
                q = w.length/max(2, round(w.length/4.2))
                if noise(k, j, 40+n) % 100 < 12:
                    w.panel(q*(j+.5), z+.45, q*.8, 2.6, ROOM, .07)
            if m.detail:                    # layered bands of paler glass
                for t in range(3):
                    r = noise(k, t, 60+n) % 100
                    width = w.length*(.2+r/300)
                    s = width/2+(w.length-width)*(noise(t, k, 71+n) % 100)/100
                    w.panel(s, z+.7+t*.95, width, .16, DRAPE, .11)
        slits(m, w, scatter(w.length, 50+n)[::1 if m.detail else 2])
    # Service opening on Scollard Street, the long rooflight and small vents
    visible[2].panel(12, .1, 6.2, 4.4, metal("6b7276"), .13)
    z = PODIUM-.9
    m.prism(rect(-4, 34.2, 20, 36.1), z, z+.7, STEEL, cap=glass("a9ccd8"))
    if m.detail:
        for i in range(13):
            m.box(-4+2*i, 35.15, z+.7, .14, 1.9, .1, STEEL, bottom=False)
        for x, y in ((-8, 38), (-5, 27.5), (14, 28.4), (24.5, 26)):
            m.column(x, y, z, .42, .9, STEEL, 8)
    m.box(25, 43.4, z, 3.2, 3.2, 1.2, MACHINE)


def build(m):
    base(m)
    podium(m)
    hotel(m)
    shaft(m)
    crown(m)
