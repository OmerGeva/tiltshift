"""Peter J. Shields Library, University of California, Davis.

Local X runs along the long east-west wings and Y toward the Quad. All plan
edges and roof tiers follow USGS lidar. Facade divisions are interpretations.
"""
from math import sin, cos, pi, hypot
from art import curtain, glass, metal, window, brass, washed

PLACE = dict(name="Peter J. Shields Library", at=[-121.7490824, 38.53971173],
             angle=12.3, group="attraction", view=[-12, 0, 6, 18.2, 52, 62],
             detail=52, anchor=[-60, 1, 19], replace=[])

WEST, SIXTIES, DECO = "c6beb4", "b9aa96", "d6cdbb"
SHADE, ROOF, COPING = "a3988a", "d5d4ce", "e2ded5"
TEAL, PALE = metal("4f8582"), "dfe3dc"
PANE, DARK = glass("395963"), glass("2f474f")
BASE = -.8
DECK, RIM = 15.9, 16.4

# Upper outline, counterclockwise from the southwest corner.
OUTER = [(-59.5, -45), (-34, -45), (-34, -42), (-18, -42), (-18, -39.6),
         (62, -39.6), (62, -10.2), (55, -10.2), (55, 32), (35, 32),
         (35, 47.5), (-11, 47.5), (-11, 29), (-34, 29), (-34, 47.5),
         (-59.5, 47.5), (-59.5, 9.5), (-62.6, 9.5), (-62.6, -7.5), (-59.5, -7.5)]
COURT = [(-27, -10), (26, -10), (26, 17), (-27, 17)]
# The 1960s ground floor sits behind the overhanging upper storeys.
LOWER = [(-59.5, -45), (-34, -45), (-34, -42), (-18, -42), (-18, -38.4),
         (60.8, -38.4), (60.8, -11.4), (53.8, -11.4), (53.8, 32), (35, 32)] + OUTER[10:]
LOWER_COURT = [(-27, -10), (-14, -10), (-14, -11.2), (27.2, -11.2), (27.2, 17), (-27, 17)]


def occupied(*key):
    n = 17
    for k in key:
        n = ((n ^ (int(k)+11))*2654435761) & 0xffffffff
        n ^= n >> 15
    return n % 100 < 21


def pane(*key):
    return window("d9b981") if occupied(*key) else PANE


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u = hypot(x-a[0], y-a[1])
        v = hypot(b[0]-x, b[1]-y)
        n1 = (-(y-a[1])/u, (x-a[0])/u)
        n2 = (-(b[1]-y)/v, (b[0]-x)/v)
        k = 1+n1[0]*n2[0]+n1[1]*n2[1]
        out.append((x+d*(n1[0]+n2[0])/k, y+d*(n1[1]+n2[1])/k))
    return out


def parapet(m, ring, deck, top, tint=COPING, thick=.42):
    inner = inset(ring, thick)
    m.cap(ring, top, tint, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, tint)


