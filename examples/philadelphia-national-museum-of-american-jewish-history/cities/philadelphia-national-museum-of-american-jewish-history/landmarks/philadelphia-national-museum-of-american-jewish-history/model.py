"""The museum at Fifth and Market, Philadelphia. Terracotta behind a glass veil.

The origin is mid-block under the main roof. Market Street is on the negative
Y side and Fifth Street, facing Independence Mall, is on the positive X side.
Outlines and roof levels follow the 2015 federal lidar.
"""
from math import cos, sin, tau

from art import (ceramic, clear_glass, glass, lit, metal, pavers,
                 rectangle, warm)

PLACE = dict(
    name="Weitzman National Museum of American Jewish History",
    at=[-75.14847365, 39.95020382],
    angle=171.19,
    group="attraction",
    view=[3, -2, 13, 18.75, 60, 126],
    detail=62,
    replace=[[[-23.7, -17.3], [-18.9, -17.3], [-18.9, -15.64], [13.7, -15.64], [13.7, -17.75],
              [23.7, -17.75], [23.7, 12.25], [18.5, 12.25], [18.5, 17.1], [-18.9, 17.1],
              [-18.9, 17.55], [-23.7, 17.55]]],
    lot=dict(ground=[[-24.0, -18.6], [31, -18.6], [31, 18.3], [-24.0, 18.3]], surface="plaza"),
)

CLAY = ceramic("a24a34")
JOINT = ceramic("85392a")
SLAT = ceramic("8d3f2e")
RECESS = "2f2826"
VEIL = [glass("bac6c9"), glass("bfcacc"), glass("b5c2c6")]
FRIT = "d3dcdd"
BAND = glass("d3dcdc")
CLEAR = glass("67605e")
OPEN = clear_glass("c3d6db")
STEEL = metal("d5dadb")
MULLION = metal("a3afb4")
GRANITE = "4b4d50"
SLIT = glass("20272d")
SLATE = metal("697886")
SEAM = metal("55636f")
ROOF = "4a4a4c"
COPING = metal("a3aaae")
WHITE = metal("dfe1df")
SKY = glass("b9cfcd")
AMBER = warm("d9a56b")
LOBBY = warm("c79a68")

W, E, S, N = 13.7, 23.7, -17.75, 12.25      # the glass box
SOFFIT, FLOOR, SILL, HEAD, TOP = 4.2, 21.3, 22.3, 24.2, 31.5
STOREYS = (4.2, 9.9, 15.6)


def slab(m, w, s, e, n, z, top, tint, cap=None):
    """A box by its edges, with no hidden underside."""
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=False)


def rim(m, w, s, e, n, z, top, tint, t=.35):
    """A parapet around a roof."""
    slab(m, w, s, e, s+t, z, top, tint)
    slab(m, w, n-t, e, n, z, top, tint)
    slab(m, w, s+t, w+t, n-t, z, top, tint)
    slab(m, e-t, s+t, e, n-t, z, top, tint)


def louvres(m, face, s, z, w, h):
    """An opening screened by terracotta rods."""
    face.panel(s, z, w, h, RECESS, .03)
    step = .62 if m.detail else 1.7
    n = int(h/step)
    for i in range(n):
        face.panel(s, z+(i+.3)*h/n, w, h/n*(.38 if m.detail else .3), SLAT, .1)
    if m.detail:
        for u in (-w/2, w/2):
            face.panel(s+u, z, .16, h, JOINT, .13)


def terracotta(m):
    slab(m, -17.4, -15.64, 19.2, 9.1, SOFFIT, 27.6, CLAY, ROOF)
    m.quad((-17.4, 9.1, SOFFIT), (13.7, 9.1, SOFFIT), (13.7, -15.64, SOFFIT), (-17.4, -15.64, SOFFIT), "5b4a43")
    front = m.wall((-17.4, -15.64), (13.7, -15.64))

    def at(x):
        return x+17.4

    if m.detail:
        for i in range(1, 19):
            front.panel(front.length/2, SOFFIT+i*1.23, front.length, .07, JOINT, .02)
    for x, z, w, h in ((10.9, 19.9, 5.5, 5.6), (10.9, 9.2, 5.5, 7.9),
                       (-5.2, 7.4, 2.5, 7.3), (-14.6, 12.4, 2.9, 9)):
        louvres(m, front, at(x), z, w, h)
    # A few lit rooms behind the rods.
    for x, z, w, h in ((9.7, 20.5, 1.7, .5), (12.1, 13.1, 1.6, .5), (10.4, 10.0, 1.7, .5),
                       (-5.2, 9.9, 1.5, .45), (-14.6, 14.6, 1.6, .45)):
        front.panel(at(x), z, w, h, AMBER, .16)
    # The roof edge toward Market Street is a low terracotta kerb.
    slab(m, -17.4, -15.64, 13.7, -15.3, 27.6, 27.85, CLAY)
    # The terrace wall behind the slot in the veil.
    terrace = m.wall((19.2, -15.64), (19.2, 9.1))
    for i in range(6):
        terrace.panel(2.2+i*4.1, FLOOR+.1, 1.5, 2.7, AMBER if i in (1, 4) else SLIT, .06)
    if m.detail:
        for i in range(1, 5):
            terrace.panel(terrace.length/2, FLOOR+i*1.23, terrace.length, .07, JOINT, .03)


