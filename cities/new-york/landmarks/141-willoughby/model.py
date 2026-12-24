"""A glass wedge tied by champagne metal bands, each group taller than the last."""
from art import clear_glass, curtain, glass, metal, pavers, warm

PLACE = dict(name="141 Willoughby", at=[-73.9831058, 40.6923906], angle=-2.38,
             group="tower", order=210, detail=84, view=[2, 0, 55, 17.75, 56, -50],
             anchor=[-4, -3, 111.5], replace=[[0, 0, 12, 12]])

# City footprint, counterclockwise from Gold and Willoughby streets.
SITE = [(-14.97, -25.74), (22.95, -25.53), (22.59, -16.73), (.14, 34.71), (-14.93, 34.59)]
# The shaft keeps seven of the twelve Willoughby bays. Its avenue face runs
# north until it meets the long diagonal side of the site.
EAST, CROSS = 7.15, 18.65
SHAFT = [SITE[0], (EAST, -25.62), (EAST, CROSS), SITE[3], SITE[4]]
CROWN = [SITE[0], (EAST, -25.62), (EAST, CROSS), (-14.94, CROSS)]

LOBBY, BASE_STOREY, STOREY = 9.8, 5.0, 4.2
TERRACE = LOBBY + 7*BASE_STOREY
SHOULDER = TERRACE + 10*STOREY
ROOF = SHOULDER + 5*STOREY
TOP = ROOF + 1.9
BAND = 1.15

SKIN = curtain("4a7a9e")
SPANDREL = glass("38627f")
BRONZE = metal("d2b48c")
LEDGE = metal("a98a65")
FIN = metal("e0c7a2")
SHADE = metal("59636a")
PLANT = metal("9ea5a7")
MEMBRANE = "c1c3c1"


def post(w, s, z, width, depth, height, paint):
    """A fin with hidden ends left out."""
    w.model.box(*w.xy(s, depth/2), z, width, depth, height, paint, w.angle,
                top=False, bottom=False)


def groups(start, storey, counts):
    for n in counts:
        yield start, start+n*storey, n
        start += n*storey


def dress(m, ring, start, storey, counts, skip=(), crown=0):
    """Paired panes beside an opaque metal strip, tied by a band per group."""
    top = start+sum(counts)*storey
    for i, w in enumerate(m.walls(ring)):
        if i in skip:
            continue
        n = max(1, round(w.length/3.16))
        step = w.length/n
        for low, high, floors in groups(start, storey, counts):
            head = high-BAND
            w.panel(w.length/2, head, w.length, BAND, BRONZE, .10)
            w.box(w.length/2, high-.14, w.length+.2, .3, .14, LEDGE, .15)
            for j in range(n):
                w.panel(step*j+.36, low, .58, head-low, BRONZE, .085)
            if m.detail:
                for k in range(1, floors):
                    w.panel(w.length/2, low+k*storey-.8, w.length, .8, SPANDREL, .045)
        if crown:
            w.panel(w.length/2, top, w.length, crown, BRONZE, .10)
            w.box(w.length/2, top+crown-.16, w.length+.24, .34, .16, FIN, .13)
        if m.detail:
            for j in range(n):
                post(w, step*j+.04, start, .1, .29, top+crown-start, FIN)
                post(w, step*j+2.02, start, .075, .2, top-start, LEDGE)


def rim(m, ring, z, top, inner):
    """An open parapet with a visible inside face."""
    m.sides(ring, ROOF, ring, top, BRONZE)
    m.sides(inner[::-1], z, inner[::-1], top, PLANT)
    m.cap(ring, top, BRONZE, holes=[inner])