def tier(m, x0, x1, y0, y1, z, deck, tint, rim=.35, roof=ROOF):
    """Flat roofed volume. Its measured height is the top of the parapet."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, z, deck, tint, cap=False)
    m.cap(ring, deck-rim, roof)
    parapet(m, ring, deck-rim, deck, COPING, .3)


def west_pod(m, a, b, key):
    """Five deep concrete bays. Teal sash and pale sunshades sit in shadow."""
    w = m.wall(a, b)
    n, bay = 5, w.length/5
    w.box(w.length/2, 14.85, w.length, .8, RIM-14.85+.02, WEST, .4, COPING)
    w.box(w.length/2, 4.05, w.length, .62, .95, WEST, .31)
    w.box(w.length/2, 11.7, w.length, .62, .65, WEST, .31)
    for j in range(n+1):
        s = min(max(j*bay, .75), w.length-.75)
        w.box(s, BASE, 1.5, .8, 15.65, WEST, .4)
    for i in range(n):
        s = (i+.5)*bay
        clear = bay-1.5
        w.panel(s, .3, clear, 3.75, TEAL, .05)
        w.panel(s, 5, clear, 6.7, TEAL, .05)
        w.panel(s, 12.35, clear, 2.5, TEAL, .05)
        for k in (-1, 1):
            x = s+k*clear*.25
            w.panel(x, .95, clear*.42, 2.85, pane(key, i, k+1, 0), .09)
            for f, z in ((1, 5.45), (2, 8.85)):
                w.panel(x, z, clear*.43, 2.6, pane(key, i, k+1, f), .09)
        for k in range(3):
            x = s+(k-1)*clear*.32
            w.panel(x, 12.65, clear*.27, 1.95, pane(key, i, k, 3), .09)
        # The long pale louvres give this front its horizontal rhythm.
        for z in (7.3, 10.7):
            w.box(s, z, clear, .3, .17, PALE, .52)
        if m.detail:
            w.box(s, .12, .55, .5, 3.95, WEST, .27)
            for z in (2.65, 3.3):
                w.box(s, z, clear, .22, .13, PALE, .48)
            for z in (6.65, 10.05):
                w.box(s, z, clear, .3, .13, PALE, .52)
            w.box(s, 8.12, clear, .28, .5, TEAL, .2)
            w.box(s, 5, .2, .22, 6.7, TEAL, .16)
            for x in (-clear/2+.1, clear/2-.1):
                w.box(s+x, 5, .2, .3, 6.7, TEAL, .18)


def punched(m, a, b, rows, bay, key, *, width=.42, margin=1.2, trim=None, skip=()):
    """Regular inset sash on a plain concrete elevation."""
    w = m.wall(a, b)
    n = max(1, round((w.length-2*margin)/bay))
    pitch = (w.length-2*margin)/n
    for r, (z, h) in enumerate(rows):
        for i in range(n):
            if i in skip:
                continue
            s = margin+(i+.5)*pitch
            if m.detail and trim:
                w.panel(s, z-.12, pitch*width+.3, h+.24, trim, .04)
            w.panel(s, z, pitch*width, h, pane(key, r, i), .08)
            if m.detail:
                w.panel(s, z, .1, h, trim or SHADE, .12)
                w.box(s, z-.2, pitch*width+.35, .22, .16, COPING, .1)
    return w


def sixties(m, a, b, n, key, court=False):
    """Glass ground floor between piers, with hooded slots in the panels above."""
    w = m.wall(a, b)
    bay = w.length/n
    low = -1.2
    for j in range(n+1):
        s = min(max(j*bay, .9), w.length-.9)
        w.box(s, BASE, 1.8, 1.2, 4.95+.05, SIXTIES, -.6)
    for i in range(n):
        s = (i+.5)*bay
        w.panel(s, .35, bay-1.8, 3.65, curtain("52717a"), low+.06)
        if m.detail:
            for x in (-.17, .17):
                w.panel(s+x*bay, .35, .12, 3.65, DARK, low+.11)
            w.panel(s, 1.15, bay-1.8, .1, DARK, low+.12)
            w.box((i+1)*bay-.06 if i < n-1 else w.length-.2, 5, .16, .12, 10.7, SHADE, .06)
        for f, z in enumerate((5.55, 9.15, 12.65)):
            h = 2.35 if f < 2 else 2.1
            w.panel(s, z, .95, h, pane(key, f, i), .06)
            for k in (-1, 1):
                if m.detail:
                    w.box(s+k*.66, z-.15, .32, .72, h+.3, COPING, .36)
                else:
                    w.panel(s+k*.66, z-.15, .32, h+.3, COPING, .3)
    if m.detail:
        for z in (4.62, 8.55, 12.1):
            w.panel(w.length/2, z, w.length, .09, SHADE, .025)
    if court:
        # Projecting sunshade ledges above the garden.
        for z in (8.25, 11.85):
            w.box(w.length/2, z, w.length, .7, .16, COPING, .35)


def entrance(m):
    """Arched concrete portal around the bowed glass-block reading bay."""
    w = m.wall((-62.6, 9.5), (-62.6, -7.5))
    mid, half, top = 8.5, 5.55, 16.6
    side = mid-half
    for s in (side/2, w.length-side/2):
        w.box(s, BASE, side, 1.4, top-BASE, WEST, .7, COPING)
    # Segmental opening in the face, with its own curved soffit and roof lip.
    n = 12 if m.detail else 6
    def arc(i):
        t = -1+2*i/n
        return mid+half*t, 13.15+1.55*(1-t*t)
    for i in range(n):
        (s, z), (t, y) = arc(i), arc(i+1)
        m.quad(w.pt(s, z, 1.4), w.pt(t, y, 1.4), w.pt(t, top, 1.4), w.pt(s, top, 1.4), WEST)
        m.quad(w.pt(s, z, 0), w.pt(t, y, 0), w.pt(t, y, 1.4), w.pt(s, z, 1.4), SHADE)
    m.quad(w.pt(side, top, 1.4), w.pt(2*mid-side, top, 1.4),
           w.pt(2*mid-side, top, 0), w.pt(side, top, 0), COPING)
    m.quad(w.pt(2*mid-side, DECK, 0), w.pt(side, DECK, 0),
           w.pt(side, top, 0), w.pt(2*mid-side, top, 0), WEST)
    w.panel(mid, BASE, 2*half, 13.95, TEAL, .05)
    for i in range(n):
        (s, z), (t, y) = arc(i), arc(i+1)
        m.quad(w.pt(s, 13.15, .05), w.pt(t, 13.15, .05), w.pt(t, y, .05), w.pt(s, z, .05), TEAL)
    for i in range(4):
        x = (i-1.5)*2.15
        w.panel(mid+x, 12.15, 1.55, 1.95-.23*abs(x)/1.1, pane(41, i), .12)
    # Bowed bay. Two courses of block glass in a heavy enamelled frame.
    n = 8 if m.detail else 4
    def bow(i, d=0):
        t = -1+2*i/n
        return w.xy(mid+(4.45+d)*t, 1.05+d+1.35*(1-t*t))
    def ring(d):
        return [w.xy(mid-4.45-d, .04)]+[bow(i, d) for i in range(n+1)]+[w.xy(mid+4.45+d, .04)]
    block = washed("a9bfba")
    m.prism(ring(0), 4.9, 11.6, block, cap=False)
    for z, h in ((4.75, .55), (8.05, .35), (11.3, .5)):
        m.prism(ring(.16), z, z+h, TEAL, bottom=True)
    for i in range(0, n+1, n//2):
        x, y = bow(i)
        m.box(x, y, 4.8, .3, .42, 6.9, TEAL)
    if m.detail:
        for i in range(n):
            a, b = bow(i), bow(i+1)
            f = m.wall(a, b)
            for z in (5.85, 6.4, 6.95, 7.5, 8.95, 9.5, 10.05, 10.6):
                f.panel(f.length/2, z, f.length, .05, "d5dfda", .025)
            for k in (.25, .5, .75):
                f.panel(f.length*k, 5.3, .05, 6, "d5dfda", .03)
        for z in (5.95, 9.3):
            f = m.wall(bow(5), bow(6))
            f.panel(f.length/2, z, .75, .85, window("e3c28b"), .07)
    # Doors and transoms below a blank teal lintel.
    for i in range(4):
        x = mid+(i-1.5)*1.75
        w.panel(x, .45, 1.55, 2.3, window("dcb779") if i in (1, 2) else PANE, .13)
        w.panel(x, 2.95, 1.55, .85, PANE, .13)
        if m.detail:
            w.panel(x, .45, .07, 2.3, TEAL, .17)
            for k in (-1, 1):
                w.box(x+k*.2, 1.25, .05, .09, .6, brass("ccb980"), .21)
    for s in (side/2, w.length-side/2):
        for r, tint, out in ((.92, brass("c8ba74"), 1.45), (.76, washed("aeb99e"), 1.49)):
            k = 16 if m.detail else 8
            c = w.pt(s, 2.75, out)
            for i in range(k):
                def at(j):
                    return w.pt(s+r*cos(2*pi*j/k), 2.75+r*sin(2*pi*j/k), out)
                m.tri(c, at(i), at(i+1), tint)
        if m.detail:
            w.panel(s, 1.85, .09, 1.8, brass("c8ba74"), 1.53)
            w.panel(s, 2.7, 1.8, .09, brass("c8ba74"), 1.53)
    m.light(-66.5, 1, 3.2, 7, "ffd09a")


def reading_room(m):
    """The 1940 Quad front, its tall steel sash and two glazed stair drums."""
    w = m.wall((35, 47.5), (-11, 47.5))
    n, start, pitch = 8, 5, 4.5
    for i in range(n):
        s = start+(i+.5)*pitch
        w.panel(s, 6.1, 3.5, 7.1, pane(61, i), .06)
        if m.detail:
            for k in (-.9, 0, .9):
                w.panel(s+k, 6.1, .09, 7.1, DECO, .1)
            for j in range(1, 6):
                w.panel(s, 6.1+j*1.18, 3.5, .08, DECO, .11)
        for k in (-.95, .95):
            w.panel(s+k, 1.2, 1.15, 2.1, pane(62, i, k > 0), .06)
    w.box(start+n*pitch/2, 13.3, n*pitch+.6, .75, .28, COPING, .37)
    w.box(start+n*pitch/2, 5.65, n*pitch+.6, .4, .3, COPING, .2)
    if m.detail:
        for z in (4.6, 14.7):
            w.panel(w.length/2, z, w.length, .08, SHADE, .025)
    tier(m, 35, 65, 32, 44, BASE, 10, DECO)
    tier(m, 42, 50, 44, 49, BASE, 10, DECO)
    rows = [(1.1, 2.1), (5.6, 2.3)]
    punched(m, (65, 44), (50, 44), rows, 3, 71)
    punched(m, (65, 32), (65, 44), rows, 3, 72)
    punched(m, (50, 49), (42, 49), rows, 2.7, 73)
    punched(m, (55, 32), (65, 32), rows, 3, 74)
    tier(m, -34, -11, 32, 45.3, BASE, 12.3, DECO)
    m.box(-19, 38.6, 11.95, 13, 9.5, 1.35, DECO, top=ROOF)
    m.box(-22.5, 30.5, BASE, 23, 3, 11.4, DECO, top=ROOF)
    punched(m, (-19.2, 45.3), (-34, 45.3), [(1.2, 2.1), (5, 2.2), (8.7, 2.1)], 3, 75)
    for x, y, z in ((-15, 47.6, 12.25), (38.2, 49, 12.2)):
        k = 20 if m.detail else 12
        m.column(x, y, BASE, 3.75, z-BASE, DECO, k, cap=ROOF)
        m.column(x, y, 5, 3.81, 5.9, curtain("8fa29c"), k, cap=False)
        m.column(x, y, 10.9, 4, .3, COPING, k)
        if m.detail:
            for i in range(k):
                a = 2*pi*i/k
                m.box(x+3.84*cos(a), y+3.84*sin(a), 5, .12, .14, 5.9, DECO, a)
        m.box(x, y+4, 3.45, 4.6, 2.2, .3, COPING)
        m.box(x, y+3.72, BASE, 2.1, .25, 3.55, DARK)


def rooftops(m):
    pale, buff, gear = "d9d5cb", "cbbfb0", metal("a6abab")
    # Two broad plant rooms over the 1990 west wing.
    tier(m, -56, -39, 14, 39.5, DECK, 20.15, buff)
    tier(m, -39, -32, 15.5, 27.5, DECK, 19.65, buff)
    m.box(-49.5, 26.5, 19.8, 7, 19, .22, "4f5558")
    if m.detail:
        for i in range(12):
            m.box(-49.5, 18+i*1.55, 20.02, 7, .3, .1, gear)
        m.box(-44.3, 25, 19.8, 1.4, 13, .32, "9a6b55")
    tier(m, -56, -45, -36, -11, DECK, 20.15, buff)
    tier(m, -45, -39.5, -36, -23, DECK, 20.15, buff)
    tier(m, -45, -34.5, -23, -11.5, DECK, 18.95, buff)
    tier(m, -39.5, -28, -25.5, -23, DECK, 20.45, pale)
    tier(m, -39.5, -34, -36, -25.5, DECK, 20.45, pale)
    m.box(-28.4, -20.3, DECK, 1.6, 4.4, 4.55, pale, top=ROOF)
    for x, y, h in ((-42.5, -20, .55), (-41.8, -15, .55)):
        m.box(x, y, 18.6, 2, 3.4, .35+h, gear)
    # Monitors above the south wing and the screened yard beside the larger one.
    tier(m, -2.5, 12.5, -31.4, -18, DECK, 19.75, pale)
    tier(m, 31, 50, -21.5, -9.8, DECK, 19.65, pale)
    for x, y, w, d in ((31.4, -25.5, .5, 8), (49.6, -25.5, .5, 8), (40.5, -29.4, 18.7, .5)):
        m.box(x, y, DECK, w, d, 3.15, pale, top=COPING)
    # Open screen around equipment on the northeast wing.
    ring = [(32.2, 16.8), (41.6, 16.8), (41.6, 27.7), (32.2, 27.7)]
    m.prism(ring, DECK, 19.05, pale, cap=False)
    m.cap(ring, 17.1, "8d9190")
    parapet(m, ring, 17.1, 19.05, COPING, .5)
    m.box(36.8, 22, 17.1, 4, 5.5, 1.4, gear)
    # The north plant is an exposed run of ducts behind a long garden screen.
    m.box(8.8, 21.7, DECK, 35.4, .6, 3.75, pale, top=COPING)
    for i, (x, w, d, h) in enumerate(((-5.4, 5, 4.6, 2.9), (1.2, 5.4, 5, 3), (8.2, 5.8, 5, 2.9),
                                       (15.4, 5.2, 5.4, 3.35), (22.2, 5.6, 4.6, 2.2))):
        m.box(x, 25, DECK, w, d, h, gear if i % 2 else "c4c7c5", top="b78f78" if i in (0, 2) else None)
        if m.detail:
            for k in (-1, 1):
                m.column(x+k*1.25, 25, DECK+h, .85, .28, "6f7779", 10)
    duct = [(-6, 28.6), (0, 30.3), (5.5, 32.5), (6.4, 40.5)]
    for a, b in zip(duct, duct[1:]):
        dx, dy = b[0]-a[0], b[1]-a[1]
        w = m.wall(a, b)
        w.box(w.length/2, DECK+.45, hypot(dx, dy)+.6, 1.7, 1.95, metal("b9bfbe"))
    m.box(17, 31, DECK, 5, 3, 1.5, gear)
    if m.detail:
        for x, y in ((14, 36), (22, 40), (29, 35), (-20, -28), (44, 5), (48, 18), (20, -14), (56, -30)):
            m.box(x, y, DECK, 1.2, 1.2, .7, gear)
        m.box(-47, 1, DECK, .4, 21, .22, COPING)


def courtyard(m):
    # A bowed west lobby overlooks the garden through full-height sash.
    n = 10 if m.detail else 6
    arc = [(-23.4+2.6*(1-(2*i/n-1)**2), -8.2+(23.2*i/n)) for i in range(n+1)]
    ring = [(-27, -8.2)]+arc+[(-27, 15)]
    m.prism(ring, BASE, 13.3, WEST, cap=False)
    m.cap(ring, 12.1, "c1bdb3")
    parapet(m, ring, 12.1, 13.3, COPING, .3)
    for i, (a, b) in enumerate(zip(arc, arc[1:])):
        f = m.wall(a, b)
        for z, h in ((.5, 3.5), (4.6, 7.4)):
            f.panel(f.length/2, z, f.length-.3, h, curtain("56777d"), .05)
        if m.detail:
            for z in (2.7, 6.4, 8.2, 10):
                f.panel(f.length/2, z, f.length-.1, .13, TEAL, .09)
            f.box(0, .3, .25, .3, 11.9, TEAL, .1)
    sixties(m, (26, 17), (26, -10), 4, 83, True)
    sixties(m, (26, -10), (-14, -10), 6, 84)
    w = m.wall((-13, 17), (26, 17))
    for i in range(9):
        s = 2.2+(i+.5)*4.05
        for f, z in enumerate((.9, 5, 8.7, 12.4)):
            w.panel(s, z, 2.9, 2.25, pane(85, f, i), .06)
    for z in (4.05, 7.85, 11.5):
        w.box(w.length/2, z, w.length, .95, .2, COPING, .47)
    with m.drape():
        m.box(0, 3, .02, 54.6, 28.6, .08, "bdb5a6", bottom=False)
        m.box(-7.2, 3.4, .1, 21, 19, .06, "7b7453", bottom=False)
        m.box(13, 3.4, .1, 12.5, 17, .06, "75934f", bottom=False)
        if m.detail:
            for y in (-6.5, 13.3):
                m.box(13, y, .1, 13, .5, .45, COPING)
            m.box(22.4, 3.4, .1, 1.1, 19, .8, "557848")
        for x, y, h in ((-13.8, -2.1, 22.1), (-11.2, 9.6, 23.9), (-4.9, 10.3, 24.1), (12.7, 7, 13.7)):
            m.tree(x, y, .1, h)


def plaza(m):
    """Raised west forecourt and the vine-covered lamps seen by the survey."""
    towers = [(-65, -40.1), (-69.6, -32.9), (-76, -15.2), (-77.8, -4.5), (-77.1, 7.6), (-69.2, 34.5)]
    paving = "c5bdb0"
    with m.drape():
        edge = [(-59.4, 46), (-64, 45), (-70, 34), (-75, 20), (-77, 7.6), (-77.6, -4.5),
                (-75.8, -15.2), (-69.6, -33), (-64.8, -41), (-59.4, -44)]
        m.prism(edge, -.2, .38, "aaa397", cap=paving)
        for x, y in towers:
            m.box(x, y, -.1, 2.9, 2.9, .95, "a7a094", top="67604f")
            k = 10 if m.detail else 6
            m.column(x, y, .8, .95, 3.55, "4f7040", k, 1.08)
            m.column(x, y, 4.35, .62, .95, metal("c2c8c6"), 12 if m.detail else 6)
            m.light(x, y, 4.8, 5, "ffd9a0")
        for x, y, h in ((-67.5, -23.2, 15.9), (-67.9, 22, 17.9)):
            m.tree(x, y, .38, h)
        if m.detail:
            for y in (-30, -27, -17, -12, 13, 17, 27, 31):
                m.box(-63.3, y, .38, .6, 1.9, .45, "796e60")


def build(m):
    m.sides(LOWER, BASE, LOWER, 4.2, SIXTIES)
    m.sides(LOWER_COURT[::-1], BASE, LOWER_COURT[::-1], 4.2, SIXTIES)
    m.cap(OUTER, 4.2, SHADE, holes=[COURT[::-1]])
    for i, (a, b) in enumerate(zip(OUTER, OUTER[1:]+OUTER[:1])):
        tint = SIXTIES if 4 <= i <= 8 else DECO if 9 <= i <= 12 else WEST
        m.quad((*a, 4.2), (*b, 4.2), (*b, RIM), (*a, RIM), tint)
        if tint != SIXTIES:
            # Later wings share the outline but have solid walls to the ground.
            m.quad((*a, BASE), (*b, BASE), (*b, 4.2), (*a, 4.2), tint)
    hole = COURT[::-1]
    for (a, b), tint in zip(zip(hole, hole[1:]+hole[:1]), (DECO, SIXTIES, SIXTIES, WEST)):
        m.quad((*a, 4.2), (*b, 4.2), (*b, RIM), (*a, RIM), tint)
    m.cap(OUTER, DECK, ROOF, holes=[hole])
    parapet(m, OUTER, DECK, RIM)
    grown = inset(COURT, -.42)
    m.cap(grown, RIM, COPING, holes=[hole])
    m.sides(grown, DECK, grown, RIM, COPING)
    west_pod(m, (-59.5, 47.5), (-59.5, 9.5), 1)
    west_pod(m, (-59.5, -7.5), (-59.5, -45), 2)
    entrance(m)
    rows = [(1, 2.6), (5.4, 2.4), (9, 2.4), (12.6, 1.9)]
    punched(m, (-34, 47.5), (-59.5, 47.5), rows, 5, 3, width=.55, trim=TEAL)
    punched(m, (-59.5, -45), (-34, -45), rows, 5, 4, width=.55, trim=TEAL)
    punched(m, (-34, -42), (-18, -42), rows[1:], 5, 5, width=.55, trim=TEAL)
    m.wall((-34, -42), (-18, -42)).panel(8, .1, 6, 3.6, "777b78", .06)
    sixties(m, (-18, -39.6), (62, -39.6), 11, 6)
    sixties(m, (62, -39.6), (62, -10.2), 4, 7)
    sixties(m, (55, -10.2), (55, 32), 6, 8)
    reading_room(m)
    rooftops(m)
    courtyard(m)
    plaza(m)
