"""Los Angeles Police Headquarters, the Police Administration Building of 2009.

An L of glass offices, sliced by a limestone wall that runs corner to corner.
First Street is on the negative Y side, Spring Street on positive X, Main
Street on negative X. Wall lines and heights follow the 2023 federal lidar.
"""
from art import glass, metal, warm

TIP = -61.0                          # where the diagonal meets the long wall
FACE = 5.5                           # long wall of the wedge, toward Spring
BACK = 38.6
SLOPE = 0.5181


def diagonal(y, inset=0.0):
    """X of the sliced wall at a given Y. Insets run square to the wall."""
    return FACE - (y - TIP) * SLOPE + inset * 1.1263


EAST, NORTH = -45.65, -0.65          # east block
INNER = -10.0                        # glass wall at the back of the cut
CUT = TIP + (FACE - INNER) / SLOPE
WEST, FRONT, REAR = 18.2, -55.0, 31.8   # long bar on Spring Street

PLACE = dict(
    name="Los Angeles Police Headquarters",
    at=[-118.24463495, 34.05202034],
    angle=142.0,
    group="attraction",
    view=[-11, -5, 20, 18.15, 64, -102],
    detail=60,
    replace=[[[5.5, -61.0], [5.5, -55.0], [18.2, -55.0], [18.2, 31.8], [17.9, 31.9], [17.9, 38.6],
              [-46.1, 38.6], [-45.65, -0.65], [-25.77, -0.65]]],
    lot=dict(ground=[[5.0, -62.4], [6.6, -62.4], [6.6, -56.1], [19.3, -56.1], [19.3, 39.7],
                     [-47.2, 39.7], [-46.8, -1.8], [-26.6, -1.8]], surface="plaza"),
)

STONE = "dad6cb"
SEAM = "c1bdb2"
BASE = "c6c1b5"
SOFFIT = "b9b6ae"
DECK = "c9c9c5"
WHITE = "dedfdc"
GARDEN = "8f9372"
GEAR = metal("b3b8ba")
DARK = metal("4a5156")
FRAME = metal("7f98a5")
PANE = glass("3f6783")
PALE = glass("8fb4c8")
DEEP = glass("243d4d")
ROOM = warm("5b7e92")

FLOOR = 4.1                          # storey height read from the slab edges
SECOND = 6.9
UNDER = 5.5                          # underside of the raised glass blocks
GARDEN_Z, EAST_TOP = 39.6, 40.7
SOFFIT_Z, DECK_Z, TOP = 43.8, 44.3, 50.1
BAR_Z, BAR_TOP = 44.2, 45.6


def mix(*key):
    """A repeatable value from 0 to 99 for one bay on one floor."""
    n = 17
    for k in key:
        n = (n * 131 + k * 37 + 11) % 10007
    return n * 7 % 100


def curtain_wall(m, a, b, z0, z1, seed, paint=PANE, busy=34, module=1.5):
    """Glass with slab lines and an uneven rhythm of pale vertical panels.

    The same few rooms are lit at both levels of detail.
    """
    w = m.wall(a, b)
    w.panel(w.length / 2, z0, w.length, z1 - z0, paint, 0)
    n = max(2, round(w.length / module))
    step = w.length / n
    floors = [(max(z, z0 + .15), min(z + FLOOR, z1))
              for z in (SECOND + FLOOR * i for i in range(-2, 11)) if z + FLOOR > z0 + 1.5 and z < z1 - 1.5]
    for f, (lo, hi) in enumerate(floors):
        if hi - lo < 1.6:
            continue
        i = 0
        while i < n:
            k = mix(seed, f, i)
            wide = 2 if k % 3 == 0 and i + 1 < n else 1
            s = (i + wide / 2) * step
            if hi - lo > 2.5 and mix(seed + 5, f, i) < 9:
                w.panel(s, lo + .85, wide * step - .2, hi - lo - 1.25, ROOM, .06)
            elif m.detail and k < busy:
                w.panel((i + .5) * step, lo + .55, step * .62, hi - lo - .65, PALE, .05)
            i += wide
        if lo > z0 + .5:
            w.panel(w.length / 2, lo - .16, w.length, .32, FRAME, .09)
    if m.detail:
        for i in range(0, n + 1, 2):
            w.panel(min(max(i * step, .06), w.length - .06), z0, .1, z1 - z0, FRAME, .11)


