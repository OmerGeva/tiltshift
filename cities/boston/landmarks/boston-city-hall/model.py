"""Boston City Hall. Three stepping office tiers over civic hoods and brick."""
from art import glass, window, metal, brick, rectangle, warm, pavers

# The Boston survey measures from the Congress Street sidewalk (2.46 m).
# The map ground at the centre of the sloping site is about 3.3 m higher.
DROP = -3.3
FOOT = -6

PLACE = dict(name="Boston City Hall", group="civic", order=14,
             at=[-71.057973758825, 42.36032129126045], angle=6.83,
             replace=[[0, 0, 84, 99]],
             clear=[[0, 0, 80, 98], [-44.5, 2.5, 12, 27.5], [26.8, 59.8, 24, 22], [-16, 53, 21, 8.4]],
             view=[0, 0, 15, 17.72, 58, 48], detail=95)

PRECAST = "d8cfbe"
FIN = "e2d9c9"
CAST = "bdb3a3"
PIER = "c8beae"
SHADE = "8f877c"
ROOF = "c5b69b"
SEAM = "747d82"
BRICK = brick("a06d5c")
COPING = "87645a"
GLASS = glass("3b4650")
LIT = window("465058")
FLOOR = 4.55
BAY = 2.183


def occupied(i, floor, side):
    return (i*37+floor*53+side*29+(i//3)*17) % 11 < 3


def solid(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


WELL = [(-17, 16.8, -6, 28.1), (-12.6, 12.8, -6, 23.6), (-8.2, 8.4, -1.6, 19.2)]


def soffit(m, x0, x1, y0, y1, z, tint, hole=None):
    """A ceiling facing down, open over the courtyard."""
    ring = rect(x0, x1, y0, y1)
    if hole:
        a, b, c, d = hole
        for part in ((x0, x1, y0, c), (x0, x1, d, y1), (x0, a, c, d), (b, x1, c, d)):
            m.quad(*[(*p, z) for p in rect(*part)[::-1]], tint)
    else:
        m.quad(*[(*p, z) for p in ring[::-1]], tint)


def fins(m, w, s, z, top):
    """Paired precast fins with chamfered feet, joined in the distant model."""
    foot = z+.72
    def fin(a, b, left=True, right=True):
        m.quad(w.pt(a, foot), w.pt(b, foot), w.pt(b, top), w.pt(a, top), FIN)
        if m.detail:
            m.quad(w.pt(a, z+.05, -.62), w.pt(b, z+.05, -.62), w.pt(b, foot), w.pt(a, foot), SHADE)
        low = z+.05 if m.detail else foot
        if left:
            m.quad(w.pt(a, low, -1.35), w.pt(a, foot), w.pt(a, top), w.pt(a, top, -1.35), PRECAST)
        if right:
            m.quad(w.pt(b, foot), w.pt(b, low, -1.35), w.pt(b, top, -1.35), w.pt(b, top), PRECAST)
    if m.detail:
        fin(s-.52, s-.15, True, False)
        fin(s+.15, s+.52, False, True)
        m.quad(w.pt(s-.15, z+.1, -.3), w.pt(s+.15, z+.1, -.3),
               w.pt(s+.15, top, -.3), w.pt(s-.15, top, -.3), SHADE)
    else:
        fin(s-.52, s+.52)


def tier(m, x, south, north, z, floor, sides, hole):
    """One cantilevered office storey, open at the lightwell."""
    top = z+FLOOR
    sill = z+1.2
    def ring(d):
        return rect(-x+d, x-d, south+d, north-d)
    m.sides(ring(.62), z, ring(.62), sill, PRECAST)
    m.sides(ring(.62), sill, ring(1.35), sill+.02, PRECAST)
    m.sides(ring(1.35), sill, ring(1.35), top, GLASS)
    soffit(m, -x+.62, x-.62, south+.62, north-.62, z, SHADE, hole)
    for k, w in enumerate(m.walls(ring(0))):
        if k not in sides:
            continue
        n = round((w.length-1.1)/BAY)
        step = (w.length-1.1)/n
        for i in range(n+1):
            fins(m, w, .55+i*step, z, top)
            if i < n and occupied(i, floor, k):
                w.panel(.55+(i+.5)*step, sill+.18, step-1.12, FLOOR-1.62, LIT, -1.3)


def lightwell(m):
    # Three inward terraces, measured in the survey, above the open court.
    for (a, b, c, d), z0, z1, floor in ((WELL[0], 37.3, 42.4, 3), (WELL[1], 34.4, 37.3, 2),
                                        (WELL[2], 21.9, 34.4, 1)):
        z0 += DROP
        z1 += DROP
        ring = rect(a, b, c, d)[::-1]
        m.sides(ring, z0, ring, z1, PRECAST)
        rows = (z0+1.1,) if floor > 1 else (z0+.8, z0+4.9, z0+9)
        for k, w in enumerate(m.walls(ring)):
            if floor == 2 and k == 2:
                continue
            n = round((w.length-1)/BAY)
            step = (w.length-1)/n
            for r, z in enumerate(rows):
                h = 1.55 if floor == 2 else 2.35
                w.panel(w.length/2, z, w.length-1, h, GLASS, .05)
                for i in range(n):
                    if occupied(i, floor+r, k+4):
                        w.panel(.5+(i+.5)*step, z+.15, step-.9, h-.3, LIT, .11)
                if m.detail:
                    for i in range(n+1):
                        w.panel(.5+i*step, z, .72, h, FIN, .17)
    # Terrace floors with narrow planted beds.
    for outer, inner, z in ((WELL[0], WELL[1], 37.3), (WELL[1], WELL[2], 34.4)):
        m.cap(rect(*outer), z+DROP, ROOF, [rect(*inner)[::-1]])
    if m.detail:
        green = "7d9160"
        solid(m, -15.6, -13.9, 0, 21, 37.3+DROP, 37.75+DROP, green, bottom=False)
        solid(m, -11, 11, 25.1, 26.6, 37.3+DROP, 37.75+DROP, green, bottom=False)
        solid(m, -11.3, -9.7, 1, 17, 34.4+DROP, 34.85+DROP, green, bottom=False)
        solid(m, -7, 7, 20.6, 22.1, 34.4+DROP, 34.85+DROP, green, bottom=False)
    # Raised skylight in the fourth-floor court.
    z = 14.2+DROP
    m.prism(rect(-4.9, 4.75, 1.95, 11.5), z, z+1.6, GLASS, roof=rect(-2.4, 2.35, 4.3, 9))


def piers(m):
    def pier(x0, x1, y0, y1, top):
        solid(m, x0, x1, y0, y1, FOOT, top+DROP, PIER, top=False, bottom=False)
    # The long bays alternate between 28 2/3 and 14 1/3 feet.
    for y in (34.9, 30.6, 21.8, 17.5, 8.7, 0):
        for sx in (-1, 1):
            a, b = sorted((sx*34.3, sx*29.4))
            pier(a, b, y-.75, y+.75, 25.9)
    for sx in (-1, 1):
        a, b = sorted((sx*33.9, sx*29.4))
        pier(a, b, -10.4, -7, 30.4)
        for y in (-20, -30.6):
            pier(a, b, y-.8, y+.8, 30.4)
        pier(a, b, -45.4, -40.6, 30.4)
        pier(a, b, 40.6, 45.4, 25.9)
    for x in (-24, -19.7, -10.9, -6.5, 6.5, 10.9, 19.7, 24):
        pier(x-.75, x+.75, 40.5, 45.4, 25.9)
        pier(x-.75, x+.75, -45.4, -40.6, 30.4)
    # Columns standing around the open courtyard.
    for x in (-10, 10):
        for y in (-3, 8.7, 21):
            pier(x-.7, x+.7, y-.7, y+.7, 22)


def recessed_floor(m, y0, y1, z0, z1, sides, floor, hole=None):
    """The narrow glazed storey held between the piers."""
    x = 33.3
    ring = rect(-x, x, y0, y1)
    z0 += DROP
    z1 += DROP
    m.sides(ring, z0, ring, z1, PIER)
    soffit(m, -x, x, y0, y1, z0, SHADE, hole)
    for k, w in enumerate(m.walls(ring)):
        if k not in sides:
            continue
        w.panel(w.length/2, z0+1.35, w.length-1.2, z1-z0-1.5, GLASS, .05)
        n = round(w.length/BAY)
        step = w.length/n
        for i in range(1, n-1):
            if occupied(i, floor, k):
                w.panel((i+.5)*step, z0+1.5, step-.85, z1-z0-1.8, LIT, .1)
            if m.detail:
                w.panel(i*step, z0+1.35, .62, z1-z0-1.5, FIN, .17)


def hood(m, side, a, b, out, z0, z1, bays, lid=1.5, sill=1.7, back=33.6, thick=.62, lip=None, sill_top=None):
    """Concrete frame around ceremonial rooms. Glazing sits deep inside."""
    def place(u0, u1, v0, v1, z, top, tint, roof=None, ends=True):
        # u follows the facade in survey axes, v goes outward from the centre.
        if side in "WE":
            sx = -1 if side == "W" else 1
            v0, v1 = sorted((sx*v0, sx*v1))
            solid(m, v0, v1, u0, u1, z+DROP, top+DROP, tint, top=roof if ends else False, bottom=ends)
        else:
            solid(m, u0, u1, -v1, -v0, z+DROP, top+DROP, tint, top=roof if ends else False, bottom=ends)
    lip = lip or out
    sill_top = sill_top or z0+sill
    place(a, b, back, out, z1-lid, z1, CAST, ROOF)
    place(a, b, back, lip, z0, sill_top, CAST)
    face = back+(out-back)*.38
    place(a+.1, b-.1, back, face, sill_top, z1-lid, GLASS, ends=False)
    step = (b-a-thick)/bays
    for i in range(bays+1):
        u = a+i*step
        place(u, u+thick, face-.1 if 0 < i < bays else back, out-(.05 if 0 < i < bays else 0), sill_top, z1-lid, CAST, ends=False)
    if side == "W":
        w = m.wall((-face, b), (-face, a))
    elif side == "E":
        w = m.wall((face, a), (face, b))
    else:
        w = m.wall((a, -face), (b, -face))
    height = z1-lid-sill_top
    for i in range(bays):
        s = thick+i*step+(step-thick)/2
        if (i*3+len(side)+int(abs(a))) % 5 < 2:
            w.panel(s+(step-thick)*.24, sill_top+DROP+.25, (step-thick)*.34, height-.5, warm("5b5a55"), .07)
        if m.detail:
            for q in (-.28, .05):
                w.box(s+q*(step-thick), sill_top+DROP, .3, .55, height, CAST, .28)
            w.box(s, sill_top+DROP+height*.33, step-thick, .16, .14, metal("56504a"), .1)


def hoods(m):
    # Plaza front, including the taller council chamber frame.
    hood(m, "W", -6.9, 15.7, 41.3, 15.9, 24.1, 5)
    hood(m, "W", -19.2, -10.4, 40.6, 15.2, 24.6, 1, lip=42.7, sill_top=18.7)
    hood(m, "W", -28.7, -19.2, 42.7, 18.3, 30.5, 2, lid=2.9, sill=1.1, thick=1.05)
    # Mayor's offices toward the south stair and Congress Street.
    hood(m, "S", -8.8, 16.9, 51.4, 16.3, 25.1, 6, back=44.6)
    hood(m, "S", 16.9, 30.9, 51.5, 15.8, 29.4, 2, back=44.6, sill=3.4, thick=.9)
    hood(m, "E", -41.8, -27.9, 41.2, 16.2, 29.4, 2, sill=2.1, thick=.8)
    hood(m, "E", -27.9, -19.2, 39.9, 16.2, 24.9, 2)
    # This is the separately numbered strip in the Boston survey.
    hood(m, "E", -6.9, 15.7, 41.9, 15.9, 24.3, 5)
    if m.detail:
        # A lower transom divides the double-height mayor's window.
        solid(m, 38.5, 39.3, -41, -28.7, 22.3+DROP, 23.6+DROP, CAST)
        # The council seating is legible as steps below its room.
        for i in range(5):
            solid(m, -39.5+i*2.1, -37.4+i*2.1, -29.2, -20.8,
                  18.3-i*.8+DROP, 20+DROP, CAST, top=False)


def base(m):
    def block(x0, x1, y0, y1, top, tint=BRICK, roof=None):
        solid(m, x0, x1, y0, y1, FOOT, top+DROP, tint, top=roof or COPING, bottom=False)
    court = pavers("a98271")
    block(-29, 14.9, -8, 38, 14.2, roof=court)
    # Three brick shelves step to the northeast and continue below the hood.
    for x, north, z, w in ((38.4, 70.5, 10.4, 21.2), (36.8, 61.8, 13.4, 21.8), (34, 55.6, 17.7, 19)):
        low = -9.5 if z < 17 else 38
        block(14.9 if low < 0 else x-w, x, low, 49, z)
        block(x-w, x, 49, north, z)
        if m.detail:
            # Sloping brick shoulders make the long shadow at each shelf.
            y0 = low
            z += DROP
            m.quad((x+.9, y0, z-2.5), (x+.9, north, z-2.5), (x, north, z), (x, y0, z), COPING)
            m.quad((x, y0, z-3.4), (x, north, z-3.4), (x+.9, north, z-2.5), (x+.9, y0, z-2.5), BRICK)
            m.tri((x, north, z-3.4), (x, north, z), (x+.9, north, z-2.5), BRICK)
            m.tri((x, y0, z), (x, y0, z-3.4), (x+.9, y0, z-2.5), BRICK)
    block(-26.3, -5.9, 38, 57, 12.4)
    # West terrace and its survey wall.
    block(-38, -29, -7, 40, 10.5, roof=court)
    # Its outer edge follows survey wall L1WCX and falls south to the plaza.
    block(-41, -38, 15.8, 40, 10.5, roof=court)
    block(-46.1, -38, 2, 15.8, 10.5, roof=court)
    block(-50, -46.1, 2, 7.6, 10.5, roof=court)
    a, b, y0, y1, low, high = -50, -38, -10.7, 2, 6.3+DROP, 10.5+DROP
    m.quad((a, y0, low), (b, y0, low), (b, y1, high), (a, y1, high), court)
    m.quad((a, y1, FOOT), (a, y0, FOOT), (a, y0, low), (a, y1, high), BRICK)
    m.quad((b, y0, FOOT), (b, y1, FOOT), (b, y1, high), (b, y0, low), BRICK)
    m.quad((a, y0, FOOT), (b, y0, FOOT), (b, y0, low), (a, y0, low), BRICK)
    if m.detail:
        for x in (-49.8, -44):
            m.rail([(x, y0, low+1), (x, y1, high+1)], .05, metal("55595a"), 4)
    # Brick shaft beside the council chamber.
    block(-42.7, -30, -34.2, -29.7, 21)
    block(-43.9, -42.7, -32, -29.7, 21)
    # Recessed lobby and stair cores remain behind the tall porch.
    solid(m, -26, 26, -39, -8, FOOT, 26+DROP, CAST, top=False, bottom=False)
    solid(m, -4.8, 5, 34, 42.5, FOOT, 22+DROP, CAST, top=False, bottom=False)
    walls = m.walls(rect(-26, 26, -39, -8))
    for k, lo in ((0, 1), (1, -1.5), (3, 2.6)):
        w = walls[k]
        w.panel(w.length/2, lo, w.length-5, 11.5, GLASS, .06)
        n = int((w.length-5)//4.3)
        for i in range(n):
            if (i+k) % 3 == 0:
                w.panel(2.5+(i+.5)*(w.length-5)/n, lo+.2, 2.5, 3.5, warm("6b604f"), .12)
            if m.detail:
                w.box(2.5+i*(w.length-5)/n, lo, .9, .9, 11.5, CAST, .4)
    north = m.wall((5, 42.5), (-4.8, 42.5))
    for s in (3.2, 6.6):
        north.panel(s, 1.5, 1.1, 13, GLASS, .06)
    if m.detail:
        for x, y, z in ((-36, -24, 9), (-35, -15, 9), (36, -35, 8), (36, -24, 8),
                        (0, 44, 8), (0, -44, 9), (24, -45, 9)):
            m.light(x, y, z, 8.5, "e8ad6c")


def roof(m):
    z = 42.4+DROP
    x, y = 38.2, 49
    m.sides(rect(-x, x, -y, y), 39.5+DROP, rect(-x, x, -y, y), z, PRECAST)
    soffit(m, -x, x, -y, y, 39.5+DROP, SHADE, WELL[0])
    m.cap(rect(-x, x, -y, y), z, SEAM, [rect(*WELL[0])[::-1]])
    # Gravel fields leave the slate-coloured expansion joints exposed.
    def field(x0, x1, y0, y1):
        m.quad(*[(*p, z+.09) for p in rect(x0+.35, x1-.35, y0+.35, y1-.35)], ROOF)
    lines = (-48.4, -27.5, -8, 10.5, 28.4, 48.4)
    for a, b in zip(lines, lines[1:]):
        field(-37.6, -17.3, a, b)
        field(17.1, 37.6, a, b)
    field(-17.3, 17.1, 28.4, 48.4)
    field(-17.3, 0, -48.4, -27.5)
    field(0, 17.1, -48.4, -27.5)
    field(-17.3, 17.1, -27.5, -6.3)
    # Penthouses and sloping monitors use the surveyed plans and tops.
    def house(x0, x1, y0, y1, low, top, tint=PIER, cap=ROOF):
        solid(m, x0, x1, y0, y1, low+DROP, top+DROP, tint, top=cap, bottom=False)
    house(-11.4, 10.8, 31, 42.6, 42.4, 48.9)
    house(-15.2, -12.6, 35.6, 42.2, 42.4, 45.6)
    house(-9.2, 9.2, -18.8, -10.3, 42.4, 49.4)
    house(-9.2, 9.2, -38, -18.8, 42.4, 53)
    for a, b in ((-35.5, -29), (-27.4, -20.8)):
        house(2.7, 6.75, a, b, 53, 54.5, metal("a7aaa5"), SEAM)
        m.column(4.72, (a+b)/2, 54.5+DROP-.02, 1.7, .02, metal("5d6467"), 10)
    m.quad(*[(*p, 53.06+DROP) for p in rect(-6.7, -3, -35.5, -20.6)], "4c5255")
    copper = metal("8ba494")
    for sx, inner, edge, outer, y0, y1, low, top in ((-1, 12.7, 15.2, 18, -28.6, -10.2, 44, 47.9),
                                                   (1, 12.5, 15.2, 17.8, -28.3, -10.4, 43.4, 48.2)):
        def p(v, y, h):
            return (sx*v, y, h+DROP)
        def quad(*q, tint):
            m.quad(*(q if sx > 0 else q[::-1]), tint)
        quad(p(outer, y0, 42.4), p(outer, y1, 42.4), p(outer, y1, top), p(outer, y0, top), tint=PIER)
        quad(p(edge, y0, top), p(outer, y0, top), p(outer, y1, top), p(edge, y1, top), tint=copper)
        quad(p(inner, y0, low), p(edge, y0, top), p(edge, y1, top), p(inner, y1, low), tint=PIER)
        quad(p(inner, y1, 42.4), p(inner, y0, 42.4), p(inner, y0, low), p(inner, y1, low), tint=PIER)
        for yy, turn in ((y0, 1), (y1, -1)):
            shape = [(sx*v, yy, h+DROP) for v, h in ((inner, 42.4), (outer, 42.4), (outer, top), (edge, top), (inner, low))]
            if sx*turn < 0:
                shape.reverse()
            for i in range(1, 4):
                m.tri(shape[0], shape[i], shape[i+1], PIER)
        o = outer+.06
        quad(p(o, y0+1, 43.1), p(o, y1-1, 43.1), p(o, y1-1, top-.6), p(o, y0+1, top-.6), tint=GLASS)
        if m.detail:
            for i in range(1, 6):
                t = y0+1+i*(y1-y0-2)/6
                solid(m, *sorted((sx*(o-.02), sx*(o+.09))), t-.09, t+.09, 43.1+DROP, top-.6+DROP, metal("6c706c"))
        solid(m, *((-30.9, -24.8) if sx < 0 else (25, 31.1)), -8.75, -6, 42.4+DROP, 44.4+DROP,
              metal("9fb0a8"), bottom=False)
    north = m.wall((10.8, 42.6), (-11.4, 42.6))
    for s in (5.8, 11.3):
        north.panel(s, 45+DROP, 2.5, 2.4, metal("d7d7d1"), .06)
    m.column(-2.5, 36.8, 48.9+DROP, .1, 2.8, metal("8f9698"), 5)
    m.column(4.7, -14.2, 49.4+DROP, .1, 2.8, metal("8f9698"), 5)
    if m.detail:
        for s in (5.8, 11.3):
            for j in range(4):
                north.box(s, 45.3+j*.55+DROP, 2.3, .1, .1, SHADE, .1)
        for a, b in ((-33.6, 3), (-28.2, 3)):
            m.rail([(-9, a+1, 53.8+DROP), (b, a+1, 53.8+DROP)], .06, metal("9da2a2"), 4)
        house(-14.4, -12, -31.6, -30.2, 42.4, 43.5, metal("a7aaa5"))
        house(-12, -10.4, -34.5, -33, 42.4, 43.5, metal("a7aaa5"))


def build(m):
    base(m)
    piers(m)
    recessed_floor(m, -10, 44.5, 21.9, 25.85, (1, 2, 3), 0, WELL[2])
    recessed_floor(m, -44.5, -10, 26, 30.4, (0, 1, 3), 1)
    tier(m, 35.8, -10, 46.6, 25.85+DROP, 2, (1, 2, 3), WELL[2])
    tier(m, 37, -47.8, 47.8, 30.4+DROP, 3, (0, 1, 2, 3), WELL[2])
    tier(m, 38.2, -49, 49, 34.95+DROP, 4, (0, 1, 2, 3), WELL[0])
    lightwell(m)
    hoods(m)
    roof(m)
