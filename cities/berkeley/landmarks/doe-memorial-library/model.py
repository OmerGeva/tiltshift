"""Doe Memorial Library: granite reading hall, tiled stack block and copper skylight.

Local +X runs along the north front, +Y towards Memorial Glade. The roof plan
and levels come from the lidar survey. e() turns survey elevations into heights
above the ground at PLACE. Facade heights below the eaves are estimates.
"""
from math import cos, sin, pi
from art import rectangle, along, edges, ashlar, clay, glass, metal, standing_seam, warm, lit
import numpy as np
import mapbox_earcut as earcut

PLACE = dict(
    name="Doe Memorial Library",
    at=[-122.25945462, 37.87215316],
    angle=17.2,
    group="civic",
    detail=62,
    replace=[],
    view=[-2, 6, 10, 18.35, 57, 216],
)


def e(z): return z-88.6


GRANITE = ashlar("dcd8cc")
PLAIN = "e3dfd3"
TRIM = "eeeadf"
SHADE = "bcb7aa"
WHITE = "dedcd3"
TILE = clay("96543f")
COPPER = metal("6f9f8a")
SEAM = standing_seam("79ab97")
DECK = "c8c8c2"
PANE = glass("33434c")
SKY = glass("667a80")
GLOW = warm("5f5847")
BRONZE = metal("6b5a3c")
FLOOR = e(84.6)                 # below the lowest surrounding ground
CX, CY = -1.55, 33.65           # reading hall centre
HX, HY = 35.25, 10.75           # hall roof half extents
EAVE, RIDGE = e(107.7), e(112.2)
SILL, ORDER = e(95.3), e(104.9)
PITCH = 4.58                    # measured between the small roof openings


