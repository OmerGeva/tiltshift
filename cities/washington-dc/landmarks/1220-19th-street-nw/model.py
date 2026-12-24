"""1220 19th Street NW. Concrete bands, wrapped balconies and a paved forecourt."""
from art import glass, window, warm, metal, clear_glass
from details import cafe, shrub

PLACE = dict(
    name="1220 19th Street NW",
    at=[-77.04388, 38.90664],
    angle=0,
    group="building",
    detail=62,
    # The survey anchor of the one generated building on this lot.
    replace=[[-2.58, 0.24, 4, 4]],
    view=[7, 0, 10.5, 19.05, 58, -72],
)

ROOF = 27.27            # survey median above ground
TOP = 33.6              # survey maximum above ground
SECOND = 4.6            # ground storey, estimated
STOREY = (ROOF-SECOND)/7
BELOW, ABOVE = .6, .7   # each concrete band, below and above its floor
PARAPET = ROOF+.42

concrete = "d6c5b4"
plain = "cdbcab"
soffit = "8f8378"
frame = "4b3b32"
fascia = metal("8d857c")
ledge = metal("aaa49b")
gravel = "b9ab95"
planter_brick = "79564a"

teal = [glass("83b0a7"), glass("75a49e"), glass("93bdb2"), glass("67938f")]
teal_lit = [window("86ada2"), window("93b5a7")]
buff = [glass("77756a"), glass("5d6466"), glass("8a8170"), glass("515a5f")]
buff_lit = [warm("877c69"), warm("746e61")]

# Survey corners, counterclockwise.
SW, SE = (-20.95, -17.02), (12.35, -17.02)
C, E = (12.35, 2.11), (20.93, 8.08)
NE, NW = (20.93, 15.94), (-20.98, 15.85)
PLAN = [SW, SE, C, E, NE, NW]

# The canted wall, walking north from C. Its length is 10.45 m.
UX, UY = .8208, .5711


def cant(s, inset=0):
    return (C[0]+UX*s-UY*inset, C[1]+UY*s+UX*inset)


DEEP = 1.9
BALCONY = [(12.35, -12.0), C, cant(3.6), cant(3.6, DEEP), (10.45, 3.1), (10.45, -12.0)]
SOUTH_BAY = [(12.35, -16.4), (12.35, -12.85), (12.1, -12.85), (12.1, -16.4)]
CORNER_BAY = [(20.93, 9.05), (20.93, 14.35), (20.81, 14.35), (20.81, 10.15), (19.83, 9.05)]


def room(i, j, side, bright, dark):
    """A repeatable scatter of occupied rooms, the same at both scales."""
    k = (i*37+j*61+side*89+(i*j*17)) % 101
    return bright[k % len(bright)] if k < 18 else dark[k % len(dark)]


