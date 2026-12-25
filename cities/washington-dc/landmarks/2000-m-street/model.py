"""2000 M Street NW: a deep precast window grid under a roof full of dishes.

The roof outline follows the District survey. Bay counts, rooftop positions
and storey divisions are estimates by eye.
"""
from math import cos, hypot, sin, pi, tau, radians
from art import edges, glass, metal, rectangle, warm, washed, window

# Roof edge, counterclockwise from the southwest annex.
ROOF = [(-28.5, -26.3), (-10.9, -26.3), (-10.9, -32.0), (21.83, -32.0),
        (22.07, 35.2), (-17.06, 35.4), (-17.17, -7.15), (-28.5, -7.1)]
# Precast face, set back under the coping on the two streets.
FACE = [(-28.4, -26.2), (-10.8, -26.2), (-10.8, -31.9), (21.43, -31.9),
        (21.66, 34.8), (-16.98, 35.0), (-17.08, -7.25), (-28.4, -7.2)]
# Recessed shopfronts. The upper floors overhang M and 20th Streets.
SHOP = [(-28.4, -26.2), (-10.8, -26.2), (-10.8, -31.9), (19.6, -31.9),
        (19.8, 33.0), (-16.98, 33.2), (-17.08, -7.25), (-28.4, -7.2)]
EAST, NORTH = 3, 4

DECK, MAST = 28.43, 36.45      # median and maximum survey heights
SOFFIT, FIRST, STOREY, FLOORS = 3.9, 4.95, 3.29, 7
PENT = 33.3

PLACE = dict(
    name="2000 M Street", at=[-77.0453072, 38.9052296], angle=0,
    group="building", detail=62,
    view=[1, 3, 13, 18.35, 57, 221],
    replace=[[(-27.5, -31), (20.8, -31), (21, 34.2), (-16, 34.4), (-16.1, -8.2), (-27.5, -8.1)]],
)

STONE, REVEAL, SILL = "d2c6b2", "c0b39f", "dbcfba"
JOINT, GRANITE, COPING = "a99f90", "3b4144", metal("a5aaa9")
MEMBRANE, STEEL, WHITE = "bfbdb4", metal("b9bebd"), "e6e7e3"
PANES = [glass("3a444b"), glass("455058"), glass("333c42")]
ROOMS = [window("68665c"), warm("6b6455")]


def inset(ring, d):
    """Offset a nearly rectangular outline inward by a fixed distance."""
    out = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-ax, y-ay), hypot(bx-x, by-y)
        out.append((x-d*((y-ay)/p+(by-y)/q), y+d*((x-ax)/p+(bx-x)/q)))
    return out


