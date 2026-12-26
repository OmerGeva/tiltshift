"""SMU Li Ka Shing Library, 70 Stamford Road, Singapore.

Local +X faces Queen Street (southeast), +Y faces Bras Basah Road (northeast)
and -X faces the Campus Green. Two wings flank a lower glazed link.
"""
from math import cos, sin, pi
from art import ashlar, glass, leaf, metal, pavers, standing_seam, warm

OUT = [(-3, -32), (3, -32), (3, -27), (9, -27), (9, -34), (25, -34), (25, 34),
       (9, 34), (9, 26), (-3, 26), (-3, 32), (-14, 31), (-21, 25), (-25, 12),
       (-25, -12), (-21, -25), (-14, -31)]

PLACE = dict(name="SMU Li Ka Shing Library", at=[103.85027778, 1.29630556],
             group="attraction", angle=-35.5, view=[0, 0, 11, 18.5, 57, 72],
             detail=54, replace=[OUT],
             lot=dict(ground=[-26, -35, 26, 35], surface="plaza"))

FLOORS = (5.0, 9.4, 13.8, 18.2)
DARK = glass("2b4a4c")
GREEN = glass("69a596")
PALE = "d3dfcf"
SOFFIT = "e6e6df"
WHITE = "e4e2da"
STONE = ashlar("5d6063")
BAND = ashlar("a9aaa7")
SLATE = standing_seam("626970")
RED = standing_seam("8d4a40")
STEEL = metal("c3c9c9")
VINE = leaf("5f8a35")
VINE2 = leaf("769d40")
FIN = "566f6d"
LAMP = warm("8f9b83")
N = 28


def bow(i, out=0):
    """The Campus Green front, from the Stamford Road end to the other."""
    t = pi*(i/N-.5)
    return (-3-(22+out)*max(cos(t), 0)**.62, (32+out)*sin(t))


def ring(out=0):
    return [bow(i, out) for i in range(N, -1, -1)]


def occupied(face, bay, floor):
    return (face*7+bay*5+floor*11+bay*floor*3) % 17 < 4


def campus_wing(m):
    core = ring(-3.2)
    m.prism(core, 0, 5, "8d918d", cap=False)
    m.prism(ring(-1.7), 5, 9.4, DARK, cap=False, bottom=True)
    m.prism(ring(-.45), 9.4, 18.2, DARK, cap=pavers("a69f91"))
    m.cap(ring(-.45)[::-1], 9.38, SOFFIT)
    for i in range(3, N-2, 3):
        x, y = bow(i, -1.3)
        m.column(x, y, 0, .48, 9.4, WHITE, 10 if m.detail else 6, cap=False)
    for i in range(N):
        a, b = bow(i+1), bow(i)
        end = i < 9 or i >= N-9
        # Recessed second floor
        f = m.wall(bow(i+1, -1.7), bow(i, -1.7))
        if occupied(1, i, 1):
            f.panel(f.length/2, 6.1, f.length*.8, 2.4, LAMP, .06)
        if m.detail:
            f.panel(f.length/2, 5, f.length, .85, GREEN, .05)
            f.box(0, 5, .1, .14, 4.4, STEEL)
        if end:
            planter(m, i)
            g = m.wall(bow(i+1, -.45), bow(i, -.45))
            for k, z in enumerate((11.2, 15.6)):
                if occupied(2, i, k):
                    g.panel(g.length/2, z, g.length*.8, 2.1, LAMP, .06)
                if m.detail:
                    g.box(0, z-.2, .1, .14, 2.8, STEEL)
        else:
            serrated(m, i, a, b)


def serrated(m, i, a, b):
    """Folded bays: each leans out along one edge, with staggered panels."""
    f = m.wall(a, b)
    s = f.length
    p, q = f.xy(0, .85), f.xy(s, -.1)
    m.quad((*p, 9.4), (*q, 9.4), (*q, 19.2), (*p, 19.2), PALE)
    m.quad((*a, 9.4), (*p, 9.4), (*p, 19.2), (*a, 19.2), GREEN)
    m.tri((*a, 9.4), (*q, 9.4), (*p, 9.4), SOFFIT)
    m.tri((*a, 19.2), (*p, 19.2), (*q, 19.2), WHITE)
    w = m.wall(p, q)
    for k in range(4):
        z = 9.7+k*2.4
        shade = (i+k) % 2
        on = shade and k < 3 and occupied(3, i, k)
        if shade or m.detail:
            w.panel(w.length/2, z, w.length*.9, 2.15,
                    LAMP if on else DARK if shade else GREEN, .06)


