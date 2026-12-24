"""Harvard Stadium, the 1903 concrete horseshoe on Soldiers Field.

Local +X runs along the gridiron to the open northeast end. +Y points at the
press box side. Every ring is offset from one centre line, two straights
joined by a true semicircle, so a radius r reads directly as a distance.
"""
from math import sin, cos, pi, radians, hypot
import numpy as np
import mapbox_earcut as earcut
from art import glass, metal, lit, turf, washed, warm

BEND = -47          # centre of the semicircle
OUT, IN = 64.8, 35.1
END = 58.1          # the arcade stops at the pavilions
STANDS = 64.5       # the seating runs a little further
PAVILION = (58.1, 69.9, 56.1, 69.0)

CONCRETE = "cdbfa5"
PALE = "ddd1b9"
BENCH = "c2b8a4"
TREAD = "a59b8a"
SHADE = "8d8271"
VOID = "39352f"
ROOF = "d3d8d6"
STEEL = metal("aab4b8")
TURF = turf("4f9a50")
WHITE = washed("f6f3e6")
YELLOW = "f7d23a"
LAMP = lit("fff0cf")
FIELD = .25


def ground(r, end, n=36):
    """The horseshoe outline at one offset, counterclockwise."""
    return ([(end, r)] + [(BEND+r*cos(pi/2+pi*i/n), r*sin(pi/2+pi*i/n)) for i in range(n+1)]
            + [(end, -r)])


OUTLINE = ([(69.9, 69), (58.1, 69), (58.1, 64.9)] + ground(64.9, 58.1, 30)[1:-1]
           + [(58.1, -64.9), (58.1, -69), (69.9, -69)])

PLACE = dict(name="Harvard Stadium", group="sport", at=[-71.12674056, 42.36671591],
             angle=54.145, view=[-16, 0, 6, 17.35, 54, 22], detail=120, order=40,
             anchor=[-20, 0, 26], replace=[OUTLINE], clear=[OUTLINE], area=OUTLINE)


def straight(x, side):
    """Position and outward direction on either long side."""
    return x, 0, 0, side


def bend(a):
    return BEND, 0, cos(a), sin(a)


def path(end, bays, arcs):
    """Stations from the press box side, round the bend and back."""
    s = [straight(end+(BEND-end)*i/bays, 1) for i in range(bays)]
    s += [bend(pi/2+pi*i/arcs) for i in range(arcs+1)]
    return s + [straight(BEND+(end-BEND)*i/bays, -1) for i in range(1, bays+1)]


def at(s, r, z):
    return s[0]+r*s[2], s[1]+r*s[3], z


def sweep(m, stations, profile, paint):
    """Draw a section outside first, then up, over and down towards the field."""
    for (r, z), (q, t) in zip(profile, profile[1:]):
        for a, b in zip(stations, stations[1:]):
            m.quad(at(a, r, z), at(b, r, z), at(b, q, t), at(a, q, t), paint)


def pierced(m, wall, centre, half, sill, spring, top, paint):
    """One bay of masonry with a real round-headed opening and its reveal."""
    n = 6
    arch = ([(centre-half, sill)] +
            [(centre-half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)] +
            [(centre+half, sill)])
    ring = [(0, sill)] + arch + [(wall.length, sill), (wall.length, top), (0, top)]
    ids = earcut.triangulate_float64(np.array(ring), np.array([len(ring)], dtype=np.uint32))
    for i, j, k in ids.reshape(-1, 3):
        p, q, r = ring[i], ring[j], ring[k]
        if (q[0]-p[0])*(r[1]-p[1]) < (r[0]-p[0])*(q[1]-p[1]):
            q, r = r, q
        m.tri(wall.pt(*p), wall.pt(*q), wall.pt(*r), paint)
    for p, q in zip(arch, arch[1:]):
        m.quad(wall.pt(*p), wall.pt(*q), wall.pt(*q, -.8), wall.pt(*p, -.8), SHADE)


