"""Textile Building, Leonard and Church Streets. Hardenbergh's arcaded loft."""
from math import cos, pi
from art import ashlar, brick, glass, metal, pavers, rectangle, warm, water, window

PLACE = dict(name="Textile Building", at=[-74.0056496, 40.7173633], angle=-31.1,
             group="building", view=[0, 0, 30, 18.95, 50, 166],
             anchor=[0, 0, 55], detail=62, replace=[[0, 0, 5, 5]])

# Survey frame. +X runs east along Leonard, +Y north along Church.
W, E, N, S = -13.48, 15.66, 16.75, -19.92
CX, CY = 4.47, -9.75                       # light court corner
PAV = 6.6                                  # two-window end pavilions
BASE, BELT, FRIEZE, ATTIC, ROOF = 10.8, 21.9, 38.4, 41.9, 45.2

STONE = ashlar("ded3bf")
TRIM = "e6dcc9"
RELIEF = "d3c8b5"
BRICK = brick("dacebb")
REAR = brick("c8b8a1")
JOINT = "b5a793"
FRAME = metal("2c3331")
DECK = pavers("b5afa3")
TAR = "77746f"
WHITE = "d8d6cf"


def body(inset):
    return [(CX, S+.06), (CX, CY), (E-.06, CY), (E-.06, N-inset),
            (W+inset, N-inset), (W+inset, S+.06)]


def room(floor, bay, side):
    """The same occupied rooms at both scales, mostly dark."""
    k = (floor*113 + bay*71 + side*241 + floor*bay*17) % 997
    k = (k*k + 37*k) % 101
    if k < 12:
        return warm("8b9390")
    if k < 19:
        return window("7f949c")
    return glass(("3d4d55", "4a5a61", "33434c")[k % 3])


def cornice(m, z, top, p, tint=TRIM, broken=True):
    """One mitred moulding around both street fronts, following the pavilions."""
    broken = broken and m.detail
    d = .25 if broken else 0
    path = [(E, N+p)]
    if broken:
        path += [(E-PAV-p, N+p), (E-PAV-p, N-d+p), (W+PAV+p, N-d+p), (W+PAV+p, N+p)]
    path += [(W-p, N+p)]
    if broken:
        path += [(W-p, N-PAV-p), (W+d-p, N-PAV-p), (W+d-p, S+PAV+p), (W-p, S+PAV+p)]
    path += [(W-p, S), (W+.6, S), (W+.6, N-.6), (E, N-.6)]
    m.prism(path, z, top, tint, bottom=m.detail)


def sash(m, wall, s, z, w, h, paint, out, sill=True):
    wall.panel(s, z, w, h, paint, out+.05)
    if not m.detail:
        return
    for x in (-1, 1):
        wall.panel(s+x*(w/2-.04), z, .08, h, FRAME, out+.075)
    wall.panel(s, z+h*.5, w, .09, FRAME, out+.08)
    wall.panel(s, z+h-.09, w, .09, FRAME, out+.08)
    if sill:
        wall.box(s, z-.16, w+.3, .2, .16, TRIM, out+.1)


def fan(m, wall, s, z, w, out):
    """Splayed joints of a flat brick arch."""
    for i in (-2, -1, 0, 1, 2):
        a, b = s+i*w*.2, s+i*w*.31
        m.quad(wall.pt(a-.025, z+.05, out), wall.pt(a+.025, z+.05, out),
               wall.pt(b+.025, z+.6, out), wall.pt(b-.025, z+.6, out), JOINT)


