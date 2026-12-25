"""Delta Hotels Toronto, the hotel tower of Southcore Financial Centre."""
from math import hypot
from art import clear_glass, glass, metal, pavers, turf, warm, washed, window

PLACE = dict(name="Delta Hotels Toronto", at=[-79.38383759, 43.64305896],
             group="attraction", angle=16.25, view=[-1, -10, 74, 17.3, 58, 38],
             detail=65, replace=[[-18.15, -48.55, 15.6, 22.2]],
             lot=dict(ground=[-21.9, -49.6, 16.6, 26], surface="plaza"))

SKIN = glass("64869f")
CROWN = glass("6b8599")
SPANDREL = glass("4a677f")
BLIND = glass("9dbacb")
SEAM = metal("7f9bb0")
WHITE = "dce6ec"
ZIP = glass("1c2733")
LOUVRE = metal("8595a3")
STONE = "34353a"
STONE_EDGE = "45464c"
DARK = glass("26343d")
PODIUM_GLASS = glass("6f9099")
STEEL = metal("9ba6ac")
DECK = "a9aaa6"
ROOMS = [window("a3947c"), window("b0a48e"), window("96876f")]

PODIUM = 17.0
FLOOR = 3.1
FLOORS = 42
SHAFT = PODIUM+FLOOR*FLOORS
NORTH, SOUTH = 152.6, 160.0


def noise(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+97))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n*2654435761 & 0xffffffff)/2**32


def mix(a, b, t):
    return a+(b-a)*t


def north_ring(z=0):
    return [(-15.03, 7.4), (12.66, 7.35), (12.65, 15.9), (-15.03, 15.95)]


def south_ring(z):
    """The west edge leans into the recess at mid height, then opens again."""
    t = (z-PODIUM)/(SOUTH-PODIUM)
    lean = mix(2.4, 4.6, (z-PODIUM)/93) if z < 110 else mix(4.6, 1.2, (z-110)/50)
    return [(mix(-14.24, -13.56, t), mix(-11.68, -11.15, t)),
            (-1.23, mix(-14.54, -13.91, t)),
            (mix(11.68, 11.09, t), mix(-11.74, -11.25, t)),
            (11.85, 2.0), (mix(-14.19, -14.51, t), lean)]


