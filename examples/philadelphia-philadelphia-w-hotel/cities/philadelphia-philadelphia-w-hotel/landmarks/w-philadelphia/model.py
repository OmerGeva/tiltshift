"""W Philadelphia and Element Philadelphia, 1439-1441 Chestnut Street.

Walls, terraces, crown and floor lines follow USGS lidar flown after the tower
was finished. Survey coordinates (u east, v north along the street grid) are
shifted by at() so the podium is centred on the origin. Chestnut Street lies
on the negative Y side.
"""
from zlib import crc32

from art import ashlar, clear_glass, edges, glass, leaf, lit, metal, warm, water
from shapely.geometry import box
from shapely.ops import unary_union

PLACE = dict(
    name="W Philadelphia",
    at=[-75.16500237, 39.95121261],
    angle=-9.19,
    group="building",
    view=[0, 0, 86, 17.5, 58, -24],
    detail=52,
    anchor=[16, -8, 177],
    replace=[[[-36.3, -14.4], [36.4, -14.4], [36.4, 11.7], [30.4, 11.7], [30.4, 14.5], [-36.3, 14.5]]],
    lot=dict(ground=[-37.3, -15.4, 36.7, 14.7], surface="plaza"),
)

CU, CV = 23.1, 16.4
DECK, STONE, CROWN = 28.8, 41.0, 166.9
# Element rooms, the transfer storey at 105 m, W rooms, then taller terrace floors.
FLOORS = ([33.7, 37.8, 41.6] + [44.8+i*2.872 for i in range(22)]
          + [109.3+i*2.875 for i in range(12)] + [144.1, 147.7, 151.3, 154.9, 158.7, 162.3])

GLASS, SIDE = glass("4c7899"), glass("587f9a")
PALE = glass("9cc3d3")
LINE = metal("bcc7cd")
LIME = ashlar("cdbfa8")
TRIM = "a99f90"
DARK = metal("33373d")
FOLD = metal("454a51")
WELL = "6d6c69"
PAVE = "a3a19b"
SEDUM = leaf("86734f")
ROOM = warm("7f97a3")
LED = lit("f7efdc")

S, W, E, N = 2.25, -3.4, 54.0, 23.5
# Terrace roofs: west, south, east, north, height.
STEPS = [
    (W, S, .6, 6.9, 147.8), (W, 6.9, .6, 11.2, 151.4), (W, 11.2, 4.7, 23.1, 155.0),
    (.6, 4.2, 4.7, 11.2, 155.0), (.6, S, 6.2, 4.2, 151.4), (6.2, S, 9.9, 4.2, 147.8),
    (4.7, 4.2, 9.9, 6.0, 155.0), (9.9, S, 15.1, 6.0, 158.8), (15.1, S, 18.4, 4.2, 151.4),
    (15.1, 4.2, 18.4, 6.0, 155.0), (18.4, S, 35.6, 4.5, 162.4),
    (4.7, 16.9, 18.5, N, 162.4), (49.9, S, E, 6.5, 155.0), (49.9, 6.5, E, 11.2, 162.4),
]
# Dark screens stand around open equipment wells.
SCREENS = [
    (4.7, 6.0, 18.4, 16.9, 171.2), (18.4, 4.5, 27.1, 15.8, 172.6), (27.1, 4.5, 32.0, 15.8, 174.6),
    (32.0, 4.5, 35.6, 15.8, 172.8), (35.6, 11.2, 45.6, 15.8, 172.2),
    (35.6, S, 49.9, 11.2, 176.4), (45.6, 11.2, E, 23.1, 174.9),
]
GREEN = (18.4, 15.8, 45.6, N, 175.7)
# Glass bays that push out, as west, east, bottom and top.
SOUTH = [
    (W, .6, 105.1, 132.3), (5.0, 9.5, 105.1, 120.8), (13.8, 18.3, 105.1, 115.0),
    (18.5, 23.0, 115.0, 135.2), (11.0, 15.1, 126.5, 147.7), (.8, 5.2, 132.3, 147.7),
    (23.0, 27.2, 132.3, 147.7), (32.0, 36.0, 135.2, 147.7), (45.8, 49.8, 132.3, 144.1),
    (41.0, 46.2, 144.1, 154.9), (20.2, 24.7, 147.7, 158.7), (28.8, 33.2, 147.7, 158.7),
    (37.6, 42.4, 154.9, 165.0),
]
WEST = [(8.2, 14.0, 105.1, 132.3), (S, 6.9, 132.3, 144.1), (17.0, 23.0, 132.3, 151.3)]
NORTH = [(W, 4.9, DECK, 109.3), (45.1, E, DECK, 109.3), (45.1, 50.0, 120.8, 144.1)]


