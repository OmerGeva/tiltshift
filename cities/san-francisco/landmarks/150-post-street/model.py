"""150 Post Street, the 1908 Jewelers Building between Grant and Kearny.

Local metres, +X along Post Street toward Kearny, -Y toward Post Street.
Heights H are above the Post Street sidewalk. See source.json.
"""
from math import cos, pi, sin, sqrt

from art import glass, lit, metal, window

PLACE = dict(
    name="150 Post Street", at=[-122.4046293, 37.789082], angle=9,
    group="building", order=117, view=[0, -8, 13, 19.05, 45, -38], detail=60,
    replace=[[[-19, 5.3], [-13.2, 5.3], [-13.2, -21.5], [15.6, -21.5],
              [15.6, 19.6], [-19, 19.6]]])

STREET = .25            # the sidewalk by the entrance, relative to map ground at `at`
W, E, N = -13.87, 16.27, 20.2
WING, NOTCH = -19.62, 4.72
FACE, BACK = -23.2, -22.8      # stone face and the glass line behind it
TOP = 31.62
MID, PITCH = 1.2, 5.45
BAYS = [MID+PITCH*(i-2) for i in range(5)]
FLOORS = [11.15+3.9*i for i in range(4)]

STONE = "d6cdbd"
PLAIN = "d6cdbd"
TRIM = "e2dacb"
SHADE = "b9b1a3"
SIDE = "c9c2b5"
ROOF = "bdbbb5"
GREY = metal("a7abab")
FRAME = metal("77746d")
BLACK = metal("26282b")
PANE = glass("3e4d57")
SKY = glass("596c78")
ROOM = window("6f6a60")
SHOP = window("8f7f69")

# Occupied rooms on Post Street: (upper storey, bay, sash)
LIT = {(0, 0, 1), (0, 0, 2), (0, 3, 0), (1, 1, 1), (1, 4, 2), (1, 4, 3),
       (2, 2, 0), (3, 0, 3), (3, 3, 1), (3, 3, 2)}
TOP_LIT = {(1, 2), (4, 0)}
COURT_LIT = {(0, 2), (1, 5), (2, 1), (3, 6)}


def build(m):
    def P(x, y, z):
        return x, y, z+STREET

    def box(x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
        m.box((x0+x1)/2, (y0+y1)/2, z0+STREET, x1-x0, y1-y0, z1-z0, paint,
              top=top, bottom=bottom)

    def pane(x0, x1, y, z0, z1, paint):
        """A panel facing Post Street."""
        m.quad(P(x0, y, z0), P(x1, y, z0), P(x1, y, z1), P(x0, y, z1), paint)

    def ring(x, y, z, r0, r1, paint, n):
        """Half ring facing the street. A zero inner radius fills the arch."""
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            q = [P(x+r*cos(t), y, z+r*sin(t))
                 for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))]
            if r0:
                m.quad(*q, paint)
            else:
                m.tri(q[0], q[1], q[2], paint)

    # Shell: party walls, rear and light court. The street side is the glass line.
    plan = [(W, BACK), (E, BACK), (E, N), (WING, N), (WING, NOTCH), (W, NOTCH)]
    inner = [(W+.4, FACE+.8), (E-.55, FACE+.8), (E-.55, N-.35), (WING+.7, N-.35),
             (WING+.7, NOTCH+.5), (W+.4, NOTCH+.5)]
    for k, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        m.quad(P(*a, -2.5), P(*b, -2.5), P(*b, TOP), P(*a, TOP), SHADE if k == 0 else SIDE)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad(P(*b, 30.2), P(*a, 30.2), P(*a, TOP), P(*b, TOP), SIDE)
    m.cap(plan, TOP+STREET, TRIM, [inner[::-1]])

    # The roof falls gently from the street and the east wall to the middle.
    rows = [(FACE+.8, 30.9, 31.2), (1, 30.3, 30.9), (N-.35, 30.65, 31.05)]
    for (y0, a0, b0), (y1, a1, b1) in zip(rows, rows[1:]):
        m.quad(P(W+.4, y0, a0), P(E-.55, y0, b0), P(E-.55, y1, b1), P(W+.4, y1, a1), ROOF)
    m.quad(P(WING+.7, NOTCH+.5, 30.5), P(W+.41, NOTCH+.5, 30.42),
           P(W+.41, N-.35, 30.65), P(WING+.7, N-.35, 30.65), ROOF)

    upper(m, box, pane, P)
    base(m, box, pane, ring, P)
    courts(m, P)
    roof(m, box, P)


