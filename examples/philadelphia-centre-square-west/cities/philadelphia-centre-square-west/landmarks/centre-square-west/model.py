"""Centre Square West, the taller tower of Centre Square, Philadelphia.

Set out in U (east along Market Street) and V (north), in metres from the
middle of the tower. The model frame is turned half way round so that Market
Street lies on the negative Y side. Heights follow the 2015 federal lidar,
less 12.3 m for the ground. The shared podium, atrium and east tower are left
to the map.
"""
from math import cos, hypot, sin, tau

from art import Wall, glass, metal, warm

PLACE = dict(
    name="Centre Square West",
    at=[-75.166585176, 39.952271711],
    angle=170.7,
    group="attraction",
    view=[0, 0, 80, 17.35, 60, 212],
    replace=[[[19.5, 31.4], [9.9, 37.85], [-9.9, 37.85], [-19.5, 31.4],
              [-19.5, -31.4], [-9.9, -37.85], [9.9, -37.85], [19.5, -31.4]]],
    lot=dict(ground=[[20.5, 32.0], [10.2, 38.9], [-10.2, 38.9], [-20.5, 32.0],
                     [-20.5, -32.0], [-10.2, -38.9], [10.2, -38.9], [20.5, -32.0]],
             surface="plaza"),
)

CONCRETE = "cdb9a0"
SHADE = "a8957f"                   # soffits and returns
STUB = "dccbb4"
GLASS = glass("3a3e43")
LOBBY = glass("33393e")
MULLION = metal("25272a")
LAMP = warm("57503f")               # bronze glass by day, a lit room at night
SHOP = warm("8d7c60")
ROOF = "9b9488"
WELL = "4b4843"
STEEL = metal("7c5a48")
PLANT = metal("9ba1a3")
FAN = metal("3c4043")

HU, HV, CU, CV = 19.5, 37.85, 9.9, 31.4
BASE, FLOOR, FIRST = 20.05, 3.65, 21.25   # transfer beam, storey, first ledge
STOREYS, SPANDREL = 32, 1.2
LEDGE = 138.75                     # sill of the crown openings
HEAD, ROOFTOP, TOP = 146.3, 149.5, 149.9
PIER, SIDE = 2.1, 1.7              # corner piers, along the chamfer and face
CUT = -14.2                        # the roof stops here and the plant well starts


def flip(points):
    return [(-u, -v) for u, v in points]


def octagon(inset=0.0):
    """Counterclockwise, starting at the south face."""
    k = inset * .33                 # keeps the chamfers parallel, close enough
    u, v, a, b = HU - inset, HV - inset, CU - k, CV - inset * .55
    return flip([(-a, -v), (a, -v), (u, -b), (u, b), (a, v), (-a, v), (-u, b), (-u, -b)])


def box(m, u, v, z, w, d, h, tint, top=None):
    m.box(-u, -v, z, w, d, h, tint, top=top, bottom=False)


def strip(m, path, z, h, tint, deep, full):
    """A band that follows (wall, s, out) points, with its ledge and soffit."""
    for (w, s, o), (_, t, q) in zip(path, path[1:]):
        m.quad(w.pt(s, z, o), w.pt(t, z, q), w.pt(t, z + h, q), w.pt(s, z + h, o), tint)
        if full:
            m.quad(w.pt(s, z + h, o), w.pt(t, z + h, q), w.pt(t, z + h, q - deep), w.pt(s, z + h, o - deep), tint)
            m.quad(w.pt(s, z, o - deep), w.pt(t, z, q - deep), w.pt(t, z, q), w.pt(s, z, o), SHADE)


def occupied(face, floor, bay):
    n = (face * 37 + floor * 53 + bay * 29 + floor * bay * 7 + face * bay * 3) % 101
    return n < 15 or (floor * 7 + face * 5) % 13 == 4 and n < 45


