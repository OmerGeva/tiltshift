"""A limestone flatiron with a dark, notched back and a low library wing."""
from math import hypot
from art import ashlar, edges, glass, metal, pavers, warm

PLACE = dict(name="One Clinton", at=[-73.99154394, 40.69573931], angle=12.987,
             group="tower", order=148, detail=84, view=[12, 5, 67.5, 17.47, 58, -128],
             anchor=[12, 5, 125], replace=[[7.2, -7.65, 9, 9]])

TOP = 125
BASE = 7.6
FLOOR = (TOP-BASE)/37
GROUPS = (3, 3, 4, 2, 3, 3, 4, 2, 3, 3, 3)
LOWER, UPPER = 22, 30          # the open terrace lies between these floors
DECK = TOP-2*FLOOR+.6          # hidden behind the louvred crown
RECESS = .42

STONE = ashlar("ede4d5")
SHADE = ashlar("d9cdbb")
BRONZE = "665950"
SLATE = "747779"
PANE = glass("70909f")
ROOM = warm("a5a08e")

# Counted bays times a 2.5 m module, 2.4 m on Clinton Street, set two metres
# inside the surveyed Cadman Plaza line. The west face follows the survey line.
BAY = 2.5
LINE = (15.2, 36.4), (-25.8, -28.1)
STREET = hypot(LINE[1][0]-LINE[0][0], LINE[1][1]-LINE[0][1])
DX, DY = (LINE[1][0]-LINE[0][0])/STREET, (LINE[1][1]-LINE[0][1])/STREET
NE, NW = (23.8, 32), (17.8, 32)
SE = (NE[0], NE[1]-18*BAY)
SOUTH = (SE[0]-4*BAY, SE[1])
WEST = (NW[0]+17*2.4*DX, NW[1]+17*2.4*DY)
FOLD = (WEST[0]+5*2.75, WEST[1]-1.5)
STONE_PIER = 1.02


def toward(a, b, distance):
    k = distance/hypot(b[0]-a[0], b[1]-a[1])
    return a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(qx-x, qy-y)
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (qx-x)/b, (qy-y)/b
        k = d/(1+ux*vx+uy*vy)
        out.append((x-k*(uy+vy), y+k*(ux+vx)))
    return out


def grid(length, bays, size):
    """Evenly spaced piers, flush with both ends."""
    return [(size/2+(length-size)*i/bays, size) for i in range(bays+1)]


def pier(w, s, size, z, top, paint, depth=RECESS):
    w.panel(s, z, size, top-z, paint, 0)
    if w.model.detail:
        for a, b, e in ((-depth, 0, s+size/2), (0, -depth, s-size/2)):
            w.model.quad(w.pt(e, z, b), w.pt(e, z, a), w.pt(e, top, a), w.pt(e, top, b), paint)


def belt(w, z, height, paint, out=.01, depth=RECESS):
    w.panel(w.length/2, z, w.length, height, paint, out)
    if w.model.detail:
        for h, a, b in ((z, -depth, out), (z+height, out, -depth)):
            w.model.quad(w.pt(0, h, a), w.pt(w.length, h, a),
                         w.pt(w.length, h, b), w.pt(0, h, b), paint)


def rooms(w, piers, floors, z, step, sill, height, seed):
    """The same few occupied bays at both levels of detail."""
    for k in floors:
        for j, ((a, p), (b, q)) in enumerate(zip(piers, piers[1:])):
            if (k*k*7+j*j*11+k*j*5+k*3+j*13+seed*17) % 23 < 3:
                w.panel((a+p/2+b-q/2)/2, z+k*step+sill, b-a-(p+q)/2-.12, height,
                        ROOM, -RECESS+.05)


def stone_wall(m, w, piers, seed, floors=range(35), z=-3.4, top=TOP, crown=True):
    """Bronze spandrels recessed behind piers, tied by belts every 2-4 floors."""
    joints, k = {0}, 0
    for n in GROUPS:
        k += n
        joints.add(k)
    for k in range(37):
        h = BASE+k*FLOOR
        if h < z-.1 or h > top-.5 or (k not in floors and k not in joints):
            continue
        if k in joints:
            belt(w, h-.55, 1.1, STONE)
        elif k in floors:
            w.panel(w.length/2, h-.48, w.length-.6, .96, BRONZE, -.2)
    for s, size in piers:
        pier(w, s, size, z, top, STONE)
    if crown:
        w.panel(w.length/2, BASE+35*FLOOR-.5, w.length-.6, 2*FLOOR, BRONZE, -.24)
        if m.detail:
            for j in range(1, 9):
                w.panel(w.length/2, BASE+35*FLOOR+j*.62, w.length-.6, .13, "8b7d70", -.21)
        belt(w, TOP-.95, .95, STONE)
    rooms(w, piers, floors, BASE, FLOOR, .62, FLOOR-1.24, seed)


