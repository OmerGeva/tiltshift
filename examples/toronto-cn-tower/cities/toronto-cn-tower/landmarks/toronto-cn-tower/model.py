"""CN Tower, 290 Bremner Boulevard. Three tapering legs around a hexagonal core."""
from math import cos, sin, pi, radians
from art import floodlit, glass, metal, standing_seam, warm, washed

LEGS = [radians(a) for a in (-72.3, 47.7, 167.7)]
BAYS = [a + pi/3 for a in LEGS]


def spot(a, r, side=0):
    """A point r metres out along bearing a, then sideways to its left."""
    return (r*cos(a)-side*sin(a), r*sin(a)+side*cos(a))


def section(reach):
    """Shaft outline with its leg noses at this distance from the axis."""
    ring = []
    for a, b in zip(LEGS, BAYS):
        ring += [spot(a, 6.06, -3.5), spot(a, reach-1.5, -3.5), spot(a, reach, -2.62),
                 spot(a, reach, 2.62), spot(a, reach-1.5, 3.5), spot(a, 6.06, 3.5),
                 spot(b, 7.5, -2.7), spot(b, 7.5, 2.7)]
    return ring


def base_outline():
    """Ground outline of the legs and the low infill between them."""
    ring = []
    for a, b in zip(LEGS, BAYS):
        ring += [spot(a, 24.9, -3.5), spot(a, 26.4, -2.62), spot(a, 26.4, 2.62), spot(a, 24.9, 3.5),
                 spot(b, 14, -8.1), spot(b, 14, 8.1)]
    return ring


PLACE = dict(name="CN Tower", at=[-79.38706711, 43.64258326], angle=0,
             group="attraction", view=[0, 0, 272, 15.95, 62, -28], detail=60,
             replace=[base_outline()],
             lot=dict(ground=[(round(28*cos(pi*i/12), 2), round(28*sin(pi*i/12), 2)) for i in range(24)],
                      surface="plaza"))

CONCRETE = "c3b69e"
SEAM = "a4987f"
SOFFIT = "5b574f"
WHITE = metal("e4e3dc")
SILVER = metal("b3b6b6")
GLASS = glass("27323b")
DARK = metal("3b4045")
RED = "b5232b"
RADOME = floodlit("c3baf0")
SHAFT_LIGHT = floodlit("9a8cf0")
ROOM = warm("ffd08c")

# Elevation, reach of the leg noses. The taper eases towards the pod.
TAPER = [(0, 26.4), (45, 23.1), (95, 19.6), (150, 16.1), (210, 12.8), (270, 10.2), (322, 8.4), (344, 8)]


def shaft(m):
    for (z, r), (h, s) in zip(TAPER, TAPER[1:]):
        m.sides(section(r), z, section(s), h, CONCRETE)
    for b in BAYS:
        # Lifts climb the three recesses behind a continuous glazed slot.
        for left, right, paint in [(-1.9, -.6, GLASS), (-.6, .6, SHAFT_LIGHT), (.6, 1.9, GLASS)]:
            m.quad((*spot(b, 7.85, left), 7.4), (*spot(b, 7.85, right), 7.4),
                   (*spot(b, 7.85, right), 334), (*spot(b, 7.85, left), 334), paint)
        if m.detail:
            for z in range(15, 334, 6):
                m.quad((*spot(b, 8.1, -1.9), z), (*spot(b, 8.1, 1.9), z),
                       (*spot(b, 8.1, 1.9), z+.55), (*spot(b, 8.1, -1.9), z+.55), SILVER)
    for a in LEGS:
        for (z, r), (h, s) in zip(TAPER[:-1], TAPER[1:-1]):
            if m.detail:
                # Vertical pour joints on the broad outer face.
                for t in (-.95, .95):
                    m.quad((*spot(a, r+.05, t-.09), z), (*spot(a, r+.05, t+.09), z),
                           (*spot(a, s+.05, t+.09), h), (*spot(a, s+.05, t-.09), h), SEAM)
            if z in (45, 95, 150, 210):
                m.light(*spot(a, r+.3), z, 2.4, "ff5a48", True)


