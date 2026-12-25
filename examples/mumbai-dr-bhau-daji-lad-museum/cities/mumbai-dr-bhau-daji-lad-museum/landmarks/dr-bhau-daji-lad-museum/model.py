"""The Palladian city museum in the garden at Byculla, Mumbai. Entrance to the south."""
from math import cos, pi, sin
from art import clay, edges, glass, lit, metal, rectangle, warm

W, D = 22.6, 54.3          # walls, inside the eaves of the approximate plan
HX, HY = W/2, D/2
PX, PY, IN = 6.6, 9.3, .6  # corner pavilions, and the setback between them
FLOOR, BELT, EAVE, DECK, RAIL = 1.3, 7.25, 13.75, 14.95, 16.15

PLACE = dict(name="Dr. Bhau Daji Lad Museum", at=[72.8348503, 18.97918512],
             group="attraction", angle=-13.9, view=[0, -5, 7, 19.25, 62, -42], detail=60,
             replace=[[-12.05, -27.9, 12.05, 27.9]],
             lot=dict(ground=[-12.7, -31.7, 12.7, 28.6], surface="plaza"))

MINT = "b7d3bb"
SHADE = "a2c1a8"
CREAM = "efe5d5"
STONE = "ddd0bc"
GROOVE = "c5b7a3"
TERRA = "b9926f"
TERRACE = "c8c2b4"
STEP = "6d6a68"
PANE = glass("3d4a50")
VOID = glass("272c2e")
ROOM = warm("a58f6c")
IRON = metal("3f7f61")
TILE = clay("976a58")
RIDGE = clay("7c5547")


def outline(o=0, back=0):
    """Plan with four recessed centers. `o` pushes every wall outward."""
    x, y, r = HX+o, HY+o, IN+back
    a, b = HX-PX+o, HY-PY+o
    return [(-x, -y), (-a, -y), (-a, r-y), (a, r-y), (a, -y),
            (x, -y), (x, -b), (x-r, -b), (x-r, b), (x, b),
            (x, y), (a, y), (a, y-r), (-a, y-r), (-a, y),
            (-x, y), (-x, b), (r-x, b), (r-x, -b), (-x, -b)]


def slab(w, s, z, width, h, o, d, tint, under=False):
    """A block fixed to a wall, without its hidden back."""
    m, a, b = w.model, s-width/2, s+width/2
    p = [w.pt(a, z, o), w.pt(a, z, o+d), w.pt(b, z, o+d), w.pt(b, z, o)]
    q = [(x, y, z+h) for x, y, _ in p]
    for i in range(3):
        m.quad(p[i], p[i+1], q[i+1], q[i], tint)
    m.quad(*q, tint)
    if under:
        m.quad(*p[::-1], tint)