def at(u, v):
    return u-CU, v-CV


def rect(u0, v0, u1, v1):
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]


def block(m, u0, v0, u1, v1, z, top, paint, cap=None, under=False):
    m.prism(rect(u0, v0, u1, v1), z, top, paint, cap, bottom=under)


def lights_on(a, b, c):
    """A fixed scatter of occupied rooms, shared by both detail levels."""
    return crc32(f"{a}/{b}/{c}".encode()) % 100 < 19


def glazed(m, a, b, z0, z1, face, tint, hidden=()):
    """One plane of curtain wall. Floor edges are continuous, rooms are not."""
    wall = m.wall(a, b)
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)
    if wall.length < 1.2:
        return
    n = max(1, round(wall.length/4.46))
    step = wall.length/n
    lines = [z for z in FLOORS if z0-.1 <= z < z1-.5]
    # Far away, every third edge keeps the rhythm without shimmer.
    for z in lines:
        if m.detail or FLOORS.index(z) % 3 == 2:
            wall.panel(wall.length/2, z-.17, wall.length, .36 if m.detail else .5, LINE, .07)
    if step < 2.4:
        return
    for i in range(n):
        s = (i+.5)*step
        if m.detail:
            side = -1 if (i+face) % 2 else 1
            # Narrow pale panes run for a few floors, then change side.
            stops = [z0] + lines[2+(i*3+face) % 4::4] + [z1]
            for j, (low, high) in enumerate(zip(stops, stops[1:])):
                way = side if (i*2+j*3+face) % 5 < 3 else -side
                if high-low > .5 and (i+j*2) % 7 != 5:
                    wall.panel(s+way*step*.33, low, step*.19, high-low, PALE, .025)
            wall.panel(i*step+.06, z0, .11, z1-z0, LINE, .055)
            wall.panel(s-side*step*.12, z0, .07, z1-z0, DARK, .045)
        along_street = wall.pt(s, 0)[0 if face in (0, 2) else 1]
        cell = round(along_street/2.23)
        for z in lines:
            top = min((f for f in FLOORS if f > z+.1), default=z+3.4)
            if top > z1+.3 or not lights_on(round(z*1.7), cell, face):
                continue
            if any(p-.8 < along_street < q+.8 and lo-.2 < z < hi-.2 for p, q, lo, hi in hidden):
                continue
            shift = step*(.02 if (cell+round(z)) % 3 else -.2)
            wall.panel(s+shift, z+.24, step*(.34 if cell % 2 else .46), top-z-.5, ROOM, .04)


def bays(m):
    for u0, u1, z, top in SOUTH:
        x0, y0 = at(u0, S-.45)
        x1, y1 = at(u1, S)
        glazed(m, (x0, y0), (x1, y0), z, top, 0, GLASS)
        returns(m, [((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))], z, top)
        lids(m, x0, y0, x1, y1, z, top)
    for v0, v1, z, top in WEST:
        x0, y0 = at(W-.45, v0)
        x1, y1 = at(W, v1)
        glazed(m, (x0, y1), (x0, y0), z, top, 3, SIDE)
        returns(m, [((x0, y0), (x1, y0)), ((x1, y1), (x0, y1))], z, top)
        lids(m, x0, y0, x1, y1, z, top)
    for u0, u1, z, top in NORTH:
        x0, y0 = at(u0, 23.1 if z > 110 else N)
        x1, y1 = at(u1, 24.2)
        if z > 30:
            glazed(m, (x1, y1), (x0, y1), z, top, 2, SIDE)
        else:
            glazed(m, (x1, y1), (x0, y1), STONE, top, 2, SIDE)
            m.quad((x1, y1, z), (x0, y1, z), (x0, y1, STONE), (x1, y1, STONE), LIME)
        returns(m, [((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))], z, top)
        lids(m, x0, y0, x1, y1, z, top)


