"""International Square: three joined office blocks around a glazed atrium.

The same survey outline also covers the separate glass building at 1800 K
Street, so its corner is drawn here to keep the block whole.
"""
from math import cos, sin, tau, hypot
from hashlib import md5
from art import Model, ashlar, glass, metal, warm, lit, edges
from details import flag, shrub

PLACE = dict(
    name='International Square',
    at=[-77.042572, 38.9019028],
    angle=0,
    group='building',
    order=80,
    detail=62,
    replace=[[0, 0, 112, 84]],
    view=[-4, 2, 17, 17.55, 57, 146],
)

CONCRETE = ashlar("d3c6ac")
EDGE = "d2c7b0"
SOFFIT = "b5ab98"
PARTY = "c4b9a3"
RIBBON = glass("3d4c54")
SHOP = glass("37434a")
FRAME = metal("4a4f50")
DARK = metal("343a3d")
GRAVEL, GREY, PAVER, WHITE = "c9b58f", "8f8f8b", "d3cabb", "dcdcd6"
ROOMS = [warm("4c5354"), warm("565a57"), warm("474f52")]

# Storeys 3-9 rise above the arcade. The tenth is recessed, 11 and 12 oversail.
FLOOR = 3.2
ARCADE = 7.8
TENTH = ARCADE+7*FLOOR
UPPER = TENTH+FLOOR
ROOF = UPPER+2*FLOOR
CROWN = ROOF+.8
SILL, HEAD = .95, 2.5


def chance(*key):
    return int.from_bytes(md5(repr(key).encode()).digest()[:4], 'big')/2**32


def inset(ring, d):
    """Offset each edge of a counterclockwise plan by its own distance."""
    n = len(ring)
    dist = [d.get(i, d["all"]) for i in range(n)] if isinstance(d, dict) else [d]*n
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % n]
        u = (p[0]-a[0], p[1]-a[1]); v = (b[0]-p[0], b[1]-p[1])
        k, l = hypot(*u), hypot(*v)
        u = (u[0]/k, u[1]/k); v = (v[0]/l, v[1]/l)
        e, f = dist[i-1], dist[i]
        cross = u[0]*v[1]-u[1]*v[0]
        if abs(cross) < .01:
            out.append((p[0]-v[1]*f, p[1]+v[0]*f))
            continue
        # Intersection of the two shifted lines.
        s = (f-e*(u[0]*v[0]+u[1]*v[1]))/cross
        out.append((p[0]-u[1]*e-u[0]*s, p[1]+u[0]*e-u[1]*s))
    return out


def underside(m, ring, z, tint):
    start = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[start:] = [(a, c, b, t) for a, b, c, t in m.faces[start:]]


def belt(m, outer, inner, z, top, blank, tint=CONCRETE):
    """A projecting concrete spandrel with real upper and lower ledges."""
    for i, ((a, b), (c, d)) in enumerate(zip(edges(outer), edges(inner))):
        if i in blank:
            continue
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), EDGE)
        if m.detail:
            m.quad((*b, z), (*a, z), (*c, z), (*d, z), SOFFIT)


def bush(m, x, y, z, r, tint):
    if m.detail:
        shrub(m, x, y, z, r, tint, 8)
    else:
        m.box(x, y, z, r*1.5, r*1.5, r*1.5, tint, bottom=False)


def ribbons(m, plan, z, floors, blank=(), crown=.0, first=0):
    """Continuous dark windows held behind concrete bands."""
    inner = inset(plan, .38)
    top = z+floors*FLOOR
    for i, ((a, b), (c, d)) in enumerate(zip(edges(plan), edges(inner))):
        if i in blank:
            m.quad((*a, z), (*b, z), (*b, top+crown), (*a, top+crown), PARTY)
            continue
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), RIBBON)
        w = m.wall(c, d)
        bays = max(1, round(w.length/2.9))
        step = w.length/bays
        if m.detail and w.length > 3:
            for j in range(bays*2+1):
                w.panel(min(max(j*step/2, .1), w.length-.1), z, .11, top-z, FRAME, .09)
        if w.length < 3:
            continue
        for f in range(floors):
            busy = .08+.2*chance("floor", f+first, i)
            for j in range(bays):
                if chance("room", f+first, i, round(w.a[0]), j) < busy:
                    w.panel((j+.5)*step, z+f*FLOOR+SILL+.08, step-.35, HEAD-SILL-.16,
                            ROOMS[(j+f) % 3], .045)
    for f in range(floors+1):
        low = z if f == 0 else z+f*FLOOR-(FLOOR-HEAD)
        high = top+crown if f == floors else z+f*FLOOR+SILL
        belt(m, plan, inner, low, high, blank)
    return inner


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .35, "d8d9d4", 14 if m.detail else 7, cap="3f484c")
    if m.detail:
        m.column(x, y, z+.36, r*.24, .16, "dfe0da", 7)
        for i in range(6):
            a = tau*i/6
            p = [(x+r*k*cos(a+t), y+r*k*sin(a+t)) for k, t in ((.2, 0), (.86, -.13), (.86, .13))]
            m.tri(*[(*q, z+.41) for q in p], "a9b0b0")