def slate_wall(m, w, bays, floors, z, top, seed, crown=False):
    piers = grid(w.length, bays, 1.2)
    for k in floors:
        h = BASE+k*FLOOR
        w.panel(w.length/2, max(z, h-.7), w.length-.3, 1.4, SLATE, -.06)
    for s, size in piers:
        pier(w, s, size, z, top, SLATE)
    if crown:
        w.panel(w.length/2, BASE+35*FLOOR+.6, w.length-.6, 2*FLOOR-1.3, BRONZE, -.24)
    belt(w, top-.75, .75, SLATE)
    rooms(w, piers, [k for k in floors if k < 35], BASE, FLOOR, .75, FLOOR-1.5, seed)


def parapet(m, ring, deck, top, paint, floor, thick=.55):
    """An open roof with a solid rim."""
    inner = inset(ring, thick)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), paint)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), paint)
    m.cap(inner, deck, floor)


def tower(m):
    length = hypot(NW[0]-WEST[0], NW[1]-WEST[1])
    clinton = grid(length, 17, STONE_PIER)
    short = toward(NW, WEST, clinton[-2][0]+STONE_PIER/2)
    # The fold slides along one straight rear wall as the blocks step.
    back = hypot(SOUTH[0]-FOLD[0], SOUTH[1]-FOLD[1])
    low, high = toward(FOLD, SOUTH, BAY), toward(SOUTH, FOLD, back+BAY)
    ends = BASE+LOWER*FLOOR+.55, BASE+UPPER*FLOOR-.55
    levels = [(-3.4, ends[0], WEST, low, 6, range(LOWER)),
              (ends[0], ends[1], short, high, 4, range(LOWER, UPPER)),
              (ends[1], TOP, WEST, FOLD, 5, range(UPPER, 37))]
    for i, (z, top, west, fold, bays, floors) in enumerate(levels):
        ring = [NE, NW, west, fold, SOUTH, SE]
        body = inset(ring, RECESS)
        m.sides(body, z, body, top-.1, PANE)
        w = m.wall(NW, west)
        stone_wall(m, w, clinton if i != 1 else clinton[:-1], 2,
                   [k for k in floors if k < 35], z, top, i == 2)
        start = max(z, BASE)
        slate_wall(m, m.wall(west, fold), bays, floors, start, top, 5, i == 2)
        slate_wall(m, m.wall(fold, SOUTH), (2, 4, 3)[i], floors, start, top, 7, i == 2)
        if i == 0:
            m.cap(ring, top, pavers("b9b2a7"))
        if i == 2:
            m.cap(ring[::-1], z, "5b5e61")
            parapet(m, ring, DECK, TOP, STONE, "bcb8b1")
    if m.detail:
        # A glass guard at the open terrace.
        a, b = toward(WEST, low, .4), toward(low, WEST, .4)
        m.rail([(*a, ends[0]+1.05), (*b, ends[0]+1.05)], .05, metal("6a7078"), 4)

    # One narrow, one broad and one narrow opening on the sharp north end.
    prow = m.wall(NE, NW)
    n = prow.length
    stone_wall(m, prow, [(.48, .96), (n/2-1.04, .38), (n/2+1.04, .38), (n-.48, .96)], 3)
    east = m.wall(SE, NE)
    stone_wall(m, east, grid(east.length, 18, STONE_PIER), 1)
    south = m.wall(SOUTH, SE)
    stone_wall(m, south, grid(south.length, 4, STONE_PIER), 4)
    # The double-height reading room at the corner.
    for w, bays in ((prow, [(n/2, 1.6)]), (east, [(east.length-1.75-2.39*j, 1.2) for j in (0, 2)])):
        for s, size in bays:
            w.panel(s, .5, size, 6.2, ROOM, -RECESS+.05)


