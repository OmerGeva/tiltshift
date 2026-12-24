"""East Sixth Street, north side of the 300 block · Austin, Texas.

Eight party-wall buildings, 300 to 324, that share one municipal footprint.
Local x runs east along Sixth Street and y runs north to the alley.
"""
from art import ashlar, brick, clear_glass, glass, lit, metal, pavement, standing_seam, warm, washed, window
from details import archway, sash
from architecture import marquee, mechanical

PLACE = {'name': 'East Sixth Street, 300 Block',
 'at': [-97.7397671, 30.2675215],
 'angle': -17.6,
 'group': 'building',
 'order': 60,
 'view': [1, -7, 4.5, 19.3, 50, 2],
 'detail': 67,
 'replace': [[0.2, -1, 3, 3]],
 'anchor': [0, -20, 12.6]}

G = -.7       # Sixth Street sidewalk relative to the ground at the origin
F = -20.5     # Sixth Street building line
B = 19.4      # alley
LOW = -3

DARK = glass("38424b")
ROOM = window("574c41")
BAR = warm("6a4a30")
INK = metal("33363a")
WHITE = "efece3"
MEMBRANE = "c9c9c4"
STEEL = metal("a3a8a8")


def shell(m, x0, x1, y0, y1, level, paint, roof=MEMBRANE, lip=.35, coping=None, t=.28):
    """Walls, coping and a recessed roof. level(x, y) follows the measured slope."""
    out = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inn = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    up = lambda p, d=0: (*p, G+level(*p)+d)
    for i in range(4):
        a, b, c, d = out[i], out[(i+1) % 4], inn[(i+1) % 4], inn[i]
        m.quad((*a, LOW), (*b, LOW), up(b, lip), up(a, lip), paint)
        m.quad(up(a, lip), up(b, lip), up(c, lip), up(d, lip), coping or paint)
        m.quad(up(c), up(d), up(d, lip), up(c, lip), coping or paint)
    m.quad(*[up(p) for p in inn], roof)


def shed(m, x0, x1, y0, y1, level, paint, roof, base=LOW):
    """A closed volume under one pitched plane."""
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    up = lambda q: (*q, G+level(*q))
    for i in range(4):
        a, b = p[i], p[(i+1) % 4]
        m.quad((*a, base), (*b, base), up(b), up(a), paint)
    m.quad(*[up(q) for q in p], roof)


def ramp(y0, z0, y1, z1):
    return lambda x, y: z0+(z1-z0)*(y-y0)/(y1-y0)


def lean(x0, z0, x1, z1):
    return lambda x, y: z0+(z1-z0)*(x-x0)/(x1-x0)


def awning(m, w, s, z, width, depth, fall, paint):
    """Sloped fabric with a valance and closed ends."""
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z-fall, depth), w.pt(b, z-fall, depth), w.pt(b, z, .05), w.pt(a, z, .05), paint)
    m.quad(w.pt(a, z-fall-.35, depth), w.pt(b, z-fall-.35, depth),
           w.pt(b, z-fall, depth), w.pt(a, z-fall, depth), paint)
    m.quad(w.pt(a, z-fall-.35, .05), w.pt(b, z-fall-.35, .05),
           w.pt(b, z-fall-.35, depth), w.pt(a, z-fall-.35, depth), paint)
    m.tri(w.pt(a, z-fall, .05), w.pt(a, z-fall, depth), w.pt(a, z, .05), paint)
    m.tri(w.pt(b, z-fall, depth), w.pt(b, z-fall, .05), w.pt(b, z, .05), paint)


def cornice(m, w, z, paint, bracket, n, peak=False):
    """Pressed-metal cornice with a frieze, brackets and end blocks."""
    s = w.length/2
    w.box(s, z-.62, w.length-.06, .16, .3, paint, .1)
    w.box(s, z-.06, w.length-.02, .62, .26, paint, .27)
    if peak:
        for u in (.25, w.length-.25) + ((s,) if n > 5 else ()):
            w.box(u, z+.2, .42, .5, .3, paint, .26)
    if m.detail:
        for i in range(n):
            w.box(.3+(w.length-.6)*i/(n-1), z-.62, .19, .4, .58, bracket, .24)