def arcade(m):
    near = path(END, 21, 45)       # 21 bays each side, three per 12 degrees
    coarse = path(END, 1, 15)
    line = near if m.detail else coarse
    if m.detail:
        sweep(m, near, [(OUT-.8, -.6), (OUT-.8, 13.6)], VOID)
        sweep(m, near, [(OUT, 5.7), (OUT, 7.8)], CONCRETE)
        sweep(m, near, [(OUT, 13.6), (OUT, 20.1)], CONCRETE)
        # Belt courses, then the deep cornice under the 1910 parapet.
        for z, out, h in ((6.7, .28, .55), (14.35, .22, .4)):
            sweep(m, near, [(OUT, z-.1), (OUT+out, z), (OUT+out, z+h), (OUT, z+h+.05)], PALE)
        sweep(m, near, [(OUT, 19.7), (OUT+.65, 20.2), (OUT+.65, 20.75), (OUT, 20.85),
                        (OUT, 21.76)], PALE)
    else:
        sweep(m, coarse, [(OUT, -.6), (OUT, 20)], CONCRETE)
        sweep(m, coarse, [(OUT, 20), (OUT+.65, 20.2), (OUT+.65, 20.75), (OUT, 20.85),
                          (OUT, 21.76)], PALE)
    for i, (a, b) in enumerate(zip(near, near[1:])):
        w = m.wall(at(a, OUT, 0)[:2], at(b, OUT, 0)[:2])
        c = w.length/2
        half = min(1.55, w.length*.34)
        if m.detail:
            pierced(m, w, c, half, -.6, 3.65, 5.7, CONCRETE)
            pierced(m, w, c, half, 7.8, 11.3, 13.6, CONCRETE)
        else:
            for z, h in ((-.6, 5.8), (7.8, 5.05)):
                w.arch(c, z, half*2, h, VOID, .12, 4)
        if i % 2:
            w.panel(c, 16.4, 1.35, 1.45, VOID, .06)
            if m.detail:
                w.box(c, 16.1, 1.75, .2, .28, PALE, .1)
        if i % 6 == 3:
            # Corridor lamps behind a few of the entrance arches.
            w.panel(c, 3.2, .5, .5, warm("d9a35c"), -.74 if m.detail else .16)
            m.light(*w.pt(c, 3.4, .6), 7, "ffb768")
    # Roof of the promenade, with the raised lip and the back of the arcade.
    sweep(m, line, [(OUT, 21.76), (OUT-.6, 21.76), (OUT-.6, 20.56), (56.9, 20.74)], ROOF)