def stone(m, a, b, z0, z1, seams=True, skip=()):
    """Limestone panels in storey-high courses, with seams that shift by course."""
    w = m.wall(a, b)
    w.panel(w.length / 2, z0, w.length, z1 - z0, STONE, 0)
    if not (m.detail and seams):
        return w
    rows = [SECOND - .3 + FLOOR * i for i in range(-1, 11)]
    for f, z in enumerate(rows):
        if z0 + .4 < z < z1 - .4:
            w.panel(w.length / 2, z, w.length, .07, SEAM, .03)
        lo, hi = max(z, z0), min(z + FLOOR, z1)
        if hi - lo < .8:
            continue
        s = 1.6 + mix(f, 3) % 5 * .5
        while s < w.length - .5:
            if not any(p < s < q for p, q in skip):
                w.panel(s, lo, .055, hi - lo, SEAM, .03)
            s += (1.3, 2.0, 2.7)[mix(f, int(s * 10)) % 3]
    return w


def upstand(m, ring, z, top, paint=STONE):
    """Inner face of a parapet, seen from the roof."""
    m.sides(ring[::-1], z, ring[::-1], top, paint)


def band(m, outer, inner, z, paint):
    m.cap(outer, z, paint, [inner[::-1]])


def inset(d, back=None):
    """The wedge plan, drawn in from the sliced wall and from the other two sides."""
    back = d if back is None else back
    x = FACE - back
    y = TIP + (back + d * 1.1263) / SLOPE
    return [(x, y), (x, BACK - back), (diagonal(BACK - back, d), BACK - back)]


def wedge(m):
    tip, corner, far = inset(0)
    cut = (INNER, CUT)

    # The solid end of the sliced wall, with one tall slot beside the tip.
    w = stone(m, cut, tip, 0, TOP, skip=((26.0, 28.6),))
    w.panel(27.3, .3, 1.3, 43.0, DEEP, .05)
    if m.detail:
        for f in range(10):
            w.panel(27.3, SECOND + FLOOR * (f - 1) - .1, 1.3, .2, FRAME, .08)
            w.panel(30.2 + (f % 2) * 1.0, SECOND + FLOOR * (f - 1) + .1, .22, FLOOR - .5, "57544f", .05)
    # The beam that carries the same line across the cut and the garden.
    stone(m, far, cut, SOFFIT_Z, TOP)
    # Long face, seen above and beyond the Spring Street bar.
    stone(m, tip, (FACE, FRONT), 0, TOP)
    stone(m, (FACE, FRONT), (FACE, REAR), BAR_Z, TOP)
    stone(m, (FACE, REAR), corner, 0, TOP)
    # Second Street: a solid end, then a deep beam over the glass.
    stone(m, corner, (-8.7, BACK), 0, TOP)
    stone(m, (-8.7, BACK), far, SOFFIT_Z, TOP)
    m.cap([far, (INNER, BACK), cut], SOFFIT_Z, SOFFIT)
    m.faces[-1] = m.faces[-1][:1] + m.faces[-1][2:0:-1] + m.faces[-1][3:]     # face down

    lip, ledge = inset(.45), inset(1.75, .46)
    band(m, inset(0), lip, TOP, STONE)
    if m.detail:
        upstand(m, lip, 49.05, TOP)
        band(m, lip, ledge, 49.05, WHITE)
        upstand(m, ledge, DECK_Z, 49.05, WHITE)
        m.cap(ledge, DECK_Z, DECK)
    else:
        upstand(m, lip, DECK_Z, TOP)
        m.cap(lip, DECK_Z, DECK)

    # Raised deck in the narrow end.
    y = -42.0
    m.prism([(FACE - .5, inset(.5)[0][1]), (FACE - .5, y), (diagonal(y, .5), y)], DECK_Z, 47.5, WHITE)