def round_opening(m, w, s, z, width, h, fill, trim, band=.2):
    """Round-headed ground floor opening with a painted archivolt."""
    n = 10 if m.detail else 5
    w.arch(s, z, width+2*band, h+band, trim, .05, n)
    w.arch(s, z, width, h, fill, .09, n)
    if m.detail:
        w.panel(s, z, .07, h, INK, .13)
        w.panel(s, z+h-width/2, width, .09, INK, .13)


def unit(m, x, y, z, w, d, h, vents=1):
    if m.detail:
        mechanical(m, x, y, G+z, w, d, h, STEEL, vents=vents)
    else:
        m.box(x, y, G+z, w, d, h, STEEL, bottom=False)


def monroe(m):
    """300, at San Jacinto. Cream brick, dark metal cornice, three arches."""
    cream, slate = brick("d8c596"), metal("4b5054")
    shell(m, -42.2, -36, F, -11.8, lambda x, y: 9.6, cream, lip=.12)
    shell(m, -42.2, -36, -11.8, 8.4, ramp(-11.8, 9, 8.4, 8.7), cream, lip=.3)
    # The taller block at the alley also covers the rear of the next lot.
    shell(m, -42.2, -31.1, 8.4, B, lambda x, y: 11.7, brick("bfae8d"), lip=.18)
    w = m.wall((-42.2, F), (-36, F))
    cornice(m, w, G+9.55, slate, slate, 5)
    w.panel(4.2, G+.15, 3.8, 4.35, "6c7377", .03)
    for i, s in enumerate((1.2, 3.25, 5.05)):
        round_opening(m, w, s, G+.2, 1.35, 3.75, BAR if i == 1 else DARK, slate if i else "b9a679")
        sash(w, s-.05, G+5.35, .98, 2.5, ROOM if i == 2 else DARK, slate)
        if m.detail:
            w.box(s-.05, G+5.3, 1.35, .42, .07, INK, .2)
            for j in range(6):
                w.panel(s-.6+j*.22, G+5.37, .035, .75, INK, .4)
    # San Jacinto side, simplified from the survey note of a detailed brick cornice.
    side = m.wall((-42.2, 8.4), (-42.2, F))
    side.box(side.length/2, G+8.55, side.length-.1, .22, .3, cream, .1)
    if m.detail:
        for j in range(24):
            side.box(.8+j*1.18, G+8.2, .3, .16, .35, cream, .08)
    for j, s in enumerate((3, 7.4, 11.8, 16.2, 20.6, 25.6)):
        sash(side, s, G+5.3, 1, 2.4, ROOM if j in (1, 4) else DARK, slate)
        if j in (1, 3, 5):
            round_opening(m, side, s, G+.45, 1.4, 3.4, BAR if j == 5 else DARK, "b9a679")
    rear = m.wall((-42.2, B), (-42.2, 8.4))
    for z in (2.9, 6, 9):
        for j in range(3):
            sash(rear, 1.9+3.6*j, G+z, 1.15, 1.9, ROOM if (z, j) == (6, 0) else DARK, "8a8272", arched=False)


