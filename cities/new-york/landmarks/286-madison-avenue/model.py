"""286 Madison Avenue. East 40th is local south, Madison is east."""
from art import ashlar, brick, glass, metal, rectangle, standing_seam, window

PLACE = dict(name="286 Madison Avenue", at=[-73.98038794, 40.75176953],
             angle=-28.48, group="building", view=[1, -2, 50, 18.15, 40, 10],
             anchor=[0, 0, 90], detail=50, replace=[[0, 0, 5, 5]])

STONE = ashlar("d6c8ae")
TAN = brick("b0957c")
PARTY = brick("93776a")
PALE = "d9c4a2"
TERRA = "dfe0d2"
IRON = metal("453f3e")
BAND = "4d4643"
PANE = glass("4d6a80")
DEEP = glass("2d3742")
SLATE = standing_seam("8f938f")
DECK = "8a8379"

HX, HY = 14.13, 7.65               # half of the 28.26 by 15.30 m footprint
STOREY = 3.55
BRICK0, ARCADE, LOGGIA = 17.55, 63.7, 74.35
GUTTER, PARAPET = 78.3, 79.5
RING = [(-HX, -HY), (HX, -HY), (HX, HY), (4.6, HY), (4.6, 6.9),
        (-5.4, 6.9), (-5.4, HY), (-HX, HY)]


def occupied(face, floor, slot):
    key = 73*face + 41*floor + 29*slot + 7
    return (key*key + 13*floor*slot + 31*face) % 97 < 13


def pair(m, wall, s, z, w, h, face, floor, bay, out=.06):
    """Two sashes sharing a slim pier. Lit rooms match at both scales."""
    half = (w-.3)/2
    for k, side in enumerate((-1, 1)):
        x = s+side*(half+.3)/2
        on = occupied(face, floor, 2*bay+k)
        wall.panel(x, z, half, h, window("7389a0") if on else PANE, out+.04)
        if m.detail:
            wall.panel(x, z+h*.5, half, .09, IRON, out+.09)


def stone_base(m, wall, face, bays, pitch):
    mid = wall.length/2
    for j, s in enumerate(bays):
        # Round-headed shopfronts, then two tall metal-framed storeys.
        wall.arch(s, 0, 3.05, 4.55, PALE, .06, 10 if m.detail else 6)
        shop = window("a5865e") if (3*j+face) % 5 == 1 else DEEP
        wall.arch(s, .1, 2.55, 4.2, shop, .12, 10 if m.detail else 6)
        wide = pitch-.95
        wall.panel(s, 5.75, wide, 7.6, IRON, .05)
        for floor, z, h in ((2, 5.9, 3.15), (3, 9.95, 3.25)):
            pair(m, wall, s, z, wide-.2, h, face, floor, j, .1)
            if m.detail:
                wall.panel(s, z+h*.72, wide-.2, .08, IRON, .22)
        pair(m, wall, s, 14.55, wide-.2, 2.1, face, 4, j)
        if m.detail:
            wall.box(s, 14.2, wide+.15, .3, .24, "b9a98d", .1)
            wall.box(s, 9.12, wide, .2, .74, IRON, .12)
            for k in range(4):         # plain bosses on the metal spandrel
                wall.panel(s+(k-1.5)*wide/4, 9.32, .34, .34, "746861", .25)
            if not (face == 0 and j == 3):
                a, b = s-1.4, s+1.4
                m.quad(wall.pt(a, 2.65, 1.15), wall.pt(b, 2.65, 1.15),
                       wall.pt(b, 3.3, .16), wall.pt(a, 3.3, .16), "55565a")
    wall.box(mid, 5.25, wall.length, .3, .3, "bfb096", .12)
    wall.box(mid, 13.62, wall.length, .16, .16, "c9bb9f", .06)
    wall.box(mid, 17.2, wall.length+.5, .55, .4, "9c8f7c", .24)


def shaft(m, wall, face, bays, pitch):
    mid = wall.length/2
    for k in range(13):
        z = BRICK0+k*STOREY
        for j, s in enumerate(bays):
            pair(m, wall, s, z+.95, pitch-1.2, 1.95, face, 5+k, j)
            if m.detail:
                wall.panel(s, z+.76, pitch-1.0, .19, PALE, .1)
        if k % 2 == 0 and k < 12:      # belts after floors 5, 7, 9 ... 15
            wall.box(mid, z+STOREY-.12, wall.length+.24, .32, .3, BAND, .1)
    # The pale corner piers run unbroken through the brick storeys.
    for s in (.3, wall.length-.3):
        wall.panel(s, BRICK0+.05, .6, LOGGIA-BRICK0-.1, ashlar("c3ab8b"), .045)


