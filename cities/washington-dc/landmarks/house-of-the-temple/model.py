"""The House of the Temple. A colonnaded chamber, twin apses and a stone pyramid."""
from math import cos, sin, radians
from art import rectangle, warm, washed, metal, glass, pavers
from architecture import pillar

PLACE = dict(
    name='House of the Temple',
    at=[-77.03582995, 38.91370125],
    angle=0,
    group='landmark',
    order=76,
    detail=62,
    replace=[[-0.64, -0.12, 4, 4]],
    clear=[[-39.1, 0, 11.4, 66.8]],
    view=[-9.5, 0.0, 15.2, 18.48, 57, 56],
)

lime = "ddd1b8"
smooth = "e0d5bd"
trim = "e9dfc9"
shade = "b7aa91"
granite = "d6d3c9"
inner = washed("c9bb9f")
slate = "b4afa3"
tread = "c6c1b4"
roofing = "cfcdc6"
dark = glass("343b3e")
lamp = warm("4a4438")
bronze = metal("5a5042")
gold = metal("a88949")

# Surveyed: front range, forecourt recess, rear wall and lower apse.
WEST, EAST, SIDE, RECESS, OPEN = -27.25, 18.2, 22.73, -20.57, 10.94
LOW = (12.07, 15.55)
# Estimated upper storey, flush with the recessed front.
CX, HALF = -5.07, 15.5
HIGH = (11.2, 8.9)


def arc(centre, r, sweep, n):
    return [(centre+r*cos(radians(a)), r*sin(radians(a)))
            for a in (-sweep+2*sweep*j/n for j in range(n+1))]


def podium(grow=0):
    """The full lower plan, offset outward by the same distance."""
    c, r = LOW
    return ([(WEST-grow, -SIDE-grow), (EAST+grow, -SIDE-grow)] + arc(c, r+grow, 66.8, 15)
            + [(EAST+grow, SIDE+grow), (WEST-grow, SIDE+grow), (WEST-grow, OPEN-grow),
               (RECESS-grow, OPEN-grow), (RECESS-grow, grow-OPEN), (WEST-grow, grow-OPEN)])


def drum(r, back=8.):
    return [(back, -r)] + arc(HIGH[0], r, 90, 12) + [(back, r)]


def opening(w, s, z, width, height, pane):
    """A bronze-grilled window in a raised limestone surround."""
    if m_detail(w):
        w.panel(s, z-.2, width+.62, height+.5, trim, .07)
        w.box(s, z+height+.3, width+1.1, .42, .24, trim, .21)
    w.panel(s, z, width, height, pane, .13)
    if m_detail(w):
        w.panel(s, z, .1, height, bronze, .17)
        for k in (1, 2):
            w.panel(s, z+height*k/3, width, .1, bronze, .17)


def m_detail(w):
    return w.model.detail


def forecourt(m):
    # The surveyed stair wraps the terrace on three sides.
    n = 5 if m.detail else 3
    for j in range(n):
        k = 1.7*j/n
        a, b = -45.0+k, -33.2
        m.box((a+b)/2, 0, -1.5, b-a, 67.1-2*k, 1.5+1.3*(j+1)/n,
              granite, top=pavers("d9d5c9") if j == n-1 else tread, bottom=False)
    # Two flights climb between the pedestals to the bronze door.
    for a, b, low, high, count in ((-34.4, -31.4, 1.3, 3.2, 6), (-28.2, -23.8, 3.2, 5.2, 6)):
        n = count if m.detail else 3
        for j in range(n):
            x = a+(b-a)*j/n
            end = a+(b-a)*(j+1)/n if j < n-1 else (-28.2 if a < -30 else RECESS)
            m.box((x+end)/2, 0, -1.5, end-x, 21.6, 1.5+low+(high-low)*(j+1)/n,
                  granite, top=tread, bottom=False)
    for s in (-1, 1):
        # Low wall across each side of the terrace, with its end pier.
        m.box(-33.2, 22.9*s, -1.5, .9, 16.9, 5.5, granite)
        m.box(-33.2, 22.9*s, 4., 1.2, 16.9, .32, trim)
        m.box(-33.2, 32.1*s, -1.5, 1.9, 1.9, 6., granite, top=trim)
        m.box(-30.3, 12.66*s, -1.5, 6.1, 3.7, 6., granite)
        m.box(-30.3, 12.66*s, 4.5, 6.5, 4.1, .34, trim)
        sphinx(m, -30.3, 12.66*s, 4.84)


