"""350-360 Post Street. Local metres, +Y runs away from Union Square. See source.json."""
from art import edges, glass, metal, warm, window

FRONT, BACK, WEST, EAST = -19.6, 22.2, -12.55, 10.4
WING, INNER = 4.5, 2.4            # the rear wing stops short of the east line
PLAN = [(WEST, FRONT), (EAST, FRONT), (EAST, INNER), (WING, INNER), (WING, BACK), (WEST, BACK)]

PLACE = dict(name="Tiffany Building", at=[-122.40767, 37.78867], angle=9.137,
             group="building", order=140, view=[-1, -6, 23, 18.8, 47, -20], detail=54,
             replace=[[(-12.5, -19.5), (10.3, -19.5), (10.3, 2.3), (4.4, 2.3), (4.4, 22.1), (-12.5, 22.1)]])

BASE, LOGGIA, ROOF, TOP = 9.3, 38.7, 42.75, 43.85
FLOORS = 8
STOREY = (LOGGIA - BASE) / FLOORS
WELL = [(4.4, -3), (7.5, -3), (7.5, 0), (4.4, 0)]

STONE = "bbb6b0"
SIDE = "b5b0aa"
REVEAL = "8f8b87"
PALE = "d2cec7"
DARK = glass("333c43")
SHADE = glass("4a4e50")
FRAME = metal("c5c8c8")
SCREEN = metal("b3aaa1")
LOUVRE = metal("827c77")
DECK = "a8a49d"
STEEL = metal("596b79")


def pane(floor, bay, side):
    """The same few rooms are occupied at both levels of detail."""
    n = (floor*13 + bay*17 + side*7 + floor*floor*5 + bay*bay*3) % 31
    if n in (2, 9, 21, 26):
        return window("565049")
    if n == 14:
        return warm("5f564b")
    return SHADE if n % 5 == 2 else DARK


def grid(m, wall, bays, width, side):
    """Flush stone grid with one near-square window to a bay."""
    pitch = (wall.length - .6)/bays
    gap = pitch - width
    for f in range(FLOORS):
        z = BASE + f*STOREY
        lo, hi = z + .55, z + .55 + 2.62
        wall.panel(wall.length/2, z, wall.length, .55, STONE, 0)
        wall.panel(wall.length/2, hi, wall.length, z + STOREY - hi, STONE, 0)
        for i in range(bays + 1):
            s = .3 + i*pitch
            w = gap if 0 < i < bays else .3 + gap/2
            wall.panel(s if 0 < i < bays else (w/2 if i == 0 else wall.length - w/2),
                       lo, w, hi - lo, STONE, 0)
        for i in range(bays):
            s = .3 + (i + .5)*pitch
            a, b = s - width/2, s + width/2
            depth = -.24 if m.detail else 0
            wall.panel(s, lo, width, hi - lo, pane(f, i, side), depth)
            if not m.detail:
                continue
            m.quad(wall.pt(a, lo), wall.pt(b, lo), wall.pt(b, lo, depth), wall.pt(a, lo, depth), FRAME)
            m.quad(wall.pt(a, hi, depth), wall.pt(b, hi, depth), wall.pt(b, hi), wall.pt(a, hi), REVEAL)
            m.quad(wall.pt(a, lo), wall.pt(a, lo, depth), wall.pt(a, hi, depth), wall.pt(a, hi), FRAME)
            m.quad(wall.pt(b, lo, depth), wall.pt(b, lo), wall.pt(b, hi), wall.pt(b, hi, depth), FRAME)


def loggia(m, wall, bays, width):
    """The eleventh floor stands back behind an open row of the same bays."""
    pitch = (wall.length - .6)/bays
    lo, hi, deep = LOGGIA + .3, LOGGIA + 2.72, -2.1
    wall.panel(wall.length/2, LOGGIA, wall.length, lo - LOGGIA, STONE, 0)
    wall.panel(wall.length/2, hi, wall.length, TOP - hi, STONE, 0)
    for i in range(bays + 1):
        a = 0 if i == 0 else .3 + i*pitch - (pitch - width)/2
        b = wall.length if i == bays else .3 + i*pitch + (pitch - width)/2
        wall.panel((a + b)/2, lo, b - a, hi - lo, STONE, 0)
        for s, flip in ((a, True), (b, False)):
            if s in (0, wall.length):
                continue
            q = [wall.pt(s, lo), wall.pt(s, lo, -.55), wall.pt(s, hi, -.55), wall.pt(s, hi)]
            m.quad(*(q[::-1] if flip else q), REVEAL)
    a, b = .3, wall.length - .3
    m.quad(wall.pt(a, lo), wall.pt(b, lo), wall.pt(b, lo, deep), wall.pt(a, lo, deep), DECK)
    m.quad(wall.pt(a, hi, deep), wall.pt(b, hi, deep), wall.pt(b, hi), wall.pt(a, hi), REVEAL)
    m.quad(wall.pt(a, lo), wall.pt(a, lo, deep), wall.pt(a, hi, deep), wall.pt(a, hi), REVEAL)
    m.quad(wall.pt(b, lo, deep), wall.pt(b, lo), wall.pt(b, hi), wall.pt(b, hi, deep), REVEAL)
    wall.panel(wall.length/2, lo, b - a, hi - lo, DARK, deep)
    for i in range(bays):
        s = .3 + (i + .5)*pitch
        if i in (2, 5):
            wall.panel(s, lo + .1, 1.5, hi - lo - .3, window("565049"), deep + .06)
        if m.detail:
            for z in (.32, .62, .92):
                m.beam(wall.pt(s - width/2, lo + z, -.18), wall.pt(s + width/2, lo + z, -.18), .035, FRAME, 4)