def unit(m, x, y, z, w, d, h, tint="b9bdb9"):
    m.box(x, y, z, w, d, h, tint, top="cfd1cb", bottom=False)


def arcade(m):
    # Shops and the second floor stand behind the round perimeter columns.
    core = [(-55.6, -43.6), (37, -43.6), (37, -29), (57.4, -29), (57.4, -9),
            (25.3, -9), (25.3, 43.4), (-42, 43.4), (-48.6, 34.6), (-55.6, 34.6)]
    m.prism(core, -3, ARCADE, "b9ae99", cap=False)
    for i, w in enumerate(m.walls(core)):
        if i in (4, 5):
            continue
        n = max(1, round(w.length/4.1))
        step = w.length/n
        for j in range(n):
            s = (j+.5)*step
            on = chance("shop", i, j)
            w.panel(s, .35, step-.55, 3.35, warm("5c5347") if on < .3 else SHOP, .06)
            w.panel(s, 5.4, step-.18, 1.85, ROOMS[j % 3] if on > .84 else RIBBON, .06)
            if m.detail:
                w.panel(s, 2.75, step-.55, .13, FRAME, .11)
                w.panel(s, .35, .11, 3.35, FRAME, .11)
                w.box(s, 3.72, step-.5, 1.1, .16, DARK, .55)
    sides = 14 if m.detail else 5
    posts = [(-59+.05+i*8.42, -46.9) for i in range(15)]
    posts += [(-58.9, -38.4+i*8.6) for i in range(9)]
    posts += [(60.7, -28.2), (60.7, -19.4), (60.7, -10.8), (59.1, -38.6)]
    posts += [(-32.6+i*8.2, 46.7) for i in range(7)]
    posts += [(44, -37), (52, -33.5)]
    for x, y in posts:
        m.column(x, y, -3, .74, ARCADE+3, EDGE, sides, cap=False)
    # The open corner on 18th Street: station lift and the escalator well.
    m.box(49.7, -39.6, -1, 5.4, 4.2, 5.8, DARK, top="4b5154", bottom=False)
    m.box(45.8, -33, .06, 13, 4.4, .06, "30373a", bottom=False)
    for y in (-35.3, -30.7):
        m.box(45.8, y, -1, 13.2, .3, 2, "aaa69c", bottom=False)
    m.box(39.2, -33, -1, .3, 4.8, 2, "aaa69c", bottom=False)
    m.light(47, -37, 6.8, 11, "ffcf93")
    m.light(-48, 41, 6.6, 9, "ffcf93")


def corner(m):
    """Stepped terraces behind the angled wall at K and 19th streets."""
    for f, (x, t) in enumerate(((-42.5, .9), (-46, .72), (-41, 1))):
        p = (-59.1+7.5*t, 48-12.4*t)
        z = ARCADE+f*FLOOR
        plan = MAIN[:-1]+[(x, 48), (x-2.2, 43.7), p, (-59.1, 48), (-60.2, 48)]
        ribbons(m, plan, z, 1, blank={6, 10, 11}, first=f)
        underside(m, plan, z, SOFFIT)
        m.cap(plan, z+FLOOR, EDGE)
    # Its freestanding lower end reaches the pavement.
    fin = [(-60.2, 44.2), (-58.3, 44.6), (-51.2, 35.2), (-50.6, 35.6), (-59.1, 48), (-60.2, 48)]
    m.prism(fin, -3, ARCADE, CONCRETE, cap=False)
    w = m.wall((-50.6, 35.6), (-59.1, 48))
    w.panel(4.8, .2, 3.9, 3.5, SHOP, .06)
    m.column(-44.6, 46.8, -3, .8, ARCADE+3*FLOOR+3, EDGE, 14 if m.detail else 8, cap=False)


