"""Royal Festival Hall, 1951, with the 1963-64 river and Belvedere Road fronts.

+Y faces the river and -Y faces Belvedere Road. The plan follows one
generalized Ordnance Survey shape. Heights are estimates.
"""
from math import cos, pi, sin

from art import ashlar, glass, metal, warm, washed

REAR, FRONT = 31.44, 37.2          # half widths on Belvedere Road and the river
SOUTH, NORTH = -40.92, 39.4
SPAN = [FRONT - 2*FRONT*i/7 for i in range(8)]


def bow(x):
    """The gentle curve of the river front."""
    return NORTH + 1.55*(1 - (x/FRONT)**2)


PLAN = [(-REAR, SOUTH), (REAR, SOUTH)] + [(x, bow(x)) for x in SPAN]

PLACE = dict(
    name="Royal Festival Hall",
    at=[-0.11676157, 51.50580972],
    angle=55.66,
    group="attraction",
    view=[0, 2, 12, 18.25, 58, 152],
    detail=60,
    replace=[PLAN],
    lot=dict(ground=[(-32.5, -42.1), (32.5, -42.1), (38.4, 40.2), (16, 42.1),
                     (-16, 42.1), (-38.4, 40.2)], surface="plaza"),
)

STONE = ashlar("dcd6c8")            # Portland stone
MARBLE = ashlar("b9b4a8")           # weathered Derbyshire fossil marble
SOFFIT = washed("d9d3c5")
WHITE = washed("e9e6de")
KIT = "d3d2cc"                      # painted rooftop plant
GREY = "85878a"
MOSAIC = "71828f"
DECK = "8b8c8b"
PLANT = "9da0a0"
DARK = "3b4044"
COPPER = "a0c39c"                   # verdigris, in bands between the roof joints
BANDS = ["a0c39c", "a5c7a0", "9bbf98", "a2c49f", "9dc19c"]
LIP = "a9cdb8"
PANE = glass("43525d")
LAMP = warm("43525d")               # the same glass by day, lit at night
BAR = metal("c3c7c6")

GRADE, TERRACE = 0, 5.0
SOFFIT_Z = 9.0
ROOF, PARAPET = 23.9, 24.6
HALL = 18.3                         # half of the 120-foot roof girders
HALL_S, HALL_N = -34.0, 24.0


# River front. x falls from left to right as seen from the water.

def face(m, x0, x1, z0, z1, depth, tint):
    """An upright strip between x0 < x1, set back from the curve."""
    m.quad((x1, bow(x1)-depth, z0), (x0, bow(x0)-depth, z0),
           (x0, bow(x0)-depth, z1), (x1, bow(x1)-depth, z1), tint)


def strip(m, z0, z1, depth, tint, half=FRONT):
    xs = [max(-half, min(half, x)) for x in SPAN]
    for a, b in zip(xs, xs[1:]):
        face(m, b, a, z0, z1, depth, tint)


def shelf(m, z, depth, tint, up, half):
    xs = [max(-half, min(half, x)) for x in SPAN]
    for a, b in zip(xs, xs[1:]):
        q = [(a, bow(a), z), (b, bow(b), z), (b, bow(b)-depth, z), (a, bow(a)-depth, z)]
        m.quad(*(q if up else q[::-1]), tint)


def recess(m, z0, z1, depth, back, half=36.6, ceiling=SOFFIT):
    strip(m, z0, z1, depth, back, half)
    shelf(m, z0, depth, STONE, True, half)
    shelf(m, z1, depth, ceiling, False, half)
    for x in (-half, half):
        q = [(x, bow(x), z0), (x, bow(x)-depth, z0), (x, bow(x)-depth, z1), (x, bow(x), z1)]
        m.quad(*(q if x > 0 else q[::-1]), STONE)


def block(m, x0, x1, d0, d1, z0, z1, tint):
    ring = [(x0, bow(x0)-d1), (x1, bow(x1)-d1), (x1, bow(x1)-d0), (x0, bow(x0)-d0)]
    m.prism(ring, z0, z1, tint, cap=False)