def upper(m, box, pane, P):
    """Four floors in arched bay frames under an attic of small windows."""
    half, spring, crown = 1.88, 24.55, 25.3
    n = 8 if m.detail else 4

    def arc(t):
        # Segmental head, from -1 to 1 across the bay.
        r = (half*half+(crown-spring)**2)/(2*(crown-spring))
        return crown-r+sqrt(r*r-(t*half)**2)

    # Broad stone piers, then the attic wall over the arches.
    edges = [W]+[q for x in BAYS for q in (x-half, x+half)]+[E]
    for x0, x1 in zip(edges[::2], edges[1::2]):
        box(x0, x1, FACE, BACK, 10.25, crown, STONE, False)
    box(W, E, FACE, BACK, crown, 31.12, STONE, False)
    box(W, E, FACE-.32, BACK, 31.12, TOP, TRIM)
    box(W, E, FACE-.14, FACE, 30.85, 31.12, SHADE)

    for b, x in enumerate(BAYS):
        w = 2*half/4
        if not m.detail:
            pane(x-half, x+half, BACK-.05, 10.3, crown, PANE)
        for f, z in enumerate(FLOORS):
            head = crown if f == 3 else z+2.5
            if m.detail:
                pane(x-half, x+half, BACK-.05, z, head, PANE)
            for k in range(4):
                if (f, b, k) in LIT:
                    a = x-half+k*w
                    pane(a+.07, a+w-.07, BACK-.09, z+.08, z+1.7, ROOM)
            # Recessed spandrel under each row of sashes.
            low = 10.25 if f == 0 else z-1.4
            box(x-half, x+half, FACE+.12, BACK, low, z, SHADE)
            if m.detail:
                box(x-half, x+half, FACE-.02, FACE+.12, z-.18, z, TRIM)
                if f:
                    box(x-half, x+half, FACE+.02, FACE+.12, z-1.4, z-1.22, TRIM)
                    for k in range(4):
                        a = x-half+k*w
                        pane(a+.14, a+w-.14, FACE+.09, z-1.05, z-.35, PLAIN)
                for k in (1, 2, 3):
                    a, d = x-half+k*w, .1 if k == 2 else .06
                    box(a-d, a+d, BACK-.2, BACK-.05, z, z+2.5 if f < 3 else arc((k-2)/2),
                        FRAME, False)
                box(x-half, x+half, BACK-.14, BACK-.05, z+1.78, z+1.86, FRAME)
        # Stone above the segmental arch, with its narrow soffit.
        for i in range(n):
            s, t = -1+2*i/n, -1+2*(i+1)/n
            a, c = x+s*half, x+t*half
            m.quad(P(a, FACE, arc(s)), P(c, FACE, arc(t)), P(c, FACE, crown),
                   P(a, FACE, crown), STONE)
            if m.detail:
                m.quad(P(a, BACK, arc(s)), P(c, BACK, arc(t)), P(c, FACE, arc(t)),
                       P(a, FACE, arc(s)), SHADE)
                m.quad(P(a, FACE-.05, arc(s)+.02), P(c, FACE-.05, arc(t)+.02),
                       P(c, FACE-.05, arc(t)+.2), P(a, FACE-.05, arc(s)+.2), TRIM)
        # Attic trio.
        for k in range(3):
            a = x+(k-1)*1.18
            pane(a-.43, a+.43, FACE-.03, 27.0, 28.8, ROOM if (b, k) in TOP_LIT else PANE)
            if m.detail:
                box(a-.43, a+.43, FACE-.08, FACE-.03, 27.95, 28.02, FRAME)
        if m.detail:
            box(x-1.85, x+1.85, FACE-.16, FACE, 26.8, 27.0, TRIM)
            box(x-1.85, x+1.85, FACE-.08, FACE, 28.8, 28.95, TRIM)
            # Plain blocks stand in for the carved ornament over each arch.
            box(x-.28, x+.28, FACE-.24, FACE, 25.2, 26.2, TRIM)
            box(x-.62, x+.62, FACE-.3, FACE, 26.2, 26.42, TRIM, None, True)
            for s in (-1, 1):
                a = x+s*(half+.24)
                box(a-.05, a+.05, FACE-.06, FACE, 10.4, 26.35, TRIM, False)
                a = x+s*(half+.04)
                box(a-.04, a+.04, FACE-.05, FACE, 10.4, spring, SHADE, False)
    if m.detail:
        # Shallow joints on the end piers.
        for x0, x1 in ((W+.15, BAYS[0]-half-.42), (BAYS[4]+half+.42, E-.15)):
            for i in range(26):
                z = 10.9+i*.76
                pane(x0, x1, FACE-.02, z, z+.045, SHADE)


