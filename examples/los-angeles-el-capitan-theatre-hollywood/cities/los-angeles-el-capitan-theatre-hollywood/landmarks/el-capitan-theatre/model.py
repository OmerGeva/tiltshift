"""The El Capitan Theatre and its office block, Hollywood Boulevard."""
from math import cos, sin, pi, tau, hypot
from art import ashlar, brass, glass, lit, metal, rectangle, warm, washed

# Local -Y faces the boulevard (true north), +X faces the Masonic Temple.
FRONT = [(-18.84, -27.28), (19.16, -27.28), (19.02, -8.65), (-18.91, -9.11)]
OUTLINE = [(-18.84, -27.28), (19.16, -27.28), (19.02, -8.65), (15.69, -8.7),
           (15.69, 15.4), (16.52, 15.4), (16.52, 27.35), (-19.33, 27.35),
           (-19.33, 15.4), (-15.94, 15.4), (-15.94, -6.2), (-18.9, -6.2)]

MARQUEE = [(6.7, -31.25), (18.1, -31.25), (18.1, -27.3), (6.7, -27.3)]

PLACE = dict(name="El Capitan Theatre", at=[-118.3398113, 34.1011612],
             group="attraction", angle=180, view=[0, -9, 21, 19.15, 57, 146],
             detail=60, replace=[OUTLINE, MARQUEE],
             lot=dict(ground=[(-19.9, -28.2), (6.4, -28.2), (6.4, -31.4), (18.4, -31.4),
                              (18.4, -28.2), (19.35, -28.2), (19.35, 27.5), (-19.9, 27.5)],
                      surface="plaza"))

CONCRETE = ashlar("bcb09e")
PIER = ashlar("c5b9a7")
RELIEF = ashlar("a69a8a")
PALE = ashlar("d3c8b6")
STUCCO = "b7a890"
SIDE = "c9bba3"
RUST = "7c4f41"
IRON = metal("4b4a4b")
GLASS = glass("3b444c")
SHOP = glass("4b5a62")
DARK = metal("2d2b2b")
ROOF = "d8d5cc"
WELL = "a9a59b"
UNIT = metal("aeb2b0")
GRILLE = metal("777b79")
DUCT = "c2bcae"
PATINA = metal("9fb6ae")
GOLD = brass("b98a45")
BULB = lit("ffd58a")
TEAL = metal("2f6d69")
CREAM = washed("ecd9ad")
BRONZE = metal("8a6344")
WHITE = metal("e6e6e1")
NAVY = metal("27324a")

TOP = 32.0          # street, west and front east parapets
DECK = 26.9
SILL, HEAD = 12.6, 25.6
BASE = 5.7
FIRST, PITCH = -17.84, 3.6


def plate(wall, outline, z0, front, back, tint, side=None):
    """Upright profile. `outline` lists (s, top) from left to right."""
    side = side or tint
    for (a, h), (b, k) in zip(outline, outline[1:]):
        if b-a > .001:
            wall.model.quad(wall.pt(a, z0, front), wall.pt(b, z0, front),
                            wall.pt(b, k, front), wall.pt(a, h, front), tint)
            wall.model.quad(wall.pt(b, z0, back), wall.pt(a, z0, back),
                            wall.pt(a, h, back), wall.pt(b, k, back), side)
        wall.model.quad(wall.pt(a, h, front), wall.pt(b, k, front),
                        wall.pt(b, k, back), wall.pt(a, h, back), side)