def ribbon(m, face, w):
    """Ribbon windows between the corner piers of a long or short side."""
    a, b = SIDE, w.length - SIDE
    bays = round((b - a) / 2.42)
    step = (b - a) / bays
    for f in range(STOREYS + 1):
        z = FIRST + f * FLOOR - SPANDREL
        h = SPANDREL if f < STOREYS else LEDGE - z
        strip(m, [(w, a, 0), (w, b, 0)], z, h, CONCRETE, .55, m.detail)
        if f == STOREYS:
            break
        i = 0
        while i < bays:
            run = 1 if occupied(face, f, i) else 0
            while run and not m.detail and i + run < bays and occupied(face, f, i + run):
                run += 1                # neighbouring lit rooms share a panel
            if run:
                w.panel(a + (i + run / 2) * step, z + SPANDREL + .5, run * step - .22, 1.85, LAMP, -.47)
            if m.detail and i:
                w.panel(a + i * step, z + SPANDREL, .56, .52, STUB, -.16)
            i += run or 1
    if m.detail:
        for i in range(1, bays):
            w.panel(a + i * step, BASE, .13, LEDGE - BASE, MULLION, -.5)


def corner(m, face, w):
    """Chamfered corner: a stack of angled bay windows between two piers."""
    n = w.length
    a, b, out = PIER, n - PIER, 1.55
    p, q = n / 2 - 2.3, n / 2 + 2.3
    shape = [(w, a, 0), (w, p, out), (w, q, out), (w, b, 0)]
    pane = [(w, a, -.32), (w, p + .12, out - .32), (w, q - .12, out - .32), (w, b, -.32)]
    for (_, s, o), (_, t, r) in zip(pane, pane[1:]):
        m.quad(w.pt(s, BASE, o), w.pt(t, BASE, r), w.pt(t, LEDGE, r), w.pt(s, LEDGE, o), GLASS)
    for f in range(STOREYS + 1):
        z = FIRST + f * FLOOR - SPANDREL
        h = SPANDREL if f < STOREYS else LEDGE - z
        strip(m, shape, z, h, CONCRETE, .32, m.detail)
        if f == STOREYS:
            break
        for i, s in enumerate((n / 2 - 1.15, n / 2 + 1.15)):
            if occupied(face, f, i):
                w.panel(s, z + SPANDREL + .5, 2.05, 1.85, LAMP, out - .25)
        if m.detail:
            for s in (p + .3, n / 2, q - .3):
                w.panel(s, z + SPANDREL, .5, .52, STUB, out - .1)
    # roof of the bay, and the tapered corbel that carries it
    m.quad(*[k.pt(s, LEDGE, o) for k, s, o in shape], CONCRETE)
    foot = [(a + .5, 0), (p + .5, .05), (q - .5, .05), (b - .5, 0)]
    for (_, s, o), (_, t, r), (c, e), (d, g) in zip(shape, shape[1:], foot, foot[1:]):
        m.quad(w.pt(c, 17.0, e), w.pt(d, 17.0, g), w.pt(t, BASE, r), w.pt(s, BASE, o), SHADE)
    # solid concrete below and above
    w.panel(n / 2, -.3, n, BASE + .3, CONCRETE, 0)
    w.panel(n / 2, LEDGE, n, TOP - LEDGE, CONCRETE, 0)
    for s in (PIER / 2, n - PIER / 2):
        w.panel(s, BASE, PIER, LEDGE - BASE, CONCRETE, 0)
    for s, sign in ((a, 1), (b, -1)):
        c, d = w.pt(s, BASE, 0), w.pt(s, BASE, -.6)
        e, g = w.pt(s, LEDGE, -.6), w.pt(s, LEDGE, 0)
        m.quad(*((c, d, e, g) if sign < 0 else (d, c, g, e)), SHADE)
    if m.detail:
        for z in (4.7, 11.3):
            w.panel(n / 2, z, n, .09, SHADE, .03)
        for s in (n / 3, 2 * n / 3):
            w.panel(s, 0, .09, 17.0, SHADE, .03)


def crown(m, w, openings, deep):
    """Fascia with deep openings. Each opening is a span along the wall."""
    at = 0
    for a, b in openings + [(w.length, w.length)]:
        if a - at > .01:
            w.panel((at + a) / 2, LEDGE, a - at, HEAD - LEDGE, CONCRETE, 0)
        if b > a:
            for s, side in ((a, 1), (b, -1)):
                c, d, e, g = w.pt(s, LEDGE, 0), w.pt(s, LEDGE, -deep), w.pt(s, HEAD, -deep), w.pt(s, HEAD, 0)
                m.quad(*((d, c, g, e) if side > 0 else (c, d, e, g)), SHADE)
            c = (a + b) / 2
            m.quad(w.pt(a, LEDGE, 0), w.pt(b, LEDGE, 0), w.pt(b, LEDGE, -deep), w.pt(a, LEDGE, -deep), CONCRETE)
            m.quad(w.pt(a, HEAD, -deep), w.pt(b, HEAD, -deep), w.pt(b, HEAD, 0), w.pt(a, HEAD, 0), SHADE)
            w.panel(c, LEDGE, b - a, HEAD - LEDGE, GLASS, -deep)
            if m.detail:
                for i in range(1, 4):
                    w.panel(a + (b - a) * i / 4, LEDGE, .14, HEAD - LEDGE, MULLION, .06 - deep)
                w.panel(c, LEDGE + 4.6, b - a, .16, MULLION, .07 - deep)
        at = b
    w.panel(w.length / 2, HEAD, w.length, TOP - HEAD, CONCRETE, 0)


