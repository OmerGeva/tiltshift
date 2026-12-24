"""Judiciary Plaza, a deep precast office block raised on a colonnade."""
from art import edges, glass, warm, metal, brick, pavers

PLACE = dict(
    name="Judiciary Plaza",
    at=[-77.0194681, 38.8955934],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[2, 0, 16, 17.85, 55, -38],
)

# Survey footprint is 44.2 by 92.8 m. +X faces 5th Street, +Y faces E Street.
X, Y = 22.1, 46.4
SOFFIT, TERRACE, UPPER, ROOF = 6.2, 27.3, 30.45, 37.54
FIRST = 4.15         # taller first office floor
TYPICAL = (TERRACE-SOFFIT-FIRST)/5
LEVELS = [SOFFIT]+[SOFFIT+FIRST+i*TYPICAL for i in range(5)]
SLOT = 2.35          # half width of the glazed slot in each end wall
EAST = 12.35         # 5th Street face of the set-back upper block

precast = "d8c5a4"
pale = "e4d5b8"
shade = "ad997c"
aggregate = "857a69"
panes = glass("46525b")
strip = glass("3b464e")
occupied = warm("5f5a50")
bronze = metal("3b3a38")
gravel = "8f9090"
steel = metal("aeb5b7")
white = "d9dad5"


def box4(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def grow(r, d):
    (x0, y0), (x1, y1) = r[0], r[2]
    return box4(x0-d, x1+d, y0-d, y1+d)


def band(m, plan, z, top, out, depth, sides, paint=precast, slope=.16):
    """A projecting spandrel with a weathered sill and a shaded underside."""
    a, b = grow(plan, out), grow(plan, -depth)
    for i, ((p, q), (u, v)) in enumerate(zip(edges(a), edges(b))):
        if i not in sides:
            continue
        m.quad((*p, z), (*q, z), (*q, top-slope), (*p, top-slope), paint)
        m.quad((*p, top-slope), (*q, top-slope), (*v, top), (*u, top), pale)
        m.quad((*u, z), (*v, z), (*q, z), (*p, z), shade)


def used(floor, wall, bay, salt):
    """The same scattered occupied rooms at both scales."""
    h = (floor*7919 + wall*3571 + bay*1301 + salt*617) & 0xffff
    h = (h ^ (h >> 5))*40503 & 0xffff
    return (h >> 4) % 100 < 14


def pier(m, w, s, z, top):
    """Only the front and the two reveals can be seen."""
    a, b, h = s-.25, s+.25, (z, top)
    for (u, o), (v, q) in (((a, -.7), (a, 0)), ((a, 0), (b, 0)), ((b, 0), (b, -.7))):
        m.quad(w.pt(u, h[0], o), w.pt(v, h[0], q), w.pt(v, h[1], q), w.pt(u, h[1], o), precast)


def windows(m, plan, z, sill, head, counts, sides, floors, height, salt):
    """Full-depth piers, then room lights and mullions on the glass line."""
    top = z+height*floors
    for i, w in enumerate(m.walls(plan)):
        if i not in sides:
            continue
        n = counts[i % 2]
        step = (w.length-.84)/n
        for k in range(1, n):
            pier(m, w, .42+k*step, z, top)
        for f in range(floors):
            a, h = z+f*height+sill, height-sill-head
            for k in range(n):
                s = .42+(k+.5)*step
                if used(f, i, k, salt):
                    w.panel(s, a, step-.5, h, occupied, -.64)
                if m.detail:
                    if step > 4:
                        w.panel(s-step/6, a, .08, h, bronze, -.6)
                        w.panel(s+step/6, a, .08, h, bronze, -.6)
                    else:
                        w.panel(s, a, .08, h, bronze, -.6)


def posts(m, plan, z, top, corners):
    for i, (x, y) in enumerate(grow(plan, -.42)):
        if i in corners:
            m.box(x, y, z, .84, .84, top-z, precast, top=False, bottom=False)


def soffit(m, plan, z):
    m.quad(*[(*p, z) for p in plan[::-1]], shade)


def wing(m, west):
    """One of the two six-storey halves either side of the end slots."""
    x0, x1 = (-X+.25, -SLOT) if west else (SLOT, X-.25)
    plan = box4(x0, x1, -Y+.25, Y-.25)
    sides = (0, 2, 3) if west else (0, 1, 2)
    core = box4(x0+(.7 if west else 0), x1-(0 if west else .7), -Y+.95, Y-.95)
    m.prism(core, SOFFIT, TERRACE-.6, panes, cap=False)
    # The first office floor has fewer, wider openings.
    windows(m, plan, SOFFIT, 1.35, .62, (4, 20), sides, 1, FIRST, 3+west)
    windows(m, plan, LEVELS[1], .85, .62, (6, 30), sides, 5, TYPICAL, 11+west)
    posts(m, plan, SOFFIT, TERRACE-.5, (0, 3) if west else (1, 2))
    for z in LEVELS[1:]:
        band(m, plan, z-.62, z+.85, .06, .7, sides)
        if m.detail:
            for j, w in enumerate(m.walls(grow(plan, .06))):
                if j in sides:
                    w.panel(w.length/2, z-.14, w.length, .09, shade, .025)
    # Blank precast returns frame the glass slot.
    for side in (-1, 1):
        m.box(x1-.42 if west else x0+.42, side*(Y-1.5), SOFFIT,
              .84, 2.5, TERRACE-SOFFIT-.03, precast, top=pale, bottom=False)


def rail_band(m, plan, z, top, sides=(0, 1, 2, 3)):
    """The heavier rims stand proud, on the surveyed roof line."""
    a, b = plan, grow(plan, -.72)
    for i, ((p, q), (u, v)) in enumerate(zip(edges(a), edges(b))):
        if i not in sides:
            continue
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), precast)
        m.quad((*p, top), (*q, top), (*v, top), (*u, top), pale)
        m.quad((*v, top-.5), (*u, top-.5), (*u, top), (*v, top), shade)
        m.quad((*u, z), (*v, z), (*q, z), (*p, z), shade)