def lobby(m):
    slab(m, -17.4, -12.9, 14, 9.1, 0, SOFFIT, SLIT, False)
    front = m.wall((-17.4, -12.9), (14, -12.9))
    n = 13
    for i in range(n):
        s = (i+.5)*front.length/n
        if i in (1, 3, 4, 6, 8, 9, 11):
            front.panel(s, .45, 1.6, 2.7, LOBBY, .05)
        if m.detail:
            front.box(i*front.length/n+.06, 0, .13, .16, SOFFIT, STEEL, .06, False)
    if m.detail:
        front.box(front.length/2, 3.35, front.length, .2, .14, STEEL, .06)
    # Entrance vestibule under the overhang.
    slab(m, 6.3, -15.2, 11.9, -12.9, 2.95, 3.25, metal("37383a"))
    for x in (6.45, 9.1, 11.75):
        slab(m, x-.12, -15.2, x+.12, -14.95, 0, 2.95, metal("37383a"), False)
    if m.detail:
        door = m.wall((6.3, -14.6), (11.9, -14.6))
        for i in range(4):
            door.panel(.7+i*1.4, .1, 1.24, 2.7, glass("5f7178"), 0)
    m.light(9, -15.8, 2.6, 6, "ffd09a")
    m.light(-6, -15.2, 2.4, 6, "ffd09a")


def base(m):
    """The windowless granite pedestal below the veil."""
    slab(m, 12.6, -16.7, 22.1, 11.2, 0, SOFFIT, GRANITE, False)
    side = m.wall((22.1, -16.7), (22.1, 11.2))
    for i, (s, z) in enumerate(((3.6, 1.7), (9.1, 2.5), (14.7, 1.5), (20.2, 2.3), (25.2, 1.6))):
        side.panel(s, z, 2.4, .32, AMBER if i in (1, 3) else SLIT, .04)
    if m.detail:
        for z in (1.4, 2.8):
            side.panel(side.length/2, z, side.length, .05, "3b3d40", .02)
        for i in range(1, 10):
            side.panel(i*2.79, 0, .05, SOFFIT, "3b3d40", .02)
    m.quad((W, N, SOFFIT), (E, N, SOFFIT), (E, S, SOFFIT), (W, S, SOFFIT), "6d7376")
    for y in (-12, -4, 4):
        m.light(22.9, y, 3.6, 4.5, "ffd5a4")