def base(m, face, w, bays, shops):
    """Tall piers in front of recessed glass, with the beams between them."""
    n = w.length
    step = n / bays
    w.panel(n / 2, -.3, n, BASE + .3, LOBBY, -2.2)
    m.quad(w.pt(0, BASE, -2.2), w.pt(n, BASE, -2.2), w.pt(n, BASE, 0), w.pt(0, BASE, 0), SHADE)
    for i in range(bays + 1):
        width = 1.5 if 0 < i < bays else 1.7
        s = min(max(i * step, .85), n - .85)
        w.box(s, -.3, width, 2.2, BASE + .3, CONCRETE, -1.1, False)
    for z, h in ((13.7, 1.2), (6.5, .9)):
        w.box(n / 2, z, n - 1, .9, h, CONCRETE, -1.35)
    for i in range(bays):
        c = (i + .5) * step
        if i in shops:
            w.panel(c, .5, step - 2.2, 4.6, SHOP, -2.12)
            m.light(*w.xy(c, .6), 3.2, 6.5, "ffcf94")
        if m.detail:
            for k in range(1, 4):
                w.panel(c - step / 2 + step * k / 4, 0, .12, BASE, MULLION, -2.1)
            w.panel(c, 10.4, step - 1.5, .5, SHADE, -2.05)


def roof(m):
    ring = octagon()
    inner = octagon(.5)
    m.cap(ring, TOP, CONCRETE, holes=[inner])
    for z, back in ((ROOFTOP, [(HU - .5, CUT), *flip(inner[3:7]), (.5 - HU, CUT)]),
                    (LEDGE, [(.5 - HU, CUT), *flip(inner[7:] + inner[:3]), (HU - .5, CUT)])):
        back = flip(back)
        for a, b in zip(back, back[1:]):
            m.quad((*b, z), (*a, z), (*a, TOP), (*b, TOP), SHADE)
    u, v = HU - .5, HV - .5
    m.cap(flip([(-u, CUT), (-9, CUT), (-9, CUT - 1.6), (7, CUT - 1.6), (7, CUT), (u, CUT),
                (u, CV - .27), (CU - .16, v), (.16 - CU, v), (-u, CV - .27)]), ROOFTOP, ROOF)
    # the wall between the penthouse and the open plant well
    edge = flip([(-u, CUT), (-9, CUT), (-9, CUT - 1.6), (7, CUT - 1.6), (7, CUT), (u, CUT)])
    for a, b in zip(edge, edge[1:]):
        m.quad((*a, LEDGE), (*b, LEDGE), (*b, ROOFTOP), (*a, ROOFTOP), CONCRETE)
    m.cap(flip([(-u, .27 - CV), (.16 - CU, -v), (CU - .16, -v), (u, .27 - CV), (u, CUT), (-u, CUT)]),
          LEDGE + .06, WELL)
    # cooling tower with four fans, on a steel frame
    box(m, 0, -26.2, 143.2, 30.6, 10.6, 5.3, PLANT)
    for i in range(4):
        u = -11.2 + 7.45 * i
        m.column(-u, 26.2, 148.5, 2.75, .85, PLANT, 14 if m.detail else 8, cap=FAN)
        if m.detail:
            for k in range(3):
                r = k * tau / 6 + .3
                p, q = 2.4 * cos(r), 2.4 * sin(r)
                m.beam((-u - p, 26.2 - q, 149.42), (-u + p, 26.2 + q, 149.42), .13, PLANT, 4)
    for v in (-18.9, -33.1):
        box(m, 0, v, 143.7, 35.6 if v > -30 else 31, .5, .6, STEEL)
    if m.detail:
        for u in (-17.2, 17.2):
            box(m, u, -25.6, 143.7, .5, 13.4, .6, STEEL)
        for u in (-9, 0, 9):
            box(m, u, -34.9, 143.7, .4, 3.4, .5, STEEL)
            box(m, u, -17.4, 143.7, .4, 2.8, .5, STEEL)
        for u in (-15, 11.5):
            box(m, u, -16.8, LEDGE, 4.4, 3.2, 4.2, PLANT)
    # low lift housing and the steel grillage below the mast
    box(m, -.2, 2.6, ROOFTOP, 12.2, 13.2, .85, ROOF, "aaa397")
    box(m, -4.6, 27.8, ROOFTOP, 9.6, 8.0, .7, WELL)
    if m.detail:
        for i in range(6):
            box(m, -8.8 + 1.7 * i, 27.8, ROOFTOP + .7, .28, 8.2, .3, STEEL)
        for v in (24.2, 31.4):
            box(m, -4.6, v, ROOFTOP + .7, 9.8, .3, .35, STEEL)
        for i in range(3):
            box(m, -4 + 1.7 * i, 3.6, ROOFTOP + .85, .3, 7, .35, STEEL)
        for u, v, w, d, h in ((13, 5.6, 3.8, 1.7, 1.4), (12.6, 24, 1.6, 1.6, 1.3), (-1, 18, 1.2, 1.6, 1.2),
                              (3, 14.5, 1.5, 2.2, .9), (-15.6, -7.6, 1.2, 1.2, 1.5), (16, 6.8, 1, 1.6, 1.1)):
            box(m, u, v, ROOFTOP, w, d, h, PLANT)
        for u, v in ((-14.6, -8.8), (15.7, .9), (-9, 32.4)):       # small antenna frames
            for s in (-.7, .7):
                m.beam((-u - s, -v, ROOFTOP), (-u, -v, 152.7), .07, MULLION, 4)
    mast(m)