def seating(m):
    line = path(STANDS, 1, 30 if m.detail else 15)
    # Front wall and coping around the field.
    sweep(m, line, [(IN+.5, 1.62), (IN+.5, 2.46), (IN, 2.46), (IN, -.4)], PALE)
    lower, knee, top = (IN+.5, 1.62), (41.6, 5.03), (56.9, 14.03)

    def height(r):
        return float(np.interp(r, *zip(lower, knee, top)))
    if m.detail:
        rows = 24
        for i in range(rows):
            r, q = (top[0]+(lower[0]-top[0])*(i+k)/rows for k in (0, 1))
            z, t = height(r), height(q)
            sweep(m, line, [(r, z), (q, z)], BENCH if i % 2 else "cbc1ad")
            sweep(m, line, [(q, z), (q, t)], TREAD)
    else:
        sweep(m, line, [top, knee, lower], "b6ab98")

    # Aisles and stair openings follow the surveyed 10.05 m and 12 degree rhythm.
    aisles = [straight(BEND+10.05*k, side) for side in (1, -1) for k in range(12)]
    aisles += [bend(pi+radians(6+12*k)*side) for side in (1, -1) for k in range(7)]
    for s in aisles:
        dx, dy = -s[3], s[2]

        def pt(u, r, z):
            x, y, z = at(s, r, z)
            return x+u*dx, y+u*dy, z

        def slope(u, v, r, q, up, paint):
            m.quad(pt(u, r, height(r)+up), pt(v, r, height(r)+up),
                   pt(v, q, height(q)+up), pt(u, q, height(q)+up), paint)
        up = .6 if m.detail else .1
        slope(-.95, .95, 43.9, 41.3, up, VOID)
        if not m.detail:
            continue
        slope(-.5, .5, 56.6, 44.3, .36, "94897a")
        # Low concrete cheeks shelter each opening on three sides.
        for u in (-1.1, 1.1):
            for v in (u-.14, u+.14):
                p = [pt(v, 44.1, height(44.1)-.2), pt(v, 40.9, height(40.9)-.3),
                     pt(v, 40.9, height(41.3)+1.05), pt(v, 44.1, height(44.1)+.55)]
                m.quad(*(p if v > u else p[::-1]), PALE)
            m.quad(pt(u-.14, 44.1, height(44.1)+.55), pt(u+.14, 44.1, height(44.1)+.55),
                   pt(u+.14, 40.9, height(41.3)+1.05), pt(u-.14, 40.9, height(41.3)+1.05), PALE)
        m.quad(pt(-1.24, 40.9, height(41.3)+1.05), pt(1.24, 40.9, height(41.3)+1.05),
               pt(1.24, 40.9, height(40.9)-.3), pt(-1.24, 40.9, height(40.9)-.3), PALE)

    # Exposed ends of both stands beside the open end.
    for side in (1, -1):
        pts = [(IN, -.4), (56.1, -.4), (56.1, height(56.1)), knee, (IN+.5, 1.62)]
        for i in range(1, len(pts)-1):
            tri = [(STANDS, side*r, z) for r, z in (pts[0], pts[i], pts[i+1])]
            m.tri(*(tri if side > 0 else tri[::-1]), CONCRETE)
        tri = [(STANDS, side*r, z) for r, z in ((IN, -.4), (IN+.5, 1.62), (IN+.5, 2.46), (IN, 2.46))]
        m.quad(*(tri if side > 0 else tri[::-1]), PALE)
    # Players' gate on the axis of the bend.
    m.quad((BEND-IN+.06, -1.7, FIELD), (BEND-IN+.06, 1.7, FIELD),
           (BEND-IN+.06, 1.7, 2.1), (BEND-IN+.06, -1.7, 2.1), VOID)