def crown(m, wall, face, bays, pitch):
    mid = wall.length/2
    wall.box(mid, ARCADE-.38, wall.length+.5, .55, .42, "c9c3b2", .23)
    wall.box(mid, ARCADE-.75, wall.length+.24, .3, .37, "aaa391", .11)
    if m.detail:
        n = round(wall.length/.75)
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, ARCADE-.75, .34, .35, TERRA, .3)
    steps = 12 if m.detail else 8
    for j, s in enumerate(bays):
        w = pitch-.45
        # A terracotta archivolt around three storeys of paired windows.
        wall.arch(s, ARCADE+.1, w, 9.55, TERRA, .07, steps)
        wall.arch(s, ARCADE+.1, w-.65, 9.2, "8b7259", .13, steps)
        pair(m, wall, s, ARCADE+.55, w-1.05, 2.25, face, 18, j, .17)
        pair(m, wall, s, ARCADE+3.95, w-1.05, 2.0, face, 19, j, .17)
        half = (w-1.35)/2
        for k, side in enumerate((-1, 1)):
            x = s+side*(half+.3)/2
            on = occupied(face, 20, 2*j+k)
            wall.arch(x, ARCADE+6.25, half, 2.1,
                      window("7389a0") if on else PANE, .19, 6 if m.detail else 4)
        wall.panel(s, ARCADE+3.05, w-.7, .6, "cbbd9f", .18)
        if m.detail:
            wall.panel(s, ARCADE+.2, .24, 7.4, PALE, .24)
            c = wall.pt(s, ARCADE+8.42, .22)
            m.tri(c, wall.pt(s+.38, ARCADE+8.8, .22), wall.pt(s, ARCADE+9.05, .22), TERRA)
            m.tri(c, wall.pt(s, ARCADE+9.05, .22), wall.pt(s-.38, ARCADE+8.8, .22), TERRA)
    # Dentilled cornice under the open-looking top storey.
    wall.box(mid, 73.68, wall.length+.3, .3, .32, "b9bfb4", .14)
    if m.detail:
        n = round(wall.length/.62)
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, 73.7, .3, .3, TERRA, .33)
    wall.box(mid, 74.0, wall.length+.8, .75, .35, BAND, .35)
    wall.panel(mid, 74.8, wall.length-1, 2.35, DEEP, .05)
    for j, s in enumerate(bays):
        for k, side in enumerate((-1, 1)):
            if occupied(face, 21, 2*j+k):
                wall.panel(s+side*.72, 74.95, 1.15, 2.05, window("7389a0"), .09)
        if m.detail:
            wall.box(s, 74.8, .24, .16, 2.35, PALE, .09)
    for i in range(len(bays)+1):
        s = min(max(bays[0]+(i-.5)*pitch, .55), wall.length-.55)
        wall.box(s, 74.8, .82, .24, 2.35, "bcaa90", .12)
    wall.box(mid, 77.1, wall.length+.3, .26, .2, "8c8272", .13)


def street(m, wall, face, count, margin):
    pitch = (wall.length-2*margin)/count
    bays = [margin+(j+.5)*pitch for j in range(count)]
    wall.panel(wall.length/2, 0, wall.length, BRICK0, STONE, 0)
    wall.panel(wall.length/2, BRICK0, wall.length, LOGGIA-BRICK0, TAN, 0)
    wall.panel(wall.length/2, LOGGIA, wall.length, PARAPET-LOGGIA, ashlar("c4b69f"), 0)
    stone_base(m, wall, face, bays, pitch)
    shaft(m, wall, face, bays, pitch)
    crown(m, wall, face, bays, pitch)


def rear(m, wall, face, slots, first):
    """Quiet party walls. Openings here are an estimate above the neighbours."""
    wall.panel(wall.length/2, 0, wall.length, PARAPET, PARTY, 0)
    for floor in range(first, 22):
        z = BRICK0+(floor-5)*STOREY+.95
        for j, s in enumerate(slots):
            on = occupied(face, floor, j)
            wall.panel(s, z, 1.25, 1.9, window("7389a0") if on else PANE, .06)
            if m.detail:
                wall.panel(s, z-.16, 1.45, .16, PALE, .08)
                wall.panel(s, z+.92, 1.25, .08, IRON, .1)