def base(m, wall, side, bays):
    """Two-story limestone order: flared piers, bronze bays, carved spandrels."""
    core = -.9
    edge = [0] + [a for a, _ in bays[1:]] + [wall.length]
    for i, (a, b) in enumerate(bays):
        lo = a + (1.65 if i == 0 else .85)
        hi = b - (1.65 if i == len(bays)-1 else .85)
        s, w = (lo+hi)/2, hi-lo
        door = (side == 0 and i == 3) or (side == 1 and i == 0)
        if side == 0 and i == 3:
            # Deep portal, tall transom and three metal doors.
            wall.panel(s, 0, w, 9.7, "7b7264", core+.02)
            wall.panel(s, .1, w-.5, 7.2, FRAME, core+.05)
            wall.panel(s, 3.3, w-.8, 3.6, warm("9a8c70"), core+.09)
            for x in (-1, 0, 1):
                wall.panel(s+x*(w-.6)/3, .2, (w-.6)/3-.16, 2.7, glass("46545a"), core+.09)
            if m.detail:
                for x in range(-3, 4):
                    wall.panel(s+x*w*.115, 3.3, .07, 3.6, FRAME, core+.13)
                for z in (4.5, 5.7):
                    wall.panel(s, z, w-.8, .07, FRAME, core+.14)
                m.beam(wall.pt(s, 9.7, -.3), wall.pt(s, 8.1, -.3), .03, FRAME, 4)
                wall.box(s, 7.3, .5, .5, .8, warm("dbb87e"), -.3)
            continue
        wall.panel(s, 0, w, 9.7, FRAME, core+.03)
        if m.detail:
            wall.box(s, 0, w, .5, .75, "393a37", core+.2)
        for floor, z, h in ((0, .85, 4.65), (1, 6.8, 2.75)):
            if door and floor == 0:
                continue
            paint = room(floor, i, side)
            if not m.detail:
                wall.panel(s, z, w-.2, h, paint, core+.08)
                continue
            for x in (-1, 0, 1):
                pw = w*(.44 if x == 0 else .22)
                wall.panel(s+x*w*.36, z, pw-.12, h*.7, paint, core+.08)
                wall.panel(s+x*w*.36, z+h*.73, pw-.12, h*.25, paint, core+.08)
        wall.box(s, 5.55, w, .5, 1.15, STONE, core+.3)
        if m.detail:
            wall.box(s, 5.75, w*.62, .1, .7, TRIM, core+.58)
            for x in (-1, 1):
                wall.box(s+x*w*.18, 5.92, .5, .1, .34, RELIEF, core+.66)
        if door:
            # Leonard Street entrance below a segmental pediment.
            wall.box(s, 0, w*.9, .8, 5.1, STONE, core+.5)
            wall.panel(s, .1, w*.52, 3.7, FRAME, core+.93)
            wall.panel(s, .2, w*.44, 2.5, warm("8f846d"), core+.97)
            wall.panel(s, 2.9, w*.44, .75, warm("a5946f"), core+.97)
            wall.box(s, 4.2, w*.98, 1.1, .25, TRIM, core+.6)
            n, r = 8, w*.47
            for j in range(n):
                p = [-cos(pi*q/n)*r for q in (j, j+1)]
                q = [4.45 + .85*(1-(x/r)**2) for x in p]
                m.quad(wall.pt(s+p[0], 4.45, .22), wall.pt(s+p[1], 4.45, .22),
                       wall.pt(s+p[1], q[1], .22), wall.pt(s+p[0], q[0], .22), TRIM)
                m.quad(wall.pt(s+p[0], q[0], .22), wall.pt(s+p[1], q[1], .22),
                       wall.pt(s+p[1], q[1], core), wall.pt(s+p[0], q[0], core), TRIM)

    for i, x in enumerate(edge):
        last = i == len(edge)-1
        if side == 1 and last:
            continue                       # the Church front owns the corner pier
        end = i == 0 or last
        w = 1.65 if end else 1.7
        s = x + (.825 if i == 0 else -.825 if last else 0)
        if side == 0 and i == 0:
            m.box(W+.825, N-.825, 0, 1.65, 1.65, 9.7, STONE, top=False, bottom=False)
            m.box(W+.825, N-.825, 0, 2.05, 2.05, 3, STONE, bottom=False)
            m.box(W+.825, N-.825, 3, 1.88, 1.88, .35, TRIM, bottom=False)
        else:
            wall.box(s, 0, w, 1, 9.7, STONE, -.5)
            if m.detail:
                wall.box(s, 0, w+(.1 if end else .4), 1.2, 3, STONE, -.4)
                wall.box(s, 3, w+(.05 if end else .22), 1.1, .35, TRIM, -.44)
        if m.detail:
            for z in (.95, 1.95):
                wall.panel(s, z, w+(.1 if end else .4), .07, JOINT, .22)
            for z in (4.1, 4.95, 5.8, 6.65):
                wall.panel(s, z, w, .07, JOINT, .025)
            if (i in (0, 1) or i >= len(edge)-2):
                shield(m, wall, s, 8.2)
            else:
                wall.box(s, 9.2, w+.16, .3, .3, TRIM, 0)
    if side == 1 and m.detail:
        # Return faces of the shared corner pier.
        s = wall.length-.825
        for z in (.95, 1.95):
            wall.panel(s, z, 2.05, .07, JOINT, .22)
        for z in (4.1, 4.95, 5.8, 6.65):
            wall.panel(s, z, 1.65, .07, JOINT, .025)
        shield(m, wall, s, 8.2)


