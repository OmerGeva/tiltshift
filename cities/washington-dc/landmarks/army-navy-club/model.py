"""Army and Navy Club, 901 17th Street NW, at the corner of Farragut Square.

The 1912 clubhouse walls carry a five storey addition from the 1980s. The
outer plan follows the District roof outline. Storeys, setbacks, the light
court and rooftop equipment are proportioned by eye.
"""
from art import brick, ashlar, metal, glass, warm, window, edges
from details import flag, shrub

PLACE = dict(
    name='Army and Navy Club',
    at=[-77.0381395, 38.9016641],
    angle=0,
    group='landmark',
    detail=58,
    replace=[[0, 0, 5, 5]],
    view=[-1, -1, 17, 18.35, 57, 38],
)

BUFF = brick("cdb78c")
TAN = brick("b99b7c")
STONE = ashlar("cfc6b0")
WHITE = "e9e2d2"
CORNICE = "c9c3b2"
IRON = metal("2c3331")
GREEN = metal("41685a")
SASH = "395a4e"
GRAVEL = "b7a384"
TILE = "e4ddcd"
DARK = [glass("35444c"), glass("3d4b50"), glass("303f49")]
ROOM = [window("5d5748"), warm("625642")]

# Local plan in metres. The survey outline includes the cornice overhang.
W, S = -15.4, -21.75          # 1912 wall faces
E0, E1 = 11.9, 16.46          # start and end of the later east strip
CX, CY = 7.5, 6.0             # light court corner
N, NW = 23.5, -14.5           # north wall, recessed northwest wall
JOG = 15.0
TOP = 39.96                   # surveyed median roof height
LEDGE, PAV = 24.95, 33.9


def pane(i, j, k):
    """A fixed scatter of occupied rooms, shared by both detail levels."""
    n = (i*37 + j*101 + k*59 + i*j*7) % 23
    return ROOM[n % 2] if n < 4 else DARK[n % 3]


def opening(w, s, z, width, h, key, trim=STONE, out=.03):
    m = w.model
    if m.detail:
        w.panel(s, z-.09, width+.2, h+.18, SASH, out)
        w.panel(s, z-.27, width+.36, .18, trim, out+.05)
    w.panel(s, z, width, h, pane(*key), out+.05)
    if m.detail:
        w.panel(s, z+h*.5-.04, width, .08, SASH, out+.09)
        if width > 1.5:
            w.panel(s, z, .1, h, SASH, out+.09)