def street(m):
    m.prism(SITE, -3, LOBBY, curtain("3b5361"), pavers("bdbab2"))
    for i, w in enumerate(m.walls(SITE)):
        c = w.length/2
        w.panel(c, -3, w.length, 3.45, "85817a", .06)
        w.panel(c, LOBBY-1.55, w.length, 1.55, BRONZE, .16)
        w.box(c, LOBBY-.16, w.length+.3, .42, .16, LEDGE, .2)
        n = max(2, round(w.length/4.75))
        step = w.length/n
        for j in range(n+1):
            s = min(max(step*j, .2), w.length-.2)
            w.panel(s, .45, .4, LOBBY-2, BRONZE, .15)
            if m.detail:
                post(w, s, .45, .16, .36, LOBBY-2, FIN)
                if j < n:
                    w.panel(step*(j+.5), .45, .1, LOBBY-2, LEDGE, .11)
        if m.detail:
            w.panel(c, 5.05, w.length, .5, SPANDREL, .07)
            w.panel(c, 3.15, w.length, .1, LEDGE, .09)
    # Willoughby Street entrance, a metal portal around a tall glass lobby.
    w = m.wall(SITE[0], SITE[1])
    s = 14.2
    w.panel(s, .25, 9.8, 7.8, glass("40525a"), .19)
    for k in (0, 2, 3):
        w.panel(s-3.3+2.2*k, 4.65, 2.05, 2.9, warm("8c7657"), .23)
    for side in (-1, 1):
        w.box(s+side*5.15, 0, .75, .7, 8.4, BRONZE, .35)
    w.box(s, 3.75, 12.2, 2.5, .55, BRONZE, 1.45)
    w.panel(s, .3, 5.6, 2.8, warm("947d5c"), .24)
    m.light(*w.xy(s, 1.8), 3.5, 7, "ffd09a")
    if m.detail:
        for k in range(5):
            w.panel(s-4.4+2.2*k, .3, .12, 7.6, SHADE, .26)
        for k in range(4):
            w.panel(s-2.8+5.6*k/3, .3, .1, 2.8, LEDGE, .28)
    # Secondary lobby door on Gold Street.
    w = m.wall(SITE[4], SITE[0])
    w.box(39, 3.6, 6.4, 1.8, .42, BRONZE, 1.05)
    w.panel(39, .3, 4.4, 2.8, warm("8c7657"), .18)
    m.light(*w.xy(39, 1.4), 3.3, 5, "ffd09a")


def terrace(m):
    """Tenth-floor garden between the shaft and Flatbush Avenue."""
    z = TERRACE
    wood = "a9744c"
    path = [(EAST+.2, -25.4), (22.7, -25.3), (22.35, -16.8), (7.5, 17.6)]
    if m.detail:
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, z+.05, w.length, 1.15, clear_glass("c5dce2"), 0)
            m.beam((*a, z+1.2), (*b, z+1.2), .035, LEDGE, 4)
    # Timber canopy by Willoughby Street.
    m.box(14, -21, z+2.95, 10.2, 5, .16, LEDGE)
    m.box(14, -21, z+.02, 10.2, 5, .1, wood, bottom=False)
    m.box(13.6, -13.4, z+.02, 9, 4.6, .12, wood, bottom=False)
    if m.detail:
        for x in (9.2, 14, 18.8):
            for y in (-23.2, -18.8):
                m.box(x, y, z, .2, .2, 2.95, LEDGE, top=False, bottom=False)
        for k in range(12):
            m.box(9.3+.855*k, -21, z+3.11, .22, 5.3, .16, wood, bottom=False)
        for k in range(3):
            m.box(11.1+2.5*k, -13.4, z+.8, 1.5, 1.5, .1, "e8e4da")
            m.box(11.1+2.5*k, -13.4, z+.14, .3, .3, .66, SHADE, top=False, bottom=False)
        w = m.wall((21.6, -17.4), (13.2, 1.8))
        for k in range(6):
            w.box(2+3*k, z, .85, .85, .5, "e7e3d9", -.9)
        m.light(14, -21, z+2.8, 6, "ffca8a")
        m.light(12, -9, z+1, 5, "ffca8a")
    for x, y, a in ((13, -9.4, 8), (12.2, -7.5, 6.4)):
        m.box(x, y, z, a, .95, .62, "8d8c80", top="6f8558", bottom=False)
    m.box(7.95, -8, z, .8, 13, .62, "8d8c80", top="6f8558", bottom=False)
    for x, y, h in ((9.6, -9.4, 3.8), (15.9, -9.3, 3.4), (20.9, -23.9, 3.2), (17, -5, 3)):
        m.tree(x, y, z+.4, h, "birch")


