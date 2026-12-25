"""Ames Building, 1 Court Street. Granite base, sandstone shaft, arcaded crown."""
from math import cos, sin, pi, hypot
from art import ashlar, brick, glass, warm, metal

# Wall corners, set 1.6 m inside the surveyed cornice on the two street fronts.
SW, SE, NE, NW = (-16.07, -5.72), (12.31, -13.25), (13.19, 10.21), (-13.17, 13.67)
# The setback roof screen and its machinery, from the survey roof planes.
SCREEN = [(-14.49, -2.03), (8.35, -8.35), (9.35, 10.05), (2.47, 10.53), (-12.25, 13.05)]
COURT = [(-9.6, 12.95), (-9.95, 7.6), (-5.05, 7), (-4.55, 12.3)]

PLACE = dict(name="Ames Building", group="building", at=[-71.0580083, 42.3590219], angle=0,
             view=[0, -3, 29, 18.55, 57, -48], detail=60,
             replace=[[(-9, -5), (9, -9), (10, 7), (-9, 9)]])

GRANITE, STONE = ashlar("d6cabd"), ashlar("d2c1a5")
TRIM, CARVED, SHADE = "dccdb3", "b3a086", "857763"
BASE_TRIM, RED = "c8bbad", "99695a"
BRICK = brick("b3a593")
FRAME = "4d5650"
DARK, LIT = glass("4f5d5c"), warm("5d6257")
MEMBRANE, LOUVRE, UNIT = "4a4f55", "596066", "b4b9b8"


def outline(d):
    """The wall plan with street fronts moved out by d. Courses return
    about four metres along the exposed end of the west wall."""
    def shift(a, b, e):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/n, (b[1]-a[1])/n
        return (a[0]+v*e, a[1]-u*e), (u, v)

    def meet(p, q):
        (x, y), (u, v) = p
        (a, b), (c, e) = q
        t = ((a-x)*e-(b-y)*c)/(u*e-v*c)
        return x+t*u, y+t*v
    s, e, n, w = shift(SW, SE, d), shift(SE, NE, d), shift(NE, NW, 0), shift(NW, SW, 0)
    if d <= 0:
        return [meet(w, s), meet(s, e), meet(e, n), NW]
    # Hidden edges stop just inside the plain walls to avoid shared faces.
    n, w = shift(NE, NW, -.08), shift(NW, SW, -.08)
    r = shift(NW, SW, min(d*.8, 1.2))
    along = r[1]
    corner = meet(r, s)
    back = corner[0]-along[0]*4.3, corner[1]-along[1]*4.3
    flush = meet(w, (back, s[1]))
    return [corner, meet(s, e), meet(e, n), meet(n, w), flush, back]


def course(m, z, h, d, paint, flare=None):
    ring = outline(d)
    m.prism(ring, z, z+h, paint, roof=outline(flare) if flare else None, bottom=True)


def occupied(front, floor, bay):
    return (floor*7+bay*5+front*3+floor*bay) % 11 < 2


def pierced(w, s0, s1, z0, z1, holes, paint, out=0, deep=.45):
    """A wall band with real openings: (centre, width, sill, head, arched, pane)."""
    m, x = w.model, s0
    q = lambda a, b, c, d, p=paint: m.quad(w.pt(a, b, out), w.pt(c, b, out), w.pt(c, d, out), w.pt(a, d, out), p)
    if not m.detail:
        q(s0, z0, s1, z1)
    for s, wd, sill, head, arched, pane in holes:
        a, b, r = s-wd/2, s+wd/2, wd/2
        back = out-deep if m.detail else out+.06
        spring = head-r if arched else head
        n = (8 if wd > 2 else 6) if m.detail else (6 if wd > 2 else 3)
        curve = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)] if arched else [(a, head), (b, head)]
        if arched:
            if wd > 2 or m.detail:
                m.quad(w.pt(a, sill, back), w.pt(b, sill, back), w.pt(b, spring, back), w.pt(a, spring, back), pane)
                for (u, z), (v, y) in zip(curve[1:-1], curve[2:]):
                    m.tri(w.pt(a, spring, back), w.pt(v, y, back), w.pt(u, z, back), pane)
            else:
                m.quad(w.pt(a, sill, back), w.pt(b, sill, back), w.pt(b, head-r*.4, back), w.pt(a, head-r*.4, back), pane)
        else:
            w.panel(s, sill, wd, head-sill, pane, back)
        if not m.detail:
            continue
        if a > x+.01:
            q(x, z0, a, z1)
        if sill > z0:
            q(a, z0, b, sill)
        for (u, z), (v, y) in zip(curve, curve[1:]):
            m.quad(w.pt(u, z, out), w.pt(v, y, out), w.pt(v, z1, out), w.pt(u, z1, out), paint)
            m.quad(w.pt(u, z, back), w.pt(v, y, back), w.pt(v, y, out), w.pt(u, z, out), paint)
        m.quad(w.pt(a, sill, out), w.pt(b, sill, out), w.pt(b, sill, back), w.pt(a, sill, back), paint)
        m.quad(w.pt(a, sill, out), w.pt(a, sill, back), w.pt(a, spring, back), w.pt(a, spring, out), paint)
        m.quad(w.pt(b, sill, back), w.pt(b, sill, out), w.pt(b, spring, out), w.pt(b, spring, back), paint)
        x = b
    if m.detail and s1 > x+.01:
        q(x, z0, s1, z1)