def lobby(m):
    """Low glazed infill between the feet of the legs."""
    for i, b in enumerate(BAYS):
        ring = [spot(b, 7.4, -2.7), spot(b, 10.1, -10.4), spot(b, 14, -8.1),
                spot(b, 14, 8.1), spot(b, 10.1, 10.4), spot(b, 7.4, 2.7)]
        m.prism(ring, 0, 6.2, GLASS, cap=False)
        m.prism(ring, 6.2, 7.4, "d2ccbf")
        for j in range(6):
            t = -6.75 + 2.7*j
            if (j*3+i*2) % 5 < 2:
                m.quad((*spot(b, 14.07, t-1.1), .9), (*spot(b, 14.07, t+1.1), .9),
                       (*spot(b, 14.07, t+1.1), 5.4), (*spot(b, 14.07, t-1.1), 5.4), ROOM)
            if m.detail:
                m.box(*spot(b, 14.06, t-1.35), 0, .22, .22, 6.2, SILVER, b, bottom=False)
        m.light(*spot(b, 15.5), 3.5, 9, "ffd6a0")


def pod(m):
    n = 48 if m.detail else 24

    def band(profile, paint):
        m.lathe(0, 0, profile, paint, n)

    band([(8, 341.5), (15.4, 336.4)], SOFFIT)
    # The inflated radome is the lowest and brightest ring.
    curve = [(15.4, 336.4), (17.2, 335.4), (19.3, 335.8), (20.8, 337.4), (21.2, 339.3),
             (20.7, 341.2), (19.2, 342.4), (17.8, 342.6)]
    band(curve if m.detail else curve[::2]+curve[-1:], RADOME)
    band([(18.6, 342.5), (19.6, 345)], GLASS)
    band([(19.6, 345), (21.9, 346)], CONCRETE)
    for low, high, r, s, paint in [(346, 347.4, 21.9, 22.2, WHITE), (347.4, 349.1, 22.1, 22.2, GLASS),
                                   (349.1, 350.4, 22.3, 22.3, WHITE), (350.4, 353.1, 22.1, 22, GLASS),
                                   (353.1, 355.4, 22.2, 21.6, WHITE)]:
        band([(r, low), (s, high)], paint)
    band([(21.6, 355.4), (18.3, 356.6), (16.9, 359.2)], standing_seam("53585b"))
    band([(16.9, 359.2), (16.9, 360.5), (16.55, 360.5)], washed(RED))
    band([(16.6, 360.5), (16.6, 364.8)], standing_seam("a9adae"))
    band([(16.6, 364.8), (15.9, 364.8), (15.9, 364.2), (5, 365.4)], metal("d8d8d3"))

    def bay(j, z, h, r, s, trim):
        # Follow the facets of the 24 or 48 sided drum exactly.
        k = n//24
        for q in range(k):
            a, b = (2*pi*(j+(q+t)/k)/24 for t in (0, 1))
            m.quad((r*cos(a), r*sin(a), z+trim), (r*cos(b), r*sin(b), z+trim),
                   (s*cos(b), s*sin(b), h-trim), (s*cos(a), s*sin(a), h-trim), ROOM)

    for j in range(24):
        if (j*7) % 24 in (1, 4, 9, 14, 20):
            bay(j, 347.4, 349.1, 22.17, 22.27, .3)
        if (j*11) % 24 in (0, 3, 8, 13, 17, 22):
            bay(j, 350.4, 353.1, 22.17, 22.07, .45)
    # EdgeWalk rail, held clear of the roof on short arms.
    count = 48 if m.detail else 24
    for i in range(count):
        a, b = 2*pi*i/count, 2*pi*(i+1)/count
        m.wire((22.65*cos(a), 22.65*sin(a), 357.6), (22.65*cos(b), 22.65*sin(b), 357.6), .1, SILVER)
        if i % 2 == 0:
            m.wire((21.4*cos(a), 21.4*sin(a), 355.4), (22.65*cos(a), 22.65*sin(a), 357.6), .09, SILVER)
            if m.detail:
                # Raking struts over the open terrace, ribs beneath the radome.
                m.beam((19.4*cos(a), 19.4*sin(a), 342.4), (21.8*cos(a), 21.8*sin(a), 346), .24, CONCRETE, 4)
                m.beam((7.6*cos(a), 7.6*sin(a), 334), (15.3*cos(a), 15.3*sin(a), 336.8), .3, CONCRETE, 4)
    if m.detail:
        for i in range(48):
            a = 2*pi*i/48
            m.wire((22.2*cos(a), 22.2*sin(a), 350.4), (22.1*cos(a), 22.1*sin(a), 353.1), .06, SILVER)


