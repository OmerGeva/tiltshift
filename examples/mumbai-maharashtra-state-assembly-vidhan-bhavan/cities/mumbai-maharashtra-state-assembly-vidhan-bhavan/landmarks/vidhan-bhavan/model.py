"""Vidhan Bhavan, Nariman Point, Mumbai. Pleated assembly hall and honeycomb slab.

The hall centre is the origin. -Y faces Madame Cama Road to the north, and the
office slab stands behind the hall on +Y. Sizes marked estimate in source.json.
"""
from math import cos, pi, sin, tau

from art import ashlar, brass, circle, glass, metal, rectangle, warm, washed

PODIUM_R, PODIUM_BACK, PODIUM_Z = 29.2, 47, 8.4
SLAB = (0, 37, 57, 16)          # centre x, centre y, length, depth
SCREEN_Z, SCREEN_TOP, TIP = 12.2, 65.6, 71.3
FOLDS = 24


def podium_ring(r, back, n=24):
    """Half round toward the road, straight sides running back past the slab."""
    return ([(r*cos(pi+pi*i/n), r*sin(pi+pi*i/n)) for i in range(n+1)]
            + [(r, back), (-r, back)])


PLACE = dict(name="Vidhan Bhavan", at=[72.82435009, 18.92615641], angle=172.2,
             group="attraction", view=[0, 14, 29, 18.35, 60, 214], detail=80,
             replace=[podium_ring(PODIUM_R, PODIUM_BACK, 12)],
             lot=dict(ground=podium_ring(PODIUM_R+1.2, PODIUM_BACK+1.2, 12), surface="plaza"))

CREAM = ashlar("e6dcc4")
CONCRETE = "e9e2d0"
SHELL = washed("ece5d3")
SHELL_SHADE = washed("ddd5c1")
DECK = "bfb7a5"
MARBLE = ashlar("e9e0cf")
RIB = "e2d5b4"
BAFFLE = "b9a679"
VOID = glass("4b4a40")
PANE = glass("4d5d60")
FRAME = metal("4a4b48")
BRONZE = brass("5d5243")