def river(m):
    for z0, z1 in ((4.5, TERRACE), (SOFFIT_Z, 10.5), (17.2, 18.9), (23.2, PARAPET)):
        strip(m, z0, z1, 0, STONE)
    for x0, x1 in ((-FRONT, -36.6), (36.6, FRONT)):
        for z0, z1 in ((0, 4.5), (TERRACE, SOFFIT_Z), (10.5, 17.2), (18.9, 23.2)):
            face(m, x0, x1, z0, z1, 0, STONE)

    recess(m, GRADE, 4.5, 2.2, PANE)
    recess(m, TERRACE, SOFFIT_Z, 4.2, PANE)
    recess(m, 10.5, 17.2, .4, PANE, ceiling=STONE)
    recess(m, 18.9, 23.2, 5.2, PANE)

    bay = 73.2/28
    for i in (3, 4, 9, 10, 17, 22):                       # shops and foyer
        x = -36.6 + bay*i
        face(m, x+.12, x+bay-.12, .3, 3.9, 2.14, LAMP)
    for i in (2, 6, 7, 12, 13, 15, 20, 24):
        x = -36.6 + bay*i
        face(m, x+.12, x+bay-.12, 5.3, 8.6, 4.14, LAMP)
    for i, low, high in ((3, 1, 1), (4, 1, 1), (5, 0, 1), (10, 1, 0), (11, 1, 1),
                         (14, 1, 0), (17, 1, 0), (18, 1, 1), (23, 1, 0), (25, 0, 1)):
        x = -36.6 + bay*i
        if low:
            face(m, x+.12, x+bay-.12, 10.7, 12.7, .34, LAMP)
        if high:
            face(m, x+.12, x+bay-.12, 12.9, 16.3, .34, LAMP)
    for i in range(29):
        x = -36.6 + bay*i
        x = max(-36.5, min(36.5, x))
        if m.detail:
            block(m, x-.09, x+.09, .02, .4, 10.5, 17.2, BAR)
        else:
            face(m, x-.09, x+.09, 10.5, 17.2, .3, BAR)
    if m.detail:
        strip(m, 16.45, 17.2, .3, GREY, 36.5)             # louvres above the glass
        for i in range(4, 24):
            x = -36.6 + bay*i
            face(m, x+.09, x+bay-.09, 12.72, 12.88, .28, BAR)
        for i in range(1, 28, 2):
            x = -36.6 + bay*i
            face(m, x-.06, x+.06, TERRACE, SOFFIT_Z, 4.08, BAR)
            face(m, x-.06, x+.06, GRADE, 4.5, 2.08, BAR)
        strip(m, TERRACE, 6.05, .12, glass("8fa5a6"), 36.5)  # balustrade
    for i in range(8):                                    # columns under the overhang
        x = -31.5 + 9*i
        m.column(x, bow(x)-2.4, TERRACE, .5, SOFFIT_Z-TERRACE, WHITE, 10 if m.detail else 6, cap=False)

    # Upper terrace: five open bays between glazed and solid wings.
    for s in (-1, 1):
        a, b = sorted((s*17.7, s*26.2))
        block(m, a, b, .7, 5.1, 18.9, 23.2, PANE)
        c, d = sorted((s*26.2, s*34.2))
        block(m, c, d, 1.4, 5.1, 18.9, 23.2, GREY)
        for i in range(7):
            x = a + (b-a)*i/6
            face(m, x-.06, x+.06, 18.9, 23.2, .62, BAR)
        for i in ((1, 4) if s < 0 else (0, 3)):
            x = a + (b-a)*i/6
            face(m, x+.1, x+(b-a)/6-.1, 19.1, 22.9, .65, LAMP)
    for i in range(6):
        x = -17.5 + 7*i
        m.column(x, bow(x)-1.7, 18.9, .42, 4.3, WHITE, 10 if m.detail else 6, cap=False)
    for i in range(20):
        x = -17.5 + 1.75*i
        if i in (2, 3, 7, 11, 12, 16):
            face(m, x+.08, x+1.67, 19.1, 22.6, 5.12, LAMP)
        if m.detail:
            face(m, x-.05, x+.05, 18.9, 23.2, 5.06, BAR)


# Flat fronts, with real reveals around each opening.

