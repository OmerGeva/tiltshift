"""The Castilian · 2323 San Antonio Street, Austin, Texas.

Local +Y follows San Antonio Street toward 24th Street. West is the street front.
"""
from art import glass, metal, rectangle, window
from details import shrub

PLACE = dict(name='The Castilian', at=[-97.7424005, 30.2873252], angle=-4.73,
             group='attraction', view=[0, 0, 25, 17.75, 58, 142], detail=62,
             replace=[[0, -.4, 30, 66]], anchor=[0, -.4, 63])

# Survey frame. Podium 37 x 78.6 m, residential slab 14.4 m wide.
W, E, S, N = -18.5, 18.5, -39.7, 38.9
SW, SE, SS, SN = -7.1, 7.3, -37.4, 37.0
CORE = (-5.9, 4.1)              # blank lift core on both long facades
PODIUM, ROOF, CROWN = 23.1, 54.9, 60.1
FLOORS, BAYS = 11, 8
Z0 = 23.7
RISE = (ROOF-.65-Z0)/FLOORS

WHITE, GREY, SHADE = "e4e6e5", "a3a7a7", "7f8688"
PANE = glass("5f9fc6")
RIBBON = glass("6fa9bd")
DARK = glass("2c4452")
LIT = (window("79aecb"), window("8bb9cf"), window("6ea5c4"))   # blue by day, occupied at night
FINS = ("d5e0ea", "b9cbdc", "93b1cc", "c8d6e3", "a7bfd5", "dfe6ec")


def pick(*key):
    """Stable scatter shared by the near and far builds."""
    n = 17
    for k in key:
        n = (n*131+k*71+29) % 10007
    return n*n % 10007 % 100


def fins(m, wall, a, b, pitch=.87):
    """Two tiers of vertical blades in front of the open parking decks."""
    z, top = 5.05, 18.55
    count = max(1, round((b-a)/pitch))
    step = (b-a)/count
    if m.detail:
        for i in range(count):
            s = a+(i+.5)*step
            tint = FINS[pick(i, count) % 6]
            # A flat leaf and one projecting edge read as a folded blade.
            wall.panel(s, z, step*.74, top-z, tint, .34)
            p, q = s-step*.37, .34
            m.quad(wall.pt(p, z, q), wall.pt(p, top, q),
                   wall.pt(p, top, q+.34), wall.pt(p, z, q+.34), tint)
            m.quad(wall.pt(p, z, q+.34), wall.pt(p, top, q+.34),
                   wall.pt(p, top, q), wall.pt(p, z, q), FINS[1])
        wall.box((a+b)/2, 11.78, b-a, .1, .13, "506474", .40)
    else:
        group = max(1, round((b-a)/3.48))
        step = (b-a)/group
        for i in range(group):
            wall.panel(a+(i+.5)*step, z, step*.94, top-z, FINS[(pick(i, group) % 3)*2+1], .34)


def ribbon(m, wall, key):
    """The glazed dining and amenity floor above the garage."""
    z, h = 19.85, 2.65
    wall.panel(wall.length/2, z, wall.length, h, RIBBON, .04)
    n = max(1, round(wall.length/2.45))
    step = wall.length/n
    for i in range(n):
        if pick(key, i, 5) < 24:
            wall.panel((i+.5)*step, z+.1, step*.86, h-.2, LIT[i % 3], .07)
        if m.detail:
            wall.panel(i*step+.06, z, .11, h, "465761", .10)
            if i % 3 == 1:
                wall.panel((i+.5)*step, z+.78, step, .08, "465761", .11)


def podium(m):
    lo, hi = SW-.25, SE+.25     # recessed bays below the overhanging end blocks
    d = 1.9
    ring = [(W, S), (lo, S), (lo, S+d), (hi, S+d), (hi, S), (E, S),
            (E, N), (hi, N), (hi, N-d), (lo, N-d), (lo, N), (W, N)]
    back = 2.6
    # Ground floor steps back beneath the San Antonio Street band.
    base = [(W+back, S+.1), (lo, S+.1), (lo, S+d), (hi, S+d), (hi, S+.1), (E-.1, S+.1),
            (E-.1, N-.1), (hi, N-.1), (hi, N-d), (lo, N-d), (lo, N-.1), (W+back, N-.1)]
    m.prism(base, -1.5, 3.65, "a9aaa7", cap=False)
    m.prism(ring, 3.65, 5.05, WHITE, cap=False, bottom=True)
    m.prism(ring, 5.05, 18.55, "34424c", cap=False)
    m.prism(ring, 18.55, PODIUM, WHITE, "dad9d3")
    walls = m.walls(ring)
    for i in (0, 4, 5, 6, 10, 11):
        fins(m, walls[i], .1, walls[i].length-.1)
        ribbon(m, walls[i], i)
        parapet(m, walls[i], PODIUM, .85)
    for i in (1, 3, 7, 9):      # notch returns carry the glass round the corner
        ribbon(m, walls[i], i)
    for i in (2, 8):            # pale core wall inside each notch
        walls[i].panel(walls[i].length/2, -1.5, walls[i].length, 20.05, WHITE, .03)


