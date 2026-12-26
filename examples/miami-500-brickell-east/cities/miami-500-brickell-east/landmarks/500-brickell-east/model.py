"""500 Brickell East, Miami. The east tower and the link beside it.

The link is the podium, pool deck and roof canopy across the void. It stops at
the inner wall of the west tower (x = SEAM), which stays a separate building.
+X runs along the podium toward Brickell Avenue.
"""
from math import cos, sin, pi
from zlib import crc32
from art import circle, clear_glass, glass, metal, pavers, warm, washed, water

SEAM, VOID = -50.0, -36.0       # west tower wall, centre of the void
WEST, STEP, UPPER, EAST = -22.2, 9.6, 11.8, 23.9
POD_S, POD_N = -19.65, 17.0
WALL_S, WALL_N = -14.6, 12.3       # glazed walls behind the balconies
EDGE_S, EDGE_N = -16.5, 13.9       # balcony fronts
END_S, END_N = -15.2, 12.35
DECK, TERRACE, ROOF, TOP = 33.1, 119.6, 126.1, 129.9
FIRST, PITCH, FLOORS = 33.8, 2.84, 32

PLACE = dict(
    name="500 Brickell East", at=[-80.19065856, 25.76831947], angle=-13.4,
    group="attraction", view=[-12, -2, 62, 17.75, 63, 170],
    replace=[[SEAM, POD_S, STEP, POD_N], [STEP, END_S, 24.2, END_N]],
    lot=dict(
        ground=[(SEAM, -20.6), (10.4, -20.6), (10.4, -16.1), (25, -16.1),
                (25, 13.2), (10.4, 13.2), (10.4, 17.9), (SEAM, 17.9)],
        surface="plaza"),
)

WHITE = "f2f1ec"
SHADE = "d9dad6"
PIER = "777f80"
TEAL = glass("3f7d7c")
PANE = glass("55a39e")
DARK = glass("2c4148")
RAIL = glass("a9c6c4")
LIT = (warm("b3a384"), warm("bdb196"), warm("a89575"))
WOOD = "8b5c45"
GREEN = "4f7a44"

# Painted grating behind the podium openings, from Brickell Avenue westward.
SOUTH = ("5b9fc6", "3f8cc0", "2f78b8", "2463ad", "284f90", "2b4270", "2d3a55", "3b3135",
         "513630", "7a4430", "9a5230", "bf6231", "d2642c", "cf4f30", "c9442f", "c43c36",
         "bd353a", "b3303b", "a92d3c", "a02a3c")
NORTH = ("3f7fc2", "3468b2", "33539c", "3d4389", "4c3a7c", "5c3470", "6b3063", "783058",
         "852f4e", "912e47", "9d2d42", "a62d3e", "ae2f3b", "b43139", "b83538", "bf4335",
         "c65232", "cb602f", "cf6c2d", "cf782f")


def occupied(face, floor, bay):
    """About one room in seven, fixed for both levels of detail."""
    n = crc32(f"{face}/{floor}/{bay}".encode()) >> 7
    return LIT[n % 3] if n % 101 < 15 else None


def slab(m, x0, x1, y0, y1, z, h, tint):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint)


def panes(m, wall, face, floor, spots, z, w, h, out=.05, tint=PANE):
    """Separate panes nearby. Only the occupied ones at a distance."""
    for i, s in enumerate(spots):
        light = occupied(face, floor, i)
        if light or m.detail:
            wall.panel(s, z, w, h, light or tint, out)


def soffit(m, ring, z, tint, holes=()):
    """A ceiling facing down."""
    start = len(m.faces)
    m.cap(ring, z, tint, holes)
    for i in range(start, len(m.faces)):
        a, b, c, paint = m.faces[i]
        up = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) > 0
        m.faces[i] = (a, c, b, paint) if up else (a, b, c, paint)