def disc(wall, s, z, r, out, tint, n=8):
    c = wall.pt(s, z, out)
    ring = [wall.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(n):
        wall.model.tri(c, ring[i], ring[(i+1) % n], tint)


def finial(m, x, y, z, h=1.15):
    m.column(x, y, z, .27, h*.62, PALE, 5, .2, cap=False)
    m.column(x, y, z+h*.62, .24, h*.38, PALE, 5, 0)


def opening(wall, s, z, w, h, on, out=.05):
    """One steel sash. The same rooms stay lit at both scales."""
    wall.panel(s, z, w, h, warm("a98d62") if on else GLASS, out)
    if wall.model.detail:
        wall.panel(s, z+h*.5-.05, w, .1, IRON, out+.03)
        wall.panel(s, z, .07, h, IRON, out+.03)


def body(m):
    # The recessed curtain of the street front starts behind the piers.
    skin = -26.85
    a, b, c, d = FRONT
    lobby = [(-18.84, skin), (7.75, skin), (7.75, -22.4), (17.75, -22.4),
             (17.75, skin), (19.157, skin), c, d]
    m.prism(lobby, 0, BASE, SIDE, cap=False)
    ring = [(-18.84, skin), (19.157, skin), c, d]
    m.prism(ring, BASE, DECK, SIDE, cap=ROOF)
    m.quad((7.75, -22.4, BASE), (17.75, -22.4, BASE), (17.75, skin, BASE),
           (7.75, skin, BASE), RELIEF)
    # Parapet walls. The south one is lower, and the penthouse closes the east.
    m.prism([(18.72, -26.7), (19.157, -26.7), c, (18.6, -8.65)], DECK, TOP, SIDE, cap=PALE)
    m.prism([(-18.84, -26.7), (-18.42, -26.7), (-18.42, -21.3), (-18.86, -21.3)],
            DECK, TOP, SIDE, cap=PALE)
    m.prism([(-11.85, -9.46), (18.6, -9.08), (18.6, -8.65), (-11.85, -9.03)],
            DECK, 29.6, SIDE, cap=PALE)


def street(m):
    front = m.wall((-18.84, -26.85), (19.16, -26.85))
    x0 = -18.84
    # Shared upper masses, flush with the surveyed wall plane.
    front.box(19, HEAD, 38, .58, TOP-HEAD, CONCRETE, .14, PALE)
    front.box(19, HEAD+.12, 37.6, .28, 2.35, RELIEF, .52)
    front.box(19, 11.25, 38, .62, 1.35, RELIEF, .19, PALE)
    front.box(19, BASE-.35, 38, .66, .75, RELIEF, .15, PALE)
    edges = [FIRST+PITCH*i-x0 for i in range(11)]
    for i, s in enumerate(edges):
        end = i in (0, 10)
        w = 1.5 if end else 1.14
        t = .75 if i == 0 else 37.25 if i == 10 else s
        front.box(t, SILL, w, .43, HEAD-SILL, PIER, .215, top=False)
        front.box(t, BASE+.4, w*.72, .43, 11.25-BASE-.4, PIER, .215, top=False)
        if i < 8 or i == 10:
            front.box(t, 0, w, .43, BASE-.35, CONCRETE, .215, top=False)
        x, y = front.xy(s, .5)
        if 0 < i < 10 or m.detail:
            finial(m, min(18.7, max(-18.4, x)), y, HEAD+2.45, 1.25)
        if m.detail:
            finial(m, min(18.7, max(-18.4, x)), y+.1, SILL, .7)
            front.box(t, HEAD+.12, .62, .22, 2.35, PALE, .72)
    for i in range(10):
        s = (edges[i]+edges[i+1])/2
        front.box(s, SILL, .46, .3, HEAD-SILL, PIER, .15, top=False)
        front.panel(s, SILL, PITCH-1.1, HEAD-SILL, RUST, .02)
        for side in (-1, 1):
            for f in range(4):
                on = (i*7+f*11+(side > 0)*5+i*f*3) % 19 < 4
                opening(front, s+side*.73, SILL+.25+f*3.29, .98, 2.12, on)
                if m.detail and f:
                    disc(front, s+side*.73, SILL-.33+f*3.29, .3, .05, RELIEF, 6)
            if m.detail:
                # Portrait roundels are reduced to blank bosses.
                disc(front, s+side*.72, HEAD+1.35, .56, .68, PALE, 8)
                disc(front, s+side*.72, HEAD+1.35, .36, .7, RELIEF, 8)
        # Shop display floor, framed in cast iron with a scalloped crest.
        front.panel(s, BASE+.4, 2.75, 4.95, warm("8e795a") if i in (2, 5) else SHOP, .05)
        front.panel(s, 9.55, 2.75, 1.65, IRON, .09)
        if m.detail:
            front.box(s, BASE+.4, 2.8, .3, .75, IRON, .42)
            for t in (-.46, .46):
                front.panel(s+t, BASE+1.1, .09, 3.4, IRON, .1)
            plate(front, [(s-1.35, 10.1), (s-.7, 10.35), (s-.35, 10.95), (s, 11.2),
                          (s+.35, 10.95), (s+.7, 10.35), (s+1.35, 10.1)],
                  9.4, .24, .12, IRON)
            for t in (-1.15, -.58, 0, .58, 1.15):
                disc(front, s+t, 11.9, .24, .52, PALE, 6)
    # Office entrance at the far east bay, then shopfronts, then the lobby.
    s = (edges[0]+edges[1])/2
    front.panel(s, 0, 2.6, BASE-.35, RELIEF, .1)
    front.arch(s, .05, 2.05, 4.35, warm("a5753f"), .14, 8)
    if m.detail:
        front.panel(s, .05, 1.8, 2.7, DARK, .18)
        for t in (-.62, 0, .62):
            front.panel(s+t, .15, .5, 2.4, GLASS, .21)
    for i in range(1, 7):
        s = (edges[i]+edges[i+1])/2
        front.panel(s, .15, 2.5, 3.6, warm("b49a6b") if i in (1, 2, 4, 5) else SHOP, .06)
        front.panel(s, 3.75, 2.5, 1.6, IRON, .09)
        if m.detail:
            for t in (-.62, .62):
                front.panel(s+t, .15, .08, 3.6, IRON, .1)
            front.panel(s, 3.05, 2.5, .08, IRON, .1)
    # Parapet lattice and a small scalloped cresting along the skyline.
    if m.detail:
        ink = ashlar("8f8475")
        z0, z1 = HEAD+2.7, TOP-.35
        n = 20
        for i in range(n):
            a, b = 38*i/n, 38*(i+1)/n
            for p, q in ((z0, z1), (z1, z0)):
                m.wire(front.pt(a, p, .46), front.pt(b, q, .46), .035, ink)
        for i in range(38):
            front.box(i+.5, TOP, .55, .3, .16, PALE, .2)


def lobby(m):
    back = m.wall((7.75, -22.4), (17.75, -22.4))
    back.panel(5, 0, 9.6, 4.6, DARK, .05)
    for t in (1.35, 3.2, 5, 6.8, 8.65):
        back.panel(t, .1, 1.45, 2.7, warm("bd8d4e"), .1)
    front = m.wall((7.36, -26.85), (18.16, -26.85))
    # Three hanging lobes stand for the carved lintel.
    front.panel(5.4, 4.55, 10.2, 1.2, RELIEF, .12)
    for t in (.45, 10.3):
        front.box(t, 0, .75, .8, 4.55, RELIEF, .1, top=False)
    if m.detail:
        for t in (2.15, 5.4, 8.65):
            plate(front, [(t-1.3, 4.7), (t+1.3, 4.7)], 4.35, .3, .1, PALE)
            disc(front, t, 4.75, .5, .34, PALE, 8)
        x, y = front.xy(5.4, -1.3)
        m.column(x, y, 0, 1.0, 1.0, BRONZE, 8)
        m.column(x, y, 1.0, .9, 1.25, warm("d3a45c"), 8, cap=False)
        m.column(x, y, 2.25, 1.15, .3, GOLD, 8)
        m.column(x, y, 2.55, .75, .8, GOLD, 8, .1)
    m.light(12.7, -28.6, 2.2, 7.5, "ffcf86")


def crest(wall, half, z, peak, front, back):
    """Stepped sunburst headboard with a blank teal cartouche."""
    c = wall.length/2
    k = half/5.7
    rise = peak-z
    shape = [(-5.7, .42), (-5.2, .62), (-4.7, .60), (-4.2, .40), (-2.6, .52),
             (-1.95, .68), (-1.35, .72), (-.95, .90), (0, 1.),
             (.95, .90), (1.35, .72), (1.95, .68), (2.6, .52),
             (4.2, .40), (4.7, .60), (5.2, .62), (5.7, .42)]
    pts = [(c+x*k, z+h*rise) for x, h in shape]
    plate(wall, pts, z, front, back, BRONZE, GOLD)
    def inner(x):
        for (a, h), (b, q) in zip(pts, pts[1:]):
            if a <= x <= b:
                return h+(q-h)*(x-a)/(b-a)-.27
    # Alternate rays, clipped to the headboard.
    n = 13
    for i in range(n):
        if i % 2 and not m_detail(wall):
            continue
        a, b = c-half*.93+half*1.86*i/n, c-half*.93+half*1.86*(i+1)/n
        wall.model.quad(wall.pt(c+(a-c)*.3, z+.22, front+.04), wall.pt(c+(b-c)*.3, z+.22, front+.04),
                        wall.pt(b, inner(b), front+.04), wall.pt(a, inner(a), front+.04),
                        CREAM if i % 2 == 0 else BRONZE)
    for (a, h), (b, q) in zip(pts, pts[1:]):
        wall.model.quad(wall.pt(a, h-.17, front+.07), wall.pt(b, q-.17, front+.07),
                        wall.pt(b, q-.02, front+.07), wall.pt(a, h-.02, front+.07), BULB)
    if half > 4:
        wall.panel(c, z+.65, 7.2, 1.0, TEAL, front+.1)
        if m_detail(wall):
            for zz in (z+.6, z+1.63):
                wall.panel(c, zz, 7.3, .08, GOLD, front+.13)
    disc(wall, c, z+rise*.77, min(.55, half*.3), front+.12, GOLD, 8)


def m_detail(wall):
    return wall.model.detail


def marquee(m):
    x0, x1, y0, y1 = 6.7, 18.1, -31.25, -27.45
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 5.35, 9.35, NAVY, cap=False)
    m.prism([(x0+.25, y0+.3), (x1-.25, y0+.3), (x1-.25, y1), (x0+.25, y1)],
            9.35, 10.0, BRONZE, cap=UNIT)
    m.cap(ring, 9.35, GOLD)
    m.quad((x0, y1, 5.35), (x1, y1, 5.35), (x1, y0, 5.35), (x0, y0, 5.35), warm("a87938"))
    for j, wall in enumerate(m.walls(ring)):
        if j == 2:
            continue
        s, half = wall.length/2, wall.length/2
        # Every message board stays blank.
        wall.panel(s, 5.85, wall.length-.9, 3.0, washed("77839a"), .05)
        for z in (5.4, 9.05):
            wall.panel(s, z, wall.length, .2, BULB, .07)
        for t in (.2, wall.length-.2):
            wall.box(t, 5.2, .36, .3, 4.35, GOLD, .08)
        crest(wall, half-.03, 9.35, 13.2 if j == 0 else 12.8, .02, -.3)
    m.light(12.4, -32, 4.6, 9, "ffcc80")