def planter(m, i):
    """Curved balconies of climbers, one hanging below each floor edge."""
    for k, z in enumerate((4.4, 8.8, 13.2, 17.6)):
        a, b = bow(i+1, .75), bow(i, .75)
        c, d = bow(i+1, -.5), bow(i, -.5)
        drop = (.35*sin(i*2.3+k), .35*sin((i-1)*2.3+k)) if m.detail else (0, 0)
        lo, lp, hi = z-drop[1], z-drop[0], z+1.75
        tint = VINE2 if (i*3+k*5) % 7 < 3 else VINE
        m.quad((*a, lo), (*b, lp), (*b, hi), (*a, hi), tint)
        m.quad((*a, hi), (*b, hi), (*d, hi), (*c, hi), VINE2)
        if m.detail:
            m.quad((*c, z+.2), (*d, z+.2), (*b, z+.2), (*a, z+.2), SOFFIT)
            for u in (.28, .74):
                x, y = a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u
                m.ellipsoid(x, y, z+.95+.3*sin(i+u*9+k), .8, .8, .72,
                            VINE if u < .5 else VINE2, 5, 3)


def top_floor(m):
    """Set-back fifth floor below the broad, gently rising grey roof."""
    inner = [(-3, -24), (-3, 25), (-13, 25), (-18, 16), (-18, -16), (-13, -24)]
    m.prism(inner, 18.2, 22.7, DARK, cap=False)
    for j, f in enumerate(m.walls(inner)):
        if j == 0:
            continue
        n = max(2, round(f.length/2.7))
        for i in range(n):
            s = f.length*(i+.5)/n
            if occupied(j+4, i, 4):
                f.panel(s, 19.1, f.length/n*.8, 2.4, LAMP, .06)
            if m.detail:
                f.box(f.length*i/n, 18.2, .1, .14, 4.5, STEEL)
    roof = [(-2, -26.5), (-2, 27), (-14.5, 27), (-20.5, 17.5), (-20.5, -17.5), (-14.5, -26.5)]
    z = lambda p: 23.2-(p[0]+2)*.085
    low = [(*p, z(p)-.55) for p in roof]
    high = [(*p, z(p)) for p in roof]
    for i in range(6):
        j = (i+1) % 6
        m.quad(low[i], low[j], high[j], high[i], STEEL)
    for i in range(1, 5):
        m.tri(high[0], high[i], high[i+1], SLATE)
        m.tri(low[0], low[i+1], low[i], SOFFIT)
    # Louvred sunshade beyond the green edge
    for k in range(4 if m.detail else 1):
        m.box(-20.95-k*.5, 0, 23.75-k*.09, .28 if m.detail else .9, 36, .1, STEEL)
    if m.detail:
        for i in range(13):
            m.beam((-20.3, -18+3*i, 24.1), (-22.7, -18+3*i, 23.45), .07, STEEL, 4)
        for y in (-9, 11):
            m.box(-11, y, 23.9, 3.4, 2.2, .24, "50575d")
    for i in range(5, N-4, 2 if m.detail else 4):
        x, y = bow(i, -2)
        m.box(x, y, 18.2, 1.2, 2.2, .75, VINE if i % 3 else VINE2, bottom=False)


def striped(m, shape, top, step=1.5):
    m.prism(shape, 0, top, STONE, cap=WHITE)
    # Broad light courses survive in the overview, fine ones only up close.
    courses = int(top/step)
    for k in range(1, courses, 1 if m.detail else 2):
        for f in m.walls(shape):
            f.panel(f.length/2, k*step, f.length, step*.42, BAND, .05)


def rounded(x0, x1, y0, y1, r, south):
    """Masonry block with one softly rounded outer corner."""
    n = 6
    if south:
        arc = [(x0+r-r*cos(pi/2*i/n), y0+r-r*sin(pi/2*i/n)) for i in range(n+1)]
        return arc+[(x1, y0), (x1, y1), (x0, y1)]
    arc = [(x0+r-r*sin(pi/2*i/n), y1-r+r*cos(pi/2*i/n)) for i in range(n+1)]
    return [(x0, y0), (x1, y0), (x1, y1)]+arc


