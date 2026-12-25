"""The Fillmore Miami Beach, 1700 Washington Avenue.

Local -Y is the entrance front, facing east to Washington Avenue. Local +X is
north. Zero is the drive in front of the lobby. Signs are blank.
"""
from math import atan2, cos, pi, sin

from art import glass, metal, standing_seam, warm, washed

AXIS = 10.95  # the front is symmetric about this line

PLACE = dict(
    name="The Fillmore Miami Beach", at=[-80.13313, 25.79283], angle=91.7,
    group="attraction", view=[11, -16, 8, 18.15, 57, -58], detail=60,
    replace=[[
        [-16.4, -43.9], [1.3, -43.9], [1.3, -50], [20.6, -50], [20.6, -43.9],
        [38.2, -43.9], [38.2, -18], [45.6, -18], [45.6, -12.3], [38.2, -12.3],
        [38.2, 10], [44.4, 10], [44.4, 43.9], [34.3, 43.9], [34.3, 48.5],
        [23, 48.5], [23, 51.8], [-7.7, 51.8], [-7.7, 53.2], [-13.3, 53.2],
        [-13.3, 49.7], [-12.4, 49.7], [-12.4, 30.2], [-19, 30.2], [-19, 25.2], [-22.7, 25.2], [-22.7, 10.5],
        [-16.4, 10.5], [-16.4, -12.3], [-23.7, -12.3], [-23.7, -18],
        [-16.4, -18],
    ]],
    # The mask covers the walkway half of the canopy. Its outer half stands
    # over the drop-off drive, which stays with the live map.
    lot=dict(surface="plaza", ground=[
        [-17.8, -46], [.8, -46], [.8, -50.5], [21.1, -50.5], [21.1, -46], [39.6, -46], [39.6, -19.3],
        [46.9, -19.3], [46.9, -11], [39.6, -11], [39.6, 8.8], [45.6, 8.8],
        [45.6, 45.1], [35.5, 45.1], [35.5, 49.7], [24.2, 49.7], [24.2, 52.4],
        [-7.1, 52.4], [-7.1, 53.7], [-13.9, 53.7], [-13.9, 49], [-13.4, 49],
        [-13.4, 31.4], [-20.2, 31.4],
        [-20.2, 26.4], [-23.9, 26.4], [-23.9, 9.3], [-17.8, 9.3], [-17.8, -11],
        [-24.9, -11], [-24.9, -19.3], [-17.8, -19.3],
    ]),
)

WALL = "dceaea"
TRIM = "edf4f1"
MINT = "9ccfc5"
DEEP = "5f9f95"
PALE = "b5d6cf"
ROOF = "cbc8bf"
WHITE_ROOF = "dedfda"
DARK = glass("33454d")
BLOCK = glass("8fa6a7")
BLOCK_LIT = warm("a9b9b3")
GRILLE = "34413f"
ROSE = "d9bfb4"
PAVING = "b98a80"


def mirror(points):
    """Reflect a counterclockwise ring across the front's centreline."""
    return [(2*AXIS-x, y) for x, y in reversed(points)]