def blade(m):
    """Vertical sign with a pointed cap and foot, left blank."""
    x, w, y0, y1 = 18.69, .56, -29.25, -27.5
    mid = (y0+y1)/2
    prof = [(y0, 15.4), (mid, 14.4), (y1, 15.4), (y1, 28.3), (mid, 29.3), (y0, 28.3)]
    for u, s in ((x+w/2, 1), (x-w/2, -1)):
        for scale, dx, tint in ((1, 0, GOLD), (.8, .04, TEAL)):
            p = [(u+s*dx, mid+(y-mid)*scale, 21.85+(z-21.85)*(1-(1-scale)*.17)) for y, z in prof]
            for i in range(1, 5):
                tri = (p[0], p[i], p[i+1])
                m.tri(*(tri if s > 0 else tri[::-1]), tint)
        for y in (y0+.1, y1-.1):
            q = [(u+s*.06, y-.05, 15.4), (u+s*.06, y+.05, 15.4), (u+s*.06, y+.05, 28.3), (u+s*.06, y-.05, 28.3)]
            m.quad(*(q if s > 0 else q[::-1]), BULB)
    for (a, h), (b, k) in zip(prof, prof[1:]+prof[:1]):
        m.quad((x+w/2, a, h), (x-w/2, a, h), (x-w/2, b, k), (x+w/2, b, k), PATINA)