def veil(m):
    """Fritted glass. Paler shadow boxes mark each floor and two panes are clear."""
    slab(m, W, S, E, N, SOFFIT, FLOOR, VEIL[0], "8c8a85")
    mall, market, back = (m.wall((E, S), (E, N)), m.wall((W, S), (E, S)), m.wall((E, N), (W, N)))
    for k, (face, n) in enumerate(((mall, 12), (market, 4), (back, 4))):
        pitch = face.length/n
        for f, z in enumerate(STOREYS):
            face.panel(face.length/2, z+.2, face.length, .95, BAND, .03)
            for i in range(n):
                s = (i+.5)*pitch
                seen = k == 0 and ((f == 1 and 2 <= i < 5) or (f == 0 and 7 <= i < 10))
                if seen:
                    continue
                if m.detail:
                    for r in range(2):
                        face.panel(s, z+1.2+r*2.25, pitch-.06, 2.19, VEIL[(i*5+f*3+r*7+k) % 3], .03)
                # The same occupied bays appear at both distances.
                if (i*7+f*5+k*3+i*f) % 11 in (0, 4, 7):
                    face.panel(s, z+3.05, pitch*.62, .85, AMBER, .05)
        # Glass rises past the terrace floor as a balustrade.
        rows = [SOFFIT+.03, 5.4, 7.6, 9.9, 11.1, 13.3, 15.6, 16.8, 19.0, 21.3]
        if m.detail:
            for z in rows:
                face.panel(face.length/2, z-.04, face.length, .08, MULLION, .07)
            for i in range(n+1):
                s = min(max(i*pitch, .06), face.length-.06)
                face.panel(s, SOFFIT, .08, SILL-SOFFIT, MULLION, .08)
        m.quad(face.pt(0, FLOOR, 0), face.pt(face.length, FLOOR, 0),
               face.pt(face.length, SILL, 0), face.pt(0, SILL, 0), VEIL[1])
        m.quad(face.pt(face.length, FLOOR, -.12), face.pt(0, FLOOR, -.12),
               face.pt(0, SILL, -.12), face.pt(face.length, SILL, -.12), VEIL[2])
        m.quad(face.pt(0, SILL, 0), face.pt(face.length, SILL, 0),
               face.pt(face.length, SILL, -.12), face.pt(0, SILL, -.12), STEEL)
    pitch = mall.length/12
    for a, z in ((2, 15.6), (7, 9.9-5.7)):
        s, w = (a+1.5)*pitch, 3*pitch
        z += 1.2
        mall.panel(s, z, w, 4.45, CLEAR, .045)
        for r in range(4):
            mall.panel(s, z+.35+r*1.1, w-.2, .32, "80564a", .055)
        mall.panel(s-pitch*.95, z+2.5, pitch*.5, .9, AMBER, .07)
        if m.detail:
            for i in range(4):
                mall.panel(s+(i-1.5)*pitch, z, .08, 4.45, MULLION, .09)
            mall.panel(s, z+2.2, w, .08, MULLION, .09)


def crown(m):
    """The open steel trellis that carries the veil above the roof terrace."""
    mall, market, back = (m.wall((E, S), (E, N)), m.wall((W, S), (E, S)), m.wall((E, N), (W, N)))
    slot = {0: 19.6, 1: 4.1, 2: 99}
    for k, (face, n) in enumerate(((mall, 12), (market, 4), (back, 4))):
        length, pitch = face.length, face.length/n

        def sheet(a, b, z, top, tint=OPEN):
            m.quad(face.pt(a, z), face.pt(b, z), face.pt(b, top), face.pt(a, top), tint)
            # White frit thins out the view. The top corner toward the Mall stays clear.
            step = .6 if m.detail else 1.2
            count = round((top-z)/step)
            for i in range(count):
                y = z+(i+.3)*(top-z)/count
                u, v = a, b
                if y > 29:
                    if k == 0:
                        u = max(a, 3.9)
                    elif k == 1:
                        v = min(b, 6)
                h = .42*(top-z)/count
                m.quad(face.pt(u, y, .02), face.pt(v, y, .02), face.pt(v, y+h, .02), face.pt(u, y+h, .02), FRIT)

        if k == 0:
            sheet(0, length, HEAD, TOP)
            sheet(slot[0], length, SILL, HEAD)
        elif k == 1:
            sheet(0, length, HEAD, TOP)
            sheet(0, slot[1], SILL, HEAD)
        else:
            sheet(0, length, SILL, TOP)
        for i in range(n+1):
            if not m.detail and i % 2:
                continue
            s = min(max(i*pitch, .1), length-.1)
            hidden = (k == 0 and s < slot[0]-.1) or (k == 1 and s > slot[1]+.1)
            z = HEAD if hidden and i not in (0, n) else SILL
            face.box(s, z, .15, .2, TOP-z, STEEL, -.16, False)
        for z in (HEAD, 26.0, 27.8, 29.6) if m.detail else (HEAD, 27.8):
            face.box(length/2, z, length, .18, .13, STEEL, -.16)
        face.box(length/2, TOP-.24, length, .3, .24, STEEL, -.15)
    # The veil turns the corner where it stands forward of the terracotta.
    m.quad((W, -15.64, FLOOR), (W, S, FLOOR), (W, S, TOP), (W, -15.64, TOP), OPEN)
    # Edge beam and posts on the open roof side.
    slab(m, W, S+.3, W+.25, N-.3, TOP-.4, TOP, STEEL)
    for y in (-15.2, -9.7, -4.2, 1.3, 6.8):
        slab(m, W, y-.13, W+.26, y+.13, 27.6, TOP-.4, STEEL, False)
    for y in [S+2.5*i for i in range(1, 12)]:
        if m.detail or round((y-S)/2.5) % 2:
            m.box((W+E)/2, y, TOP-.3, E-W-.5, .17, .24, STEEL, bottom=False)
    # Louvres run the full length over Fifth Street and fill both ends.
    for i in range(7 if m.detail else 4):
        x = E-.75-i*(.72 if m.detail else 1.35)
        m.box(x, (S+N)/2, TOP-.12, .2 if m.detail else .3, N-S-.6, .12, STEEL, bottom=False)
    for i in range(4 if m.detail else 2):
        x = W+1-0+i*(1.05 if m.detail else 2.1)
        for y, d in ((S+2.6, 4.8), (N-2.6, 4.8)):
            m.box(x, y, TOP-.12, .2 if m.detail else .3, d, .12, STEEL, bottom=False)
    for i in range(4):
        y = -12.75+i*5
        for a, b in ((y, y+5), (y+5, y)):
            m.wire((W+.2, a, TOP-.5), (W+4.4, b, TOP-.5), .1, STEEL)
            if m.detail:
                m.wire((19.2, a, TOP-.6), (W+4.4, (a+b)/2, 27.7), .08, STEEL)
    # A plain corner lamp stands for the beacon. Its artwork is left out.
    slab(m, E-1.7, S+.8, E-.8, S+1.7, 28.0, 30.9, lit("fff0d2"), lit("fff0d2"))
    m.light(E-1.2, S+1.2, 29.6, 6.5, "ffe9c6")
    for x, y in ((21.4, -9), (21.4, -.5), (21.4, 8)):
        m.light(x, y, 24.6, 4, "ffd8aa")