def lit_room(side, row, col):
    """Two neighbouring cells share a room. Same rooms at both detail levels."""
    return (side*7 + row*13 + (col//2)*29 + row*(col//2)*5) % 31 < 3


def podium(m):
    n = 24 if m.detail else 12
    ring = podium_ring(PODIUM_R, PODIUM_BACK, n)
    inner = podium_ring(PODIUM_R-.6, PODIUM_BACK-.6, n)
    m.sides(ring, 0, ring, PODIUM_Z, CREAM)
    m.cap(ring, PODIUM_Z, CREAM, [inner[::-1]])
    m.sides(inner[::-1], PODIUM_Z-.8, inner[::-1], PODIUM_Z, CREAM)
    m.cap(inner, PODIUM_Z-.8, DECK)
    for j, face in enumerate(m.walls(ring)):
        s, w = face.length/2, face.length
        face.panel(s, .5, w, 2.2, PANE, .04)
        face.panel(s, 3.7, w, 3.3, BAFFLE, .04)
        if not m.detail:
            continue
        # Pierced block screen above a shaded ground floor.
        k = max(3, round(w/1.45))
        for row in range(3):
            face.row(k, 3.98+row*1.03, .68, w/k*.6, VOID, 0, .09)
        for i in range(max(1, round(w/4.4))):
            t = w*i/max(1, round(w/4.4))
            face.panel(t+.25, 0, .5, 3.7, CREAM, .12)
    if m.detail:
        # Service housings on the deck beside the slab.
        for x, y, w, d, h in ((-24.8, 21, 4.4, 3.4, 1.5), (25.4, 18, 3, 4.5, 1.2), (-25.9, 13, 2, 2, 1)):
            m.box(x, y, PODIUM_Z-.8, w, d, h+.8, CONCRETE, bottom=False)


def hall(m):
    base = PODIUM_Z-.8
    m.column(0, 0, base, 18.8, 6.2, PANE, 24, cap=False)
    # Unlit panes with a few occupied lobby bays.
    for i, face in enumerate(m.walls(circle(0, 0, 18.8, 24, tau/48))):
        if i in (2, 7, 8, 15, 20):
            face.panel(face.length/2, base+1.2, face.length*.8, 2.1, warm("a8977a"), .35)
        if m.detail:
            face.panel(face.length/2, base+3.6, face.length, .22, FRAME, .38)
    if m.detail:
        for i in range(FOLDS):
            a = tau*(i+.5)/FOLDS
            m.box(19.9*cos(a), 19.9*sin(a), base, 1.3, .8, 6.3, FRAME, a, top=False, bottom=False)

    low, edge, high, crown = 13.2, 14.1, 28.6, 29.8
    def at(a, r, z):
        return (r*cos(a), r*sin(a), z)
    m.cap(circle(0, 0, 21.5, FOLDS, 0)[::-1], edge-.1, SHELL_SHADE)
    step = tau/FOLDS
    gap = .055*step
    for i in range(FOLDS):
        a = i*step
        l, r, c = a+gap, a+step-gap, a+step/2
        # Each pleat is a broad creased slab, wide at the skirt, narrow at the crown.
        bl, bc, br = at(l, 21.6, edge), at(c, 22.8, low), at(r, 21.6, edge)
        tl, tc, tr = at(l, 16.5, high), at(c, 17.8, crown), at(r, 16.5, high)
        m.quad(bl, bc, tc, tl, SHELL)
        m.quad(bc, br, tr, tc, SHELL)
        # Dark glazed joint between pleats.
        m.quad(at(a-gap, 21.35, edge), at(a+gap, 21.35, edge),
               at(a+gap, 16.25, high), at(a-gap, 16.25, high), VOID)
        # Roof folds run up to the central ring.
        hub, valley = at(c, 6.4, 32.1), at(a, 6.4, 31.7)
        m.tri(tc, hub, tl, SHELL_SHADE)
        m.tri(tl, hub, valley, SHELL_SHADE)
        nxt = at(a+step, 6.4, 31.7)
        m.tri(tc, tr, hub, SHELL)
        m.tri(tr, nxt, hub, SHELL)
        m.quad(at(a-gap, 16.4, high), at(a+gap, 16.4, high),
               at(a+gap, 6.4, 31.62), at(a-gap, 6.4, 31.62), SHELL_SHADE)
    n = 28 if m.detail else 16
    m.column(0, 0, 31.2, 6.5, 1, SHELL_SHADE, n, cap=False)
    m.column(0, 0, 32.1, 7.1, 3.2, SHELL, n, upper=6.8, cap=DECK)
    # Blank finial. The sculpted emblem is left out on purpose.
    m.column(0, 0, 35.3, 1.15, .7, BRONZE, 8)
    m.column(0, 0, 36, .75, 2, BRONZE, 8, upper=1.05)
    # Glazed link at the back of the hall.
    m.box(0, 26, base, 9, 7, 14, PANE, top=DECK, bottom=False)
    if m.detail:
        for z in (11.5, 15, 18.5):
            m.box(0, 26, z, 9.2, 7, .3, CONCRETE, bottom=False)


def honeycomb(m, face, side):
    """Pointed hexagonal cells, one course per floor, inside solid end piers."""
    margin, cols, rows = 2, 22, 21
    w = (face.length-2*margin)/(cols+.5)
    pitch = (SCREEN_TOP-SCREEN_Z-.8)/(rows+1/3)
    h = pitch*4/3
    hw, tall = w*.5*.84, h*.5*.84
    for row in range(rows):
        z = SCREEN_Z+.4+h/2+row*pitch
        for col in range(cols):
            s = margin+w*(col+.5+(row % 2)*.5)
            on = lit_room(side, row, col)
            tint = warm("9d8b69") if on else VOID
            def p(u, v, out=.07):
                return face.pt(s+u*hw, z+v*tall, out)
            if not m.detail:
                m.quad(p(-1, -.32), p(1, -.32), p(1, .72), p(-1, .72), tint)
                continue
            # Opening above, tilted sun baffle below.
            m.quad(p(-1, -.12), p(1, -.12), p(1, .5), p(-1, .5), tint)
            m.tri(p(-1, .5), p(1, .5), p(0, 1), tint)
            m.quad(p(-1, -.5), p(1, -.5), p(1, -.12, .3), p(-1, -.12, .3), BAFFLE)
            m.tri(p(-1, -.5), p(0, -1), p(1, -.5), BAFFLE)


def slab(m):
    x, y, length, depth = SLAB
    base = PODIUM_Z-.8
    # Recessed glazed storey over the podium.
    m.box(x, y, base, length-3, depth-3.4, SCREEN_Z-base, PANE, top=False, bottom=False)
    ring = rectangle(x, y, length, depth)
    for i in range(8 if m.detail else 4):
        t = -length/2+1.2+(length-2.4)*i/(7 if m.detail else 3)
        for side in (-1, 1):
            m.box(x+t, y+side*(depth/2-.7), base, 1, 1, SCREEN_Z-base, CONCRETE, top=False, bottom=False)
    m.cap(ring[::-1], SCREEN_Z, CONCRETE)
    walls = m.walls(ring)
    for i, face in enumerate(walls):
        broad = i % 2 == 0
        tint = RIB if broad else MARBLE
        m.quad(face.pt(0, SCREEN_Z), face.pt(face.length, SCREEN_Z),
               face.pt(face.length, SCREEN_TOP), face.pt(0, SCREEN_TOP), tint)
        if broad:
            honeycomb(m, face, i)
            for s in (.9, face.length-.9):
                face.box(s, SCREEN_Z, 1.8, .7, SCREEN_TOP-SCREEN_Z, MARBLE, .3)
        else:
            # Marble end wall with one full-height stair window.
            s = face.length/2
            face.panel(s, SCREEN_Z+.8, 1.5, SCREEN_TOP-SCREEN_Z-1.2, PANE, .08)
            for f in (3, 8, 9, 15) if i == 1 else (2, 6, 13, 18):
                face.panel(s, SCREEN_Z+1+f*2.5, 1.3, 1.9, warm("a29379"), .12)
            if m.detail:
                for f in range(1, 21):
                    face.panel(s, SCREEN_Z+.8+f*2.5, 1.5, .16, MARBLE, .16)
    m.cap(ring, SCREEN_TOP, DECK)
    # Open roof terrace beneath the upswept canopy.
    m.box(x, y, SCREEN_TOP, length-7, depth-7, 2.5, "a9a08c", top=False, bottom=False)
    count = 10 if m.detail else 5
    for i in range(count):
        t = -length/2+1+(length-2)*i/(count-1)
        for side in (-1, 1):
            m.box(x+t, y+side*(depth/2-.8), SCREEN_TOP, .8, 1.2, 3.6, CONCRETE, top=False, bottom=False)
    half, reach, thick = depth/2+2.3, length/2+1.5, .75
    steps = 8
    def section(j):
        u = -1+2*j/steps
        return y+u*half, TIP-2.4*(1-u*u)
    for j in range(steps):
        (y0, z0), (y1, z1) = section(j), section(j+1)
        a, b = x-reach, x+reach
        m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), CONCRETE)
        m.quad((a, y1, z1-thick), (b, y1, z1-thick), (b, y0, z0-thick), (a, y0, z0-thick), CONCRETE)
        m.quad((b, y0, z0-thick), (b, y1, z1-thick), (b, y1, z1), (b, y0, z0), CONCRETE)
        m.quad((a, y1, z1-thick), (a, y0, z0-thick), (a, y0, z0), (a, y1, z1), CONCRETE)
    for side in (-1, 1):
        yy = y+side*half
        a, b = (x-reach, x+reach) if side < 0 else (x+reach, x-reach)
        m.quad((a, yy, TIP-thick), (b, yy, TIP-thick), (b, yy, TIP), (a, yy, TIP), CONCRETE)


def build(m):
    podium(m)
    hall(m)
    slab(m)
    for i in range(6):
        a = tau*(i+.5)/6
        m.light(25.8*cos(a), 25.8*sin(a), 9.4, 9, "ffe2b5")
