"""Allegiant Stadium · Paradise, Nevada.

Local +Y runs along the long axis toward the glazed north end. Heights are
metres above the ground elevation at the centre of the oval.
"""
from math import cos, sin, radians, degrees, atan2, hypot, sqrt, pi
from art import (
    clear_glass, display, glass, lit, metal, pavers, rectangle, seats, turf, warm,
)

PLACE = dict(name="Allegiant Stadium", at=[-115.183316, 36.090734], angle=-26.06,
             group="attraction", order=1, view=[0, -6, 16, 16.72, 63, -122],
             anchor=[0, 0, 64], detail=170, replace=[])

# Survey: semi-axes of the eave, and of the raised translucent roof within it.
A, B = 126.5, 150
EA, EB = 86, 105
# Survey: median roof heights by fraction of the eave radius, at 0, 15 .. 90
# degrees from the short axis. All four quadrants agree within .3 m.
ROOF = [
    (0, (62.3,)*7),
    (.2, (61.7, 61.7, 61.8, 61.7, 61.5, 61.4, 61.5)),
    (.4, (60.8, 60.7, 60.4, 60.2, 59.9, 59.6, 59.5)),
    (.55, (59.5, 59.2, 58.8, 58.4, 57.8, 57.4, 57.2)),
    (.665, (58.2, 57.7, 57.2, 56.5, 55.8, 55.0, 54.7)),
    (.71, (56.7, 56.4, 55.7, 54.8, 54.0, 53.7, 53.5)),
    (.78, (56.2, 55.9, 55.0, 53.8, 52.6, 51.7, 51.3)),
    (.86, (55.5, 55.1, 54.1, 52.7, 51.2, 50.0, 49.6)),
    (.93, (54.9, 54.5, 53.3, 51.6, 49.8, 48.6, 48.1)),
    (.985, (54.6, 54.1, 52.8, 50.9, 48.9, 47.5, 47.0)),
]
BLACK = metal("23272d")
DARK = metal("30363d")
PANE = glass("1d2d3b")
WHITE = lit("f3f6ff")


def quarter(row, a):
    a = abs((a+90) % 180-90)/15
    i = min(5, int(a))
    return row[i]+(row[i+1]-row[i])*(a-i)


def roof(r, a, rows=ROOF):
    for (p, low), (q, high) in zip(rows, rows[1:]):
        if r <= q or q == rows[-1][0]:
            t = (r-p)/(q-p)
            return quarter(low, a)*(1-t)+quarter(high, a)*t


def membrane(u, v):
    """The translucent roof keeps its own slope out to its raised rim."""
    return roof(hypot(u/A, v/B), degrees(atan2(v/B, u/A)), ROOF[:5])


def eave(a):
    return roof(.985, a)-1.5


def skin(a, s, out=0):
    """A point on the outward-leaning wall. s runs from grade to the eave."""
    r = .937+.061*max(s, 0)**.85
    c, d = cos(radians(a)), sin(radians(a))
    n = hypot(c/A, d/B)
    return (A*r*c+out*c/A/n, B*r*d+out*d/B/n, s*eave(a))


def ease(t):
    t = min(1, max(0, t))
    return t*t*(3-2*t)


def lens(center, flat, half, low, high):
    """Top edge of a sweeping window: level in the middle, then curving down."""
    return lambda a: low+(high-low)*(1-ease((abs(a-center)-flat)/(half-flat)))


def patch(m, a, b, low, high, tint, n, rows=2, out=.18):
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        l0, l1, h0, h1 = low(p), low(q), high(p), high(q)
        for j in range(rows):
            s, t = j/rows, (j+1)/rows
            m.quad(skin(p, l0+(h0-l0)*s, out), skin(q, l1+(h1-l1)*s, out),
                   skin(q, l1+(h1-l1)*t, out), skin(p, l0+(h0-l0)*t, out), tint)


def ribbon(m, a, b, path, n, width=.95, out=.5):
    """One continuous line of light, square to the slope of its path."""
    def side(x, sign):
        e = .15
        run = 2*e*pi/180*135
        rise = (path(x+e)-path(x-e))*50
        k = hypot(run, rise)
        ds, da = run/k*width/2/50, -rise/k*width/2/135*180/pi
        return skin(x+sign*da, path(x)+sign*ds, out)
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        m.quad(side(p, -1), side(q, -1), side(q, 1), side(p, 1), WHITE)


LANAI = (52, 128)
SILL = .275
north = lens(90, 27, 38, SILL, .815)