def rooftop(m):
    """Everything here stops below the crown."""
    grey, pale = "9aa0a3", "c9cac6"
    m.box(18, 12, DECK, 5, 14, 4, pale, top="dadad5", bottom=False)
    m.box(13, 12, DECK, 2.5, 10, 3, grey, top="c8c5bd", bottom=False)
    n = 14 if m.detail else 8
    for x in (4, 8.5):
        m.column(x, 3, DECK, 1.9, 4, "ad8761", n, cap=False)
        m.column(x, 3, DECK+4, 2.1, 1.2, "c2a27a", n, 0, cap=False)
    m.box(18.5, -6, DECK, 4.5, 8, 3.5, metal("8d989c"), bottom=False)
    for y in (-8, -4):
        m.column(18.5, y, DECK+3.5, 1.7, .4, "56636a", n)
        if m.detail:
            m.column(18.5, y, DECK+3.9, .5, .12, pale, 8)
    if m.detail:
        for x, y in ((17, 7), (19, 10), (17, 14), (19, 17)):
            m.box(x, y, DECK+4, 1.5, 1.5, .8, grey, bottom=False)


def clinton_wing(m):
    """Four storeys facing the row houses, from the lobby to the party wall."""
    # The lobby starts five bays back from the point. The depth is an estimate.
    north, south = toward(*LINE, 12.5), LINE[1]
    ring = [(north[0]-5*DY, north[1]+5*DX), north, south, (-13, -36), (-8, -36.1), (5, -4)]
    top, first, step = 16.5, 5.9, 3.35
    body = inset(ring, RECESS)
    m.sides(body, -3.4, body, top-.1, PANE)
    parapet(m, ring, top-.7, top, STONE, pavers("bdb6aa"), .4)
    walls = m.walls(ring)
    for i, bays, paint in ((0, 2, STONE), (1, 21, STONE), (4, 11, SHADE)):
        w = walls[i]
        piers = grid(w.length, bays, 1.2)
        for j in range(3):
            belt(w, first+j*step-.5, 1, paint)
        belt(w, top-1.05, 1.05, paint)
        for s, size in piers:
            pier(w, s, size, -3.4, top, paint)
        w.panel(w.length/2, 3.9, w.length-.6, .45, BRONZE, -.2)
        rooms(w, piers, range(3), first, step, .5, step-1, i+8)
    for i in (2, 3):
        w = walls[i]
        w.panel(w.length/2, -3.4, w.length, top+3.4, SHADE, 0)
    # Lobby and two shops, separated by dark bays.
    walls[0].panel(walls[0].length/2+.3, .3, 1.8, 3.3, ROOM, -.3)
    pitch = (walls[1].length-1.2)/21
    for j in (4, 9, 10, 16):
        walls[1].panel(.6+pitch*(j+.5), .4, pitch-1.35, 3.3, ROOM, -.3)


def library(m):
    """The projecting single-storey colonnade on Cadman Plaza West."""
    top = 7
    end = NE[1]-4*BAY
    ring = [(-10, -36.1), (25.8, -36.4), (25.8, end), (22, end), (4, -3)]
    body = inset(ring, RECESS)
    m.sides(body, -3.4, body, top-.1, PANE)
    parapet(m, ring, top-.45, top, STONE, pavers("beb7ab"), .35)
    walls = m.walls(ring)
    walls[0].panel(walls[0].length/2, -3.4, walls[0].length, top+3.4, SHADE, 0)
    for w, bays in ((walls[1], 34), (walls[2], 2)):
        piers = grid(w.length, bays, .5)
        for s, size in piers:
            pier(w, s, size, -3.4, top, STONE)
        belt(w, top-.6, .6, STONE)
        for j, ((a, _), (b, _)) in enumerate(zip(piers, piers[1:])):
            if j % 7 in (1, 4, 5):
                w.panel((a+b)/2, .4, b-a-.62, 5.4, ROOM, -RECESS+.05)
    e = walls[1]
    e.box(31, 3.6, 7.2, 2, .4, BRONZE, .9)
    if m.detail:
        rail = metal("5b5f62")
        m.rail([(25.5, -36, top+1), (25.5, end-.3, top+1)], .045, rail, 4)
        for j in range(20):
            m.box(25.5, -36+j*(end+35.7)/19, top, .07, .07, 1, rail, bottom=False)
    # Angular planting beds between the paths of the shared terrace.
    z = top-.45
    beds = [[(-1, -33.6), (8.5, -33.8), (4.5, -27)], [(12, -34), (22.6, -34.2), (22.6, -27.5), (15.5, -26.5)],
            [(1.5, -25), (6.5, -25.6), (9.5, -18), (4, -16)], [(12.5, -23.8), (22.6, -24.4), (22.6, -16), (14.5, -15)]]
    for bed in beds:
        m.prism(bed, z, z+.5, "a39b8d", "6f9660")
    for x, y in ((3.8, -31.5), (18.5, -31), (5.6, -20.8), (18.2, -20)):
        m.tree(x, y, z+.5, 4.2, "oak")


def build(m):
    library(m)
    clinton_wing(m)
    tower(m)
    rooftop(m)