def returns(m, pairs, z, top):
    for a, b in pairs:
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), SIDE)


def lids(m, x0, y0, x1, y1, z, top):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(ring, top, LINE)
    m.quad(*[(*p, z) for p in ring[::-1]], DARK)


def tower(m):
    cells = STEPS + SCREENS + [GREEN]
    levels = [STONE] + sorted({c[4] for c in STEPS}) + [CROWN]
    x_hide = [(at(a, 0)[0], at(b, 0)[0], lo, hi) for a, b, lo, hi in SOUTH]
    y_hide = [(at(0, a)[1], at(0, b)[1], lo, hi) for a, b, lo, hi in WEST]
    n_hide = [(at(a, 0)[0], at(b, 0)[0], lo, hi) for a, b, lo, hi in NORTH]
    for z, top in zip(levels, levels[1:]):
        solid = unary_union([box(*c[:4]) for c in cells if c[4] > z+.1]).simplify(.01)
        for part in getattr(solid, "geoms", [solid]):
            ring = list(part.exterior.coords)[:-1]
            if not part.exterior.is_ccw:
                ring.reverse()
            for a, b in edges(ring):
                face = 0 if b[0]-a[0] > .01 else 2 if a[0]-b[0] > .01 else 1 if b[1] > a[1] else 3
                hide = {0: x_hide if a[1] < 3 else (), 2: n_hide, 3: y_hide if a[0] < -3 else ()}.get(face, ())
                glazed(m, at(*a), at(*b), z, top, face, GLASS if face == 0 else SIDE, hide)
    for u0, v0, u1, v1, z in STEPS:
        m.cap(rect(u0, v0, u1, v1), z, PAVE)
        if m.detail and v0 < 3:
            a, b = at(u0+.12, v0+.12), at(u1-.12, v0+.12)
            m.quad((*a, z), (*b, z), (*b, z+1.1), (*a, z+1.1), clear_glass("b4d3dc"))
    m.box(*at(.3, 17.6), 155.0, 5.9, 9.6, .16, SEDUM, bottom=False)
    if m.detail:
        a, b = at(18.3, N-.12), at(4.9, N-.12)
        m.quad((*a, 162.4), (*b, 162.4), (*b, 163.5), (*a, 163.5), clear_glass("b4d3dc"))
        # Terrace furniture and planters seen in the overhead view.
        for u, v, z in [(-2, 4, 147.8), (3, 3.2, 151.4), (12.6, 3.6, 158.8), (21, 3.3, 162.4),
                        (25.4, 3.3, 162.4), (33.3, 3.3, 162.4), (51.8, 4, 155.0)]:
            x, y = at(u, v)
            m.box(x, y, z, 1.5, .8, .45, "7b6a5d", bottom=False)
            m.dome(x+1.3, y, z, .42, .9, leaf("5d7b49"), 6, 2)
        for u in (8.5, 10.5, 13, 15.2):
            m.box(*at(u, 18.6), 162.4, 1.5, 1, .9, "75675a", bottom=False)