def railing(m, path, z, h=1.0, module=1.9):
    """Crossed iron balustrade. The top and bottom rails survive far away."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        if not m.detail:
            w.panel(w.length/2, z+h-.12, w.length, .12, IRON)
            continue
        m.beam(w.pt(0, z+h), w.pt(w.length, z+h), .055, IRON, 4)
        m.beam(w.pt(0, z+.14), w.pt(w.length, z+.14), .04, IRON, 3)
        n = max(1, round(w.length/module))
        for i in range(n+1):
            s = w.length*i/n
            m.beam(w.pt(s, z), w.pt(s, z+h+.1), .05, IRON, 3)
            if i < n:
                e = w.length*(i+1)/n
                m.beam(w.pt(s, z+.14), w.pt(e, z+h), .025, IRON, 3)
                m.beam(w.pt(e, z+.14), w.pt(s, z+h), .025, IRON, 3)


def balcony(w, a, b, z, depth=1.0):
    m = w.model
    w.box((a+b)/2, z-.14, b-a, depth, .14, IRON, depth/2)
    railing(m, [w.xy(a, .05), w.xy(a, depth), w.xy(b, depth), w.xy(b, .05)], z, .95, 1.3)
    if m.detail:
        n = max(2, round((b-a)/1.9))
        for i in range(n+1):
            s = a+.1+(b-a-.2)*i/n
            m.beam(w.pt(s, z-.75, .04), w.pt(s, z-.12, depth-.12), .05, IRON, 3)


def tower(m, ring, z, top, paint, skip=()):
    for i, (a, b) in enumerate(edges(ring)):
        if i not in skip:
            m.quad((*a, z), (*b, z), (*b, top), (*a, top),
                   paint(i) if callable(paint) else paint)


def well(m, x0, y0, x1, y1, floor, top, paint):
    """Open rooftop equipment enclosure with a visible inner lining."""
    t = .25
    a = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    b = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.cap(b, floor, "4b4a47")
    for i in range(4):
        j = (i+1) % 4
        m.quad((*b[j], floor), (*b[i], floor), (*b[i], top), (*b[j], top), "817a6d")
        m.quad((*a[i], top), (*a[j], top), (*b[j], top), (*b[i], top), "d2cabb")


def dormer(w, s, width, z, spring, peak, back, key):
    """Gabled glass bay. It runs back into the upper wall."""
    m = w.model
    a, b, f = s-width/2, s+width/2, .12
    g = DARK[key % 3]
    m.quad(w.pt(a, z, f), w.pt(b, z, f), w.pt(b, spring, f), w.pt(a, spring, f), g)
    m.tri(w.pt(a, spring, f), w.pt(b, spring, f), w.pt(s, peak, f), g)
    m.quad(w.pt(b, z, f), w.pt(b, z, -back), w.pt(b, spring, -back), w.pt(b, spring, f), g)
    m.quad(w.pt(a, z, -back), w.pt(a, z, f), w.pt(a, spring, f), w.pt(a, spring, -back), g)
    m.quad(w.pt(b, spring, f), w.pt(b, spring, -back), w.pt(s, peak, -back), w.pt(s, peak, f), GREEN)
    m.quad(w.pt(a, spring, -back), w.pt(a, spring, f), w.pt(s, peak, f), w.pt(s, peak, -back), GREEN)
    if key % 2:     # one occupied room, never the whole bay
        w.panel(s-width*.25, z+.1, width*.44, 1.5, ROOM[1], f+.03)
    if m.detail:
        for u in (a, b):
            m.beam(w.pt(u, z, f), w.pt(u, spring, f), .08, SASH, 4)
            m.beam(w.pt(u, spring, f+.05), w.pt(s, peak, f+.05), .12, GREEN, 4)
        for u in (-.17, .17):
            w.panel(s+u*width, z, .07, spring-z+(peak-spring)*.62, SASH, f+.05)
        for k in range(1, 5):
            w.panel(s, z+(spring-z)*k/4-.04, width, .08, SASH, f+.05)


def clubhouse(m, south, west):
    """The seven storeys of 1912, with their own window rhythm on each street."""
    # South entrance front on I Street.
    pairs = (4.2, 9.2, 14.13, 19.0, 23.6)
    for i, s in enumerate(pairs):
        for j, z in enumerate((9.35, 12.45, 15.55)):
            for k, d in enumerate((-1.05, 1.05)):
                opening(south, s+d, z, 1.05, 1.85, (i, j, k))
        for j, (z, h) in enumerate(((1.35, 2.35), (5.05, 2.05))):
            if i == 2:
                continue
            for k, d in enumerate((-1.05, 1.05)):
                opening(south, s+d, z, 1.15, h, (i, j+5, k))
    opening(south, 14.13, 5.05, 2.15, 2.05, (3, 8, 1))
    for i, s in enumerate((3.2, 6.5, 10.7, 14.1, 17.5, 21.3, 24.2)):
        opening(south, s, 18.15, 1.1, 2.5, (i, 9, 2))
    for i, s in enumerate((3.2, 4.85, 6.5, 10.7, 14.1, 17.5, 21.1, 22.7, 24.3)):
        opening(south, s, 21.65, .95, 1.45, (i, 10, 0))
    for s in (8.6, 19.5):
        south.panel(s, 21.65, .4, 1.4, DARK[0], .06)
    balcony(south, 2.1, 25.5, 18.0)

    # West front on 17th Street: tall arched club rooms facing the square.
    L = west.length
    for i, d in enumerate((3.3, 28.4)):
        for k, e in enumerate((-1.05, 1.05)):
            s = L-d-e
            for j, z in enumerate((9.35, 12.45, 15.55)):
                opening(west, s, z, 1.05, 1.85, (i+2, j+2, k))
            opening(west, s, 1.35, 1.15, 2.35, (i, 6, k))
            opening(west, s, 5.05, 1.15, 2.05, (i+4, 7, k))
            opening(west, s, 18.15, 1.05, 2.4, (i+1, 8, k))
            opening(west, s, 21.65, .95, 1.45, (i+3, 9, k))
        balcony(west, L-d-2, L-d+2, 18.0)
    for d in (6.0, 25.8):
        for z in (9.45, 12.55, 15.65, 21.7) if m.detail else ():
            west.panel(L-d, z, .42, 1.5, DARK[1], .06)
    for i in range(5):
        s = L-8.8-3.6*i
        for j, z in enumerate((9.35, 12.45, 15.0)):
            for k, e in enumerate((-.85, .85)):
                opening(west, s+e, z, .95, 1.85, (i+3, j, k+2))
        if m.detail:
            west.arch(s, 18.0, 2.5, 5.05, STONE, .04, 10)
        west.arch(s, 18.05, 2.05, 4.65, ROOM[1] if i == 3 else DARK[i % 3], .1, 10 if m.detail else 5)
        # Ground floor dining room below green half-round awnings.
        if m.detail:
            west.arch(s, .85, 2.8, 6.1, STONE, .04, 10)
        west.arch(s, .9, 2.4, 5.6, ROOM[0] if i in (1, 4) else DARK[i % 3], .1, 10 if m.detail else 5)
        n = 5 if m.detail else 2
        prof = [(1.25*(1-(t/n)**2)**.5, 4.0+2.35*t/n) for t in range(n+1)]
        for (o1, z1), (o2, z2) in zip(prof, prof[1:]):
            m.quad(west.pt(s-1.3, z1, .12+o1), west.pt(s+1.3, z1, .12+o1),
                   west.pt(s+1.3, z2, .12+o2), west.pt(s-1.3, z2, .12+o2), "2e6652")
            for q, turn in ((s-1.3, 1), (s+1.3, -1)):
                p = [west.pt(q, z1, .12), west.pt(q, z1, .12+o1), west.pt(q, z2, .12+o2), west.pt(q, z2, .12)]
                m.quad(*p[::turn], "28594a")
        if m.detail:
            for e in (-.42, .42):
                west.panel(s+e, 18.05, .07, 4.0, SASH, .15)
                west.panel(s+e, .9, .08, 3.2, SASH, .15)
            west.panel(s, 21.1, 2.05, .1, SASH, .15)
    balcony(west, L-24.9, L-7.1, 18.0)

    # Projecting bay at the north end, with an arched room above it.
    bay = [(-18.27, 14.64), (-18.31, 9.34), (W, 9.34), (W, 14.64)]
    m.prism([bay[i] for i in (1, 2, 3, 0)], -2.2, 17.3, STONE, "b9b19f")
    front = m.wall(bay[0], bay[1])
    for j, z in enumerate((1.2, 5.0, 9.2, 12.3, 15.0)):
        for k in range(3):
            opening(front, front.length*(k+.5)/3, z, 1.3, 1.85, (j, k, 5), WHITE)
        for q, w in enumerate((m.wall(bay[1], bay[2]), m.wall(bay[3], bay[0]))):
            opening(w, w.length/2, z, 1.5, 1.85, (j, q, 7), WHITE)
        if m.detail:
            front.box(front.length/2, z-.95, front.length+.24, .3, .26, WHITE, .03)
    west.arch(front.length/2+.36, 18.0, 2.0, 4.6, DARK[1], .1, 10 if m.detail else 5)
    railing(m, [(W, 14.5), (-18.15, 14.5), (-18.18, 9.46), (W, 9.46)], 17.3, .95, 1.4)

    # Rusticated lower walls, belt courses and granite plinth.
    for w in (south, west):
        w.panel(w.length/2, -.2, w.length, 1.05, "a9a69b", .025)
        w.box(w.length/2, 7.95, w.length+.3, .32, .42, STONE, .08)
        if m.detail:
            for k in range(7):
                w.panel(w.length/2, 1.12+k*.97, w.length, .055, "a99672", .018)
            w.box(w.length/2, 8.62, w.length+.14, .16, .16, STONE, .04)

    # Curved iron canopy over the I Street steps, within the surveyed bump.
    n, r = 8 if m.detail else 4, 2.9
    arc = [(14.13+r*(2*i/n-1), 3.75+1.05*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (a, z1), (b, z2) in zip(arc, arc[1:]):
        m.quad(south.pt(a, z1, 3.1), south.pt(b, z2, 3.1), south.pt(b, z2, .05), south.pt(a, z1, .05), IRON)
        m.quad(south.pt(a, z1-.06, .05), south.pt(b, z2-.06, .05), south.pt(b, z2-.06, 3.1), south.pt(a, z1-.06, 3.1), "57615e")
        m.quad(south.pt(a, z1-.4, 3.12), south.pt(b, z2-.4, 3.12), south.pt(b, z2+.04, 3.12), south.pt(a, z1+.04, 3.12), IRON)
    for e in (-1.75, 1.75):
        south.box(14.13+e, 0, .55, .5, 3.7, STONE, .25)
    south.panel(14.13, .85, 2.3, 2.9, ROOM[1], .06)
    if m.detail:
        for e in (-.62, 0, .62):
            south.panel(14.13+e, .85, .09, 2.9, SASH, .1)
        for e in (-2.75, 2.75):
            m.beam(south.pt(14.13+e, 3.8, 2.9), south.pt(14.13+e*.95, 6.6, .05), .035, IRON, 3)
        for k in range(4):
            south.box(14.13, -.4, 3.3, .38, .4+.8-.2*k, "b4b0a5", .7+.38*k)
        south.box(14.13, -.4, 3.3, .5, 1.2, "b4b0a5", .28)
    m.light(*south.xy(14.13, 2), 3.2, 4.5, "ffc981")


def cornice(m):
    """Deep bracketed 1912 cornice. Its edge is the surveyed roof outline."""
    out = [(-16.62, 15.95), (-16.68, -22.92), (13.05, -22.98), (13.05, -21.0)]
    inner = [(-14.2, 15.95), (-14.2, -20.5), (E0, -20.5), (E0, -21.0)]
    for i in range(3):
        a, b, c, d = out[i], out[i+1], inner[i+1], inner[i]
        m.quad((*a, 24.3), (*b, 24.3), (*b, LEDGE), (*a, LEDGE), CORNICE)
        m.quad((*a, LEDGE), (*b, LEDGE), (*c, LEDGE), (*d, LEDGE), "bdb7a7")
        m.quad((*d, 24.3), (*c, 24.3), (*b, 24.3), (*a, 24.3), "a8a18f")
    m.quad((-14.2, 15.95, 24.3), (-16.62, 15.95, 24.3), (-16.62, 15.95, LEDGE), (-14.2, 15.95, LEDGE), CORNICE)
    for a, b in (((W, JOG), (W, S)), ((W, S), (E0, S))):
        w = m.wall(a, b)
        w.panel(w.length/2, 23.5, w.length+.3, .8, CORNICE, .16)
        if m.detail:
            n = round(w.length/.78)
            for i in range(n+1):
                w.box(w.length*i/n, 23.93, .27, .92, .36, STONE, .5)


def addition(m, west, south):
    """Clerestory, corner pavilions, gabled bays and the set-back top floors."""
    x, y = -15.05, -21.4      # pavilion plane, just behind the old wall
    core = [(-13.7, -20.2), (E1, -20.2), (E1, CY), (CX, CY), (CX, N), (-13.7, N)]
    tower(m, core, LEDGE, TOP, TAN)
    m.cap(core, TOP, GRAVEL)

    # Ribbon glazing between white blocks directly above the old cornice.
    lower = [(x, y), (E0, y), (E0, -20.2), (-13.7, -20.2), (-13.7, JOG), (x, JOG)]
    tower(m, lower, LEDGE, 26.6, TAN, (2, 3))
    m.cap(lower, 26.6, "c8bda7")
    sw, ww = m.wall((x, y), (E0, y)), m.wall((x, JOG), (x, y))
    for w, marks in ((sw, (.35, 7.7, 11.75, 15.75, 19.8, 26.5)),
                     (ww, (.4, 11.9, 15.5, 19.1, 22.7, 26.3, 29.6, 36.0))):
        for i, (a, b) in enumerate(zip(marks, marks[1:])):
            w.panel((a+b)/2, 25.35, b-a-.9, .8, DARK[i % 3], .06)
        for s in marks:
            if m.detail:
                w.box(s, LEDGE, .9, .5, 1.25, WHITE, .2)
            else:
                w.panel(s, LEDGE, .9, 1.25, WHITE, .2)

    # Pavilions share the lower face and finish in a pale band and railing.
    southwest = [(x, y), (-7.6, y), (-7.6, -20.2), (-13.7, -20.2), (-13.7, -14.9), (x, -14.9)]
    tower(m, southwest, 26.6, PAV, TAN, (2, 3))
    m.cap(southwest, PAV, TILE)
    east = [(10.6, -21.38), (E1, -21.38), (E1, -20.2), (10.6, -20.2)]
    tower(m, east, 26.6, PAV, TAN, (2,))
    m.cap(east, PAV, TILE)
    m.quad((E0, -21.38, LEDGE), (E1, -21.38, LEDGE), (E1, -21.38, 26.6), (E0, -21.38, 26.6), TAN)
    m.quad((E1, -21.38, LEDGE), (E1, -20.2, LEDGE), (E1, -20.2, 26.6), (E1, -21.38, 26.6), TAN)
    north = [(NW, N), (NW, 11.0), (-13.7, 11.0), (-13.7, N)]
    tower(m, north, LEDGE, PAV, TAN, (2,))
    m.cap(north, PAV, TILE)
    # Lower shoulder walls link the last glazed bay to the far pavilion.
    m.box(7.7, (y-20.2)/2, 26.6, 5.7, 1.2, 3.5, TAN, bottom=False)
    m.box((x-13.7)/2, 7.2, 26.6, 1.35, 7.6, 3.5, TAN, bottom=False)
    sw.box(22.75, 29.75, 5.8, .24, .45, WHITE, .06)
    ww.box(7.8, 29.75, 7.7, .24, .45, WHITE, .06)

    runs = [(m.wall((x, y), (-7.6, y)), 0), (m.wall((x, -14.9), (x, y)), 1),
            (m.wall((10.6, -21.38), (E1, -21.38)), 2),
            (m.wall((NW, N), (NW, 11.0)), 3)]
    for w, i in runs:
        c = w.length/2
        w.box(c, PAV-.55, w.length+.1, .22, .58, WHITE, .05)
        railing(m, [w.xy(.05, -.1), w.xy(w.length-.05, -.1)], PAV)
        centers = (c-3.1, c+3.1) if i == 3 else (c,)
        for q, s in enumerate(centers):
            for j, z in enumerate((27.35, 30.6)):
                for k, (d, v) in enumerate(((-2.05, .9), (0, 1.75), (2.05, .9))):
                    opening(w, s+d, z, v, 1.9, (i+q*3, j, k), WHITE)
    for w, s, i in ((sw, 22.75, 6), (ww, 7.8, 8)):
        for k, (d, v) in enumerate(((-1.75, .85), (0, 1.75), (1.75, .85))):
            opening(w, s+d, 27.35, v, 1.9, (i, 3, k), WHITE)

    # Three gabled bays face I Street and five face Farragut Square.
    groups = ((sw, [9.75+4*i for i in range(3)], 2.95, 1.2),
              (ww, [13.55+3.6*i for i in range(5)], 2.65, 1.35))
    for g, (w, stops, width, back) in enumerate(groups):
        step = stops[1]-stops[0]
        for i, s in enumerate(stops):
            dormer(w, s, width, 26.65, 31.5, 33.45, back, i+g)
        for i in range(len(stops)+1):
            s = stops[0]+(i-.5)*step
            w.box(s, 26.6, step-width-.12, back+.2, 4.0, TAN, .2-(back+.2)/2)
            w.box(s, 30.6, step-width+.02, .85, .85, WHITE, .0)

    # Floors eleven and twelve, behind the pavilions.
    up_s, up_w = m.wall(core[0], core[1]), m.wall(core[5], core[0])
    for w, stops, i in ((up_s, (1.6, 4.1, 8.3, 12.4, 16.5, 20.6, 25.6, 28.4), 1),
                        (up_w, (1.8, 4.4, 8.4, 12.2, 16, 19.8, 23.6, 27.4, 31.2, 35, 39.4, 42), 4)):
        for k, s in enumerate(stops):
            opening(w, s, 36.95, 1.7, 1.75, (i, 4, k), WHITE)
            opening(w, s, 34.0, 1.7, 1.75, (i+1, 5, k), WHITE)
            if m.detail and k and s-stops[k-1] > 3.5:
                for z in (34.4, 37.35):
                    w.panel(s-1.95, z, .35, 1.05, DARK[0], .05)
    for d in (16.0, 23.6):
        balcony(up_w, d-1.25, d+1.25, 36.8, .95)
        flag(m, *up_w.xy(d, .5), 36.8, 8.2, .8, d > 20)

    # The terrace edge runs along the street and north faces.
    for i in (0, 5, 4):
        w = m.wall(core[i], core[(i+1) % 6])
        w.box(w.length/2, TOP-.75, w.length+.12, .3, .78, WHITE, .02)
    railing(m, [(CX-.1, N-.1), (-13.65, N-.1), (-13.65, -20.15), (E1-.05, -20.15)], TOP+.03, 1.05, 1.95)


def plain_faces(m):
    """The later east strip, north return, alley and light court windows."""
    faces = [((E0, -21.38), (E1, -21.38), ((1.7, 1.7), (3.9, .9)), 7),
             ((NW, N), (NW, JOG), ((2.2, 1.7), (4.3, .9), (6.4, 1.7)), 7),
             ((CX, N), (NW, N), tuple((2.2+3.5*i, 1.6) for i in range(6)), 12),
             ((CX, CY), (CX, N), tuple((2.2+3.3*i, 1.5) for i in range(5)), 12),
             ((E1, CY), (CX, CY), ((2.6, 1.5), (6.4, 1.5)), 12)]
    levels = (1.35, 5.05, 9.35, 12.45, 15.55, 18.4, 21.65, 24.7, 27.6, 30.7, 34.0, 36.95)
    for i, (a, b, cols, count) in enumerate(faces):
        w = m.wall(a, b)
        for j, z in enumerate(levels[:count]):
            if i > 2 and j == 0:
                continue
            for k, (s, v) in enumerate(cols):
                # Far away, dark alley and court panes merge into the wall.
                if m.detail or i < 2 or pane(i+2, j, k) in ROOM:
                    opening(w, s, z, v, 1.75, (i+2, j, k))
        if i < 2:
            w.box(w.length/2, 7.95, w.length, .2, .4, STONE, .05)


def rooftop(m):
    z = TOP+.03
    # Pale paved terrace on the two street sides, with gravel to the north.
    m.quad((-13.4, -19.9, z), (E1-.2, -19.9, z), (E1-.2, -14.6, z), (-13.4, -14.6, z), TILE)
    m.quad((-13.4, -14.6, z), (-8.6, -14.6, z), (-8.6, 9.6, z), (-13.4, 9.6, z), TILE)
    # Penthouse, leaving two open enclosures for the mechanical equipment.
    top = 44.7
    p = [(-8.6, -14.8), (10.8, -14.8), (10.8, 5.2), (5.0, 5.2), (5.0, 17.8), (-8.6, 17.8)]
    tower(m, p, TOP, top, TAN)
    m.cap([(-8.6, -14.8), (10.8, -14.8), (10.8, -9.9), (5.0, -9.9), (5.0, 11.8), (-8.6, 11.8)], top, "a58f70")
    well(m, 5.0, -9.9, 10.8, 5.2, 42.2, top, TAN)
    well(m, -8.6, 11.8, 5.0, 17.8, 42.2, top, TAN)
    for x, y, r in ((-5.9, 14.8, 1.25), (-3.0, 14.8, 1.25), (2.1, 15.0, 1.25)):
        m.box(x, y, 42.2, 2.75, 2.75, 1.7, metal("a9b2b1"), bottom=False)
        m.column(x, y, 43.9, r, .35, "47545a", 12 if m.detail else 6)
        if m.detail:
            for a in (.4, 1.97):
                m.box(x, y, 44.26, 2.1, .3, .06, "ccd2cf", a, bottom=False)
    units = ((-2.8, 4.2, 2, 2.3), (.4, 2.2, 1.1, 1.3), (3.8, 2.2, 1.1, 1.2),
             (1.3, -5.2, 1.7, 2.7), (.4, -8.4, 1.2, 1.5), (-3.2, -6, 1.1, 1.1))
    for x, y, a, b in units if m.detail else units[::3]:
        m.box(x, y, top, a, b, .95, "d9d8d1", bottom=False)
    m.box(1.6, -1.8, top, 1.7, 1.9, .3, metal("8b9ba0"), bottom=False)
    for i, (x, y, a, b) in enumerate(((6.7, 3.4, 2, 1.7), (7.4, -.6, 1, 1.5), (7.4, -4.4, 1, 2.7),
                                     (6.6, -8.1, 1.5, 1.6), (9.2, -8.1, 1.4, 1.6), (9.2, -1.5, .7, 5.4))):
        if not m.detail and i < 5:
            continue
        m.box(x, y, 42.2, a, b, 1.25+.2*(i % 2), "b8b9b2" if i < 5 else "7a4b3d", bottom=False)
    if m.detail:
        for x, y in ((-3.0, 8.0), (-1.7, 8.1)):
            m.column(x, y, top, .33, 1.5, metal("d6d7d0"), 9)
    # Planted beds and a pergola between the penthouse and neighbor.
    for x, w in ((13.55, 1.2), (15.15, 1.3)):
        for y, d in ((-10.4, 2.3), (-6.1, 5.3), (-1.7, 2.7)):
            m.box(x, y, z, w, d, .32, "5d7b43", bottom=False)
    if m.detail:
        for i in range(5):
            m.box(13.2, 1.1+i*.85, z+2.5, 4.4, .16, .2, "6b6154")
        for x in (11.2, 15.2):
            for y in (1.0, 4.6):
                m.box(x, y, z, .16, .16, 2.5, "6b6154")
        # Furniture along the I Street terrace and corner benches.
        for i in range(4):
            x = -7.2+4.7*i
            m.column(x, -17.7, z, .1, .72, IRON, 5)
            m.column(x, -17.7, z+.72, .75, .06, IRON, 10)
            for a, b in ((-1.1, .35), (1.1, -.35), (.3, 1.1), (-.3, -1.1)):
                m.box(x+a, -17.7+b, z, .48, .48, .5, "46514d", bottom=False)
        for x, y, a in ((-12.6, -17.9, -1.05), (-11.6, -19, -.55), (15.6, -17.9, 1.05), (15.9, -16.4, 1.45)):
            m.box(x, y, z, 1.9, .65, .5, "4f9366", a, bottom=False)


def build(m):
    shell = [(W, S), (E0, S), (E0, -21.38), (E1, -21.38), (E1, CY), (CX, CY),
             (CX, N), (NW, N), (NW, JOG), (W, JOG)]
    tower(m, shell, -2.2, LEDGE, lambda i: BUFF if i in (0, 1, 8, 9) else TAN)
    # A low roof closes the northeast light court along the alley.
    court = [(CX, CY), (16.5, CY), (16.5, N), (CX, N)]
    tower(m, court, -2.2, 4.4, TAN, (0, 1, 3))
    m.cap(court, 4.4, "85817a")
    south, west = m.wall((W, S), (E0, S)), m.wall((W, JOG), (W, S))
    clubhouse(m, south, west)
    cornice(m)
    addition(m, west, south)
    plain_faces(m)
    rooftop(m)
    if m.detail:
        # Low planting between the plinth and sidewalk, clear of the entrance.
        for a, b in ((-14.6, -5.0), (2.3, 11.2)):
            m.box((a+b)/2, -23.35, -.4, b-a, 1.1, 1.15, "4b6a3e", bottom=False)
        for i in range(5):
            shrub(m, -13.4+2*i, -24.15, -.1, .5, ("66834b", "9d6652")[i % 2], 6)