def shield(m, wall, s, z):
    """Our own plain cartouche in low relief, without a copied emblem."""
    for r, out, tint in ((1, .1, TRIM), (.62, .17, RELIEF)):
        pts = [(-.4, .75), (-.58, .2), (-.42, -.5), (0, -.85), (.42, -.5), (.58, .2), (.4, .75)]
        ring = [wall.pt(s+x*r, z+y*r, out) for x, y in pts]
        back = [wall.pt(s+x*r, z+y*r, 0) for x, y in pts]
        for i in range(1, 6):
            m.tri(ring[0], ring[i], ring[i+1], tint)
        for i in range(7):
            j = (i+1) % 7
            m.quad(back[i], back[j], ring[j], ring[i], tint)


def arcade(m, wall, side, a, b, bays):
    """Three stories gathered beneath rusticated segmental arches."""
    pitch = (b-a)/bays
    front, core = -.25, -.75
    half = pitch/2 - .78
    for i in range(bays+1):
        s = a + i*pitch
        w = .78 if i in (0, bays) else 1.56
        s += .39 if i == 0 else -.39 if i == bays else 0
        wall.box(s, BASE, w, .5, BELT-BASE-.1, BRICK, front-.25)
        if m.detail:
            for j in range(15):
                wall.panel(s, BASE+.55+j*.61, w, .06, JOINT, front+.02)
            if 0 < i < bays:               # foliate drop reduced to a tapered block
                wall.box(s, 20.2, .72, .22, .95, TRIM, front+.08)
                wall.box(s, 19.6, .38, .2, .6, TRIM, front+.07)
    for i in range(bays):
        s = a + (i+.5)*pitch
        wall.panel(s, BASE, 2*half, BELT-BASE-.4, FRAME, core+.03)
        for floor, z, h in ((2, 11.35, 2.05), (3, 14.85, 2.4), (4, 18.45, 2.3)):
            for x in (-1, 0, 1):
                w = 2*half*(.4 if x == 0 else .26)
                pane = room(floor, i*3+x+1, side)
                wall.panel(s+x*2*half*.345, z, w-.08, h, pane, core+.07)
            if m.detail:
                wall.panel(s, z+h*.5, 2*half-.12, .08, FRAME, core+.1)
                for x in (-1, 1):
                    wall.box(s+x*half*.42, z, .13, .14, h, FRAME, core+.12)
        for z in (13.45, 17.3):
            if not m.detail:
                wall.panel(s, z, 2*half, 1.1, TRIM, core+.31)
            else:
                wall.box(s, z, 2*half, .3, 1.1, TRIM, core+.16)
                wall.box(s, z+.33, half*.75, .09, .42, RELIEF, core+.35)
                for x in (-1, 1):
                    wall.box(s+x*half*.72, z+.38, .3, .09, .3, RELIEF, core+.35)
        # Arch face and soffit share the exact same curve.
        n = 10 if m.detail else 4
        curve = [(-half*cos(pi*j/n), 0) for j in range(n+1)]
        curve = [(x, 19.75+.95*(1-(x/half)**2)) for x, _ in curve]
        for (x, z), (u, v) in zip(curve, curve[1:]):
            m.quad(wall.pt(s+x, z, front), wall.pt(s+u, v, front),
                   wall.pt(s+u, BELT-.1, front), wall.pt(s+x, BELT-.1, front), BRICK)
            m.quad(wall.pt(s+x, z, core), wall.pt(s+u, v, core),
                   wall.pt(s+u, v, front), wall.pt(s+x, z, front), TRIM)
        if m.detail:
            for j in range(-4, 5):
                x = half*j*.235
                z = 19.75+.95*(1-(x/half)**2)
                u = x*1.13
                m.quad(wall.pt(s+x-.03, z, front+.02), wall.pt(s+x+.03, z, front+.02),
                       wall.pt(s+u+.03, z+.68, front+.02), wall.pt(s+u-.03, z+.68, front+.02), JOINT)