def podium(m):
    # Recessed street level below the perforated garage.
    slab(m, SEAM, STEP, POD_S+3, POD_N-3, 0, 6.8, DARK)
    for y in (POD_S+.55, POD_N-.55):
        for i in range(7):
            m.box(8.9-i*8.7, y, 0, .8, .8, 6.8, SHADE, top=False, bottom=False)
    ring = [(SEAM, POD_S), (STEP, POD_S), (STEP, POD_N), (SEAM, POD_N)]
    m.prism(ring, 6.8, DECK, WHITE, cap=pavers("b9b4ab"))
    soffit(m, ring, 6.8, SHADE)
    south = m.wall((SEAM, POD_S), (STEP, POD_S))
    north = m.wall((STEP, POD_N), (SEAM, POD_N))
    sides, radius = (8, .95) if m.detail else (4, 1.05)
    for wall, paints in ((south, SOUTH), (north, NORTH)):
        for k, paint in enumerate(paints):
            x = 8.45 - 2.9*k
            s = x-SEAM if wall is south else STEP-x
            for r in range(10):
                z = 8.35 + 2.56*r
                ringed = [wall.pt(s+radius*cos(2*pi*i/sides), z+radius*sin(2*pi*i/sides), .05)
                          for i in range(sides)]
                for i in range(1, sides-1):
                    m.tri(ringed[0], ringed[i], ringed[i+1], paint)
        if m.detail:
            for r in range(1, 10):
                wall.panel(wall.length/2, 7.02+2.56*r, wall.length, .06, SHADE, .03)
    # Glazed stair bays on the avenue side.
    for a, b in (((STEP, POD_S), (STEP, END_S)), ((STEP, END_N), (STEP, POD_N))):
        wall = m.wall(a, b)
        s = wall.length/2
        wall.panel(s, 7.6, 2.7, 24.3, DARK, .05)
        for r in range(9):
            wall.panel(s, 9.5+2.6*r, 2.7, .75, PANE, .09)
    # Parapet hedge and the round pool below the oculus.
    for y, inward in ((POD_S+.45, 1.1), (POD_N-.45, -1.1)):
        slab(m, SEAM, STEP, y-.35, y+.35, DECK, .95, WHITE)
        if m.detail:
            slab(m, SEAM+3, WEST-3, y+inward-.5, y+inward+.5, DECK, 1.3, GREEN)
    n = 32 if m.detail else 14
    m.column(VOID, -2, DECK, 9.5, .18, SHADE, n)
    m.cap(circle(VOID, -2, 9, n), DECK+.24, water("3fb4dc"))
    for x in (-46.6, -25.5):
        for y in (-14.6, 12):
            m.box(x, y, DECK, 2.1, 2.1, .9, "6d4434")
            m.tree(x, y, DECK+.8, 6.5, "palm")
    if m.detail:
        for i in range(10):
            for y in (-13.9, 10):
                m.box(-43+i*1.55, y, DECK+.25, .65, 1.8, .12, "8f9698")
    for x in (-44, -32, -20, -8, 5):
        m.light(x, POD_S+1.4, 4.8, 6, "ffd9a0")
        m.light(x, POD_N-1.4, 4.8, 6, "ffd9a0")
    m.light(VOID, -2, DECK+1.2, 11, "7fd6f2")


def tower(m):
    body = [(WEST, WALL_S), (UPPER, WALL_S), (UPPER, WALL_N), (WEST, WALL_N)]
    m.cap(body, ROOF, "cbccc7")
    south, east, north, west = m.walls(body)
    for wall in (south, north):
        wall.panel(wall.length/2, DECK, wall.length, ROOF-DECK, TEAL, 0)
    west.panel(west.length/2, DECK, west.length, ROOF-DECK, WHITE, 0)
    east.panel(east.length/2, TERRACE, east.length, ROOF-TERRACE, WHITE, 0)

    bay = (STEP-WEST)/4
    height = ROOF-DECK
    for j, (wall, front) in enumerate(((south, EDGE_S), (north, EDGE_N))):
        out = abs(front-(WALL_S if j == 0 else WALL_N))
        side = -1 if j == 0 else 1
        mid = (front + (WALL_S if j == 0 else WALL_N))/2
        at = (lambda x: x-WEST) if j == 0 else (lambda x: UPPER-x)
        for i in range(5):
            x = min(max(WEST+i*bay, WEST+.22), STEP-.22)
            m.box(x, mid, DECK, .44, out, height, WHITE, bottom=False)
        for i in range(4):
            m.box(WEST+(i+.5)*bay, mid-side*(out/2-.08), DECK, .8, .22, height, PIER,
                  top=False, bottom=False)
        for f in range(FLOORS+1):
            z = FIRST+f*PITCH
            major = f % 4 == 0
            if f == FLOORS:
                z = ROOF-.5
            h = .5 if major else .2
            if m.detail:
                slab(m, WEST, STEP, min(front, mid-side*out/2), max(front, mid-side*out/2),
                     z-h, h, WHITE if major else SHADE)
            else:
                a, b = (WEST, STEP) if j == 0 else (STEP, WEST)
                low = z-(h if major else .3)
                high = z if major else z+.25
                m.quad((a, front, low), (b, front, low), (b, front, high), (a, front, high),
                       WHITE if major else SHADE)
                if f == FLOORS:
                    m.quad((a, front, z), (b, front, z), (b, mid-side*out/2, z),
                           (a, mid-side*out/2, z), WHITE)
            if f == FLOORS:
                continue
            a, b = (WEST, STEP) if j == 0 else (STEP, WEST)
            y = front-side*.09
            if m.detail:
                m.box((a+b)/2, y, z+1.0, abs(b-a), .07, .07, metal("c9d0cf"))
                m.quad((a, y, z+.08), (b, y, z+.08), (b, y, z+.98), (a, y, z+.98),
                       clear_glass("a8d4d0"))
            spots = []
            for i in range(4):
                c = WEST+(i+.5)*bay
                spots += [at(c-2.35), at(c+1.55), at(c+2.95)]
            panes(m, wall, j, f, spots, z+.12, 1.28, 2.2)

    # The white wall over the pool has two regular rows and staggered ones.
    centre = west.length/2 - .2
    drift = (5.2, 5.2, 6.9, 6.9, 8.7, 8.7, 7.4, 5.9)
    for f in range(FLOORS):
        z = FIRST+f*PITCH+.75
        d, e = drift[f % 8], drift[(f*3+2) % 8]
        for i, s in enumerate((centre-2, centre+2, centre-d, centre+e)):
            light = occupied(5, f, i)
            west.panel(s, z, 1.45, 1.35, light or PANE, .05)
    if m.detail:
        for s in (.9, west.length-.9):
            west.panel(s, DECK+.7, .8, height-1.5, DARK, .05)


