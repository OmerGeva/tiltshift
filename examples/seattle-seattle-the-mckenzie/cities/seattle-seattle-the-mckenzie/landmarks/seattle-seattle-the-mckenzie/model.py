"""The McKenzie, an elliptical apartment tower at 8th Avenue and Blanchard Street."""
from math import cos, hypot, pi, sin, sqrt, tau
from art import clear_glass, glass, metal, warm, washed

# Local frame: tower centre, long axis on X, 8th Avenue on the negative Y side.
OUTLINE = [(-28.4, -13.1), (-22.6, -13.95), (-16.6, -14.05), (-9, -13.65), (-1.6, -15.6),
           (3.4, -16.05), (8.4, -16.65), (14.4, -16.9), (19.4, -16.65), (25.9, -15.7),
           (28.4, 14.75), (-25.9, 19.55)]
PLACE = dict(name="The McKenzie", at=[-122.3393086, 47.6176818], group="attraction",
             angle=-36.3, view=[0, 0, 58, 17.75, 58, 12], detail=70,
             replace=[OUTLINE],
             lot=dict(ground=[(-28.75, -14.1), (-16.6, -15.05), (-9, -14.8), (-1.6, -16.6),
                              (14.4, -17.9), (26.6, -16.7), (28.75, 15), (-26.2, 19.85)],
                      surface="plaza"))

A, B = 22.74, 14.83            # tower half axes
CX, CY, CA, CB = -.32, -.55, 18.67, 12.47  # crown screen
BASE, FLOOR, DECK, LEVELS = 6.2, 3.04, 121.7, 38
SLOT = (-9, -4)                # recessed balcony stack beside the blade
WHITE = metal("d9dfe0")
FLUTE = metal("cbd6d8")
GROOVE = metal("7c929c")
LINE = metal("3e5262")
SLAB = washed("cfd3d1")
ROOF = washed("b9bcb9")
DARK = glass("26323d")
VENT = metal("28323b")
BLUES = [glass("55789a"), glass("4b6d8e"), glass("6184a4")]
PODIUM = glass("405c70")
SHOP = glass("37444c")
BRONZE = metal("a07c50")
WARM = [warm("8a8375"), warm("7f8585"), warm("958a76")]


def ellipse(n, a=A, b=B, x=0, y=0):
    """Points at even spacing along the perimeter, so every glass bay matches."""
    fine = [(x+a*cos(tau*i/2880), y+b*sin(tau*i/2880)) for i in range(2881)]
    run = [0]
    for p, q in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(q[0]-p[0], q[1]-p[1]))
    out, j = [], 0
    for i in range(n):
        while run[j] < run[-1]*i/n:
            j += 1
        out.append(fine[j])
    return out


def occupied(i, k, share=11):
    return (i*i*37+k*k*53+i*k*29+i*17+k*71) % 101 < share


def front(x):
    return -B*sqrt(1-(x/A)**2)


def tower_ring():
    ring, put = [], False
    for p in ellipse(54):
        if p[1] < 0 and SLOT[0]-.6 < p[0] < SLOT[1]+.6:
            if not put:
                a, b = SLOT
                ring += [(a, front(a)), (a, -11.35), (b, -11.35), (b, front(b))]
                put = True
            continue
        ring.append(p)
    return ring