def ngon(m, pts, tint, holes=()):
    """A flat polygon in any plane, wound counterclockwise as seen."""
    a, b = np.array(pts[0]), np.array(pts[1])
    u = (b-a)/np.linalg.norm(b-a)
    n = sum(np.cross(p, q) for p, q in zip(pts, pts[1:]+pts[:1]))
    v = np.cross(n/np.linalg.norm(n), u)
    every = list(pts)+[p for h in holes for p in h]
    flat = np.array([[np.dot(p, u), np.dot(p, v)] for p in every])
    ends = np.cumsum([len(pts)]+[len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(flat, ends).reshape(-1, 3):
        m.tri(every[i], every[j], every[k], tint)


def extrude(m, side, profile, near, far, tint):
    """Extrude a (y, z) profile along the hall, counterclockwise from +X."""
    x0, x1 = CX+side*near, CX+side*far
    ring = profile if side > 0 else profile[::-1]
    ngon(m, [(x1, CY+y, z) for y, z in ring], tint)
    ngon(m, [(x0, CY+y, z) for y, z in ring[::-1]], tint)
    for (y, z), (r, s) in edges(ring):
        m.quad((x1, CY+y, z), (x0, CY+y, z), (x0, CY+r, s), (x1, CY+r, s), tint)


def pillar(m, x, y, r, z, top, n):
    m.column(x, y, z+.45, r, top-z-1.35, PLAIN, n, upper=r*.88, cap=False)
    if m.detail:
        m.column(x, y, z, r*1.3, .28, TRIM, n)
        m.column(x, y, z+.28, r*1.16, .17, TRIM, n)
        m.column(x, y, top-.9, r*.9, .7, TRIM, n, upper=r*1.38, cap=False)
        m.box(x, y, top-.2, r*2.7, r*2.7, .2, TRIM, top=False)
    else:
        m.box(x, y, top-.9, r*2.5, r*2.5, .9, TRIM, top=False)
        m.box(x, y, z, r*2.5, r*2.5, .45, TRIM, bottom=False)


def sash(m, w, s, z, width, height, columns, rows, tint, out=.04):
    """A bronze framed window. The overview keeps its pane and its light."""
    w.panel(s, z, width, height, tint, out)
    if m.detail:
        for i in range(columns+1):
            w.panel(s-width/2+width*i/columns, z, .11, height, BRONZE, out+.05)
        for j in range(rows+1):
            w.panel(s, z+height*j/rows-.05, width, .1, BRONZE, out+.06)


def reading_hall(m):
    m.prism(rectangle(CX, CY, 69.6, 21), FLOOR, e(91.3), SHADE if m.detail else GRANITE)
    m.prism(rectangle(CX, CY, 69.0, 20.6), e(91.3), SILL-.35, GRANITE, cap=False)
    m.prism(rectangle(CX, CY, 69.6, 21.0), SILL-.35, SILL, TRIM, bottom=True)
    x0, x1, y0, y1 = CX-34.1, CX+34.1, CY-9.6, CY+9.35
    north, south = m.wall((x1, y1), (x0, y1)), m.wall((x0, y0), (x1, y0))
    for w in (north, south):
        m.quad(w.pt(0, SILL), w.pt(w.length, SILL), w.pt(w.length, EAVE-.8), w.pt(0, EAVE-.8), GRANITE)

    # Sixteen columns, paired at the corners and around the wide centre bay.
    for d in [4.65]+[7.0+PITCH*i for i in range(6)]+[7.0+PITCH*5+2.35]:
        for x in (CX-d, CX+d):
            pillar(m, x, CY+9.55, .62, SILL, ORDER, 12 if m.detail else 5)
    base = m.wall((CX+34.5, CY+10.3), (CX-34.5, CY+10.3))
    k = 0
    for side in (-1, 1):
        for i in range(5):
            d = side*(7.0+PITCH*(i+.5))
            sash(m, north, 34.1+d, e(98), 2.95, 5.75, 3, 3, GLOW if k in (1, 2, 4, 6, 9) else PANE)
            sash(m, base, 34.5+d, e(91.7), 2.35, 2.6, 2, 2, GLOW if k in (3, 8) else PANE)
            if m.detail:
                north.box(34.1+d, e(97.65), 3.4, .5, .32, TRIM, .1)
                north.box(34.1+d, e(96.75), 2.9, .16, .6, SHADE, .04)
            k += 1
        # Plain sunk panels stand in for the carved garlands.
        if m.detail:
            for d in (5.83, 31.07):
                north.box(34.1+side*d, e(98.7), .52, .2, 4.4, SHADE, .06)

    # Triple window and portal in the centre bay.
    for d, wide in ((-3.05, 1.55), (0, 3.15), (3.05, 1.55)):
        sash(m, north, 34.1+d, e(98), wide, 5.75, 2 if d else 4, 3, PANE if d else GLOW)
    y = CY+10.3
    for s in (-1, 1):
        m.column(CX+s*1.95, CY+9.7, e(98), .3, 5.3, TRIM, 10 if m.detail else 5, cap=False)
        m.box(CX+s*1.95, CY+9.7, e(103.3), .85, .7, .45, TRIM)
        m.box(CX+s*2.35, y+.25, e(89.6), .95, .8, 7.0, TRIM)
        if m.detail:
            m.box(CX+s*2.35, y+.75, e(95.2), .55, .55, 1.35, PLAIN)
            base.panel(34.5+s*3.6, e(90.5), 1.0, 4.1, PANE)
    m.box(CX, y+.2, e(95.0), 3.75, .6, 1.6, TRIM)
    m.box(CX, y+.55, e(96.6), 6.7, 1.7, .55, TRIM)
    m.box(CX, y+.6, e(97.15), 6.4, 1.5, .5, COPPER)
    base.panel(34.5, e(90.3), 3.8, 4.7, metal("3b4a43"), .1)
    if m.detail:
        base.panel(34.5, e(93.8), 3.6, .16, BRONZE, .16)
        for d in (-.95, .95):
            for j in range(4):
                base.panel(34.5+d, e(90.6)+j*.8, 1.45, .62, GLOW if (d < 0) == (j % 2 == 0) else PANE, .16)
    for i in range(3):
        m.box(CX, y+2.0-.4*i, e(89.2), 9.6-.9*i, 3.6-.8*i, .75+.17*i, PLAIN, bottom=False)

    # Entablature. The centre tablet stays blank.
    for s in (1, -1):
        m.box(CX, CY+s*9.75, ORDER, 69.0, 1.0, 1.55, PLAIN)
        m.box(CX, CY+s*9.87, ORDER+1.55, 69.2, 1.1, .5, SHADE)
        m.box(CX, CY+s*9.95, ORDER+2.05, 70.5, 1.6, EAVE-ORDER-2.05, TRIM)
        m.box(CX, CY+s*10.63, EAVE, 70.4, .24, .5, COPPER, bottom=False)
    m.box(CX, CY+10.32, ORDER+.1, 14.4, .24, 1.35, TRIM)
    if m.detail:
        for i in range(60):
            m.box(CX-34.2+68.4*i/59, CY+10.5, ORDER+1.72, .5, .42, .33, TRIM, bottom=False, top=False)
        for i in range(47):
            m.box(CX-34.8+69.6*i/46, CY+10.66, EAVE+.5, .55, .16, .16, COPPER, bottom=False)
        for d in (-6, 6):
            m.box(CX+d, CY+10.46, ORDER+.3, 1.7, .1, .95, SHADE)

    for s in (1, -1):
        a, b = CX+s*34.5, CX-s*34.5
        m.quad((a, CY+s*HY, EAVE), (b, CY+s*HY, EAVE), (b, CY, RIDGE), (a, CY, RIDGE), TILE)
        gable_end(m, s)
    m.box(CX, CY, RIDGE-.1, 69, .35, .22, TILE, bottom=False)
    for u0, u1 in ((-27.0, -12.3), (-6.4, 3.4), (9.3, 24.2)):
        roof_light(m, u0, u1)


def gable_end(m, side):
    """Pediment broken by the great arched window of the reading room."""
    n = 14 if m.detail else 8
    r, spring, plane = 4.9, e(104.0), 34.2
    x = CX+side*plane
    back = x-side*1.5
    outline = [(x, CY-9.6, SILL), (x, CY+9.6, SILL), (x, CY+9.6, EAVE+.2),
               (x, CY, RIDGE-.25), (x, CY-9.6, EAVE+.2)]
    hole = [(x, CY-r, SILL+.02), (x, CY+r, SILL+.02)] + [
        (x, CY+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    if side < 0:
        outline, hole = outline[::-1], hole[::-1]
    deep = [(back, *p[1:]) for p in hole]
    ngon(m, outline, GRANITE, [hole])
    ngon(m, deep, PLAIN)
    for (a, b), (d, c) in zip(edges(hole), edges(deep)):
        m.quad(a, b, c, d, TRIM)

    w = m.wall((back, CY-6*side), (back, CY+6*side))
    w.arch(6, e(97.4), 7.4, e(107.7)-e(97.4), PANE, .06, n)
    for s, z in ((4.45, 97.4), (7.55, 97.4), (6.0, 100.6)):
        if (s, side) not in ((7.55, 1), (4.45, -1)):
            w.panel(s, e(z), 1.7, 3.2, GLOW, .12)
    if m.detail:
        for d in (-2.35, -.95, .95, 2.35):
            w.panel(6+d, e(97.4), .16, spring+(3.7**2-d*d)**.5-e(97.4), BRONZE, .17)
        for z in (97.4, 99.0, 100.6, 102.2, 103.9):
            w.panel(6, e(z), 7.4, .15, BRONZE, .18)
        w.panel(6, e(105.6), 6.5, .13, BRONZE, .18)
    # Balcony below the glass.
    px = CX+side*(plane-.35)
    m.box(px, CY, SILL+.02, .35, 9.7, .2, TRIM)
    m.box(px, CY, SILL+.95, .4, 9.7, .2, TRIM)
    if m.detail:
        for i in range(13):
            m.box(px, CY-4.5+.75*i, SILL+.22, .22, .26, .73, TRIM, top=False, bottom=False)
    for s in (-1, 1):
        # Paired pilasters under a broken entablature.
        for d in (5.75, 8.95):
            m.box(CX+side*(plane+.1), CY+s*d, SILL, .55, 1.05, ORDER-SILL-.8, PLAIN, top=False, bottom=False)
            m.box(CX+side*(plane+.12), CY+s*d, ORDER-.8, .75, 1.3, .8, TRIM)
        m.box(CX+side*(plane+.05), CY+s*7.65, ORDER, .75, 5.1, 2.05, PLAIN)
        m.box(CX+side*(plane+.35), CY+s*7.95, ORDER+2.05, 1.38, 5.6, EAVE-ORDER-2.05-.02, TRIM)
        # Raking cornice and its bronze coping.
        rake = [(s*HY, EAVE-.3), (s*HY, EAVE-.03), (0, RIDGE-.03), (0, RIDGE-.65)]
        cope = [(s*HY, EAVE-.03), (s*HY, EAVE+.6), (0, e(113.05)), (0, RIDGE-.03)]
        if s < 0:
            rake, cope = rake[::-1], cope[::-1]
        extrude(m, side, rake, 34.0, HX, TRIM)
        extrude(m, side, cope, 34.45, HX-.02, COPPER)
        if m.detail:
            m.box(CX+side*(plane+.03), CY+s*7.35, e(98.4), .2, .55, 4.8, SHADE)
            for i in range(9):
                t = (i+.7)/9.4
                m.box(CX+side*34.75, CY+s*HY*(1-t), EAVE-.75+(RIDGE-EAVE)*t, .6, .42, .36, TRIM, top=False)
            m.box(CX+side*34.85, CY+s*10.45, EAVE+.5, .45, .5, .75, COPPER)
    m.column(CX+side*34.85, CY, e(112.95), .36, .65, COPPER, 6, upper=.12)


def roof_light(m, u0, u1):
    """Raised glazing which folds over the ridge."""
    slope, reach, lift = (RIDGE-EAVE)/HY, 3.6, .48
    low = RIDGE-slope*reach
    for s in (1, -1):
        a, b = (u1, u0) if s > 0 else (u0, u1)
        way = 1 if b > a else -1

        def at(x, t, up):
            return (x, CY+s*reach*(1-t), low+lift+slope*reach*t+up)
        m.quad(at(a, 0, -lift-.05), at(b, 0, -lift-.05), at(b, 0, 0), at(a, 0, 0), COPPER)
        m.quad(at(a, 0, 0), at(b, 0, 0), at(b, 1, 0), at(a, 1, 0), COPPER)
        i = .45*way
        m.quad(at(a+i, .13, .06), at(b-i, .13, .06), at(b-i, .93, .06), at(a+i, .93, .06), SKY)
        if m.detail:
            count, q = round((u1-u0)/1.2), .06*way
            for j in range(1, count):
                x = a+(b-a)*j/count
                m.quad(at(x-q, .13, .1), at(x+q, .13, .1), at(x+q, .93, .1), at(x-q, .93, .1), COPPER)
    for x, s in ((u0, -1), (u1, 1)):
        p = [(x, CY-reach, low-.05), (x, CY+reach, low-.05), (x, CY+reach, low+lift),
             (x, CY, RIDGE+lift), (x, CY-reach, low+lift)]
        ngon(m, p if s > 0 else p[::-1], COPPER)


BX0, BX1, BY0, BY1 = -33.5, 29.4, -36.6, 24.0   # eaves of the later block
RUN, INSET = 7.1, .85
LOW, HIGH = e(105.75), e(108.5)
TOP = e(108.15)


def stack_block(m):
    x0, x1, y0 = BX0+INSET, BX1-INSET, BY0+INSET

    def outline(k): return [(x0-k, y0-k), (x1+k, y0-k), (x1+k, BY1), (x0-k, BY1)]
    m.prism(outline(0), FLOOR, LOW, GRANITE, cap=False)
    m.prism(outline(.14), e(93.0), e(93.4), TRIM)
    m.prism(outline(.12), e(103.1), e(103.4), TRIM)
    m.prism(outline(INSET-.02), LOW-.7, LOW-.02, TRIM, cap=False, bottom=True)
    walls = dict(west=m.wall((x0, BY1), (x0, y0)), south=m.wall((x0, y0), (x1, y0)), east=m.wall((x1, y0), (x1, BY1)))
    for name, w in walls.items():
        for i in range(11):
            p = (-25.0 if name == "south" else -28.05)+PITCH*i
            s = dict(west=BY1-p, south=p-x0, east=p-y0)[name]
            seed = (i*7+len(name)*5+(name == "east")*3) % 13
            if not (name == "east" and (p < -20.8 or p > 13.8)):
                sash(m, w, s, e(94.6), 2.35, 4.0, 2, 3, GLOW if seed in (2, 9) else PANE)
                sash(m, w, s, e(90.3), 1.9, 1.7, 2, 1, GLOW if seed == 5 else PANE)
                if m.detail:
                    w.box(s, e(98.6), 2.9, .36, .3, TRIM, .1)
                    w.box(s, e(94.3), 2.8, .36, .3, TRIM, .1)
            sash(m, w, s, e(100.0), 2.0, 2.2, 2, 1, GLOW if seed in (4, 11) else PANE)
            if m.detail:
                w.box(s, e(99.72), 2.4, .3, .26, TRIM, .08)

    # Three tiled slopes meet a flat roof hidden behind their ridge.
    a, b, c, d = (BX0, BY1), (BX0, BY0), (BX1, BY0), (BX1, BY1)
    p, q, r, s = (BX0+RUN, BY1), (BX0+RUN, BY0+RUN), (BX1-RUN, BY0+RUN), (BX1-RUN, BY1)
    for i, j, k, l in ((a, b, q, p), (b, c, r, q), (c, d, s, r)):
        m.quad((*i, LOW), (*j, LOW), (*k, HIGH), (*l, HIGH), TILE)
        m.quad((*k, TOP), (*l, TOP), (*l, HIGH), (*k, HIGH), DECK)
        m.beam((*k, HIGH), (*l, HIGH), .12, COPPER, 4)
    m.cap([q, r, s, p], TOP, DECK)

    # Regular small openings, positioned from the survey, along the lower tiles.
    grade = (HIGH-LOW)/RUN

    def opening(place):
        for half, near, far, up, tint in ((.75, 1.1, 2.9, .07, TRIM), (.5, 1.4, 2.6, .13, SKY)):
            if m.detail or tint == TRIM:
                m.quad(*[(*place(x, y), LOW+grade*y+up) for x, y in
                         ((-half, near), (half, near), (half, far), (-half, far))], tint)
    for i in range(11):
        v, u = -28.05+PITCH*i, -25.0+PITCH*i
        opening(lambda x, y: (BX0+y, v-x))
        opening(lambda x, y: (BX1-y, v+x))
        opening(lambda x, y: (u+x, BY0+y))

    # Glazed light wells beside the core and behind the reading hall.
    for x, flip in ((-20.0, 0), (17.1, 1)):
        m.box(x, -6, TOP, 3.4, 22.6, .16, SKY, bottom=False)
        for i in range(5):
            near, far = -17.1+i*4.5, -13.1+i*4.5
            if i == 2:
                m.box(x, near+2, TOP, 3.5, 4.0, .3, COPPER, bottom=False)
            elif (i+flip) % 2:
                m.cap([(x-1.6, near), (x+1.6, near), (x-1.6, far)], TOP+.26, COPPER)
            else:
                m.cap([(x+1.6, near), (x+1.6, far), (x-1.6, far)], TOP+.26, COPPER)
    for u0, u1 in ((-21, -9.4), (6.0, 18.2)):
        m.box((u0+u1)/2, 19.0, TOP, u1-u0, 6.0, .18, SKY, bottom=False)
        if m.detail:
            for i in range(7):
                m.box(u0+(u1-u0)*i/6, 19.0, TOP+.18, .14, 6.0, .08, COPPER, bottom=False)

    # Roof rooms, simplified to their measured boxes.
    for x, y, w, d, z in ((-1.3, 19.6, 9.4, 6.4, 110.4), (-14, -25.2, 12, 6.3, 110.5), (9.2, -24.2, 8, 4.2, 109.7),
                          (2.4, -24.8, 3, 3.4, 111.5), (-25.2, 8.7, 3.6, 4, 110.7), (-22.8, -23.0, 4.2, 4.2, 110.5)):
        m.box(x, y, TOP, w, d, e(z)-TOP, WHITE, bottom=False)
        if m.detail:
            m.box(x, y, e(z), w-.5, d-.5, .06, DECK, bottom=False)


def core(m):
    """The tall loan hall, tiled below and copper above."""
    x, y, h, i = -1.75, -5.5, 16.35, 8.25
    eave, curb, foot, peak = e(111.25), e(114.05), e(114.62), e(117.35)
    m.prism(rectangle(x, y, 2*h-1, 2*h-1), TOP, eave-.35, WHITE, cap=False)
    m.prism(rectangle(x, y, 2*h, 2*h), eave-.35, eave, TRIM, cap=False, bottom=True)
    m.prism(rectangle(x, y, 2*h, 2*h), eave, curb, TILE, cap=False, roof=rectangle(x, y, 2*i, 2*i))
    m.prism(rectangle(x, y, 2*i, 2*i), curb-.15, foot-.02, COPPER)
    for a, b in edges(rectangle(x, y, 2*i-.5, 2*i-.5)):
        m.tri((*a, foot), (*b, foot), (x, y, peak), SEAM)
        m.beam((*a, foot+.03), (x, y, peak+.03), .13, COPPER, 4)
        if m.detail:
            mid = along(a, b, .5)
            for k in range(1, 12):
                p = along(a, b, k/12)
                f = 1-abs(k/6-1)          # each seam stops at its hip
                q = (p[0]+(x-mid[0])*f, p[1]+(y-mid[1])*f)
                m.beam((*p, foot+.03), (*q, foot+.03+(peak-foot)*f), .055, COPPER, 3)
    # Urn finial. Its tip is the measured highest point of the library.
    m.lathe(x, y, [(.75, peak-.25), (.7, e(117.7)), (.32, e(117.95)), (.62, e(118.5)),
                   (.6, e(118.95)), (.22, e(119.4)), (0, e(119.7))], COPPER, 10 if m.detail else 6)
    for px in (-7.3, 4.2):
        m.box(px, 10.0, e(111.0), 3.1, 3.0, 2.3, "e5e3da", bottom=False)
        m.prism(rectangle(px, 10.0, 3.7, 3.6), e(113.3), e(113.9), TILE, roof=rectangle(px, 10.0, .5, .5), bottom=True)


def south_link(m):
    """Low connection on the east side, with the present south entrance."""
    for x, y, w, d, z in ((34.0, 17.6, 9.4, 7.0, 101.6), (34.0, -24.8, 9.4, 7.0, 101.6),
                          (33.9, -3.6, 3.4, 35.4, 100.7), (33.6, -31.2, 8.8, 5.9, 95.25)):
        m.box(x, y, FLOOR, w, d, e(z)-FLOOR-.35, GRANITE, top=False, bottom=False)
        m.box(x, y, e(z)-.35, w+.3, d if d > 10 else d+.3, .35, TRIM, top=DECK)
    w = m.wall((29.2, -34.15), (38.0, -34.15))
    for i in range(3):
        sash(m, w, 2.0+2.4*i, e(90.4), 1.6, 3.1, 2, 2, GLOW if i == 1 else PANE)


def entrance_lamps(m):
    for x in (CX-8.6, CX+8.6):
        y = CY+13.6
        m.box(x, y, e(89.2), 1.0, 1.0, 1.75, PLAIN, bottom=False)
        m.column(x, y, e(90.95), .13, 3.0, COPPER, 6, cap=False)
        m.column(x, y, e(93.95), .2, .6, lit("ffd9a0"), 6, upper=.3)
        m.column(x, y, e(94.55), .34, .35, COPPER, 6, upper=0)
        m.light(x, y, e(94.2), 7, "ffbf84")


def build(m):
    reading_hall(m)
    stack_block(m)
    core(m)
    south_link(m)
    entrance_lamps(m)