def sides(m):
    # West return above the neighbour. Four recessed bays under one relief band.
    west = m.wall((19.157, -26.85), FRONT[2])
    for i in range(5):
        west.box(3.0+2.8*i, 15, 1.15, .2, 10.7, PIER, .06)
        if m.detail:
            finial(m, *west.xy(3.0+2.8*i, .25), 28.2, 1.4)
    for i in range(4):
        s = 4.4+2.8*i
        west.panel(s, 15, 1.65, 10.7, RUST, .03)
        for f in range(3):
            opening(west, s, 15.2+f*3.5, 1.45, 2.3, (i*5+f*3) % 11 == 4, .06)
    west.box(8.6, 25.7, 12.3, .45, 2.5, RELIEF, .12, PALE)
    if m.detail:
        for i in range(4):
            disc(west, 4.4+2.8*i, 26.95, .72, .38, PALE, 8)
    # East side has a recessed fire balcony shaft and a round boss.
    east = m.wall(FRONT[3], (-18.84, -26.85))
    s = 14.1
    east.panel(s, 3.6, 1.7, 21.9, DARK, .04)
    east.box(s, 25.4, 2.7, .4, 2.3, RELIEF, .1, PALE)
    for f in range(6):
        east.box(s, 4.0+f*3.6, 1.9, .5, .18, IRON, .25)
        if m.detail:
            east.panel(s, 5.0+f*3.6, 1.9, .07, IRON, .5)
            for t in (-.9, -.45, 0, .45, .9):
                east.panel(s+t, 4.1+f*3.6, .06, .95, IRON, .5)
    disc(east, 6.4, 25.8, 1.5, .08, RELIEF, 12)
    if m.detail:
        disc(east, 6.4, 25.8, 1.05, .12, PALE, 12)
        disc(east, 6.4, 25.8, .6, .15, RELIEF, 10)
    # A rear pair of office window stacks clears the auditorium roof.
    south = m.wall(FRONT[2], FRONT[3])
    for i, t in enumerate((31.2, 35.7)):
        for f in range(3):
            opening(south, t, 19.1+f*2.9, 1.15, 1.7, (i, f) in ((0, 1),), .05)