def crown(m):
    for i, (u0, v0, u1, v1, top) in enumerate(SCREENS):
        ring, hole = rect(u0, v0, u1, v1), rect(u0+.35, v0+.35, u1-.35, v1-.35)
        m.sides(ring, CROWN, ring, top, DARK)
        m.sides(hole[::-1], CROWN+.3, hole[::-1], top, WELL)
        m.cap(ring, top, "8b9094", [hole])
        m.cap(hole, CROWN+.3, "8d8678")
    # Planted roof over the north rooms.
    u0, v0, u1, v1, top = GREEN
    block(m, u0, v0, u1, v1, CROWN, top, DARK, "c7c3b8")
    m.box(*at(32, 19.7), top, 24.6, 5.4, .16, leaf("7c8250"), bottom=False)
    m.box(*at(31, 18.6), top+.16, 18, .9, .06, "c7c3b8", bottom=False)
    # The folded metal skin drops to different heights over the glass.
    for u0, u1, v, low, top in [(5.0, 8.4, 6.0, 163.3, 171.2), (10.2, 13.0, 6.0, 165.2, 171.2),
                                (14.6, 18.1, 6.0, 163.3, 171.2), (18.8, 22.4, 4.5, 164.6, 172.6),
                                (24.0, 26.8, 4.5, 165.7, 172.6), (27.4, 31.6, 4.5, 163.4, 174.6),
                                (32.8, 35.3, 4.5, 165.0, 172.8)]:
        block(m, u0, v-.38, u1, v, low, top, FOLD, under=True)
        x, y = at(u0+(u1-u0)*.5, v-.43)
        m.quad((x-.15, y, low), (x+.15, y, low), (x+.15, y, top-.1), (x-.15, y, top-.1), LED)
    # Blank sign panel and its frame. Lettering is deliberately absent.
    block(m, 35.8, S-.42, 49.8, S, 165.0, 176.4, DARK, under=True)
    face = m.wall(at(39.4, S-.42), at(49.2, S-.42))
    face.panel(face.length/2, 165.7, face.length, 10.1, FOLD, .05)
    for s in (0, face.length):
        face.panel(s, 165.3, .2, 10.9, LED, .09)
    for z in (165.7, 175.7):
        face.panel(face.length/2, z, face.length, .14, "7c8389", .08)
    if m.detail:
        for i in range(1, 7):
            face.panel(face.length/2, 165.7+i*1.44, face.length, .05, DARK, .07)
    for a, b in [((49.9, 2.6), (49.9, 6.3)), ((E, 11.6), (E, 22.8))]:
        wall = m.wall(at(*a), at(*b))
        wall.panel(wall.length/2, 163.0 if a[0] == E else 155.4, wall.length, 11.8 if a[0] == E else 11.4, DARK, .1)
    rooftop(m)


def rooftop(m):
    deck = CROWN+.3
    for u0, v0, u1, v1, top in [(37.0, 3.2, 41.3, 10.0, 176.1), (46.5, 13.4, 50.7, 19.9, 176.2)]:
        block(m, u0, v0, u1, v1, deck, top, "b1b9be", "9da5aa")
        x, y = at((u0+u1)/2, (v0+v1)/2)
        m.column(x, y, top, 1.75, .16, "343a40", 14)
        for turn in range(3 if m.detail else 0):
            m.box(x, y, top+.17, 3.2, .34, .05, "c9d0d3", turn*1.047, bottom=False)
        m.column(x, y, top+.16, .4, .14, "d5dadc", 8)
    for u0, v0, u1, v1, top in [(6.2, 7.5, 12.2, 10.8, 169.8), (28.0, 7.4, 34.8, 10.0, 169.4),
                                (43.0, 4.4, 45.0, 10.2, 170.6), (47.0, 3.4, 48.8, 8.0, 170.2)]:
        block(m, u0, v0, u1, v1, deck, top, "aeb3b4", "c9cbc8")
        for i in range(round((u1-u0)/1.6) if m.detail and u1-u0 > 4 else 0):
            m.column(*at(u0+1+i*1.6, (v0+v1)/2), top, .58, .07, "3d4348", 8)
    # Open steel grating above the core, then the parked facade crane.
    block(m, 6.0, 11.2, 29.4, 14.6, 170.9, 171.15, "98999a", "a4a398", True)
    for i in range(8 if m.detail else 0):
        u = 6.2+i*2.9
        for v0, v1 in ((11.3, 14.5), (14.5, 11.3)):
            m.beam((*at(u, v0), 171.2), (*at(u+2.9, v1), 171.2), .09, "777b7d", 3)
    for v in (6.7, 9.2):
        m.box(*at(23, v), 171.5, 8, .3, .3, "c3c3be")
    for u in (30.6, 43.6):
        m.box(*at(u, 13.3), deck, .5, .5, 8.7, "d6dbdd", bottom=False)
    m.box(*at(37.3, 13.3), 175.9, 14.2, .9, 1.0, "d6dbdd")
    m.box(*at(41.2, 13.0), 174.3, 1.8, 3.8, 3.1, "e3e6e6")