def dittlinger(m):
    """302 and 304. White painted brick, six arches and ochre hood moulds."""
    white, ochre = brick(WHITE), "dda035"
    level = ramp(F, 9.4, B, 8.45)
    shell(m, -36, -31.1, F, 8.4, level, white, lip=.25)
    shell(m, -31.1, -22.3, F, B, level, white, lip=.25)
    w = m.wall((-36, F), (-22.3, F))
    cornice(m, w, G+9.6, WHITE, ochre, 9, peak=True)
    w.panel(6.85, G-.1, 13.5, .75, ochre, .04)
    for i in range(6):
        s = 1.25+2.24*i
        round_opening(m, w, s, G+.62 if i < 3 else G+.2, 1.45, 3.05 if i < 3 else 3.47,
                      BAR if i in (1, 4) else DARK, ochre, .24)
        sash(w, s, G+5.35, 1.02, 2.55, ROOM if i in (0, 3) else DARK, ochre)
    w.box(6.85, G+4.42, 13.4, 1.05, .1, metal("b5b0a6"), .52)
    # Plain cloth on raked poles above the canopy, without emblems.
    for i, tint in enumerate(("355c94", "b8423a", "c9792e", "3b4653")):
        s = 3.1+i*2.6
        a, b = w.pt(s, G+4.55, .15), w.pt(s+.35, G+5.95, 1.5)
        m.wire(a, b, .03, INK)
        c = tuple(p+(q-p)*.45 for p, q in zip(a, b))
        m.quad(c, b, (b[0], b[1], b[2]-1.05), (c[0], c[1], c[2]-.85), tint)
        m.quad((c[0], c[1], c[2]-.85), (b[0], b[1], b[2]-1.05), b, c, tint)


def rooster(m):
    """306. Smooth pale front with three plain windows."""
    pale = "e8e2d4"
    shell(m, -22.3, -13.6, F, B, ramp(F, 9.15, B, 7.45), pale, roof=standing_seam("b9bcb8"), lip=.15)
    w = m.wall((-22.3, F), (-13.6, F))
    w.box(4.35, G+8.9, 8.64, .34, .62, "aaa79f", .14)
    for i in range(3):
        sash(w, 1.8+2.55*i, G+5.75, 1.15, 2.2, ROOM if i == 1 else DARK, "55534f", arched=False)
    w.box(4.35, G+4.1, 8.5, 1.3, .13, metal("8e8d88"), .64)
    w.panel(4.35, G+3.05, 8.1, .95, "77766f", .05)
    for i in range(3):
        w.panel(1.7+2.65*i, G+.2, 2.25, 2.75, BAR if i == 1 else DARK, .07)


def platt(m):
    """310. Red brick with three stone-trimmed arches."""
    red, stone = brick("a34a35"), ashlar("d7c39b")
    level = ramp(F, 10.3, B, 9.5)
    shell(m, -13.6, 0, F, B, level, red, lip=.3)
    w = m.wall((-13.6, F), (0, F))
    # Corbelled brick cornice.
    w.box(6.8, G+10.3, 13.56, .42, .62, red, .18)
    w.box(6.8, G+9.72, 13.56, .2, .16, red, .08)
    if m.detail:
        for j in range(27):
            w.box(.4+j*.492, G+9.88, .2, .26, .42, red, .12)
    for i in range(3):
        s = 2.35+4.45*i
        r, spring = 1.6, G+6.75
        n = 14 if m.detail else 7
        archway(w, s, spring, r, .42, .16, stone, stone, .18, n)
        w.panel(s, G+5.2, 3.2, 1.55, "eeeae0", .06)
        w.arch(s, G+5.2, 3.2, 3.15, "eeeae0", .06, n)
        # Grouped sashes. The same panes are lit at both scales.
        for j in range(4):
            u = s+(j-1.5)*.76
            for k in range(2):
                on = (i, j, k) in ((0, 2, 0), (1, 1, 1), (2, 0, 0), (2, 1, 0))
                if m.detail:
                    w.panel(u, G+5.32+k*.78, .62, .68, ROOM if on else DARK, .1)
                elif on:
                    w.panel(u, G+5.32+k*.78, .62, .68, ROOM, .12)
            if m.detail:
                w.panel(u, G+6.9, .62, 1.12 if j in (1, 2) else .55, DARK, .1)
        if not m.detail:
            w.panel(s, G+5.32, 2.9, 1.46, DARK, .1)
            w.panel(s, G+6.9, 2, .9, DARK, .1)
        w.box(s, G+5.02, 3.7, .3, .18, stone, .1)
        w.panel(s, G+.15, 3.55, 3.7, brick("6e3a26"), .05)
        for j in range(4 if m.detail else 0):
            w.panel(s+(j-1.5)*.86, G+.3, .66, 2.5, "8a4c2e", .09)
            w.panel(s+(j-1.5)*.86, G+1.35, .46, 1.3, BAR if (i, j) in ((0, 1), (1, 2)) else DARK, .12)
    w.box(4.55, G+4.15, 8.7, 1.25, .14, metal("8c4038"), .62)
    awning(m, w, 11.2, G+4.35, 3.8, 1.35, .95, "2c3440")
    for i in range(4 if m.detail else 2):
        w.box(.3+i*(4.35 if m.detail else 13), G+.1, .5, .16, 9.5, red, .06)


