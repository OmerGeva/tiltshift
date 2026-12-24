"""Commonwealth Pier, 200 Seaport Boulevard, as reopened in 2026.

The 1914 headhouse, its street arcade and the long white sheds behind. Local
+Y runs out along the pier and x=0 is its spine. Zero is 3.3 m above the
survey datum, the map's ground under the headhouse.
"""
from math import pi, sin, cos
from art import (ashlar, brick, clear_glass, glass, leaf, metal, pavers,
                 rectangle, warm, washed)
from details import flag, shrub

PLACE = dict(name="Commonwealth Pier", at=[-71.0413973, 42.3502568], angle=-28.899,
             group="building", order=22, anchor=[0, 0, 28],
             view=[-4, 110, 4, 16.95, 55, 82], detail=150,
             replace=[[[-57, -23], [57, -23], [57, 336], [-57, 336]]])

STONE = ashlar("d9c7a6")
TRIM = "e6d8bc"
SHADE = "b9a585"
END = "ddd5c5"
WHITE = "cbc9c3"
STEEL = "ced1d0"
ROOF = "c8c7c2"
BRONZE = metal("5d4435")
FIN = metal("8a6a4e")
DARK = glass("34444d")
SMOKE = glass("4b5a5c")
ROOM = warm("8d6d48")
SHOP = warm("a5794c")
WOOD = "8f5a3b"
PAVE = pavers("cfc8bc")
UNIT = "8f9695"

W, E = -54.8, 55.4
# West to east: left edge, right edge, roof height.
STRIPS = [(W, -45.2, 15.6), (-45.2, -34.4, 17.8), (-34.4, -24.2, 15.05), (-24.2, -6.2, 13.75),
          (-6.2, 6.2, 16.6), (6.2, 24.5, 13.45), (24.5, 34.5, 15.2), (34.5, 45.8, 17.95), (45.8, E, 15.7)]
START = [53.4, 59.6, 54.1, 54.1, 10.8, 10.8, 10.8, 95, 10.8]
END_Y = [334.3, 334.3, 334.3, 329, 334.3, 334.3, 334.3, 329, 334.3]
# Strip, near and far edge of the opening, far edge of its upper ledge.
COURTS = [(3, 84.3, 107.9, 107.9), (3, 217.8, 242.4, 249), (5, 157, 180.9, 187.7), (5, 273, 296.6, 303.4)]


def occupied(i, j, k=0):
    """The same rooms glow at both levels of detail."""
    return (i*17+j*31+k*13+5*i*j) % 23 < 7


def arcade(m, w, spans, z, spring, crown, top, tint, soffit=5.):
    """A wall with real segmental openings. Spans are (start, end)."""
    n = 8 if m.detail else 4
    at = 0
    for a, b in spans:
        w.panel((at+a)/2, z, a-at, top-z, tint, 0)
        def arc(i):
            t = i/n
            return a+(b-a)*t, spring+(crown-spring)*(1-(2*t-1)**2)**.5
        for i in range(n):
            (s, h), (t, k) = arc(i), arc(i+1)
            m.quad(w.pt(s, h), w.pt(t, k), w.pt(t, top), w.pt(s, top), tint)
            m.quad(w.pt(s, h, -soffit), w.pt(t, k, -soffit), w.pt(t, k), w.pt(s, h), SHADE)
        m.quad(w.pt(a, z), w.pt(a, z, -soffit), w.pt(a, spring, -soffit), w.pt(a, spring), SHADE)
        m.quad(w.pt(b, z, -soffit), w.pt(b, z), w.pt(b, spring), w.pt(b, spring, -soffit), SHADE)
        at = b
    w.panel((at+w.length)/2, z, w.length-at, top-z, tint, 0)


def panes(m, w, s, z, width, h, tint, cols=3, rows=2, bar=TRIM):
    w.panel(s, z, width, h, tint, .06)
    if m.detail:
        for i in range(1, cols):
            w.panel(s-width/2+width*i/cols, z, .13, h, bar, .1)
        for i in range(1, rows):
            w.panel(s, z+h*i/rows, width, .13, bar, .1)


