"""City National Plaza north tower, 515 South Flower Street, Los Angeles.

The long axis runs northwest to southeast. Local -Y faces the plaza and the
south tower, +X faces Flower Street.
"""
from art import brass, glass, metal, rectangle, warm

W, D = 68.2, 38.0
PLACE = dict(name="City National Plaza North Tower", at=[-118.256944, 34.051541],
             group="building", angle=-37.7, view=[0, 0, 106, 17.15, 60, -62],
             detail=60, replace=[[-34.1, -19, 34.1, 19]],
             lot=dict(ground=[-35.1, -20, 35.1, 20], surface="plaza"))

GRANITE = "686c67"
PIER = "757a74"
SEAM = "363b3a"
PANE = glass("41403c")
LOUVRE = "33312e"
CROWN = glass("a5c2bd")
TRIM = metal("c3cccd")
BRONZE = brass("6d5a45")
DECK = "c9c7c0"
ROOMS = [warm("a99c83"), warm("8f8a7c"), warm("b7a686")]

BAY = 3.048
PITCH = 3.658
ROOF, PARAPET = 211.4, 213.0
CROWN_LOW, CROWN_HIGH = 199.8, 208.55
OUT = .4                  # granite stands this far in front of the glass


def openings():
    """Bottom, top and kind of every row, following the count on the facade."""
    rows, z = [], 9.0
    def add(h, kind, sill=1.25):
        nonlocal z
        rows.append((z, z+h, kind))
        z += h+sill
    for _ in range(10):
        add(PITCH-1.25, "room")
    add(4.45, "room")
    add(8.25, "louvre")
    for _ in range(21):
        add(PITCH-1.25, "room")
    add(4.45, "room")
    add(8.25, "louvre")
    for _ in range(11):
        add(PITCH-1.25, "room")
    rows.append((z, 204.6, "top"))
    return rows


ROWS = openings()