def front(wall, z0, z1, openings, holes=()):
    """Tile a wall around (s0, s1, z0, z1, depth, back) openings."""
    m = wall.model
    cuts = [o[:4] for o in openings] + list(holes)
    levels = sorted({z0, z1, *[c[2] for c in cuts], *[c[3] for c in cuts]})
    for lo, hi in zip(levels, levels[1:]):
        s = 0
        for a, b in sorted((c[0], c[1]) for c in cuts if c[2] <= lo and c[3] >= hi):
            if a > s:
                wall.panel((s+a)/2, lo, a-s, hi-lo, STONE, 0)
            s = b
        if s < wall.length:
            wall.panel((s+wall.length)/2, lo, wall.length-s, hi-lo, STONE, 0)
    p = wall.pt
    for a, b, lo, hi, d, back in openings:
        wall.panel((a+b)/2, lo, b-a, hi-lo, back, -d)
        m.quad(p(a, lo), p(b, lo), p(b, lo, -d), p(a, lo, -d), STONE)
        m.quad(p(a, hi, -d), p(b, hi, -d), p(b, hi), p(a, hi), STONE)
        m.quad(p(a, lo), p(a, lo, -d), p(a, hi, -d), p(a, hi), STONE)
        m.quad(p(b, lo, -d), p(b, lo), p(b, hi), p(b, hi, -d), STONE)


def panes(wall, a, b, lo, hi, depth, n, lit=(), rows=1, always=False):
    """Mullions, transoms and a few occupied bays, (column, row) from below."""
    w, h = (b-a)/n, (hi-lo)/rows
    for i, j in lit:
        wall.panel(a+w*(i+.5), lo+h*j+.1, w-.2, h-.2, LAMP, .05-depth)
    if wall.model.detail or always:
        for i in range(1, n):
            wall.panel(a+w*i, lo, .12, hi-lo, BAR, .1-depth)
    if wall.model.detail:
        for j in range(1, rows):
            wall.panel((a+b)/2, lo+h*j-.06, b-a, .12, BAR, .12-depth)


def east(m):
    """The side toward the Hayward Gallery. s runs from Belvedere Road."""
    w = m.wall(PLAN[1], PLAN[2])
    front(w, 0, PARAPET, [
        (28, 50, .4, 4.2, .5, PANE), (22, 50, 5.2, 12.2, .7, PANE),
        (22, 50, 13.2, 15.4, .7, PANE), (22, 50, 16.6, 18.8, .7, PANE),
        (22, 50, 20.2, 22.2, 1, PANE), (3.5, 7, 10.7, 12, .3, PANE),
        (67, 70.5, 21, 22.2, .3, PANE)], [(0, 10, 0, SOFFIT_Z)])
    panes(w, 28, 50, .4, 4.2, .5, 11, [(2, 0), (3, 0), (7, 0)])
    panes(w, 22, 50, 5.2, 12.2, .7, 14, [(1, 0), (2, 0), (2, 1), (5, 1), (6, 1), (6, 2), (9, 0),
                                         (10, 0), (10, 1), (12, 2)], 3, True)
    panes(w, 22, 50, 13.2, 15.4, .7, 18, [(3, 0), (4, 0), (5, 0), (11, 0), (15, 0)], always=True)
    panes(w, 22, 50, 16.6, 18.8, .7, 18, [(8, 0), (16, 0)], always=True)
    panes(w, 22, 50, 20.2, 22.2, 1, 16, [(1, 0), (2, 0), (6, 0), (13, 0)])
    for s in (29, 36, 43):                                # thick piers of the top gallery
        w.panel(s, 20.2, 1.5, 2, GREY, -.8)
    for s in (55, 62, 69):                                # the mosaic escape stairs
        w.panel(s, 0, 3.6, 4.4, MOSAIC, .06)
        if m.detail:
            w.panel(s, .1, 1.5, 2.3, DARK, .1)