def headhouse(m):
    y0, y1, x = -10.9, 10.8, 55.3
    top = 22.5
    # Two wings either side of the public passage at terrace level.
    for k, (a, b) in enumerate(((-x, -4.4), (4.4, x))):
        r = [(a, y0), (b, y0), (b, y1), (a, y1)]
        for i, w in enumerate(m.walls(r)):
            if i == (1, 3)[k]:     # inside the passage
                w.panel(w.length/2, 8.7, w.length, 7.2, SMOKE, 0)
                for s in (4, 14):
                    w.panel(s, 9, 4.8, 5.4, SHOP, .06)
            else:
                w.panel(w.length/2, -2.5, w.length, top+2.5,
                        BRONZE if i == 2 else STONE if i == 0 else END, 0)
    n = 10 if m.detail else 6
    arc = [(-4.4*cos(pi*i/n), 14.3+4.4*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(arc, arc[1:]):
        m.quad((a, y0, h), (b, y0, k), (b, y0, top), (a, y0, top), STONE)
        m.quad((a, y0, h), (a, y1, h), (b, y1, k), (b, y0, k), washed("d9bd92"))
    m.quad((-4.4, y0, 8.72), (4.4, y0, 8.72), (4.4, y1, 8.72), (-4.4, y1, 8.72), PAVE)
    m.quad((4.4, y1, -2.5), (-4.4, y1, -2.5), (-4.4, y1, top), (4.4, y1, top), BRONZE)
    # A glazed screen closes the harbor end of the passage.
    m.quad((-4.4, y1-.3, 8.7), (4.4, y1-.3, 8.7), (4.4, y1-.3, 18.7), (-4.4, y1-.3, 18.7), SMOKE)
    m.quad((-2.5, y1-.36, 8.8), (2.5, y1-.36, 8.8), (2.5, y1-.36, 13.2), (-2.5, y1-.36, 13.2), SHOP)
    ring = [(-x, y0), (x, y0), (x, y1), (-x, y1)]
    m.cap(ring, top, ROOF)
    walls = m.walls(ring)
    # The stone cornice turns the corners. The harbor face is a plain metal wall.
    for i in (0, 1, 3):
        w = walls[i]
        w.box(w.length/2, 20.75, w.length+.9, .9, .55, TRIM, .3)
        w.box(w.length/2, 21.3, w.length+1.5, 1.5, .4, TRIM, .45)
        w.box(w.length/2, 21.7, w.length+.2, .7, 1.25, STONE, -.15, top=TRIM)
    walls[2].box(walls[2].length/2, 22.3, walls[2].length, .35, .5, BRONZE, -.1)

    # Six tall arched windows look over the terrace.
    w = walls[0]
    for k, u in enumerate((-39.6, -28.8, -18, 18, 28.8, 39.6)):
        s = u+x
        if m.detail:
            w.arch(s, 8.8, 8.5, 10.9, SHADE, .05, 14)
            w.arch(s, 8.8, 7.9, 10.6, TRIM, .09, 14)
        else:
            w.arch(s, 8.8, 8.1, 10.7, SHADE, .05, 7)
        w.arch(s, 8.8, 6, 9.5, ROOM if k in (1, 2, 4) else DARK, .14, 12 if m.detail else 6)
        if m.detail:
            for q in (-1, 1):
                w.panel(s+q, 8.8, .16, 9.2, FIN, .2)
            for z in (11.7, 15.3):
                w.panel(s, z, 5.9, .18, FIN, .2)
            w.box(s, 18.9, .95, .55, 1.5, TRIM, .2)
    for a, b in ((8.3, 12.6), (18.8, 23.4), (29.6, 34.2), (76.4, 81), (87.2, 91.8), (98, 102.3)):
        w.box((a+b)/2, 15, b-a, .36, .45, TRIM, .12)
    for k, u in enumerate((-51.8, -49.4, -47, 47, 49.4, 51.8)):
        for j, (z, h) in enumerate(((9.8, 3.7), (16, 3.6))):
            panes(m, w, u+x, z, 1.25, h, ROOM if occupied(k, j, 4) else DARK, 1, 3, SHADE)

    # Central pavilion, with paired columns below a stepped attic.
    c = w.length/2
    for side in (-1, 1):
        w.box(c+side*9.1, 8.7, 8, 1.5, 14.6, STONE, .4)
        for u in (6.35, 11.85):
            q = w.xy(c+side*u, 1.75)
            m.column(*q, 9.9, .72, 8.4, TRIM, 12 if m.detail else 6, .62)
            w.box(c+side*u, 8.7, 1.9, 1.9, 1.2, TRIM, 1.75)
            w.box(c+side*u, 18.3, 1.8, 1.8, .65, TRIM, 1.75)
            w.box(c+side*u, 18.95, 2, 1.6, 4.35, STONE, 1.55)
            w.box(c+side*u, 23.3, 2.4, 2.4, .5, TRIM, 1.45)
        w.box(c+side*9.1, 18.95, 7.8, .7, .8, TRIM, 1.3)
        w.panel(c+side*9.1, 10, 1.9, 3.2, DARK, 1.2)
        if m.detail:
            w.box(c+side*9.1, 13.4, 2.8, .7, .4, TRIM, 1.3)
            w.box(c+side*9.1, 14.6, 1.7, .6, 2.2, TRIM, 1.3)
        m.beam(w.pt(c+side*9.1, 15.5, 2.1), w.pt(c+side*9.1, 38, 2.1), .13, STEEL, 6, .07)
        m.dome(*w.pt(c+side*9.1, 38, 2.1), .24, .3, FIN, 6, 2)
    m.box(0, y0+.4, 22.5, 26, 3.6, 2.7, STONE, top=ROOF)
    m.box(0, y0+.3, 25.2, 26.6, 4.2, .45, TRIM)
    m.box(0, y0+.2, 23.3, 9.6, 3.9, 2.35, STONE)
    if m.detail:
        # Projecting voussoirs around the passage.
        for i in range(13):
            t = pi*(i+.5)/13
            w.box(c+4.95*cos(t), 13.95+4.95*sin(t), .85, .5, .85, TRIM, .2)

    # The three-bay stone ends have a tall upper pair of floors.
    for i in (1, 3):
        w = walls[i]
        for z, h, out in ((-.1, .9, .15), (7.9, .45, .16), (8.75, .35, .25)):
            w.box(w.length/2, z, w.length+out, .3, h, SHADE if z < 0 else TRIM, out-.1)
        for j, (z, h) in enumerate(((1.1, 3.1), (5.3, 1.9), (10, 3.7), (15.2, 3.7))):
            for k in range(3):
                s = 4.3+k*(w.length-8.6)/2
                panes(m, w, s, z, 3.6, h, ROOM if occupied(k, j, i) else DARK, 4, 2)
                if m.detail:
                    w.box(s, z-.22, 4.1, .35, .2, TRIM, .12)
    # Harbor face, metal panels punched by a few tall openings.
    w = walls[2]
    for k, s in enumerate((67, 74, 82, 89, 96, 104)):
        for j, (z, h) in enumerate(((.5, 3.4), (10.3, 3.3), (15.5, 3.3))):
            if (k+j) % 4 != 1:
                panes(m, w, s, z, 1.9, h, ROOM if occupied(k, j, 6) else DARK, 2, 1, BRONZE)
    if m.detail:
        for z in (5, 9.4, 14.3, 19.3):
            w.panel(82, z, 54, .07, FIN, .05)


def street(m):
    """Open arcade on Seaport Boulevard, carrying the upper terrace."""
    x, y0, y1 = 55.3, -21.7, -10.9
    ring = [(-x, y0), (x, y0), (x, y1), (-x, y1)]
    ww = m.walls(ring)
    spans = []
    for a in (-53.7, -41.9, -30.1, -18.3, 8.1, 19.9, 31.7, 43.5):
        spans.append((a+x, a+x+10.2))
    spans.insert(4, (x-6.2, x+6.2))
    arcade(m, ww[0], spans, -2.5, 4.5, 6.5, 8.5, STONE, 1.3)
    for w in (ww[1], ww[3]):
        arcade(m, w, [(1.4, 9.5)], -2.5, 4.5, 6.4, 8.5, STONE, 1.3)
    m.cap(ring, 8.68, PAVE)
    m.quad((-x, y1, 7.2), (x, y1, 7.2), (x, y0, 7.2), (-x, y0, 7.2), WOOD)
    # Shops at the back of the arcade.
    back = m.wall((-x, y1-.05), (x, y1-.05))
    for i in range(20):
        s = (i+.5)*back.length/20
        back.panel(s, .3, 5, 5.6, SHOP if i % 3 == 0 or i == 10 else SMOKE, .06)
    for w, gap in ((ww[0], 7), (ww[1], 0), (ww[3], 0)):
        parts = [(0, w.length)] if not gap else [(0, x-gap), (x+gap, 2*x)]
        for a, b in parts:
            w.box((a+b)/2, 8.3, b-a+.3, .8, .4, TRIM, .1)
            w.box((a+b)/2, 8.7, b-a, .45, .95, STONE, -.3, top=TRIM)
            if m.detail:
                w.panel((a+b)/2, 9.65, b-a, .55, clear_glass("a8c8cb"), -.3)
    if m.detail:
        for a, b in spans:
            w = ww[0]
            w.box((a+b)/2, 6.45, .8, .4, 1.6, TRIM, .1)
        for a in (-53.7, -30.1, 8.1, 31.7):
            m.light(a+5.1, -16, 5.6, 9, "ffbd7d")
    # Dining terraces: garden beds to the west, umbrellas to the east.
    for u, d in ((-44, 11), (-28, 13)):
        m.prism(rectangle(u, -18.6, d, 2.5), 8.68, 9.25, metal("8a5a42"), cap=leaf("6c8c52"))
        for i in range(3):
            if m.detail or i == 1:
                shrub(m, u+(i-1)*d*.3, -18.6, 9.2, 1.15, "7d9b57", 7)
    if m.detail:
        for i in range(9):
            for u in ((-50+i*3.8), (17+i*4)):
                y = -14.2-(i % 2)*1.7
                m.column(u, y, 8.68, .05, 2.4, STEEL, 4, cap=False)
                m.column(u, y, 10.75, 1.5, .55, "b5524a" if u < 0 else "4f8b93", 6, 0)


def sheds(m):
    bay = 6.12
    for i, ((a, b, h), y, z) in enumerate(zip(STRIPS, START, END_Y)):
        cuts = [(p, q, r) for k, p, q, r in COURTS if k == i]
        at = y
        for p, q, r in cuts+[(z, z, z)]:
            m.box((a+b)/2, (at+p)/2, -2.5, b-a, p-at, h+2.5, WHITE, top=ROOF, bottom=False)
            if r > q:
                m.box((a+b)/2, (q+r)/2, -2.5, b-a, r-q, 11.2, SMOKE, top=WOOD, bottom=False)
            at = r
        # Clerestories light the raised strips.
        if i in (1, 4, 7):
            lo = [max(STRIPS[i-1][2], STRIPS[i-1][2]), STRIPS[i+1][2]]
            for k, w in enumerate((m.wall((a, z), (a, y)), m.wall((b, y), (b, z)))):
                n = round(w.length/12.24)
                w.panel(w.length/2, lo[k]+.55, w.length-1.5, h-lo[k]-1.05, SMOKE, .06)
                for j in range(n):
                    if occupied(j, i, k):
                        w.panel((j+.5)*w.length/n, lo[k]+.6, 5.2, h-lo[k]-1.15, ROOM, .11)
                    if m.detail:
                        w.panel(j*w.length/n+.8, lo[k]+.5, .35, h-lo[k]-1, WHITE, .15)
    for i in (0, 8):
        a, b, h = STRIPS[i]
        w = m.wall((a, 329), (a, 53.4)) if i == 0 else m.wall((b, 10.9), (b, 329))
        n = round(w.length/bay)
        d = w.length/n
        w.box(w.length/2, h-.1, w.length, .3, .35, STEEL, .02)
        for j in range(n):
            s = (j+.5)*d
            deck = j % 15 in (6, 7, 8)          # covered public decks
            solid = (j*7+i) % 19 == 4 or j % 15 == 9
            for f, (z, t) in enumerate(((.8, 5.6), (8.7, 4.6))):
                if deck and not f:
                    w.panel(s, .2, d-.6, 6.2, WOOD, .06)
                    if j % 15 == 7:
                        w.panel(s, .4, 3.4, 4.6, SHOP, .1)
                elif solid:
                    w.panel(s, z, d-.8, t, BRONZE, .06)
                else:
                    w.panel(s, z, d-.8, t, ROOM if occupied(j, f, i) else DARK, .06)
                    if m.detail:
                        for q in (-1, 1):
                            w.panel(s+q*(d-.8)/6, z, .1, t, BRONZE, .1)
                        w.panel(s, z+t*.72, d-.8, .1, BRONZE, .1)
            if m.detail:
                w.box(j*d, -.5, .42, .5, h+.4, STEEL, .16)
        if m.detail:
            w.panel(w.length/2, 7.75, w.length, .14, SHADE, .05)
            w.panel(w.length/2, 14.4, w.length, .1, SHADE, .05)


def gantries(m):
    """The white steel frames once guided cargo doors along both aprons."""
    for side, u, y0 in ((-1, W+.3, 53.7), (1, E-.3, 35)):
        n = round((310-y0)/6.12)
        d = (310-y0)/n
        roof = 15.6
        if not m.detail:
            m.beam((u, y0, 22.8), (u, 310, 22.8), .3, STEEL, 3)
            m.beam((u, y0, 20.7), (u, 310, 20.7), .18, STEEL, 3)
        else:
            for z, r in ((22.8, .22), (20.7, .16)):
                m.beam((u, y0, z), (u, 310, z), r, STEEL, 4)
            m.beam((u-side*1.6, y0, 20.7), (u-side*1.6, 310, 20.7), .1, STEEL, 3)
        for j in range(0, n+1, 1 if m.detail else 3):
            y = y0+j*d
            m.beam((u, y, roof), (u, y, 22.8), .15, STEEL, 3)
            m.beam((u, y, 22.8), (u-side*6.8, y, roof), .13, STEEL, 3)
            if m.detail:
                m.wire((u, y, 20.7), (u-side*1.9, y, 20.7), .07, STEEL)
                if j < n and j % 2 == 0:
                    m.wire((u, y, roof), (u, y+d, 20.7), .06, STEEL)
                    m.wire((u, y+d, roof), (u, y, 20.7), .06, STEEL)


def bronze(m, a, b, h, k, fins=True, base=.3):
    """Dark glass behind upright metal fins, used at both cut ends."""
    w = m.wall(a, b)
    w.panel(w.length/2, base, w.length, h-base, SMOKE, .05)
    n = max(1, round(w.length/3.05))
    d = w.length/n
    for i in range(n):
        for j, (z, t) in enumerate(((.9, 6), (8.9, h-9.7))):
            if occupied(i, j, k):
                w.panel((i+.5)*d, z, d-.35, t, ROOM, .1)
    w.panel(w.length/2, 7.3, w.length, 1.1, BRONZE, .14)
    w.panel(w.length/2, h-.6, w.length, .65, BRONZE, .14)
    if m.detail:
        q = n*2 if fins else n
        for i in range(q+1):
            w.box(i*w.length/q, base, .14, .42, h-base, FIN, .2)


def ends(m):
    for i, ((a, b, h), y, z) in enumerate(zip(STRIPS, START, END_Y)):
        bronze(m, (b, z), (a, z), h, i)
        if i < 4:
            bronze(m, (a, y), (b, y), h, i+11)
    # Returns where the harbor bays step in and out.
    # A wall faces to the right of its direction.
    for x, up, h, k in ((-24.2, 1, 15.05, 2), (-6.2, 0, 16.6, 5), (34.5, 1, 15.2, 7),
                        (45.8, 0, 15.7, 3), (W, 0, 15.6, 6), (E, 1, 15.7, 9)):
        a, b = (x, 329), (x, 334.3)
        bronze(m, *((a, b) if up else (b, a)), h, k)


def courts(m):
    for c, (i, p, q, r) in enumerate(COURTS):
        a, b, h = STRIPS[i]
        m.box((a+b)/2, (p+q)/2, -.5, b-a, q-p, .75, PAVE, bottom=False)
        inner = [((a, q), (a, p)), ((b, p), (b, q)), ((a, p), (b, p)), ((b, q), (a, q))]
        tops = [STRIPS[i-1][2], STRIPS[i+1][2], h, 8.7 if r > q else h]
        for k, ((s, t), top) in enumerate(zip(inner, tops)):
            # Reverse the ring so the glazing faces into the opening.
            w = m.wall(t, s)
            n = round(w.length/3)
            w.panel(w.length/2, .3, w.length, min(top, 13.4)-.3, SMOKE, .05)
            for j in range(n):
                for f, z in enumerate((.8, 9)):
                    if (f == 0 or top > 9) and occupied(j, f, k+c):
                        w.panel((j+.5)*w.length/n, z, 2.6, 5.4 if f == 0 else 3.9, ROOM, .1)
            w.panel(w.length/2, 7.4, w.length, 1.1, BRONZE, .14)
            if m.detail:
                for j in range(n):
                    w.panel(j*w.length/n+.1, .3, .16, min(top, 13.4)-.3, FIN, .18)
        for j, (u, v, d) in enumerate(((-5, -7, 2.4), (4.5, 5, 2.8), (-4, 6, 1.9))):
            x, y = (a+b)/2+u, (p+q)/2+v
            m.column(x, y, .2, d, .6, metal("8a5a42"), 9 if m.detail else 6, cap=leaf("61834b"))
            if m.detail or j == 1:
                m.tree(x, y, .7, 5.2+j*.7, "Betula")


def promenade(m):
    """Upper porch beside the plaza, under the old spine roof."""
    y0, y1 = 10.9, 54.1
    # A solid base below and a deep open porch above, cut into strip 4.
    front = m.wall((-9.4, y1), (-9.4, y0))
    m.box(-7.8, (y0+y1)/2, -2.5, 3.2, y1-y0, 11.2, WHITE, top=PAVE, bottom=False)
    m.box(-8.1, (y0+y1)/2, 15.9, 4, y1-y0, .7, WHITE, top=ROOF)
    w = m.wall((-6.2, y1), (-6.2, y0))
    w.panel(w.length/2, 8.7, w.length, 7.1, SMOKE, .07)
    n = 7
    for i in range(n):
        s = (i+.5)*w.length/n
        w.panel(s, 9, 5.2, 5.4, SHOP if i % 5 != 1 else DARK, .12)
        front.panel(s, .5, 5.1, 5.6, SHOP if i % 3 == 0 else DARK, .07)
        if m.detail:
            for q in (-1, 1):
                w.panel(s+q*.9, 9, .1, 5.4, STEEL, .16)
    for i in range(n+1):
        s = min(w.length-.3, max(.3, i*w.length/n))
        front.box(s, -.3, .42, .42, 16.3, STEEL, -.05)
        if m.detail:
            m.beam(front.pt(s, 13.6, -.1), front.pt(s, 15.9, -2.4), .1, STEEL, 4)
    front.panel(front.length/2, 8.7, front.length, 1, STEEL, .06)
    # Broad stair from the plaza to the porch.
    steps = 12 if m.detail else 5
    for i in range(steps):
        h = 8.7*(i+1)/steps
        m.box(-24+14.6*(i+.5)/steps, 51.6, h-8.7/steps-.1, 14.6/steps, 3.9, 8.7/steps+.1, PAVE, bottom=False)
    side = m.wall((-24, 49.6), (-9.4, 49.6))
    m.tri(side.pt(0, .2), side.pt(14.6, .2), side.pt(14.6, 8.9), WHITE)
    if m.detail:
        m.quad(side.pt(0, .2, .05), side.pt(14.6, 8.7, .05), side.pt(14.6, 9.8, .05), side.pt(0, 1.3, .05), STEEL)


def plaza(m):
    m.box(-32.4, 32.2, -2.5, 46, 42.6, 2.72, PAVE, bottom=False)
    rust = metal("8a5a42")
    for k, (x, y, a, b, t) in enumerate(((-37, 39, 9.5, 5.4, .1), (-18, 37, 5.2, 3.2, -.4), (-24, 17.5, 11, 3.2, .1))):
        n = 18 if m.detail else 9
        oval = [(x+a*cos(2*pi*i/n)*cos(t)-b*sin(2*pi*i/n)*sin(t),
                 y+a*cos(2*pi*i/n)*sin(t)+b*sin(2*pi*i/n)*cos(t)) for i in range(n)]
        m.prism(oval, .2, .85, rust, cap=leaf("67894e"))
        for i, (u, v) in enumerate(((-.5, 0), (0, .3), (.5, -.1), (.1, -.45))):
            if m.detail or i % 2 == 0:
                m.tree(x+a*u, y+b*v, .8, 7.6-(i % 3)*.8, "Quercus")
    if m.detail:
        for x in (-50, -36, -21):
            m.beam((x, 28, .2), (x, 28, 5.2), .09, metal("7f878a"), 5)
            m.light(x, 28, 5.2, 7, "ffc68c", True)


def rooftop(m):
    # A tall windowless hall rises behind the headhouse, ringed by plant.
    m.box(29.4, 65, 13.3, 30, 60, 5.4, WHITE, top=ROOF, bottom=False)
    m.edge(rectangle(29.4, 65, 29.6, 59.6), 18.75, .16, STEEL, 4)
    for i in range(8):
        y = 25+i*9.3
        m.box(10.3, y, 13.45, 4.6, 6.6, 2.5+(i % 3)*.4, UNIT, bottom=False)
        if m.detail:
            for q in (-1.6, 1.6):
                m.column(10.3, y+q, 15.95+(i % 3)*.4, 1.15, .3, "6c7476", 10)
    for i, (x, y, w, d) in enumerate(((20, 21, 7, 9), (29, 20, 6, 12), (38, 24, 8, 7), (39.5, 15, 5, 6))):
        m.box(x, y, 13.3, w, d, 2.7+i % 2, UNIT, bottom=False)
    # Four round cooling fans in one long tray.
    m.box(12, 113, 13.4, 6.4, 20, 2.7, UNIT, bottom=False)
    for i in range(4):
        m.column(12, 105.7+i*4.9, 16.1, 1.95, .45, "7a8385", 12 if m.detail else 6)
    for i, (x, y) in enumerate(((-15, 64), (-15, 133), (-15, 180), (-15, 262), (-15, 304),
                                (15, 137), (15, 198), (15, 216), (15, 248), (15, 316))):
        h = STRIPS[3 if x < 0 else 5][2]
        m.box(x, y, h, 3, 9, 1.9, UNIT, bottom=False)
        if m.detail:
            m.box(x+(3.4 if i % 2 else -3.4), y+2, h, 1.8, 4.2, 1.3, UNIT, bottom=False)
            m.box(x, y-6.2, h+.3, 1, 3.8, .7, STEEL, bottom=False)
    if m.detail:
        for i, (a, b, h) in enumerate(STRIPS):
            for y in (119, 187.9, 249.2):
                if not any(k == i and p <= y <= r for k, p, _, r in COURTS):
                    m.box((a+b)/2, y, h, b-a, .22, .12, "a3a29e", bottom=False)


def build(m):
    headhouse(m)
    street(m)
    sheds(m)
    gantries(m)
    ends(m)
    courts(m)
    promenade(m)
    plaza(m)
    rooftop(m)
