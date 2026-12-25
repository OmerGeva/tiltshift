"""282 Newbury Street, a five-storey 1920s apartment house at Gloucester Street.

The outline, light well, roof, parapet and penthouses follow Boston's 3D survey.
The bay rhythm, trim and garden are an original simplification.
Local +Y faces Newbury Street and -X faces Gloucester Street.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, rectangle, window

PLACE = dict(name="282 Newbury Street", at=[-71.0838348, 42.3489576], angle=20.55,
             group="building", view=[0, 1.5, 8.6, 19.72, 57, 138], detail=70,
             replace=[[(-6.0, -13.2), (6.6, -13.2), (6.6, -4.9), (4.2, -4.9),
                       (4.2, 4.3), (6.6, 4.3), (6.6, 13.2), (-6.0, 13.2)]])

BRICK = brick("c6a785")
STONE = ashlar("e5dac3")
TRIM = "efe6d3"
SHADE = "c9bca2"
COPPER = metal("8ba393")
SASH = "f1ece0"
BLIND = "d9d4c8"
DARK = glass("4c5963")
LIT = window("5b625f")
IRON = "33383a"
GRATE = "62676a"
ROOF = "c9c5bc"
MAROON = "7b2c3a"
WOOD = "5f4334"
HEDGE = "5f8b4c"
LAWN = "8fae69"
WALK = brick("b3674e")

# Survey corners in local metres.
W, E, S, N = -6.42, 7.0, -13.6, 13.65
WELL_X, WELL_S, WELL_N = 4.55, -4.55, 3.95
ROOF_Z, PARAPET = 18.73, 19.48
# Recessed fire-escape bay on Gloucester, measured south from the corner.
R0, R1, RECESS = 12.6, 14.9, 1.15
BASE, BELT, CORNICE = 1.6, 5.1, 17.45
SILLS = [5.8, 8.95, 12.1, 15.3]
HEAD = 1.8

FRONT = [(1.15, 1), (2.95, 1), (5.38, 2), (8.04, 2), (10.47, 1), (12.27, 1)]
SIDE = [2.6, 5.0, 7.3, 9.4, 11.4, 16.2, 18.3, 20.4, 22.55, 24.7]


def occupied(face, floor, bay):
    """The same scattered rooms are lit in both levels of detail."""
    return (face*31 + floor*17 + bay*23 + floor*bay*7) % 11 < 3


def pane(face, floor, bay):
    return LIT if occupied(face, floor, bay) else DARK


def street_band(m, z, top, out, paint, split=False):
    """A course around both street fronts, mitred at the corner."""
    end = N-R0 if split else S
    ring = [(E, N-.05), (E, N+out), (W-out, N+out), (W-out, end), (W+.05, end), (W+.05, N-.05)]
    m.prism(ring, z, top, paint, bottom=True)
    if split:
        y0, y1 = S, N-R1
        m.prism([(W-out, y0), (W+.05, y0), (W+.05, y1), (W-out, y1)], z, top, paint, bottom=True)


def sash(w, s, z, width, h, paint, seed=0, out=.05, sill=True):
    """Six-over-one double-hung window."""
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h, paint, out)
        return
    w.panel(s, z-.06, width+.17, h+.12, SASH, out)
    w.panel(s, z+.04, width-.03, h-.08, paint, out+.03)
    if seed % 3 == 0 and paint is DARK:
        w.panel(s, z+h*(.62 if seed % 2 else .5), width-.05, h*(.36 if seed % 2 else .47), BLIND, out+.045)
    w.panel(s, z+h*.49, width, .07, SASH, out+.06)
    for k in (-1, 1):
        w.panel(s+k*width/6, z+h*.52, .035, h*.45, SASH, out+.06)
    w.panel(s, z+h*.75, width, .035, SASH, out+.068)
    if sill:
        w.box(s, z-.2, width+.3, .24, .14, TRIM, .04)


def lintel(w, s, z, width):
    """Pale key and end blocks set in a flat brick arch."""
    for d, a in ((0, .19), (-width/2-.1, .15), (width/2+.1, .15)):
        w.panel(s+d, z+.05, a, .36 if not d else .22, TRIM, .055)


def paired(w, s, z, width, h, paints, seed, surround=False):
    """One opening with one or two sashes and a stone mullion."""
    m = w.model
    n = len(paints)
    span = width if n == 1 else 2*width+.17
    if surround:
        w.panel(s, z-.04, span+.62, h+.38, TRIM, .045)
        if m.detail:
            w.panel(s, z+h+.2, span+.42, .06, SHADE, .06)
    for i, paint in enumerate(paints):
        sash(w, s+(i-(n-1)/2)*(width+.17), z, width, h, paint, seed+i, .07 if surround else .05, not surround)
    if m.detail and not surround:
        lintel(w, s, z+h, span)


def arched(w, s, z, width, h, paint, out):
    w.arch(s, z-.1, width+.44, h+.34, TRIM, out, 8 if w.model.detail else 4)
    w.arch(s, z, width, h, paint, out+.035, 8 if w.model.detail else 4)
    if w.model.detail:
        w.panel(s, z+h-width*.52, width, .075, SASH, out+.06)
        w.panel(s, z+h*.36, width, .065, SASH, out+.06)
        for k in (-1, 1):
            w.panel(s+k*width/6, z+h*.38, .035, h*.62-width*.52, SASH, out+.06)
        w.box(s, z-.23, width+.36, .24, .14, TRIM, out)


def balustrade(w, s0, s1, z, h, out, depth=.3):
    """Open stone balusters between two rails."""
    m = w.model
    s, length = (s0+s1)/2, s1-s0
    w.box(s, z, length, depth, .16, TRIM, out)
    w.box(s, z+h-.17, length, depth+.06, .17, TRIM, out)
    if not m.detail:
        w.box(s, z+.16, length, .1, h-.33, SHADE, out)
        return
    n = max(3, round(length/.31))
    for i in range(n):
        x, y = w.xy(s0+(i+.5)*length/n, out)
        mid = z+.16+(h-.33)*.42
        m.column(x, y, z+.16, .06, mid-z-.16, TRIM, 5, .1, False)
        m.column(x, y, mid, .1, z+h-.17-mid, TRIM, 5, .05, False)


def shell(m):
    y0, y1 = N-R0, N-R1
    recess = [(W, y0), (W+RECESS, y0), (W+RECESS, y1), (W, y1)]
    outline = [(W, S), (E, S), (E, WELL_S), (WELL_X, WELL_S), (WELL_X, WELL_N), (E, WELL_N), (E, N), (W, N)]
    m.prism(outline+recess, BASE, CORNICE, BRICK, cap=False)
    m.quad(*[(*p, CORNICE) for p in recess], SHADE)
    m.prism(outline, CORNICE, ROOF_Z, BRICK, cap=ROOF)
    # Limestone plinth on the streets. Brick reaches the ground at the rear.
    m.prism([(W-.07, S), (E, S), (E, WELL_S), (WELL_X, WELL_S), (WELL_X, WELL_N), (E, WELL_N),
             (E, N+.07), (W-.07, N+.07)], -.35, BASE, STONE)
    # The limestone ground floor on Newbury turns a short way round the corner.
    m.prism([(E, N-.02), (E, N+.07), (W-.07, N+.07), (W-.07, N-.42), (W+.05, N-.42), (W+.05, N-.02)],
            BASE, BELT, STONE, cap=False)
    street_band(m, BASE, BASE+.16, .15, TRIM, True)
    street_band(m, BELT, BELT+.2, .16, TRIM, True)
    street_band(m, BELT+.2, BELT+.42, .29, TRIM, True)
    street_band(m, 14.82, 15.06, .15, TRIM, True)
    street_band(m, 17.4, 17.72, .12, TRIM)
    street_band(m, 17.72, 17.98, .38, TRIM)
    street_band(m, 17.98, 18.2, .66, TRIM)
    street_band(m, 18.2, 18.29, .7, COPPER)


def parapet(m):
    north, west = m.wall((E, N), (W, N)), m.wall((W, N), (W, S))
    opens = {0: [(3.95, 6.53), (6.89, 9.47)], 1: [(2.3, 5.5), (21.8, 25.0)]}
    z, h = ROOF_Z, PARAPET-ROOF_Z
    for i, w in enumerate((north, west)):
        at = 0 if i == 0 else .5
        for a, b in opens[i]:
            w.box((at+a)/2, z, a-at, .5, h-.09, BRICK, -.25)
            balustrade(w, a, b, 18.42, PARAPET-18.42, -.13)
            at = b
        w.box((at+w.length)/2, z, w.length-at, .5, h-.09, BRICK, -.25)
        if m.detail:
            edges = [0] + [v for pair in opens[i] for v in pair] + [w.length]
            for a, b in zip(edges[::2], edges[1::2]):
                w.box((a+b)/2, PARAPET-.09, b-a, .6, .09, COPPER, -.25)
    # Thin metal edge at the light well, party wall and alley.
    ring = [(W+.5, S), (E, S), (E, WELL_S), (WELL_X, WELL_S), (WELL_X, WELL_N), (E, WELL_N), (E, N-.5)]
    if m.detail:
        for a, b in zip(ring, ring[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, ROOF_Z, w.length, .16, .13, COPPER, -.08)


def newbury(m):
    w = m.wall((E, N), (W, N))
    for f, z in enumerate(SILLS):
        for b, (s, n) in enumerate(FRONT):
            paints = [pane(0, f, b+i*3) for i in range(n)]
            paired(w, s, z, .93, HEAD if f < 3 else 1.72, paints, f*5+b*2, f == 3)
    # Arched ground-floor openings in the limestone front.
    for b, s in enumerate((1.15, 2.95, 10.47, 12.27)):
        arched(w, s, 2.35, .96, 2.05, pane(0, 7, b), .09)
        w.box(s, 1.02, 1.5, .34, .5, TRIM, .14)
        w.panel(s, .28, 1.05, .62, DARK, .09)
    for s in (4.35, 9.07):
        w.arch(s, 2.85, .6, 1.62, TRIM, .09, 6)
        w.arch(s, 2.95, .36, 1.42, DARK, .12, 6)
    # Toothed brick strips between the stone surrounds.
    for s, width in ((.28, .18), (2.05, .18), (3.8, .26), (9.62, .26), (11.37, .18), (13.14, .18)):
        w.panel(s, 2.3, width, 2.45, BRICK, .085)
        if m.detail:
            for k in range(5):
                w.panel(s, 2.42+k*.5, width+.13, .22, BRICK, .1)
    # Entrance, stair and a plain rounded awning.
    c = 6.71
    w.arch(c, 1.35, 2.75, 3.1, TRIM, .1, 10)
    w.arch(c, 1.35, 2.06, 2.7, WOOD, .14, 10)
    w.panel(c, 1.5, .8, 1.95, LIT, .17)
    if m.detail:
        for d in (-.76, .76):
            w.panel(c+d, 2.05, .3, 1.4, DARK, .17)
        for d in (-.5, .5):
            w.panel(c+d, 1.35, .09, 2.2, "4c342a", .18)
    n = 10 if m.detail else 6
    def arc(j, out):
        a = pi*j/n
        return w.pt(c-1.8*cos(a), 4.02+1.02*sin(a), out)
    for j in range(n):
        m.quad(arc(j, 1.45), arc(j+1, 1.45), arc(j+1, .08), arc(j, .08), MAROON)
        m.tri(w.pt(c, 4.02, 1.45), arc(j+1, 1.45), arc(j, 1.45), MAROON)
    for s, a in ((c-1.8, -1), (c+1.8, 1)):
        q = [w.pt(s, 3.77, .08), w.pt(s, 3.77, 1.45), w.pt(s, 4.02, 1.45), w.pt(s, 4.02, .08)]
        m.quad(*(q if a > 0 else q[::-1]), "6a2532")
    w.panel(c, 3.77, 3.6, .25, "6a2532", 1.45)
    m.light(*w.xy(c, .8), 3.5, 4.2, "ffc68a")
    # Third-to-fourth-storey balcony over the middle pairs.
    w.box(c, 11.02, 5.5, 1.0, .2, TRIM, .5)
    w.box(c, 10.86, 5.3, .8, .16, SHADE, .4)
    balustrade(w, c-2.7, c+2.7, 11.22, .88, .84, .22)
    for d in (-2.64, 2.64):
        w.box(c+d, 11.22, .2, .74, .88, TRIM, .45)
    if m.detail:
        w.box(c, 11.22, .28, .3, .92, TRIM, .84)
        for d in (-2.4, 0, 2.4):
            w.box(c+d, 10.5, .22, .55, .36, TRIM, .27)
            w.box(c+d, 10.2, .18, .3, .3, SHADE, .15)
        w.box(c+.12, 5.5, .1, .1, 5.0, "57483b", .08)


def gloucester(m):
    w = m.wall((W, N), (W, S))
    for f, z in enumerate(SILLS):
        for b, s in enumerate(SIDE):
            paired(w, s, z, .84, HEAD if f < 3 else 1.72, [pane(1, f, b)], f*3+b*2, f == 3)
    for b, s in enumerate(SIDE):
        short = b in (2, 7)
        arched(w, s, 2.95 if short else 2.35, .82, 1.5 if short else 2.1, pane(1, 6, b), .035)
        if b in (0, 1, 3, 6, 8):
            w.panel(s, .3, .85, .7, DARK, .09)
    # Doors in the recessed bay open onto iron fire-escape landings.
    back = m.wall((W+RECESS, N-R0), (W+RECESS, N-R1))
    for f, z in enumerate([1.8]+[q-.35 for q in SILLS]):
        sash(back, back.length/2, z, 1.0, 2.1, DARK if f % 3 else LIT, 1, .04, False)
    mid, half = 14.9, 4.25
    for z in (5.62, 8.62, 11.78, 14.94):
        if m.detail:
            w.box(mid, z-.07, 2*half, .92, .07, IRON, .5, GRATE)
            for d in (-half, 0, half):
                a, b = w.pt(mid+d*.97, z-.08, .98), w.pt(mid+d*.97, z-.85, .04)
                m.beam(a, b, .035, IRON, 4)
            for h in (.5, .98):
                corners = [w.pt(mid-half, z+h, .06), w.pt(mid-half, z+h, 1.0),
                           w.pt(mid+half, z+h, 1.0), w.pt(mid+half, z+h, .06)]
                for a, b in zip(corners, corners[1:]):
                    m.wire(a, b, .022, IRON)
            for i in range(25):
                s = mid-half+i*2*half/24
                m.wire(w.pt(s, z, 1.0), w.pt(s, z+.98, 1.0), .011 if i % 4 else .022, IRON)
        else:
            w.box(mid, z-.07, 2*half, .92, .07, IRON, .5, GRATE)
    if m.detail:
        # Iron gate across the lowest landing.
        for i in range(8):
            s = R0+.12+i*(R1-R0-.24)/7
            m.wire(w.pt(s, 1.76, -.12), w.pt(s, 4.2, -.12), .018, IRON)
        for z in (1.85, 3.0, 4.2):
            m.wire(w.pt(R0, z, -.12), w.pt(R1, z, -.12), .02, IRON)


def rear(m):
    """The alley and light-well bays are estimated from the unit plan."""
    walls = [(2, (W, S), (E, S), (1.6, 4.3, 6.7, 9.1, 11.8)),
             (3, (E, S), (E, WELL_S), (1.7, 4.5, 7.3)),
             (4, (E, WELL_S), (WELL_X, WELL_S), (1.25,)),
             (5, (WELL_X, WELL_S), (WELL_X, WELL_N), (1.5, 4.25, 7.0)),
             (6, (WELL_X, WELL_N), (E, WELL_N), (1.2,))]
    for k, a, b, bays in walls:
        w = m.wall(a, b)
        for f, z in enumerate([2.45]+SILLS):
            for i, s in enumerate(bays):
                sash(w, s, z, .86, 1.72, pane(k, f, i), f*3+i+k)
    w = m.wall((W, S), (E, S))
    w.panel(5.5, .1, 1.05, 2.05, "6d5a4a", .04)


def roof(m):
    # Two surveyed penthouses with the same pale membrane as the main roof.
    for x0, x1, y0, y1, top, door in ((-4.0, -.4, -1.05, 1.2, 20.85, 0), (1.35, 3.55, -3.62, -1.6, 21.08, 2)):
        x, y, wide, deep = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        m.box(x, y, ROOF_Z, wide, deep, top-.12-ROOF_Z, "b9b2a4", top=False, bottom=False)
        m.box(x, y, top-.12, wide+.16, deep+.16, .12, ROOF)
        if m.detail:
            w = m.walls(rectangle(x, y, wide, deep))[door]
            w.panel(w.length*.5, ROOF_Z+.1, .85, 1.72, "7d8483", .03)
    if not m.detail:
        return
    for x, y, h in ((-3.7, 6.3, 1.7), (-3.4, -7.6, 1.7), (4.9, -7.2, 1.6), (2.4, 2.1, .7)):
        m.column(x, y, ROOF_Z, .05, h, "8b8f8d", 6)
        m.column(x, y, ROOF_Z, .16, .1, "b9b7b0", 8, .1)
    for x, y in ((-.2, 4.6), (-.2, -4.9)):
        m.column(x, y, ROOF_Z, .22, .06, "8f8d86", 10)


def garden(m):
    """Railed planting beds on each side of a brick path."""
    front, c = 20.45, E-6.71
    a, b = c-1.3, c+1.3
    # Stoop: an upper landing, seven treads and square cheek blocks.
    m.box(c, 14.35, -.3, 2.6, 1.3, 1.65, STONE)
    steps = 7
    for i in range(steps):
        m.box(c, 15.0+(i+.5)*.31, -.3, 2.6, .31, 1.65-(i+1)*1.16/steps, STONE, bottom=False)
    for x in (a-.2, b+.2):
        m.box(x, 14.9, -.3, .42, 2.3, 1.62, STONE)
        m.box(x, 14.9, 1.32, .5, 2.4, .1, TRIM)
    m.box(c, (17.17+front)/2, -.3, 2.6, front-17.17, .5, WALK)
    for x0, x1 in ((W+.35, a-.02), (b+.02, E-.05)):
        x, wide = (x0+x1)/2, x1-x0
        m.box(x, (N+front)/2+.06, -.3, wide, front-N-.12, .62, "aaa79d", top=False)
        m.cap(rectangle(x, (N+front)/2+.06, wide, front-N-.12), .32, LAWN)
        m.box(x, front-.62, .32, wide-.5, .55, .62, HEDGE)
        if m.detail:
            inner = x1-.55 if x1 < c else x0+.55
            m.box(inner, 18.3, .32, .5, 2.4, .5, HEDGE)
            for k in range(3):
                px = x0+.8+k*(wide-1.6)/2
                m.dome(px, 14.75, .32, .5, .8, "6d9656" if k % 2 else "587f49", 7, 3)
            street = [(x0+.08, N+.35), (x0+.08, front-.08), (x1-.08, front-.08), (x1-.08, 17.0 if x1 < c else N+.35)]
            if x1 > c:
                street[0] = (x0+.08, 17.0)
            for p, q in zip(street, street[1:]):
                length = ((q[0]-p[0])**2+(q[1]-p[1])**2)**.5
                for z in (.5, 1.2):
                    m.wire((*p, z), (*q, z), .02, IRON)
                n = round(length/.28)
                for i in range(n):
                    t = i/n
                    v = (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t)
                    m.wire((*v, .32), (*v, 1.3), .01, IRON)
            for p in street:
                m.box(*p, .32, .09, .09, 1.1, IRON, bottom=False)
    if m.detail:
        m.wire((c, 15.1, 2.2), (c, 17.1, 1.15), .025, IRON)
        for y, z in ((15.1, 1.3), (17.1, .2)):
            m.wire((c, y, z), (c, y, z+.93), .025, IRON)
    m.tree(4.9, 18.3, .32, 8.2, "Acer platanoides")


def build(m):
    shell(m)
    parapet(m)
    newbury(m)
    gloucester(m)
    rear(m)
    roof(m)
    garden(m)