def pub(m):
    """314. One brick storey with a covered roof terrace."""
    tan = brick("b79a68")
    shell(m, 0, 6.4, F, 8.1, ramp(F, 5.35, 8.1, 4.7), tan, roof="8d8a83", lip=.35)
    w = m.wall((0, F), (6.4, F))
    if m.detail:
        for j in range(15):
            w.box(.35+j*.41, G+5.05, .18, .18, .3, tan, .08)
    awning(m, w, 3.2, G+4.3, 6.2, 1.7, 1, "2b3a50")
    for i in range(3):
        w.panel(1.2+2*i, G+.2, 1.7, 3, BAR if i == 1 else DARK, .06)
    # Dark roll-down sheeting under a single-slope metal roof.
    y0, y1 = F+.35, -1.6
    roof = ramp(y0, 9.05, y1, 7.85)
    shed(m, .12, 6.3, y0, y1, lambda x, y: roof(x, y)-.14, metal("34383c"), INK, base=G+5.75)
    for d, tint in ((0, standing_seam("b4b9b9")),):
        p = [(.05, y0-.3), (6.38, y0-.3), (6.38, y1+.2), (.05, y1+.2)]
        m.quad(*[(*q, G+roof(*q)) for q in p], tint)
        m.quad((*p[0], G+roof(*p[0])-.2), (*p[1], G+roof(*p[1])-.2),
               (*p[1], G+roof(*p[1])), (*p[0], G+roof(*p[0])), INK)
        m.quad((*p[2], G+roof(*p[2])-.2), (*p[3], G+roof(*p[3])-.2),
               (*p[3], G+roof(*p[3])), (*p[2], G+roof(*p[2])), INK)
    t = m.wall((.12, y0), (6.3, y0))
    for i in range(3):
        t.panel(1.1+2*i, G+6.15, 1.75, 2.1, ROOM if i == 2 else glass("23282e"), .05)
    # Open yard behind, shaded by one tree.
    m.tree(3.2, 13.4, G+1.1, 9.2, "Pecan")


def charles(m):
    """316, the St. Charles House of 1871. Three storeys with blue shutters."""
    buff, blue = brick("cdb585"), "3b5f9c"
    shell(m, 6.4, 14.3, F, .6, ramp(F, 11.35, .6, 10.55), buff, lip=.3)
    shed(m, 7.3, 14.3, .6, 16.8, lean(7.3, 7.15, 14.3, 8.6), brick("9c8a6c"), standing_seam("b0413d"))
    w = m.wall((6.4, F), (14.3, F))
    w.box(3.95, G+11.2, 7.86, .36, .45, buff, .15)
    w.box(3.95, G+10.42, 7.86, .2, .14, buff, .08)
    w.box(3.75, G+11.65, 3.7, .36, .42, buff, .15)
    if m.detail:
        for j in range(15):
            w.box(.35+j*.514, G+10.56, .22, .28, .62, buff, .12)
    for i in range(3):
        s = 1.6+2.38*i
        for k, z in enumerate((4.95, 8.05)):
            on = (i, k) in ((0, 1), (2, 0))
            sash(w, s, G+z, .92, 2, ROOM if on else DARK, WHITE, arched=False)
            for side in (-1, 1):
                w.panel(s+side*.79, G+z+.02, .42, 2, blue, .1)
            if m.detail:
                w.box(s, G+z+2.12, 1.25, .2, .17, buff, .08)
    awning(m, w, 2.9, G+4.45, 5, 1.1, .85, "b3322f")
    w.panel(1.35, G+.2, 1.6, 2.9, DARK, .06)
    w.panel(3.7, G+.2, 1.9, 2.9, BAR, .06)
    round_opening(m, w, 6.65, G+.15, 1.55, 3.55, DARK, buff, .16)