def west(m):
    """The side toward Hungerford Bridge. s runs from the river."""
    w = m.wall(PLAN[-1], PLAN[0])
    end = w.length
    front(w, 0, PARAPET, [
        (27, 57, .4, 4.2, .5, PANE), (27, 57, TERRACE, 12, 2.6, PANE),
        (27, 57, 13.2, 18.8, .5, PANE), (27, 57, 20.4, 22.4, 1, PANE),
        (8.5, 12.5, 21, 22.3, .3, PANE)], [(end-10, end, 0, SOFFIT_Z)])
    panes(w, 27, 57, .4, 4.2, .5, 12, [(1, 0), (5, 0), (6, 0), (10, 0)])
    panes(w, 27, 57, TERRACE, 12, 2.6, 15, [(1, 0), (3, 1), (4, 1), (4, 0), (8, 0), (9, 0),
                                             (11, 1), (13, 0)], 2)
    panes(w, 27, 57, 13.2, 18.8, .5, 20, [(2, 0), (3, 0), (3, 1), (8, 1), (12, 0), (13, 0), (17, 1)],
          2, True)
    panes(w, 27, 57, 20.4, 22.4, 1, 16, [(4, 0), (5, 0), (11, 0)])
    for i in range(6):
        m.column(*w.xy(27.8+5.68*i, -1), TERRACE, .45, 7, WHITE, 10 if m.detail else 6, cap=False)


def belvedere(m):
    w = m.wall(PLAN[0], PLAN[1])
    front(w, SOFFIT_Z, PARAPET, [(2, 60.6, 18.6, 20.5, 1, PANE)])
    panes(w, 2, 60.6, 18.6, 20.5, 1, 44, [(3, 0), (4, 0), (11, 0), (19, 0), (20, 0), (21, 0),
                                           (30, 0), (38, 0)], always=True)
    # The road front hangs over ten tall columns and a set-back glass wall.
    k = (FRONT-REAR)/(NORTH-SOUTH)
    back = SOUTH + 10*cos(.0716)
    half = REAR + k*(back-SOUTH)
    m.quad((-half, back, SOFFIT_Z), (half, back, SOFFIT_Z), (REAR, SOUTH, SOFFIT_Z),
           (-REAR, SOUTH, SOFFIT_Z), SOFFIT)
    g = m.wall((-half, back), (half, back))
    g.panel(half, 0, 2*half, SOFFIT_Z, PANE, 0)
    panes(g, 0, 2*half, 0, SOFFIT_Z, 0, 22, [(9, 0), (10, 0), (10, 1), (14, 0), (15, 1), (18, 0)], 2)
    m.box(-20.5, back-2.3, 0, 19, 4.6, 4.3, MOSAIC, top=DECK, bottom=False)
    if m.detail:
        o = m.wall((-30, back-4.6), (-11, back-4.6))
        for i in range(6):
            o.panel(2+3*i, 1.3, 2.1, 1.6, LAMP if i in (1, 4) else PANE, .05)
    for i in range(10):
        m.column(-28.6+57.2*i/9, SOUTH+2.1, 0, .55, SOFFIT_Z, WHITE, 12 if m.detail else 7, cap=False)


# The copper-roofed auditorium, "the egg", rising out of the flat roof.

STATIONS = [(HALL_S, 26.7), (-6, 28.3), (HALL_N, 29.0)]
RISE = 4.2


def arc(z, half=HALL, n=14):
    """A shallow curve across the hall, from +x to -x."""
    return [(half*cos(pi*i/n), z + RISE*(1-cos(pi*i/n)**2)) for i in range(n+1)]


