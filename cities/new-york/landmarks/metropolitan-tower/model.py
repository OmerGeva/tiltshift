"""A black glass blade on a stepped office base, with its sharp end on 57th Street."""
from random import Random
from art import glass, lit, metal, warm, window
from details import planter

PLACE = dict(name="Metropolitan Tower", at=[-73.97921807, 40.76480757], angle=-29.160,
             group="tower", order=168, detail=84, view=[-2, -4, 118, 17.35, 56, -62],
             anchor=[-5, -8, 215.2], replace=[[-1.68, -0.76, 9, 9]])

# Survey roof planes, moved 0.6 m west and 0.75 m north onto the current footprint.
LEDGE, PODIUM, SHOULDER, ROOF = 45.5, 62.8, 73, 215.2
TIP = [(-12.93, 18.17), (-15.1, 18.17)]
PORCH = [(-9.7, 17), (-11.96, 17)]
SOUTH = [(-15.1, -21.09), (15.1, -21.09)]
EAST = SOUTH + [(15.1, -9.58), (10.24, -9.58)]
BASE = EAST + [(10.24, 21.09), (-9.7, 21.09)] + PORCH + TIP
MIDDLE = EAST + [(10.24, 18.17), (-9.7, 18.17)] + PORCH + TIP
CORNER = SOUTH + [(15.1, -14.78), (14.42, -14.78)] + TIP
BLADE = [(-15.1, -21.09), (4.13, -21.09), (4.13, -20.43), (9.97, -20.43),
         (9.97, -14.78), (14.42, -14.78)] + TIP
WELL = [(7.05, -15.5), (7.05, -12.03), (-12.47, -12.03), (-12.47, -16.65),
        (-10.63, -18.81), (-4.11, -18.81), (-1.39, -17.11), (5.43, -17.12)]

BLACK, CHROME, STONE = metal("20262e"), metal("a9b2b8"), "24272b"
DECK, TILE = "b5afa4", "bd9f89"


def skin(m, ring, z, top, floors, tint, line, seed, share, cap):
    """Flush panes, two to a storey. The same rooms are lit at both scales."""
    rng = Random(seed)
    m.prism(ring, z, top, glass(tint), cap)
    h = (top-z)/floors
    for w in m.walls(ring):
        if w.length < 1:
            continue
        n = max(1, round(w.length/2.74))
        step = w.length/n
        for j in range(floors):
            for i in range(n):
                if rng.random() < share:
                    pane = (warm if rng.random() < .6 else window)(rng.choice(("566573", "4c5a68")))
                    w.panel((i+.5)*step, z+j*h+.12, step-.14, h*.5-.18, pane, .05)
        if not m.detail:
            continue
        for j in range(1, floors*2):
            w.panel(w.length/2, z+j*h/2-.045, w.length, .09, line, .07)
        for i in range(n+1):
            w.panel(.06+(w.length-.12)*i/n, z, .12, top-z, line, .08)


def shopfront(m, w, n, seed):
    """Tall clear panes below a transom, framed in polished metal."""
    step = w.length/n
    for i in range(n):
        s = (i+.5)*step
        w.panel(s, .45, step-.2, 3.35, warm("5d6b73") if (i+seed) % 3 else glass("2c363f"), .06)
        w.panel(s, 4.0, step-.2, 1.5, glass("222b34"), .06)
    for z in (3.8, 5.55):
        w.panel(w.length/2, z, w.length, .2, CHROME, .12)
    if m.detail:
        for i in range(n+1):
            w.panel(.08+(w.length-.16)*i/n, 0, .16, 5.6, CHROME, .13)