def ritz(m):
    """320, the former Ritz. Blended brick, streamlined canopy, blank blade sign."""
    blend, red, green = brick("c99f6c"), "a83a34", metal("3a7a62")
    shell(m, 14.3, 28.2, F, -16.8, lambda x, y: 11.25, blend, lip=.25)
    # The low roof over the auditorium curves across its width.
    bow = ((14.3, 0), (17.5, .42), (21.4, .72), (25, .36), (28.2, 0))
    y = (-16.8, -7, 12.6)
    side = (10.45, 9.55, 8.95)
    for j in range(2):
        for (a, p), (b, q) in zip(bow, bow[1:]):
            m.quad((a, y[j], G+side[j]+p), (b, y[j], G+side[j]+q),
                   (b, y[j+1], G+side[j+1]+q), (a, y[j+1], G+side[j+1]+p), "dcdcd6")
        for x, sign in ((14.3, -1), (28.2, 1)):
            a, b = (y[j+1], y[j]) if sign < 0 else (y[j], y[j+1])
            za, zb = (side[j+1], side[j]) if sign < 0 else (side[j], side[j+1])
            m.quad((x, a, LOW), (x, b, LOW), (x, b, G+zb), (x, a, G+za), blend)
    for (a, p), (b, q) in zip(bow, bow[1:]):
        m.quad((b, y[2], G+8.6), (a, y[2], G+8.6), (a, y[2], G+side[2]+p), (b, y[2], G+side[2]+q), blend)
    shell(m, 14.3, 28.2, 12.6, 19, lambda x, y: 8.7, blend, lip=.2)
    w = m.wall((14.3, F), (28.2, F))
    for s in (7.05,):
        w.box(s, G+.2, .22, .16, 11.2, "8d6a45", .06)
    for i in range(3):
        for k, z in enumerate((4.75, 8)):
            s = 1.75+1.85*i
            w.panel(s, G+z-.08, .88, 1.66, red, .05)
            w.panel(s, G+z, .7, 1.5, ROOM if (i, k) == (1, 0) else DARK, .09)
    for i, s in enumerate((8.7, 12.4)):
        w.panel(s, G+8, .78, 2.05, red, .05)
        w.panel(s, G+8, .62, 1.4, DARK, .09)
        w.panel(s, G+5.3, .8, .9, red, .05)
        w.panel(s, G+5.38, .62, .74, ROOM if i else DARK, .09)
    w.box(3.6, G+3.25, 4.9, .7, .65, "25272a", .36)
    w.panel(3.6, G+.2, 4.7, 2.9, "6d2b29", .05)
    w.panel(2.4, G+.95, 1.7, 1.6, DARK, .09)
    w.panel(5, G+.2, 1.4, 2.8, DARK, .09)
    w.panel(10.4, G+.1, 5.9, 3.2, "3a2526", .05)
    for i in range(4):
        w.panel(8.4+1.34*i, G+.15, 1.05, 2.6, BAR if i in (1, 2) else DARK, .09)
    marquee(w, 10.35, G+3.4, 6.3, 2.1, .85, green, "c8473b", bulbs=6)
    # The projecting sign keeps its outline and colors, with no lettering.
    s = 10.05
    w.box(s, G+4.9, .46, 1.35, 7.3, green, 1.1)
    w.box(s, G+4.6, .4, .95, .3, green, 1.1)
    w.box(s, G+12.2, .4, .95, .3, green, 1.1)
    w.box(s, G+5.4, .54, .85, 6.3, washed("c23a31"), 1.1)
    if m.detail:
        for d in (.5, 1.7):
            w.box(s, G+5, .52, .06, 7.1, lit("ff6a4d"), d)
    # Kitchen exhaust seen above the parapet and the larger rooftop units.
    m.box(15.25, -16.9, G+11.2, 1, 3.8, 2.6, STEEL, bottom=False)
    m.column(17.6, -18.6, G+11.2, .55, 1.4, STEEL, 10 if m.detail else 6)
    unit(m, 25, -18.7, 11.2, 2.7, 1.8, 1.3)