def dormer(m, x, y, w, d, rim, sides):
    """Flat-topped roof bay with a low rim on its outward sides."""
    m.box(x, y, 82, w, d, 2.8, PALE, top=DECK, bottom=False)
    t = .32
    for side in sides:
        if side in "ns":
            sy = y+(d-t)/2*(1 if side == "n" else -1)
            m.box(x, sy, 84.8, w, t, rim-84.8, PALE, bottom=False)
        else:
            inset = t*sum(k in sides for k in "ns")
            off = t/2*(("s" in sides)-("n" in sides))
            sx = x+(w-t)/2*(1 if side == "e" else -1)
            m.box(sx, y+off, 84.8, t, d-inset, rim-84.8, PALE, bottom=False)


def roof(m):
    inner = [(-13.65, -7.17), (13.65, -7.17), (13.65, 7.17), (4.12, 7.17),
             (4.12, 6.42), (-4.92, 6.42), (-4.92, 7.17), (-13.65, 7.17)]
    m.cap(inner, GUTTER, "77716a")
    m.cap(RING, PARAPET, "cfc2aa", holes=[inner[::-1]])
    for wall in m.walls(inner[::-1]):
        wall.panel(wall.length/2, GUTTER, wall.length, PARAPET-GUTTER, "a3927d", 0)
    # Hipped attic, floors 22 and 23, set behind the perimeter gutter.
    w, e, s, n, z, top = -12.4, 12.6, -6.9, 5.9, 82.9, 89.4
    eave = [(w, s), (e, s), (e, n), (w, n)]
    m.prism(eave, GUTTER, z, PALE, cap=False)
    a, b = (-6.2, -.6, top), (6.5, -.6, top)
    sw, se, ne, nw = [(*p, z) for p in eave]
    m.quad(sw, se, b, a, SLATE)
    m.quad(ne, nw, a, b, SLATE)
    m.tri(se, ne, b, SLATE)
    m.tri(nw, sw, a, SLATE)
    m.beam(a, b, .13, "a9aba4", 4)
    dormer(m, .4, -5.75, 15.6, 2.36, 85.7, "sew")
    dormer(m, 11.2, -.55, 2.86, 4.5, 85.6, "ens")
    dormer(m, -11.0, -.55, 2.86, 4.5, 85.5, "wns")
    # Flat machine room to the north, glazed bays at its ends, lift bulkhead.
    m.box(0, 3.65, 82, 12.6, 4.6, 5.1, TAN, top="9a8a78", bottom=False)
    for x in (-7.35, 7.35):
        m.box(x, 3.95, 82, 2.05, 4, 3.4, PALE, top=glass("667986"), bottom=False)
        if m.detail:
            for y in (2.9, 3.95, 5):
                m.box(x, y, 85.4, 2.05, .1, .07, IRON, bottom=False)
    m.box(-.6, 5.15, 87.1, 2.6, 2.6, 2.85, "b7aa98", top="d3d3cc", bottom=False)
    if m.detail:
        for x in (-4.6, -1.9, 3.4):
            m.column(x, 2.7, 87.1, .13, .9, IRON, 6)
        for x in (-4.6, 4.9):
            m.box(x, 4.9, 87.1, 1.1, .8, .8, metal("9aa3a4"), bottom=False)


def build(m):
    walls = m.walls(RING)
    street(m, walls[0], 0, 7, .6)
    street(m, walls[1], 1, 4, .45)
    for i in (2, 4, 6):
        wall = walls[i]
        slots = ([2.6, 6.8] if i == 2 else [1.6, 5, 8.4] if i == 4 else [1.9, 6.1])
        rear(m, wall, i, slots, 8)
    for i in (3, 5):
        walls[i].panel(walls[i].length/2, 0, walls[i].length, PARAPET, PARTY, 0)
    rear(m, walls[7], 7, [3.2, 7.6, 12], 14)
    roof(m)
    # Entrance canopy with a deliberately blank fascia.
    m.box(0, -HY-1.35, 4.35, 4.5, 2.5, .16, glass("8fb3a0"))
    m.box(0, -HY-2.62, 4.3, 4.6, .16, .7, IRON)
    for x in (-2.22, 2.22):
        m.box(x, -HY-1.35, 4.3, .12, 2.4, .5, IRON)
