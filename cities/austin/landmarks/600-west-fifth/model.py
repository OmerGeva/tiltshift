"""600 West Fifth · Austin, Texas. Office tower over a glazed garage."""
from art import clear_glass, glass, metal, rectangle, turf, warm, window

PLACE = dict(name="600 West Fifth", at=[-97.7490196, 30.2690781], angle=-17.9,
             group="building", view=[0, 0, 33, 17.9, 60, 38], detail=67,
             replace=[[0, 0, 5, 5]], clear=[[0, 0, 41, 36]],
             anchor=[0, 0, 70.6])

# Local axes follow the surveyed walls. Fifth Street is south, Nueces is east.
W, E, S, N = -19.82, 20.77, -18.5, 18.38
TW, TN = -18.7, 16.5            # upper tower, inside the garage edge
DECK, TERRACE = 6.9, 29.0       # lobby soffit, ninth floor
OFFICE, ROOF, TOP = 34.0, 65.0, 70.52
RISE = (ROOF-OFFICE)/7

FRAME = "a3a2a5"
CONCRETE = "c6c2b8"
DARK = metal("2d363b")
MULLION = metal("3c5057")
SPANDREL = metal("29434c")
PANE = glass("2f6270")
GARAGE = glass("1d3036")
WOOD = "8d5c40"


def lamps(w, s, z, width, floors, rise, n, seed, out, share=9):
    """Small occupied rooms, identical at both levels of detail."""
    step = width/n
    for j in range(floors):
        for i in range(n):
            if (i*7+j*11+seed+(i*j)%5) % share == 0:
                w.panel(s-width/2+step*(i+.5), z+j*rise+.95, step*.84, rise-1.5,
                        window("54757c" if (i+j) % 2 else "648087"), out)


def curtainwall(m, w, s, z, width, floors, rise, bay, seed, out=0, share=9):
    """Panes come from the volume behind. Dress them with a mullion grid."""
    n = max(1, round(width/bay))
    lamps(w, s, z, width, floors, rise, n, seed, out+.05, share)
    if not m.detail:
        return
    for j in range(floors):
        w.panel(s, z+j*rise, width, .68, SPANDREL, out+.14)
    for i in range(n+1):
        w.panel(s-width/2+.05+(width-.1)*i/n, z, .1, floors*rise, MULLION, out+.24)


def street(m):
    """Raised lobby behind square concrete columns."""
    m.prism(rectangle(.48, -1.2, 38.3, 34.4), -1.6, .55, "76767a", "bdbab2")
    lobby = [(-15.5, -15.6), (12.6, -15.6), (12.6, 3), (-15.5, 3)]
    m.prism(lobby, .55, DECK, glass("41565a"), cap=False)
    south, east = m.walls(lobby)[:2]
    # A few warm bays, with dark glass between them.
    for s, width in ((8.4, 4.2), (17.8, 4.2), (22.5, 4.2)):
        south.panel(s, .75, width, 5.3, warm("9d7550"), .05)
    east.panel(5.1, .75, 3.6, 5.3, warm("9d7550"), .05)
    if m.detail:
        for i in range(13):
            south.panel(28.1*i/12, .55, .08, DECK-.55, DARK, .1)
        south.box(14.05, 3.75, 28.1, .24, .2, DARK, .16)
        for i in range(8):
            east.panel(18.6*i/7, .55, .08, DECK-.55, DARK, .1)
        east.box(9.3, 3.75, 18.6, .24, .2, DARK, .16)
    # Service core, west party wall and the garage entry off Nueces.
    m.box(-3.5, 9.8, .55, 32, 13.4, DECK-.55, "77787a", top=False, bottom=False)
    m.box(W+.4, 0, -1.6, .8, 36.7, DECK+1.6, CONCRETE, top=False, bottom=False)
    entry = m.wall((12.5, 4.2), (12.5, 16.3))
    entry.panel(6.2, .56, 7.2, 4.6, "22292c", .04)
    for x in (-17.4, -8.2, 1, 10.2, 19.9):
        m.box(x, S+.95, -1.6, 1.05, 1.05, DECK+1.6, CONCRETE, top=False, bottom=False)
    for y in (-8.6, .4, 9.4, 17.5):
        m.box(19.9, y, -1.6, 1.05, 1.05, DECK+1.6, CONCRETE, top=False, bottom=False)
    m.quad((W, N, DECK), (E, N, DECK), (E, S, DECK), (W, S, DECK), WOOD)
    # Planting between the columns, then steps at the Nueces corner.
    for x in (-12.8, -3.6, 5.6):
        m.box(x, S-.35, -1.6, 7.4, 1.9, 2.0, "77777b", top=turf("6e8250"), bottom=False)
    if m.detail:
        for k in range(4):
            m.box(15.1, S+.55-.42*k, -1.6, 7.4, .42, 2.0-.36*k, "bbb8b0", bottom=False)
    for x in (-8, 3, 14):
        m.light(x, S+1.4, DECK-.2, 7, "ffc68a")