def storefront(m, wall, bays, width):
    """Two glazed shop floors in pale stone. Signs and the clock are left out."""
    pitch = (wall.length - .6)/bays
    lo, hi = .45, 7.75
    wall.panel(wall.length/2, -3, wall.length, 3 + lo, PALE, 0)
    wall.panel(wall.length/2, hi, wall.length, BASE - hi, PALE, 0)
    for i in range(bays + 1):
        a = 0 if i == 0 else .3 + i*pitch - (pitch - width)/2
        b = wall.length if i == bays else .3 + i*pitch + (pitch - width)/2
        wall.panel((a + b)/2, lo, b - a, hi - lo, PALE, 0)
    depth = -.35 if m.detail else 0
    for i in range(bays):
        s = .3 + (i + .5)*pitch
        a, b = s - width/2, s + width/2
        wall.panel(s, lo, width, hi - lo, DARK, depth)
        wall.panel(s, 4.05, width, .5, metal("8f9698"), depth + .08)
        if i in (1, 2, 4, 5):
            wall.panel(s, 1.15, 1.35, 1.7, warm("a38b6c"), depth + .06)
        if i in (2, 3):
            wall.panel(s, 5.1, 1.5, 1.8, window("655c51"), depth + .06)
        if m.detail:
            m.quad(wall.pt(a, lo), wall.pt(b, lo), wall.pt(b, lo, depth), wall.pt(a, lo, depth), PALE)
            m.quad(wall.pt(a, hi, depth), wall.pt(b, hi, depth), wall.pt(b, hi), wall.pt(a, hi), REVEAL)
            m.quad(wall.pt(a, lo), wall.pt(a, lo, depth), wall.pt(a, hi, depth), wall.pt(a, hi), PALE)
            m.quad(wall.pt(b, lo, depth), wall.pt(b, lo), wall.pt(b, hi), wall.pt(b, hi, depth), PALE)
            wall.box(s, 4.55, .07, .1, hi - 4.55, FRAME, depth + .08)
    # The middle bay is the shop door, below a thin steel canopy.
    door = wall.length/2
    wall.box(door, 3.65, 3.0, 1.1, .2, FRAME, .5)
    if m.detail:
        for s in (-.62, .62):
            wall.box(door + s, .02, 1.12, .12, 3.4, metal("747b7e"), .07)
        wall.box(wall.length/2, 8.55, wall.length, .16, .14, FRAME, .06)
        wall.box(wall.length/2, 9.16, wall.length, .16, .14, FRAME, .06)