def pavilion(m, wall, side, s, first):
    lows = (BASE+.35, BASE+4, BASE+7.5)
    levels = [(2+i, z) for i, z in enumerate(lows)]
    levels += [(5+i, BELT+.35+i*3.3) for i in range(5)]
    if m.detail:
        for z0, count in ((BASE+.55, 17), (BELT+.5, 26)):
            for i in range(count):
                wall.panel(s, z0+i*.61, PAV-.02, .06, JOINT, .02)
    for floor, z in levels:
        for j in (-1, 1):
            x = s+j*1.22
            if m.detail:                   # smooth jamb interrupts the brick joints
                wall.panel(x, z+.4, 1.32, 2.2, BRICK, .032)
                fan(m, wall, x, z+2.55, 1.15, .045)
            sash(m, wall, x, z+.45, 1.12, 2.05, room(floor, first+(j > 0), side), .03)
    for j in (-1, 1):
        sash(m, wall, s+j*1.22, FRIEZE+.45, 1.1, 1.95, room(10, first+(j > 0), side), 0, False)
        sash(m, wall, s+j*1.22, ATTIC+.72, 1.02, 1.55, room(11, first+(j > 0), side), 0)
    for x, w in ((-2.55, 1.15), (0, .95), (2.55, 1.15)):
        flutes(m, wall, s+x, w, 0)


def flutes(m, wall, s, w, out):
    if not m.detail:
        wall.panel(s, FRIEZE+.15, w, 2.75, TRIM, out+.08)
    else:
        wall.box(s, FRIEZE+.15, w, .16, 2.75, TRIM, out+.08)
        for i in range(4):
            wall.panel(s+(i-1.5)*w*.22, FRIEZE+.55, .09, 1.95, JOINT, out+.185)


def middle(m, wall, side, a, b, bays, first):
    pitch, front = (b-a)/bays, -.25
    for i in range(bays):
        s = a+(i+.5)*pitch
        step = pitch*.285
        for j in (-1, 0, 1):
            bay = first+i*3+j+1
            for floor in range(5):
                sash(m, wall, s+j*step, BELT+.8+floor*3.3, 1.02, 2.0,
                     room(5+floor, bay, side), front, False)
            sash(m, wall, s+j*step, FRIEZE+.45, 1.02, 1.95, room(10, bay, side), front, False)
        for j in (-1, 1):
            sash(m, wall, s+j*pitch*.25, ATTIC+.72, 1.0, 1.55,
                 room(11, first+i*2+(j > 0), side), front)
        if m.detail:
            for floor in range(5):
                wall.box(s, BELT+.64+floor*3.3, step*2+1.4, .18, .16, TRIM, front+.09)
        if i:
            flutes(m, wall, a+i*pitch, .7, front)


def rear(m):
    """Plain party walls and the light court. Window layout is estimated."""
    for wall, side, bays, start in (
        (m.wall((CX, S+.06), (CX, CY)), 2, 3, 2),
        (m.wall((CX, CY), (E-.06, CY)), 3, 4, 2),
        (m.wall((E-.06, CY), (E-.06, N-PAV)), 4, 4, 8),
        (m.wall((W+PAV, S+.06), (CX, S+.06)), 5, 3, 9),
    ):
        for i in range(bays):
            for floor in range(start, 12):
                if side > 3 and i in (0, bays-1):
                    continue
                z = BASE+.95+(floor-2)*3.42
                sash(m, wall, (i+.5)*wall.length/bays, z, 1.15, 1.85,
                     room(floor, i, side), 0)


def rim(m, ring, z, h, tint, t=.3, cap=WHITE):
    for wall in m.walls(ring):
        wall.box(wall.length/2, z, wall.length, t, h, tint, -t/2, cap)