def east(m):
    """The block toward Main Street, raised on columns, under a roof garden."""
    under = (diagonal(NORTH, 2.3), NORTH)
    curtain_wall(m, (EAST, BACK - .1), (EAST, NORTH), UNDER, EAST_TOP, 3)
    curtain_wall(m, (EAST, NORTH), (-25.0, NORTH), UNDER, EAST_TOP, 8)
    curtain_wall(m, (-25.0, NORTH), (INNER, NORTH), UNDER, SOFFIT_Z, 11, DEEP, 20)
    curtain_wall(m, (INNER, NORTH), (INNER, CUT), UNDER, SOFFIT_Z, 21, DEEP, 12, 2.0)
    curtain_wall(m, (-8.7, BACK - .1), (EAST, BACK - .1), UNDER, EAST_TOP, 31)
    m.quad((-8.7, BACK - 1.6, EAST_TOP), (-8.7, BACK, EAST_TOP), (-8.7, BACK, SOFFIT_Z),
           (-8.7, BACK - 1.6, SOFFIT_Z), STONE)

    # Garden, its rim and the top floor set back beneath the beam.
    roof = [(EAST, NORTH), (-24.0, NORTH), (-8.7, BACK - .1), (EAST, BACK - .1)]
    rim = [(EAST + .35, NORTH + .35), (-24.0, NORTH + .35), (-8.7, BACK - .45), (EAST + .35, BACK - .45)]
    m.cap(rim, GARDEN_Z, "bfbcb2")
    band(m, roof, rim, EAST_TOP, FRAME)
    upstand(m, rim[2:] + rim[:2], GARDEN_Z, EAST_TOP, FRAME)
    m.prism([(-44.6, 3), (-29.7, 3), (-42.6, 28.0), (-44.6, 28.0)], GARDEN_Z, 39.95, GARDEN)
    for i, (x, y, h) in enumerate(((-42.5, 18.5, 4.0), (-42.4, 6.0, 4.1), (-39.2, 12.4, 2.2),
                                   (-35.0, 9.4, 2.0))):
        if m.detail or i < 2:
            m.tree(x, y, 39.95, h)
    back = 37.0
    a, b = (diagonal(back, 2.3), back), (diagonal(NORTH, 2.3), NORTH)
    top = m.wall(a, b)
    top.panel(top.length / 2, GARDEN_Z, top.length, SOFFIT_Z - GARDEN_Z, DEEP, 0)
    rear = m.wall((-8.7, back), a)
    rear.panel(rear.length / 2, GARDEN_Z, rear.length, SOFFIT_Z - GARDEN_Z, DEEP, 0)
    m.column(-43.2, 37.2, GARDEN_Z, .42, SOFFIT_Z - GARDEN_Z, WHITE, 10 if m.detail else 6, cap=False)
    if m.detail:
        for w in (top, rear):
            for i in range(1, int(w.length / 3)):
                w.panel(i * 3, GARDEN_Z, .12, SOFFIT_Z - GARDEN_Z, FRAME, .04)

    # Ground floor: stone toward Second Street, a recessed lobby on the plaza.
    m.cap([(EAST, BACK - .1), (INNER, BACK - .1), (INNER, NORTH), (EAST, NORTH)], UNDER, SOFFIT)
    for i in (1, 2):
        f = m.faces[-i]
        m.faces[-i] = (f[0], f[2], f[1], f[3])
    lobby = NORTH + 3.4
    for a, b, paint in (((-8.7, BACK - .3), (EAST + .5, BACK - .3), BASE),
                        ((EAST + .5, BACK - .3), (EAST + .5, lobby), BASE),
                        ((EAST + .5, lobby), (INNER, lobby), DEEP),
                        ((INNER, lobby), (INNER, CUT), BASE)):
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, UNDER, paint, 0)
        if paint is DEEP:
            for i in range(11):
                s = (i + .5) * w.length / 11
                if i in (2, 3, 6, 9):
                    w.panel(s, .3, 2.7, 3.6, ROOM, .05)
                if m.detail:
                    w.panel(i * w.length / 11 + .1, 0, .16, UNDER, FRAME, .08)
        elif m.detail:
            for z in (1.8, 3.6):
                w.panel(w.length / 2, z, w.length, .06, SEAM, .03)
    w = m.wall((-8.7, BACK - .1), (EAST, BACK - .1))
    w.panel(w.length / 2, UNDER - 1.0, w.length, 1.0, DARK, 0)
    if m.detail:
        w = m.wall((INNER, NORTH), (INNER, CUT))
        for i in range(8):
            w.panel(4 + i * 3, 2.4, 1.1, .7, DEEP, .06)
    for x in (-44.6, -36.0, -27.4, -18.8):
        m.column(x, NORTH + .8, 0, .38, UNDER, WHITE, 8 if m.detail else 5, cap=False)