def strip(m, path, z, top, paint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def under(m, ring, z, paint):
    m.cap(ring[::-1], z, paint)


def panes(m, a, b, z, top, count, floor, side, bright=teal_lit, dark=teal):
    """Large sheets of glass between slim bronze bars."""
    w = m.wall(a, b)
    step = w.length/count
    for j in range(count):
        m.quad(w.pt(j*step, z), w.pt((j+1)*step, z), w.pt((j+1)*step, top),
               w.pt(j*step, top), room(floor, j, side, bright, dark))
    if m.detail:
        for z0 in (z, top-.1):
            w.panel(w.length/2, z0, w.length, .1, frame, .05)
        for j in range(1, count):
            w.panel(j*step, z+.1, .08, top-z-.2, frame, .05)
    return w


def front(m):
    """Seven upper storeys on 19th Street."""
    for i in range(7):
        floor = SECOND+i*STOREY
        z, top = floor+ABOVE, floor+STOREY-BELOW
        # Piers sit flush with the bands and stay unbroken to the roof.
        strip(m, [SE, (12.35, -16.4), (12.1, -16.4)], z, top, concrete)
        panes(m, (12.1, -16.4), (12.1, -12.85), z, top, 2, i, 0)
        strip(m, [(12.1, -12.85), (12.35, -12.85), (12.35, -12.0), (10.45, -12.0)], z, top, concrete)
        # Set-back office glazing, wrapping the bend with the balcony.
        panes(m, (10.45, -12.0), (10.45, 3.1), floor, top, 9, i, 1, buff_lit, buff)
        panes(m, (10.45, 3.1), cant(3.6, DEEP), floor, top, 2, i, 2, buff_lit, buff)
        strip(m, [cant(3.6, DEEP), cant(3.6), cant(4.4)], floor, top, concrete)
        panes(m, cant(4.4), cant(9.55), z, top, 2, i, 3)
        # The corner pier stands clear of an angled pane.
        strip(m, [cant(9.55), E, (20.93, 9.05), (19.83, 9.05)], z, top, concrete)
        panes(m, (19.83, 9.05), (20.81, 10.15), z, top, 1, i, 4)
        panes(m, (20.81, 10.15), (20.81, 14.35), z, top, 2, i, 5)
        strip(m, [(20.81, 14.35), (20.93, 14.35), NE], z, top, concrete)
        if m.detail:
            for s in (1.68*3, 1.68*6):
                m.wall((10.45, -12), (10.45, 3.1)).box(s, floor, .5, .16, top-floor, plain, .1)

        # Sills and heads. The lowest band is the metal shopfront fascia.
        if i:
            strip(m, [SE, C, E, NE], floor-BELOW, z, concrete)
        under(m, BALCONY, top, soffit)
        under(m, CORNER_BAY, top, soffit)
        if m.detail:
            under(m, SOUTH_BAY, top, soffit)
            m.cap(SOUTH_BAY, z, concrete)
        m.cap(CORNER_BAY, z, concrete)
        # Balcony floor behind a low solid upstand and an open rail.
        edge = BALCONY[:3]
        lip = [(12.13, -12.0), (12.13, 2.225), cant(3.6, .22)]
        m.cap(BALCONY, floor, "a69a8c")
        for (a, b), (c, d) in zip(zip(edge, edge[1:]), zip(lip, lip[1:])):
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), plain)
            m.quad((*d, floor), (*c, floor), (*c, z), (*d, z), plain)
        if m.detail:
            rail = [(12.24, -11.96), (12.24, 2.17), cant(3.56, .11)]
            for a, b in zip(rail, rail[1:]):
                w = m.wall(a, b)
                w.box(w.length/2, z+.4, w.length, .06, .06, frame)
                n = max(1, round(w.length/.42))
                for j in range(n+1):
                    w.panel(w.length*j/n, z, .045, .4, frame, 0)
                    m.quad(w.pt(w.length*j/n+.022, z), w.pt(w.length*j/n-.022, z),
                           w.pt(w.length*j/n-.022, z+.4), w.pt(w.length*j/n+.022, z+.4), frame)
    strip(m, [SE, C, E, NE], ROOF-BELOW, PARAPET, concrete)


def ground(m):
    """Set-back shopfronts beneath a metal fascia with two thin ledges."""
    low, high = 3.35, SECOND+ABOVE
    back = [(11.15, -17.02), (11.15, 2.735), (19.73, 8.705), (19.73, 15.94)]
    strip(m, [SE, C, E, NE], low, high, fascia)
    under(m, [SE, C, E, NE, *back[::-1]], low, soffit)
    for z in (low, high-.14):
        # A continuous shelf with mitred corners.
        out = [(12.85, -17.02), (12.85, 1.85), (21.43, 7.82), (21.43, 15.94)]
        inner = [SE, C, E, NE]
        strip(m, out, z, z+.14, ledge)
        for k in range(3):
            a, b, c, d = inner[k], out[k], out[k+1], inner[k+1]
            m.cap([a, b, c, d], z+.14, ledge)
            under(m, [a, b, c, d], z, ledge)
        m.quad((*NE, z), (*NE, z+.14), (*out[3], z+.14), (*out[3], z), ledge)
    shops = [glass("38444a"), glass("424a4a"), glass("313b42")]
    lit_shops = [warm("5c5145"), warm("665645")]
    strip(m, back, -1.5, .35, "71685f")
    for k, (n, a, b) in enumerate(((7, back[0], back[1]), (4, back[1], back[2]), (3, back[2], back[3]))):
        w = panes(m, a, b, .35, low, n, k+3, 6, lit_shops, shops)
        if m.detail:
            w.panel(w.length/2, 2.62, w.length, .1, frame, .06)
    # Piers carried to the ground.
    for x, y, a in ((11.95, -16.62, 0), (11.95, -12.42, 0), (11.95, -4.6, 0),
                    (*cant(4.0, .42), .608), (*cant(9.6, .42), .608), (20.53, 15.35, 0)):
        m.box(x, y, -1.5, .78, .82, low+1.5, concrete, a, top=False, bottom=False)
    m.box(11.32, -1.7, .05, .3, 2.5, 2.75, metal("b5aea4"), top=False)
    m.wall((11.48, -2.75), (11.48, -.65)).panel(1.05, .1, 2.1, 2.45, warm("7b6a55"), .02)
    m.light(12.4, -1.7, 2.9, 5, "ffc88a")