def ground_floor(m):
    inner = box4(-X+4.1, X-4.1, -Y+4.1, Y-4.1)
    m.sides(inner, -3.5, inner, SOFFIT, aggregate)
    for i, w in enumerate(m.walls(inner)):
        n = 10 if i % 2 else 5
        step = w.length/n
        w.panel(w.length/2, 4.15, w.length-.8, 1.5, strip, .06)
        for k in range(n):
            s = (k+.5)*step
            if i % 2 and k in (4, 5):
                continue
            if used(9, i, k, 5):
                w.panel(s, 4.2, step*.62, 1.4, occupied, .1)
            if m.detail:
                w.panel(s, .75, 2.5, 1.35, strip, .08)
                for j in range(3):
                    w.panel(k*step+(j+.5)*step/3, 4.15, .09, 1.5, bronze, .12)
        if i % 2:
            # Recessed glass lobby behind the middle columns.
            w.panel(w.length/2, .12, step*1.5, 3.75, warm("6d675a"), .12)
            if m.detail:
                for j in range(7):
                    w.panel(w.length/2+(j-3)*step*.25, .12, .11, 3.75, bronze, .16)
                w.panel(w.length/2, 2.65, step*1.5, .14, bronze, .17)
            m.light(*w.xy(w.length/2, 2.4), 4.6, 9, "ffcf98")
    outer = box4(-X+.9, X-.9, -Y+.9, Y-.9)
    for i, w in enumerate(m.walls(outer)):
        n = 10 if i % 2 else 5
        for k in range(n):
            m.box(*w.xy(k*w.length/n), -3.5, 1.1, 1.1, SOFFIT+3.5, precast,
                  top=False, bottom=False)


def forecourt(m):
    """Brick paving under the arcade and planted beds along 5th Street."""
    red = pavers("a9695a")
    lawn = "6f8f50"
    wall = brick("96594a")
    with m.drape():
        m.quad(*[(*p, .07) for p in box4(-X, X, -Y, Y)], red)
        for y0, y1 in ((-35.5, -10.7), (-.3, 45.8)):
            m.quad(*[(*p, .07) for p in box4(X, 33.6, y0, y1)], red)
        for x0, x1, y0, y1 in [(29.7, 33.3, -34.8, -11.2), (24.6, 29.7, -17.6, -11.2),
                               (29.7, 33.3, .2, 27), (24.6, 29.7, .2, 11), (24.6, 29.7, 28, 36)]:
            m.quad(*[(*p, .14) for p in box4(x0, x1, y0, y1)], lawn)
        # Low walls around the two planted light courts.
        for y0, y1 in ((-34.2, -18.8), (12.2, 26.8)):
            m.box(26.3, (y0+y1)/2, 0, 5.4, y1-y0, .85, wall, bottom=False, top="52703f")