def crown(m):
    core = [spot(a+t, 5.49) for a in LEGS for t in (-pi/6, pi/6)]
    m.prism(core, 344, 443, CONCRETE, cap=False)
    # Plant rooms straddle the core just above the pod.
    for i, b in enumerate(BAYS):
        m.box(*spot(b, 6.3), 365, 4.6, 5.2, 3.6, CONCRETE, b, bottom=False)
        m.box(*spot(b, 6.7), 368.6, 5.6, 6, 7.4, SILVER, b)
        if m.detail:
            m.box(*spot(b, 9.53), 371, .12, 2.6, 2.4, DARK, b)
            for z in (382, 389):
                m.column(*spot(b+.35, 6), z, .75, 2.1, WHITE, 8)
    if m.detail:
        for i in range(9):
            a = i*2*pi/9+.2
            m.wire((14.8*cos(a), 14.8*sin(a), 364.3), (14.8*cos(a), 14.8*sin(a), 368+i % 3), .09, SILVER)
    n = 24 if m.detail else 12
    m.lathe(0, 0, [(4.9, 440.5), (7.1, 444.6)], CONCRETE, n)
    m.lathe(0, 0, [(7.1, 444.6), (7.3, 446)], WHITE, n)
    m.lathe(0, 0, [(7.2, 446), (7.2, 448.6)], glass("3f5f5c"), n)
    m.lathe(0, 0, [(7.4, 448.6), (7.3, 449.7), (5.5, 451)], WHITE, n)
    m.lathe(0, 0, [(5.5, 451), (4.1, 456.6), (2.7, 457.2)], SILVER, n)
    for j in (1, 4, 6, 9):
        a, b = 2*pi*j/12, 2*pi*(j+1)/12
        mid = (a+b)/2
        for u, v in ([(a, mid), (mid, b)] if m.detail else [(a, b)]):
            m.quad((7.26*cos(u), 7.26*sin(u), 446.4), (7.26*cos(v), 7.26*sin(v), 446.4),
                   (7.26*cos(v), 7.26*sin(v), 448.2), (7.26*cos(u), 7.26*sin(u), 448.2), ROOM)
    # Stepped mast. Red collars mark the joints.
    sides = 12 if m.detail else 8
    for z, h, r in [(457.2, 499, 2.6), (500.2, 516, 1.75), (517.2, 533, 1.05), (534, 546.5, .8)]:
        m.column(0, 0, z, r, h-z, WHITE, sides, cap=False)
        m.column(0, 0, h, r+.12, 1.2 if h < 530 else 1, RED, sides)
    m.column(0, 0, 547.5, .52, 5.8, RED, sides, .3)
    if m.detail:
        for z in (464, 471, 478, 485, 492):
            m.column(0, 0, z, 2.68, .22, SILVER, 12)
    for z, r in [(451.5, 5.8), (499.6, 3), (553.1, .1)]:
        m.light(r, 0, z, 4, "ff4f42", True)


def build(m):
    # The lot supplies the flat plaza, so nothing here overlaps it.
    shaft(m)
    lobby(m)
    pod(m)
    crown(m)