def parapet(m, wall, z, h, tint=WHITE, t=.3):
    wall.box(wall.length/2, z, wall.length, t, h, tint, -t/2)


def rooms(m, x, side):
    """One long facade, 8 bays each side of the core and 11 student floors."""
    a, b = ((x, SN), (x, SS)) if side < 0 else ((x, SS), (x, SN))
    wall = m.wall(a, b)
    at = (lambda y: SN-y) if side < 0 else (lambda y: y-SS)
    end = 3.5
    for part, (y0, y1) in enumerate(((SS+end, CORE[0]), (CORE[1], SN-end))):
        s0, s1 = sorted((at(y0), at(y1)))
        step = (s1-s0)/BAYS
        mid, width = (s0+s1)/2, s1-s0
        for f in range(FLOORS):
            z = Z0+f*RISE+.82
            wall.panel(mid, z, width, RISE-.86, PANE, .05)
            for j in range(BAYS):
                s = s0+(j+.5)*step
                if pick(f, j, part, side+3) < 19:
                    wall.panel(s, z+.08, step-.62, RISE-1.02, LIT[(f+j) % 3], .08)
                if m.detail:
                    wall.panel(s-step*.17, z, .09, RISE-.86, "4a5d69", .11)
        for j in range(BAYS+1):
            wall.box(s0+j*step, Z0-.6, .42, .5, ROOF+.55-Z0+.6, WHITE, .12)
        wall.box(mid, ROOF-.62, width, .3, .3, SHADE, .06)
    # Core: grey infill held between two tall white blades.
    c0, c1 = sorted((at(CORE[0]), at(CORE[1])))
    top = CROWN+.35
    mid = (c0+c1)/2
    wall.box(mid, PODIUM, c1-c0-.4, 1.0, CROWN-.35-PODIUM, GREY, -.15)
    for s in (c0+.95, c1-.95):
        wall.box(s, PODIUM, .45, 1.5, top-PODIUM, WHITE, .1)
    if side < 0:
        wall.box(mid, 40.7, 2.5, .22, 13.2, "f6f6f2", .55)      # blank sign
    # Raised shafts finish the four corners.
    for y in (SS+end/2, SN-end/2):
        s = at(y)
        wall.box(s, PODIUM, end-.2, .7, 56.15-PODIUM, GREY, 0, "d7d8d4")
        for e in (-1, 1):
            wall.box(s+e*(end/2-.17), PODIUM, .34, .98, 56.45-PODIUM, WHITE, .06)
        wall.box(s, 56.05, end, .98, .4, WHITE, .06)


def tower(m):
    x, y = (SW+SE)/2, (SS+SN)/2
    m.box(x, y, PODIUM, SE-SW, SN-SS, ROOF-PODIUM, "8f9698", top="d9d8d2")
    rooms(m, SW, -1)
    rooms(m, SE, 1)
    # Cantilevered end blocks have a single file of narrow corridor windows.
    for sign, face, edge in ((1, N+.25, SN), (-1, S-.25, SS)):
        z, h = 20.7, 31.4
        cy, depth = (face+edge)/2, abs(face-edge)
        m.box(x, cy, z, 11.9, depth, h, WHITE, top="dcdcd7")
        wall = (m.wall((x+5.95, face), (x-5.95, face)) if sign > 0
                else m.wall((x-5.95, face), (x+5.95, face)))
        for f in range(10):
            fill = LIT[1] if pick(f, sign+4) < 22 else DARK
            wall.panel(4.75 if sign > 0 else 7.15, z+2.3+f*RISE, .72, 1.75, fill, .05)
        wall = m.wall((SE, SN), (SW, SN)) if sign > 0 else m.wall((SW, SS), (SE, SS))
        parapet(m, wall, ROOF, .95)


def penthouse(m):
    y0, y1 = -10.9, 15.4
    x0, x1 = -6.3, 6.6
    # A stepped northern bay follows the gap between the two plant rooms.
    ring = [(x0, y0), (x1, y0), (x1, y1), (2.4, y1), (2.4, 12.1),
            (.2, 12.1), (.2, y1), (-4.1, y1), (-4.1, 11.6), (x0, 11.6)]
    m.prism(ring, ROOF, CROWN, WHITE, "d3d3cd")
    if not m.detail:
        return
    for wall in m.walls(ring):
        if wall.length > 2.6:
            parapet(m, wall, CROWN, .3, WHITE, .22)
    walls = m.walls(ring)
    walls[0].panel(3.2, ROOF+.1, 1.0, 2.2, "707b80")
    walls[2].panel(1.6, ROOF+1.5, 2.6, 2.0, "87918f")
    for x, y, w, d, h in ((-3.7, 2.4, 2.8, 2.2, .8), (3.6, -6.2, 2.1, 3.1, .7), (1.4, 5.5, 1.5, 1.5, .55)):
        m.box(x, y, CROWN, w, d, h, metal("aeb6b7"), bottom=False)


