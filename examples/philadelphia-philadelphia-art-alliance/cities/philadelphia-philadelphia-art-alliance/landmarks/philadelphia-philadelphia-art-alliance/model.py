"""The Wetherill house at 251 South 18th Street, long the Philadelphia Art Alliance.

The origin is the middle of the main block. 18th Street is on the negative Y
side, so +X runs south to the alley and +Y runs east to the walled garden.
Extents and heights follow the 2015 federal lidar. Openings are by eye.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, leaf, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(
    name="Philadelphia Art Alliance",
    at=[-75.17083955, 39.94824484],
    angle=-99,
    group="attraction",
    view=[0, 1.5, 5.5, 20.05, 58, 46],
    detail=60,
    replace=[[[-9.7, -10.9], [9.7, -10.9], [9.7, 19.4], [1, 19.4], [1, 10.9], [-9.7, 10.9]]],
    lot=dict(ground=[-10.6, -14.2, 9.72, 19.7], surface="plaza"),
)

STONE = ashlar("d6c8a9")
UPPER = ashlar("cfbf9d")
EDGE = "e0d4b9"
SHADE = "a99a7c"
JOINT = "b9aa8a"
WEATHER = "8f8877"
SASH = "e4dac1"
SLATE = shingle("8b8875")
DECK = standing_seam("9fa4a5")
COPPER = standing_seam("7d9c8a")
BRICK = brick("91553f")
IRON = metal("2a2c2e")
UNIT = "c9ccca"
RUST = "8a4f35"
PANE = glass("3d4a52")
LAMP = warm("4a5357")
LEAD = glass("37424b")
HEDGE = leaf("4c6338")

W, D = 9.7, 10.9                       # half extents of the stone walls
EX, EY = 10.05, 11.25                  # eaves
CX, CY = 10.55, 11.8                   # main cornice
EAVE, SLOPE, DECK_Z = 12.55, .325, 14.35
FLOOR = 1.3                            # entrance floor


def slab(m, dx, dy, z, h, tint, top=None):
    """A moulding that runs all round the main block."""
    m.prism(rectangle(0, 0, 2*(W+dx), 2*(D+dy)), z, z+h, tint, cap=top, bottom=True)


def joints(w, openings, z0, z1, step=.47):
    """Horizontal joints of the rusticated wall, stopped at each opening."""
    n = round((z1-z0)/step)
    for i in range(n+1):
        z = z0+(z1-z0)*i/n
        cuts = sorted((a, b) for a, b, low, high in openings if low < z < high)
        at = .02
        for a, b in cuts + [(w.length-.02, 0)]:
            if a-at > .1:
                w.panel((at+a)/2, z-.022, a-at, .044, JOINT, .016)
            at = max(at, b)


def sash(m, w, s, z, width, h, lit=False, sill=True, flush=False):
    if m.detail:
        w.panel(s, z-.02, width+.3, h+.2, SHADE, .022)
        w.panel(s, z, width+.1, h+.04, SASH, .036)
    w.panel(s, z+.05, width, h-.05, LAMP if lit else PANE, .052)
    if m.detail:
        w.panel(s, z+h*.5-.03, width, .07, SASH, .07)
        if sill:
            w.box(s, z-.13, width+.36, .2, .12, EDGE, .1)
        if not flush:
            w.box(s, z+h+.14, width+.4, .1, .14, EDGE, .04)


def arched(m, w, s, z, width, h, lit=False, key=True):
    n = 10 if m.detail else 6
    if m.detail:
        w.arch(s, z-.1, width+1.0, h+.6, EDGE, .022, n)
        w.arch(s, z-.06, width+.42, h+.27, SHADE, .036, n)
        w.arch(s, z-.02, width+.16, h+.1, SASH, .048, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .062, n)
    if m.detail:
        spring = z+h-width/2
        w.panel(s, spring-.09, width, .16, SASH, .078)
        w.panel(s, z, .1, spring-z-.09, SASH, .078)
        w.box(s, z-.26, width+.7, .3, .18, EDGE, .13)
        if key:
            w.box(s, z+h+.06, .36, .34, .62, EDGE, .12)
            w.box(s, z+h+.5, .46, .44, .2, EDGE, .15)


def rect(s, z, width, h, grow=.24):
    return (s-width/2-grow, s+width/2+grow, z-.1, z+h+.24)


def side(m, w, arches, seconds, thirds, on, extra=()):
    """One elevation. Each list holds distances along the wall."""
    holes = list(extra)
    for i, s in enumerate(arches):
        arched(m, w, s, 1.98, 1.65, 3.25, (1, i) in on)
        holes.append((s-1.34, s+1.34, 1.7, 5.95))
    for i, s in enumerate(seconds):
        sash(m, w, s, 6.86, 1.12, 1.78, (2, i) in on, sill=False)
        holes.append(rect(s, 6.86, 1.12, 1.78))
    for i, s in enumerate(thirds):
        sash(m, w, s, 10.5, 1.06, 1.3, (3, i) in on, flush=True)
    if m.detail:
        joints(w, holes, 2.2, 8.78)


def balusters(m, a, b, y, z, h, along_x=True):
    if not m.detail:
        m.box((a+b)/2, y, z, b-a, .12, h, SHADE, top=False, bottom=False)
        return
    n = max(2, round((b-a)/.27))
    for i in range(n):
        x = a+(i+.5)*(b-a)/n
        m.column(x, y, z, .055, h*.32, EDGE, 6, .1, cap=False)
        m.column(x, y, z+h*.32, .1, h*.68, EDGE, 6, .05, cap=False)


def block(m):
    m.prism(rectangle(0, 0, 2*W, 2*D), -.35, 9.9, STONE, cap=False)
    m.prism(rectangle(0, 0, 2*W, 2*D), 9.9, 12.35, UPPER, cap=False)
    slab(m, .12, .12, -.35, 1.65, ashlar("cbbd9f"))
    slab(m, .26, .26, 1.3, .2, WEATHER)
    # Frieze, dentils and the deep cornice below the attic storey.
    slab(m, .1, .1, 8.92, .16, EDGE)
    slab(m, .22, .22, 9.38, .14, EDGE)
    slab(m, .32, .32, 9.68, .14, SHADE)
    m.prism(rectangle(0, 0, 2*CX, 2*CY), 9.82, 10.13, SHADE, cap=WEATHER, bottom=True)
    if m.detail:
        slab(m, .1, .1, 11.98, .1, EDGE)
        for j, w in enumerate(m.walls(rectangle(0, 0, 2*W, 2*D))):
            # The sill course stops either side of the stair window on the alley.
            for a, b in ((0, 8.4), (13.2, w.length)) if j == 1 else ((0, w.length),):
                w.box((a+b)/2, 6.62, b-a, .14, .14, EDGE)
            n = round(w.length/.62)
            for i in range(n+1):
                w.box((i)*w.length/n, 9.53, .26, .72, .29, EDGE, .4)
    m.prism(rectangle(0, 0, 2*EX, 2*EY), 12.33, EAVE, metal("55564f"), cap=False, bottom=True)


def roof(m):
    run = (DECK_Z-EAVE)/SLOPE
    deck = rectangle(0, 0, 2*(EX-run), 2*(EY-run))
    m.prism(rectangle(0, 0, 2*EX, 2*EY), EAVE, DECK_Z, SLATE, cap=False, roof=deck)
    m.prism(deck, DECK_Z, 14.6, DECK, cap=False, roof=rectangle(0, 0, .02, 2.4))
    if m.detail:
        for (x, y), (a, b) in zip(rectangle(0, 0, 2*EX, 2*EY), deck):
            m.beam((x, y, EAVE+.02), (a, b, DECK_Z+.02), .075, "77756a", 4)
        m.edge(deck, DECK_Z+.02, .06, "7d8181", 4)
    # Four stone stacks, set two and two on the long slopes.
    for x, y, red in ((-6.35, -5.2, 0), (-6.35, 5.2, 0), (6.4, -5.3, 0), (6.4, 5.25, 1)):
        m.box(x, y, 12.9, 2.3, 1.25, 2.1, UPPER, top=False, bottom=False)
        m.box(x, y, 15.0, 2.65, 1.65, .2, EDGE)
        if red:
            m.box(x, y, 15.2, 2.5, 1.35, .22, "9a4d3c")
        else:
            m.box(x, y, 15.2, 2.0, .95, .24, SHADE, top="4b4943")
            if x < 0:
                m.box(x, y, 15.44, 1.9, .9, .13, EDGE)
    # Low slate lucarnes above the garden.
    for x in (-2.5, 2.7):
        a, b = x-.64, x+.64
        y, z, eave = 9.15, 13.2, 13.72
        m.quad((b, y, z), (a, y, z), (a, y, eave), (b, y, eave), UPPER)
        for s, e in ((1, a), (-1, b)):
            p = [(e, y, z), (e, y-1.6, eave), (e, y, eave)]
            m.tri(*(p[::-1] if s > 0 else p), UPPER)
        apex, back = (x, 8.5, 13.98), (x, 6.9, 13.97)
        m.tri((b, y+.08, eave), (a, y+.08, eave), apex, SLATE)
        m.quad((a, y+.08, eave), (a, y-1.6, eave), back, apex, SLATE)
        m.quad((b, y-1.6, eave), (b, y+.08, eave), apex, back, SLATE)
        if m.detail:
            m.quad((b-.24, y+.03, z+.1), (a+.24, y+.03, z+.1), (a+.24, y+.03, eave-.08), (b-.24, y+.03, eave-.08), "3b3b38")
    # Air handling plant and its elbowed duct on the metal deck.
    m.box(2.6, 1.15, 14.42, 1.25, 2.5, 1.22, UNIT)
    m.box(3.3, 2.9, 14.4, .95, 2.4, 1.24, UNIT, pi/5)
    m.box(.15, .1, 14.5, 1.7, 1.0, .75, UNIT)
    for x, y in ((3.35, -3.4), (-.05, -4.15), (0, -2.8)):
        m.box(x, y, 14.35, .8, .8, 1.02, "aeb2b0")
        if m.detail:
            m.column(x, y, 15.375, .32, .03, IRON, 10)
    for y in (-1.3, .1):
        m.box(-3.45, y, 14.35, .55, 1.05, .8, "dcdedb")
        if m.detail:
            m.quad((-3.735, y+.4, 14.45), (-3.735, y-.4, 14.45), (-3.735, y-.4, 15.05), (-3.735, y+.4, 15.05), IRON)


def portal(m, w):
    """Banded columns carrying a flat entablature in front of the arched door."""
    c, n = W, 14 if m.detail else 7
    y = -D
    w.arch(c, FLOOR, 3.15, 4.15, EDGE, .03, n)
    w.arch(c, FLOOR, 2.65, 3.85, SHADE, .045, n)
    w.arch(c, FLOOR, 2.2, 3.6, "4e463b", .06, n)
    w.panel(c, FLOOR+.05, 1.5, 2.25, IRON, .075)
    for s in (-.36, .36):
        w.panel(c+s, FLOOR+.25, .56, 1.9, LAMP, .09)
    if m.detail:
        w.panel(c, FLOOR+2.3, 2.2, .1, WEATHER, .09)
        w.box(c, FLOOR+3.72, .44, .4, .62, EDGE, .2)
        m.column(0, y-.35, 4.1, .13, .3, warm("ead7a6"), 8, .16)
        m.wire((0, y-.35, 4.4), (0, y-.35, 5.5), .02, IRON)
    for x in (-1.92, 1.92):
        m.box(x, y-.52, -.1, .92, 1.04, 1.95, UPPER)
        m.column(x, y-.6, 1.85, .37, 3.35, EDGE, 14 if m.detail else 8, .32, cap=False)
        if m.detail:
            m.column(x, y-.6, 1.85, .45, .16, EDGE, 14)
            for i in range(6):
                m.column(x, y-.6, 2.3+i*.5, .4, .13, UPPER, 12)
            m.column(x, y-.6, 5.05, .34, .22, EDGE, 14, .46)
            m.box(x, y-.07, 1.85, .7, .2, 3.4, UPPER)
        m.box(x, y-.52, 5.2, .98, 1.02, .16, EDGE)
    m.box(0, y-.5, 5.36, 4.85, 1.0, .72, UPPER, bottom=True)
    m.box(0, y-.55, 6.08, 5.1, 1.15, .12, EDGE)
    m.box(0, y-.64, 6.2, 5.5, 1.4, .24, SHADE, top=WEATHER)
    if m.detail:
        for x in (-1.92, 1.92):
            m.box(x, y-1.02, 5.44, .56, .08, .54, EDGE)
        for i in range(13):
            m.box(-2.4+i*.4, y-1.17, 6.09, .14, .12, .11, EDGE)
        # The carved cartouches beside the middle window stay as plain panels.
        for s in (-1.42, 1.42):
            w.panel(c+s, 6.9, 1.1, 1.8, EDGE, .03)
            w.box(c+s, 7.2, .62, .12, 1.1, UPPER, .07)
    # Bare flag staff over the door.
    m.wire((0, y-.1, 6.95), (0, y-2.5, 9.3), .04, metal("d8d5c8"))
    m.light(0, y-1.7, 3.6, 5.5, "ffc98c")


def forecourt(m):
    y = -D
    for i, (half, front) in enumerate(((3.75, -14.05), (3.4, -13.7), (3.1, -13.35))):
        m.box(0, (front+y)/2, i*.15-.2, 2*half, y-front, .35, ashlar("c3b69c"))
    for i in range(5):
        front = -12.55+i*.27
        m.box(0, (front+y)/2, .45+i*.17, 2.9, y-front, .17, ashlar("cdc1a7"), bottom=False)
    for a, b in ((-9.75, -3.85), (3.85, 9.6)):
        mid, wide = (a+b)/2, b-a
        m.box(mid, -12.15, -.3, wide, 2.3, .8, UPPER, top="6f6650", bottom=False)
        m.box(mid, -13.14, .5, wide+.08, .36, .08, EDGE)
        m.box(mid, -13.14, 1.12, wide+.1, .36, .16, EDGE)
        for x in (a+.32, b-.32):
            m.box(x, -13.14, .5, .64, .42, .7, UPPER)
        balusters(m, a+.64, b-.64, -13.14, .58, .54)
        edge = a+.12 if a < 0 else b-.12
        m.box(edge, -12.0, .5, .24, 2.0, .78, UPPER)
        m.box(mid, -12.1, .5, wide-.9, 1.45, .92, HEDGE)
        if m.detail:
            for i in range(11):
                x = a+.75+(wide-1.5)*i/10
                m.ellipsoid(x, -12.1+.12*sin(i*2.3), 1.3, .42, .74, .24+.05*cos(i*1.7), HEDGE, 6, 3)
    for x in (-3.55, 3.55):
        # Blank notice boards at the ends of the terrace.
        m.box(x, -12.75, .3, .08, .1, 1.95, IRON)
        m.box(x, -12.75, 1.05, .52, .07, 1.05, "4b4e4e")
        if m.detail:
            m.column(x, -12.0, .45, .2, .5, EDGE, 10, .36)
            m.ellipsoid(x, -12.0, 1.08, .36, .36, .26, HEDGE, 7, 4)
    if m.detail:
        for x in (-.95, .95):
            for y0, z0, y1, z1 in ((-13.9, 1.05, -12.75, 1.4), (-12.75, 1.4, -11.55, 2.2)):
                m.beam((x, y0, z0), (x, y1, z1), .03, IRON, 5)
            for y0, z0, top in ((-13.9, .1, 1.05), (-12.75, .45, 1.4), (-11.55, 1.1, 2.2)):
                m.beam((x, y0, z0), (x, y0, top), .025, IRON, 5)


def south(m, w):
    """Alley front, with a tall leaded stair window over a stone balcony."""
    c = 10.8
    side(m, w, [3.2, 18.5], [3.2, 6.9, 14.7, 18.5], [3.2, 6.9, 9.3, c, 12.3, 14.7, 18.5],
         {(2, 1), (3, 5), (1, 1)},
         [(c-1.25, c+1.25, 4.4, 9.0), (c-2.6, c-1.5, 4.9, 7.3), (c+1.5, c+2.6, 4.9, 7.3),
          rect(6.9, 3.7, 1.1, 1.55), rect(14.7, 3.1, 1.1, 1.3)])
    if m.detail:
        w.arch(c, 5.0, 2.2, 3.85, SHADE, .026, 12)
    w.arch(c, 5.1, 1.75, 3.55, LEAD, .045, 12 if m.detail else 6)
    if m.detail:
        for i in range(1, 4):
            w.panel(c-.875+i*.4375, 5.1, .045, 2.75, IRON, .06)
        for i in range(1, 7):
            w.panel(c, 5.1+i*.42, 1.75, .04, IRON, .064)
    for s in (-2.0, 2.0):
        sash(m, w, c+s, 5.25, .62, 1.75, sill=False)
    sash(m, w, 6.9, 3.7, 1.1, 1.55, True)
    sash(m, w, 14.7, 3.1, 1.1, 1.3)
    w.box(c, 4.62, 5.4, .85, .2, EDGE, .42, top=WEATHER)
    if m.detail:
        for i in range(5):
            w.box(c-2.4+i*1.2, 4.25, .24, .6, .37, EDGE, .3)
        for i in range(23):
            a = c-2.6+i*5.2/22
            m.beam(w.pt(a, 4.82, .78), w.pt(a, 5.55, .78), .022, IRON, 4)
        for s in (-1.1, 0, 1.1):
            sash(m, w, c+s, 3.05, .6, .8, sill=False)
    m.rail([w.pt(c-2.6, 5.55, .05), w.pt(c-2.6, 5.55, .78), w.pt(c+2.6, 5.55, .78), w.pt(c+2.6, 5.55, .05)], .04, IRON, 4)


def annex(m):
    """Three-storey service wing behind the south half, with its plant."""
    x0, x1, y0, y1 = 1.0, 9.58, D, 18.75
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -.35, 10.0, STONE, cap="54565a")
    for a, b, c, d in ((x0, y0+.92, x0+.4, y1), (x1-.36, y0+.92, x1+.04, y1)):
        m.box((a+c)/2, (b+d)/2, 9.9, c-a, d-b, .3, EDGE)
    # Party wall on the lot line, with its broad stack.
    m.box(4.85, 19.05, -.35, 9.5, .62, 12.0, BRICK, top="a65a48")
    m.box(8.3, 18.45, 9.95, 2.3, 1.75, 4.65, UPPER, bottom=False)
    m.box(8.3, 18.45, 14.6, 2.5, 1.95, .22, EDGE)
    s = m.wall((x1, y0), (x1, y1))
    lit = {(1, 1)}
    holes = [(0, .05, 0, 10)]
    for j, z in enumerate((1.75, 4.7, 7.35)):
        for i, t in enumerate((2.6, 6.3)):
            sash(m, s, t, z, 1.0, 1.5, (i, j) in lit)
            holes.append(rect(t, z, 1.0, 1.5))
    sash(m, s, .95, 6.0, .5, .9)
    holes.append(rect(.95, 6.0, .5, .9))
    if m.detail:
        joints(s, holes, 2.2, 8.78, .66)
        s.box(4.0, 9.2, 7.7, .16, .18, EDGE, .05)
    n = m.wall((x0, y1), (x0, y0))
    for j, z in enumerate((1.75, 4.7, 7.35)):
        for t in (2.0, 5.1):
            sash(m, n, t, z, 1.0, 1.5, j == 2 and t == 2.0)
    # Small stone bay with a copper-edged flat roof beside the wing.
    m.box(-.2, 11.55, -.35, 2.4, 1.3, 9.35, UPPER, bottom=False)
    m.box(-.15, 11.6, 9.0, 2.7, 1.55, .22, COPPER, top="5a605c")
    b = m.wall((1.0, 12.2), (-1.4, 12.2))
    sash(m, b, .75, 6.9, .8, 1.25)
    sash(m, b, 1.65, 6.9, .7, 1.25)
    b.arch(1.2, .5, 1.2, 2.4, "5c3a26", .05, 8 if m.detail else 5)
    # Condensers and ducts sit on rusty steel dunnage.
    for x, y, w, d, top in ((2.4, 11.95, 1.0, .9, 11.75), (3.6, 11.95, .9, .9, 11.8), (4.8, 11.95, .9, .9, 11.8),
                            (6.1, 11.95, .9, .9, 11.85), (7.6, 11.95, 1.0, .9, 11.8), (7.8, 13.4, .9, .9, 11.75),
                            (5.9, 13.7, .9, .8, 11.75), (4.1, 14.6, 1.9, 3.0, 11.4)):
        m.box(x, y, 10.45, w, d, top-10.45, UNIT)
        if m.detail and w < 1.5:
            m.column(x, y, top+.005, .34, .03, IRON, 10)
    if m.detail:
        for y in (11.65, 12.85, 14.4, 15.8):
            m.box(5.0, y, 10.22, 7.4, .16, .2, RUST)
        m.beam((5.6, 16.4, 10.3), (8.7, 15.2, 10.6), .11, RUST, 4)
        m.beam((6.1, 17.4, 10.3), (6.9, 15.5, 10.5), .11, RUST, 4)
        m.column(2.6, 17.2, 10.0, .3, .45, UNIT, 10)


def garden(m):
    """Walled yard on the north-east corner of the lot."""
    m.box(-4.4, 14.8, 0, 10.6, 7.7, .1, "746a5c", bottom=False)
    m.box(-4.5, 18.85, 0, 10.6, .35, 3.0, BRICK, top=EDGE, bottom=False)
    x = -9.65
    m.box(x, 14.75, 0, .3, 7.6, .55, UPPER, bottom=False)
    for y in (11.35, 14.9, 18.45):
        m.box(x, y, 0, .45, .45, 2.3, UPPER)
    if m.detail:
        for i in range(36):
            y = 11.7+i*.187
            m.wire((x, y, .55), (x, y, 2.15), .015, IRON)
    for z in (.75, 2.05):
        m.wire((x, 11.35, z), (x, 18.45, z), .03, IRON)
    m.box(-8.9, 15.6, .1, .7, 4.6, .8, HEDGE, bottom=False)
    m.tree(-3.0, 16.4, .1, 7.6)


def build(m):
    block(m)
    roof(m)
    front, alley, rear, north = m.walls(rectangle(0, 0, 2*W, 2*D))
    side(m, front, [W-6.4, W+6.4], [W-6.4, W-2.85, W, W+2.85, W+6.4], [W-6.4, W-2.85, W, W+2.85, W+6.4],
         {(1, 0), (2, 3), (3, 1)},
         [(W-3.3, W+3.3, 0, 6.6), (W-2.1, W-.75, 6.7, 8.8), (W+.75, W+2.1, 6.7, 8.8)])
    for s in (-2.95, 2.95):
        sash(m, front, W+s, 3.0, .36, 1.4, sill=False, flush=True)
    portal(m, front)
    forecourt(m)
    south(m, alley)
    # North front on Rittenhouse Square's side street: five bays, the middle one paired above.
    bays = [2.9, 7.4, 10.9, 14.4, 18.9]
    upper = [2.9, 7.4, 10.15, 11.65, 14.4, 18.9]
    side(m, north, bays, upper, upper, {(1, 3), (2, 0), (3, 4), (2, 4)})
    if m.detail:
        for s in bays:
            north.box(s, .25, 1.0, .06, .42, IRON, .13)
        for w in (front, north, alley):
            for s in (5.1, w.length-5.1):
                m.beam(w.pt(s, 10.13, .12), w.pt(s, 12.33, .12), .05, WEATHER, 5)
    # The garden front has one full bay clear of the wing.
    side(m, rear, [17.0], [12.9, 17.0], [2.4, 5.4, 10.6, 13.7, 17.0], {(2, 1), (3, 3)})
    annex(m)
    garden(m)