def street_wing(m):
    striped(m, rounded(8, 17, -33.5, -22, 2.6, True), 22)
    striped(m, rounded(8, 17, 22, 33.5, 2.6, False), 23.1)
    m.box(-.7, -27, 0, 4.6, 10, 20.5, STONE, top=WHITE)
    for k in range(1, 14, 1 if m.detail else 2):
        f = m.wall((-3, -32), (1.6, -32))
        f.panel(2.3, k*1.5, 4.6, .63, BAND, .05)
        f = m.wall((1.6, -32), (1.6, -22))
        f.panel(5, k*1.5, 10, .63, BAND, .05)
    # Blank sign field between the courses on the Bras Basah Road end
    m.wall((17, 33.5), (10.6, 33.5)).panel(3.2, 20.2, 5, 1.8, "4a4d50", .09)
    # Glass street front, lifted over a colonnade
    m.box(16.5, 0, 0, 11, 57, 5, "7d827f", top=False, bottom=False)
    body = [(9, -22), (17, -22), (17, -33), (24.6, -33), (24.6, 33), (17, 33), (17, 22), (9, 22)]
    m.prism(body, 5, 23, DARK, cap=False, bottom=True)
    fronts = [((17, -33), (24.6, -33), 3), ((24.6, -33), (24.6, 33), 22), ((24.6, 33), (17, 33), 3)]
    for j, (a, b, n) in enumerate(fronts):
        f = m.wall(a, b)
        for k, z in enumerate((5, *FLOORS[1:])):
            f.box(f.length/2, z, f.length+.3, .5, 1.25, GREEN, .1, top=FIN)
            if m.detail:
                f.box(f.length/2, z+3.35, f.length, .8, .09, FIN, .4)
            for i in range(n):
                s = f.length*(i+.5)/n
                if occupied(j+9, i, k):
                    f.panel(s, z+1.35, f.length/n*.82, 1.9, LAMP, .06)
                if m.detail and i:
                    f.box(f.length*i/n, z+1.25, .09, .14, 3.1, STEEL)
    for y in (-32, -21, -10.5, 0, 10.5, 21, 32):
        m.column(23.7, y, 0, .5, 5, WHITE, 10 if m.detail else 6, cap=False)
    # Tilted red roof: high clerestory inside, low eaves over Queen Street
    y0, y1 = -35.4, 35.4
    a, b = (11.5, 27.6), (27, 23.3)
    m.quad((a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1]), RED)
    m.quad((a[0], y1, a[1]-.5), (b[0], y1, b[1]-.5), (b[0], y0, b[1]-.5), (a[0], y0, a[1]-.5), SOFFIT)
    for p, q, c, d in (((a[0], y0), (b[0], y0), a[1], b[1]), ((b[0], y1), (a[0], y1), b[1], a[1]),
                       ((b[0], y0), (b[0], y1), b[1], b[1]), ((a[0], y1), (a[0], y0), a[1], a[1])):
        m.quad((*p, c-.5), (*q, d-.5), (*q, d), (*p, c), STEEL)
    for y, flip in ((-32.6, False), (32.6, True)):
        pts = [(13, y, 22), (24.6, y, 22), (24.6, y, 23.5), (13, y, 26.75)]
        m.quad(*(pts[::-1] if flip else pts), GREEN)
    f = m.wall((13, 32.6), (13, -32.6))
    f.panel(f.length/2, 20.5, f.length, 6.25, WHITE, 0)
    f.row(20, 23.5, 2.4, 2.8, lambda i: LAMP if occupied(15, i, 5) else DARK)


def link(m):
    """Atrium block between the wings, with roof plant above."""
    m.box(3, 0, 0, 12.2, 44, 20.5, DARK, top=pavers("b7ab99"), bottom=False)
    for side in (-1, 1):
        ends = ((1.6 if side < 0 else -3, side*22), (9, side*22))
        f = m.wall(*(ends if side < 0 else ends[::-1]))
        n = 4
        for k, z in enumerate(FLOORS):
            depth = 4.4-k*.7
            f.box(f.length/2, z, f.length-.2, depth, .4, SOFFIT, depth/2)
            f.box(f.length/2, z+.4, f.length-.2, .16, 1, GREEN, depth)
            for i in range(n):
                if occupied(16+side, i, k):
                    f.panel(f.length*(i+.5)/n, z+.6, f.length/n*.8, 2.8, LAMP, .06)
                if m.detail:
                    f.box(f.length*i/n, z+.4, .09, .14, 4, STEEL)
        x, y = f.xy(f.length/2, 3)
        m.column(x, y, 0, .45, 5, WHITE, 10 if m.detail else 6)
        m.light(x, y, 3.8, 7, "ffd69a")
    for x, y, w, d, h in ((.2, 13, 3.6, 15, 4.3), (1, -3, 5, 8, 4.8),
                          (6.2, 2, 4.6, 9, 5.2), (0, -15.5, 3.2, 4, 3.6), (7, 16, 4, 6, 3.2)):
        m.box(x, y, 20.5, w, d, h, WHITE, top="aaa79d", bottom=False)
        if m.detail:
            for s in range(int(d/1.5)):
                m.box(x, y-d/2+.75+s*1.5, 20.8, w+.12, .1, h-.6, "c9c8c0", bottom=False)
    if m.detail:
        for y in (-10, -8.4, 8.2, 9.8):
            m.column(6.5, y, 20.5, .6, 1.1, STEEL, 10)
        for i in range(5):
            m.box(3.2+i*1.3, -21.2, 20.5, 1, .8, .7, leaf("7d4440") if i % 2 else VINE, bottom=False)


def build(m):
    m.box(0, 0, .02, 51.5, 69.5, .1, pavers("a9a69e"), bottom=False)
    campus_wing(m)
    top_floor(m)
    link(m)
    street_wing(m)