def penthouse(m):
    ring = [(-18.87, -21.3), (-11.85, -21.3), (-11.85, -9.03), (-18.91, -9.11)]
    m.prism(ring, DECK, 33.8, SIDE, cap=ROOF)
    for j, wall in enumerate(m.walls(ring)):
        L = wall.length
        wall.box(L/2, 33.8, L, .35, .7, PALE, -.18)
        if j != 1:
            wall.box(L/2, 30.4, L*.96, .22, 2.6, RELIEF, .06, PALE)
        if m.detail and j != 1:
            n = 3 if j == 3 else 2
            for i in range(n):
                disc(wall, L/2+(i-(n-1)/2)*2.5, 31.7, .85, .2, PALE, 10)
    # Stepped plinth with scroll buttresses carries the mast.
    m.box(-16.0, -15.2, 33.8, 4.2, 8.2, 1.5, PALE)
    if m.detail:
        for y in (-18.2, -16.2, -14.2, -12.2):
            m.box(-18.25, y, 33.8, .8, .65, 2.0, PALE)


def mast(m):
    """White lattice roof sign. Its lettering is intentionally absent."""
    x, y = -16.55, -15.2
    levels = [(35.3, 1.45, 3.4), (37.0, 1.12, 2.7), (39.2, .9, 2.15), (42.0, .78, 1.9),
              (45.0, .77, 1.88), (48.0, .76, 1.86), (50.2, .75, 1.85)]
    corners = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    def node(i, c):
        z, a, b = levels[i]
        return (x+c[0]*a, y+c[1]*b, z)
    for c in corners:
        for i in range(len(levels)-1):
            m.beam(node(i, c), node(i+1, c), .1, WHITE, 4 if m.detail else 3)
    for i in range(len(levels)):
        for a, b in zip(corners, corners[1:]+corners[:1]):
            m.beam(node(i, a), node(i, b), .06, WHITE, 3)
            if i+1 < len(levels):
                m.wire(node(i, a), node(i+1, b), .075, WHITE)
                if m.detail:
                    m.wire(node(i, b), node(i+1, a), .075, WHITE)
    top = len(levels)-1
    for c in corners:
        p = node(top, c)
        m.beam(p, (p[0], p[1], 51.5), .13, WHITE, 4, .02)
        m.beam(p, (x, y, 52.2), .08, WHITE, 3)
    m.ellipsoid(x, y, 52.6, .52, .52, .5, lit("fff0d2"), 8 if m.detail else 6, 5 if m.detail else 4)


