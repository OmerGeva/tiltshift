"""Bobby Dodd Stadium at Historic Grant Field, Atlanta, before the 2027 refit.

Plan coordinates below are the survey pack's own east and north metres. at()
moves them to the centre of the pitch. Heights are metres above the turf.
"""
from math import hypot, pi
from art import (
    along, ashlar, brick, display, edges, glass, lit, metal,
    rectangle, seats, turf,
)

EAST, NORTH = 383.25, -278.0


def at(x, y):
    return x-EAST, y-NORTH


def ring(*points):
    return [at(*p) for p in points]


PLACE = dict(
    name="Bobby Dodd Stadium", at=[-84.39286247, 33.77249365], angle=0,
    group="attraction", view=[-2, 2, 9, 17.42, 50, -32], detail=130, replace=[],
    # The 8 m ground grid smooths the sunken bowl. Every part of these four
    # loops is covered by the modeled turf, apron or raked seating.
    cut=[ring((314, -340.8), (435, -340.8), (435, -216.3), (430.6, -212.2), (314, -212.2)),
         ring((351.5, -212.2), (430.6, -212.2), (420, -203.7), (345.9, -203.7)),
         ring((345.9, -203.7), (406.8, -203.7), (406.8, -189), (342, -189)),
         ring((347, -353.2), (421, -353.2), (430, -347), (435, -340.8), (347, -340.8))],
    anchor=[0, 0, 48],
)

BENCH, GOLD, SLATE = seats("c3c9cd"), seats("b99d63"), seats("aab2b8")
CONCRETE, PALE, WHITE = "c4c0b6", "dcd9d0", "eeece4"
NAVY, STEEL, FRAME = "2b3c56", metal("66717c"), metal("dfe2e0")
BRICK, DARK = brick("9c5a45"), glass("33424e")
ROOM = lit("e9bd83")


def split(points, counts):
    """Divide each leg of a polyline into the given number of sections."""
    out = [points[0]]
    for (a, b), n in zip(zip(points, points[1:]), counts):
        out += [along(a, b, (i+1)/n) for i in range(n)]
    return out


def tier(m, front, back, z, top, rows, paint, *, base=None, slab=1.25, face=CONCRETE,
         rail=.85, ends=(True, True)):
    """Raked seating. Walk the front with the pitch on the right.

    With a base the tier is solid to that height. Otherwise it is a cantilever
    of constant thickness and the sloping underside stays visible.
    """
    n = len(front)-1
    for i in range(n):
        a, b, p, q = front[i], front[i+1], back[i], back[i+1]
        tint = paint(i) if callable(paint) else paint
        skin = face(i) if callable(face) else face
        lo, hi = (base, base) if base is not None else (z-slab, top-slab)
        m.quad((*a, lo), (*b, lo), (*b, z), (*a, z), skin)
        m.quad((*q, hi), (*p, hi), (*p, top+rail), (*q, top+rail), CONCRETE)
        if m.detail:
            m.quad((*p, top), (*q, top), (*q, top+rail), (*p, top+rail), CONCRETE)
        if base is None:
            m.quad((*b, lo), (*a, lo), (*p, hi), (*q, hi), "8d9296")
        if not m.detail:
            m.quad((*a, z), (*b, z), (*q, top), (*p, top), tint)
            continue
        c = min(.12, .62/max(1, hypot(b[0]-a[0], b[1]-a[1])))
        a1, b1, p1, q1 = along(a, b, c), along(b, a, c), along(p, q, c), along(q, p, c)
        lift = (top-z)/rows*.5
        for s, t, u, v in ((a, a1, p1, p), (b1, b, q, q1)):
            m.quad((*s, z+lift), (*t, z+lift), (*u, top+lift), (*v, top+lift), PALE)
        for j in range(rows):
            h, t = z+(top-z)*j/rows, z+(top-z)*(j+1)/rows
            s, u = along(a1, p1, j/rows), along(b1, q1, j/rows)
            v, w = along(b1, q1, (j+1)/rows), along(a1, p1, (j+1)/rows)
            m.quad((*s, h), (*u, h), (*u, t), (*s, t), tint)
            m.quad((*s, t), (*u, t), (*v, t), (*w, t), tint)
    for show, i in zip(ends, (0, -1)):
        if show:
            a, p = front[i], back[i]
            lo, hi = (base, base) if base is not None else (z-slab, top-slab)
            loop = [(*a, lo), (*p, hi), (*p, top+rail), (*a, z+rail)]
            m.quad(*(loop if i else loop[::-1]), WHITE)