def end_bay(m):
    """The lower wing on Brickell Avenue, with balconies on three bays."""
    ring = [(STEP, END_S), (22.4, END_S), (22.4, END_N), (STEP, END_N)]
    south, _, north, _ = m.walls(ring)
    for wall in (south, north):
        wall.panel(wall.length/2, 6.6, wall.length, TERRACE-6.6, WHITE, 0)
    m.wall((22.4, END_S), (22.4, END_N)).panel(
        (END_N-END_S)/2, 6.6, END_N-END_S, TERRACE-6.6, TEAL, 0)
    m.cap(ring, TERRACE, WOOD)
    # Tall shop glazing under the first balcony.
    slab(m, STEP, 22.8, END_S+.5, END_N-.5, 0, 6.6, DARK)
    slab(m, STEP, 24.1, END_S, END_N, 6.2, 1.0, WHITE)
    for y in (END_S+.4, -12.9, -9.2, -5.5, -1.45, 2.6, 7.2, END_N-.35):
        m.box(23.6, y, 0, .55, .55, 6.2, WHITE, top=False, bottom=False)
    for x in (13, 18):
        for y in (END_S+.3, END_N-.3):
            m.box(x, y, 0, .6, .5, 6.2, WHITE, top=False, bottom=False)

    # Projecting glass corner and full-height fins.
    slab(m, 21.7, EAST, END_S, -12.9, 7.2, TERRACE-7.2, TEAL)
    fins = (-12.9, -5.5, 2.6, END_N-.25)
    for y in fins:
        m.box(23.25, y, 7.2, 1.8, .5, TERRACE-7.2, WHITE, bottom=False)
    front = m.wall((22.4, END_S), (22.4, END_N))
    for f in range(-9, 31):
        z = FIRST+f*PITCH
        if z > TERRACE-1:
            break
        if m.detail:
            slab(m, 22.4, 24.05, -12.9, END_N, z-.22, .22, WHITE)
            y0, y1 = -12.7, END_N-.4
            m.quad((23.97, y0, z+.05), (23.97, y1, z+.05), (23.97, y1, z+.98), (23.97, y0, z+.98),
                   clear_glass("a8d4d0"))
            m.box(23.97, (y0+y1)/2, z+1, .07, y1-y0, .07, metal("c9d0cf"))
        else:
            m.quad((24.05, -12.9, z-.3), (24.05, END_N, z-.3), (24.05, END_N, z+.4),
                   (24.05, -12.9, z+.4), WHITE)
        # White bands around the glass corner.
        m.quad((21.7, END_S-.05, z-.3), (EAST+.05, END_S-.05, z-.3),
               (EAST+.05, END_S-.05, z+.35), (21.7, END_S-.05, z+.35), WHITE)
        m.quad((EAST+.05, END_S-.05, z-.3), (EAST+.05, -13.15, z-.3),
               (EAST+.05, -13.15, z+.35), (EAST+.05, END_S-.05, z+.35), WHITE)
        spots = []
        for a, b in zip(fins, fins[1:]):
            c = (a+b)/2-END_S
            spots += [c-2.2, c-.5, c+2.3]
        panes(m, front, 2, f+20, spots, z+.12, 1.5, 2.2)
        for j, wall in ((3, south), (4, north)):
            s = [2.6, 5.6, 9.2] if j == 3 else [3.4, 6.3, 9.2]
            if not m.detail:
                wall.panel(5.95 if j == 3 else 6.3, z+.75, 8.3, 1.4, DARK, .03)
            panes(m, wall, j, f+20, s, z+.75, 2.3, 1.4, tint=DARK)