def tower_top(m):
    inner = [(-14.4, -25.1), (EAST-.55, -25), (EAST-.55, CROSS-.55), (-14.38, CROSS-.55)]
    deck = ROOF-1.8
    m.cap(inner, deck, MEMBRANE)
    rim(m, CROWN, deck, TOP, inner)
    # Raised western service deck, eastern equipment well.
    m.box(-7.7, -4, deck, 8, 32, 2.5, PLANT, top="b3b8b8", bottom=False)
    m.box(2, 11.5, deck, 7, 9, 1.7, PLANT, top="b8b3a5", bottom=False)
    m.box(-6.4, 13.6, deck, 9.6, 1.5, 3.1, metal("d2d6d6"), bottom=False)
    for y in (-7.2, -11.2):
        m.box(2.1, y, deck, 6.5, 3.8, 2.7, metal("c1c8c9"), top="b7bebf", bottom=False)
        m.column(2.1, y, deck+2.7, 1.55, .35, SHADE, 14 if m.detail else 8, cap="4b555a")
    for x, y in ((1.3, -16.6), (3.4, -21.5)):
        m.column(x, y, deck, 2.25, 2.9, metal("c9cecd"), 18 if m.detail else 10, cap="d8dbd8")
    m.box(-11.7, -22.7, deck, 4, 3.6, 1.6, PLANT, top="c0c2bf", bottom=False)
    if m.detail:
        m.box(2, 1, deck, 7, 8, 1.15, SHADE, top="4e5c68", bottom=False)
        for k in range(5):
            m.box(-1+1.5*k, 1, deck+1.15, .12, 8, .12, PLANT, bottom=False)
        for k in range(3):
            m.box(2, -1.5+2.5*k, deck+1.15, 7, .12, .13, PLANT, bottom=False)
        for y in (-7.2, -11.2):
            m.box(2.1, y, deck+3.05, 2.6, .28, .1, "d5dad9", .7, bottom=False)
            m.box(2.1, y, deck+3.05, 2.6, .28, .12, "d5dad9", 2.27, bottom=False)
            m.column(2.1, y, deck+3.05, .4, .25, "d5dad9", 8)
        for x, y, w, d, h in ((-9.6, 7.4, 1.4, 1.4, 1), (-9.6, 3.6, 2.4, 1.3, 1.2),
                              (-9.8, -2, 1.2, 2.2, 1.4), (-6.2, -2, 1.5, 2.4, 1.4),
                              (-10, -7, 1.4, 1.4, .8), (-7.4, -7.6, 1.3, 2.4, 1.1),
                              (-10, -14.6, 1.5, 1.5, .9), (-5.6, -14.8, 1, 2.2, 1),
                              (-6.6, 9.3, 2.6, 1.8, 1.7)):
            m.box(x, y, deck+2.5, w, d, h, metal("cbd0cf"), top="dce0de", bottom=False)
        m.box(-6.2, -22.6, deck, 2.2, 2.2, 1.7, metal("cbd0cf"), bottom=False)


def build(m):
    street(m)
    m.prism(SITE, LOBBY, TERRACE, SKIN, pavers("bdbab2"))
    dress(m, SITE, LOBBY, BASE_STOREY, (1, 2, 2, 2))
    m.prism(SHAFT, TERRACE, SHOULDER, SKIN, MEMBRANE)
    dress(m, SHAFT, TERRACE, STOREY, (3, 3, 4))
    m.sides(CROWN, SHOULDER, CROWN, ROOF-1.8, SKIN)
    m.sides(CROWN, ROOF-1.8, CROWN, ROOF, SPANDREL)
    dress(m, CROWN, SHOULDER, STOREY, (5,), crown=TOP-ROOF)
    # Low parapet around the plain northern roof.
    for a, b in ((SHAFT[2], SHAFT[3]), (SHAFT[3], SHAFT[4]), (SHAFT[4], CROWN[3])):
        w = m.wall(a, b)
        w.box(w.length/2, SHOULDER, w.length, .3, .75, BRONZE, -.12)
    # The avenue facade breaks at a dark vertical joint under the shaft corner.
    w = m.wall(SITE[2], SITE[3])
    s = .688*w.length
    w.panel(s, LOBBY, .62, TERRACE-LOBBY-BAND, SHADE, .3)
    terrace(m)
    tower_top(m)