def hood(w, s, z, r, wide, paint, out, n=10, lift=.12):
    """Raised archivolt around a round opening."""
    def at(i, k, o):
        return w.pt(s-k*cos(pi*i/n), z+k*sin(pi*i/n), o)
    for i in range(n):
        w.model.quad(at(i+1, r, out+lift), at(i, r, out+lift), at(i, r+wide, out+lift), at(i+1, r+wide, out+lift), paint)
        if w.model.detail and lift > .1:
            w.model.quad(at(i+1, r+wide, out+lift), at(i, r+wide, out+lift), at(i, r+wide, out), at(i+1, r+wide, out), paint)


def shaft(m, w, s, z, h, r, out, paint=TRIM, n=5):
    m.column(*w.xy(s, out), z, r, h, paint, n, cap=False)


def front(m, w, f):
    L = w.length
    bays = 3 if f else 4
    pitch = 4.84
    pier = (L-bays*pitch)/2
    centres = [pier+(i+.5)*pitch for i in range(bays)]
    pane = lambda floor, bay: LIT if occupied(f, floor, bay) else DARK

    # Street level: broad shopfronts, with a recessed door on Court Street.
    big = [L*.21, L*.5, L*.79] if not f else [L*.195, L*.5, L*.805]
    size = 4.6 if not f else 4.2
    shops = [(s, size+.7, .75, 3.95, False, LIT if i != 1 or f else DARK) for i, s in enumerate(big)]
    pierced(w, 0, L, -1.6, 5, shops, GRANITE, 0, .6)
    # The great second and third floor arches.
    holes = [(s, size, 5.75 if i != 1 or f else 9.15, 12.35, True, LIT if i == 2-f else DARK) for i, s in enumerate(big)]
    pierced(w, 0, L, 5, 13.35, holes, GRANITE, 0, .85)
    for i, s in enumerate(big):
        door = i == 1 and not f
        spring = 12.35-size/2
        hood(w, s, spring, size/2, 1.0, BASE_TRIM, 0, 12 if m.detail else 6)
        if m.detail:
            hood(w, s, spring, size/2+1.0, .3, CARVED, 0, 12, .2)
            for sign in (-1, 1):
                w.box(s+sign*(size/2+.62), spring-.45, 1.4, .5, .45, CARVED, .1)
                if not door:
                    for j in range(2):
                        shaft(m, w, s+sign*(size/2+.32+j*.5), 5.4, spring-5.85, .2, .1, BASE_TRIM)
            w.box(s, spring-.14, size, .2, .24, FRAME, -.75)
            if not door:
                w.box(s, 5.75, .16, .16, 6, FRAME, -.76)
            w.box(s, .75, .14, .15, 3.2, FRAME, -.51)
        if door:
            # The smaller entrance arch sits below its carved spandrel.
            r = 1.95
            w.panel(s, 5, size+.1, 4.2, CARVED, .1)
            n = 10 if m.detail else 5
            curve = [(s-r*cos(pi*k/n), 5.6+r*sin(pi*k/n)) for k in range(n+1)]
            w.panel(s, 5, 2*r, .6, DARK, .16)
            for a, b in zip(curve, curve[1:]):
                m.tri(w.pt(s, 5.6, .16), w.pt(*b, .16), w.pt(*a, .16), DARK)
            hood(w, s, 5.6, r, .32, BASE_TRIM, .1, n, .14)
            w.box(s, 4.15, 5.7, 1.7, .16, metal("8e9c9b"), .95)
    # Fourth floor arcade, nine openings south and eight east.
    n = 8 if f else 9
    step = (L-2.3)/n
    pierced(w, 0, L, 13.35, 17.2,
            [(1.15+(i+.5)*step, 1.4, 13.75, 16.2, True, pane(4, i)) for i in range(n)], GRANITE, 0, .5)
    for i in range(n):
        s = 1.15+(i+.5)*step
        if m.detail:
            hood(w, s, 15.5, .74, .56, CARVED, 0, 6, .09)
    w.box(L/2, 13.42, L-1.5, .3, .25, BASE_TRIM, .1)

    # Corner piers run through eight floors, one window on each floor.
    floors = [18.15+i*3.58 for i in range(4)]+[32.95]+[38.05+i*3.17 for i in range(3)]
    for side, a in enumerate((0, L-pier)):
        for k, z in enumerate(floors):
            top = floors[k+1] if k < 7 else 49.25
            lo = floors[k] if k else 17.9
            tall = 2.55 if k < 4 else 2.65 if k == 4 else 2.15
            pierced(w, a, a+pier, lo, top,
                    [(a+pier/2, 1.34, z+.55, z+.55+tall, k == 4, pane(k+5, side*7))], STONE)
    # Broad inner bays, paired windows below the ninth floor arches.
    back = -.5
    for i, s in enumerate(centres):
        a, b = s-pitch/2, s+pitch/2
        for k in range(4):
            z = floors[k]
            pierced(w, a, b, z if k else 17.9, floors[k+1],
                    [(s, 3.3, z+.5, z+3.08, False, DARK)], STONE, back, .3)
            for j, d in enumerate((-.86, .86)):
                if occupied(f, k+5, i*2+j):
                    w.panel(s+d, z+.56, 1.4, 2.46, LIT, back-.24 if m.detail else back+.1)
            if m.detail:
                shaft(m, w, s, z+.5, 2.58, .15, back+.04)
                w.panel(s, z+1.8, 3.2, .1, FRAME, back-.2)
                w.box(s, z+.3, 3.5, .26, .2, CARVED, back+.1)
            else:
                w.panel(s, z+.5, .3, 2.58, STONE, back+.12)
        # A round window head crowns every inner bay.
        r = 1.7
        pierced(w, a, b, floors[4], 38.05, [(s, 2*r, 33.45, 35.75, True, pane(9, i))], STONE, back, .4)
        hood(w, s, 34.05, r, .64, TRIM, back, 10 if m.detail else 6, .4)
        if m.detail:
            w.box(s, 33.45, .13, .14, 2.2, FRAME, back-.32)
            w.box(s, 33.0, 3.5, .3, .34, CARVED, back+.1)
        # Triple windows, their red mosaic bands and clustered shafts.
        for k in range(3):
            z = floors[5+k]
            top = floors[6+k] if k < 2 else 47.6
            pierced(w, a, b, z, top, [(s, 3.55, z+.55, z+2.6, False, DARK)], STONE, back, .3)
            for j in range(3):
                if occupied(f, k+10, i*3+j):
                    w.panel(s+(j-1)*1.2, z+.6, 1, 1.95, LIT, back-.24 if m.detail else back+.1)
            if m.detail:
                for d in (-.6, .6):
                    shaft(m, w, s+d, z+.55, 2.05, .12, back+.03)
                w.panel(s, z+1.6, 3.5, .08, FRAME, back-.2)
            if k:
                w.panel(s, z+.02, 3.6, .4, RED, back+.05)
    for i in range(bays+1):
        s = pier+i*pitch
        end = i in (0, bays)
        side = .3 if i == 0 else -.3 if end else 0
        wd = .6 if end else 1.3
        w.box(s+side, 17.9, wd, .5, 15.45, STONE, back+.2, top=TRIM)
        w.box(s+side, 33.3, wd+.1, .62, .6, CARVED, back+.24)
        if m.detail:
            for d in ((side,) if end else (-.38, 0, .38)):
                shaft(m, w, s+d, 37.95, 9.5, .21, back+.2, TRIM, 6)
            if not end:
                # Pale flower medallions sit in the red ninth floor spandrels.
                m.quad(w.pt(s, 35.75, back+.46), w.pt(s+.44, 36.55, back+.46),
                       w.pt(s, 37.3, back+.46), w.pt(s-.44, 36.55, back+.46), TRIM)
        else:
            w.panel(s+side, 37.95, wd, 9.5, TRIM, back+.25)
        if not end:
            m.tri(w.pt(s, 34.95, back+.42), w.pt(s+1.25, 37.45, back+.42), w.pt(s-1.25, 37.45, back+.42), RED)
    inner = L-2*pier
    w.box(L/2, 37.45, inner, .75, .45, CARVED, back+.3)
    w.box(L/2, 47.35, inner, .62, .3, TRIM, back+.3)
    w.box(L/2, 47.65, inner, .5, 1.6, STONE, back+.25)
    if m.detail:
        n = 9*bays
        for i in range(n):
            w.box(pier+(i+.5)*inner/n, 47.65, .24, .18, .5, CARVED, .08)

    # Thirteenth floor arcade. The end arch nearest the corner is blind.
    n = 12 if f else 15
    step = (L-2.2)/n
    blind = 0 if f else n-1
    pierced(w, 0, L, 50.2, 53.75,
            [(1.1+(i+.5)*step, 1.15, 50.45, 52.85, True, SHADE if i == blind else pane(13, i))
             for i in range(n)], STONE, 0, .5)
    for i in range(n):
        s = 1.1+(i+.5)*step
        hood(w, s, 52.27, .6, .32, TRIM, 0, 6 if m.detail else 3, .1)
        if m.detail:
            w.box(s+step/2, 50.45, .34, .2, 1.75, TRIM, .04) if i < n-1 else None
    # Small square attic lights alternate with the long leaf brackets.
    pierced(w, 0, L, 53.75, 56.1, [], STONE)
    for i in range(n):
        s = 1.1+(i+.5)*step
        if m.detail or i % 2 == 0:
            w.panel(s, 54.35, .85, .95, pane(14, i) if 0 < i < n-1 else SHADE, .06)
    for i in range(n+1):
        s = 1.1+i*step
        if m.detail:
            half = .24
            for sign in (-1, 1):
                t = s+sign*half
                p = [w.pt(t, 54.2, 0), w.pt(t, 54.2, .2), w.pt(t, 55.4, .48), w.pt(t, 56.6, 1.3), w.pt(t, 56.6, 0)]
                if sign < 0:
                    p.reverse()
                for k in range(1, 4):
                    m.tri(p[0], p[k], p[k+1], TRIM)
            for (z, o), (y, u) in (((54.2, .2), (55.4, .48)), ((55.4, .48), (56.6, 1.3))):
                m.quad(w.pt(s-half, z, o), w.pt(s+half, z, o), w.pt(s+half, y, u), w.pt(s-half, y, u), TRIM)
        elif i % 2:
            m.quad(w.pt(s-.3, 54.2, .15), w.pt(s+.3, 54.2, .15), w.pt(s+.3, 56.6, 1.3), w.pt(s-.3, 56.6, 1.3), TRIM)