def service(m):
    """South wing, its equipment well, and the metal tower by the east wall."""
    slab(m, 2.5, 9.1, 18.5, 17.1, 0, 28.7, SLATE, ROOF)
    rim(m, 2.5, 9.1, 18.5, 17.1, 28.7, 29.0, COPING, .4)
    slab(m, -18.9, 9.1, 2.5, 17.1, 0, 26.3, CLAY, "5d5d5d")
    slab(m, -18.9, 16.7, 2.5, 17.1, 26.3, 29.1, CLAY, COPING)
    slab(m, -18.9, -15, -17.4, 9.1, 0, 26.2, SLATE, "6b6862")
    slab(m, -23.7, -17.3, -18.9, 17.55, 0, 28.6, SLATE, ROOF)
    rim(m, -23.7, -17.3, -18.9, 17.55, 28.6, 29.05, COPING, .4)
    for y in (-8.6, .1, 8.8):
        slab(m, -23.3, y-.2, -19.3, y+.2, 28.6, 29.05, COPING)
    # Dark slots stack up the metal corner facing the Mall.
    west = m.wall((18.5, 12.25), (18.5, 17.1))
    for i, z in enumerate((6.7, 12.1, 17.5, 22.9)):
        west.panel(2.7, z, 3.6, .85, AMBER if i == 1 else SLIT, .05)
    south = m.wall((18.5, 17.1), (-18.9, 17.1))
    for s, z, w, h in ((19.4, 6.6, 2.6, 7.6), (28.6, 13.4, 5.2, 6.8), (33.2, 5.2, 2.6, 5)):
        louvres(m, south, s, z, w, h)
    for s, z in ((28, 14.5), (19.4, 9.3), (33.2, 7)):
        south.panel(s, z, 1.5, .45, AMBER, .16)
    if m.detail:
        for z in range(3, 28, 3):
            west.panel(west.length/2, z, west.length, .06, SEAM, .03)
            south.panel(8, z, 16, .06, SEAM, .03)
            south.panel(26.7, z, 21.4, .06, JOINT, .03)
        for s in (4, 8, 12, 16):
            south.panel(s, 0, .06, 28.7, SEAM, .03)
        for face in m.walls([(-23.7, -17.3), (-18.9, -17.3), (-18.9, -15), (-23.7, -15)])[:1]:
            for z in range(2, 29, 2):
                face.panel(face.length/2, z, face.length, .06, SEAM, .03)
            for s in (1.6, 3.2):
                face.panel(s, 0, .06, 28.6, SEAM, .03)
        for z in range(14, 29, 2):
            m.wall((-23.7, 17.55), (-23.7, -17.3)).panel(17.4, z, 34.85, .06, SEAM, .03)