def roof_plant(m):
    z = ROOF
    # Tall screened penthouse with four pairs of cooling fans on its west side.
    x0, x1, y0, y1 = -14.2, 2.4, -25.2, 25.2
    top = 42.35
    house = box4(x0, x1, y0, y1)
    m.prism(grow(house, -.5), z, z+1.2, shade, cap=False)
    m.sides(house, z+1.2, house, top, "aaa393")
    m.cap(house, top-.12, gravel)
    if m.detail:
        for w in m.walls(house):
            w.panel(w.length/2, top-.28, w.length, .28, white, .05)
            for k in range(1, round(w.length/4.2)):
                w.panel(k*w.length/round(w.length/4.2), z+1.3, .07, top-z-1.7, shade, .04)
    for y in (-20, -13, 13, 20):
        m.box(-10.8, y, top-.1, 4.9, 5.4, .85, metal("55666b"), top="3d484c", bottom=False)
        for s in (-1, 1):
            m.column(-11.2, y+s*1.3, top+.7, 1.08, .3, steel, 12 if m.detail else 7,
                     cap="4e595d")
            if m.detail:
                for a in (0, 1.571):
                    m.box(-11.2, y+s*1.3, top+1, 1.8, .22, .05, white, a+.5, bottom=False)
    for x, y, s in [(.5, 21, 1.5), (-5.6, 18.4, 1.1), (-1.6, 17.8, 1.2), (.8, -17.5, 1.2),
                    (.5, -20.8, 1.5), (-5.4, -18, 1.3)]:
        m.box(x, y, top-.12, s, s, 1.05, white, bottom=False)
    m.box(-9.7, 1.8, top-.12, 2.3, 1.8, .5, steel, top=glass("7899a5"), bottom=False)
    m.box(-2.7, 2, top-.12, 1.5, 3, .8, steel, bottom=False)
    # Condenser banks at the E Street end, a smaller set to the south.
    for x in (-9.5, -5.8, -2.1):
        m.box(x, 40.2, z+.35, 2, 4.9, 1.5, "9da6a8", top="6a7477", bottom=False)
        if m.detail:
            for i in range(4):
                for s in (-.48, .48):
                    m.column(x+s, 38.4+i*1.2, z+1.85, .38, .1, steel, 6, cap="394347")
    for x, y, w, d in [(-10.2, -28.6, 4, 1.8), (-5.9, -33, 2.2, 4.1), (-2.1, -28.1, 2, 1.4),
                       (-2.5, 32, 2.5, 1.3), (.8, 37.6, 1.3, 1.6)]:
        m.box(x, y, z, w, d, 1.35, "a4abac", bottom=False)
        if m.detail and max(w, d) > 3:
            for i in range(4):
                for s in (-.45, .45):
                    u, v = (.9*(i-1.5), s) if w > d else (s, .9*(i-1.5))
                    m.column(x+u, y+v, z+1.35, .34, .1, steel, 6, cap="394347")
    m.box(-8.3, 30.6, z+.3, 14.5, .85, .8, steel, bottom=False)     # duct
    m.box(-15.1, 28.4, z+.3, .9, 5.2, .8, steel, bottom=False)
    if m.detail:
        for y in (34.5, 35.1):
            m.beam((-9.8, y, z+.5), (.8, y, z+.5), .12, white)
        for x in (.5, 1):
            m.beam((x, 25.2, z+.5), (x, 36.6, z+.5), .12, white)
        for x in (-6.2, -5.5):
            m.beam((x, -25.2, z+.5), (x, -31, z+.5), .12, white)
        for x, y in [(-12, 34.2), (-11.6, -32.6), (1.3, -32.6), (-19, 20), (7, 8), (7, -14)]:
            m.column(x, y, z, .28, .7, white, 7)


def terrace(m):
    """Gravel, paved sitting areas and pale curbs over the 5th Street wing."""
    z = TERRACE-.5
    roof = "6b6d69"
    m.quad(*[(*p, z) for p in box4(-X+.6, X-.6, -Y+2.5, Y-2.5)], roof)
    for x0, x1 in ((-X+.6, -SLOT-.4), (SLOT+.4, X-.6)):
        for y0, y1 in ((-Y+.6, -Y+2.5), (Y-2.5, Y-.6)):
            m.quad(*[(*p, z) for p in box4(x0, x1, y0, y1)], roof)
    paving = pavers("cfc6b4")
    for x, y, w, d in [(16.2, 4.8, 6.4, 15.6), (15.7, -8, 4.9, 10), (16.3, 32.4, 3.6, 5.5),
                       (16.3, -21.8, 3.6, 5.5)]:
        m.box(x, y, z, w, d, .14, paving, bottom=False)
    m.box(20.35, 0, z, .28, 2*Y-1.8, .42, pale, bottom=False)
    if m.detail:
        for y in (11.4, 7.2, 2.5, -4.6, -8.7):
            m.column(16.6, y, z+.14, .55, .75, steel, 8)
            m.column(16.6, y, z+.89, .05, 1.5, steel, 5, cap=False)
            m.column(16.6, y, z+2.1, 1.15, .35, "c3ccd0", 8, .1)