def crown(m):
    # Parapet over the main tower, joined to the canopy.
    for y in (-15.1, 12.65):
        slab(m, WEST, UPPER, y-.25, y+.25, ROOF, TOP-ROOF, WHITE)
        slab(m, WEST, UPPER, *sorted((y, WALL_S if y < 0 else WALL_N)), ROOF-.12, .12, WHITE)
    slab(m, UPPER-.4, UPPER, -14.85, 12.4, ROOF, TOP-ROOF, WHITE)

    # Open frame above the lower pool terrace.
    low = 126.2
    slab(m, 21.9, 23.05, END_S, END_N, low, TOP-low, WHITE)
    for y in (END_S+.35, END_N-.35):
        slab(m, UPPER, 21.9, y-.35, y+.35, low, TOP-low, WHITE)
        m.box(12.4, y, TERRACE, 1.2, .7, low-TERRACE, WHITE, top=False, bottom=False)
    for y in (-5.5, 2.6):
        slab(m, UPPER, 21.9, y-.3, y+.3, low+.5, TOP-low-.5, WHITE)
    for y in (END_S+.35, -5.5, 2.6, END_N-.35):
        m.box(22.47, y, TERRACE, 1.15, .7, low-TERRACE, WHITE, top=False, bottom=False)
    m.column(16.9, -1.45, TERRACE, 3.4, .3, SHADE, 20 if m.detail else 8)
    m.cap(circle(16.9, -1.45, 3.0, 20 if m.detail else 8), TERRACE+.36, water("4cc0dc"))
    m.light(16.9, -1.45, TERRACE+1, 5, "9fe0ee")
    inner = m.wall((UPPER, WALL_S), (UPPER, WALL_N))
    for i, s in enumerate((2.3, 6.5, 11.4, 15.2, 20, 24.6)):
        inner.panel(s, TERRACE+.1, 2.2, 2.4, LIT[0] if i in (1, 4) else PANE, .05)
        inner.panel(s, TERRACE+3.6, 2.2, 1.6, PANE, .05)
    if m.detail:
        inner.panel(8.9, TERRACE+.1, 2, 3.2, WOOD, .06)
        inner.panel(17.6, TERRACE+.1, 2, 3.2, WOOD, .06)
        for y in (-11.5, 8.6):
            for i in range(4):
                m.box(14+i*1.5, y, TERRACE+.25, .65, 1.8, .14, "fbfaf5")
            slab(m, 20.9, 21.7, y-2, y+2, TERRACE, 1.7, GREEN)
        m.quad((23.5, END_S+.4, TERRACE), (23.5, END_N-.4, TERRACE),
               (23.5, END_N-.4, TERRACE+1.1), (23.5, END_S+.4, TERRACE+1.1), clear_glass("a8d4d0"))

    # Lidar places these plant rooms on the roof.
    m.box(-1, -.2, ROOF, 20.8, 8.4, 3.3, "e3e3de")
    m.box(-16.5, -1.7, ROOF, 6.2, 7.8, 4.1, "c4c8c7")
    m.column(-16.5, -1.7, ROOF+4.1, 2.2, .2, "4b5356", 14 if m.detail else 8)
    for x, w in ((-9.8, 10.8), (3.7, 11.4)):
        m.box(x, -10.5, ROOF, w, 3.8, 2.8, "dcddd8")
    m.box(-7.7, 6.8, ROOF, 6.8, 2.2, 1.8, metal("aab1b2"))
    if m.detail:
        m.box(5, 7.6, ROOF, 4.6, 1.4, 1.7, metal("aab1b2"))
        for x in (-13, -9.8, -6.6, .5, 3.7, 6.9):
            m.column(x, -10.5, ROOF+2.8, .8, .22, "596164", 10)
        for a in (0, pi/2):
            m.box(-16.5, -1.7, ROOF+4.31, 4, .22, .08, "9ea6a7", angle=a)


def canopy(m):
    """Roof joining the towers, around the oculus."""
    n = 36 if m.detail else 16
    low, high = 126.0, TOP-.1
    ring = [(SEAM, -14.9), (WEST, -14.9), (WEST, 12.9), (SEAM, 12.9)]
    hole = circle(VOID, -1.4, 11, n)[::-1]
    m.cap(ring, high, WHITE, holes=(hole,))
    soffit(m, ring, low, SHADE, (hole,))
    for i in (0, 2, 3):
        a, b = ring[i], ring[(i+1) % 4]
        m.quad((*a, low), (*b, low), (*b, high), (*a, high), WHITE)
    m.sides(hole, low, hole, high, washed("fff0cf"))


def build(m):
    podium(m)
    tower(m)
    end_bay(m)
    crown(m)
    canopy(m)