def mast(m):
    """Three-legged lattice mast, painted in red and white bands."""
    u, v, low, high = -7.3, 28.5, 150.2, 171.0
    bands = 6
    red, white = "b5523f", "e6e1d8"

    def leg(k, t):
        r = 1.95 - .85 * t
        return (-u + r * sin(k * tau / 3), -v - r * cos(k * tau / 3), low + (high - low) * t)

    for i in range(bands):
        tint = white if i % 2 else red
        for k in range(3):
            a, b = leg(k, i / bands), leg(k, (i + 1) / bands)
            m.beam(a, b, .15 if m.detail else .2, tint, 4 if m.detail else 3)
            if m.detail:
                m.beam(a, leg(k + 1, (i + 1) / bands), .07, tint, 3)
                m.beam(b, leg(k + 1, (i + 1) / bands), .07, tint, 3)
    for z in (156.6, 168.8):
        m.column(-u, -v, z, 1.75, .22, MULLION, 8 if m.detail else 6)
    m.column(-u, -v, 170.7, .95, 1.2, white, 8 if m.detail else 6)
    m.light(-u, -v, 171.7, 2.6, "ff4b38", True)


def build(m):
    faces = m.walls(octagon())
    # one glass core behind every ribbon. The corner bays bring their own.
    core = octagon(.55)
    m.prism(core, BASE, LEDGE, GLASS, cap=False)
    long = [(1.3 + i * 9.05, 1.3 + i * 9.05 + 8.1) for i in range(4)]
    short = [(1.6, 9.5), (10.3, 18.2)]
    for i, w in enumerate(faces):
        if i % 2:
            corner(m, i, w)
            continue
        ribbon(m, i, w)
        for s in (SIDE / 2, w.length - SIDE / 2):
            w.panel(s, BASE, SIDE, LEDGE - BASE, CONCRETE, 0)
        # north ends of the east and west crowns are open, the south ends blank
        spans = short if i in (0, 4) else (
            sorted((w.length - b, w.length - a) for a, b in long) if i == 2 else long)
        # the open plant well leaves only a shallow recess on the south end
        crown(m, w, spans, .45 if i == 0 else 2.7)
        base(m, i, w, 2 if i in (0, 4) else 7, {4: (0, 1), 6: (0, 2, 3, 5)}.get(i, ()))
    roof(m)