def sides(m):
    """Alley walls repeat the front's bands. Their exact openings are estimates."""
    walls = [(m.wall(SW, SE), 6, 7), (m.wall(NW, SW), 6, 8)]
    strip(m, [NE, NW, SW, SE], -1.5, PARAPET, concrete)
    # Only the west half of the north side clears the neighboring building.
    walls.append((m.wall((-2.0, 15.89), NW), 3, 9))
    for w, n, side in walls:
        step = w.length/n
        for i in range(7):
            z = SECOND+i*STOREY+ABOVE
            h = STOREY-ABOVE-BELOW
            for j in range(n):
                s = step*(j+.5)
                width = step-1.15
                for q in (0, 1):
                    w.panel(s+(q-.5)*width/2, z, width/2, h,
                            room(i, 2*j+q, side, teal_lit, teal), .04)
                if m.detail:
                    w.panel(s, z, .08, h, frame, .075)
                    w.panel(s, z, width, .1, frame, .075)
        if side == 8 and m.detail:
            for j in (1, 2):
                w.panel(step*(j+.5), .05, 4.3, 3.1, "77736c", .04)


def roof(m):
    inner = [(-20.63, -16.7), (12.03, -16.7), (12.03, 2.28), (20.61, 8.25), (20.61, 15.6), (-20.66, 15.52)]
    m.cap(inner, ROOF, gravel)
    for (a, b), (c, d) in zip(zip(PLAN, PLAN[1:]+PLAN[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), plain)
        m.quad((*d, ROOF), (*c, ROOF), (*c, PARAPET), (*d, PARAPET), plain)
    # Plant room west of center, with an open cooling well on its north side.
    x0, x1, y0, y1, split = -15.1, -2.3, -5.0, 9.0, 3.6
    screen = "c3b29d"
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, ROOF, ring, TOP, screen)
    m.cap([(x0, y0), (x1, y0), (x1, split), (x0, split)], TOP, gravel)
    well = [(x0+.25, split), (x1-.25, split), (x1-.25, y1-.25), (x0+.25, y1-.25)]
    floor = TOP-2.6
    m.cap(well, floor, "5a5c5b")
    for a, b in zip(well, well[1:]+well[:1]):
        m.quad((*b, floor), (*a, floor), (*a, TOP), (*b, TOP), "857b70")
    m.cap([(x0, split), (x1, split), (x1, y1), (x0, y1)], TOP, plain, [well])
    m.box(-8.7, 6.3, floor, 8.6, 2.7, 1.7, metal("aeb5b5"), bottom=False)
    for k in range(4):
        x = -8.7+(k-1.5)*2.05
        m.column(x, 6.3, floor+1.7, .92, .3, "879091", 14 if m.detail else 8, cap="39434a")
        if m.detail:
            m.column(x, 6.3, floor+2.0, .24, .08, "b8bfbf", 8)
            for a in (.4, 1.97):
                m.box(x, 6.3, floor+2.0, 1.6, .15, .04, "a2abab", a, bottom=False)
    # A pair of condensers, small vents and a pipe toward the west parapet.
    for x in (1.7, 3.3):
        m.box(x, -8.4, ROOF+.25, 1.1, 1.1, .95, metal("bfc2bd"), bottom=False)
        if m.detail:
            m.column(x, -8.4, ROOF+1.2, .4, .05, "424b4f", 10)
    if m.detail:
        for x, y in ((-12.3, -8.6), (-14.8, -9.3), (2.7, .8), (10.6, 9.3)):
            m.box(x, y, ROOF, .65, .65, .6, "ded5c5", bottom=False)
        for x in (-10.8, -9.7, -8.6):
            m.box(x, -4.1, TOP, .5, .7, .7, metal("9da19e"), bottom=False)
    m.box(-18.6, 5.7, ROOF+.35, 3.6, .55, .5, metal("c4c6c1"))