def podium(m):
    body = [at(-13.2, S-.25), at(59.5, S-.25), at(59.5, 28.1), at(53.5, 28.1), at(53.5, 30.9), at(-13.2, 30.9)]
    m.prism(body, -.5, DECK, LIME, cap=False)
    m.cap(body, DECK, "8b7b68")
    # Slim east roof with pipe racks against the party wall.
    block(m, E, S-.25, 59.5, 28.1, DECK, 32.8, LIME, "77787a")
    for i in range(12 if m.detail else 4):
        m.box(*at(56.8, 3.2+i*(2.15 if m.detail else 7)), 32.8, 4.8, .22, .25, "c4c7c6", bottom=False)
    # Set-back pool bar, then the stone band under the first rooms.
    block(m, W+.7, 4.0, E, 22.9, DECK, 33.6, glass("4d5f69"), False)
    band = rect(W, S, E, N)
    m.sides(band, 33.6, band, STONE, LIME)
    m.quad(*[(*p, 33.6) for p in band[::-1]], TRIM)
    m.box(*at(33.8, S-.125), DECK, 40.4, .25, STONE-DECK, LIME)
    m.cap(rect(13.6, S-.25, E, S), STONE, TRIM)
    # Glazed upper lobby floors at the south-west, flush with the street wall.
    front = m.wall(at(W, S), at(13.6, S))
    front.panel(front.length/2, DECK, front.length, STONE-DECK, GLASS, .02)
    for z in (33.7, 37.8):
        front.panel(front.length/2, z-.17, front.length, .36, LINE, .07)
    for i in range(5):
        front.panel(i*front.length/4, DECK, .14, STONE-DECK, LINE, .08)
    for i, z in ((0, 29.2), (2, 34.1), (3, 29.2)):
        front.panel((i+.5)*front.length/4, z, 2.7, 3.2, ROOM, .05)
    # Louvres in the stone band.
    side = m.wall(at(W, N), at(W, S))
    for s in (4.8, 14.5):
        side.panel(s, 35.0, 4.6, 4.6, "4a4b4c", .04)
    back = m.wall(at(45, N), at(5, N))
    for i in range(5):
        back.panel(5+i*7.5, 35.0, 4.6, 4.6, "4a4b4c", .04)


def slot(wall, s, z, h, bright, width=.75):
    wall.panel(s, z, width, h, warm("7f8f94") if bright else glass("2c353b"), .05)


