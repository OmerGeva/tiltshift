"""People's Park Complex, a residential slab over a market podium in Chinatown."""
from math import cos, pi, sin, tau
from zlib import crc32

from art import glass, masonry, metal, rectangle, standing_seam, warm, window


# Local -Y faces Eu Tong Sen Street. The slab's narrow end looks down Temple Street.
PLACE = dict(name="People's Park Complex", at=[103.8423485, 1.2837868],
             group="attraction", angle=51.87, view=[36, 0, 42, 18, 60, -8],
             detail=70, replace=[[-18, -38.5, 102, 37.5]],
             lot=dict(ground=[-18.6, -39.1, 102.6, 38.1], surface="plaza"))

RED = "c5322a"
DEEP = "a5281f"
WHITE = "e4e3de"
SHADE = "b9b9b4"
ROOF = "8f918e"
DECK = "9b9a93"
DARK = metal("343638")
PANE = glass("38434a")
SHOP = glass("4c5a5d")
STEEL = metal("a9aeb0")

SLAB_W, SLAB_L = 13.5, 73.1
DECK_Z = 20.0
FIRST, STOREY, FLOORS = 25.0, 2.72, 25
CROWN = FIRST + STOREY * FLOORS       # 93.0
CROWN_TOP = 99.2
TOP = 102.7
STREETS = (3, 9, 14, 19, 24)          # open access corridors, also gaps in the end panels
STACKS = (-25.5, -10.5, 4.5, 19.5, 34)
BAYS = 27


def slab(m):
    w, l = SLAB_W, SLAB_L
    m.box(0, 0, FIRST, w-.7, l-.7, CROWN-FIRST, PANE, top=False, bottom=False)
    m.box(0, 0, FIRST-.6, w, l, .6, WHITE, top=False)
    for f in range(FLOORS):
        z = FIRST + f*STOREY
        m.box(0, 0, z, w, l, .72 if f in STREETS else 1.3, RED)
    # Plain cladding on the narrow ends, broken at the corridor floors.
    low = 0
    for f in STREETS:
        z, top = FIRST+low*STOREY, FIRST+f*STOREY
        for s in (-1, 1):
            m.box(0, s*l/2, z, w+.24, .5, top-z, RED)
        low = f+1
    faces = [m.wall((w/2, -l/2), (w/2, l/2)), m.wall((-w/2, l/2), (-w/2, -l/2))]
    pitch = l/BAYS
    for j, face in enumerate(faces):
        for f in range(FLOORS):
            z = FIRST + f*STOREY + 1.34
            if j and f in STREETS:
                face.panel(l/2, z-.6, l-1, 1.94, DARK, -.28)
            for i in range(BAYS):
                s = (i+.5)*pitch
                y = face.xy(s)[1]
                if j and any(abs(y-q) < 3.6 for q in STACKS) or j and 22 < y < 32:
                    continue
                n = crc32(bytes((i, f, j, 7))) % 101
                if n < 12:
                    tint = (warm("a98f68"), window("b9a680"), warm("9d9684"))[n % 3]
                    face.panel(s, z, pitch*(.42 if n % 2 else .74), 1.28, tint, -.24)
                if m.detail:
                    if not (j and f in STREETS):
                        face.panel(s+pitch/2, z, .16, 1.36, SHADE, -.2)
                    if (i*17+f*43+j*7+i*f) % 11 < 2:
                        face.box(s+.5, z-.6, .85, .5, .6, SHADE, .27)
        if m.detail and not j:
            for i in range(1, 10):
                face.panel(l*i/10, FIRST+.2, .2, CROWN-FIRST-.3, WHITE, .09)


def disk(m, wall, s, z, r, split=True):
    """A round opening in the crown, with a solid upright through the large ones."""
    n = 18 if m.detail else 8
    pts = [wall.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), .07) for i in range(n)]
    for i in range(1, n-1):
        m.tri(pts[0], pts[i], pts[i+1], PANE)
    if split and m.detail:
        wall.panel(s, z-r, .34, 2*r, WHITE, .12)