def rooftop(m):
    # Office deck equipment. Heights and extents follow the point cloud.
    for i, (x, y, w, d, h) in enumerate((
            (4.0, -23.4, 5.4, 3.4, 2.7), (-3.9, -21.5, 6.4, 7.3, 2.5),
            (.6, -15.6, 14.6, 2.7, 3.3), (11.2, -11.6, 3.4, 3.2, 3.1),
            (5.3, -11.7, 5.1, 2.9, 3.1), (-2.1, -11.8, 7.6, 2.8, 3.0),
            (-9.4, -13.6, 3.6, 5.0, 1.7))):
        m.box(x, y, DECK, w, d, h, UNIT, bottom=False)
        if m.detail:
            n = max(1, round(max(w, d)/2.5))
            for j in range(n):
                t = (j+.5)/n-.5
                u, v = (x+t*w, y) if w > d else (x, y+t*d)
                m.column(u, v, DECK+h, min(.75, min(w, d)*.32), .22, GRILLE, 8)


def auditorium(m):
    y0, y1 = -8.95, 15.45
    arch = [(-15.94, 16.5), (-11.6, 18.7), (-7.6, 20.7), (-.45, 21.65), (6.6, 20.9),
            (11.2, 18.7), (15.69, 16.6)]
    for (a, h), (b, k) in zip(arch, arch[1:]):
        m.quad((a, y0, h), (b, y0, k), (b, y1, k), (a, y1, h), ROOF)
    m.quad((-15.94, y1, -.55), (-15.94, y0, -.55), (-15.94, y0, 16.8), (-15.94, y1, 16.8), STUCCO)
    m.quad((15.69, y0, -.55), (15.69, y1, -.55), (15.69, y1, 16.9), (15.69, y0, 16.9), STUCCO)
    for x in (-15.84, 15.59):
        m.box(x, 3.25, 16.35, .2, 24.4, .55, STUCCO, bottom=False)
    # Low links in the side passages.
    m.box(-17.42, -7.65, -.55, 2.96, 2.9, 9.15, STUCCO, bottom=False)
    m.box(17.3, -5.9, -.55, 3.2, 5.4, 9.2, STUCCO, bottom=False)
    m.box(17.0, 6.1, -.55, 2.6, 18.6, 4.6, STUCCO, top=WELL, bottom=False)
    # Air handler enclosure on a frame, with its tall outside duct.
    m.box(-11.7, .9, 19.8, 4.2, 7.4, 3.2, UNIT)
    if m.detail:
        for x in (-13.6, -9.8):
            for y in (-2.6, .9, 4.4):
                m.box(x, y, 17.2, .2, .2, 2.7, GRILLE, top=False, bottom=False)
        for y in (-1.4, .9, 3.2):
            m.box(-11.7, y, 23.0, 2.6, 1.6, .18, GRILLE, bottom=False)
    m.box(-16.35, -4.2, 0, .8, 1.5, 18.6, UNIT, bottom=False)
    m.beam((-16.35, -4.2, 18.4), (-13.3, -1.6, 20.8), .5, UNIT, 5)
    if m.detail:
        # Exit stair along the east parking court.
        m.box(-16.65, 3.8, 2.6, 1.4, 5.0, .2, IRON)
        m.beam((-16.65, 6.3, 2.6), (-16.65, 11.6, .1), .16, IRON, 4)
        for z in (3.15, 3.7):
            m.wire((-17.3, 1.3, z), (-17.3, 6.3, z), .04, IRON)
            m.wire((-17.3, 6.3, z), (-17.3, 11.6, z-2.5), .04, IRON)
        east = m.wall((-15.94, y1), (-15.94, y0))
        for s in (10.3, 13.2):
            east.panel(s, 2.8, 1.6, 2.2, DARK, .04)