def pane(side, floor, bay):
    """The same occupied rooms at both scales, in pairs of bays."""
    k = (side*37 + floor*53 + (bay//2)*29 + floor*(bay//2)*17) % 101
    if k < 15:
        return ROOMS[k % 2]
    return PANES[(side + floor*5 + bay*7 + bay//3) % 3]


def grid(m, w, side, count):
    """Splayed precast openings with the glass set at the back."""
    step = w.length/count
    ow, pw, deep = step*.76, step*.55, .46
    for j in range(FLOORS):
        z = FIRST + j*STOREY
        lo, hi = z+.36, z+STOREY-.34
        plo, phi = lo+.22, hi-.05
        for i in range(count):
            s = (i+.5)*step
            tint = pane(side, j, i)
            if not m.detail:
                w.panel(s, plo, pw*1.12, phi-plo, tint, .04)
                continue
            a = [w.pt(s-ow/2, lo), w.pt(s+ow/2, lo), w.pt(s+ow/2, hi), w.pt(s-ow/2, hi)]
            b = [w.pt(s-pw/2, plo, -deep), w.pt(s+pw/2, plo, -deep),
                 w.pt(s+pw/2, phi, -deep), w.pt(s-pw/2, phi, -deep)]
            for k, paint in enumerate((SILL, REVEAL, JOINT, REVEAL)):
                m.quad(a[k], a[(k+1) % 4], b[(k+1) % 4], b[k], paint)
            m.quad(*b, tint)
            w.panel(s, hi, step, STOREY-hi+lo, STONE, 0)     # spandrel above
        if m.detail:
            for i in range(count+1):
                left = 0 if i == 0 else (i-.5)*step + ow/2
                right = w.length if i == count else (i+.5)*step - ow/2
                w.panel((left+right)/2, lo, right-left, hi-lo, STONE, 0)
    if m.detail:
        w.panel(w.length/2, SOFFIT, w.length, FIRST+.36-SOFFIT, STONE, 0)
        for i in range(1, count):
            w.panel(i*step, FIRST+.36, .055, FLOORS*STOREY-.36, JOINT, .025)


def rear(w, side, count, start=0., stop=None):
    """Plain service elevations around the light well. Rhythm is estimated."""
    stop = w.length if stop is None else stop
    step = (stop-start)/count
    for j in range(FLOORS):
        for i in range(count):
            w.panel(start+(i+.5)*step, FIRST+j*STOREY+.8, step*.5, 1.9, pane(side, j, i), .04)


def shops(m, w, face, side, count):
    """Glass bays behind stone piers, dark granite by the M Street doors."""
    step = w.length/count
    for i in range(count):
        s = (i+.5)*step
        occupied = (i*5+side) % 4 == 0
        w.panel(s, .35, step*.8, 2.75, ROOMS[1] if occupied else PANES[i % 3], .04)
        w.panel(s, 3.18, step*.8, .5, WHITE, .05)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(s+k*step*.265, .35, .09, 2.75, STEEL, .08)
    bay = face.length/count
    for i in range(count+1):
        dark = side == NORTH and 1 <= i <= count-2
        wide = 1.5 if i in (0, count) else 1.0
        s = min(max(i*bay, wide/2), face.length-wide/2)
        face.box(s, -2, wide, .95, SOFFIT+2, GRANITE if dark else STONE, -.48, top=False)


def dish(m, x, y, r, az, tint=WHITE, z=DECK, lift=40):
    """A shallow reflector on a post. `az` is its compass heading."""
    n = 12 if m.detail else 8
    a, e = radians(az), radians(lift)
    ux, uy = sin(a), cos(a)
    d = (cos(e)*ux, cos(e)*uy, sin(e))
    u, v = (-uy, ux, 0), (-sin(e)*ux, -sin(e)*uy, cos(e))
    c = (x, y, z+.75+r*.8)

    def ring(radius, along):
        return [tuple(c[k]+d[k]*along+radius*(cos(tau*i/n)*u[k]+sin(tau*i/n)*v[k])
                      for k in range(3)) for i in range(n)]
    back = tuple(c[k]-d[k]*r*.32 for k in range(3))
    rim = ring(r, 0)
    if m.detail:
        mid = ring(r*.55, -r*.22)
        for i in range(n):
            m.tri(back, mid[i-1], mid[i], tint)
            m.quad(mid[i-1], rim[i-1], rim[i], mid[i], tint)
        feed = tuple(c[k]+d[k]*r*.62 for k in range(3))
        for i in (1, 5, 9):
            m.beam(rim[i], feed, .035, STEEL, 3)
        m.beam(tuple(c[k]+d[k]*r*.5 for k in range(3)), feed, .14, STEEL, 4)
    else:
        for i in range(n):
            m.tri(back, rim[i-1], rim[i], tint)
    m.beam((x, y, z), back, .17 if r > 1.5 else .1, STEEL, 4)


def ballast(m, x, y, size, turn):
    """Paver blocks around the foot of a freestanding dish."""
    if m.detail:
        for k in range(4):
            a = turn+k*pi/2
            m.box(x+cos(a)*size/2, y+sin(a)*size/2, DECK, .8, size, .3,
                  "84817a", a, bottom=False)


def condenser(m, x, y, w, d, h=1.3, z=DECK, fans=3):
    m.box(x, y, z, w, d, h, STEEL, bottom=False)
    if m.detail:
        for i in range(fans):
            t = (i+.5)/fans-.5
            m.column(x+(w*t if w > d else 0), y+(d*t if d >= w else 0), z+h+.03,
                     min(w, d)*.36, .06, "4d5458", 8)


def roof(m):
    # Penthouse with the open cooling-tower well at its south end.
    m.box(2.2, 6.3, DECK, 16.4, 33.4, PENT-DECK, "aeaba2", top="cbc9c1", bottom=False)
    for x, y, w, d in ((-5.85, -15.2, .3, 9.6), (10.25, -15.2, .3, 9.6), (2.2, -19.85, 16.4, .3)):
        m.box(x, y, DECK, w, d, PENT-DECK, "aeaba2", top=COPING, bottom=False)
    for x in (0, 5):
        m.box(x, -15.2, DECK, 3.1, 6, 3.7, STEEL, bottom=False)
        m.column(x, -15.2, DECK+3.7, 1.3, .35, "50585c", 12 if m.detail else 8)
    if m.detail:
        for w in m.walls(rectangle(2.2, 6.3, 16.4, 33.4))[1:]:
            w.panel(w.length/2, PENT-.35, w.length, .35, COPING, .05)
        m.box(-3, 1.9, PENT, 1.9, 4.2, .35, "777d7d", bottom=False)
        for y in (11, 15):
            m.box(-4.6, y, PENT, .8, .8, .3, "8a8780", bottom=False)

    # The slender guyed mast is the highest measured point.
    m.column(2.6, 25, DECK, .11, MAST-DECK, metal("7d7771"), 5 if m.detail else 4, .07)
    if m.detail:
        for x, y in ((-6, 30.5), (10.5, 30.5), (2.6, 23.2)):
            m.wire((2.6, 25, 34.2), (x, y, DECK if y > 24 else PENT), .018, "6f7475")

    # Freestanding dishes around the north and east edges.
    dark = "6b6e6d"
    for x, y, r, az, tint, block in (
            (-13.0, 29.2, 2.2, 205, WHITE, 4.8), (-.4, 30.4, 1.7, 190, WHITE, 0),
            (5.4, 32.3, .8, 200, WHITE, 0), (17.6, 29.2, 2.7, 145, dark, 5.2),
            (16.4, 20.2, 2.7, 150, dark, 5), (-9.4, 18.8, 2.5, 160, dark, 4.8),
            (-14.2, 22.6, 1.2, 150, dark, 0), (19.6, 6.0, 1.7, 110, dark, 3),
            (14.6, 4.1, 1.7, 215, WHITE, 0), (18.2, -1.4, 2.2, 205, WHITE, 4.4),
            (-14.2, 3.8, 1.4, 225, WHITE, 0), (-11.0, 3.8, 1.3, 215, WHITE, 0),
            (-12.2, -1.0, 1.6, 120, WHITE, 0), (13.2, -19.6, 1.4, 220, WHITE, 0),
            (16.8, -18.8, 1.4, 130, WHITE, 0), (7.2, -23.4, 1.3, 150, WHITE, 0)):
        if block:
            ballast(m, x, y, block, radians(az))
        dish(m, x, y, r, az, tint)

    # Steel dunnage and a second cluster on the southwest wing.
    rails = [(-20, y, 15.6, .22) for y in (-25, -21.4, -17.6, -13.6)]
    rails += [(x, -19.3, .22, 11.6) for x in (-27.7, -22.5, -17.2, -12.3)]
    rails += [(15, y, 6.4, .2) for y in (-5.6, -9.4, -13.2, -17)]
    rails += [(x, -11.3, .2, 11.6) for x in (11.9, 18.1)]
    for i, (x, y, w, d) in enumerate(rails):
        if m.detail or i % 3 == 0:
            m.box(x, y, DECK+.55+(.02 if w < d else 0), w, d, .24, STEEL)
    for x, y, r, az in ((-25.6, -19.6, 2.2, 215), (-19.4, -17.0, 2.1, 215),
                        (-14.4, -17.0, 2.1, 140), (-21.0, -23.2, 2.3, 140),
                        (-18.9, -11.4, 1.6, 120), (-9.0, -13.0, 1.5, 130)):
        dish(m, x, y, r, az, z=DECK+.5)
    m.box(-25.3, -10.5, DECK, 6, 6.2, .55, MEMBRANE, bottom=False)
    m.box(-13.4, -9.8, DECK, 5.8, 2.6, 2, WHITE, bottom=False)

    # Air handling plant and connected ducts.
    condenser(m, 16.8, 13.7, 4.3, 1.2, fans=4)
    condenser(m, 16.8, 10.9, 4.3, 1.2, fans=4)
    condenser(m, 12.7, 12.4, 1.2, 4.3, fans=4)
    for x, y, w, d, h in ((-9.3, -26.4, 1.1, 8.4, 1.1), (-5.6, -26.8, 6.2, 1, 1),
                          (-5.0, -29.4, 5.6, 2.4, 1.6), (10.2, -28.8, 2.2, 1.4, 1.2)):
        m.box(x, y, DECK, w, d, h, STEEL, bottom=False)
    for x in (-.8, 1.6, 4):
        condenser(m, x, -28.6, 1.2, 3.2, fans=3)


def build(m):
    m.prism(SHOP, -2.5, SOFFIT, STONE, cap=False)
    m.prism([(-28.4, -31.9), (-10.8, -31.9), (-10.8, -26.2), (-28.4, -26.2)],
            -2.5, 4.6, "b9b0a2", "a9a7a0")
    m.cap(FACE[::-1], SOFFIT, "bfb9ad")

    # In detail, the core stands behind the splayed bays on both streets.
    core = list(FACE)
    if m.detail:
        core[3], core[4], core[5] = (20.83, -31.9), (21.06, 34.2), (-16.98, 34.4)
    m.prism(core, SOFFIT, DECK-.45, STONE, cap=False)
    walls = m.walls(FACE)
    grid(m, walls[EAST], EAST, 43)
    grid(m, walls[NORTH], NORTH, 25)
    if m.detail:
        # Close the short returns where the precast skin meets its neighbors.
        for w, s in ((m.wall((20.83, -31.9), (21.43, -31.9)), .3),
                     (m.wall((-16.98, 35), (-16.98, 34.4)), .3)):
            w.panel(s, SOFFIT, .6, DECK-.45-SOFFIT, STONE, 0)
    rear(walls[0], 0, 6)
    rear(walls[1], 1, 2)
    rear(walls[5], 5, 6, walls[5].length-18.2)
    rear(walls[6], 6, 4)
    rear(walls[7], 7, 6)

    front = m.walls(SHOP)
    shops(m, front[EAST], walls[EAST], EAST, 11)
    shops(m, front[NORTH], walls[NORTH], NORTH, 6)

    # One continuous coping face, with the membrane set just below its rim.
    inner = inset(ROOF, .36)
    m.sides(ROOF, DECK-.45, ROOF, DECK+.2, COPING)
    for (a, b), (c, d) in zip(edges(ROOF), edges(inner)):
        m.quad((*a, DECK+.2), (*b, DECK+.2), (*d, DECK+.2), (*c, DECK+.2), COPING)
    m.sides(inner[::-1], DECK, inner[::-1], DECK+.2, COPING)
    m.cap(inner, DECK, MEMBRANE)
    m.cap(ROOF[::-1], DECK-.45, COPING)

    # A thin entrance canopy crosses the middle of M Street.
    m.box(2.5, 35.7, 3.5, 24.9, 1.8, .4, WHITE)
    if m.detail:
        for i in range(7):
            m.box(-7.7+i*3.4, 35.75, 3.46, 1.5, .6, .03, washed("fff0d2"))
        for x in (-4, 2.5, 9):
            m.light(x, 35.6, 3.1, 4, "ffd9a0")
    roof(m)