def rooftop(m):
    m.prism(SCREEN, 57.75, 63.2, LOUVRE, cap=False)
    # Inside faces of the screen are visible from above.
    inner = [(x*.965-.09, y*.965+.08) for x, y in SCREEN]
    for (a, b), (c, d) in zip(zip(SCREEN, SCREEN[1:]+SCREEN[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, 63.2), (*b, 63.2), (*d, 63.2), (*c, 63.2), UNIT)
        m.quad((*d, 60.7), (*c, 60.7), (*c, 63.2), (*d, 63.2), LOUVRE)
    m.cap(inner, 60.7, MEMBRANE)
    house = [(-9.49, 1.01), (1.39, -1.67), (2.87, 4.13), (-8.33, 6.93)]
    m.prism(house, 60.7, 65.3, "82888a", cap=UNIT)
    x0 = sum(p[0] for p in house)/4
    y0 = sum(p[1] for p in house)/4
    m.cap([(x0+(x-x0)*.93, y0+(y-y0)*.9) for x, y in house], 65.36, MEMBRANE)
    for ring, top, paint in [
            ([(5.03, -4.87), (7.71, -4.95), (8.38, 7.65), (5.71, 7.69)], 62.0, UNIT),
            ([(-12.49, 4.45), (-9.85, 4.13), (-8.85, 11.49), (-11.5, 11.8)], 62.6, "d8d4c9"),
            ([(-13.01, -.43), (-10.69, -.71), (-10.33, 2.57), (-12.69, 2.81)], 63.3, UNIT),
            ([(-5.29, -3.83), (3.03, -6.15), (3.95, -2.75), (-4.41, -.51)], 62.7, "cbbfae")]:
        m.prism(ring, 60.7, top, paint)
    m.column(-11.68, 1.05, 63.3, .95, .16, MEMBRANE, 12 if m.detail else 8)
    # The narrow north light court is read from low lidar returns.
    m.cap([(-8.35, 11.7), (-8.05, 7.65), (-4.9, 7.0), (-4.55, 11.2)], 60.76, "282e33")
    if m.detail:
        for a, b in [((-7.4, 8.6), (-3.1, 7.5)), ((-5.2, 9.1), (-1.8, 10.2)), ((-7.4, 8.6), (-7.3, 10.2))]:
            m.beam((*a, 61.5), (*b, 61.5), .38, UNIT, 6)
        for i in range(4):
            a = pi*i/4
            m.beam((-11.68-.85*cos(a), 1.05-.85*sin(a), 63.55), (-11.68+.85*cos(a), 1.05+.85*sin(a), 63.55), .07, UNIT, 4)
        # Diagonal struts brace the screen from the lower roof.
        for x in (-10.4, -6.2, -2.8, -.1, 6.7):
            y = -2.03-(x+14.49)*.2767
            m.beam((x, y, 61.4), (x-.45, y-2.7, 57.85), .11, UNIT, 4)


def build(m):
    core = outline(-.98)
    m.prism(core, -1.6, 57, BRICK, cap=False)
    corners = outline(0)
    walls = m.walls(corners)
    # Party wall and alley wall finish the block behind the ornate fronts.
    m.quad((*corners[2], -1.6), (*corners[3], -1.6), (*corners[3], 57), (*corners[2], 57), BRICK)
    m.quad((*corners[3], -1.6), (*corners[0], -1.6), (*corners[0], 57), (*corners[3], 57), BRICK)
    for i in (0, 1):
        front(m, walls[i], i)
    for i, n in ((2, 6), (3, 4)):
        w = walls[i]
        for k in range(10):
            if not m.detail and k % 2:
                continue
            z = 22.3+k*3.45
            for j in range(n):
                if i == 3 and j == n-1 and z > 46:
                    continue  # The decorated cornice returns here.
                s = (j+.5)*w.length/n
                w.panel(s, z, 1.2, 1.9, LIT if occupied(i, k, j) else DARK, .05)
    course(m, 5, .38, .32, BASE_TRIM)
    course(m, 17.0, .45, .28, CARVED, .75)
    course(m, 17.45, .45, .9, BASE_TRIM)
    course(m, 49.2, .55, .25, CARVED, .65)
    course(m, 49.75, .45, .78, TRIM)
    course(m, 53.75, .3, .22, TRIM)
    course(m, 56.1, .7, .75, CARVED, 1.4)
    course(m, 56.8, .5, 1.42, TRIM, 1.6)
    m.prism(outline(1.6), 57.3, 57.8, SHADE, cap=MEMBRANE)
    rooftop(m)
    if m.detail:
        w = walls[0]
        for s in (.7, 10.3, 19.1, w.length-.7):
            a, b = w.pt(s, 11.4, .1), w.pt(s, 14.9, 2.7)
            m.beam(a, b, .05, "d7d8d2", 4)
            p, q = w.pt(s, 14.6, 2.48), w.pt(s, 13.2, 1.44)
            low = lambda v: (v[0], v[1], v[2]-1.65)
            for one in ((p, q, low(q), low(p)), (low(p), low(q), q, p)):
                m.quad(*one, "3a4668")
        m.light(*w.xy(w.length/2, 1.3), 3.8, 6, "ffc583")
        for i in (0, 1):
            for t in (.2, .8):
                m.light(*walls[i].xy(walls[i].length*t, 1.2), 3, 5, "ffbf84")