MAIN = [(-60.2, -48.2), (60.4, -48.2), (60.4, -37.6), (62.1, -35.8), (62.1, -9),
        (25.3, -9), (25.3, 4.8), (25.3, 48), (-60.2, 48)]
TOP = [(-60.2, -48.2), (23, -48.2), (23.8, -46.4), (37.4, -46.4), (38.2, -48.2),
       (60.4, -48.2), (60.4, -37.6), (62.1, -35.8), (62.1, -9), (25.3, -9), (25.3, 4.8),
       (25.3, 48), (-33.2, 48), (-34, 46), (-38.2, 46), (-39, 48), (-60.2, 48),
       (-60.2, 14), (-58.3, 13.2), (-58.3, 3.4), (-60.2, 2.6)]


def offices(m):
    corner(m)
    z = ARCADE+3*FLOOR
    underside(m, MAIN, z, SOFFIT)
    ribbons(m, MAIN, z, 4, blank={6}, crown=.9, first=3)
    m.cap(MAIN, TENTH, "a69c8b")
    # Loggia on the tenth floor.
    back = inset(MAIN, {"all": 2.5, 4: .4, 5: .4, 6: .02})
    m.sides(back, TENTH, back, UPPER, RIBBON)
    for i, w in enumerate(m.walls(back)):
        if i == 6:
            w.panel(w.length/2, TENTH, w.length, FLOOR, PARTY, .015)
        elif w.length > 5:
            n = round(w.length/2.9)
            for j in range(n):
                if chance("ten", i, j//2) < .16:
                    w.panel((j+.5)*w.length/n, TENTH+.95, w.length/n-.4, 1.7, ROOMS[j % 3], .045)
    for i, w in enumerate(m.walls(inset(MAIN, .72))):
        if i in (0, 3, 7, 8):
            n = round(w.length/8.4)
            for j in range(n+1):
                m.column(*w.xy(w.length*j/n), TENTH, .46, FLOOR, EDGE,
                         10 if m.detail else 4, cap=False)
    underside(m, TOP, UPPER, SOFFIT)
    inner = ribbons(m, TOP, UPPER, 2, blank={10}, crown=CROWN-ROOF, first=8)
    m.cap(inner, ROOF, GRAVEL)
    for a, b in edges(inner):
        m.quad((*b, ROOF), (*a, ROOF), (*a, CROWN), (*b, CROWN), EDGE)
    m.quad((25.3, 4.8, CROWN), (25.3, 48, CROWN), (24.92, 47.62, CROWN), (24.92, 4.8, CROWN), EDGE)


def skylight(m):
    """Sawtooth ridges over the atrium, stepped back at two corners."""
    low = [-5, -5, -8, -11, -14, -17, -17, -17, -17]
    high = [16, 16, 16, 16, 16, 16, 12, 8.4, 5]
    pane = [glass("56737d"), glass("7898a2")]
    for i, (a, b) in enumerate(zip(low, high)):
        x, r = -28+i*3.6, 3.6
        m.box(x+r/2, (a+b)/2, ROOF, r, b-a, 1.3, FRAME, top=False, bottom=False)
        z, h = ROOF+1.3, ROOF+2.9
        c = x+r/2
        m.quad((c, a, h), (c, b, h), (x, b, z), (x, a, z), pane[0])
        m.quad((x+r, a, z), (x+r, b, z), (c, b, h), (c, a, h), pane[1])
        m.tri((x, a, z), (x+r, a, z), (c, a, h), pane[0])
        m.tri((x+r, b, z), (x, b, z), (c, b, h), pane[0])
        n = round((b-a)/3)
        for j in range(n):
            u = a+(b-a)*(j+.12)/n
            v = a+(b-a)*(j+.88)/n
            if chance("atrium", i, j) < .16:
                m.quad((x+r*.92, u, z+.18), (x+r*.92, v, z+.18), (x+r*.6, v, h-.27),
                       (x+r*.6, u, h-.27), warm("5b747c"))
            if m.detail and j:
                y = a+(b-a)*j/n
                m.beam((x+.05, y, z+.04), (c, y, h+.04), .07, "9babad", 3)
                m.beam((c, y, h+.04), (x+r-.05, y, z+.04), .07, "9babad", 3)
        if m.detail:
            m.beam((c, a, h), (c, b, h), .1, "a9b6b6", 4)


def rooftop(m):
    z = ROOF+.07
    m.cap([(-59.6, 14.8), (-48, 14.8), (-48, 47.4), (-59.6, 47.4)], z, GREY)
    m.cap([(-48, 42), (24.6, 42), (24.6, 47.2), (-32.8, 47.2), (-33.4, 45.3), (-38.8, 45.3),
           (-39.4, 47.2), (-48, 47.2)], z, GREY)
    m.cap([(-58, -46), (-29, -46), (-29, -35.8), (-47.2, -35.8), (-47.2, -10), (-58, -10)], z, PAVER)
    # North range, with its raised rim and scattered plant.
    wall, rim, high = "bdb5a5", "d7d3c8", ROOF+5.5
    north = [(-47, 21), (20, 21), (20, 42), (-47, 42)]
    south = [(-47, -35.6), (-16.5, -35.6), (-16.5, -24.5), (-34.5, -7), (-34.5, -1.8), (-47, -1.8)]
    east = [(8, -41.8), (56.6, -41.8), (56.6, -12), (8, -12)]
    for ring, deck in ((north, WHITE), (south, WHITE), (east, "c3c8c9")):
        lip = inset(ring, .45)
        m.sides(ring, ROOF, ring, high, wall)
        m.cap(lip, high-.5, deck)
        for (a, b), (c, d) in zip(edges(ring), edges(lip)):
            m.quad((*a, high), (*b, high), (*d, high), (*c, high), rim)
            m.quad((*d, high-.5), (*c, high-.5), (*c, high), (*d, high), rim)
        if m.detail:
            for w in m.walls(ring):
                for k in range(1, max(2, round(w.length/6))):
                    w.panel(k*w.length/max(2, round(w.length/6)), ROOF, .12, 5.4, "a69d8c", .04)
    d = high-.5
    for x, y, w, l, h in ((-25, 35, 3.2, 4, 2.2), (-17.5, 33, 2, 2.6, 1.5), (-11.5, 34, 3.2, 2.6, 1.7),
                          (0, 28, 4, 4.4, 2.3), (-7.5, 25.2, 6.2, 5, 2.5), (15.5, 25.4, 5.5, 5.5, 2.3)):
        unit(m, x, y, d, w, l, h)
    unit(m, -40, -20, d, 9.6, 9.4, 2.7, "d0cfc7")
    unit(m, -41.5, -10.8, d, 3.6, 2.4, 1.7)
    unit(m, -39, -30.8, d, 4, 2.4, 1.6)
    m.column(-28.5, -22.5, d, 2, 1, "e2e2dc", 6)
    for x, y, w, l, h in ((25, -18.5, 2.6, 2.6, 1.5), (43, -19, 3, 2.4, 1.5), (25, -25, 3.4, 2.2, 1.5),
                          (37.5, -27, 4, 6.5, 2.2), (44, -25.5, 3, 2.4, 1.5), (18.5, -27.6, 2, 2, 1.2)):
        unit(m, x, y, d, w, l, h)
    # Cooling towers between the west blocks and at the 18th Street corner.
    m.box(-46.4, 9.6, ROOF, 1.1, 22.8, 5.5, wall, top=rim, bottom=False)
    for y in (16.7, 9, 1.8):
        m.box(-39.2, y, ROOF, 7.8, 6.4, 4.1, "7d8686", top="c4c7c2", bottom=False)
        for k in (-1.55, 1.55):
            fan(m, -39.2, y+k, ROOF+4.1, 1.4)
    for x in (40.6, 46.3, 52):
        m.box(x, -39.2, d, 5.2, 4.7, 1.8, "7d8686", top="c4c7c2", bottom=False)
        fan(m, x, -39.2, d+1.8, 1.8)
    # White duct housings east of the atrium.
    for y in (-6.8, -.4, 6):
        m.box(13.8, y, ROOF, 11.6, 5.7, 3, "e2e3dd", top="f0f0ea", bottom=False)
    # Louvred sunken plant along I Street, then chillers beside the southwest block.
    m.box(-12.2, -40.4, ROOF, 33, 2.8, 1.1, "c5b89d", top="6f7678", bottom=False)
    unit(m, -13.5, -31.6, ROOF, 3.4, 4.3, 2, "6d777c")
    for x in (-9.2, -4.4):
        unit(m, x, -32, ROOF, 2.1, 5.4, 2.3, "d4d7d2")
    m.box(-50.7, -18, ROOF, 2.3, 13.4, 2.8, "a9aba4", top="bfc0ba", bottom=False)
    # Occupied terrace at I and 19th streets.
    for i, (x, y) in enumerate(((-53.8, -17.6), (-53.6, -21.4), (-53.8, -25), (-53.4, -30.6), (-53, -39.6),
                                (-44, -38.4), (-41.4, -42), (-36, -38.6), (-35.3, -42))):
        m.column(x, y, z+.72, .75, .1, "8f4d43", 8 if m.detail else 4)
        if m.detail:
            m.column(x, y, z, .09, .72, DARK, 5, cap=False)
            for k in range(4):
                m.box(x+1.1*cos(tau*k/4+.5), y+1.1*sin(tau*k/4+.5), z, .5, .5, .5, "a35d50", bottom=False)
    for x, y in ((-57.6, -11.5), (-57.6, -24.5), (-57.6, -29), (-57.5, -36), (-30.7, -39), (-31, -44)):
        bush(m, x, y, z, 1.05, "7f8a5b")
    for x in (-54, -43, -25, -17, -8.6, -.4):
        bush(m, x, -45.2, z, .75, "68804f")
    if m.detail:
        # Long galvanized ducts crossing the north roof and wrapping the skylight.
        for a, b in (((-46, 27, d+.6), (19, 37, d+.6)), ((-36, 27.5, d+.5), (-27.5, 38, d+.5)),
                     ((-27.5, 38, d+.5), (17, 38, d+.5)), ((-45, 34.5, d+.5), (-36, 27.5, d+.5))):
            m.beam(a, b, .3, "7e8586", 5)
        pipe = [(-33, 14, ROOF+1.1), (-33, -5.5, ROOF+1.1), (-15.5, -21.5, ROOF+1.1), (7.6, -21.5, ROOF+1.1)]
        m.rail(pipe, .26, "bfc2bc", 5)
        for k in range(3):
            y = -24+k*2.2
            m.rail([(-24, y-2, d+.5), (-21, y, d+1.1), (-15.6, y, ROOF+4)], .5, "d5d7d2", 6)
    # Small antenna clusters, and the corner flag set the highest points.
    for x, y in ((-46.6, 41.6), (-46.6, 35), (-46.6, 24), (-38, 41.6), (16, 41.6), (19.6, 36)):
        m.box(x, y, high, .42, .42, 2.6, "e0ded5", bottom=False)
        if m.detail:
            m.box(x+.9, y, high, .3, .3, 2.1, "e0ded5", bottom=False)
    flag(m, -57.6, 45.6, ROOF, 9, 1.7)


def corner_glass(m):
    """1800 K Street, a separate eleven-storey office within the outline."""
    skin, dark = glass("7795a5"), glass("4b6573")
    stone, white, line = "ded3c1", "eceae3", metal("3d4b54")
    x0, x1, y0, y1, low, top, roof = 25.35, 62.1, -4.3, 47.95, 6.3, 33.3, 36.7
    m.prism([(x0, 4.8), (35.9, 4.8), (35.9, y0), (60.2, y0), (60.2, 46), (x0, 46)],
            -3, low, stone, cap=False)
    for w, n in ((m.wall((60.2, y0), (60.2, 46)), 12), (m.wall((60.2, 46), (x0, 46)), 9)):
        step = w.length/n
        for j in range(n):
            w.panel((j+.5)*step, .8, step-.3, 3.9, warm("5c5347") if chance("k", n, j) < .34 else SHOP, .05)
    entrance = m.wall((62.1, y0), (62.1, y1))
    entrance.box(23.5, 4.35, 10.5, 2.4, .8, metal("b9c2c6"), .5)
    # Broad glass faces, opened at the corner below the seventh floor.
    notch = [(x0, 4.8), (35.9, 4.8), (35.9, y0), (x1, y0), (x1, 44.2), (58.4, 44.2),
             (58.4, y1), (x0, y1)]
    full = notch[:4]+[(x1, y1), (x0, y1)]
    split = 24.3
    underside(m, full, low-1.15, white)
    m.sides(full, low-1.15, full, low, DARK)
    m.cap(full, low, white)
    for w in (m.wall((x1, y0), (x1, y1)), m.wall((x1, y1), (x0, y1))):
        w.panel(w.length/2, low-.9, w.length-.4, .66, lit("4a78c8"), .05)
    m.sides(notch, low, notch, split, skin)
    for a, b in (((x1, 44.2), (58.4, 44.2)), ((58.4, 44.2), (58.4, y1))):
        w = m.wall(a, b)
        w.panel(w.length/2, low, w.length, split-low, dark, .05)
    underside(m, full, split, white)
    m.sides(full, split, full, top, skin)
    for part, a, b in ((notch, low, split), (full, split, top)):
        for i, w in enumerate(m.walls(part)):
            if w.length < 5 or i == len(part)-1:
                continue
            n = max(1, round(w.length/3.05))
            for k in range(9):
                h = low+k*3
                if not a <= h < b:
                    continue
                for j in range(n):
                    if chance("glass", part is full, i, k, j) < .13:
                        w.panel((j+.5)*w.length/n, h+.8, w.length/n-.4, 1.8, ROOMS[(j+k) % 3], .05)
    m.prism(inset(full, -.12), top, top+.4, line, "d8d9d4")
    # Glazed top storey beneath a slim continuous frame.
    crown = [(x0, 4.8), (35.9, 4.8), (35.9, y0+.7), (x1-.8, y0+.7), (x1-.8, y1-.8), (x0, y1-.8)]
    m.sides(crown, top+.4, crown, roof, dark)
    m.cap(crown, roof-.5, "a7a49b")
    lip = inset(crown, .5)
    for (a, b), (c, d) in zip(edges(crown), edges(lip)):
        m.quad((*a, roof), (*b, roof), (*d, roof), (*c, roof), white)
        m.quad((*d, roof-.5), (*c, roof-.5), (*c, roof), (*d, roof), white)
    if m.detail:
        for part, a, b in ((notch, low, split), (full, split, top)):
            for i, w in enumerate(m.walls(part)):
                if w.length < 2 or i in (0, len(part)-1):
                    continue
                n = max(1, round(w.length/3.05))
                for j in range(n+1):
                    w.panel(min(max(w.length*j/n, .06), w.length-.06), a, .1, b-a, line, .08)
                for k in range(1, 9):
                    h = low+k*(top-low)/9
                    if a < h < b:
                        w.panel(w.length/2, h, w.length, .13, line, .1)
        for i in (2, 3, 4):
            w = m.walls(crown)[i]
            n = round(w.length/6)
            for j in range(n+1):
                w.panel(min(max(w.length*j/n, .15), w.length-.15), top+.4, .3, roof-top-.4, line, .06)
    # Terrace, pale canopy and penthouse seen in the overhead photograph.
    z = roof-.43
    m.cap([(49, 9), (58.5, 9), (58.5, 45), (49, 45)], z, "8d5944")
    m.box(41.2, 21, roof-.5, 14.4, 29.6, 5.1, "8d9394", top="c2b9a9", bottom=False)
    m.box(50.2, 22.5, roof-.5, 3.4, 29, 3.3, white, bottom=False)
    m.box(43.8, 31.4, roof+4.6, 8, 8, 1, "7d8686", top="b9bdb9", bottom=False)
    for y in (29.4, 33.5):
        fan(m, 44.6, y, roof+5.6, 1.7)
    m.box(41, 21, roof+4.6, 8, 8.4, 1.3, "a49c8e", top="b9ae9b", bottom=False)
    m.box(28.4, 22, roof-.5, 3.8, 7.6, .9, FRAME, top=glass("7898a2"), bottom=False)
    for i, (x, y, r) in enumerate(((56, 3.4, 3.3), (47, 1.8, 2.2), (41.4, .2, 2.2), (52, -2, 1.6),
                                   (45, 41.6, 2.4), (39.5, 43, 1.6), (34.5, 41, 2))):
        ring = [(x+r*(1+.12*sin(2*t+i))*cos(t), y+r*.85*sin(t)) for t in
                [tau*k/(12 if m.detail else 7) for k in range(12 if m.detail else 7)]]
        m.cap(ring, z, "6f7a5c" if i % 2 == 0 else "77858a")


def build(m: Model):
    arcade(m)
    offices(m)
    skylight(m)
    rooftop(m)
    corner_glass(m)