def occupied(face, floor, bay):
    """Short runs of offices, with whole tenant zones left dark."""
    zone = (face*37 + floor*29 + (bay//4)*53 + floor*floor*7) % 23
    room = (face*13 + floor*17 + bay*31 + bay*floor*3) % 11
    return zone < 5 and room < 6 or zone > 20 and room < 2


def facade(m, face, k):
    count = 22 if k % 2 == 0 else 12
    edge = (face.length-count*BAY)/2
    at = lambda i: edge+(i+.5)*BAY

    # Lobby glass sits deep behind the granite piers.
    face.panel(face.length/2, 0, face.length-1.8, 6.2, glass("4f4e49"), -.9)
    for i in range(count):
        if (i*7+k*3) % 5 < 3:
            face.panel(at(i), .5, BAY*.68, 4.3, ROOMS[2], -.8)

    # Each spandrel is one continuous course, just behind the pier faces.
    below = 6.2
    for low, high, kind in ROWS:
        course(m, face, below, low)
        if kind != "room":
            top = high if kind == "louvre" else 204.6
            base = low if kind == "louvre" else low+4.6
            face.panel(face.length/2, base, face.length-1, top-base, LOUVRE, .1)
            if m.detail:
                for j in range(1, 4):
                    face.panel(face.length/2, base+(top-base)*j/4, face.length-1, .13, "4b4842", .14)
        below = high
    course(m, face, below, PARAPET, top=False)

    for f, (low, high, kind) in enumerate(ROWS):
        if kind != "room":
            continue
        for i in range(count):
            if occupied(k, f, i):
                face.panel(at(i), low+.12, BAY*.62, high-low-.24, ROOMS[(i//3+f+k) % 3], .08)

    # Slender piers between the bays, a wider pair at each corner.
    for i in range(count+1):
        s = edge+i*BAY
        wide = .96
        if i in (0, count):
            continue
        a, b = s-wide/2, s+wide/2
        front, back = OUT+.07, -.02 if m.detail else .1
        m.quad(face.pt(a, 0, front), face.pt(b, 0, front), face.pt(b, 204.8, front), face.pt(a, 204.8, front), PIER)
        m.quad(face.pt(a, 0, back), face.pt(a, 0, front), face.pt(a, 204.8, front), face.pt(a, 204.8, back), PIER)
        m.quad(face.pt(b, 0, front), face.pt(b, 0, back), face.pt(b, 204.8, back), face.pt(b, 204.8, front), PIER)
        if m.detail and i % 2 == 0:
            face.panel(s, 6.2, .15, 198.4, SEAM, front+.03)


def course(m, face, low, high, top=True):
    """Granite band with a sill and a soffit."""
    n, o = face.length, OUT
    m.quad(face.pt(0, low, o), face.pt(n, low, o), face.pt(n, high, o), face.pt(0, high, o), GRANITE)
    if top:
        m.quad(face.pt(0, high, o), face.pt(n, high, o), face.pt(n, high, 0), face.pt(0, high, 0), PIER)
    if m.detail:
        m.quad(face.pt(0, low, 0), face.pt(n, low, 0), face.pt(n, low, o), face.pt(0, low, o), SEAM)


def corners(m):
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*(W/2-.52), y*(D/2-.52), 0, 1.2, 1.2, PARAPET-.02, PIER, top=False, bottom=False)


def crown(m):
    """The 2016 glass box wraps the Flower Street end and returns on both sides."""
    e, n = W/2, D/2
    north, south = e-.55-18*BAY, e-.55-5*BAY
    o = .85
    ring = [(south, -n-o), (e+o, -n-o), (e+o, n+o), (north, n+o),
            (north, n-.2), (e-.2, n-.2), (e-.2, -n+.2), (south, -n+.2)]
    m.prism(ring, CROWN_LOW, CROWN_HIGH, CROWN, cap=TRIM, bottom=True)
    path = [ring[7], *ring[:5]]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        s = w.length/2
        for z, h in ((CROWN_LOW, .32), (204.1, .24), (CROWN_HIGH-.34, .34)):
            w.panel(s, z, w.length, h, TRIM, .05)
        if w.length < 5:
            continue
        bays = round(w.length/BAY)
        if m.detail:
            for z in (201.95, 206.2):
                w.panel(s, z, w.length, .1, TRIM, .05)
            for i in range(1, bays):
                w.panel(w.length*i/bays, CROWN_LOW+.32, .13, 8.05, TRIM, .06)
        for i in range(bays):
            for j, z in enumerate((200.3, 204.5)):
                if (i*5+j*7+bays) % 11 < 2:
                    w.panel(w.length*(i+.5)/bays, z, w.length/bays*.8, 1.5, ROOMS[0], .04)


def roof(m):
    outer, inner = rectangle(0, 0, W-.02, D-.02), rectangle(0, 0, W-1.3, D-1.3)
    well = rectangle(-18.5, 12, 10.2, 3)
    slot = rectangle(-17.2, 7.5, 7.6, 1)
    m.cap(outer, PARAPET, "a9aaa4", [inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, ROOF), (*a, ROOF), (*a, PARAPET), (*b, PARAPET), "aaa9a2")
    m.cap(inner, ROOF, DECK, [well[::-1], slot[::-1]])
    for hole in (well, slot):
        for a, b in zip(hole, hole[1:]+hole[:1]):
            m.quad((*b, 206.85), (*a, 206.85), (*a, ROOF), (*b, ROOF), "77797a")
        m.cap(hole, 206.85, "3f4446")
    # Flush landing pad with a thin outline and no lettering.
    m.cap(rectangle(.1, .2, 24.2, 18.4), ROOF+.05, "d7d5cf")
    m.box(-7.3, 14.2, ROOF, 6.4, 3.6, .42, metal("7d9598"), bottom=False)
    m.box(-14.4, -2.8, ROOF, 1.8, 5.2, .75, metal("8b8f8f"), bottom=False)
    m.box(14.9, 3.9, ROOF, 2.8, 4.4, .75, metal("8b8f8f"), bottom=False)
    m.wire((27, -10, ROOF), (27, -10, 215.3), .07, metal("d6d8d5"))
    if m.detail:
        for a, b in zip(rectangle(.1, .2, 23.4, 17.6), rectangle(.1, .2, 23.4, 17.6)[1:]+rectangle(.1, .2, 23.4, 17.6)[:1]):
            m.wire((*a, ROOF+.1), (*b, ROOF+.1), .09, "a8665c")
        for i in range(5):
            m.box(-22+i*1.8, 9.4, ROOF, .8, 1.5, .55, metal("9aa09f"), bottom=False)
        for x, y in ((-20.8, -7.2), (-16.8, -10), (-16.8, -13.6), (17, 10.6), (17, -9.9), (20.8, -14)):
            m.column(x, y, ROOF, .55, .6, metal("a3a7a5"), 8)


def build(m):
    # The curtain wall plane is recessed inside the granite grid.
    core = rectangle(0, 0, W-2*OUT-.14, D-2*OUT-.14)
    m.prism(core, 6.2, 205, PANE, cap=False)
    m.cap(rectangle(0, 0, W-.9, D-.9)[::-1], 6.2, SEAM)
    for k, face in enumerate(m.walls(core)):
        facade(m, face, k)
    corners(m)
    crown(m)
    roof(m)
    for x, y in ((-17, -20), (17, -20), (35, 0), (-35, 0), (0, 20)):
        m.light(x, y, 3.2, 9, "ffd9a0")