def screen(m, x0, y0, x1, y1, z, top, inside, tint=SCREEN):
    """A plant enclosure whose walls rise above its floor."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    t = .2
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], inside, inner[::-1], top, tint)
    m.cap(outer, top, FRAME, [inner[::-1]])
    m.cap(inner, inside, DECK)


def louvres(m, wall, s, z, w, h):
    wall.panel(s, z, w, h, LOUVRE, .06)
    if m.detail:
        for i in range(int(h/.55)):
            wall.box(s, z + .2 + i*.55, w, .1, .1, SCREEN, .1)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .55, metal("8a8e8e"), 16 if m.detail else 8, cap=metal("4b5052"))
    if m.detail:
        m.column(x, y, z + .55, r*.24, .16, FRAME, 8)


def roof(m):
    inner = [(WEST+.28, FRONT+.3), (EAST-.3, FRONT+.3), (EAST-.3, INNER-.3),
             (WING-.3, INNER-.3), (WING-.3, BACK-.3), (WEST+.28, BACK-.3)]
    m.cap(PLAN, TOP, PALE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, SIDE)
    m.cap(inner, ROOF, DECK, [WELL[::-1]])
    # Sunken light well behind the front rooms.
    m.sides(WELL[::-1], 39.5, WELL[::-1], ROOF, REVEAL)
    m.cap(WELL, 39.5, "6f6d6a")
    m.box(8.35, -1.3, ROOF, 1.3, 4.0, 1.15, SCREEN, bottom=False)
    # West penthouse, then its open cooling enclosure at the north end.
    screen(m, -12.25, -4.1, -3.3, 12.5, ROOF, 48.85, 47.75)
    screen(m, -12.25, 12.52, -3.3, 19, ROOF, 48.85, 43.0)
    m.box(-7.8, 15.7, 43.0, 5.4, 4.2, 2.0, LOUVRE, bottom=False)
    fan(m, -7.8, 15.7, 45.0, 1.6)
    east = m.wall((-3.3, -4.1), (-3.3, 12.5))
    louvres(m, east, 11.4, 43.4, 5.2, 3.6)
    louvres(m, m.wall((-3.3, 12.52), (-3.3, 19)), 3.24, 43.4, 5.4, 3.3)
    louvres(m, m.wall((-3.3, 19), (-12.25, 19)), 4.47, 43.4, 7.8, 3.3)
    # Louvred cooling tower and the low steel-framed plant beside it.
    screen(m, -7.8, -13.35, -2.1, -5.6, ROOF, 46.3, 45.5, LOUVRE)
    for y in (-11.4, -7.5):
        fan(m, -4.95, y, 45.5, 1.35)
    m.box(3.5, -7.7, ROOF, 3.6, 7.2, 1.55, STEEL, top=metal("858d90"), bottom=False)
    if m.detail:
        ring = [(-7.8, -13.35), (-2.1, -13.35), (-2.1, -5.6), (-7.8, -5.6)]
        for a, b in edges(ring):
            w = m.wall(a, b)
            for i in range(5):
                w.box(w.length/2, 43.2 + i*.6, w.length - .2, .1, .12, SCREEN, .06)
        for y in (-10.3, -7.7, -5.1):
            m.rail([(2.2, y, 44.3), (2.5, y, 45.5), (3.6, y, 45.8), (4.7, y, 45.3), (5.0, y, 44.3)],
                   .12, STEEL, 5)
        m.box(-7.6, 5.6, 47.75, 1.5, 1.5, .8, FRAME, bottom=False)
        m.box(-7.2, 1.5, 47.75, 2.2, 1.2, .3, metal("d0cfca"), bottom=False)
        m.box(-.3, -5.4, ROOF, 1.1, 1.8, 1.0, metal("c3c3bd"), bottom=False)
        rail = [(EAST-.12, INNER-.1), (EAST-.12, FRONT+.12), (WEST+.12, FRONT+.12)]
        for a, b in zip(rail, rail[1:]):
            m.beam((*a, 44.35), (*b, 44.35), .035, FRAME, 4)
            n = 8 if a[1] == b[1] else 7
            for i in range(n + 1):
                x, y = (p + (q - p)*i/n for p, q in zip(a, b))
                m.beam((x, y, TOP), (x, y, 44.35), .03, FRAME, 4)


def yard(m):
    """Low rooms fill the parcel behind the east half."""
    def block(x0, x1, y0, y1, top):
        m.box((x0+x1)/2, (y0+y1)/2, -3, x1-x0, y1-y0, top+3, SIDE, top=DECK, bottom=False)
    block(4.52, 10.3, 2.42, 3.6, 5.7)
    block(4.52, 10.3, 3.62, 8.4, 7.45)
    block(4.52, 10.3, 8.42, 12.4, 5.0)
    block(4.52, 10.3, 12.42, 17.8, 7.5)
    block(4.52, 10.3, 17.82, 22.1, 4.85)


def build(m):
    front, east, court, wing, north, west = m.walls(PLAN)
    storefront(m, front, 7, 2.36)
    grid(m, front, 7, 2.36, 0)
    loggia(m, front, 7, 2.36)
    # Party walls are plain stone. The set-back faces repeat the office grid.
    for wall in (east, west):
        wall.panel(wall.length/2, -3, wall.length, TOP + 3, SIDE, 0)
    for side, (wall, bays) in enumerate(((court, 2), (wing, 6), (north, 5)), 1):
        wall.panel(wall.length/2, -3, wall.length, BASE + 3, SIDE, 0)
        grid(m, wall, bays, 2.2, side)
        wall.panel(wall.length/2, LOGGIA, wall.length, TOP - LOGGIA, STONE, 0)
    if m.detail:
        for f in range(1, FLOORS + 1):
            for wall in (east, west):
                wall.panel(wall.length/2, BASE + f*STOREY - .09, wall.length, .09, REVEAL, .03)
    roof(m)
    yard(m)