def base(m, box, pane, ring, P):
    """Two retail storeys, a deep belt cornice and the hooded entrance."""
    half, front = 2.22, FACE-.12
    edges = [W]+[q for x in BAYS for q in (x-half, x+half)]+[E]
    for i, (x0, x1) in enumerate(zip(edges[::2], edges[1::2])):
        box(x0, x1, front, BACK, .95, 9.65, STONE, False)
        box(x0, x1, front-.06, BACK, -2.5, .95, BLACK)
        x = (x0+x1)/2
        if 0 < i < 5:
            box(x-.27, x+.27, front-.4, front, 8.75, 9.65, TRIM, False, True)
            if m.detail:
                box(x-.22, x+.22, front-.24, front, 8.1, 8.75, TRIM, False, True)
        elif m.detail:
            for k in range(12):
                z = 1.55+k*.66
                pane(x0+.06, x1-.06, front-.02, z, z+.05, SHADE)
    # The belt cornice reaches 10.3 m.
    box(W, E, front-.2, BACK, 9.6, 9.82, SHADE, False, True)
    box(W, E, FACE-.72, BACK, 9.82, 10.28, TRIM, None, True)
    if m.detail:
        for i in range(56):
            x = W+(i+.5)*(E-W)/56
            box(x-.12, x+.12, front-.4, front-.2, 9.62, 9.82, TRIM, False, True)

    for b, x in enumerate(BAYS):
        w = 2*half/3
        # Upper retail floor: three broad panes.
        pane(x-half, x+half, BACK-.05, 7.2, 9.65, PANE)
        for k in range(3):
            if (b, k) in {(0, 1), (1, 0), (2, 1), (1, 2)}:
                pane(x-half+k*w+.1, x-half+(k+1)*w-.1, BACK-.09, 7.35, 9.0, SHOP)
        # Spandrel with a roundel in each panel.
        box(x-half, x+half, FACE+.05, BACK, 5.95, 7.2, SHADE, None, True)
        if m.detail:
            box(x-half, x+half, FACE-.03, FACE+.05, 7.06, 7.2, TRIM)
            box(x-half, x+half, FACE-.03, FACE+.05, 5.95, 6.07, TRIM, None, True)
            for k in range(3):
                c = x-half+(k+.5)*w
                if b != 2:
                    disc(m, P, c, FACE+.02, 6.56, .34, TRIM)
                    disc(m, P, c, FACE-.01, 6.56, .2, SHADE)
                if k:
                    a = x-half+k*w
                    box(a-.06, a+.06, BACK-.2, BACK-.05, 7.2, 9.65, FRAME, False)
        if b == 2:
            continue
        # Shopfront glass, transom and a dark sill.
        pane(x-half, x+half, BACK-.05, .5, 5.95, PANE)
        box(x-half, x+half, BACK-.22, BACK, -2.5, .5, BLACK)
        box(x-half, x+half, BACK-.24, BACK, 4.1, 4.32, FRAME, None, True)
        for k in range(3):
            if (b, k) in {(0, 0), (1, 1), (1, 2), (3, 0), (4, 1)}:
                pane(x-half+k*w+.14, x-half+(k+1)*w-.14, BACK-.09, .75, 3.0, SHOP)
            if m.detail and k:
                a = x-half+k*w
                box(a-.07, a+.07, BACK-.22, BACK-.05, .5, 5.95, FRAME, False)
        if b == 0:
            # Blank fascia over the west shop door.
            box(x-1.5, x+1.5, FACE-.05, BACK, 3.3, 3.85, BLACK, None, True)

    entrance(m, box, pane, ring, P)
    # Flat steel and glass canopy over the east shop doors.
    box(10.75, 14.85, -25.95, front, 3.42, 3.68, GREY, SKY, True)
    if m.detail:
        for x in (11.3, 14.3):
            m.beam(P(x, front, 5.3), P(x, -25.6, 3.68), .035, GREY, 4)


def disc(m, P, x, y, z, r, paint, n=10):
    q = [P(x+r*cos(2*pi*i/n), y, z+r*sin(2*pi*i/n)) for i in range(n)]
    for i in range(1, n-1):
        m.tri(q[0], q[i], q[i+1], paint)