def cactus(m):
    """324, at Trinity. A storefront below a wraparound roof terrace."""
    clay, grey, sand = "bf6240", ashlar("8f8d87"), "dccb9d"
    end = 42.5
    shell(m, 28.2, end, F, 18.7, lambda x, y: 5.05, sand, roof="a9a69d", lip=.3)
    m.box((end+45)/2, 13.2, LOW, 2.5, 10.8, 3.2+G-LOW, "a9a08e", bottom=False, top=False)
    shed(m, end, 45, 7.8, 18.6, lean(end, 4.45, 45, 3.2), "a9a08e", standing_seam("c0c4c2"), base=G+3.1)
    # Enclosed bar, higher where it meets the theater.
    shed(m, 28.22, 37.5, -13.4, 1, lean(28.2, 11.35, 37.5, 9.7), "77736a", standing_seam("aeb2ae"), base=G+5)
    shed(m, 28.22, 37.5, 1, 6.3, lambda x, y: 9.6, "77736a", "9b9c97", base=G+5)
    shed(m, 28.22, 31.2, 6.3, 18.4, lean(28.2, 8.4, 31.2, 5.6), "8a857a", standing_seam("9b9f9c"), base=G+5)
    # Terrace canopy, an L of translucent panels on a slim steel frame.
    top = G+9.1
    for x, y, w, d in ((35.35, (F-13.4)/2, 14.3, -13.4-F), (40, -4.4, 5, 18)):
        m.box(x, y, top, w, d, .1, clear_glass("b7c7ca"), bottom=False)
    ribs = 13 if m.detail else 5
    for i in range(ribs):
        x = 28.4+13.95*i/(ribs-1)
        m.box(x, (F-13.4)/2, top-.16, .13, -13.4-F, .3, STEEL)
    ribs = 15 if m.detail else 5
    for i in range(ribs):
        m.box(40, -13+17.4*i/(ribs-1), top-.16, 5, .13, .3, STEEL)
    m.box(35.35, F+.12, top-.3, 14.3, .22, .42, INK)
    m.box(end-.12, (F+4.6)/2, top-.3, .22, 4.6-F, .42, INK)
    for x in (28.5, 33, 37.6, 42.3):
        m.box(x, F+.25, G+5.3, .22, .22, 3.6, INK, top=False, bottom=False)
    for y in (-14.4, -8.2, -2, 4.4):
        m.box(42.3, y, G+5.3, .22, .22, 3.6, INK, top=False, bottom=False)
    bar = m.wall((28.3, -13.4), (37.5, -13.4))
    for i in range(4):
        bar.panel(1.3+2.2*i, G+5.5, 1.8, 2.7, BAR if i in (0, 2) else DARK, .05)
    bar = m.wall((37.5, -13.4), (37.5, 6.3))
    for i in range(6):
        bar.panel(1.8+3.2*i, G+5.5, 2.5, 2.7, BAR if i in (1, 4) else DARK, .05)
    front, east = m.wall((28.2, F), (end, F)), m.wall((end, F), (end, 7.8))
    for w, bays, lights in ((front, 6, (1, 4)), (east, 9, (0, 3, 7))):
        n = w.length
        w.box(n/2, G+5, n, .4, .32, grey, .15)
        w.panel(n/2, G+.05, n-.3, 4, clay, .04)
        step = (n-1.2)/bays
        for i in range(bays):
            s = .6+step*(i+.5)
            w.panel(s, G+.65, step-.36, 2.15, BAR if i in lights else DARK, .09)
            w.panel(s, G+3, step-.36, .8, DARK, .09)
        for s in (.35, n/2, n-.35):
            w.box(s, G-.2, .66, .26, 5.2, grey, .08)
        if m.detail:
            for j in range(round(n/.42)):
                w.box(.25+j*.42, G+4.78, .17, .2, .2, grey, .1)
        # Terrace rail.
        w.box(n/2, G+6.28, n, .07, .07, INK, -.15)
        if m.detail:
            for j in range(round(n/.55)):
                w.panel(.2+j*.55, G+5.35, .05, .95, INK, -.13)
    front.box(3.7, G+3.95, 7, 1.1, .1, INK, .54)
    for x, y in ((31, -17), (39.8, -17), (39.8, -5)):
        m.light(x, y, G+8.4, 5, "ffb56e")
    for x in (33.6, 37, 40.2):
        unit(m, x, 8.6, 5.05, 2.2, 2.1, 1.05)
    unit(m, 38.6, 13.4, 5.05, 2.6, 2.2, 1)