class Face:
    """One bay grid on a possibly leaning side of a volume."""

    def __init__(self, m, ring, i, bays, seed):
        self.m, self.ring, self.i, self.bays, self.seed = m, ring, i, bays, seed

    def pt(self, u, z, out):
        r = self.ring(z)
        a, b = r[self.i], r[(self.i+1) % len(r)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        return (a[0]+dx*u+out*dy/n, a[1]+dy*u-out*dx/n, z)

    def panel(self, u, v, z, top, tint, out=.09):
        self.m.quad(self.pt(u, z, out), self.pt(v, z, out),
                    self.pt(v, top, out), self.pt(u, top, out), tint)

    def bay(self, i, z, h, tint, out=.14, n=1):
        g = .06/self.bays
        self.panel(i/self.bays+g, (i+n)/self.bays-g, z, z+h, tint, out)


def tower_face(m, f, pattern):
    n = f.bays
    for k in range(FLOORS):
        z = PODIUM+k*FLOOR
        f.panel(0, 1, z, z+.78, SPANDREL)
        # Drawn blinds make the pale, broken rows seen by day.
        i = 0
        while k > 7 and i < n:
            run = 1+int(noise(f.seed, k, i, 3)*3)
            run = min(run, n-i)
            if noise(f.seed, k, i, 5) < (.5 if m.detail else .3):
                f.bay(i, z+.82, 2.1, BLIND, .12, run)
            i += run
        for i in range(n):
            if noise(f.seed, k, i, 11) < .062:
                f.bay(i, z+.86, 2.0, ROOMS[int(noise(f.seed, k, i, 13)*3)], .19)
            if pattern == "scatter" and noise(f.seed, k, i, 17) < .15:
                f.bay(i, z+.02, .8, WHITE, .16)
    if m.detail:
        for i in range(n+1):
            u = i/n
            w = .055/n
            f.panel(max(0, u-w), min(1, u+w), PODIUM, SHAFT, SEAM, .22)


def north_stripes(m, f):
    """White spandrels on alternate floors, broken in changing places."""
    n = f.bays
    for k in range(3, FLOORS-1, 2):
        if 23 <= k <= 27:
            continue
        z = PODIUM+k*FLOOR
        a = 4+int(noise(k, 71)*3)
        b = 10+int(noise(k, 73)*3)
        for i, j in ((3, a), (a+.5, b), (b+.5, 15)):
            f.panel(i/n, j/n, z+.02, z+.8, WHITE, .2)
    lo, hi = PODIUM+23*FLOOR, PODIUM+27*FLOOR+.6
    for u, v, z, top in ((3, 15, lo, lo+.42), (3, 15, hi-.42, hi),
                         (3, 3.28, lo, hi), (14.72, 15, lo, hi)):
        f.panel(u/n, v/n, z, top, WHITE, .3)


def crown(m, ring, deck, top, tint):
    """Glass carried above the roof, with a real inner face and thickness."""
    outer = ring(top)
    cx = sum(x for x, _ in outer)/len(outer)
    cy = sum(y for _, y in outer)/len(outer)
    inner = [(x+(.55 if x < cx else -.55), y+(.55 if y < cy else -.55)) for x, y in outer]
    m.sides(ring(SHAFT), SHAFT, outer, top, tint)
    m.cap(outer, top, "d7dde0", [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, "c3cbd0")
    m.cap(inner, deck, DECK)


def tower(m):
    # The dark slot is a slightly recessed core between the two glass volumes.
    slot = [(-14.0, 1.0), (11.55, 1.0), (11.55, 7.6), (-14.0, 7.6)]
    m.prism(slot, PODIUM, 150.9, ZIP, DECK)
    m.sides(north_ring(), PODIUM, north_ring(), SHAFT, SKIN)
    crown(m, north_ring, 151.2, NORTH, CROWN)
    levels = [PODIUM, 48, 79, 110, 129, SHAFT]
    for z, top in zip(levels, levels[1:]):
        m.sides(south_ring(z), z, south_ring(top), top, SKIN)
    crown(m, south_ring, 154.2, SOUTH, CROWN)

    faces = [Face(m, north_ring, 3, 6, 1), Face(m, south_ring, 4, 9, 2),
             Face(m, south_ring, 0, 9, 3), Face(m, south_ring, 1, 9, 4),
             Face(m, south_ring, 2, 9, 5), Face(m, north_ring, 1, 6, 6),
             Face(m, north_ring, 2, 18, 7)]
    for f, pattern in zip(faces, ("", "scatter", "scatter", "scatter", "scatter", "", "")):
        tower_face(m, f, pattern)
    north_stripes(m, faces[-1])

    # Horizontal louvre blades up both slots.
    step = 1 if m.detail else 2
    for k in range(8*2, FLOORS*2-3, step):
        z = PODIUM+k*FLOOR/2
        edge = south_ring(z)[4][1]
        m.quad((-14.08, 7.38, z), (-14.08, edge-.1, z), (-14.08, edge-.1, z+.36), (-14.08, 7.38, z+.36), LOUVRE)
        m.quad((11.63, 2.0, z), (11.63, 7.34, z), (11.63, 7.34, z+.36), (11.63, 2.0, z+.36), LOUVRE)

    # Roof plant: large casings stay in both versions.
    m.box(-1.2, -5.0, 154.2, 13.5, 5.2, 3.0, "c9cecf", bottom=False)
    m.box(4.0, -.8, 154.2, 7.0, 2.4, 2.3, "aeb6b9", bottom=False)
    m.box(4.2, 10.2, 151.2, 4.4, 3.2, 2.0, "c5cbcc", bottom=False)
    m.box(-2.0, 12.0, 151.2, 3.2, 2.4, 1.3, "b1b8ba", bottom=False)
    if m.detail:
        for x in (-6.2, -3.2, -.2, 2.8):
            m.column(x, -5, 157.2, 1.0, .35, "6f787c", 10)
        m.box(8.7, 9.6, 151.2, 5.0, .9, .8, "d3d8d9", bottom=False)
        for x in (-12.5, -10.2, -7.9, 10.6):
            m.column(x, 14.0, 151.2, .28, 1.0, "8f989b", 6)
        m.rail([(-11, -8.8, 154.45), (-1.2, -11.2, 154.45), (9, -8.9, 154.45)], .14, STEEL, 4)


def podium_street(m):
    # Two glazed storeys sit back under the stone box.
    m.box(-1.1, -11.65, 0, 31.5, 67.7, 8.6, DARK, top=False, bottom=False)
    ring = [(-16.86, -45.5), (14.66, -45.5), (14.66, 22.2), (-16.86, 22.2)]
    south, east, north, west = m.walls(ring)
    for w, n in ((south, 14), (west, 28)):
        pitch = w.length/n
        w.panel(w.length/2, 3.85, w.length, .45, STONE, .1)
        w.panel(w.length/2, 6.0, w.length, 2.55, PODIUM_GLASS, .08)
        for i in range(n):
            s = (i+.5)*pitch
            if noise(n, i, 31) < .42:
                w.panel(s, 6.1, pitch*.86, 2.3, warm("a48d6c"), .13)
            if noise(n, i, 37) < .4:
                w.panel(s, .5, pitch*.7, 2.9, warm("a48d6c"), .13)
            w.box(s+pitch/2-.35, 0, .7, .3, 5.9, STONE, .1)
            if m.detail:
                w.panel(s, 4.35, pitch*.66, 1.35, PODIUM_GLASS, .13)
                w.panel(s-pitch*.25, 6.0, .07, 2.55, STEEL, .17)
                w.panel(s+pitch*.25, 6.0, .07, 2.55, STEEL, .17)
    for i in range(10):
        s = (i+.5)*east.length/10
        east.panel(s, .5, 4.6, 6.9, PODIUM_GLASS if i % 3 else STONE_EDGE, .08)
    # Continuous glass street canopies on the west and south.
    for x, y, w, d in ((-19.0, -29.3, 3.9, 32.4), (-19.0, 1.9, 3.9, 25.5), (-2.75, -47.05, 36.4, 3.05)):
        m.box(x, y, 3.72, w, d, .2, metal("76898f"))
    if m.detail:
        for i in range(12):
            y = -44+i*5.1
            if abs(y+12) > 1.6:
                m.beam((-20.8, y, 3.95), (-17.0, y, 4.3), .07, STEEL, 4)
        for y in (-24, -21, -18, -15):
            m.beam((-20.5, y, 3.95), (-17.0, y+1.1, 8.2), .1, STEEL, 4)
    for y in (-38, -19.5, 3):
        m.light(-19.2, y, 3.2, 6, "ffc583")
    m.light(-1, -47, 3.2, 7, "ffc583")


def podium_box(m):
    lo, top = 8.6, PODIUM
    w, e, s, n = -18.12, 15.56, -48.5, 22.2
    back = -47.0
    m.box((w+e)/2, (back+n)/2, lo, e-w, n-back, top-lo, STONE, top=False)
    # Projecting stone frame around the deep south loggia.
    m.box((w+e)/2, (s+back)/2, lo, e-w, back-s, 1.75, STONE)
    m.box((w+e)/2, (s+back)/2, 15.55, e-w, back-s, top-15.55, STONE, top=STONE_EDGE)
    height = 5.2
    for x, width in ((w+1.3, 2.6), (e-1.3, 2.6)):
        m.box(x, (s+back)/2, 10.35, width, back-s, height, STONE, top=False, bottom=False)
    for x in (-12.4, -10.6, -7.0, -5.2, -1.6, .2, 3.8, 5.6, 9.2, 11.0):
        m.box(x, (s+back)/2, 10.35, .72, back-s, height, STONE_EDGE, top=False, bottom=False)
    front = m.wall((w, back), (e, back))
    front.panel(16.84, 10.35, 28.4, height, DARK, .04)
    for x in (-14.0, -8.8, 2.0, 7.4):
        front.panel(x-w, 10.6, 2.3, 4.5, warm("a48d6c"), .09)
    # Long framed ballroom window on Lower Simcoe Street.
    west = m.wall((w, n), (w, s))
    a, b = 11.5, west.length-4.0
    mid, width = (a+b)/2, b-a
    west.panel(mid, 10.4, width+.7, 5.1, STEEL, .07)
    west.panel(mid, 10.75, width, 4.4, PODIUM_GLASS, .12)
    count = 27
    for i in range(count):
        x = a+(i+.5)*width/count
        if noise(i, 41) < .4:
            west.panel(x, 10.85, width/count*.9, 4.2, warm("a48d6c"), .17)
        if m.detail:
            west.panel(x+width/count/2, 10.75, .08, 4.4, STEEL, .22)
    if m.detail:
        west.panel(mid, 12.9, width, .07, STEEL, .23)
    east = m.wall((e, s), (e, n))
    for i in range(6):
        if i != 2:
            east.panel(9+i*9.2, 10.8, 6.2, 3.6, DARK, .08)
    # North service bay.
    m.box(-1.2, 23.6, 0, 20.4, 2.8, 15.4, STONE_EDGE, top=turf("74805a"), bottom=False)


def roof_garden(m):
    w, e, s, n = -18.12, 15.56, -48.5, 22.2
    top = PODIUM
    m.cap([(w, s+1.5), (e, s+1.5), (e, n), (w, n)], top, STONE_EDGE)
    m.box(-1.28, -30.2, top, 31.2, 31.2, .16, turf("7d8a58"), bottom=False)
    m.box(-1.28, 19.0, top, 29.0, 5.2, .16, turf("74805a"), bottom=False)
    terrace = [(-10.5, -41), (-3, -43.5), (10.5, -36), (10.5, -17), (6, -14.8), (-7, -14.8), (-10.5, -22)]
    m.prism(terrace, top+.1, top+.24, pavers("8b7470"))
    # Folded wedge canopy above the terrace bar.
    a, b, c, d = (1.2, -38.0), (4.2, -39.0), (11.6, -23.0), (8.6, -19.6)
    lower = [(*a, 20.0), (*b, 20.0), (*c, 21.3), (*d, 21.7)]
    upper = [(x, y, z+.45) for x, y, z in lower]
    m.quad(*upper, "b9bab5")
    m.quad(*lower[::-1], "77756f")
    for i in range(4):
        j = (i+1) % 4
        m.quad(lower[i], lower[j], upper[j], upper[i], STEEL)
    m.box(8.0, -25.6, top+.2, 3.0, 5.6, 3.2, STONE, 0, bottom=False)
    if m.detail:
        for x, y, z in ((3.0, -36.4, 20.05), (5.2, -30.5, 20.5), (8.2, -21.8, 21.3)):
            m.beam((x, y, top+.2), (x, y, z), .13, STEEL, 5)
        for x, y in ((-7.5, -37), (-4.5, -36), (-7.8, -32.5), (-4.4, -31), (-1.6, -27), (-6.6, -26.5), (.4, -21.5), (-4.5, -20)):
            m.box(x, y, top+.24, 1.5, 1.5, .55, "d8d3c8", bottom=False)
        for i in range(4):
            m.box(-13.4+i*1.2, -42.8, top+.16, .22, .22, 2.8, "42474a", bottom=False)
    # Low glass guard at the roof edge.
    guard = clear_glass("a9c5cc")
    for p, q in (((w+.3, n-.3), (w+.3, s+.3)), ((w+.3, s+.3), (e-.3, s+.3)), ((e-.3, s+.3), (e-.3, n-.3))):
        m.quad((*p, top), (*q, top), (*q, top+1.05), (*p, top+1.05), guard)
        if m.detail:
            m.wire((*p, top+1.08), (*q, top+1.08), .035, STEEL)
    m.light(-3, -30, top+1.2, 7, "ffcf97")


def build(m):
    podium_street(m)
    podium_box(m)
    roof_garden(m)
    tower(m)