def colonnade(m):
    line = path(END, 21, 45) if m.detail else path(END, 1, 15)
    # The covered rear deck and inner face of the arcade wall.
    sweep(m, line, [(OUT-.6, 14.03), (56.9, 14.03)], TREAD)
    sweep(m, line, [(OUT-.6, 20.5), (OUT-.6, 14.03)], SHADE)
    # Beam, ceiling and the coping that carries the rail.
    sweep(m, line, [(56.9, 20.74), (56.6, 20.74), (56.6, 19.35), (57.9, 19.35),
                    (57.9, 20.2), (OUT-.6, 20.2)], PALE if m.detail else CONCRETE)
    for s in path(END, 21, 45)[1:-1]:
        x, y, _ = at(s, 57.25, 0)
        if m.detail:
            m.column(x, y, 14.03, .36, 4.95, PALE, 8, .29, cap=False)
            m.column(x, y, 18.98, .34, .37, CONCRETE, 8, .5, cap=False)
        else:
            m.column(x, y, 14.03, .36, 5.32, PALE, 4, cap=False)
    # Seat rows continue under the roof.
    if m.detail:
        for r in (59.4, 61.4):
            sweep(m, line, [(r+1, 14.03+.62*(r-58)/2), (r, 14.03+.62*(r-58)/2), (r, 14.03)], BENCH)

    # 116 floodlights share the railing above the colonnade.
    rail = path(END, 1, 30 if m.detail else 15)
    straight_part = END-BEND
    length = 2*straight_part+pi*56.9
    for i in range(116):
        d = length*(i+.5)/116
        if d < straight_part:
            s = straight(END-d, 1)
        elif d > length-straight_part:
            s = straight(END-(length-d), -1)
        else:
            s = bend(pi/2+(d-straight_part)/56.9)
        dx, dy = -s[3], s[2]

        def pt(u, r, z):
            x, y, z = at(s, r, z)
            return x+u*dx, y+u*dy, z
        m.quad(pt(-.42, 56.72, 22.1), pt(.42, 56.72, 22.1),
               pt(.42, 56.94, 21.5), pt(-.42, 56.94, 21.5), LAMP)
        if m.detail:
            m.quad(pt(.42, 56.76, 22.12), pt(-.42, 56.76, 22.12),
                   pt(-.42, 57.2, 21.75), pt(.42, 57.2, 21.75), STEEL)
            m.quad(pt(.42, 57.2, 21.75), pt(-.42, 57.2, 21.75),
                   pt(-.42, 56.98, 21.48), pt(.42, 56.98, 21.48), STEEL)
            m.wire(pt(0, 57.1, 20.74), pt(0, 57.1, 21.8), .05, "889296")
    if m.detail:
        for a, b in zip(rail, rail[1:]):
            for z in (21.2, 21.67):
                m.wire(at(a, 57.1, z), at(b, 57.1, z), .04, "889296")


def pavilions(m):
    x0, x1, r0, r1 = PAVILION
    x, w = (x0+x1)/2, x1-x0
    for side in (1, -1):
        y, d = side*(r0+r1)/2, r1-r0
        m.box(x, y, -.6, w, d, 20.7, CONCRETE, top=False, bottom=False)
        m.box(x, y, 20.1, w+1.1, d+1.1, .65, PALE)
        for px, py, sx, sy in ((x, y+d/2-.25, w, .5), (x, y-d/2+.25, w, .5),
                               (x0+.25, y, .5, d-1), (x1-.25, y, .5, d-1)):
            m.box(px, py, 20.75, sx, sy, 1.0, PALE, bottom=False)
        m.box(x, y, 20.7, w-1, d-1, .12, ROOF, bottom=False)
        walls = [m.wall((x1, side*r0), (x1, side*r1)), m.wall((x1, side*r1), (x0, side*r1))]
        if side < 0:
            walls = [m.wall((x1, side*r1), (x1, side*r0)), m.wall((x0, side*r1), (x1, side*r1))]
        for wall in walls:
            if m.detail:
                for z, h in ((6.7, .55), (14.35, .4)):
                    wall.box(wall.length/2, z, wall.length+.4, .4, h, PALE)
                for s in (.65, wall.length-.65):
                    wall.box(s, -.6, 1.3, .36, 20.7, PALE, .1, top=False)
            for s in (wall.length*.33, wall.length*.67):
                wall.arch(s, -.6, 2.5, 5.8, VOID, .08, 7 if m.detail else 4)
                wall.arch(s, 7.8, 2.5, 5, VOID, .08, 7 if m.detail else 4)
                wall.panel(s, 16.4, 1.35, 1.45, VOID, .06)
        m.column(x, side*61.8, 20.8, .13, 10.5, WHITE, 6, .06)
    # A small rooftop hut stands on the press box side.
    m.box(60.9, 66.5, 20.82, 4.3, 3.5, 2.28, CONCRETE, top=ROOF, bottom=False)