def portal(m, x, y, z, toward, w=2.5, depth=3.4, h=2.3):
    """Concrete vomitory rising through the rake, dark on the pitch side."""
    m.box(*at(x, y), z-1.4, w, depth, h+1.4, WHITE, toward+pi/2, bottom=False)
    r = rectangle(*at(x, y), w, depth, toward+pi/2)
    m.wall(r[0], r[1]).panel(w/2, z-.6, w*.72, h*.9, "39434c", .06)


def panes(m, wall, z, h, n, seed, dark=DARK, margin=.6, out=.08, fill=.86, share=5):
    """One dark glazing strip with the same scattered lit rooms at both scales."""
    wall.panel(wall.length/2, z, wall.length-2*margin, h, dark, out)
    step = (wall.length-2*margin)/n
    for j in range(n):
        s = margin+step*(j+.5)
        if (j*7+seed*11+j*j//3) % share == 0:
            wall.panel(s, z+.18, step*fill*.8, h-.36, ROOM, out+.05)
        if m.detail and j:
            wall.panel(margin+step*j, z, .16, h, FRAME, out+.1)


def lamps(m, x, y, z, w, h, heading, rows, cols, radius):
    """A field lighting bank. Heading is the crossbar direction, lamps on its right."""
    c, d = heading
    face = m.wall((x-w/2*c, y-w/2*d), (x+w/2*c, y+w/2*d))
    face.box(w/2, z, w, .5, h, STEEL)
    if m.detail:
        for i in range(rows):
            for j in range(cols):
                face.panel(w*(j+.5)/cols, z+h*(i+.18)/rows, w/cols*.68, h/rows*.66,
                           lit("fff7e0"), .33)
    else:
        for i in range(rows):
            face.panel(w/2, z+h*(i+.3)/rows, w*.94, h/rows*.4, lit("fff7e0"), .33)
    m.light(*face.xy(w/2, 1.2), z+h/2, radius, "fff1d2", True)


def pitch(m):
    floor = ring((346.9, -337.2), (413.4, -337.2), (417.6, -333), (417.6, -222.8),
                 (413.4, -218.6), (346.9, -218.6))
    m.cap(floor, .16, turf("4f8848"))
    m.quad(*[(*p, .2) for p in ring((346.9, -337.2), (350.6, -337.2), (350.6, -218.6), (346.9, -218.6))],
           "bcbdb6")
    # Service aprons at the open northwest and southwest corners.
    m.quad(*[(*p, .18) for p in ring((346.9, -218.6), (352.2, -218.6), (351.5, -212), (346.9, -212))], "a9aaa5")
    m.quad(*[(*p, .18) for p in ring((346, -341.2), (351, -341.2), (351, -337.2), (346, -337.2))], "a9aaa5")
    white = "f1f1e8"
    for j in range(10):
        m.quad(*[(*p, .27) for p in rectangle(0, (j-4.5)*9.144, 48.77, 9.144)],
               turf("5f9a53" if j % 2 else "568f4b"))
    for s in (-1, 1):
        m.quad(*[(*p, .27) for p in rectangle(0, s*50.292, 48.77, 9.144)], turf(NAVY))
        m.quad(*[(*p, .28) for p in rectangle(s*25.3, 0, 1.83, 113.4)], white)
        m.quad(*[(*p, .28) for p in rectangle(0, s*55.78, 48.77, 1.83)], white)
        # Goal post behind each end line.
        y = s*56.9
        gold = metal("f0c738")
        m.beam((0, y, .2), (0, y, 3.05), .16, gold, 5)
        m.beam((0, y, 3.05), (0, s*54.9, 3.25), .13, gold, 4)
        m.beam((-2.82, s*54.9, 3.25), (2.82, s*54.9, 3.25), .11, gold, 4)
        for u in (-2.82, 2.82):
            m.beam((u, s*54.9, 3.25), (u, s*54.9, 13.7), .1, gold, 4)
    for j in range(-10, 11):
        m.quad(*[(*p, .34) for p in rectangle(0, j*4.572, 48.77, .3 if abs(j) == 10 else .17)], white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.quad(*[(*p, .34) for p in rectangle(x, j*.9144, .62, .13)], white)


def bowl(m):
    """Continuous lower seating on the north, east and south."""
    front = split(ring((352.2, -218.6), (413.4, -218.6), (417.6, -222.8), (417.6, -333),
                       (413.4, -337.2), (351, -337.2)), (5, 1, 10, 1, 5))
    back = split(ring((345, -203), (420.5, -203.6), (435.6, -216), (435.6, -341),
                      (421, -353.6), (346, -353.6)), (5, 1, 10, 1, 5))
    tier(m, front, back, 1.3, 5.75, 17, lambda i: GOLD if 9 <= i <= 12 else BENCH,
         base=-1.5, face=lambda i: BRICK if 5 <= i <= 16 else NAVY, rail=.5)
    if m.detail:
        for y in (-248, -271, -294, -317):
            portal(m, 427, y, 3.6, pi, h=1.7)
        for x in (361, 383, 405):
            portal(m, x, -345.5, 3.7, pi/2, h=1.6)
    # Steps from the cross aisle to the north club seats.
    m.sides(ring((345, -203), (333, -207)), 5, ring((345, -203), (333, -207)), 6, CONCRETE)
    m.cap(ring((345, -203), (406.8, -203.4), (406.8, -198), (347, -198), (333, -207)), 6.35, PALE)
    near = split(ring((333, -207), (347, -198), (406.8, -198)), (2, 6))
    far = split(ring((326.8, -198.6), (341, -188.3), (406.8, -188.3)), (2, 6))
    tier(m, near, far, 7.7, 11.8, 9, SLATE, base=-1.5, rail=.2)


def west(m):
    lower = split(ring((347, -341), (347, -212)), (12,))
    back = split(ring((313.6, -341), (313.6, -212)), (12,))
    tier(m, lower, back, 2.1, 14.9, 27, BENCH, base=-1.5, face=BRICK, rail=.3)
    # Suite and press levels tucked beneath the upper stand.
    y, d = at(0, -279)[1], 135.6
    plan = ring((293.2, -346.8), (310.4, -346.8), (310.4, -211.2), (293.2, -211.2))
    m.prism(plan, 5, 24.2, "cbc7bd", cap=False)
    m.quad(*[(*p, 14.95) for p in ring((310.4, -341), (313.6, -341), (313.6, -212), (310.4, -212))], CONCRETE)
    inner = m.wall(at(310.4, -346.8), at(310.4, -211.2))
    for k, z in enumerate((15.4, 18.35, 21.3)):
        panes(m, inner, z, 2.25, 26, 3+k, share=6)
        if k:
            m.box(at(311.9, 0)[0], y, z-.62, 3, d, .5, WHITE)
    deck = split(ring((313.6, -347), (313.6, -211)), (10,))
    crest = split(ring((293, -347), (293, -211)), (10,))
    tier(m, deck, crest, 24.8, 35.3, 17, BENCH, base=23.6, rail=1.25, face=WHITE)
    fascia = m.wall(at(313.6, -347), at(313.6, -211))
    for s, w in ((26, 34), (68, 40), (111, 30)):
        fascia.panel(s, 23.75, w, .95, display("35547c"), .1)
    outer = m.wall(at(293, -211), at(293, -347))
    outer.panel(outer.length/2, 5, outer.length, 18.7, "cbc7bd", .02)
    for k, z in enumerate((16.2, 20.4, 26.2)):
        panes(m, outer, z, 2.6, 24, 6+k, share=7, out=.1)
    for j in range(13):
        s = 1+j*(outer.length-2)/12
        outer.box(s, 5, .9, 1.3, 28.6, WHITE, .5)
    if m.detail:
        for j in range(6):
            yy = -329+j*20
            portal(m, 324.5, yy, 11, 0, w=2.6, depth=4.6, h=2.2)
            portal(m, 307.6, yy+4, 28.3, 0, w=2.3, depth=3.2, h=1.9)
        for x, a, b in ((313.6, -341, -341), (313.6, -212, -212)):
            m.rail([(*at(x, a), 15.9), (*at(347, b), 3.1)], .07, FRAME, 4)
    # Three inclined trusses carry the main lighting banks over the crest.
    for c in (-246.2, -283.7, -321.2):
        px, py = at(302.1, c)
        lamps(m, px, py, 41.4, 11.8, 6.1, (0, 1), 6 if m.detail else 3, 10, 24)
        foot = at(294.6, c)[0]
        for s in (-1, 1):
            a, b = (foot, py+s*4.3), (px-.6, py+s*4.3)
            m.beam((*a, 34.4), (*b, 41.6), .24, FRAME, 4)
            m.beam((a[0]+4.3, a[1], 32.6), (*b, 41.6), .24, FRAME, 4)
            m.beam((*a, 34.4), (*a, 39.7), .18, FRAME, 4)
            m.beam((*a, 39.7), (*b, 46.5), .18, FRAME, 4)
            if m.detail:
                m.beam((*a, 39.7), (*b, 41.6), .12, FRAME, 4)
        m.box((foot+px)/2+.6, py, 39.7, 5.6, 10.8, .2, STEEL)
        if m.detail:
            for u, z0, z1 in ((foot, 34.6, 39.6), (px-.6, 41.8, 46.4)):
                m.beam((u, py-4.3, z0), (u, py+4.3, z1), .12, FRAME, 4)
                m.beam((u, py+4.3, z0), (u, py-4.3, z1), .12, FRAME, 4)
    # Stair and concourse links at either end of the stand.
    for loop, tops in ((ring((306.3, -211), (306.3, -187.5), (313.4, -187.5), (313.4, -211)), (17.4, 14.2)),
                       (ring((305.4, -347), (311.4, -347), (311.4, -362), (305.4, -362)), (16.3, 14.4))):
        lo, hi = min(p[1] for p in loop), max(p[1] for p in loop)
        level = {lo: tops[0], hi: tops[1]} if hi > 0 else {hi: tops[0], lo: tops[1]}
        loop = loop[::-1]
        for a, b in edges(loop):
            m.quad((*a, 5), (*b, 5), (*b, level[b[1]]), (*a, level[a[1]]), WHITE)
        m.quad(*[(*p, level[p[1]]) for p in loop], CONCRETE)


def east(m):
    # Club glazing between the two decks.
    club = m.wall(at(436.8, -213), at(436.8, -342))
    m.prism(ring((436.8, -342), (455.4, -342), (455.4, -213), (436.8, -213)), -1, 11, "c9c4b8", CONCRETE)
    club.panel(64.5, 5.8, 129, 5.2, WHITE, .02)
    panes(m, club, 6.6, 3.7, 30, 4, share=5)
    m.box(*at(445, -277.5), 11, 8, 126, 3, "b5b1a8", top=CONCRETE, bottom=False)
    front = split(ring((435.9, -213), (435.9, -342)), (9,))
    back = split(ring((457.6, -213), (457.6, -342)), (9,))
    tier(m, front, back, 12.5, 25.4, 20, BENCH, slab=1.3, face=WHITE, rail=1)
    if m.detail:
        for j in range(8):
            portal(m, 443.4, -224.5-j*15.2, 17, pi, w=2.3, depth=2.8, h=1.7)
    # Raking struts and the covered gallery over the Techwood Drive sidewalk.
    for j in range(13):
        y = -213.6-j*10.65
        m.beam((*at(451, y), 11), (*at(451, y), 20.1), .28, WHITE, 4)
        m.beam((*at(451, y), 11.4), (*at(457.2, y), 23.9), .21, WHITE, 4)
        if m.detail:
            m.beam((*at(451, y), 14), (*at(444.8, y), 16.6), .17, WHITE, 4)
    m.box(*at(455.6, -277.5), 10.9, 7.6, 129, .55, WHITE)
    x0, x1 = at(452, 0)[0], at(459.4, 0)[0]
    y0, y1 = at(0, -342)[1], at(0, -213)[1]
    m.quad((x0, y0, 17.9), (x1, y0, 17), (x1, y1, 17), (x0, y1, 17.9), "b4b8b6")
    m.quad((x0, y1, 17.6), (x1, y1, 16.7), (x1, y0, 16.7), (x0, y0, 17.6), "b9bab5")
    street = m.wall((x1, y0), (x1, y1))
    street.panel(64.5, 16.7, 129, .32, WHITE, 0)
    street.panel(64.5, 12.45, 129, .16, WHITE, 0)
    for j in range(25):
        if m.detail or j % 2 == 0:
            street.box(.25+j*(128.5/24), 11.4, .28, .28, 5.4, WHITE, -.2)
    if m.detail:
        for j in range(128):
            street.panel(.5+j, 11.4, .1, 1.1, WHITE, -.05)
    ground = m.wall(at(455.4, -342), at(455.4, -213))
    for j in range(24):
        s = 5.375*(j+.5)
        if j % 3 == 1:
            ground.panel(s, 2, 4.2, 8.4, BRICK, .1)
        else:
            ground.panel(s, 2, 4.2, 8.1, DARK, .1)
            if j % 5 == 0:
                ground.panel(s, 8, 3.2, 1.8, ROOM, .16)
        if m.detail:
            ground.panel(s, 7.3, 4.2, .5, PALE, .22)
            ground.box(j*5.375, 1, .85, .7, 9.9, WHITE, .3)
    for c in (-244, -286.7, -321.2):
        px, py = at(458.2, c)
        lamps(m, px, py, 29.9, 10.6, 2.6, (0, -1), 2, 10, 11)
        for s in (-1, 1):
            m.beam((px, py+s*3.4, 15), (px, py+s*3.4, 30.2), .24, WHITE, 4)
            m.beam((px+1.1, py+s*3.4, 19), (px+1.1, py+s*3.4, 30), .17, WHITE, 4)
        m.box(px+.6, py, 29.6, 2.2, 10.8, .18, STEEL)
        if m.detail:
            for k in range(3):
                z = 15.5+4.7*k
                m.beam((px, py-3.4, z), (px, py+3.4, z+4.7), .11, WHITE, 4)
                m.beam((px, py+3.4, z), (px, py-3.4, z+4.7), .11, WHITE, 4)


def north(m):
    # The 2018 survey continues east to x=428. Its last bays came out for the
    # athletic center, so stop at the step that the survey records at x=407.
    f = ring((326, -198), (331.5, -194), (341, -187.6), (407, -187.6))
    b = ring((300.6, -171.5), (311, -161.3), (335, -150.4), (407, -150.4))
    front, back = split(f, (1, 1, 6)), split(b, (1, 1, 6))
    tier(m, front, back, 18.2, 37, 25, SLATE, slab=1.3, face=metal("4c5763"), rail=1.2)

    def spot(i, t):
        return along(front[i], back[i], t)

    def under(t):
        return 16.9+18.8*t
    # Club and concourse block below the front half of the deck.
    plan = ring((329, -198.2), (341.2, -188), (406.7, -188), (406.7, -174.5), (337, -174.5), (322.5, -186))
    m.prism(plan, -.8, 11.9, "bcb9b1", CONCRETE)
    m.prism(plan, 11.9, 16.7, metal("596572"), cap="9b9c98")
    walls = m.walls(plan)
    for w, n, seed in ((walls[1], 18, 2), (walls[0], 3, 5)):
        panes(m, w, 12.4, 3.4, n, seed, share=4)
    for k, z in enumerate((2, 7.4, 12.6)):
        panes(m, walls[3], z, 3.3, 16, k+3, share=6)
        panes(m, walls[4], z, 3.3, 4, k+1, share=6)
    m.box(*at(352, -170.8), -.8, 11, 7.6, 22.5, BRICK, bottom=False, top=PALE)
    m.box(*at(395, -170.8), -.8, 11, 7.6, 22.5, BRICK, bottom=False, top=PALE)
    # Inclined legs, braces and ties holding up the back of the stand.
    for i in range(len(front)):
        z = (-1 if i else 2)
        foot, knee, crown = spot(i, .36), spot(i, .54), spot(i, .74)
        head = spot(i, .37)
        m.beam((*foot, z), (*crown, under(.74)), .42, STEEL, 4)
        m.beam((*knee, 15.2), (*spot(i, .49), under(.49)), .26, STEEL, 4)
        m.beam((*foot, 11.9), (*head, under(.37)), .32, STEEL, 4)
        if m.detail:
            m.beam((*foot, 15.2), (*knee, 15.2), .22, STEEL, 4)
            m.beam((*crown, under(.74)-.2), (*spot(i, .98), under(.98)-.2), .34, STEEL, 4)
            m.beam((*foot, under(.36)-.2), (*crown, under(.74)-.2), .34, STEEL, 4)
    if m.detail:
        for t in (.5, .74, .97):
            for i in range(len(front)-1):
                m.beam((*spot(i, t), under(t)-.15), (*spot(i+1, t), under(t)-.15), .2, STEEL, 4)
        for i in range(2, 8):
            p = along(front[i], front[i+1], .5)
            portal(m, p[0]+EAST, -178.6, 23.2, -pi/2, w=2.4, depth=3, h=1.7)
    # Camera shelter on the crest.
    m.box(*at(384.9, -153), 39.45, 9.6, 4.9, .25, WHITE)
    for x in (380.7, 389.1):
        for y in (-155, -151):
            m.beam((*at(x, y), 35), (*at(x, y), 39.5), .1, WHITE, 4)


def south(m):
    """Field house, terrace and scoreboard that close the south end."""
    terrace = ring((345, -353.7), (425.5, -353.7), (437, -358), (437, -378), (424, -384), (404, -387.5),
                   (388, -388.3), (368, -387), (352, -383), (341, -377), (341, -365))[::-1]
    m.prism(terrace, 1, 10.3, ashlar("c8c2b4"), PALE)
    screen = m.wall(at(424, -353.7), at(346, -353.7))
    screen.box(39, 5, 78, .35, 6.3, WHITE)
    for j in range(24 if m.detail else 0):
        screen.panel(2.5+j*3.17, 9.35, .8, .8, "46525c", .22)
    screen.panel(39, 6.6, 26, 1.5, "a9aca9", .22)
    shell = ring((350.2, -357.4), (347, -365.8), (342.6, -372.3), (354, -377.6), (368, -381.6), (388, -383.3),
                 (404, -382.2), (420, -378), (432, -372.2), (427, -365.8), (424.8, -357.4))
    m.prism(shell, 9.8, 18.15, ashlar("d5d1c6"), "c6c5bf")
    high = ring((350.2, -357.4), (347, -365.8), (427, -365.8), (424.8, -357.4))
    m.prism(high, 18.15, 22.1, ashlar("d5d1c6"), "cecdc8")
    m.prism(ring((350.6, -365.2), (423.4, -365.2), (423.4, -365.8), (350.6, -365.8))[::-1], 22.1, 22.8, WHITE)
    face = m.wall(at(424.8, -357.4), at(350.2, -357.4))
    for k, z in enumerate((11.1, 15, 18.9)):
        panes(m, face, z, 2.45, 24, 2+k, share=5)
        face.box(face.length/2, z+2.55, face.length+1.6, 1.5, 1.05 if k else .9, WHITE, .5)
    rear = m.walls(shell)
    for i in range(2, 8):
        for k, z in enumerate((11.2, 14.7)):
            panes(m, rear[i], z, 2.2, 5, i+3*k, share=6)
    m.box(*at(388, -368.4), 18.1, 12.4, 8, 11, "c9c5bb", top="b7b7b2", bottom=False)
    # Scoreboard, left blank, with its raised centre.
    m.box(*at(386.8, -358.3), 21.9, 25.6, 2.4, 8.5, "3d4853", top=STEEL)
    m.box(*at(387.2, -358), 30.4, 8.8, 1.4, 2.8, NAVY)
    board = m.wall(at(399.6, -357.1), at(374, -357.1))
    board.panel(12.8, 23.1, 16.4, 6.5, display("4a6f97"), .08)
    for s in (2.2, 23.4):
        board.panel(s, 23.1, 3.6, 6.5, NAVY, .08)
    board.panel(12.8, 15.6, 11, 5.6, NAVY, 1.35)
    # Concourse landing and ramp at North Avenue and Techwood Drive.
    m.box(*at(449.6, -356), 3, 8.4, 20, 10.8, ashlar("bdb6a8"), top=PALE, bottom=False)
    m.box(*at(451.9, -376.5), 3, 3.8, 21, 9.2, ashlar("bdb6a8"), top=PALE, bottom=False)
    gate = m.wall(at(453.8, -366), at(453.8, -346))
    gate.arch(13.8, 6, 4.4, 5.6, WHITE, .08, 10 if m.detail else 5)
    gate.arch(13.8, 6, 3.2, 4.6, "3d474d", .14, 10 if m.detail else 5)
    if m.detail:
        for j in range(4):
            gate.panel(gate.length/2, 7.6+j*1.5, gate.length, .3, PALE, .05)


def corners(m):
    for x, y, base, top, w in ((312.2, -189.9, 5, 45.5, 4.6), (432.9, -208.7, 2, 34, 4.8),
                               (439.4, -357.4, 2, 35.8, 4.8), (315.2, -364, 7, 44.2, 4.8)):
        px, py = at(x, y)
        m.column(px, py, base, .42, top-base-2.4, metal("b3b9bc"), 8 if m.detail else 5, .25)
        # Walk the crossbar with the pitch on its right.
        k = hypot(px, py)
        lamps(m, px, py, top-3.1, w, 3.1, (py/k, -px/k), 2, 5, 17)


def build(m):
    pitch(m)
    bowl(m)
    west(m)
    east(m)
    north(m)
    south(m)
    corners(m)