def alley(m):
    """Service doors and a few high windows on the plain rear walls."""
    for x0, x1, y, n, on in ((-42.2, -31.1, B, 3, 1), (-31.1, -22.3, B, 3, 5),
                             (-22.3, -13.6, B, 3, 0), (-13.6, 0, B, 4, 2),
                             (14.3, 28.2, 19, 3, 5), (28.2, 42.5, 18.7, 4, 6)):
        w = m.wall((x1, y), (x0, y))
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            if i % 2 == 0:
                w.panel(s, G+1, 1.5, 2.6, INK, .05)
            if y == B:
                w.panel(s, G+5.4, 1.2, 1.5, ROOM if i == on else DARK, .05)


def build(m):
    monroe(m)
    dittlinger(m)
    rooster(m)
    platt(m)
    pub(m)
    charles(m)
    ritz(m)
    cactus(m)
    alley(m)
    # The municipal walk stops at the awning line. Carry it to the doorsteps.
    with m.drape():
        for x0, x1, y in ((-35.4, -13.6, -21.3), (-13.8, -1.1, -21.9), (-.1, 6.5, -22.3), (20.9, 28.3, -22.9)):
            m.quad((x0, y, .15), (x1, y, .15), (x1, F+.1, .15), (x0, F+.1, .15), pavement("c6c0b7"))
    # Rooftop equipment located from isolated lidar returns above each roof.
    for x, y, z, w, d, h in ((-39.6, -1.6, 8.85, 2.6, 2, 2.6), (-36.9, 4.6, 8.75, 1.9, 1.8, 2.7),
                             (-32.6, .1, 8.95, 3, 1.8, 1.6), (-26.4, -3.6, 9, 1.9, 1.8, 2),
                             (-24.6, 9.6, 8.7, 2.7, 1.9, 1.6), (-9, -4.4, 9.95, 1.7, 2, 1.35),
                             (-6.4, 6.6, 9.75, 1.7, 1.9, 1.25), (21.6, -8.4, 10.25, 2.4, 2, 1.1)):
        unit(m, x, y, z, w, d, h)
    for x in (-39, -29, -18, -9, -2.4, 10, 24.4, 35):
        m.light(x, F-1.5, G+3.2, 4.2, "ffb56e")