def stagehouse(m):
    tower = [(-14.25, 15.45), (11.2, 15.45), (11.2, 27.35), (-14.25, 27.35)]
    m.prism(tower, 13, 23.3, STUCCO, cap=WELL)
    m.prism([(-19.33, 15.45), (16.52, 15.45), (16.52, 27.35), (-19.33, 27.35)],
            -.55, 13.1, STUCCO, cap=ROOF)
    # Perimeter parapet and deck units, open between the two chambers.
    for x, y, w, d in ((-1.525, 27.17, 25.45, .36), (-1.525, 15.63, 25.45, .36),
                       (-14.07, 21.4, .36, 11.2), (11.02, 21.4, .36, 11.2)):
        m.box(x, y, 23.3, w, d, .95, STUCCO, bottom=False)
    for x, y, w, d, h in ((-11.4, 21.5, 2.7, 9.3, 2.3), (-2.6, 21.2, 2.3, 10.2, 1.9),
                          (1.3, 21.2, 2.1, 9.8, 1.9), (8.6, 21.4, 2.1, 9.0, 2.2),
                          (4.6, 24.6, 4.6, 3.7, 2.1), (-6.8, 18.7, 4.4, 2.4, 1.8),
                          (4.7, 18.0, 3.8, 1.6, 1.9), (-6.6, 26.1, 5.0, 1.1, 1.9)):
        m.box(x, y, 23.3, w, d, h, DUCT, bottom=False)
    # East service wing hides its equipment behind a grille screen.
    for x, y, w, d in ((-19.18, 21.4, .3, 11.9), (-16.8, 27.2, 4.75, .3), (-16.8, 15.6, 4.75, .3)):
        m.box(x, y, 13.1, w, d, 4.6, GRILLE, bottom=False)
    m.box(-16.6, 21.3, 13.1, 2.6, 8.6, 2.4, UNIT, bottom=False)
    m.box(13.86, 21.4, 13.1, 5.3, 11.9, 3.9, STUCCO, top=ROOF, bottom=False)
    east = m.wall((-19.33, 27.35), (-19.33, 15.45))
    if m.detail:
        for i in range(11):
            east.panel(.5+i*1.09, 13.2, .1, 4.4, STUCCO, .03)
        east.panel(5.95, 15.3, 11.7, .1, STUCCO, .03)
    for i in range(3):
        for f in range(3):
            opening(east, 2.7+i*3.2, 2.7+f*3.45, .85, 1.35, (i, f) in ((1, 0), (2, 2)), .04)
    south = m.wall((16.52, 27.35), (-19.33, 27.35))
    for i, s in enumerate((2.1, 4.6, 30.9, 33.6)):
        for f in range(4):
            opening(south, s, 2.0+f*2.9, .9, 1.35, (i*3+f*5) % 13 == 5, .04)
    south.panel(17.9, 0, 4.6, 5.2, GRILLE, .04)
    if m.detail:
        for f in range(4):
            z = 1.6+f*2.9
            south.box(33.6-28.9, z, 5.2, .8, .14, IRON, .42)
            m.wire(south.pt(2.1, z+1, .8), south.pt(7.3, z+1, .8), .04, IRON)


def build(m):
    body(m)
    street(m)
    lobby(m)
    marquee(m)
    blade(m)
    sides(m)
    penthouse(m)
    mast(m)
    rooftop(m)
    auditorium(m)
    stagehouse(m)