def street(m):
    south = m.wall(at(-13.2, S-.25), at(59.5, S-.25))

    def tall(s, width, z, top, occupied):
        """A full-height window between limestone piers."""
        south.panel(s, z, width, top-z, glass("3a4a54"), .04)
        for j, on in enumerate(occupied):
            if on:
                south.panel(s, z+.35+j*(top-z)/len(occupied), width-.3, (top-z)/len(occupied)-.8, ROOM, .06)
        if m.detail:
            south.panel(s, z, .1, top-z, DARK, .09)
            for j in range(1, 6):
                south.panel(s, z+j*(top-z)/6, width, .3 if j in (2, 4) else .12, DARK, .09)
        for edge in (-1, 1):
            south.box(s+edge*(width/2+.16), z, .32, .3, top-z, DARK, .12)

    for i in range(6):
        tall(2.4+i*4.35, 3.0, .25, 26.6, (i % 3 != 1, i in (2, 5), i == 3))
    for i in range(4):
        tall(29.0+i*5.15, 3.1, .25, 24.2, (True, i % 2 == 0, i == 1))
    # Thin metal awning at the Element door.
    m.box(*at(4.0, S-.9), 6.1, 16.0, 1.5, .28, DARK)
    south.panel(15.45, .1, 2.9, 3.3, ROOM, .12)
    south.panel(15.45, 3.45, 3.0, .16, DARK, .15)
    # W entrance: a tall metal lattice in front of blue glass, original grid.
    s0, width, foot, head = 53.8, 7.4, 7.2, 39.4
    south.panel(s0, .1, width, head, glass("334e66"), .03)
    for i in range(4):
        south.panel(s0-width*.33+i*width*.22, foot+.4+(i*7 % 5)*1.3, 1.3, 2.4, ROOM, .05)
    for edge in (-1, 1):
        south.box(s0+edge*(width/2+.05), foot, .16, .34, head-foot, LED, .15)
        south.box(s0+edge*(width/2+.3), .1, .34, .42, head, DARK, .15)
    rows, bars = 16, 7
    for j in range(rows+1):
        if m.detail or j % 4 == 0:
            south.panel(s0, foot+j*(head-foot)/rows, width, .13, metal("8c969b"), .2)
    for i in range(1, bars):
        if m.detail:
            for j in range(rows):
                if (i*5+j*3) % 7 < 5:
                    offset = ((i*3+j*5) % 5-2)*.13
                    south.panel(s0+(i/bars-.5)*width+offset, foot+j*(head-foot)/rows, .13,
                                (head-foot)/rows, metal("8c969b"), .18)
                if (i+j*2) % 5 == 0:
                    south.panel(s0+(i/bars-.5)*width, foot+(j+.5)*(head-foot)/rows, 1.0, .1,
                                metal("8c969b"), .18)
    south.panel(s0, .1, 4.6, 3.5, warm("8f8a82"), .09)
    if m.detail:
        for d in (-2.3, 0, 2.3):
            south.panel(s0+d, .1, .12, 3.6, DARK, .14)
        south.panel(s0, 3.6, 4.7, .22, "b7bbbd", .14)
        south.panel(s0, 4.5, 6.8, 1.0, DARK, .1)
    canopy = at(40.55, S-2.05)
    m.box(*canopy, 5.95, 6.6, 3.5, .34, DARK)
    for i in range(3):
        m.box(canopy[0]-2.1+i*2.1, canopy[1], 5.9, 1.6, 2.9, .05, lit("ffdf9f"), top=False)
    m.light(canopy[0], canopy[1], 5.4, 6, "ffd08a")
    # Slots and joints in the limestone, then the retail bay.
    for i, z in enumerate((9.2, 14.8, 20.4, 26.0, 31.4)):
        for j, s in enumerate((60.2, 62.0, 66.0, 70.2)):
            if s < 66.5 or z < 25:
                slot(south, s+(i % 2)*.6, z, 4.0, (i*2+j) % 5 == 0)
    for i, z in enumerate((26.2, 32.2)):
        for j in range(9):
            slot(south, 28.2+j*2.35+(i % 2)*.5, z, 4.1, (i*4+j) % 6 == 1)
    south.panel(66.0, .15, 11.4, 5.4, glass("36444c"), .05)
    south.panel(63.4, .3, 2.2, 3.0, ROOM, .08)
    south.panel(69.0, .3, 3.6, 3.0, ROOM, .08)
    south.box(66.0, 3.55, 11.4, .3, .75, "76462f", .15)   # blank fascia
    south.box(66.0, 5.55, 11.8, .5, .22, DARK, .25)
    # Fifteenth Street, with the garage door near the alley.
    west = m.wall(at(-13.2, 30.9), at(-13.2, S-.25))
    west.panel(4.9, .05, 6.4, 4.2, "2b2e31", .05)
    west.panel(4.9, 4.3, 6.8, .3, DARK, .1)
    for i in range(4):
        s = 12.2+i*4.5
        west.panel(s, .25, 3.0, 26.3 if i > 1 else 6.0, glass("3a4a54"), .04)
        west.panel(s, .6, 2.6, 3.4, ROOM if i != 1 else glass("52646c"), .07)
        if m.detail:
            west.panel(s, .25, .1, 26.3 if i > 1 else 6.0, DARK, .09)
            for j in range(1, 6 if i > 1 else 2):
                west.panel(s, .25+j*4.4, 3.0, .28, DARK, .09)
    for i, z in enumerate((9.2, 14.8, 20.4)):
        for j, s in enumerate((3.0, 5.4, 9.6, 12.0, 15.6)):
            slot(west, s+(i % 2)*.6, z, 4.0, (i+j*2) % 7 == 0)
    north = m.wall(at(53.5, 30.9), at(-13.2, 30.9))
    for i in range(5):
        north.panel(6+i*13, .05, 7.0, 4.4, "3c4145", .04)
    for i, z in enumerate((9.2, 14.8, 20.4)):
        for j in range(12):
            slot(north, 3+j*5.4+(i % 2)*.8, z, 3.6, (i*3+j) % 8 == 0)
    if m.detail:
        for wall in (south, west, north):
            for z in (8.0, 13.7, 19.3, 24.9):
                wall.panel(wall.length/2, z, wall.length, .07, TRIM, .02)