def spring(m):
    """The long glass bar beside Spring Street."""
    curtain_wall(m, (FACE, FRONT), (WEST, FRONT), 0, BAR_TOP, 41, DEEP, 22, 1.6)
    curtain_wall(m, (WEST, FRONT), (WEST, REAR), 2.0, BAR_TOP, 47, PANE, 34, 1.6)
    curtain_wall(m, (WEST, REAR), (FACE, REAR), 2.0, BAR_TOP, 53, DEEP, 22, 1.6)
    for a, b in (((WEST, FRONT), (WEST, REAR)), ((WEST, REAR), (FACE, REAR))):
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, 2.0, BASE, 0)
    outer = [(FACE, FRONT), (WEST, FRONT), (WEST, REAR), (FACE, REAR)]
    inner = [(FACE, FRONT + .35), (WEST - .35, FRONT + .35), (WEST - .35, REAR - .35), (FACE, REAR - .35)]
    m.cap(inner, BAR_Z, WHITE)
    band_ring = outer + inner[::-1]
    m.cap(band_ring, BAR_TOP, FRAME)
    for a, b in zip(inner, inner[1:]):
        m.quad((*b, BAR_Z), (*a, BAR_Z), (*a, BAR_TOP), (*b, BAR_TOP), FRAME)
    # Low stone block behind the bar.
    m.box(11.7, 36.8, 0, 12.4, 3.6, 6.4, STONE, bottom=False)
    # The curved guard rail on the white roof.
    arc = [(5.6, -44.1), (7.5, -43.3), (9.6, -41.3), (10.9, -39.0), (10.9, -32.6), (9.5, -30.6), (7.4, -28.9), (5.6, -28.3)]
    for a, b in zip(arc, arc[1:]):
        for p, q in ((a, b), (b, a)):
            m.quad((*p, 46.8), (*q, 46.8), (*q, 47.2), (*p, 47.2), DARK)
    if m.detail:
        for x, y in arc[1:-1]:
            m.box(x, y, BAR_Z, .14, .14, 2.8, DARK, bottom=False)


def rooftop(m):
    """Plant rooms and equipment inside the parapet."""
    def room(x0, y0, x1, y1, top, paint=WHITE):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, DECK_Z, x1 - x0, y1 - y0, top - DECK_Z, paint, bottom=False)
    m.prism([(-34.4, 20.8), (-28.4, 9.2), (-25.1, 9.2), (-25.1, 35), (-34.4, 35)], DECK_Z, 50.0, WHITE)
    room(-25.1, 6.6, -7.6, 24, 50.25)
    room(-20, 27, -7.6, 35.4, 50.0)
    room(-20, 24, -7.6, 27, 47.2, GEAR)
    # A duct that loops back on itself, and the long runs beside it.
    room(-7.6, 12.7, -5.3, 35.8, 49.6, GEAR)
    room(-5.3, 33.4, -.2, 35.8, 49.6, GEAR)
    room(-2.4, 22.7, -.2, 33.4, 49.6, GEAR)
    room(-5.3, 13.0, -1.5, 19.3, 50.0)
    room(-7.0, 1.2, -4.2, 12.7, 46.4, GEAR)
    room(-.3, -15.7, 1.8, -5.8, 46.6, GEAR)
    room(-7, -27, .7, -17.5, 49.85)
    room(-1.5, -41.5, 5.0, -29.5, 50.0, GEAR)
    room(-1.4, -42, .3, -39.9, 52.4, GEAR)
    room(.7, -31.1, 3.7, -30.2, 52.5, GEAR)
    room(2.2, -5.7, 3.7, -4.3, 52.1, GEAR)
    # Slim masts on the parapet.
    for x, y, z in ((diagonal(-8.8, .25), -8.8, 52.0), (diagonal(-15.0, .25), -15.0, 52.2),
                    (5.25, -59.9, 51.6), (-16.2, 38.35, 52.0), (-10.0, 38.35, 52.0)):
        m.box(x, y, TOP - .2, .22, .22, z - TOP + .2, "a5483a" if y > -20 and y < 0 else DARK, bottom=False)
    if not m.detail:
        return
    for i in range(3):
        for j in range(2):
            m.column(-21.5 + i * 5, 11 + j * 7.5, 50.25, 1.5, .5, DARK, 10)
    for x, y in ((-1.0, 8.6), (-1.0, 3.2), (-6.2, -8.4), (-6.2, -13.0)):
        m.box(x, y, DECK_Z, 2.4, 1.8, 1.7, GEAR, bottom=False)
    for i in range(4):
        m.box(-29.0, 16.5 + i * 4.6, 50.0, 5.5, .3, .25, DARK, bottom=False)


def build(m):
    wedge(m)
    east(m)
    spring(m)
    rooftop(m)
    # Flat paving under the raised block and around the walls.
    if m.detail:
        m.cap([(EAST, NORTH), (INNER, NORTH), (INNER, NORTH + 3.4), (EAST, NORTH + 3.4)], .04, "c8c3b8")