def roof(m):
    # North and west terrace, with the narrow Leonard Street pool.
    m.box(4.6, 13.7, ROOF, 12.6, 3.3, .75, WHITE, top=DECK, bottom=False)
    m.box(5.2, 13.75, ROOF+.75, 9.2, 2.15, .05, water("49b7c5"), bottom=False)
    for x, y, h in ((-12.1, 15.2, 2.6), (-12, 11.8, 2.9), (-12.1, 8.6, 2.6), (-12, 3.2, 1.8),
                    (-12.1, -2.5, 1.9), (-12, -8, 1.8), (-12.1, -13.3, 1.9),
                    (9.8, 10.2, 2.5), (12.8, 11.1, 2.6)):
        if m.detail:
            m.box(x, y, ROOF, 1.05, 2.0, .5, "796c5e", bottom=False)
        m.tree(x, y, ROOF+.45, h, "")

    # First penthouse floor, set well behind the original parapet.
    low = [(-9, -16.7), (CX-.05, -16.7), (CX-.05, CY-.05), (E-.1, CY-.05), (E-.1, 8.35), (-9, 8.35)]
    m.prism(low, ROOF, 49.3, REAR, cap=DECK)
    west = m.wall((-9, 8.35), (-9, -16.7))
    north = m.wall((E-.1, 8.35), (-9, 8.35))
    for side, wall, bays in ((6, west, 9), (7, north, 9)):
        pitch = wall.length/bays
        for i in range(bays):
            wall.panel((i+.5)*pitch, ROOF+.25, pitch*.76, 2.65, room(12, i, side), .05)
            if m.detail:
                wall.panel((i+.5)*pitch, ROOF+.25, .09, 2.65, FRAME, .09)
        wall.box(wall.length/2, 48.75, wall.length+.3, .6, .28, WHITE, .15)
        wall.box(wall.length/2, 49.3, wall.length, .2, .7, REAR, -.12, WHITE)

    # Hollow brick parapet volume over the south party wall.
    m.box(-4.4, -18.35, ROOF, 17.6, 3, 3.5, BRICK, top=TAR, bottom=False)
    rim(m, rectangle(-4.4, -18.35, 17.6, 3), 48.7, .75, BRICK)

    # Upper floor wraps the court. Its mechanical well stays open.
    high = [(-1.6, -16.3), (CX-.08, -16.3), (CX-.08, CY-.08), (10.2, CY-.08), (10.2, -1.4),
            (E-.14, -1.4), (E-.14, 2.7), (10.1, 2.7), (10.1, .9), (.1, .9), (.1, -4.6), (-1.6, -4.6)]
    m.prism(high, 49.3, 52.75, REAR, cap=TAR)
    if m.detail:
        rim(m, high, 52.75, .38, REAR, .22)
    m.box(12.8, 5.2, 49.3, 5.45, 5, 4.65, REAR, top=TAR, bottom=False)
    if m.detail:
        rim(m, rectangle(12.8, 5.2, 5.45, 5), 53.95, .25, REAR, .2)
    for a, b, side, bays in (((10.1, .9), (.1, .9), 8, 4), ((.1, .9), (.1, -4.6), 9, 2),
                             ((-1.6, -4.6), (-1.6, -16.3), 10, 4)):
        wall = m.wall(a, b)
        for i in range(bays):
            wall.panel((i+.5)*wall.length/bays, 49.55, wall.length/bays*.7, 2.35,
                       room(13, i, side), .05)
    m.box(E-.25, -5.6, 49.3, .3, 8.4, 4.1, REAR, top=WHITE, bottom=False)
    m.box(12.8, CY+.08, 49.3, 5.1, .3, 4.1, REAR, top=WHITE, bottom=False)

    # Cooling units, stair heads and skylights at the surveyed positions.
    m.box(12.75, -5.3, 49.6, 3.9, 5.4, 4, WHITE, bottom=True)
    for y in (-4, -6.6):
        m.column(12.75, y, 53.6, 1.05, .3, metal("8e9696"), 14 if m.detail else 8, cap="3e4545")
    m.box(.1, -10.6, 52.75, 3.8, 3.8, 2.3, REAR, top=TAR, bottom=False)
    m.box(3.2, -7.9, 52.75, 2.2, 3.1, 2.5, WHITE, bottom=False)
    m.box(3.1, -.5, 52.75, 1.8, 1.4, 1.8, WHITE, bottom=False)
    for x, y, w, d in ((7.4, -2.7, 4.4, 2), (7.3, -7.2, 3, 1.9), (2.6, 5.5, 1.5, 3.4)):
        z = 49.3 if y > 0 else 52.75
        m.box(x, y, z, w, d, .55, WHITE, bottom=False)
        m.box(x, y, z+.55, w-.3, d-.3, .05, glass("65808a"), bottom=False)
        if m.detail:
            for i in range(1, 5):
                if w > d:
                    m.box(x-w/2+i*w/5, y, z+.6, .09, d-.3, .05, WHITE, bottom=False)
                else:
                    m.box(x, y-d/2+i*d/5, z+.6, w-.3, .09, .05, WHITE, bottom=False)
    if m.detail:
        for x, y in ((11.2, -.7), (11.2, .7), (14.3, -.6)):
            m.column(x, y, 52.75, .5, 1.1, WHITE, 10)
        m.column(6.3, 5, 49.3, .05, 2.3, FRAME, 5)
        m.column(6.3, 5, 51.3, 1.25, .55, "e7e2d5", 8, upper=0)
        for x, y, tint in ((-6.8, -13.2, "4d7ba4"), (-4.6, -14, "cf7f70")):
            m.box(x, y, 49.3, 1.8, 1.4, .6, tint, bottom=False)