def build(m):
    ground_floor(m)
    forecourt(m)
    whole = box4(-X, X, -Y, Y)
    soffit(m, whole, SOFFIT)
    wing(m, True)
    wing(m, False)
    for west in (True, False):
        # Bottom beam and terrace parapet of each half.
        half = box4(-X, -SLOT, -Y, Y) if west else box4(SLOT, X, -Y, Y)
        a, b = half, grow(half, -.95)
        m.sides(a, SOFFIT, a, SOFFIT+1.2, precast)
        for (p, q), (u, v) in zip(edges(a), edges(b)):
            m.quad((*p, SOFFIT+1.2), (*q, SOFFIT+1.2), (*v, SOFFIT+1.35), (*u, SOFFIT+1.35), pale)
        rail_band(m, half, TERRACE-1.05, TERRACE, (0, 2, 3) if west else (0, 1, 2))
    # The end slots are glass from the colonnade up to the recessed floor.
    for side in (-1, 1):
        y = side*(Y-2.5)
        w = m.wall((-SLOT, y), (SLOT, y)) if side < 0 else m.wall((SLOT, y), (-SLOT, y))
        w.panel(SLOT, SOFFIT, 2*SLOT, TERRACE-SOFFIT-.5, panes, 0)
        for f, z in enumerate(LEVELS):
            if used(f, side+2, 0, 8):
                w.panel(SLOT, z+.7, 2*SLOT-.3, TYPICAL-1, occupied, .04)
            if m.detail:
                w.panel(SLOT, z, 2*SLOT, .5, bronze, .07)
        if m.detail:
            for k in range(1, 4):
                w.panel(SLOT*k/2, SOFFIT, .1, TERRACE-SOFFIT-.5, bronze, .09)
    terrace(m)

    # Recessed glass storey, one bay in from the corners.
    shadow = box4(-X+3.1, EAST-1.7, -Y+3.1, Y-3.1)
    m.sides(shadow, TERRACE-.5, shadow, UPPER, strip)
    for i, w in enumerate(m.walls(shadow)):
        n = 28 if i % 2 else 9
        step = w.length/n
        for k in range(n):
            if used(6, i, k, 21):
                w.panel((k+.5)*step, TERRACE-.2, step-.2, UPPER-TERRACE-.1, occupied, .05)
            if m.detail:
                w.panel(k*step, TERRACE-.5, .1, UPPER-TERRACE+.5, bronze, .09)
    top = box4(-X, EAST, -Y, Y)
    soffit(m, top, UPPER)
    for i, w in enumerate(m.walls(grow(top, -.95))):
        n = 5 if i % 2 else 2
        for k in range(n):
            m.box(*w.xy(k*w.length/n), TERRACE-.5, .8, .8, UPPER-TERRACE+.5, precast,
                  top=False, bottom=False)

    # Two overhanging office floors, eleven bays by thirty.
    plan = grow(top, -.25)
    core = grow(plan, -.7)
    m.sides(core, UPPER, core, ROOF, panes)
    h = (ROOF-UPPER)/2
    windows(m, plan, UPPER, 1.05, .72, (11, 30), (0, 1, 2, 3), 2, h, 31)
    posts(m, plan, UPPER, ROOF, (0, 1, 2, 3))
    band(m, plan, UPPER+h-.72, UPPER+h+1.05, .06, .7, (0, 1, 2, 3))
    if m.detail:
        for w in m.walls(grow(plan, .06)):
            w.panel(w.length/2, UPPER+h-.2, w.length, .09, shade, .025)
    m.sides(top, UPPER, top, UPPER+.95, precast)
    for (p, q), (u, v) in zip(edges(top), edges(grow(top, -.95))):
        m.quad((*p, UPPER+.95), (*q, UPPER+.95), (*v, UPPER+1.05), (*u, UPPER+1.05), pale)
    rail_band(m, top, ROOF-.72, ROOF+.4)
    m.quad(*[(*p, ROOF) for p in grow(top, -.6)], gravel)
    roof_plant(m)