def egg(m):
    for (y0, a), (y1, b) in zip(STATIONS, STATIONS[1:]):
        for s in (-1, 1):
            q = [(s*HALL, y0, ROOF), (s*HALL, y1, ROOF), (s*HALL, y1, b), (s*HALL, y0, a)]
            m.quad(*(q if s > 0 else q[::-1]), MARBLE)
    ends = [(HALL_S, STATIONS[0][1]), (HALL_N, STATIONS[-1][1])]
    for y, z in ends:
        pts = arc(z)
        for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
            q = [(x0, y, ROOF), (x1, y, ROOF), (x1, y, z1), (x0, y, z0)]
            m.quad(*(q if y > 0 else q[::-1]), MARBLE)
    # A thin roof, oversailing the walls on every side.
    eave, lip = HALL+.45, .5
    rows = [(HALL_S-.5, STATIONS[0][1])] + STATIONS[1:-1] + [(HALL_N+.6, STATIONS[-1][1])]
    curves = [(y, arc(z+lip, eave)) for y, z in rows]
    if m.detail:                    # joints run across the hall, from eave to eave
        fine = []
        for (y0, p), (y1, q) in zip(curves, curves[1:]):
            fine += [(y0+(y1-y0)*k/8, [(x, z+(w-z)*k/8) for (x, z), (_, w) in zip(p, q)]) for k in range(8)]
        fine.append(curves[-1])
    else:
        fine = curves
    for k, ((y0, p), (y1, q)) in enumerate(zip(fine, fine[1:])):
        tint = BANDS[k*3 % 5] if m.detail else COPPER
        for i in range(len(p)-1):
            m.quad((p[i][0], y0, p[i][1]), (q[i][0], y1, q[i][1]),
                   (q[i+1][0], y1, q[i+1][1]), (p[i+1][0], y0, p[i+1][1]), tint)
    for (y0, p), (y1, q) in zip(curves, curves[1:]):
        for i, s in ((0, 1), (-1, -1)):
            e = [(s*eave, y0, p[i][1]-lip), (s*eave, y1, q[i][1]-lip),
                 (s*eave, y1, q[i][1]), (s*eave, y0, p[i][1])]
            m.quad(*(e if s > 0 else e[::-1]), LIP)
    for (y, p), s in ((curves[0], -1), (curves[-1], 1)):
        for (x0, z0), (x1, z1) in zip(p, p[1:]):
            e = [(x0, y, z0-lip), (x1, y, z1-lip), (x1, y, z1), (x0, y, z0)]
            m.quad(*(e if s > 0 else e[::-1]), LIP)
    m.box(0, HALL_N+.55, ROOF, 2*HALL-.4, 1.1, 1.25, DARK, bottom=False)


def roof(m):
    inner = [(x*.984, y*.985) for x, y in PLAN]
    m.cap(PLAN, PARAPET, STONE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, STONE)
    m.cap(inner, ROOF, DECK)

    def slab(x, y, w, d, h, tint=PLANT, top=DECK):
        m.box(x, y, ROOF, w, d, h, tint, top=top, bottom=False)

    for s in (-1, 1):
        slab(s*30.8, 30.6, 6.6, 6, 2.1)                    # corner plant rooms
        slab(s*22.4, -28, 6.4, 8, 2.2)
        slab(s*28.6, -10, 3.4, 26, .8)
        slab(s*24.2, 6.5, 8.6, 8, 1.7)
        m.box(s*25.2, 14.4, ROOF, 12.6, .5, 2.1, "aaa69c", -s*.127, bottom=False)
        # Ventilation drums stand in dark wells beside the hall.
        n = 18 if m.detail else 10
        m.box(s*22.4, -10, ROOF, 6.2, 9.4, .06, DARK, bottom=False)
        m.column(s*22.4, -10, ROOF, 2.1, 4.4, KIT, n, cap=DARK)
        slab(s*22.2, 19.6, 3.2, 2.2, 1.5, KIT, KIT)
        if m.detail:
            m.edge([(s*22.4+2.1*cos(pi*i/9), -10+2.1*sin(pi*i/9)) for i in range(18)],
                   ROOF+4.45, .14, KIT, 4)
            m.column(s*22.4, -10, ROOF+4.42, .5, .35, PLANT, 8)
            for dx in (-.75, .75):
                m.column(s*22.2+dx, 19.6, ROOF+1.5, .55, .18, DARK, 10)
            slab(s*28.8, 5, 1.8, 1.8, 2.2, KIT)
            slab(s*26.6, 23.5, 4, 1.4, .9, KIT)
            slab(s*28.4, -34.5, 3.4, 4, 1.1)
            slab(s*21.6, -20.5, 4, 1.6, 1.3)
    if m.detail:
        for x, y in ((-12, 32), (-5, 33.5), (4, 33.5), (12, 32)):
            slab(x, y, 1.5, 1.5, .35, PLANT)


def build(m):
    river(m)
    east(m)
    west(m)
    belvedere(m)
    egg(m)
    roof(m)