def crown(m):
    w, l = SLAB_W+.9, SLAB_L+1.1
    outer = rectangle(0, 0, w, l)
    inner = rectangle(0, 0, w-.7, l-.7)
    m.prism(outer, CROWN+.25, CROWN_TOP, WHITE, cap=False, bottom=True)
    m.cap(outer, CROWN_TOP, WHITE, [inner[::-1]])
    m.sides(inner[::-1], CROWN_TOP-1, inner[::-1], CROWN_TOP, SHADE)
    m.cap(inner, CROWN_TOP-1, ROOF)
    walls = m.walls(outer)
    z = CROWN + 3.4
    south, east, north, west = walls
    for s in (8.2, 17.2, 26.2, 35.2, 56, 65.4, 71.2):
        disk(m, east, s, z, 1.75)
    for s in (12, 25.5, 32.5, 43, 58, 65.5):
        disk(m, west, l-s, z, 1.6)
    if m.detail:
        for s in (40, 43.2, 46.4, 49.6):
            for dz in (-1.2, 1.2):
                disk(m, east, s, z+dz, .55, False)
        for dz in (-1.2, 1.2):
            disk(m, east, 60.6, z+dz, .55, False)
        disk(m, east, 3.2, z+.7, .7, False)
        for s in (18.5, 50, 53):
            disk(m, west, l-s, z, .65, False)
    for wall in (south, north):
        for s, dz in ((2.4, 1.3), (5.2, 1.3), (8.3, 1.3), (11.6, 1.3), (2.4, -1), (8.3, -1), (11.6, -1)):
            disk(m, wall, s, z+dz, .66, False)
    # Low sheds and plant behind the parapet.
    m.box(1, 5, CROWN_TOP-1, 5.4, 46, 2.1, SHADE, top=DARK, bottom=False)
    m.box(.8, -27.5, CROWN_TOP-1, 7.4, 9, 2.7, SHADE, top=DARK, bottom=False)
    if m.detail:
        for y in (-12, 2, 14, 25):
            m.box(1.2, y, CROWN_TOP+1.1, 2.4, 3.2, .8, STEEL, bottom=False)
        ring = rectangle(0, 0, w-.3, l-.3)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.wire((*a, CROWN_TOP+.9), (*b, CROWN_TOP+.9), .035, STEEL)


def stacks(m):
    """Service shafts on the Pearl's Hill side, each with a round water tank."""
    for y in STACKS:
        x = -SLAB_W/2 - 2.2
        m.box(x, y, FIRST-1.2, 4.4, 3.7, 100.1-FIRST+1.2, WHITE)
        m.box(x, y, 100.1, 5.1, 4.5, .35, DARK)
        m.column(x, y, 100.45, 1.25, TOP-100.45, RED, 16 if m.detail else 8)
        # The shafts taper into the deck below the first flat.
        m.prism(rectangle(x+.5, y, 2.6, 2.6), DECK_Z, FIRST-1.2, SHADE,
                roof=rectangle(x, y, 4.4, 3.7), cap=False)
        if m.detail:
            face = m.wall((x-2.2, y-1.85), (x+2.2, y-1.85))
            back = m.wall((x+2.2, y+1.85), (x-2.2, y+1.85))
            for f in range(FLOORS):
                z = FIRST+f*STOREY+.8
                face.panel(1.1, z, .62, 1.25, PANE, .05)
                back.panel(3.3, z, .62, 1.25, PANE, .05)
            rim = rectangle(x, y, 4.8, 4.2)
            for a, b in zip(rim, rim[1:]+rim[:1]):
                m.wire((*a, 101.5), (*b, 101.5), .035, STEEL)
                m.wire((*a, 100.45), (*a, 101.5), .035, STEEL)
    # One broader blind lift tower stands beside the fourth shaft.
    x, y, w, d = -SLAB_W/2-2.7, 26.1, 5.4, 7.2
    m.box(x, y, DECK_Z, w, d, 101.2-DECK_Z, RED, top=ROOF, bottom=False)
    for z in (35.5, 50.5, 65.5):
        m.box(x, y, z, w+.12, d+.12, 2.6, WHITE)