def sphinx(m, x, y, z):
    """A generalized seated profile, facing the street."""
    m.box(x+.1, y, z, 5.0, 1.8, .3, smooth)
    n, r = (10, 6) if m.detail else (6, 4)
    m.ellipsoid(x+.75, y, z+1.0, 1.75, .86, .85, smooth, n, r)
    m.ellipsoid(x-.75, y, z+1.45, .8, .78, 1.2, smooth, n, r)
    m.column(x-.95, y, z+1.75, .82, 1.15, smooth, 8, .5)
    if m.detail:
        for t in (-.5, .5):
            m.box(x-1.5, y+t, z+.3, 1.7, .42, .42, smooth)
        m.ellipsoid(x-1.25, y, z+2.4, .42, .38, .5, trim, 8, 5)


def build(m):
    forecourt(m)

    # Lower storey: granite basement, one tall limestone storey, one cornice.
    m.prism(podium(.22), -3, 4.7, granite, trim)
    m.prism(podium(), 4.7, 14.1, lime, cap=False)
    m.prism(podium(.42), 14.1, 14.65, trim, trim, bottom=True)
    m.prism(podium(.05), 14.65, 15.15, smooth, roofing)
    walls = m.walls(podium())
    base = m.walls(podium(.22))

    def bay(i, s, pane=dark, low=True):
        opening(walls[i], s, 6.5, 1.75, 4.5, pane)
        if low:
            base[i].panel(s+.22, 1.7, 1.45, 1.5, dark, .06)

    south, north = 0, 18
    for j in range(7):
        s = 3.7+6.34*j
        bay(south, s, lamp if j in (1, 5) else dark)
        bay(north, s, lamp if j in (2,) else dark)
    for i in (1, 17):
        bay(i, 4.2, lamp if i == 17 else dark)
    for i in (3, 6, 9, 12, 15):
        bay(i, walls[i].length/2, lamp if i == 6 else dark)
    for i in (19, 23):
        bay(i, walls[i].length/2, lamp if i == 23 else dark, False)

    # Tall bronze door, its surround and a bracketed hood.
    front = walls[21]
    c = front.length/2
    front.box(c, 5.2, 4.7, .3, 7.4, trim, .15)
    front.box(c, 12.6, 5.9, .95, .42, trim, .47)
    front.panel(c, 5.2, 3.0, 6.3, bronze, .34)
    front.panel(c, 9.7, 2.6, 1.5, lamp, .39)
    if m.detail:
        front.panel(c, 5.2, .1, 4.3, dark, .4)
        for t in (-1, 1):
            front.box(c+t*2.5, 11.4, .45, .7, 1.2, trim, .35)
            m.column(*front.xy(c+t*4.1, 1.5), 5.2, .1, 2.5, bronze, 6)
    for t in (-1, 1):
        m.light(*front.xy(c+t*4.1, 1.5), 7.8, 5.5, "ffc27a", True)

    # Stylobate and cella. Its upper apse stands inside the lower one.
    c, r = HIGH
    for z, h, g in ((15.15, .75, .28), (15.9, .5, 0)):
        m.box(CX, 0, z, 2*(HALF+g), 2*(HALF+g), h, smooth, top=trim, bottom=False)
        m.prism(drum(r+.75+g), z, z+h, smooth, trim)
    m.box(CX, 0, 16.4, 23.6, 23.6, 10.06, inner, top=False, bottom=False)
    cella = m.walls(rectangle(CX, 0, 23.6, 23.6))
    for i in (0, 2, 3):
        for j in (-1, 0, 1):
            s = 11.8+3.222*j
            cella[i].panel(s, 16.7, 2.3, 8.7, lamp if i == 3 else dark, .1)
            cella[i].panel(s, 16.7, 2.3, 1.5, gold, .17)
            if m.detail:
                for t in (-.77, 0, .77):
                    cella[i].panel(s+t, 18.2, .1, 7.2, gold, .17)
    m.prism(drum(r), 16.4, 26.46, smooth, cap=False)
    curve = m.walls(drum(r))
    # Facets 1 and 12 are square with the front. Four windows sit between shafts.
    for i in (2, 5, 8, 11):
        opening(curve[i], curve[i].length/2, 17.6, 1.45, 3.7, lamp if i == 5 else dark)

    # Thirty-three shafts: ten west, nine more on each side, two rear, three on the apse.
    k = 14.5
    pitch = 2*k/9
    spots = [(CX-k, -k+pitch*j) for j in range(10)]
    spots += [(CX-k+pitch*j, s*k) for s in (-1, 1) for j in range(1, 10)]
    spots += [(CX+k, s*(k-pitch)) for s in (-1, 1)]
    spots += [(c+(r+.15)*cos(radians(a)), (r+.15)*sin(radians(a))) for a in (-45, 0, 45)]
    for x, y in spots:
        pillar(m, x, y, 16.4, 10.06, .6, trim, trim, n=12)
        if m.detail:
            # Volutes on the long faces of the simplified Ionic capital.
            across = abs(y) > k-.01 and x > CX-k+.01
            for q in (-.62, .62):
                m.box(x+(q if across else 0), y+(0 if across else q), 25.6,
                      .42 if across else 1.2, 1.2 if across else .42, .5, trim)

    # A continuous entablature around the colonnade and upper apse.
    for z, h, g, paint in ((26.46, 1.2, 0, smooth), (27.66, 1.0, -.12, smooth),
                           (28.66, .3, .22, shade), (28.96, .55, .75, trim),
                           (29.51, .4, .42, smooth)):
        m.box(CX, 0, z, 2*(HALF+g), 2*(HALF+g), h, paint, top=roofing if z > 29.5 else trim)
        m.prism(drum(r+.45+g), z, z+h, paint, roofing if z > 29.5 else trim, bottom=True)
        if m.detail and z < 29:
            for a in (-45, 0, 45):
                q = radians(a)
                m.box(c+(r+.6+g)*cos(q), (r+.6+g)*sin(q), z, .8, 1.6, h, paint, q)
    for j in range(3):
        m.prism(drum(7.7-1.45*j, 6.), 29.91+.42*j, 30.33+.42*j, slate, tread)

    # The attic sets the pyramid back from the colonnade.
    m.box(CX, 0, 29.91, 24.6, 24.6, 2.5, lime, top=False, bottom=False)
    m.box(CX, 0, 32.41, 25.0, 25.0, .3, shade)
    m.box(CX, 0, 32.71, 25.9, 25.9, .6, trim)
    for j in range(13):
        size = 23.6-1.17*j
        m.box(CX, 0, 33.31+.5*j, size, size, .5, slate, top=tread, bottom=False)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(CX+11.95*u, 11.95*v, 33.31, 1.35, 1.35, .7, trim)
            m.column(CX+11.95*u, 11.95*v, 34.01, .7, 1.15, smooth, 6, .38)
    # Glazed lantern in the pyramid's square stone crown.
    m.box(CX, 0, 39.81, 8.4, 8.4, .6, trim)
    ring = rectangle(CX, 0, 7.3, 7.3)
    peak = (CX, 0, 41.2)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, 40.42), (*b, 40.42), peak, glass("78938f"))
        if m.detail:
            m.beam((*a, 40.45), (CX, 0, 41.22), .07, metal("65807a"), 4)