def street(m):
    walls = m.walls(BASE)
    front, south = walls[4], walls[0]
    shopfront(m, front, 7, 0)
    shopfront(m, south, 11, 1)
    # A folded black canopy marks the offices at the east end of 57th Street.
    a, b, c = (front.pt(s, z, d) for s, z, d in ((.2, 4.1, 2.7), (2.6, 5.5, 2.7), (5, 4.1, 2.7)))
    p, q, r = (front.pt(s, z, .1) for s, z in ((.2, 4.1), (2.6, 5.5), (5, 4.1)))
    m.quad(a, b, q, p, BLACK)
    m.quad(b, c, r, q, BLACK)
    m.quad(p, q, b, a, BLACK)
    m.quad(q, r, c, b, BLACK)
    if m.detail:
        m.rail([a, b, c], .06, lit("fff1dc"), 4)
        front.box(4.7, .2, .4, .3, 3.8, lit("ffeed8"), .3)
    # The residents' canopy fills the open corner under the blade.
    m.box(-12.3, 20.35, 3.7, 4.3, 4.1, .3, BLACK)
    m.light(-12.3, 19.8, 3.5, 4, "ffd3a0")
    if m.detail:
        for x in (-14.2, -10.4):
            m.box(x, 22.1, -.5, .2, .2, 4.2, BLACK)
    w = walls[6]
    w.panel(w.length/2, .2, w.length-.3, 3.3, warm("73675a"), .06)


def terrace(m):
    m.prism([(5.19, -3.66), (5.19, 14.34), (-9.75, 14.34)], PODIUM, 66.3, BLACK, "777d80")
    m.box(1.1, 9.8, 66.3, 2, 3.8, 1.7, "aeb3b2")
    if m.detail:
        for x, y in ((9.2, 16.9), (9.2, 11.4), (9.2, 5.8), (9.2, .3), (9.2, -5.2), (3, 17), (-4, 17)):
            planter(m, x, y, PODIUM, .62, "8c7a6c", "5d7f49")


def roof(m):
    """An open well with two cooling units, a stair and a wedge-shaped screen."""
    m.cap(BLADE, ROOF, DECK, [WELL[::-1]])
    m.sides(WELL[::-1], 212.4, WELL[::-1], ROOF, "777a7a")
    m.cap(WELL, 212.4, "5d6265")
    for x, width in ((-7.25, 7.3), (1.5, 7.6)):
        m.box(x, -14.8, 212.4, width, 3.1, 4.6, "7d868b", top="59636a")
        if m.detail:
            for i in range(1, 7):
                m.box(x-width/2+i*width/7, -14.8, 217, .12, 3, .12, "a5adb0")
    stair = [(-11.03, -10.66), (-2.48, -10.66), (-2.48, -8.08), (-9.73, -8.08),
             (-9.73, -6.84), (-11.03, -6.84)]
    m.prism(stair, ROOF, 218.8, "8d8f8d", "a7a69f")
    m.prism([(-11.03, -6.5), (-3.3, -6.5), (-9.2, .6), (-11.03, .6)], ROOF, 216.9, "7b7f80", "656b6e")
    if m.detail:
        for w in m.walls(BLADE):
            w.box(w.length/2, ROOF, w.length, .3, .5, "8b9092", -.17)
        m.box(-6.6, 4.4, ROOF, 1.3, 3.2, 2.3, "d5d4cc", .69)
        m.beam((-6.6, 4.4, 217.6), (-3.2, 3.9, 218.2), .16, "b9bcb8", 4)


def plaza(m):
    """Brick planters either side of the city's mapped walkway on 56th Street."""
    for x, y in ((-4.5, -27), (7.6, -27), (-4.5, -33.5), (7.6, -33.5)):
        m.box(x, y, -.6, 2.6, 2.6, 1.5, "96604c", top="5d7f49")
    m.box(13.6, -30, -.6, 1.6, 14.5, 1.5, "96604c", top="5d7f49")
    m.tree(11, -24.6, .5, 7.5)


def build(m):
    m.prism(BASE, -3.4, 5.8, STONE, cap=False)
    street(m)
    skin(m, BASE, 5.8, LEDGE, 10, "2b3641", metal("757e85"), 57, .11, "8a8d8c")
    skin(m, MIDDLE, LEDGE, PODIUM, 4, "2b3641", metal("757e85"), 58, .09, TILE)
    skin(m, CORNER, PODIUM, SHOULDER, 3, "41515f", metal("8b98a2"), 59, 0, TILE)
    skin(m, BLADE, SHOULDER, ROOF, 48, "4c5e70", metal("93a0aa"), 60, .11, False)
    # Dark louvres ring the mechanical storey, except on the long diagonal.
    for i, w in enumerate(m.walls(CORNER)):
        if w.length > 2 and i != 3:
            w.panel(w.length/2, 69.2, w.length, 1.5, "101418", .1)
    terrace(m)
    roof(m)
    plaza(m)