def build(m):
    church = m.wall((W, N), (W, S))
    leonard = m.wall((E, N), (W, N))

    m.prism(body(.9), -.4, BASE, BRICK, cap=False)
    m.prism(body(.75), BASE, BELT, BRICK, cap=False)
    m.prism(body(.25), BELT, ROOF, BRICK, cap=DECK)
    for x, y in ((W+PAV/2, N-PAV/2), (E-PAV/2, N-PAV/2), (W+PAV/2, S+PAV/2)):
        m.box(x, y, BASE, PAV, PAV, ROOF-BASE, BRICK, top=False, bottom=False)

    for side, wall, count in ((0, church, 5), (1, leonard, 3)):
        a, b = PAV, wall.length-PAV
        pitch = (b-a)/count
        base(m, wall, side, [(0, a)] + [(a+i*pitch, a+(i+1)*pitch) for i in range(count)]
             + [(b, wall.length)])
        arcade(m, wall, side, a, b, count)
        pavilion(m, wall, side, PAV/2, 0)
        middle(m, wall, side, a, b, count, 2)
        pavilion(m, wall, side, wall.length-PAV/2, 2+3*count)

    cornice(m, 9.7, 10.35, .06, STONE, False)
    cornice(m, 10.35, BASE, .68, TRIM, False)
    cornice(m, BELT-.5, BELT, .38)
    if m.detail:
        cornice(m, FRIEZE-.2, FRIEZE+.12, .2)
        cornice(m, ATTIC-.75, ATTIC-.35, .22)
    cornice(m, ATTIC-.35, ATTIC, .55)
    cornice(m, ROOF-.25, ROOF+.15, .3)
    cornice(m, ROOF+.15, ROOF+.5, .62)
    cornice(m, ROOF+.5, ROOF+1.0, .05, STONE)
    # Raised coping and a small crest over every pavilion front.
    for wall, spots in ((church, (PAV/2, church.length-PAV/2)),
                        (leonard, (PAV/2, leonard.length-PAV/2))):
        for s in spots:
            wall.box(s, ROOF+1, 3.6, .5, .42, STONE, -.25)
            wall.box(s, ROOF+1.42, 1.1, .4, .45, TRIM, -.25)
    m.box(E-.2, (N+8.35)/2-.3, ROOF, .28, N-8.95, 1, REAR, top=WHITE, bottom=False)

    rear(m)
    roof(m)
    if m.detail:
        # Blank flags beside the Church Street portal.
        for s in (church.length/2-2.35, church.length/2+2.35):
            m.beam(church.pt(s, 6.7, .05), church.pt(s, 9.5, 2.5), .05, WHITE, 5)
            p, q = church.pt(s, 7.9, 1.1), church.pt(s, 9.3, 2.33)
            r, t = church.pt(s, 6.2, 2.1), church.pt(s, 5.7, 1.3)
            m.quad(p, q, r, t, "22332f")
            m.quad(t, r, q, p, "22332f")