def entrance(m, box, pane, ring, P):
    x, y, spring = MID, FACE-.75, 4.25
    n = 14 if m.detail else 7
    # Stone vault behind the hood, with one glazed doorway.
    pane(x-2.22, x+2.22, BACK-.05, 0, 5.95, "8d867b")
    pane(x-.95, x+.95, BACK-.1, .05, 3.0, glass("525f63"))
    pane(x-.62, x+.62, BACK-.14, .15, 2.6, SHOP)
    ring(x, BACK-.1, 3.05, 0, .95, window("bca67d"), 8 if m.detail else 4)
    # Dark metal surround and projecting hood.
    for s in (-1, 1):
        a, b = sorted((x+s*1.4, x+s*2.22))
        box(a, b, FACE-.38, BACK, -2.5, spring, BLACK, None)
        if m.detail:
            c = x+s*1.81
            box(c-.24, c+.24, FACE-.44, FACE-.38, .7, 3.7, metal("3a3d41"))
        box(a, b, y, FACE-.38, spring-.3, spring, BLACK, None, True)
    ring(x, FACE-.36, spring, 1.4, 1.62, TRIM, n)
    ring(x, y+.12, spring, 1.62, 2.12, BLACK, n)
    # Individual lamps follow the arch.
    lamps = 13 if m.detail else 7
    for i in range(lamps):
        a, b = pi*(i+.09)/lamps, pi*(i+.91)/lamps
        m.quad(*[P(x+r*cos(t), y+.08, spring+r*sin(t))
                 for r, t in ((1.68, a), (2.06, a), (2.06, b), (1.68, b))], lit("f2dfb8"))
    ring(x, y, spring, 2.12, 2.36, BLACK, n)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        p, q = ((x+2.36*cos(t), spring+2.36*sin(t)) for t in (a, b))
        m.quad(P(p[0], y, p[1]), P(p[0], FACE, p[1]), P(q[0], FACE, q[1]), P(q[0], y, q[1]), BLACK)
        p, q = ((x+1.4*cos(t), spring+1.4*sin(t)) for t in (a, b))
        m.quad(P(p[0], BACK, p[1]), P(p[0], FACE-.36, p[1]),
               P(q[0], FACE-.36, q[1]), P(q[0], BACK, q[1]), TRIM)
    m.light(x, FACE-1.6, STREET+3.4, 5, "ffd9a0")


def courts(m, P):
    """Plain openings over the east gap and the small west light court."""
    for f in range(5):
        z = 11.4+3.9*f
        for i in range(8):
            y = -18+i*4.6
            paint = ROOM if (f, i) in COURT_LIT else PANE
            m.quad(P(E+.05, y-.65, z), P(E+.05, y+.65, z),
                   P(E+.05, y+.65, z+1.9), P(E+.05, y-.65, z+1.9), paint)
            if m.detail:
                m.box(E+.06, y, z-.14+STREET, .16, 1.55, .14, TRIM, bottom=False)
        if f > 2:
            for x in (-18.2, -15.6):
                m.quad(P(x-.55, NOTCH-.05, z), P(x+.55, NOTCH-.05, z),
                       P(x+.55, NOTCH-.05, z+1.8), P(x-.55, NOTCH-.05, z+1.8), PANE)


def roof(m, box, P):
    # Lift and stair penthouse with two lower annexes.
    box(-2.7, 1.5, -10.9, -3.6, 30.3, 36.05, SIDE, ROOF)
    box(1.5, 4.1, -6.8, -3.4, 30.3, 33.75, SIDE, GREY)
    box(1.5, 2.65, -10.6, -8.0, 30.3, 33.4, GREY)
    box(-.9, 1.2, -3.6, -1.6, 30.3, 31.8, GREY)
    # Rear plant, ducts and the dark-topped enclosure on the west wing.
    box(-7.2, -2.9, 11.6, 14.7, 30.3, 34.7, GREY)
    box(-18.95, -15.55, 10.4, 17.1, 30.3, 33.1, SIDE, SKY)
    box(-6, .4, 15.3, 16.5, 31.7, 32.9, GREY, None, True)
    box(1.1, 4.4, 15.4, 17.9, 30.6, 32.6, GREY)
    duct = [(.4, 15.9), (1.7, 14.8), (2.5, 13.4), (2.8, 11.6)]
    for a, b in zip(duct, duct[1:]):
        m.beam(P(*a, 31.7), P(*b, 31.6), .42, GREY, 6 if m.detail else 4)
    box(2.4, 3.2, 11.2, 12, 30.6, 31.7, GREY)
    # Low curbs in their surveyed positions.
    for x, y, d in ((-4.9, 8.9, 1.5), (-4.9, 6.6, 1.5), (-4.9, .1, 4.4), (-10.9, -7, 2.4),
                    (-4.9, -7, 2.4), (7.8, -7, 2.4), (-10.9, 12.4, 2.3)):
        box(x-1.65, x+1.65, y-d/2, y+d/2, 30.2, 31.05, "cbc9c3")
    for x, y in ((-1.1, -4.7), (.4, -5)):
        m.column(x, y, 36.05+STREET, .22, 1.05, GREY, 6 if m.detail else 4)
    if m.detail:
        box(-2.75, 1.55, -10.95, -3.55, 35.85, 36.12, TRIM)
        box(-1.6, -.6, -10.97, -10.9, 30.95, 33, BLACK)
        for y in (12.4, 13.9):
            m.column(-5.1, y, 34.7+STREET, .55, .12, BLACK, 10)
        for i in range(1, 5):
            y = 10.4+i*1.34
            box(-18.95, -15.55, y-.05, y+.05, 33.1, 33.16, GREY)
        for i in range(4):
            box(-7.25, -7.2, 12+i*.65, 12.4+i*.65, 32.2, 34.2, BLACK)