def garage(m):
    """Seven parking levels. Glass on both streets, open slabs to the north."""
    body = [(W, S), (13.7, S), (13.7, S+2.6), (18.1, S+2.6), (18.1, 10.4),
            (18.1, N-.5), (W, N-.5), (W, 13.72), (-21.5, 13.72), (-21.5, -7.38), (W, -7.38)]
    m.prism(body, DECK, TERRACE, GARAGE, "a28a72")
    rise = (TERRACE-DECK)/7
    w = m.wall((W, S), (13.7, S))
    if m.detail:
        for j in range(7):
            w.panel(w.length/2, DECK+rise*j, w.length, .34, metal("50656a"), .14)
            for k in (1, 2):
                w.panel(w.length/2, DECK+rise*(j+k/3), w.length, .09, MULLION, .14)
        for i in range(1, 12):
            w.panel(w.length*i/12, DECK, .1, TERRACE-DECK, MULLION, .24)
    # Upright and sill of the light metal frame around the lower glass.
    m.box(13.95, S+.35, DECK-.35, .7, 1.1, TERRACE-DECK+.35, FRAME)
    m.box((W+13.6)/2, S+.2, DECK-.35, 13.6-W, .8, .35, FRAME)
    m.box((W+13.6)/2, S+.1, TERRACE-.45, 13.6-W, .7, .5, FRAME)
    # Slab edges and barrier rails wrap the open northern bays.
    path = [(E-.3, 10.6), (E-.3, N), (W, N)]
    for a, b in zip(path, path[1:]):
        f = m.wall(a, b)
        for j in range(8):
            z = DECK+rise*j
            f.box(f.length/2, z-.32, f.length, 1.1, .34, CONCRETE, -.55)
            if m.detail and j < 7:
                for k in range(3):
                    f.panel(f.length/2, z+.35+.42*k, f.length, .13, FRAME, -.12)
        for i in range(max(2, round(f.length/8))+1):
            n = max(2, round(f.length/8))
            f.box(.4+(f.length-.8)*i/n, DECK, .7, .7, TERRACE-DECK, CONCRETE, -.5)


def terrace(m):
    """The recessed ninth floor, with a timber deck and soffit."""
    inner = [(TW+.6, S+6), (18.1, S+6), (18.1, TN-.6), (TW+.6, TN-.6)]
    m.prism(inner, TERRACE, OFFICE, glass("294148"), cap=False)
    w = m.wall(*inner[:2])
    lamps(w, w.length/2, TERRACE, w.length, 1, 5, 11, 4, .05, 5)
    if m.detail:
        for i in range(12):
            w.panel(w.length*i/11, TERRACE, .12, 5, DARK, .09)
        w.panel(w.length/2, TERRACE+3.5, w.length, .13, DARK, .1)
        for a, b in (((W+.2, S+.3), (13.7, S+.3)), ((-21.3, -7.2), (-21.3, 13.5))):
            if a[0] == b[0]:
                a, b = b, a
            f = m.wall(a, b)
            f.panel(f.length/2, TERRACE+.05, f.length, 1.05, clear_glass("8fb2b5"), 0)
            f.box(f.length/2, TERRACE+1.1, f.length, .09, .07, DARK)
        for x in (-13, -4, 5):
            m.box(x, S+3.2, TERRACE+.02, 2.3, 1, .5, "b9b2a7", bottom=False)
            m.box(x+2.7, S+3.2, TERRACE+.02, .9, .9, .7, "68868a", top=turf("6f8a55"), bottom=False)
    for x in (-17.4, -8.2, 1, 10.2):
        m.box(x, S+1.5, TERRACE, .95, .95, OFFICE-TERRACE, CONCRETE, top=False, bottom=False)
    m.quad((TW, TN, OFFICE), (E, TN, OFFICE), (E, S, OFFICE), (TW, S, OFFICE), WOOD)
    m.light(-4, S+3, OFFICE-.4, 7, "ffc68a")