def tower(m):
    ring = tower_ring()
    m.cap(ring, DECK, ROOF)
    bay = 0
    for wall in m.walls(ring):
        mid = wall.xy(wall.length/2)
        in_slot = SLOT[0]-.01 <= mid[0] <= SLOT[1]+.01 and -14 < mid[1] < 0
        if in_slot:
            wall.panel(wall.length/2, BASE, wall.length, DECK-BASE, DARK, 0)
            continue
        i, bay = bay, bay+1
        s, w = wall.length/2, wall.length
        wall.panel(s, BASE, w, DECK-BASE, BLUES[(i*7+i//5) % 3], 0)
        strip = i % 3 == 1
        for k in range(2, LEVELS):
            z = BASE+k*FLOOR
            if m.detail:
                wall.panel(s, z-.09, w, .18, LINE, .05)
                if i % 9 == 2:
                    wall.panel(.55, z+2.2, 1.05, .5, VENT, .06)
            if occupied(i, k) and w > 1.4:
                wall.panel(s+(.45 if strip else 0), z+.2, w-(1.15 if strip else .3),
                           FLOOR-.45, WARM[(i+k) % 3], .04)
        if strip:                     # white fluted stripes, some stop below the top floors
            top = DECK if i % 2 else DECK-4*FLOOR
            wall.panel(.5, BASE, .95, top-BASE, FLUTE, .1)
            if m.detail:
                for t in (.34, .66):
                    wall.panel(t, BASE, .1, top-BASE, GROOVE, .14)
        if m.detail and i % 3 != 0 and w > 1.4:
            wall.panel(w-.03, BASE, .06, DECK-BASE, LINE, .06)
        # Corner loggias in the four highest storeys, at each end of the ellipse.
        if abs(mid[0]) > 21.2 and abs(mid[1]) < 5.5 and mid[1] < 0:
            for k in range(LEVELS-4, LEVELS):
                z = BASE+k*FLOOR
                wall.panel(s, z+.2, w, FLOOR-.4, DARK, .08)
                if m.detail:
                    wall.panel(s, z-.12, w, .32, SLAB, .12)
        if m.detail:                  # roof deck guard
            wall.panel(s, DECK, w, .95, clear_glass("a9cbd8"), 0)
    # Balconies, and the flush glazing that closes the slot at the podium levels.
    a, b = SLOT
    slot = m.wall((a+.1, front(a)+.12), (b, front(b)+.12))
    s = slot.length/2
    m.prism([(a, front(a)), (b, front(b)), (b, -11.3), (a, -11.3)], BASE-1, BASE+2*FLOOR,
            BLUES[1], SLAB)
    for k in range(3, LEVELS+1):
        z = BASE+k*FLOOR
        if m.detail:
            slot.box(s, z-.2, slot.length, 2.1, .26, SLAB, -1.05)
            slot.panel(s, z+.1, slot.length, .95, glass("6d8896"), -.02)
        else:
            slot.panel(s, z-.2, slot.length, .5, SLAB, -.1)
        if k < LEVELS and occupied(91, k, 24):
            m.wall((a, -11.35), (b, -11.35)).panel(3.4, z+.2, 2, 2.3, WARM[k % 3], .06)


def blade(m):
    """White fin from the pavement to a point above the crown."""
    x0, x1 = -9.32, -8.9
    side = [(-14.95, 0), (-14.95, 112), (-14.35, 126), (-13.72, 136.6), (-13.48, 136.6),
            (-13.05, 130.5), (-12.55, 124), (-12.4, 119), (-12.4, 0)]
    for (y, z), (v, w) in zip(side, side[1:]):
        m.quad((x0, y, z), (x0, v, w), (x1, v, w), (x1, y, z), WHITE)
    core = [0, 1, 7, 8], [1, 2, 6, 7], [2, 3, 4, 5], [2, 5, 6]
    for part in core:
        pts = [side[i] for i in part]
        for i in range(1, len(pts)-1):
            p, q, r = pts[0], pts[i], pts[i+1]
            m.tri((x0, *p), (x0, *r), (x0, *q), WHITE)
            m.tri((x1, *p), (x1, *q), (x1, *r), WHITE)


def crown(m):
    """Two half-turn metal screens. Each falls 3.4 m from its step to its tail."""
    drum = ellipse(36, 17.1, 10.9, CX, CY)
    for i, wall in enumerate(m.walls(drum)):
        wall.panel(wall.length/2, DECK, wall.length, 4, BLUES[1], 0)
        if occupied(i, 40, 26):
            wall.panel(wall.length/2, DECK+.3, wall.length-.25, 2.6, WARM[i % 3], .05)
    deck = ellipse(48, CA-.12, CB-.12, CX, CY)
    m.cap(deck, 126.1, ROOF)
    m.cap(deck[::-1], 125.7, metal("59636a"))
    steps = (-119, 54)
    n = 72 if m.detail else 24
    for h, start in enumerate(steps):
        sweep = (steps[1-h]-start) % 360
        for i in range(n):
            t0, t1 = i/n, (i+1)/n
            def at(t, out):
                a = (start+sweep*t)*pi/180
                return CX+(CA+out)*cos(a), CY+(CB+out)*sin(a)
            flute = m.detail
            p = at(t0, .16 if flute and i % 2 else -.1)
            q = at(t1, -.1 if flute and i % 2 else (.16 if flute else -.1))
            z0, z1 = 132.5-3.4*t0, 132.5-3.4*t1
            az = (start+sweep*(t0+t1)/2+180) % 360-180
            low = DECK+.05 if -34 < az < 8 else 125.4
            m.quad((*p, low), (*q, low), (*q, z1), (*p, z0), WHITE)
            u, v = at(t0, -.45), at(t1, -.45)
            m.quad((*v, 126.1), (*u, 126.1), (*u, z0), (*v, z1), FLUTE)
            m.quad((*p, z0), (*q, z1), (*v, z1), (*u, z0), WHITE)
            if low > DECK+1:
                m.quad((*u, low), (*v, low), (*q, low), (*p, low), FLUTE)
        a = start*pi/180              # return wall where the high end turns inward
        x, y = CX+(CA-.3)*cos(a), CY+(CB-.3)*sin(a)
        turn = 1 if y > 0 else -1
        m.box(x, y-turn*1.9, 126.1, .4, 3.8, 6.3, WHITE, bottom=False)
    # Elevator overrun and cooling plant inside the screen.
    m.prism(ellipse(20, 7.1, 4.9, -2, 1.1), 126.1, 134, metal("a7afb1"), metal("c6cac8"))
    for x, y, w, d, h in ((-11.7, -1.1, 2.3, 10.4, 2.9), (11, .9, 2.3, 10.6, 2.9),
                          (-6, 8, 4.2, 3, 3.7), (6.7, .2, 2.7, 6.4, 2.9), (1.2, -6.4, 4.2, 2.6, 2.7)):
        m.box(x, y, 126.1, w, d, h, metal("949da0"), top=metal("aeb4b4"), bottom=False)
        if m.detail and d > 6:
            for j in range(5):
                m.column(x, y+(j-2)*d/5.4, 126.1+h, .72, .22, VENT, 8)


def upper(m, wall, z, levels, seed, balconies=()):
    """Podium apartment wall with white edge bands, fluted stripes and loggias."""
    height = levels*FLOOR
    n = max(1, round(wall.length/2.2))
    step = wall.length/n
    for band in (z, z+height-.35):
        wall.panel(wall.length/2, band, wall.length, .75, WHITE, .08)
    for i in range(n):
        s = (i+.5)*step
        open_bay = i in balconies
        for k in range(levels):
            f = z+k*FLOOR
            if open_bay:
                wall.panel(s, f+.45, step-.2, FLOOR-.6, DARK, .06)
                if m.detail:
                    wall.panel(s, f+.05, step-.1, .42, SLAB, .12)
                    wall.panel(s, f+.5, step-.3, .8, glass("71909d"), .14)
            elif occupied(i+seed, k+3, 17):
                wall.panel(s+.3, f+.75, step-.95, FLOOR-1.15, WARM[(i+k) % 3], .05)
            if m.detail and k:
                wall.panel(s, f-.08, step, .16, LINE, .055)
        if not open_bay:
            wall.panel(s-step/2+.42, z+.7, .7, height-1, FLUTE, .07)
            if m.detail:
                wall.panel(s-step/2+.42, z+.7, .12, height-1, GROOVE, .1)


def podium(m):
    west = [(-28.4, -13.1), (-22.6, -13.95), (-16.6, -14.05), (-9.32, -13.65),
            (-9.32, -9.85), (-28.15, -9.85)]
    high = [(-28.15, -9.85), (-9, -9.85), (1.7, 10.6), (1.7, 17.12), (-25.9, 19.55)]
    mid = [(1.7, 8), (9.6, 8), (9.6, 16.42), (1.7, 17.12)]
    low = [(9.6, 5), (16.6, 5), (16.6, 15.8), (9.6, 16.42)]
    east = [(-2, -13), (-1.6, -15.6), (3.4, -16.05), (8.4, -16.65), (14.4, -16.9),
            (19.4, -16.65), (25.9, -15.7), (28.4, 14.75), (16.6, 15.8), (16.6, 5), (-2, 5)]
    # Street level glass sits behind the overhanging apartments on both streets.
    street = [(-27.6, -11.9), (-16.6, -12.8), (-9, -12.4), (-1.6, -14.2), (14.4, -15.4),
              (24.6, -14.3), (27, 14.85), (-25.9, 19.55)]
    m.prism(street, 0, BASE, SHOP, cap=False)
    for ring, levels in ((west, 4), (high, 5), (mid, 4), (low, 3), (east, 2)):
        m.prism(ring, BASE, BASE+levels*FLOOR+.35, PODIUM, ROOF, bottom=True)
    w, e = m.walls(west), m.walls(east)
    for j, balconies in ((0, (0,)), (1, (0,)), (2, ())):
        upper(m, w[j], BASE, 4, 5+j*9, balconies)
    for j, balconies in ((1, (0,)), (2, (1,)), (3, ()), (4, (0,)), (5, (2,)), (6, (4, 9))):
        upper(m, e[j], BASE, 2, 31+j*7, balconies)
    upper(m, e[7], BASE, 2, 90)
    upper(m, m.wall((9.6, 16.42), (1.7, 17.12)), BASE, 4, 71, (1,))
    upper(m, m.wall((16.6, 15.8), (9.6, 16.42)), BASE, 3, 77)
    upper(m, m.wall((1.7, 17.12), (-25.9, 19.55)), BASE, 5, 50, (3, 8))
    upper(m, m.wall((-25.9, 19.55), (-28.15, -9.85)), BASE, 5, 64)
    upper(m, w[5], BASE, 4, 23)
    # Set-back sixth level above the 8th Avenue terrace.
    m.wall((-28.15, -9.85), (-9.32, -9.85)).panel(9.4, BASE+5*FLOOR-.25, 18.8, .6, WHITE, .05)
    # Shopfronts: warm interiors in some bays and dark piers between them.
    shops = m.walls(street)
    for j in (0, 1, 3, 4, 5, 6):
        wall = shops[j]
        n = max(1, round(wall.length/3.6))
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            if j < 6 and (i*3+j) % 5 < 2:
                wall.panel(s, .5, step-.5, 3.1, warm("a89471"), .05)
            if m.detail:
                wall.panel(s, 4.1, step-.3, 1.9, metal("59656b"), .05)
                wall.box(s-step/2+.2, 0, .4, .5, BASE, metal("697378"), .1)
    # Glass street canopies on white fanned arms.
    for a, b in (((-27.4, -11.9), (-10.5, -12.6)), ((7, -14.85), (24.4, -14.3)),
                 ((24.7, -13.4), (26.6, 11))):
        wall = m.wall(a, b)
        s = wall.length/2
        m.quad(wall.pt(0, 4, 0), wall.pt(0, 4.3, 2.2), wall.pt(2*s, 4.3, 2.2), wall.pt(2*s, 4, 0),
               glass("8ba5ae"))
        m.quad(wall.pt(0, 4, 0), wall.pt(2*s, 4, 0), wall.pt(2*s, 4.3, 2.2), wall.pt(0, 4.3, 2.2),
               glass("8ba5ae"))
        if m.detail:
            n = round(2*s/2.4)
            for i in range(n):
                t = (i+.5)*2*s/n
                m.beam(wall.pt(t, 3.75, 0), wall.pt(t, 4.25, 2.4), .09, WHITE, 4)
    # Bronze wing over the lobby.
    root = [(-8.8, -12.5, 5.1), (4.8, -14.7, 5.1)]
    tip = [(-8.8, -16.6, 5.55), (4.8, -18.1, 5.55)]
    for dz, flip in ((0, True), (.32, False)):
        q = [tip[0], tip[1], root[1], root[0]]
        q = [(x, y, z+(dz if y > -15 else dz*.3)) for x, y, z in q]
        m.quad(*(q[::-1] if flip else q), BRONZE)
    lobby = shops[2]
    lobby.panel(lobby.length/2, .3, lobby.length-.8, 4.1, warm("c9a56a"), .06)
    m.light(-3, -15.6, 3.2, 6, "ffc987")
    # Blank sign cabinet on the Blanchard Street corner. No lettering or logo.
    m.box(24.6, -14.9, BASE+2*FLOOR+.3, 2.3, .6, 2.5, metal("2b2d30"), .1)


def build(m):
    podium(m)
    tower(m)
    crown(m)
    blade(m)