def shell(m):
    n = 120 if m.detail else 60
    step = 360/n
    for i in range(n):
        a, b = i*step, (i+1)*step
        opening = LANAI[0] <= a and b <= LANAI[1]
        spans = [(-.03, .2), (.2, .5), (.5, .8), (.8, 1)]
        if opening:
            spans = [(-.03, SILL), None, (.9, 1)]
        for span in spans:
            if span is None:
                m.quad(skin(a, north(a)), skin(b, north(b)), skin(b, .9), skin(a, .9), BLACK)
                continue
            s, t = span
            m.quad(skin(a, s), skin(b, s), skin(b, t), skin(a, t), BLACK)
        # Rounded eave, then the opaque outer roof.
        def top(x, r, dz=0):
            c, d = cos(radians(x)), sin(radians(x))
            return (A*r*c, B*r*d, roof(r, x)+dz)
        m.quad(skin(a, 1), skin(b, 1), top(b, .985), top(a, .985), DARK)
        rings = [.985, .86, .71, .68] if m.detail else [.985, .8, .68]
        for r, q in zip(rings, rings[1:]):
            m.quad(top(a, r), top(b, r), top(b, q), top(a, q),
                   metal("474e56") if (i//(n//60)) % 2 else metal("4a5159"))
        # Raised rim around the membrane.
        def rim(x, k, z):
            u, v = EA*k*cos(radians(x)), EB*k*sin(radians(x))
            return (u, v, membrane(u, v)+z)
        m.quad(rim(a, 1.012, -1.5), rim(b, 1.012, -1.5), rim(b, 1, .4), rim(a, 1, .4),
               metal("9aa4ad"))
        if m.detail:
            m.quad(rim(a, 1, .4), rim(b, 1, .4), rim(b, .97, .4), rim(a, .97, .4),
                   metal("aab4bc"))


def translucent_roof(m):
    """Air-filled ribs run the length of the roof, crossed by two seams."""
    pitch = 4.6
    lines = []
    if m.detail:
        x = .1-19*pitch
        while x < EA:
            for k, z in ((-.5, -.28), (0, .3)):
                u = x+k*pitch
                if abs(u) < EA-.4:
                    lines.append((u, z))
            x += pitch
        lines = [(-EA+.05, 0)]+lines+[(EA-.05, 0)]
        n = 12
    else:
        lines = [(-EA*cos(pi*i/12), 0) for i in range(13)]
        n = 8
    def point(line, j):
        u, z = line
        v = EB*sqrt(max(0, 1-(u/EA)**2))*sin(pi*(j/n-.5))
        return (u, v, membrane(u, v)+(z if 0 < j < n else 0))
    for i, (a, b) in enumerate(zip(lines, lines[1:])):
        tint = metal("d3dee4" if i % 2 else "c3d0d8") if m.detail else metal("cbd7de")
        for j in range(n):
            m.quad(point(a, j), point(b, j), point(b, j+1), point(a, j+1), tint)
    # The two cross seams, 39 m either side of the middle in the survey.
    for v in (-39, 39):
        w = EA*sqrt(1-(v/EB)**2)
        k = 16 if m.detail else 6
        for j in range(k):
            a, b = -w+2*w*j/k, -w+2*w*(j+1)/k
            m.quad((a, v-.45, membrane(a, v)+.42), (b, v-.45, membrane(b, v)+.42),
                   (b, v+.45, membrane(b, v)+.42), (a, v+.45, membrane(a, v)+.42),
                   metal("83919b"))


def windows(m):
    f = 1 if m.detail else .5
    n = lambda k: max(4, int(k*f))
    base = lambda a: .2
    # The freeway side carries the big screen. The west side is estimated to match.
    for c in (0, 180):
        outer = lens(c, 17, 37, .2, .865)
        patch(m, c-37, c+37, base, outer, PANE, n(30), 3 if m.detail else 2)
        ribbon(m, c-37, c+37, outer, n(44))
        inner = lens(c, 10, 28, .27, .69)
        low = lambda a, c=c: .27-.045*(1-ease((abs(a-c)-20)/8))
        patch(m, c-28, c+28, low, inner,
              display("5a5f86") if c == 0 else glass("2b3c49"), n(24), 2, .5)
        ribbon(m, c-28, c+28, inner, n(32), .8, .75)
        if c == 0:
            ribbon(m, c-28, c+28, low, n(20), .8, .75)
    south = lens(270, 20, 38, .24, .8)
    patch(m, 232, 308, lambda a: .24, south, PANE, n(28), 2)
    ribbon(m, 232, 308, south, n(40))
    # Pale ribbed screens fill the inverted triangles beside the north windows.
    for c in (43.5, 136.5):
        low = lambda a, c=c: .42+.31*ease(abs(a-c)/9.5)
        high = lambda a, c=c: .765-.03*abs(a-c)/9.5
        patch(m, c-9.5, c+9.5, low, high, metal("89929a"), n(14), 1, .3)
        ribbon(m, c-9.5, c+9.5, low, n(18), .6, .55)
        ribbon(m, c-9.5, c+9.5, high, n(8), .6, .55)
        if m.detail:
            for i in range(1, 24):
                a = c-9.5+19*i/24
                if high(a)-low(a) > .03:
                    m.wire(skin(a, low(a)+.01, .42), skin(a, high(a)-.01, .42), .11, "48515a")
    # High accents on the two solid southern corners.
    for c in (318, 222):
        ribbon(m, c-10, c+10, lambda a: .9, n(8), .6)
    # The ground-level concourse glows between dark fins.
    ribbon(m, 0, 360, lambda a: .185+.035*ease((abs(a-90)-20)/14)-.035, 90 if m.detail else 48, .8)
    patch(m, 0, 360, lambda a: .012, lambda a: .125, glass("26323c"), 96 if m.detail else 48, 1)
    for i in range(180):
        a = i*2+1
        entry = 64 < a < 116
        if (i*37+i//5*11) % 7 in ((0, 1, 3, 5) if entry else (1,)):
            low = .1 if 200 < a < 340 else .03 if entry else .065
            patch(m, a-.42, a+.42, lambda x: low, lambda x: .118,
                  warm("6f675c"), 1, 1, .32)


def lanai(m):
    """Four tall moving leaves between fixed corner panes."""
    a, b = LANAI
    patch(m, a, b, lambda x: SILL, north, clear_glass("3f6178"), 38 if m.detail else 19,
          1, -.4)
    ribbon(m, a-1, b+1, lens(90, 27.3, 39.2, SILL-.02, .845), 52 if m.detail else 26)
    ribbon(m, a, b, lambda x: SILL-.035, 24 if m.detail else 12, .6)
    for x in (62, 73.5, 84.5, 95.5, 106.5, 118):
        # Broad black posts divide the leaves.
        patch(m, x-.55, x+.55, lambda q: SILL, north, BLACK, 1, 1, .25)
    if not m.detail:
        return
    for i in range(1, 34):
        x = a+(b-a)*i/34
        if north(x)-SILL > .04:
            m.wire(skin(x, SILL, -.1), skin(x, north(x), -.1), .08, "202b33")
    for s in (.37, .46, .55, .64, .73):
        run = [a+(b-a)*i/38 for i in range(39)]
        for p, q in zip(run, run[1:]):
            if north(p) > s and north(q) > s:
                m.wire(skin(p, s, -.1), skin(q, s, -.1), .09, "202b33")


def bowl(m):
    """Field and tiers behind the north glass. Levels here are estimates."""
    def edge(r, a, h):
        return (A*r*cos(radians(a)), B*r*sin(radians(a)), h)
    z = 5.4
    m.cap([edge(.92, 15*i, z-.25)[:2] for i in range(24)], z-.25, "73797d")
    stripes = 12 if m.detail else 1
    for i in range(stripes):
        d = 112/stripes
        m.cap(rectangle(0, -56+d*(i+.5), 66, d), z,
              turf("4f8a4a" if i % 2 else "5a9651"))
    if m.detail:
        for i in range(21):
            m.cap(rectangle(0, -45.7+4.572*i, 48.8, .3), z+.1, "eef3e8")
    n = 32 if m.detail else 16
    tiers = [(.45, .8, 7, 12, "6a727a"), (.62, .75, 19.5, 28, "7b838b"),
             (.72, .905, 31, 45, "4b5158")]
    for j, (r, q, low, high, tint) in enumerate(tiers):
        # The two upper tiers stop at the window wall.
        first, last = (0, 360) if j == 0 else (134, 406)
        for i in range(n):
            a, b = first+(last-first)*i/n, first+(last-first)*(i+1)/n
            m.quad(edge(r, a, low), edge(r, b, low), edge(q, b, high), edge(q, a, high),
                   seats(tint))
            m.quad(edge(r, a, low-1.5), edge(r, b, low-1.5), edge(r, b, low), edge(r, a, low),
                   lit("c7d4e6") if j and i % 3 == 0 else metal("8c959d"))
        if m.detail:
            for i in range(0, n, 2):
                a = first+(last-first)*i/n
                m.wire(edge(r, a, low+.25), edge(q, a, high+.25), .3, "a9afb3")
    # Terrace deck just inside the glass.
    for i in range(12):
        a, b = 48+7*i, 55+7*i
        m.quad(edge(.8, a, 12), edge(.8, b, 12), edge(.952, b, 12), edge(.952, a, 12),
               "aaa79f")
    # Blank interior screens, with no picture.
    m.box(0, -112, 33, 48, 1.2, 11, display("6b7b93"), bottom=False)
    for x, y in ((-42, 72), (42, 72), (-55, -20), (55, -20), (0, 100)):
        m.light(x, y, 30, 42, "dfeaff")


def canopy(m, ring, posts):
    """A sheltered row of entry gates. ring pairs inner and outer roof points."""
    for (a, b), (c, d) in zip(ring, ring[1:]):
        m.quad(b, d, c, a, "c3cacd")
        lip = lambda p: (p[0], p[1], p[2]-.4)
        m.quad(b, d, lip(d), lip(b), metal("5e6870"))
        m.quad(a, c, lip(c), lip(a), metal("5e6870"))
    if not m.detail:
        return
    for i, (a, b) in enumerate(ring):
        x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
        h = (a[2]+b[2])/2
        m.column(x, y, posts, .19, h-posts-.1, DARK, 6, cap=False)
        if i % 2:
            m.box(x, y, posts, 1.1, 2.6, 2.1, metal("39424a"),
                  atan2(b[1]-a[1], b[0]-a[0]), bottom=False)
        if i % 3 == 1:
            m.light(x, y, h-.45, 8, "ffe2b5", True)


def entries(m):
    # Survey: the north canopy is an arc of 81 to 91 m radius about (0, 95).
    n = 26 if m.detail else 13
    ring = []
    for i in range(n+1):
        a = radians(-50+100*i/n)
        ring.append(tuple((r*sin(a), 95+r*cos(a), h) for r, h in ((81, 2), (91, 3.8))))
    canopy(m, ring, -1.2)
    # Two straight canopies flank the southern plaza.
    for (x, y), (u, v), h in (((88, -160), (82, -212), 8.5), ((-88, -156), (-62, -206), 9)):
        k = hypot(u-x, v-y)
        dx, dy = (v-y)/k*3.6, -(u-x)/k*3.6
        run = 9 if m.detail else 2
        ring = []
        for i in range(run+1):
            p, q = x+(u-x)*i/run, y+(v-y)*i/run
            ring.append(((p-dx, q-dy, h-.3), (p+dx, q+dy, h)))
        canopy(m, ring, 4.3)


def field_tray(m):
    """The natural-grass field, parked outdoors in its measured hollow.

    It follows the map ground, whose coarse banks would cover a flat tray.
    """
    x, y = 2, -246
    white = "eef3e8"
    with m.drape():
        m.cap(rectangle(x, y, 66, 121), .25, turf("4c8746"))
        n = 12 if m.detail else 6
        for i in range(0, n, 2):
            m.cap(rectangle(x, y-54.86+109.72*(i+.5)/n, 48.8, 109.72/n), .4, turf("5c9c4f"))
        for s in (-1, 1):
            m.cap(rectangle(x+s*24.4, y, .5, 110.2), .55, white)
            m.cap(rectangle(x, y+s*54.86, 49.3, .5), .55, white)
        for i in range(0, 21, 1 if m.detail else 4):
            m.cap(rectangle(x, y-45.72+4.572*i, 48.8, .3), .55, white)
        # Concrete apron between the tray and the low doorway under the plaza.
        m.cap(rectangle(x, -169.5, 58, 31), .2, "a9a79f")
        if m.detail:
            for i in range(6):
                m.cap(rectangle(x-25+10*i, -169.5, .6, 31), .35, "70787c")
    m.box(3, -147.5, -8, 66, 12.6, 12.75, "9b9890", top=pavers("bdb7aa"), bottom=False)
    face = m.wall((-30, -153.8), (36, -153.8))
    face.panel(33, -7.35, 60, 9.6, metal("20262b"), .12)
    if m.detail:
        for i in range(1, 10):
            face.panel(3+6*i, -7.35, .3, 9.6, metal("59636a"), .2)


def build(m):
    shell(m)
    translucent_roof(m)
    windows(m)
    lanai(m)
    bowl(m)
    entries(m)
    field_tray(m)