def rooftop(m):
    # Sloping atrium skylight, then two flat ones.
    ring = [(5, -8), (11.5, -8), (11.5, -.2), (5, -.2)]
    lift = [28.6, 27.95, 27.95, 28.6]
    for i in range(4):
        (a, b), (c, d), j = ring[i], ring[(i+1) % 4], (i+1) % 4
        m.quad((a, b, 27.6), (c, d, 27.6), (c, d, lift[j]), (a, b, lift[i]), COPING)
    m.quad(*[(x, y, z) for (x, y), z in zip(ring, lift)], SKY)
    if m.detail:
        for i in range(5):
            x = 5+i*1.625
            m.wire((x, -8, 28.62-.1*(x-5)), (x, -.2, 28.62-.1*(x-5)), .06, WHITE)
        for i in range(4):
            y = -8+i*2.6
            m.wire((5, y, 28.62), (11.5, y, 27.97), .06, WHITE)
        # Pavers beside the atrium light and four roof drains.
        for i in range(7):
            slab(m, 4, 1.2+i*.85, 11.3, 1.4+i*.85, 27.6, 27.66, "77756f")
        for x, y in ((0, -9), (-9, -8), (-1, 1.6), (-10, 2.4)):
            m.column(x, y, 27.6, .3, .14, "c3beab", 6)
    for y in (-13.2, 5):
        slab(m, -3.1, y-1, 3.1, y+1, 27.6, 28.15, COPING, WHITE)
        if m.detail:
            for x in (-1.03, 1.03):
                slab(m, x-.05, y-1, x+.05, y+1, 28.15, 28.2, COPING)
    # Air handlers in the well, the elbow duct and the long white duct.
    slab(m, -12.6, 9.9, -3.6, 13.7, 26.3, 29.9, WHITE)
    slab(m, -3.6, 9.9, -1.6, 14.6, 26.3, 29.3, WHITE)
    slab(m, -1.6, 12.3, 1.4, 14.6, 26.3, 29.2, metal("b9bec0"))
    slab(m, -3.2, 6.6, -2.0, 9.9, 28.2, 29.3, WHITE)
    slab(m, -6.6, 5.6, -2.0, 6.6, 28.2, 29.3, WHITE)
    slab(m, -17.3, 4.3, -13.6, 9.1, 27.6, 29.1, WHITE)
    slab(m, -17.3, 9.1, -13.6, 14.4, 26.3, 29.1, WHITE)
    m.column(.8, 10.7, 26.3, .75, 1.8, WHITE, 12 if m.detail else 6)
    if m.detail:
        for i in range(1, 6):
            slab(m, -17.35, 4.3+i*1.7, -13.55, 4.4+i*1.7, 29.1, 29.15, COPING)
        for x in (-10.6, -8.1, -5.6):
            m.column(x, 11.8, 29.9, .8, .2, metal("8f9698"), 12)


def grounds(m):
    m.quad((-24, -18.6, .03), (31, -18.6, .03), (31, 18.3, .03), (-24, 18.3, .03), pavers("b9b0a1"))
    # Granite walls around the stair that drops beside the Fifth Street front.
    slab(m, 25.9, -1.4, 26.3, 9, 0, 1.15, GRANITE, "77797b")
    slab(m, 29.9, -1.4, 30.3, 9, 0, 1.15, GRANITE, "77797b")
    slab(m, 26.3, -1.4, 29.9, -1, 0, 1.15, GRANITE, "77797b")
    m.quad((26.3, -1, .06), (29.9, -1, .06), (29.9, 9, .06), (26.3, 9, .06), "34363a")
    for i in range(12 if m.detail else 4):
        y = 8.7-i*(.62 if m.detail else 1.9)
        t = .3 if m.detail else .7
        m.quad((26.3, y-t, .1), (29.9, y-t, .1), (29.9, y, .1), (26.3, y, .1), "a19b90")
    # Flagpole on the south forecourt.
    m.column(21.9, 14.9, 0, .11, 13.2, WHITE, 8 if m.detail else 4, .06)
    for i in range(7 if m.detail else 3):
        n = 7 if m.detail else 3
        h = 1.5/n
        z, tint = 11.5+i*h, "b04a48" if i % 2 == 0 else "ece9e1"
        for a, b in ((22, 24.4), (24.4, 22)):
            m.quad((a, 14.9, z), (b, 14.9, z), (b, 14.9, z+h), (a, 14.9, z+h), tint)
    for y, out in ((14.88, -1), (14.92, 1)):
        a, b = (22, 23) if out < 0 else (23, 22)
        m.quad((a, y, 12.2), (b, y, 12.2), (b, y, 13), (a, y, 13), "3c4a6b")


def build(m):
    grounds(m)
    lobby(m)
    base(m)
    terracotta(m)
    service(m)
    veil(m)
    crown(m)
    rooftop(m)