def gable(w, s, z, width, h, o, d, tint, curved):
    """Triangular or segmental window head, closed on top."""
    n = (6 if w.model.detail else 2) if curved else 2
    pts = [(s+width*(i/n-.5), z+h*(sin(pi*i/n) if curved else (i == 1))) for i in range(n+1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        w.model.quad(w.pt(a, za, o+d), w.pt(b, zb, o+d), w.pt(b, zb, o), w.pt(a, za, o), tint)
        w.model.tri(w.pt(s, z, o+d), w.pt(b, zb, o+d), w.pt(a, za, o+d), tint)


def band(w, s, z, r, thick, o, tint):
    """Archivolt over a round opening."""
    n = 10 if w.model.detail else 3

    def at(i, k):
        return w.pt(s+k*cos(pi*i/n), z+k*sin(pi*i/n), o)
    for i in range(n):
        w.model.quad(at(i, r), at(i, r+thick), at(i+1, r+thick), at(i+1, r), tint)


def sash(w, s, z, width, h, o, on):
    """Dark glazing. An occupied room lights one of its two leaves."""
    w.panel(s, z, width, h, PANE, o+.03)
    if on:
        w.panel(s-width*.25, z+.1, width*.4, h*.66, ROOM, o+.055)
    if w.model.detail:
        w.panel(s, z, .1, h, CREAM, o+.08)
        w.panel(s, z+h*.7, width, .1, CREAM, o+.08)


def opening(w, s, z, h, o, head, on, width=1.3):
    """Tall framed window with a projecting sill and one of three heads."""
    m = w.model
    if m.detail:
        for t in (-1, 1):
            slab(w, s+t*(width/2+.17), z-.1, .34, h+.4, o, .17, CREAM)
        w.panel(s, z+h, width, .3, CREAM, o+.15)
        slab(w, s, z-.3, width+1, .22, o, .3, CREAM, True)
        slab(w, s, z-.85, width+.75, .55, o, .1, CREAM)
        for t in (-1, 1):
            slab(w, s+t*(width/2+.31), z+h-.22, .2, .5, o+.17, .16, STONE)
    else:
        w.panel(s, z-.6, width+.68, h+.9, CREAM, o+.02)
    sash(w, s, z, width, h, o+(0 if m.detail else .03), on)
    if m.detail or not head:
        slab(w, s, z+h+.28, width+1.05, .17, o, .42, CREAM, m.detail)
    if head:
        gable(w, s, z+h+.45, width+1.05, .5, o, .36, CREAM, head == 2)


def quoins(w, s, side, z, top):
    """Alternating blocks. `side` marks the free edge that stays straight."""
    if not w.model.detail:
        w.panel(s+side*-.44, z, .88, top-z, CREAM, .04)
        return
    n = round((top-z)/.54)
    h = (top-z)/n
    for i in range(n):
        width = 1.04 if i % 2 else .74
        slab(w, s-side*width/2, z+i*h+.03, width, h-.09, 0, .1, CREAM)


def capital(m, x, y, z):
    if m.detail:
        m.lathe(x, y, [(.31, z), (.36, z+.32), (.52, z+.66)], TERRA, 8)
    else:
        m.column(x, y, z, .31, .66, TERRA, 5, .5, False)


def column(w, s):
    m, z = w.model, BELT+.62
    x, y = w.xy(s, -.14)
    n = 12 if m.detail else 5
    if m.detail:
        m.column(x, y, z, .47, .2, CREAM, 10, .42)
    m.column(x, y, z+(.2 if m.detail else 0), .37, 4.84 if m.detail else 5.04, CREAM, n, .31, False)
    capital(m, x, y, z+5.04)


def ressaut(w, s):
    """The moldings step forward over each column, up to a parapet pedestal."""
    slab(w, s, BELT, 1.2, .62, -IN, .92, CREAM, w.model.detail)
    if w.model.detail:
        slab(w, s, EAVE-.18, .92, .78, -IN, .86, MINT, True)
    slab(w, s, EAVE+.6, 1.25, .6, -IN, 1.2, CREAM, w.model.detail)
    slab(w, s, DECK, .82, 1.32, -IN-.2, .9, CREAM)


def pier(w, s, width):
    """Rusticated lower pier, plain painted shaft above the impost."""
    slab(w, s, FLOOR-.35, width, 3.25 if w.model.detail else 3.45, -IN, .55, CREAM)
    if w.model.detail:
        slab(w, s, FLOOR+2.9, width+.16, .2, -IN, .64, CREAM, True)
    slab(w, s, FLOOR+3.1, width-.14, 2.85, -IN, .46, MINT)
    if w.model.detail:
        for i in range(1, 7):
            w.panel(s, FLOOR-.35+i*.46, width, .06, GROOVE, -.035)
        w.panel(s, FLOOR+3.5, width*.5, 1.75, SHADE, -.12)


def lower_arch(w, s, r, on, door=False):
    spring = FLOOR+3.1
    if door:
        w.panel(s, FLOOR, 2*r, 3.1, VOID, -IN+.05)
        if on:
            w.panel(s, FLOOR+.05, r*.9, 2.6, ROOM, -IN+.08)
    else:
        w.panel(s, FLOOR+.4, 2*r, 2.7, PANE, -IN+.05)
        if on:
            w.panel(s-r*.5, FLOOR+.6, r*.8, 1.9, ROOM, -IN+.08)
        if w.model.detail:
            w.panel(s, FLOOR+.4, .1, 2.7, CREAM, -IN+.1)
    n = 8 if w.model.detail else 3
    c = w.pt(s, spring, -IN+.05)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        w.model.tri(c, w.pt(s+r*cos(a), spring+r*sin(a), -IN+.05),
                    w.pt(s+r*cos(b), spring+r*sin(b), -IN+.05), VOID)
    band(w, s, spring, r, .32, -IN+.09, CREAM)
    if w.model.detail:
        slab(w, s, spring+r-.05, .3, .65, -IN, .24, CREAM)


def facade(w, side):
    """One elevation, with a longer colonnade on each flank."""
    flank = side in (1, 3)
    pav, rooms, bays = (PY, 2, 9) if flank else (PX, 1, 3)
    length = w.length
    pitch = (length-2*pav)/bays
    upper, low = BELT+1.45, FLOOR+1.15

    def on(floor, i):
        return (side*5+floor*3+i*7+i*i*3) % 11 < 3

    for end in (0, 1):
        for i in range(rooms):
            t = pav*(i+.5)/rooms if rooms == 1 else (2.55 if i == 0 else 6.75)
            s = length-t if end else t
            k = i+end*(bays+rooms)
            opening(w, s, low, 3.15, 0, 0, on(0, k))
            opening(w, s, upper, 3.15, 0, 2, on(1, k))
        for s, edge in ((0, -1), (pav, 1)) + (((4.65+.44, 1),) if flank else ()):
            s, edge = (length-s, -edge) if end else (s, edge)
            quoins(w, s, edge, FLOOR, BELT)
            quoins(w, s, edge, BELT+.62, EAVE)

    for i in range(bays):
        s = pav+(i+.5)*pitch
        opening(w, s, upper, 2.95, -IN, 2 if i % 2 else 1, on(1, i+rooms), 1.2)
        lower_arch(w, s, .98 if side == 0 and i == 1 else (.82 if flank else .72),
                   on(0, i+rooms) or (side == 0 and i == 1), side == 0)
        if w.model.detail:
            # Short balcony balustrade below each upper window.
            slab(w, s, BELT+1.2, 1.85, .13, -IN, .43, CREAM, True)
            for j in range(5):
                slab(w, s+(j-2)*.38, BELT+.62, .16, .58, -.4, .16, CREAM)
    spots = ([pav+pitch*i for i in range(1, bays)] if flank else
             [pav+.48, pav+pitch, pav+2*pitch, length-pav-.48])
    for s in spots:
        pier(w, s, 1.35 if flank else .94)
        column(w, s)
        ressaut(w, s)


def urn(m, x, y, z):
    if m.detail:
        m.lathe(x, y, [(.2, z), (.1, z+.2), (.31, z+.52), (.27, z+.68), (.1, z+.8), (0, z+1)], TERRA, 8)
    else:
        m.lathe(x, y, [(.14, z), (.31, z+.52), (0, z+1)], TERRA, 5)


def parapet(m):
    path = outline(-.22)
    corners = {0, 1, 4, 5, 6, 9, 10, 11, 14, 15, 16, 19}
    for i, (a, b) in enumerate(edges(path)):
        w = m.wall(a, b)
        s = w.length/2
        if m.detail:
            w.box(s, DECK, w.length, .36, .2, CREAM)
        w.box(s, RAIL-.2, w.length, .42, .2, CREAM)
        if w.length > 1:
            if m.detail:
                n = int(w.length/.46)
                for j in range(n):
                    x, y = w.xy((j+.5)*w.length/n)
                    m.column(x, y, DECK+.2, .13, .8, CREAM, 4, .09, False, pi/4+w.angle)
            else:
                # Broad gaps keep the pierced rail legible from afar.
                n = max(2, int(w.length/2.2))
                for j in range(n):
                    w.panel((j+.5)*w.length/n, DECK, 1.1, 1, CREAM, 0)
                    m.wall(b, a).panel((j+.5)*w.length/n, DECK, 1.1, 1, CREAM, 0)
        if i in corners:
            x, y = a
            m.box(x, y, DECK, .95, .95, 1.32, CREAM, bottom=False)
            urn(m, x, y, DECK+1.32)


def cornice(m):
    m.prism(outline(.1), EAVE, EAVE+.2, CREAM)
    m.prism(outline(.05), EAVE+.2, EAVE+.62, MINT, cap=False)
    m.prism(outline(.42), EAVE+.62, EAVE+.86, STONE, bottom=True)
    m.prism(outline(.75), EAVE+.86, DECK, CREAM, cap=TERRACE, bottom=True)
    if m.detail:
        for a, b in edges(outline(.42)):
            w = m.wall(a, b)
            if w.length < 1:
                continue
            n = int(w.length/1)
            for j in range(n):
                slab(w, (j+.5)*w.length/n, EAVE+.64, .24, .21, 0, .27, TERRA)


def roof(m):
    """Low tiled hip behind the parapet. Its plan and pitch are estimates."""
    x, y, low, top = 6.6, 21.4, DECK+.62, 17.1
    m.prism(rectangle(0, 0, 12.6, 42.2), DECK, low, STONE, cap=False)
    a, b, c, d = (-x, -y, low), (x, -y, low), (x, y, low), (-x, y, low)
    s, n = (0, -y+x, top), (0, y-x, top)
    m.tri(a, b, s, TILE)
    m.quad(b, c, n, s, TILE)
    m.tri(c, d, n, TILE)
    m.quad(d, a, s, n, TILE)
    if m.detail:
        m.quad(a, d, c, b, STONE)
        m.beam(s, n, .13, RIDGE, 4)
        for p, q in ((a, s), (b, s), (c, n), (d, n)):
            m.beam(p, q, .1, RIDGE, 4)
        for w in m.walls(rectangle(0, 0, 12.6, 42.2)):
            w.row(round(w.length/3), DECK+.12, .4, 1.7, SHADE, .5)


def lamp(m, x, y):
    m.column(x, y, 0, .34, .7, IRON, 8 if m.detail else 4, .16)
    m.column(x, y, .7, .1, 3.5, IRON, 6 if m.detail else 3, .07, False)
    if m.detail:
        m.box(x, y, 3.55, .95, .1, .1, IRON)
        m.column(x, y, 4.12, .22, .12, IRON, 8)
    m.ellipsoid(x, y, 4.5, .29, .29, .32, lit("ffe2ad"), 8 if m.detail else 4, 4 if m.detail else 2)
    m.light(x, y, 4.5, 7, "ffd497")


def entrance(m):
    """Broad stair, flanking podium blocks, east ramp and two garden lamps."""
    front, top = -HY, FLOOR
    m.box(0, front-.4, 0, 9.4, 1.6, top, TERRACE, bottom=False)
    count = 9 if m.detail else 4
    for i in range(count):
        h, run = top*(count-i)/(count+1), 2.7/count
        y = front-1.2-run*(i+.5)
        m.box(0, y, 0, 8.5, run, h, STEP, bottom=False)
    for t in (-1, 1):
        m.box(t*4.72, front-1.95, 0, .94, 3.7, top-.12, MINT, bottom=False)
        m.box(t*4.72, front-1.95, top-.12, 1.1, 3.8, .16, CREAM)
        lamp(m, t*4.72, front-4.2)
        # Low bed with a blank name wall.
        m.box(t*8.45, front-1.5, 0, 6.4, 2.6, .42, CREAM, top="718b52", bottom=False)
        m.box(t*8.45, front-1.75, .42, 4.1, .3, 1.05, "68696a", bottom=False)
    x0, x1, y0, y1 = 5.3, 12, front-4, front-2.95
    ramp = [(x0, y0, 1.18), (x1, y0, .12), (x1, y1, .12), (x0, y1, 1.18)]
    m.quad(*ramp, "cbb995")
    m.quad((x0, y0, 0), (x1, y0, 0), ramp[1], ramp[0], CREAM)
    m.quad((x1, y1, 0), (x0, y1, 0), ramp[3], ramp[2], CREAM)
    m.quad((x1, y0, 0), (x1, y1, 0), ramp[2], ramp[1], CREAM)
    if m.detail:
        for y in (y0+.08, y1-.08):
            m.beam((x0, y, 2.08), (x1, y, 1.02), .045, IRON, 4)
            for i in range(5):
                x = x0+(x1-x0)*i/4
                z = 1.18-1.06*i/4
                m.beam((x, y, z), (x, y, z+.9), .035, IRON, 4)
    # Thin glazed canopy and blank panel over the three doors.
    m.box(0, front-.3, 4.62, 9.1, 1.7, .1, metal("5f716c"))
    m.box(0, front+.42, 6.3, 3.3, .24, .62, "68757a")
    m.light(0, front-1.3, 2.2, 4.6, "ffd08c")


def build(m):
    m.prism(outline(.22), 0, FLOOR-.35, SHADE, cap=CREAM)
    m.prism(outline(), FLOOR-.35, DECK-.3, MINT, cap=False)
    m.prism(outline(.14), BELT, BELT+.28, CREAM, bottom=True)
    m.prism(outline(.34), BELT+.28, BELT+.62, CREAM, bottom=True)
    for side, wall in enumerate(m.walls([(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)])):
        facade(wall, side)
        for t in (.18, .5, .82):
            m.light(*wall.xy(wall.length*t, 1.4), 2.4, 7, "ffd9a2")
    cornice(m)
    parapet(m)
    roof(m)
    entrance(m)