def tower(m):
    ring = [(TW, S), (E, S), (E, TN), (TW, TN)]
    m.prism(ring, OFFICE, TOP-.75, PANE, cap=False)
    south, east, north, west = m.walls(ring)
    # South glass stops at the corner piers.
    curtainwall(m, south, 18.6, OFFICE, 34.3, 7, RISE, 1.75, 2)
    south.panel(18.6, ROOF, 34.3, TOP-.75-ROOF, glass("23434d"), .06)
    # The Nueces glass descends past the terrace to the lobby soffit.
    m.box(19.45, -4, DECK, 2.64, 28.8, OFFICE-DECK, PANE, top=False)
    curtainwall(m, east, 15.8, OFFICE, 25, 7, RISE, 1.75, 5)
    curtainwall(m, east, 30.5, OFFICE, 8.5, 7, RISE, 1.75, 1)
    if m.detail:
        for j in range(8):
            z = DECK+(TERRACE-DECK)*j/7
            east.panel(15.8, z, 25, .5, SPANDREL, .14)
        for i in range(15):
            east.panel(3.35+24.9*i/14, DECK, .1, OFFICE-DECK, MULLION, .24)
    east.panel(17.5, ROOF, 34.8, TOP-.75-ROOF, glass("23434d"), .06)
    curtainwall(m, north, 19.7, OFFICE, 38.6, 7, RISE, 1.93, 7)
    north.panel(north.length/2, ROOF, north.length, TOP-.75-ROOF, DARK, .06)
    # Metal frame at the Nueces corner, full height.
    m.box(E-1.2, S+1.2, DECK-.35, 2.7, 2.7, ROOF-DECK+.35, FRAME, top=False)
    south.box(38.27, ROOF, 2.7, .5, TOP-.75-ROOF, FRAME)
    east.box(1.2, ROOF, 2.7, .5, TOP-.75-ROOF, FRAME)
    east.box(28.6, DECK, .6, .7, TOP-.75-DECK, FRAME, .1)
    m.box(E-.2, -4, DECK-.35, .9, 28.8, .4, FRAME)
    # Blank west wall between dark glass bays, and the wide southwest pier.
    m.box(TW-.2, -.6+2.2, TERRACE-.1, 1.3, 21.6, 34.7, CONCRETE, top="d2cec4")
    if m.detail:
        face = m.wall((TW-.85, 12.4), (TW-.85, -9.2))
        for j in range(1, 8):
            face.panel(10.8, TERRACE+4.33*j, 21.6, .07, "aeaaa1", .03)
    m.box(TW+.55, S+2.1, OFFICE-.45, 1.9, 4.5, ROOF-OFFICE+.45, FRAME, top=False)
    south.box(.7, ROOF, 1.6, .5, TOP-.75-ROOF, FRAME)
    west.box(32.9, ROOF, 4.5, .7, TOP-.75-ROOF, FRAME)
    curtainwall(m, west, 1.95, OFFICE, 3.7, 7, RISE, 1.85, 3)
    curtainwall(m, west, 28.1, OFFICE, 4.4, 7, RISE, 1.47, 6)
    west.panel(15.1, ROOF, 30.2, TOP-.75-ROOF, DARK, .06)
    if m.detail:
        for j in range(1, 9):
            for w, length in ((west, 30.2), (north, north.length)):
                w.panel(length/2, ROOF+.53*j, length, .1, metal("55626a"), .1)
    # The pale lower rim separates the offices from the terrace.
    south.box(south.length/2, OFFICE-.45, south.length, .6, .5, FRAME, -.1)


def roof(m):
    """Equipment below a tall screen. Its arrangement is illustrative."""
    outer = [(TW-.35, S-.35), (E+.35, S-.35), (E+.35, TN+.35), (TW-.35, TN+.35)]
    inner = [(TW+.55, S+.55), (E-.55, S+.55), (E-.55, TN-.55), (TW+.55, TN-.55)]
    m.sides(outer, TOP-.75, outer, TOP, FRAME)
    m.cap(outer, TOP, FRAME, [inner])
    ring = [(TW, S), (E, S), (E, TN), (TW, TN)]
    m.cap(outer, TOP-.75, FRAME, [ring])
    m.sides(inner[::-1], ROOF+.2, inner[::-1], TOP, "7c8385")
    m.cap(inner, ROOF+.2, "c4c3bd")
    m.box(-11.3, 1.8, ROOF+.2, 9.5, 15, 4.1, "b0afaa", top="cbc9c2", bottom=False)
    for i in range(3):
        y = -9+9*i
        m.box(9.5, y, ROOF+.2, 9.6, 5.4, 2.7, metal("959da0"), bottom=False)
        if m.detail:
            for x in (7.1, 11.9):
                m.column(x, y, ROOF+2.9, 1.65, .35, metal("5d686c"), 12)
                m.column(x, y, ROOF+3.25, .5, .1, FRAME, 8)
    if m.detail:
        m.box(0, 0, ROOF+.2, 1.5, 22, 1.2, metal("a9b0b2"), bottom=False)
        for y in (-9, 0, 9):
            m.box(2.6, y, ROOF+.4, 4.4, 1.1, .8, metal("a9b0b2"), bottom=False)
        m.box(-11.5, -12.7, ROOF+.2, 5.5, 3.2, 1.8, metal("7e898c"), bottom=False)


def build(m):
    street(m)
    garage(m)
    terrace(m)
    tower(m)
    roof(m)
    # Young street trees on Fifth. Those on Nueces are in the city survey.
    for i, x in enumerate((-15, -8, -1, 6)):
        m.tree(x, S-3.6, -.4, 6.2+.5*(i % 3), "oak")