def garden(m, x, y, w, d, seed):
    """Brick planter on a bed left open in the sidewalk survey."""
    m.box(x, y, -.3, w, d, .85, planter_brick, top="5b4a3a", bottom=False)
    length = max(w, d)
    n = max(2, round(length/1.35)) if m.detail else max(1, round(length/2.8))
    for i in range(n):
        t = ((i+.5)/n-.5)*(length-.4)
        r = min(w, d)*(.42 if m.detail else .5)+.03*((i+seed) % 3)
        shrub(m, x+(t if w > d else 0), y+(0 if w > d else t), .5, r,
              ("527f48", "648d4e", "466f43")[(i+seed) % 3], 7 if m.detail else 5)


def forecourt(m):
    garden(m, 25.4, 15.55, 4.8, 1.1, 0)
    garden(m, 27.3, -9.85, 1.05, 7.3, 1)
    garden(m, 24.45, -3.3, 6.7, 1.1, 2)
    garden(m, 27.25, 5.75, 1.05, 8.7, 0)
    garden(m, 22.85, 9.7, 3.7, .95, 1)
    # Low glazed enclosure at the driveway corner.
    ring = [(13.4, -16.3), (20.2, -16.3), (20.2, -10.9), (15.7, -10.9), (13.4, -13.3)]
    def lift(p):
        return 3.0-(p[1]+16.3)*.3
    pane = clear_glass("a9cfc8")
    m.prism(ring, -.3, .35, "8b8378", cap="a8aaa2")
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*a, .35), (*b, .35), (*b, lift(b)), (*a, lift(a)), pane)
    m.tri((*ring[0], lift(ring[0])), (*ring[1], lift(ring[1])), (*ring[2], lift(ring[2])), pane)
    m.tri((*ring[0], lift(ring[0])), (*ring[2], lift(ring[2])), (*ring[3], lift(ring[3])), pane)
    m.tri((*ring[0], lift(ring[0])), (*ring[3], lift(ring[3])), (*ring[4], lift(ring[4])), pane)
    bar = metal("4d6460")
    m.rail([(*p, lift(p)) for p in ring], .06, bar, 4, True)
    if m.detail:
        for p in ring:
            m.beam((*p, .3), (*p, lift(p)), .055, bar, 4)
        for x in (15.7, 17.2, 18.7):
            m.beam((x, -16.3, lift((x, -16.3))), (x, -10.9, lift((x, -10.9))), .04, bar, 4)
        for y in (-14.5, -12.7):
            x = 13.4 if y < -13.3 else 13.4+(y+13.3)*.96
            m.beam((x, y, lift((x, y))), (20.2, y, lift((x, y))), .04, bar, 4)
        for x, y, shade in ((16.1, -6.7, "d9783f"), (19.6, -7.6, "eee4d3"), (17.9, -.2, "d9783f"),
                            (22.3, .7, "eee4d3")):
            cafe(m, x, y, .05, shade, .4*x)
    else:
        for x, y, shade in ((16.1, -6.7, "d9783f"), (19.6, -7.6, "eee4d3"), (17.9, -.2, "d9783f"),
                            (22.3, .7, "eee4d3")):
            m.column(x, y, 2.14, 1.56, .48, shade, 7, .29)


def build(m):
    sides(m)
    front(m)
    ground(m)
    roof(m)
    forecourt(m)