def pool(m):
    z = DECK
    # Low planted edge around the seventh-floor deck.
    for u0, v0, u1, v1 in [(-13.2, 2.0, -12.8, 30.9), (-12.8, 2.0, W, 2.4), (-12.8, 30.5, 53.5, 30.9)]:
        block(m, u0, v0, u1, v1, z, z+.75, LIME, TRIM)
    m.box(*at(-9.5, 15.9), z, 4.3, 16.6, .12, "d8d2c2", bottom=False)
    m.box(*at(-9.5, 15.9), z+.12, 3.6, 16.0, .05, water("36a9ab"), bottom=False)
    for v in (23.4, 19.8, 16.2, 12.8, 8.9):
        x, y = at(-12.2, v)
        m.column(x, y, z, .75, 2.0, leaf("4e6b3d"), 7, .12)
    # Cabanas at the alley corner and the fire pit lounge on Chestnut.
    block(m, -12.6, 27.3, -6.5, 30.4, z+2.35, z+2.5, "e2ddd0", under=True)
    for u in (-12.4, -9.5, -6.7):
        m.box(*at(u, 27.5), z, .16, .16, 2.35, "5f5850", bottom=False)
    m.box(*at(-9.3, 5.4), z, 3.7, 3.7, .5, "a7b83a", bottom=False)
    m.box(*at(-9.3, 5.4), z+.5, 1.5, 1.5, .14, "d9d6cc", bottom=False)
    m.box(*at(-9.3, 5.4), z+.64, .6, .6, .1, lit("ffa04d"), bottom=False)
    for v in (10.5, 14.5, 18.5, 22.5):
        x, y = at(-5.6, v)
        m.column(x, y, z+2.3, 1.45, .45, "a9bd3c", 8, .05)
        if m.detail:
            m.column(x, y, z, .06, 2.4, "8f9491", 5)
            m.box(x+.9, y, z, .7, 1.7, .4, "f0eee7", bottom=False)
    for u in range(4, 52, 8):
        x, y = at(u, 27.4)
        m.box(x, y, z, 3.2, 1.1, .55, "8c8272", bottom=False)
        if m.detail:
            m.dome(x-.9, y, z+.5, .6, .9, leaf("5d7b49"), 6, 2)
            m.dome(x+.8, y, z+.5, .5, .7, leaf("67844f"), 6, 2)
            m.box(x+4, y, z, .4, .4, .9, lit("ffe3b0"), bottom=False)
    m.light(*at(-6.5, 16), z+3, 7, "ffcf92")


def ribbons(m):
    """Vertical light lines scattered down the south and west faces."""
    wall = m.wall(at(W, S-.45), at(E, S-.45))
    for u, z, top in [(.6, 132.3, 141.0), (9.7, 126.5, 141.0), (9.9, 149.0, 158.7), (18.4, 138.1, 149.6),
                      (27.6, 158.9, 162.2), (31.6, 147.7, 157.0), (36.4, 152.0, 163.0), (45.5, 129.4, 141.0),
                      (50.0, 144.1, 154.6), (5.0, 97.0, 108.0), (13.6, 109.3, 120.8), (23.2, 115.0, 126.5),
                      (31.8, 123.7, 135.0), (40.7, 135.2, 146.0), (1.0, 73.5, 85.0), (9.8, 82.2, 93.6),
                      (18.3, 91.0, 102.0), (27.4, 97.0, 105.0), (5.2, 56.3, 67.7)]:
        wall.panel(u-W, z, .34, top-z, LED, .1)
    side = m.wall(at(W-.45, N), at(W-.45, S))
    for v, z, top in [(7.4, 120.8, 132.0), (16.0, 135.2, 147.0), (12.0, 90.0, 102.0)]:
        side.panel(N-v, z, .34, top-z, LED, .1)


def build(m):
    podium(m)
    street(m)
    tower(m)
    bays(m)
    crown(m)
    pool(m)
    ribbons(m)