def plant(m):
    """Rooftop equipment: positions follow survey returns, shapes are simplified."""
    # Cooling tower north of the penthouse.
    m.box(4.1, 20.6, ROOF+.35, 4.2, 6.8, 2.1, metal("93a3a0"), top="7a8986")
    # Kitchen ducts and air handlers on the east terrace.
    m.box(11.2, 9.0, PODIUM+.35, 1.5, 27.0, .95, metal("c2c8c8"), bottom=False)
    m.box(11.2, -2.6, PODIUM+.1, 3.2, 4.2, 1.7, metal("aeb7b7"), bottom=False)
    for x in (-12.0, 12.4):
        m.box(x, -32.4, PODIUM+.1, 4.0, 3.0, 2.1, metal("b7bebe"), bottom=False)
    if not m.detail:
        return
    for y in (18.9, 22.3):
        m.column(4.1, y, ROOF+2.45, 1.25, .45, "69787a", 12, cap="3f4b4e")
    for y in (-2, 6, 14, 22):
        m.box(11.2, y, PODIUM, 1.8, .3, 1.42, "8b9596", bottom=False)
    for y in (-29, -20, -12, 20, 28):
        m.box(-2.6+(y % 5), y, ROOF, 1.0, 1.0, .65, metal("b4bcbc"), bottom=False)
    for y in (-22, -4, 14, 29):
        m.box(-13.2, y, PODIUM, .9, .9, .6, metal("b4bcbc"), bottom=False)


def street(m):
    """San Antonio Street frontage, seen below the first white band."""
    x = W+2.6
    wall = m.wall((x, N-.1), (x, S+.1))
    at = lambda y: N-.1-y
    entry = -.5
    # Glazed lobby with white side piers and a blank canopy fascia.
    wall.panel(at(entry), .25, 6.8, 3.3, glass("6b9fb5"), .05)
    for y in (-2.6, 1.9):
        wall.panel(at(entry+y), .4, 1.9, 2.9, LIT[1], .08)
    wall.panel(at(entry), .25, 1.9, 2.75, "35434a", .1)
    for y in (entry-4.1, entry+4.1):
        m.box(W+1.75, y, -.6, 2.3, 1.3, 4.25, WHITE, bottom=False)
    m.box(W+.1, entry, 3.5, 2.2, 8.4, 1.15, "f4f5f2")
    # Garage mouths near 24th Street and toward the southern alley.
    for y, w in ((24.6, 7.2), (-31.5, 6.4)):
        wall.panel(at(y), -.2, w, 3.4, "27302f", .06)
    # Corner shop, glazed on both streets.
    wall.panel(at(34.2), .3, 6.4, 3.1, DARK, .06)
    wall.panel(at(33.0), .7, 2.2, 2.2, LIT[0], .09)
    north = m.wall((E-.1, N-.1), (x, N-.1))
    north.panel(north.length-3.2, .3, 5.2, 3.1, DARK, .05)
    north.panel(north.length-4.2, .7, 2.0, 2.2, LIT[0], .08)
    north.panel(5.6, .1, 4.6, 3.0, "4c585c", .05)
    m.box(W+.7, N-.8, -1.2, 1.3, 1.3, 4.85, WHITE, bottom=False)
    for y in (29.4, 19.6, 13.4, -11.5, -19, -26.4, -36.2):
        m.box(W+.7, y, -1.2, .6, .6, 4.85, "d6d7d3", bottom=False)
    # Low planters flank the entry steps.
    m.box(W+.4, -11.6, -.7, 1.5, 12.6, 1.95, "9b6746", top="70533c", bottom=False)
    m.box(W+.4, 7.0, -.7, 1.5, 5.0, 1.8, "4e5250", top="665840", bottom=False)
    m.box(W+1.2, entry, -.7, 2.6, 6.8, .85, "b5b2aa", bottom=False)
    m.light(W+1.1, entry, 3.1, 6, "ffd9a0")
    m.light(W+1.1, 33.5, 3.0, 5, "ffcf95")
    if not m.detail:
        return
    m.box(W+.1, entry, .15, .5, 6.8, .02, "8e8c85", bottom=False)
    # Slim projecting window boxes set at alternating heights.
    for i, y in enumerate((6.8, 9.4, 12.0, 15.2, 17.8, -6.6, -9.2, -12.8, -15.4, -18, -21.6, -24.2)):
        z = (1.5, .8, 1.9)[i % 3]
        wall.box(at(y), z, .55, .4, 1.75, "3b3f40", .2)
        wall.panel(at(y), z+.08, .42, 1.59, DARK, .42)
    for i in range(8):
        shrub(m, W+.4, -6.2-i*1.5, 1.22, .48, "7f9a55" if i % 2 else "68894c", 6)
    for i in range(3):
        shrub(m, W+.4, 5.4+i*1.6, 1.07, .44, "7d9660", 6)


def build(m):
    podium(m)
    tower(m)
    penthouse(m)
    plant(m)
    street(m)