def undercroft(m):
    """Columns and white service rooms that lift the flats clear of the deck."""
    for y, d in ((-26.5, 8), (-9, 10), (9.5, 7), (27.5, 12)):
        m.box(0, y, DECK_Z, 8.6, d, FIRST-DECK_Z-.6, WHITE, top=False, bottom=False)
        if m.detail:
            for a, b in (((4.3, y-d/2), (4.3, y+d/2)), ((-4.3, y+d/2), (-4.3, y-d/2))):
                m.wall(a, b).panel(d/2, DECK_Z+2.1, d-1.4, 1.1, PANE)
    for y in (-18, 1, 18):
        for x in (-4.8, 4.8):
            m.box(x, y, DECK_Z, 1, 1, FIRST-DECK_Z-.6, WHITE, top=False, bottom=False)
    # Sloped soffit under the street end.
    m.prism(rectangle(0, -29.5, 8.6, 5), DECK_Z+1.6, FIRST-.55, WHITE,
            roof=rectangle(0, -32.7, 12.6, 6.8), cap=False, bottom=True)


W, S, E, N = -18, -38.5, 102, 37.5
SOFFIT = 4.8                         # covered walkway along the streets
STEP = 14                             # parapet rises east of the slab


def podium(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    core = [(W+2.6, S+2.6), (E-2.6, S+2.6), (E-2.6, N-2.6), (W+2.6, N-2.6)]
    m.prism(core, 0, SOFFIT, DEEP, cap=False)
    m.quad(*[(*p, SOFFIT) for p in ring[::-1]], SHADE)
    # Parapets are open rings, so the car deck reads from above.
    for x0, x1, top in ((W, STEP, 21.2), (STEP, E, 22.8)):
        a = [(x0, S), (x1, S), (x1, N), (x0, N)]
        b = [(x0+.4, S+.4), (x1-.4, S+.4), (x1-.4, N-.4), (x0+.4, N-.4)]
        west = x0 == W
        for i, (p, q) in enumerate(zip(a, a[1:]+a[:1])):
            if (west and i == 1) or (not west and i == 3):
                continue
            c, d = b[i], b[(i+1) % 4]
            m.quad((*p, SOFFIT), (*q, SOFFIT), (*q, top), (*p, top), RED)
            m.quad((*p, top), (*q, top), (*d, top), (*c, top), WHITE)
            m.quad((*d, DECK_Z), (*c, DECK_Z), (*c, top), (*d, top), SHADE)
    for y0, y1 in ((S, S+.4), (N-.4, N)):   # returns where the parapet steps
        m.box(STEP+.2, (y0+y1)/2, 21.2, .4, y1-y0, 1.6, RED, top=WHITE)
    m.cap([(W+.4, S+.4), (E-.4, S+.4), (E-.4, N-.4), (W+.4, N-.4)], DECK_Z, DECK)

    front, side, rear, hill = m.walls(ring)
    at = lambda x: x-W
    # White line and ventilation slots along the raised street parapet.
    front.panel((at(STEP)+at(E))/2, 20.3, E-STEP-.6, 1, WHITE)
    side.panel((N-S)/2, 20.3, N-S-.6, 1, WHITE)
    front.panel(at(-11.5), 19.6, 12, .9, WHITE)
    for x in (34, 50, 66, 82):
        front.panel(at(x), 18.7, 7, .65, DARK)
    # Ribbed metal cladding, kept coarse to stay calm in motion.
    if m.detail:
        for wall in (front, side, rear, hill):
            n = round(wall.length/3.4)
            for i in range(1, n):
                wall.panel(wall.length*i/n, SOFFIT+.2, .16, 13, DEEP, .03)
    # Open parking floors on the back and the Pearl's Hill side.
    for z in (11.2, 15):
        rear.panel(rear.length/2, z, rear.length-9, 1.35, DARK, .06)
        hill.panel(24, z, 34, 1.35, DARK, .06)
    # Blank sign panels with plain frames.
    front.box(at(29), 8.6, 22, .5, 8.4, DARK, .25)
    front.panel(at(29), 9, 21.2, 7.6, "d8d3c4", .56)
    front.box(at(4), 18.2, 17, .4, 2.3, DARK, .3)
    front.panel(at(4), 18.45, 16.4, 1.8, "49586e", .55)
    front.box(at(-10.5), 7.2, 11, .4, 3.4, DARK, .25)
    front.panel(at(-10.5), 7.5, 10.4, 2.8, "cfcdc4", .5)
    entrance(m)
    arcade(m, core)


def entrance(m):
    """Bowed glass bay at the main street door, below the slab."""
    n = 10 if m.detail else 5
    arc = [(-3+11*i/n, S-.9*sin(pi*i/n)) for i in range(n+1)]
    for i, (p, q) in enumerate(zip(arc, arc[1:])):
        m.quad((*p, 5.4), (*q, 5.4), (*q, 11.8), (*p, 11.8), SHOP)
        m.quad((*p, 11.8), (*q, 11.8), (*q, 13), (*p, 13), WHITE)
        if m.detail:
            m.wire((*p, 5.4), (*p, 11.8), .07, STEEL)
    m.cap(arc, 13, WHITE)
    m.cap(arc[::-1], 5.4, WHITE)
    m.light(2.5, S-.6, 3, 7, "ffd9a0")


def arcade(m, core):
    """Covered five-foot way. Shops are lit one by one, with dark units between."""
    for j, (wall, line) in enumerate(zip(m.walls(core), m.walls([(W, S), (E, S), (E, N), (W, N)]))):
        n = round(wall.length/6.4)
        pitch = wall.length/n
        for i in range(n):
            s = (i+.5)*pitch
            k = (i*7+j*5+i*i) % 9
            if j == 2 and k > 2:
                continue
            lit = k < 3 and j != 2
            wall.panel(s, .4, pitch*.72, 2.8, warm("c9a878") if lit else SHOP, .06)
            if m.detail:
                wall.panel(s, 3.45, pitch*.8, .8, ("d6d0bf", "8d3b34", "c9c5b8")[(i+j) % 3], .08)
        n = round(line.length/8.5)
        for i in range(n+1):
            s = .5+(line.length-1)*i/n
            line.box(s, 0, 1, 1, SOFFIT, RED, -.55, top=False)
        if j < 2:
            for i in range(5 if j == 0 else 3):
                s = line.length*(i+.5)/(5 if j == 0 else 3)
                m.light(*line.xy(s, -1.2), 3.6, 6.5, "ffd2a0")


def deck(m):
    z = DECK_Z
    # Rooflights over the two halls and low roof rooms. Plan positions are estimates.
    for x, y, w, d in ((34, -14, 15, 15), (54, 3, 15, 15)):
        m.box(x, y, z, w, d, 1, WHITE, bottom=False)
        m.prism(rectangle(x, y, w-1, d-1), z+1, z+3.1, SHOP, roof=rectangle(x, y, .3, .3), cap=False)
        if m.detail:
            for p in rectangle(x, y, w-1, d-1):
                m.wire((*p, z+1.05), (x, y, z+3.15), .08, STEEL)
    m.box(1.5, -35, z, 19, 4, 2.7, SHOP, top=standing_seam("9aa39c"), bottom=False)
    m.box(88, 26, z, 13, 12, 4.4, WHITE, top=ROOF, bottom=False)
    m.box(90, -28, z, 9, 8, 3.8, WHITE, top=ROOF, bottom=False)
    if not m.detail:
        return
    for x, y in ((74, -29), (79, -29), (86, 24), (91, 28)):
        base = z if y < 0 else z+4.4
        m.box(x, y, base, 3.2, 3.2, 1.7, STEEL, bottom=False)
        m.column(x, y, base+1.7, 1.1, .25, DARK, 10)
    for y in (18, 30):
        m.quad(*[(*p, z+.04) for p in rectangle(42, y, 52, .16)], WHITE)
    for i in range(20):
        x = 17+i*2.6
        m.quad(*[(*p, z+.04) for p in rectangle(x, 24, .14, 11.8)], WHITE)
    cars = ("dcdedc", "3f474d", "7d8b94", "a43a32", "c9c4b6")
    for i in range(19):
        if (i*7) % 5 < 3:
            x, y = 18.3+i*2.6, 21 if i % 2 else 27
            m.box(x, y, z+.25, 1.75, 4.2, .75, cars[i % 5], bottom=False)
            m.box(x, y-.1, z+1, 1.5, 2.1, .5, PANE, bottom=False)


def build(m):
    podium(m)
    deck(m)
    undercroft(m)
    slab(m)
    crown(m)
    stacks(m)