def press_box(m):
    x0, x1, front, back = -15, 25.3, 58.2, 62.3
    z, top = 20.62, 24.98
    x, w, y, d = (x0+x1)/2, x1-x0, (front+back)/2, back-front
    m.box(x, y, z, w, d, top-.3-z, "d9dedd", top=False, bottom=False)
    m.box(x, y-.25, top-.3, w+.7, d+.9, .3, "e6e9e6", top="4b5154")
    face = m.wall((x0, front), (x1, front))
    face.panel(w/2, z+1.15, w-.7, 2.75, glass("41565f"), .05)
    n = 20
    for i in range(n):
        # A few broadcast booths stay lit, the same ones at both scales.
        if i in (3, 4, 9, 14):
            face.panel(.35+(w-.7)*(i+.5)/n, z+1.3, 1.6, 1.25, warm("8a7452"), .09)
        if m.detail and i:
            face.panel(.35+(w-.7)*i/n, z+1.15, .12, 2.75, "eceeea", .12)
    if m.detail:
        face.panel(w/2, z+2.62, w-.7, .1, "eceeea", .13)
        rear = m.wall((x1, back), (x0, back))
        rear.row(8, z+1.6, .9, 1.5, glass("536771"), 1.5)
    for hx, hw, hy, hd, h in ((-20, 2.8, 58.8, 2.3, 2.5), (32, 6.3, 58.5, 2.1, 2.9)):
        m.box(hx, hy, z, hw, hd, h, "c9cecb", top="b4bbba", bottom=False)


def field(m):
    line = ground(IN, 69.4, 30 if m.detail else 15)
    m.cap(line, FIELD, TURF)
    z, y = FIELD+.05, 24.38
    first, last = -56.4, 53.33

    def bar(x, v, w, d, up=0):
        a, b = x-w/2, x+w/2
        m.quad((a, v-d/2, z+up), (b, v-d/2, z+up), (b, v+d/2, z+up), (a, v+d/2, z+up), WHITE)
    for side in (1, -1):
        bar((first+last)/2, side*(y+.1), last-first, .28)
        # The solid team-area border runs from one 25-yard line to the other.
        bar((first+last)/2, side*(y+1.15), 45.72, 1.7)
    for i in range(25):
        if i in (1, 23):
            continue
        x = first+i*4.572
        bar(x, 0, .3 if i in (0, 2, 22, 24) else .2, 2*y, .02)
    if m.detail:
        for i in range(1, 100):
            if i % 5:
                for v in (-6.1, 6.1):
                    bar(first+9.144+i*.9144, v, .13, .62)
    # Survey returns fix both crossbars 3.05 m above the turf.
    for x, foot in ((first, -58.4), (last, 55.2)):
        n = 6 if m.detail else 4
        m.beam((foot, 0, 0), (foot, 0, 2.9), .13, YELLOW, n)
        m.beam((foot, 0, 2.8), (x, 0, 3.3), .11, YELLOW, n)
        m.beam((x, -2.82, 3.3), (x, 2.82, 3.3), .09, YELLOW, n)
        for v in (-2.82, 2.82):
            m.beam((x, v, 3.3), (x, v, 13.6), .08, YELLOW, n)
    # Low iron fence and hedge close the horseshoe before the next building.
    m.box(70.2, 0, -.2, .8, 66, 1.1, "4f7446", bottom=False)
    if m.detail:
        for v in np.linspace(-34, 34, 18):
            m.box(69.4, float(v), 0, .1, .1, 2.0, "343a39", bottom=False)
        for h in (.5, 1.85):
            m.wire((69.4, -35, h), (69.4, 35, h), .04, "343a39")


def build(m):
    field(m)
    seating(m)
    arcade(m)
    colonnade(m)
    pavilions(m)
    press_box(m)
    # The surveyed centre flagpole rises to 37.4 m on the curved promenade.
    m.column(BEND-57.6, 0, 20.74, .18, 16.65, WHITE, 6, .06)
    m.box(BEND-57.9, 0, 20.7, 1.4, 2.2, 1.1, CONCRETE, bottom=False)
    # Broad pools suggest the floodlit turf without a visible bulb.
    for x in (-62, -35, -8, 19, 46):
        for v in (-15, 15):
            m.light(x, v, 1.2, 18, "35322a")