def arc(cx, cy, r, a, b, n):
    return [(cx+r*cos(a+(b-a)*i/n), cy+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def band(m, path, z, top, out, tint):
    """A projecting course along an open path whose outside is on the right."""
    outer = []
    for i, p in enumerate(path):
        a, b = path[max(i-1, 0)], path[min(i+1, len(path)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        d = (dx*dx+dy*dy)**.5
        outer.append((p[0]+out*dy/d, p[1]-out*dx/d))
    for (a, b), (c, d) in zip(zip(path, path[1:]), zip(outer, outer[1:])):
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), tint)
        m.quad((*c, top), (*d, top), (*b, top), (*a, top), tint)
        if m.detail:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)
    if not m.detail:
        return
    m.quad((*path[0], z), (*outer[0], z), (*outer[0], top), (*path[0], top), tint)
    m.quad((*outer[-1], z), (*path[-1], z), (*path[-1], top), (*outer[-1], top), tint)


def pane(m, side, u, plane, z, w, h, tint):
    """A door or window. The distant version keeps only its outward face."""
    dx, dy = dict(front=(0, -1), back=(0, 1), south=(-1, 0), north=(1, 0))[side]
    x, y = (u, plane) if dy else (plane, u)
    if m.detail:
        m.box(x, y, z, w if dy else .14, .14 if dy else w, h, tint)
        return
    x, y = x+dx*.07, y+dy*.07
    ax, ay = -dy*w/2, dx*w/2
    m.quad((x-ax, y-ay, z), (x+ax, y+ay, z), (x+ax, y+ay, z+h), (x-ax, y-ay, z+h), tint)


def unit(m, x, y, z, w, top):
    """Roof fan with a wider hood."""
    if m.detail:
        m.box(x, y, z, w*.72, w*.72, top-.6-z, metal("a9aca8"), top=False, bottom=False)
        m.box(x, y, top-.6, w, w, .6, metal("c9cbc6"))
    else:
        m.box(x, y, z, w*.9, w*.9, top-z, metal("c0c3be"), bottom=False)


def block(m, x0, x1, y0, y1, z, top, tint=WALL, cap=ROOF):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def front_arc(n):
    """Shallow bow of the auditorium's front wall, west of the lobby roof."""
    return [(-5.4+32.7*i/n, -29.8-1.1*sin(pi*i/n)) for i in range(n+1)]


def auditorium(m):
    bow = front_arc(12 if m.detail else 6)
    m.prism([(-16.2, 25.2), (-16.2, -27), *bow, (38.1, -27), (38.1, 25.2)],
            0, 17.95, WALL, cap=ROOF)
    band(m, bow, 16.85, 18.05, .28, MINT)
    band(m, [(-16.2, 25.2), (-16.2, -27)], 17.05, 18.05, .16, MINT)
    band(m, [(38.1, -27), (38.1, 25.2)], 17.05, 18.05, .16, MINT)
    if m.detail:
        # Flutes in the coping and the row of small mint blocks below it.
        for a, b in zip(bow, bow[1:]):
            face = m.wall(a, b)
            for i in range(5):
                face.panel(face.length*(i+.5)/5, 16.95, .24, .8, PALE, .3)
        for i in range(14):
            t = (i+.5)/14
            m.box(-5.4+32.7*t, -29.85-1.1*sin(pi*t), 15.45, .72, .4, .72, MINT)
        for y in range(-22, 22, 5):
            m.box(-16.22, y, 15.45, .3, .72, .72, MINT)
            m.box(38.12, y, 15.45, .3, .72, .72, MINT)
        for y in (-7.6, 9.2):
            for x, s in ((-16.2, -1), (38.1, 1)):
                m.box(x+s*.12, y, 0, .24, .9, 17, TRIM, top=False)

    # Surveyed exhaust fans and air units.
    units = [(3.3, -11.9, 2, 20.6), (18.4, -12, 2, 20.6), (3.3, 12.7, 2, 20.6),
             (18.4, 12.7, 2, 20.6), (-10.3, 10.3, 2.2, 19.9), (33.3, 10.4, 2.2, 19.9),
             (-10.7, -2.4, 1.7, 19.5), (32.4, -2.6, 1.7, 19.5), (-10.6, -24.5, 2.1, 19.9),
             (-6.3, -21.8, 1.5, 20.2)]
    for x, y, w, top in units:
        unit(m, x, y, 17.95, w, top)
    m.box(32.8, -24.3, 17.95, 4, 2.4, 2.2, metal("b4b7b3"), bottom=False)


def corner_towers(m):
    for flip in (False, True):
        ring = [(-16.2, -27), (-16.2, -32.7), (-8.2, -32.7), (-5.4, -29.8)]
        if flip:
            ring = mirror(ring)
        m.prism(ring, 0, 16.98, WALL, cap=ROOF)
        path = ring[:]
        band(m, path, 16.05, 17.05, .2, MINT)
        chamfer = m.wall(ring[2], ring[3]) if not flip else m.wall(ring[0], ring[1])
        for i in range(4):
            chamfer.box(chamfer.length*(i+.5)/4, 9.2, .52, .5, 6.85, TRIM, .2)
        # Leaning panel. Its top edge projects over the wing.
        cx = -11.5 if not flip else 2*AXIS+11.5
        lo, hi, z, top = 2.75, 3.1, 10.7, 16.9
        a, b = (cx-lo, -32.95, z), (cx+lo, -32.95, z)
        c, d = (cx+hi, -33.95, top), (cx-hi, -33.95, top)
        e, f = (cx-hi, -32.6, top), (cx+hi, -32.6, top)
        g, h = (cx-lo, -32.6, z), (cx+lo, -32.6, z)
        m.quad(a, b, c, d, PALE)
        m.quad(d, c, f, e, TRIM)
        m.quad(g, h, b, a, MINT)
        m.quad(g, a, d, e, PALE)
        m.quad(b, h, f, c, PALE)
        if m.detail:
            def at(u, v):
                w = lo+(hi-lo)*v
                return cx+u*w, -32.98-v, z+(top-z)*v
            for u in (-1/3, 1/3):
                m.beam(at(u, 0), at(u, 1), .045, DEEP, 4)
            m.beam(at(-1, .5), at(1, .5), .045, DEEP, 4)
        for i in range(3):
            pane(m, "front", cx+(i-1)*2.05, -32.74, 7.75, 1.05, 1.15, DARK)


def lobby(m):
    front = [(-7.5, -39), (-1, -40), (22.9, -40), (29.4, -39)]
    m.prism([(-7.5, -30.2), *front, (29.4, -30.2)], 0, 8.95, WALL, cap=WHITE_ROOF)
    path = [(-7.5, -32.8), *front, (29.4, -32.8)]
    inner = [(-7.1, -32.8), (-7.1, -38.65), (-1, -39.6), (22.9, -39.6),
             (29, -38.65), (29, -32.8)]
    for (a, b), (c, d) in zip(zip(path, path[1:]), zip(inner, inner[1:])):
        m.quad((*a, 8.95), (*b, 8.95), (*b, 10.12), (*a, 10.12), WALL)
        m.quad((*d, 8.95), (*c, 8.95), (*c, 10.12), (*d, 10.12), WALL)
        m.quad((*a, 10.12), (*b, 10.12), (*d, 10.12), (*c, 10.12), TRIM)
    band(m, path, 9.7, 10.16, .22, MINT)
    if m.detail:
        for z in (8.55, 9.12):
            band(m, path, z, z+.2, .14, PALE)
        for x in (-1.1, 4.45, 8.35, 13.55, 17.45, 23):
            m.box(x, -40.1, 4.8, .55, .4, 5.3, TRIM)

    # Glass-block stair drums beneath banded mint caps.
    n = 14 if m.detail else 8
    for k, cx in enumerate((2.55, 2*AXIS-2.55)):
        ring = arc(cx, -40.55, 1.75, -pi, 0, n)
        for i, (a, b) in enumerate(zip(ring, ring[1:])):
            for j, (z, top) in enumerate(((.25, 3.2), (3.2, 6.35), (6.35, 7.75))):
                on = (int(4*i/n)+2*j+k) % 5 in (0, 2)
                m.quad((*a, z), (*b, z), (*b, top), (*a, top), BLOCK_LIT if on else BLOCK)
        cap = [(cx-1.98, -39.9), *arc(cx, -40.55, 1.98, -pi, 0, n), (cx+1.98, -39.9)]
        m.prism(cap, 7.75, 10.12, MINT, cap=WHITE_ROOF, bottom=True)
        m.prism([(cx-1.85, -39.9), *arc(cx, -40.55, 1.85, -pi, 0, n), (cx+1.85, -39.9)],
                0, .25, TRIM)
        if m.detail:
            for z in (7.75, 8.35, 8.95, 9.55):
                band(m, cap, z, z+.17, .15, PALE)
            for z in (3.12, 6.27):
                band(m, ring, z, z+.14, .06, TRIM)
            for z in [.8+i*.6 for i in range(12)]:
                band(m, ring, z, z+.035, .025, PALE)
            for i in range(0, n+1, 2):
                a = -pi+pi*i/n
                r = 1.79
                m.box(cx+r*cos(a), -40.55+r*sin(a), .25, .1 if i == n//2 else .05,
                      .07, 7.5, TRIM, a+pi/2, top=False, bottom=False)

    # Three glass-block windows above the canopy.
    for x, w, on in ((6.4, 3.1, False), (AXIS, 3.7, True), (15.5, 3.1, False)):
        pane(m, "front", x, -40.07, 5.15, w, 1.35, warm("6a7f80") if on else DARK)
        if x != AXIS:
            m.box(x, -40.2, 6.55, w+.2, .5, .42, TRIM)
        if m.detail:
            for i in range(1, 8):
                m.box(x+w*(i/8-.5), -40.16, 5.15, .05, .06, 1.35, TRIM)
            m.box(x, -40.16, 5.8, w, .06, .05, TRIM)

    # Central sign housing and projecting fin. Both faces are blank.
    m.box(AXIS, -40.35, 6.65, 3.9, 1.45, 5.45, MINT)
    m.box(AXIS, -40.35, 11.9, 4.15, 1.7, .4, TRIM)
    m.box(AXIS, -41.95, 7, .62, 1.9, 5.42, washed("d4e0d8"))
    m.column(AXIS, -42.75, 7, .42, 5.42, DEEP, 10 if m.detail else 6)
    if m.detail:
        for i in range(12):
            m.column(AXIS, -42.75, 7.15+i*.44, .48, .13, PALE, 10)
        for x in (-.36, .36):
            for y in (-41.15, -41.38):
                m.box(AXIS+x, y, 7, .1, .12, 5.42, DEEP)


def canopy(m):
    m.box(AXIS, -42.6, 3.55, 13.8, 5.2, 1.13, MINT, top=WHITE_ROOF)
    half = [(6.4, -55.7), (5.55, -55.4), (5.2, -54.85), (3.9, -54.75), (3.35, -54.2),
            (3.2, -53.8), (1.75, -53.65), (1.3, -53.2), (1.3, -44.75)]
    right = [(2*AXIS-x, y) for x, y in half]
    ring = half[::-1]+right
    m.prism(ring, 3.5, 4.98, MINT, cap=WHITE_ROOF, bottom=False)
    m.cap([p for p in ring[::-1]], 3.5, "d8cbbd")
    if m.detail:
        for z in (3.85, 4.35):
            band(m, ring, z, z+.09, .05, TRIM)
        band(m, ring, 4.86, 5.03, .1, "a9b3b0")
        for x in (6.2, AXIS, 15.7):
            m.box(x, -49.8, 3.36, .35, 9, .16, TRIM)
    n = 12 if m.detail else 5
    for y in (-46.4, -52.4):
        for x in (4, 8.65, 13.25, 17.9):
            m.column(x, y, 0, .52, 2.2, PALE, n, cap=False)
            m.ellipsoid(x, y, 2.75, .6, .6, .56, DEEP, n, 6 if m.detail else 3)
            m.column(x, y, 3.2, .42, .3, DEEP, n, upper=.62, cap=False)
            if m.detail:
                m.column(x, y, 2.12, .6, .12, DEEP, n)
                for i in range(4):
                    m.column(x, y, .2+i*.26, .55, .05, TRIM, n)
                m.column(x, y, 0, .85, .14, "c9b65a", n)
        for x in (6.3, 15.6):
            m.light(x, y, .7, 3.6, "ffdca8")

    # Rose lobby wall, louvres and paired doors below the canopy.
    m.box(AXIS, -40.06, .04, 12.6, .12, 3.5, ROSE, top=False)
    for x, on in ((6.5, True), (AXIS, True), (15.4, False)):
        pane(m, "front", x, -40.17, .05, 2.1, 2.45, warm("8a9d9a") if on else DARK)
        pane(m, "front", x, -40.17, 2.55, 2.1, .75, DEEP)
        if m.detail:
            for dx in (-1.03, -.52, 0, .52, 1.03):
                m.box(x+dx, -40.25, .05, .08, .07, 2.45, TRIM)
            for z in (.55, 1.05, 1.55, 2.05):
                m.box(x, -40.25, z, 2.1, .05, .05, TRIM)


def wing(m, flip):
    """Low streamlined pavilion with a raised rim around a sunken roof."""
    end = arc(-4.7, -39.9, 4, -pi/2, 0, 8 if m.detail else 5)
    outer = [(-16.4, -32.7), (-16.4, -43.9), *end, (-.7, -38.6), (-7.5, -38.6), (-7.5, -32.7)]
    eave = [(-16.75, -32.7), (-16.75, -44.25), *arc(-4.7, -39.9, 4.35, -pi/2, 0, 8 if m.detail else 5),
            (-.35, -39.7)]
    place = mirror if flip else (lambda p: p)
    floor = 4.33 if flip else 3.76
    m.prism(place(outer), 0, 5.2, WALL, cap=False)
    # The rim is a flat ribbon. The sunken roof closes the middle.
    rim = [*eave, (-2.2, -39.7), (-2.2, -40.1), (-3, -41.6), (-4.9, -42.4), (-13.8, -42.4), (-13.8, -32.7)]
    m.prism(place(rim), 5.2, 5.56, TRIM, cap=WHITE_ROOF, bottom=True)
    inside = [(-13.8, -32.7), (-13.8, -42.4), (-4.9, -42.4), (-3, -41.6), (-2.2, -40.1), (-2.2, -39.7)]
    if flip:
        inside = mirror(inside)
    for a, b in zip(inside, inside[1:]):
        m.quad((*b, floor), (*a, floor), (*a, 5.2), (*b, 5.2), WALL)
    m.cap(place([(-13.8, -32.7), (-13.8, -42.4), (-4.9, -42.4), (-3, -41.6), (-2.2, -40.1),
                 (-2.2, -38.9), (-7.4, -38.9), (-7.4, -32.7)]), floor, WHITE_ROOF)

    def x(v):
        return 2*AXIS-v if flip else v
    n = 10 if m.detail else 5
    for i in range(5):
        m.column(x(-15.95+i*2.55), -43.85, 0, .47, 5.2, TRIM, n, cap=False)
    for i in range(4):
        cx = x(-14.68+i*2.55)
        # Blank display case with an abstract dark louvre above.
        pane(m, "front", cx, -43.96, .95, 1.4, 2.15, warm("8b8f85") if i == (2 if flip else 0) else DARK)
        pane(m, "front", cx, -43.96, 3.55, 1.25, 1.15, GRILLE)
        if m.detail:
            m.box(cx, -44, .82, 1.6, .2, .12, PALE)
            m.box(cx, -44, 3.1, 1.6, .16, .1, PALE)
            for j in range(4):
                m.box(cx, -44.06, 3.68+j*.26, 1.25, .06, .08, MINT)
    if m.detail:
        band(m, place([(-6.1, -43.9), *end]), .8, .95, .06, TRIM)

    side, s = x(-16.4), 1 if flip else -1
    way = "north" if flip else "south"
    for y in (-43.3, -40.5, -36.1, -33.3):
        m.column(side, y, 0, .47, 5.2, TRIM, n, cap=False)
    for y in (-41.9, -34.7):
        pane(m, way, y, side+s*.05, .95, 1.4, 2.15, DARK)
        pane(m, way, y, side+s*.05, 3.55, 1.25, 1.15, GRILLE)
    # Box-office doorway on the garden side, repeated as a plain exit north.
    pane(m, way, -38.3, side+s*.05, .05, 1.9, 2.5, DARK if flip else warm("a2a693"))
    pane(m, way, -38.3, side+s*.05, 3.55, 2.9, 1.15, GRILLE)
    m.box(side+s*.55, -38.3, 2.95, 1.1, 3.6, .25, TRIM)
    if m.detail:
        for y in (-39.25, -38.3, -37.35):
            m.box(side+s*.14, y, .05, .06, .08, 2.5, TRIM)
        for z in (.6, 1.15, 1.7):
            m.box(side+s*.14, -38.3, z, .06, 1.9, .05, TRIM)
    if not flip:
        m.light(side-1.2, -38.3, .5, 2.3, "ffd8a0")


def exit_stair(m, flip):
    """Rounded exterior stair, drawn as stacked solid balustrades."""
    def x(v):
        return 2*AXIS-v if flip else v
    n = 8 if m.detail else 5
    outline = [(-16.2, -12.4), (-21, -12.4), *arc(-21, -15.2, 2.8, pi/2, 3*pi/2, n)[1:], (-16.2, -18)]
    core = [(-16.2, -12.8), (-21, -12.8), *arc(-21, -15.2, 2.4, pi/2, 3*pi/2, n)[1:], (-16.2, -17.6)]
    place = mirror if flip else (lambda p: p)
    m.prism(place(core), 0, 10.4, "60777a", cap=False)
    for z in (1.6, 4.4, 7.2, 10):
        m.prism(place(outline), z, z+1.35, TRIM, cap=PALE if z == 10 or m.detail else False, bottom=m.detail)
        if m.detail:
            path = place(outline)
            band(m, path, z+1.15, z+1.35, .09, MINT)
    # The top landing keeps a rounded rim about a lower deck.
    top = place([(-19.6, -12.4), *outline[1:-1], (-19.6, -18)])
    m.prism(top, 11.35, 12.5, WALL, cap=PALE)
    for a, b in zip(top, top[1:]):
        dx, dy = b[0]-a[0], b[1]-a[1]
        d = (dx*dx+dy*dy)**.5
        m.box((a[0]+b[0])/2-.12*dy/d, (a[1]+b[1])/2+.12*dx/d, 12.5, d+.08, .24, 1.1, TRIM,
              atan2(dy, dx), bottom=False)
    m.box(x(-18.2), -14.1, 11.35, 4, 3.4, 1.9, WALL, top=PALE, bottom=False)
    for y in (-15.55, -12.6):
        m.box(x(-18.4), y, 11.35, 4.4, .3, 3, TRIM, bottom=False)


def stage_house(m):
    m.box(10.9, 32.9, 0, 35.4, 16.1, 24.6, WALL, top=WHITE_ROOF, bottom=False)
    ring = [(-6.8, 24.85), (28.6, 24.85), (28.6, 40.95), (-6.8, 40.95), (-6.8, 24.85)]
    band(m, ring, 23.45, 24.78, .16, MINT)
    if m.detail:
        band(m, ring, 23.2, 23.45, .08, TRIM)
        for x in (.5, 21.5):
            m.box(x, 41.02, 22.4, .9, .12, .35, GRILLE)
    for x in (-4.6, 26.4):
        pane(m, "back", x, 41, 16.8, 3.4, .9, MINT)
    m.box(10.95, 32, 24.6, 17, 5.9, 1.7, WALL, top=ROOF, bottom=False)
    for x in (.3, 9.95, 21.8):
        unit(m, x, 27.6, 24.6, 1.7, 26.7)


def back_of_house(m):
    # Northwest wing and its low neighbours on the convention-centre side.
    block(m, 28.6, 44.3, 25, 43.9, 0, 12.85, cap=WHITE_ROOF)
    block(m, 23, 34.3, 43.9, 48.5, 0, 12.9, cap=WHITE_ROOF)
    block(m, 19.6, 28.6, 40.9, 43.9, 0, 12.9, cap=WHITE_ROOF)
    band(m, [(44.3, 25), (44.3, 43.9), (34.3, 43.9), (34.3, 48.5), (23, 48.5)], 12.25, 12.98, .16, MINT)
    for x, y, w, top in ((41.5, 40.8, 1.6, 14.4), (28.2, 43.8, 1.7, 14.4), (25.4, 46.5, 2, 14.2)):
        m.box(x, y, 12.85, w, w, top-12.85, metal("b5b8b4"), bottom=False)
    block(m, 38.1, 44.4, 10, 19, 0, 6.8)
    block(m, 38.1, 44.4, 19, 25, 0, 4.72)

    # Loading side.
    block(m, 2.5, 19.6, 40.9, 43.3, 0, 8.8, cap=WHITE_ROOF)
    block(m, 2.5, 23, 43.3, 48.5, 0, 7.55, cap=WHITE_ROOF)
    block(m, -12.4, 2.5, 25.2, 51.6, 0, 7.55, cap=WHITE_ROOF)
    block(m, -2.3, 2.1, 43.8, 48.3, 7.55, 8.5, cap=WHITE_ROOF)
    block(m, -13.3, -7.7, 49.7, 53.2, 0, 10.02, cap=WHITE_ROOF)
    block(m, -19, -12.4, 25.2, 30.2, 0, 7.5, cap=WHITE_ROOF)
    block(m, -17.1, -13.6, 26, 28.8, 7.5, 8.95, cap=ROOF)
    block(m, -22.7, -16.2, 10.5, 25.2, 0, 7.25, cap=WHITE_ROOF)
    band(m, [(-7.7, 53.2), (-13.3, 53.2), (-13.3, 49.7)], 9.5, 10.1, .12, MINT)
    band(m, [(-12.4, 49.7), (-12.4, 30.2)], 7.05, 7.65, .12, MINT)
    band(m, [(-19, 30.2), (-19, 25.2)], 7.05, 7.6, .12, MINT)
    band(m, [(-22.7, 25.2), (-22.7, 10.5), (-16.2, 10.5)], 6.8, 7.35, .12, MINT)
    band(m, [(44.4, 10), (44.4, 19)], 6.4, 6.9, .12, MINT)

    # Sloping metal hood above the dock.
    a, b = (3, 48.5, 7.25), (23, 48.5, 7.25)
    c, d = (23, 51.8, 5.62), (3, 51.8, 5.62)
    roof = standing_seam("979a94")
    m.quad(b, a, d, c, roof)
    m.quad((3, 48.5, 5.35), (23, 48.5, 5.35), (23, 51.8, 5.35), (3, 51.8, 5.35), "8d918c")
    m.quad((23, 51.8, 5.35), (3, 51.8, 5.35), d, c, TRIM)
    for x, s in ((3, -1), (23, 1)):
        p = [(x, 48.5, 5.35), (x, 51.8, 5.35), (x, 51.8, 5.62), (x, 48.5, 7.25)]
        m.quad(*(p if s > 0 else p[::-1]), TRIM)
    m.box(13, 49.2, 0, 20, 1.4, 1.1, "aeb1ab", bottom=False)
    for i in range(3):
        x = 7+i*5.4
        pane(m, "back", x, 48.58, 1.1, 4.1, 3.5, "9da5a3")
        if m.detail:
            for j in range(1, 7):
                m.box(x, 48.68, 1.1+j*.5, 4.1, .05, .05, "7e8987")
    m.light(12.4, 51.4, 1.3, 3.8, "ffd3a0")

    # Service doors and sparse upper windows, with one occupied office.
    for x, y, w, z, h, on in ((-12.4, 35, 1.8, .05, 2.3, 0), (-12.4, 39.5, 1.5, 4.2, 1.2, 1),
                              (-12.4, 43.3, 1.5, 4.2, 1.2, 0), (-12.4, 47, 1.5, 4.2, 1.2, 0),
                              (-22.7, 14, 1.8, .05, 2.3, 0), (-22.7, 20.6, 1.5, 4.1, 1.2, 0)):
        pane(m, "south", y, x-.03, z, w, h, warm("73868a") if on else DARK)
    for y, on in ((28.5, 0), (32.5, 1), (36.5, 0), (40.5, 0)):
        pane(m, "north", y, 44.33, 8.4, 1.5, 1.3, warm("73868a") if on else DARK)
    pane(m, "north", 38, 44.33, .05, 2.2, 2.5, "8a9693")


def forecourt(m):
    """The theatre's own rose walk. Public roads belong to the map."""
    for flip in (False, True):
        ring = [(-17.6, -45.7), (.9, -45.7), (.9, -40), (-17.6, -40)]
        m.cap(mirror(ring) if flip else ring, .1, PAVING)
    m.cap([(.9, -44.7), (2*AXIS-.9, -44.7), (2*AXIS-.9, -40), (.9, -40)], .1, PAVING)
    if m.detail:
        for x in (-.2, 6.3, 15.6, 22.1):
            m.column(x, -44.2, .05, .11, 1, TRIM, 8)


def build(m):
    auditorium(m)
    corner_towers(m)
    lobby(m)
    canopy(m)
    wing(m, False)
    wing(m, True)
    exit_stair(m, False)
    exit_stair(m, True)
    stage_house(m)
    back_of_house(m)
    forecourt(m)
