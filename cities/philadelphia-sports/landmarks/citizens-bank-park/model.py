"""Citizens Bank Park. A sunken diamond, a faceted navy bowl and a red brick
street front, drawn from USGS lidar.

x and y are metres east and north of the anchor. `offset` cancels the ground
elevation there, so every z below is a survey elevation (NAVD88). Street level
is about 5 m and the field is 7 m lower.
"""
from math import atan2, cos, sin, hypot, pi, ceil

from art import (along, brick, clay, convex_parts, curtain, display, edges, glass, lit,
                 metal, pavers, rectangle, seats, standing_seam, turf, window)

# Outer line of the park. The survey ground inside is replaced by our deck and bowl.
FOOT = [(-85,-120.5), (-76,-129.5), (29.3,-148.5), (31,-141.5), (42.5,-141.8), (45,-122),
        (44.5,-112), (82,-82), (96,-108), (106,-124), (116,-63), (128,-63), (130,-48),
        (138,0), (140.5,42), (147.5,76), (110.5,82.5), (83,91.5), (72.9,93.5), (0,104.5),
        (-39,109), (-41,98), (-60,91), (-91,73), (-107.5,71), (-114.7,26),
        (-125.7,25), (-130,0), (-136,-39), (-117,-41), (-98,-50), (-77,-80), (-79,-92),
        (-83,-101)]

PLACE = dict(
    name="Citizens Bank Park", at=[-75.16649191, 39.90604355], angle=0, offset=1.656,
    group="stadium", order=10, detail=62, replace=[], cut=convex_parts(FOOT),
    anchor=[0, 0, 45], area=FOOT, view=[-4, -12, 12, 17.08, 50, -14],
)

FIELD_Z = -1.7
DECK = 5.25
NAVY = "2f4a78"
NAVY2 = "3a5788"
CONCRETE = "c9c3b4"
STEEL = metal("6b3a3c")
STEEL_D = "542f33"
RED = brick("a9563f")
STONE = "d6c1a6"
MINT = standing_seam("c3d3c0")
EAVE = "9dbba9"
WHITE = "f3eee0"
GREEN = "2c5a47"

# Bowl lines run counterclockwise: left field, third base, home, first base, right field.
FIELD = [(-12,62.9), (-20.7,62.9), (-66.8,27.5), (-54.6,5), (-48.3,-27), (-19.6,-67),
         (4,-67), (45,-31), (69,1), (73,7.2), (34.4,61.2), (25.7,62.9), (0,70.3), (-2,70)]
FRONT = [(-66.8,27.5), (-54.6,5), (-48.3,-27), (-19.6,-67), (4,-67), (45,-31), (73,7.2), (34.4,61.2)]
REAR = [(-78,35), (-84,0), (-87.5,-23), (-36,-93.5), (6,-100), (77,-50.5), (88,12), (52,63.5)]
CLUB = [(-72.9,34.9), (-79,0), (-82,-22), (-33,-88.7), (4.7,-95.1), (71.4,-47.3), (80.3,9.2), (43.4,61.7)]
UPPER = [(-76.2,32.6), (-82,0), (-85,-22.8), (-36,-93.3), (5.3,-98.9), (69.8,-52.2)]
UPPER_E = [(79.9,-43.7), (85.8,0), (87.5,11.6), (53.1,60.2)]
ROOF_IN = [(-92.5,20.9), (-96.2,0), (-100,-25), (-44.7,-103.8), (9.3,-113.2), (78.2,-63.2)]
ROOF_OUT = [(-105.1,14.5), (-107.9,0), (-111.7,-29.2), (-50.5,-114.3), (10.7,-124.8), (82.8,-70.6)]
ROOF_E_IN = [(89.3,-45), (96.3,0), (98.2,14.5), (66.7,57.9)]
ROOF_E_OUT = [(100.1,-46.7), (107.6,0), (110,17.4), (81.7,56.3)]

HOME = (-8.5, -52.2)
AXIS = atan2(58.35, 81.4)      # home to the right field pole


def ring_mix(a, b, t):
    return [along(p, q, t) for p, q in zip(a, b)]


def deck(m, front, back, zf, zb, rows, paint, fascia=1.1, rear=None, face=CONCRETE, pitch=11):
    """One rake of seats between two matching open lines, split by aisles."""
    k = len(front)
    zf = zf if isinstance(zf, (list, tuple)) else [zf]*k
    for i in range(k-1):
        a, b, p, q = front[i], front[i+1], back[i], back[i+1]
        za, zc = zf[i], zf[i+1]
        m.quad((*b,zc-fascia), (*a,za-fascia), (*a,za), (*b,zc), face)
        if rear is not None:
            m.quad((*p,rear), (*q,rear), (*q,zb), (*p,zb), CONCRETE)
        if not m.detail:
            m.quad((*b,zc), (*a,za), (*p,zb), (*q,zb), seats(paint))
            continue
        n = max(1, round(hypot(q[0]-p[0], q[1]-p[1])/pitch))
        for s in range(n):
            a1, b1 = along(a, b, s/n), along(a, b, (s+1)/n)
            p1, q1 = along(p, q, s/n), along(p, q, (s+1)/n)
            z0, z1 = za+(zc-za)*s/n, za+(zc-za)*(s+1)/n
            for j in range(rows):
                u, v = j/rows, (j+1)/rows
                l0, r0, l1, r1 = along(a1,p1,u), along(b1,q1,u), along(a1,p1,v), along(b1,q1,v)
                hl, hr = z0+(zb-z0)*u, z1+(zb-z1)*u
                tl, tr = z0+(zb-z0)*v, z1+(zb-z1)*v
                m.quad((*r0,hr), (*l0,hl), (*l0,tl), (*r0,tr), seats(paint))
                m.quad((*r0,tr), (*l0,tl), (*l1,tl), (*r1,tr), seats(paint))
            w = .55/max(1, hypot(b1[0]-a1[0], b1[1]-a1[1]))
            wb = .55/max(1, hypot(q1[0]-p1[0], q1[1]-p1[1]))
            lift = (zb-min(z0,z1))/rows+.06
            a2, p2 = along(a1,b1,2*w), along(p1,q1,2*wb)
            m.quad((*a2,z0+lift), (*a1,z0+lift), (*p1,zb+lift), (*p2,zb+lift), "d9d3c4")
    for i, flip in ((0, 1), (k-1, 0)):
        a, p = front[i], back[i]
        base = min(zf[i]-fascia, zb-2.2)
        side = [(*a,zf[i]-fascia), (*p,zb-2.2), (*p,zb), (*a,zf[i])]
        m.quad(*(side if not flip else side[::-1]), CONCRETE)


def clip(ring, a, b, c):
    out = []
    for p, q in edges(ring):
        u, v = a*p[0]+b*p[1]-c, a*q[0]+b*q[1]-c
        if u >= 0:
            out.append(p)
        if u*v < 0:
            out.append(along(p, q, u/(u-v)))
    return out


def at(u, v):
    """Diamond coordinates. u runs to first base and v to third, in metres."""
    c, s = cos(AXIS), sin(AXIS)
    return HOME[0]+u*c-v*s, HOME[1]+u*s+v*c


def field(m):
    z = FIELD_Z
    m.cap(FIELD, z, clay("9c6549"))
    grass = [(-14.5,58.7), (-21.8,58.2), (-61.2,27.2), (-49.7,5.6), (-43.5,-25), (-17,-61.5),
             (2,-61.5), (41,-27.5), (64.5,2.8), (68,8), (32,57), (24.5,58.4), (-.6,65.6)]
    m.cap(grass, z+.07, turf("5d9a4b"))
    c, s = cos(AXIS+pi/4), sin(AXIS+pi/4)
    mid = HOME[0]*-s+HOME[1]*c
    if m.detail:
        for k in range(-11, 11, 2):
            part = clip(clip(grass, -s, c, mid+k*6.4), s, -c, -(mid+(k+1)*6.4))
            if len(part) > 2:
                m.cap(part, z+.11, turf("70ad58"))
    n = 26 if m.detail else 12
    mound = at(13.04, 13.04)
    skin = [at(13.04+28.9*cos(t), 13.04+28.9*sin(t)) for t in
            [-.43+(pi/2+.86)*i/n for i in range(n+1)]]
    m.cap([at(-1,-1), at(27,-1.4)]+skin+[at(-1.4,27)], z+.15, clay("c98f62"))
    m.cap([at(*p) for p in ((3.4,1.7), (23,1.7), (25.8,4.5), (25.8,23), (23,25.8), (4.5,25.8), (1.7,23), (1.7,3.4))],
          z+.19, turf("66a450"))
    m.column(*HOME, z+.05, 4, .18, clay("c98f62"), 18 if m.detail else 10)
    m.column(*mound, z+.1, 2.75, .34, clay("c98f62"), 14 if m.detail else 8, 1.9)
    if m.detail:
        for u, v in ((27.43,0), (27.43,27.43), (0,27.43), (0,0)):
            m.box(*at(u,v), z+.2, .7, .7, .14, WHITE, AXIS, bottom=False)
        m.box(*mound, z+.44, .7, .25, .08, WHITE, AXIS+pi/4, bottom=False)
        for end in (at(97,0), at(0,97)):
            a, b = HOME, end
            w = m.wall(a, b)
            m.quad(w.pt(4,z+.25,.07), w.pt(w.length,z+.25,.07), w.pt(w.length,z+.25,-.07), w.pt(4,z+.25,-.07), WHITE)
    for x, y in ((-66.6,29.4), (72.9,6.15)):
        m.column(x, y, z, .24, 25.85-z, lit("f0b92c"), 6)
    # Padded wall, higher in right field. Heights follow the front rows.
    tops = [.9, .9, .9, -.5, -.6, -.6, -.6, -.6, -.5, 2.2, 2.2, 1.6, 1.6, .9]
    for i, (a, b) in enumerate(edges(FIELD)):
        t = tops[i]
        w = m.wall(b, a)
        m.quad(w.pt(0,z), w.pt(w.length,z), w.pt(w.length,t), w.pt(0,t), GREEN)
        if i == 9:
            w.panel(w.length*.5, z+.5, w.length*.72, 2.5, display("31473f"), .08)
    # Dugout roofs
    for a, b in (((-45.6,-31), (-25.6,-58.6)), ((9,-62.6), (33,-41.5))):
        w = m.wall(a, b)
        w.box(w.length/2, z+.1, w.length*.86, 3.2, 1.9, GREEN, out=.9, top=WHITE)


def opening(m):
    """Concourse, the bullpens and the planted centre field backdrop."""
    hole = REAR[::-1]+[(-75,45), (-29.5,78), (0,79), (26.6,79.6), (54.3,71.8)]
    m.cap(FOOT, DECK, pavers("cbbba3"), [hole])
    for a, b in edges(FOOT):
        w = m.wall(a, b)
        m.quad(w.pt(0,2.2), w.pt(w.length,2.2), w.pt(w.length,DECK), w.pt(0,DECK), STONE)
    # Two bullpens step up behind right center.
    pen = [(26.6,79.6), (26.8,71), (52,63.5), (54.3,71.8)]
    m.cap([(25.7,62.9), (34.4,61.2), (52,63.5), (26.8,71)], -.9, turf("609b4c"))
    m.cap([pen[1], pen[2], pen[3], pen[0]], 2.35, turf("68a552"))
    for a, b, z0, z1 in ((pen[2],pen[1],-.9,3.3), (pen[3],pen[0],2.35,DECK+1), (pen[1],(25.7,62.9),-1.7,3.3),
                         (pen[0],pen[1],-.9,DECK), (pen[2],pen[3],-1,DECK)):
        m.quad((*a,z0), (*b,z0), (*b,z1), (*a,z1), RED)
    if m.detail:
        for x in (34, 41):
            m.box(x, 69.8+(34-x)*.27, 2.38, 1.8, 7, .06, clay("c98f62"), -.27, bottom=False)
    # Ivy wall, brick terraces and planting. No sculpture is included.
    eye = [(0,70.3), (25.7,62.9), (26.8,71), (26.6,79.6), (0,79)]
    m.cap(eye, 1.2, "4d7c43")
    m.cap([(0,79), (26.6,72.6), (26.6,79.6)], DECK, pavers("cbbba3"))
    m.box(13.2, 76.4, 1.2, 27, 2.4, 5.9, RED, atan2(-6.6,26.4), top=STONE)
    for k in range(3 if m.detail else 1):
        w0 = m.wall((0,77.3-2.3*k), (25.8,70.8-2.3*k))
        h = 7.7-2.2*k
        w0.box(w0.length/2, 1.2, w0.length*.94, 1.5, h-1.2, turf("3f6e3b"))
    # Left center corner by the alley
    m.cap([(-2,70), (0,70.3), (0,79), (-29.5,78), (-20.7,62.9), (-12,62.9)], .7, "8f877a")


def bowl(m):
    field(m)
    opening(m)
    # Lower bowl, from the wall to street level.
    deck(m, FRONT, REAR, [.9,-.5,-.5,-.6,-.6,-.6,2.2,2.2], DECK, 15, NAVY, 1.2)
    # Left field pavilion below its raised deck.
    deck(m, [(0,70.3), (-2,70), (-12,62.9), (-20.7,62.9), (-66.8,27.5)],
         [(0,79), (-8,79), (-22,79), (-29.5,78), (-75,45)], .8, DECK, 10, NAVY, 1.2)
    m.quad((-66.8,27.5,.9), (-78,35,DECK), (-75,45,DECK), (-66.8,27.5,.9), CONCRETE)
    # Raised left field deck
    lf, lb = [(-29.5,75.7), (-73.6,44.2)], [(-45.5,84.5), (-84,56.8)]
    deck(m, lf, lb, 9.6, 15.4, 10, NAVY2, 1.6, rear=DECK)
    m.quad((*lf[0],8.4), (*lf[1],8.4), (*lb[1],8.4), (*lb[0],8.4), STEEL_D)
    recess(m, [lf[1], lf[0]], [lb[1], lb[0]], .22, DECK, 8.4)
    # Club level around the bowl, open at right field.
    deck(m, CLUB, club_back(),
         11.7, 14.2, 4, NAVY2, 1.5)
    recess(m, CLUB, club_back(), .55, DECK, 10.2)
    # Upper deck: terrace rows, a cross aisle, then the steeper terrace deck.
    for lo, r_in, r_out, z0, z1, z2, z3, t in (
            (UPPER, ROOF_IN, ROOF_OUT, 20.0, 22.8, 25.4, 33.4, .55),
            (UPPER_E, ROOF_E_IN, ROOF_E_OUT, 19.3, 21.2, 22.4, 28.6, .55)):
        mid = ring_mix(lo, r_in, t)
        back = ring_mix(r_in, r_out, .72)
        deck(m, lo, mid, z0, z1, 5, NAVY, 1.4)
        deck(m, mid, back, z2, z3, 9, NAVY, z2-z1, rear=z3-7)
        # Suites and press windows fill the shadow below the terrace.
        glazing(m, ring_mix(lo, r_in, .22), 14.4, z0-1.4)
        for i in range(len(lo)-1):
            m.quad((*lo[i],z0-1.4), (*lo[i+1],z0-1.4), (*r_out[i+1],z0-1.4), (*r_out[i],z0-1.4), STEEL_D)


def club_back():
    return [(-79.2,30.8), (-85.2,0), (-88.3,-24), (-37.7,-96.4), (6,-102), (74.5,-51.5), (90,12.5), (55.5,59.7)]


def recess(m, front, back, t, z0, z1):
    """Dark concourse wall seen below a deck."""
    line = ring_mix(front, back, t)
    for a, b in zip(line, line[1:]):
        m.quad((*b,z0), (*a,z0), (*a,z1), (*b,z1), "5a4a48")


def glazing(m, line, z0, z1):
    """Suite glass. A few rooms are occupied, the same ones at each scale."""
    for i, (a, b) in enumerate(zip(line, line[1:])):
        w = m.wall(b, a)
        m.quad(w.pt(0,z0), w.pt(w.length,z0), w.pt(w.length,z1), w.pt(0,z1), glass("55707c"))
        n = max(1, round(w.length/6))
        for k in range(n):
            if (k*7+i*5) % 11 in (0, 4, 7):
                w.panel((k+.5)*w.length/n, z0+1.1, 3.8, 2.1, window("d7b27c"), .06)


def canopy(m, inner, outer, zi, zo, posts):
    """Roof over the back of the upper deck, on maroon trusses."""
    for i in range(len(inner)-1):
        a, b, p, q = inner[i], inner[i+1], outer[i], outer[i+1]
        m.quad((*b,zi), (*a,zi), (*p,zo), (*q,zo), MINT)
        m.quad((*a,zi-.8), (*b,zi-.8), (*q,zo-.8), (*p,zo-.8), STEEL_D)
        m.quad((*b,zi-.8), (*a,zi-.8), (*a,zi), (*b,zi), EAVE)
        m.quad((*p,zo-.8), (*q,zo-.8), (*q,zo), (*p,zo), EAVE)
        n = max(1, round(hypot(q[0]-p[0], q[1]-p[1])/11))
        for k in range(n+(i == len(inner)-2)):
            if k % 2 and not m.detail:
                continue
            f, g = along(a,b,k/n), along(p,q,k/n)
            g1 = along(f, g, .93)
            m.column(*g1, posts, .42, zo-.8-posts, STEEL, 4, cap=False)
            if m.detail:
                m.beam((*g1,zo-6), (*along(f,g,.12),zi-1.1), .2, STEEL, 4)
                m.beam((*g1,zo-1.6), (*along(f,g,.12),zi-1.1), .16, STEEL, 4)
    for i in (0, -1):
        a, p = inner[i], outer[i]
        ring = [(*a,zi-.8), (*p,zo-.8), (*p,zo), (*a,zi)]
        m.quad(*(ring if i else ring[::-1]), EAVE)


def back_of_house(m, line, top, levels):
    """Open steel concourses on the outside of the bowl."""
    for i, (a, b) in enumerate(zip(line, line[1:])):
        w = m.wall(a, b)
        m.quad(w.pt(0,4), w.pt(w.length,4), w.pt(w.length,top), w.pt(0,top), "75605a")
        for z in levels if m.detail else levels[1:]:
            w.box(w.length/2, z, w.length, 2.4, .7, CONCRETE, out=.9)
            if m.detail:
                w.box(w.length/2, z+.7, w.length, .1, 1.1, STEEL, out=2)
        n = max(1, round(w.length/9))
        for k in range(n):
            s = (k+.5)*w.length/n
            for j, z in enumerate(levels[:-1]):
                if (k*5+j*3+i) % 7 in (1, 4):
                    w.panel(s, z+1.4, 2.4, 2.1, window("d9ae72"), .05)


def lamp_tower(m, x, y, a, base, top=57.9, width=19.5, lamps=(47.2, 57.2), field_side=1, legs=2):
    """A portal of two lattice legs with a square bank of lamps between them."""
    dx, dy = cos(a), sin(a)
    nx, ny = -dy*field_side, dx*field_side
    def p(u, v, z):
        return x+dx*u+nx*v, y+dy*u+ny*v, z
    shoulder = top-3.4
    for s in (-1, 1):
        for u in (width/2, width/2-2.9):
            for v in (-1.5, 1.5) if m.detail else (0,):
                m.beam(p(s*u,v,base), p(s*u,v,shoulder), .3 if m.detail else .42, STEEL, 4)
        if m.detail:
            n = ceil((shoulder-base)/4.6)
            for k in range(n):
                z0, z1 = base+(shoulder-base)*k/n, base+(shoulder-base)*(k+1)/n
                e, f = (width/2, width/2-2.9)[::1 if k % 2 else -1]
                m.beam(p(s*e,0,z0), p(s*f,0,z1), .17, STEEL, 4)
                m.beam(p(s*width/2,0,z1), p(s*(width/2-2.9),0,z1), .17, STEEL, 4)
    for z in (lamps[0]-1.4, shoulder):
        m.beam(p(-width/2,0,z), p(width/2,0,z), .42, STEEL, 4)
    half = width/2-4
    m.box(x, y, lamps[0]-.5, 2*half+.6, 1.1, top-lamps[0]+.5, STEEL_D, a)
    rows, cols = 7, 10
    for j in range(rows):
        z0 = lamps[0]+(lamps[1]-lamps[0])*(j+.18)/rows
        z1 = z0+(lamps[1]-lamps[0])/rows*.62
        cells = range(cols) if m.detail else (0,)
        step = 2*half/(cols if m.detail else 1)
        for k in cells:
            u0, u1 = -half+step*(k+(.18 if m.detail else .02)), -half+step*(k+(.82 if m.detail else .98))
            q = [p(u1,.62,z0), p(u0,.62,z0), p(u0,.62,z1), p(u1,.62,z1)]
            m.quad(*(q if field_side > 0 else q[::-1]), lit("fff3d2"))
    m.light(*p(0,2.5,(lamps[0]+lamps[1])/2), 22, "ffefcb")


def front(m, a, b, z0, z1, bay=6.1, seed=0, upper=True):
    """Brick street wall: tall openings between piers, then paired windows."""
    w = m.wall(a, b)
    n = max(1, round((w.length-1.6)/bay))
    step = (w.length-1.6)/n
    head = z0+(z1-z0)*.52
    if upper and not m.detail:
        w.panel(w.length/2, head+2, w.length-3, z1-head-4.4, glass("7d6c68"), .04)
    for k in range(n):
        s = .8+step*(k+.5)
        w.panel(s, z0+.4, step-2, head-z0-.4, glass("38505c"), .06)
        on = (k*7+seed*3) % 9 in (0, 4)
        if on:
            w.panel(s, z0+.8, step-2.8, 2.9, window("dfae6c"), .1)
        if upper:
            for e in (-1, 1):
                lit_room = (k*5+seed*2+e) % 11 in (2, 6)
                if not (lit_room or m.detail):
                    continue
                w.panel(s+e*step*.19, head+2, step*.25, z1-head-4.4,
                        window("cfae7e") if lit_room else glass("6a93a6"), .07)
        if m.detail:
            w.box(.8+step*k, z0, 1.7, .9, z1-z0-1.9, RED, out=.35)
            w.box(.8+step*k, z0-.2, 1.9, 1.1, 3.1, STONE, out=.35)
    w.box(w.length/2, z1-1.1, w.length, .7, 1.1, STONE, out=.2)
    if m.detail:
        w.box(w.length/2, head+.6, w.length, .3, .4, STONE, out=.1)


def vault(m, corners, z0, z1, z2, along_u=True):
    """Low curved metal roof on brick end walls, with the central well in its crown."""
    a, b, c, d = corners if along_u else corners[1:]+corners[:1]
    n = 8 if m.detail else 4
    def rib(t):
        z = z1+(z2-z1)*(1-(2*t-1)**2)
        return (*along(a,d,t),z), (*along(b,c,t),z)
    m.quad((*a,z0), (*b,z0), (*b,z1), (*a,z1), RED)
    m.quad((*c,z0), (*d,z0), (*d,z1), (*c,z1), RED)
    for i in range(n):
        p, q = rib(i/n)
        r, s = rib((i+1)/n)
        m.quad(p, q, s, r, MINT)
        m.quad((p[0],p[1],z0), p, r, (r[0],r[1],z0), RED)
        m.quad((s[0],s[1],z0), s, q, (q[0],q[1],z0), RED)
    # A narrow mechanical slot, dark in the overhead view
    pts = [along(along(a,b,u), along(d,c,u), t) for u, t in ((.2,.42), (.8,.42), (.8,.54), (.2,.54))]
    m.cap(pts, z2+.06, "4b5553")


def tower(m, ring, z, glassy=(), roof=STONE):
    m.prism(ring, 3.2, z-.6, RED, cap=False)
    m.prism(ring, z-.6, z, STONE, cap=roof)
    for i in glassy:
        w = m.wall(ring[i], ring[(i+1) % len(ring)])
        w.panel(w.length/2, 6, w.length*.62, z-9, glass("57798a"), .06)
        w.panel(w.length*.36, 14, w.length*.2, 2.2, window("d9b27c"), .1)


def balconies(m, ring, z, floors=(9.7, 14, 18.5)):
    """Stair tower with open landings, facing a gate plaza."""
    x, y = [sum(v)/4 for v in zip(*ring)]
    core = [along((x,y), p, .72) for p in ring]
    m.prism(core, 3.2, z-.5, "6d5550", cap=False)
    m.prism(ring, z-.5, z, EAVE, cap=MINT, bottom=True)
    for f in floors:
        m.prism(ring, f, f+.55, CONCRETE, bottom=m.detail)
        if m.detail:
            m.edge(ring, f+1.6, .08, STEEL, 4)
    for p in ring:
        m.column(*along((x,y), p, .95), 3.2, .32, z-3.7, STEEL, 4, cap=False)


def ramp(m, ring, tops, floors, step=9):
    """Long open walkway wing. Corners 0-1 and 2-3 are its short ends."""
    a, b, c, d = ring
    for z in floors+[tops]:
        m.prism(ring, z-.55, z, CONCRETE, cap="d8d3c6", bottom=m.detail)
    core = [along(a,b,.36), along(a,b,.64), along(d,c,.64), along(d,c,.36)]
    m.prism(core, 3.2, tops-.5, "7a5750", cap=False)
    n = max(2, round(hypot(d[0]-a[0], d[1]-a[1])/step))
    for k in range(0, n+1, 1 if m.detail else 2):
        for p, q in ((a, d), (b, c)):
            x, y = along(along(p,q,.01+.98*k/n), along(along(a,b,.5), along(d,c,.5), k/n), .05)
            m.box(x, y, 3.2, .8, .8, tops-3.7, RED, bottom=False, top=False)
    if m.detail:
        for z in floors+[tops]:
            m.edge(ring, z+1.05, .09, STEEL, 4)


def south_and_west(m):
    # Pattison Avenue front. The parapet is at 24 m and four vaults sit behind it.
    south = [(-76.2,-131.4), (29.4,-149.6), (31,-141.8), (42.6,-141.8), (45.4,-122), (36.4,-120),
             (30,-112.8), (10.7,-123), (0,-121.3), (-51,-112.5), (-64.5,-96.5), (-72.7,-101.9),
             (-82.3,-101.8), (-85.2,-120.8), (-75,-122.4)]
    m.prism(south, 3.2, 24, RED, "c9c3b2")
    front(m, south[0], south[1], 4.6, 24, 6.2, 1)
    front(m, south[3], south[4], 4.9, 24, 6.2, 2)
    front(m, south[12], south[13], 4.9, 24, 6.2, 5)
    for r in ([(-69.7,-129.2), (-51.7,-131.9), (-49.6,-113.8), (-68,-111.4)],
              [(-48.4,-132.8), (-31.2,-135.6), (-28.6,-118.4), (-46,-115.5)],
              [(-13.6,-138.4), (3,-141.4), (6,-125.4), (-11.4,-122.4)],
              [(6,-142.4), (24.4,-145.4), (27,-126), (8.7,-124.4)]):
        vault(m, r, 24, 27, 29.5)
    vault(m, [(-84,-119.6), (-70.3,-121.1), (-68.6,-105), (-82,-102.7)], 24, 26.8, 29.4, False)
    vault(m, [(27.8,-138.8), (41.5,-141), (44,-124.3), (29.9,-122)], 24, 26.8, 29.4, False)
    # Taller entrance bay near home plate, with a glazed front.
    mid = [(-30.7,-137.2), (-14.3,-140), (-12,-122.3), (-28.3,-120)]
    m.prism(mid, 24, 32, RED, "737a75")
    w = m.wall(mid[0], mid[1])
    w.panel(w.length/2, 24.9, w.length*.78, 5.4, glass("6a93a6"), .06)
    w.panel(w.length*.3, 25.6, 2.6, 2.4, window("dcb47d"), .11)
    w = m.wall(south[0], south[1])
    w.box(54, 9.6, 17, 4.2, .5, EAVE, out=1.9)
    # Glazed corner pavilions at both plazas
    for ring, s in (([(-94.2,-126), (-75.6,-129.4), (-75.2,-122.4), (-85.3,-120.8), (-82.5,-101.4), (-90.2,-100)], 0),
                    ([(29.6,-149.4), (50,-150.8), (53.6,-121.8), (45.4,-122), (42.7,-141.7), (31.1,-141.8)], 3)):
        pavilion(m, ring, 15.7, s)
    # 11th Street front
    west = [(-136.2,-39), (-117.6,-41), (-110,-32), (-110.6,-29), (-104.6,14.5), (-111,25), (-125.7,25.6), (-130,0)]
    m.prism(west, 3.2, 24, RED, "c9c3b2")
    front(m, west[7], west[0], 4.6, 24, 6.2, 4)
    front(m, west[6], west[7], 4.6, 24, 6.2, 7)
    vault(m, [(-130.8,-17.5), (-112.6,-20), (-109.4,-5.8), (-129.2,-5.3)], 24, 26.8, 29.4, False)
    vault(m, [(-133.7,-34), (-114.4,-36.4), (-113,-22.2), (-131.6,-20)], 24, 26.8, 29.4, False)
    m.prism([(-128.7,-4.2), (-114,-5.3), (-112.3,10.4), (-126.3,12.2)], 24, 32, RED, MINT)
    w = m.wall((-126.3,12.2), (-128.7,-4.2))
    w.panel(w.length/2, 25, w.length*.78, 5.2, glass("6a93a6"), .06)
    m.prism([(-117.8,15.6), (-111.8,15), (-111.3,24.6), (-116.6,25)], 24, 29, RED, STONE)
    pavilion(m, [(-137.8,-53.7), (-120.5,-56.6), (-118.7,-40.8), (-135.7,-39.7)], 15.7, 1)
    ramp(m, [(-125.4,26.2), (-114.7,26.2), (-107.9,71), (-117,72.2)], 23, [9.6,14.1,18.6])
    m.prism([(-103.3,20), (-92.9,21.6), (-88.4,25.6), (-100.2,27)], 5, 24, "8b6257", "d8d3c6")


def pavilion(m, ring, top, s):
    m.prism(ring, 3.2, top-.8, curtain("5f8794"), cap=False)
    m.prism(ring, top-.8, top, EAVE, cap="d9d8cc")
    if m.detail:
        for a, b in edges(ring):
            w = m.wall(a, b)
            if w.length > 9:
                n = round(w.length/3.2)
                for k in range(1, n):
                    w.panel(k*w.length/n, 4.8, .16, top-5.6, "e2e0d3", .07)
                w.box(w.length/2, 9.8, w.length, .16, .25, "e2e0d3", out=.06)
                w.box(w.length/2, 3.2, w.length, .5, 2, STONE, out=.1)


def east(m):
    # First base side: a broad brick base, then a stepped row of vaults.
    base = [(100.4,-46.7), (116,-49), (130.6,-48.8), (138.3,0), (141.2,18.6), (137,19), (140.5,41.7),
            (131,44), (108.7,47.2), (98.6,49), (91,43.7), (110,17.4), (107.6,0)]
    m.prism(base, 3.2, 16.9, RED, "c3beb0")
    front(m, base[2], base[3], 4.6, 16.9, 6.1, 6, False)
    front(m, base[5], base[6], 4.6, 16.9, 6.1, 3, False)
    vault(m, [(100.6,-46.7), (116.7,-49), (119.6,-26.3), (103.8,-24)], 16.9, 20.7, 23.4, False)
    vault(m, [(105,-18.7), (120.2,-20.8), (124.6,5.7), (108.5,8)], 16.9, 20.7, 23.4, False)
    vault(m, [(109.4,27), (128,24.4), (131,44), (112,46.6)], 16.9, 20.7, 23.4, False)
    m.prism([(108.5,13.3), (121.3,12), (123,21.5), (109,23.6)], 16.9, 26.7, RED, MINT)
    m.prism([(91,43.7), (103.3,27.3), (105.6,31), (108.7,47.2), (98.6,49)], 16.9, 21.5, RED, "d2cdbf")
    tower(m, [(113.5,-62.4), (127.8,-64.5), (130,-49), (115.5,-47.3)], 25.2, (0, 1))
    # First base terrace links the upper deck to the elevator tower and ramps.
    terrace = [(70.5,-53.5), (80.5,-45), (100.4,-46.6), (115.4,-49), (113.5,-62.3), (103,-68), (90,-77), (82.6,-71)]
    m.prism(terrace, 14.8, 16.9, CONCRETE, "cdbca4", bottom=True)
    m.prism([(86,-49), (99.5,-50.5), (112,-51.5), (110,-60), (100,-64), (90,-72), (84,-66)], 3.2, 14.8, "80605a", cap=False)
    tower(m, [(89.6,-75.8), (100,-67.4), (94.3,-60.9), (83.4,-67.7)], 27.6, (0, 3))
    ramp(m, [(94.8,-123.2), (106.2,-125), (116.2,-64.5), (104.2,-68)], 21.4, [9.6,13.4,17.4])
    ramp(m, [(96.2,-107.5), (99.4,-101.6), (82.3,-75.8), (75.8,-80.5)], 23.8, [9.6,14.2,19], 11)
    # Northeast service building. Its roof sits in a tall brick parapet.
    ne = [(105.5,48.3), (141.8,42), (148.2,76.7), (110.5,82.6)]
    x, y = [sum(v)/4 for v in zip(*ne)]
    well = [along(p, (x,y), .055) for p in ne]
    m.prism(ne, 3.2, 15.8, RED, cap=False)
    m.cap(ne, 15.8, STONE, [well])
    for a, b in edges(well):
        m.quad((*b,10.2), (*a,10.2), (*a,15.8), (*b,15.8), RED)
    m.cap(well, 10.2, "dcdcd4")
    m.box(121.5, 63, 10.2, 18.5, 11.5, 3, "aeb5b2", -.15, bottom=False)
    for dx in (-4.4, 4.4):
        m.box(121.5+dx, 63, 13.2, 6.4, 6.2, 3.3, metal("c9cdc8"), -.15, bottom=False)
    front(m, ne[1], ne[2], 4.6, 15.8, 6.4, 8, False)
    front(m, ne[2], ne[3], 4.6, 15.8, 6.4, 9, False)


def alley(m):
    """Low shops behind center field and the frames above them."""
    shops = [(-39.4,98), (0,97), (31.5,89.6), (70.2,78), (73,92.4), (0,104.4), (-39,108.6)]
    m.prism(shops, 3.2, 10.5, RED, "b9b1a2")
    front(m, (73,92.4), (0,104.4), 4.5, 10.5, 6.6, 2, False)
    for a, b, k in (((-31,96.9), (-3,96.2), 0), ((3,96), (31,88.8), 1), ((34,88.1), (68,77.8), 2)):
        w = m.wall(a, b)
        n = round(w.length/5.5)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 5.5, 3.6, 3, window("e5b46f") if (i+k) % 3 == 0 else glass("45545a"), .9)
        if m.detail:
            w.box(w.length/2, 9, w.length, 2.2, .25, ("2f5d8c","345f50","8f3f3a")[k], out=1.6)
    m.prism([(-37.8,98.5), (-22,97.3), (-21.6,104), (-37,106)], 10.5, 14.6, RED, STONE)
    # Rooftop bleachers over the alley
    deck(m, [(4,97.2), (32,90.8), (62,82)][::-1], [(5,102), (33,97.6), (63,91)][::-1], 10.7, 13.2, 5, NAVY2, .2, rear=10.5)
    m.prism([(70.6,77), (81,75), (83,91.7), (72.9,93.6)], 3.2, 20.4, RED, STONE)
    front(m, (83,91.7), (72.9,93.6), 5, 20.4, 5, 3)
    m.prism([(71.4,58.4), (77,57.6), (80,75.7), (74.4,77)], 14.4, 17, CONCRETE, "d8d3c6", bottom=True)
    m.prism([(72.6,60), (76.2,59.5), (79,75), (75.4,76)], 3.2, 14.4, "7a5750", cap=False)
    m.prism([(80.8,77.6), (86.4,76.8), (87,83.2), (81.4,84.2)], 3.2, 27.8, metal("80908f"), EAVE)
    # Right center frame. Any display inside it is left out.
    a, b = (42.4,97.4), (53.4,95.4)
    d = atan2(b[1]-a[1], b[0]-a[0])
    nx, ny = -sin(d), cos(d)
    for p in (a, b):
        for v in (-1.6, 1.6):
            m.beam((p[0]+nx*v,p[1]+ny*v,10.4), (p[0]+nx*v,p[1]+ny*v,36.8), .34, STEEL, 4)
    levels = (18, 24.3, 30.5, 36.5) if m.detail else (24.3, 36.5)
    for z in levels:
        for v in (-1.6, 1.6):
            m.beam((a[0]+nx*v,a[1]+ny*v,z), (b[0]+nx*v,b[1]+ny*v,z), .28, STEEL, 4)
    if m.detail:
        for z0, z1 in zip((11,)+levels, levels):
            m.beam((*a,z0), (*b,z1), .16, STEEL, 4)
            m.beam((*b,z0), (*a,z1), .16, STEEL, 4)
    # Flagpoles
    for i, x in enumerate((-19, -14, -9, -4)):
        m.column(x, 93.4, 5.2, .15, 19.6, metal("dedfda"), 5, .08)
        w = m.wall((x,93.4), (x+3.1,92.8))
        w.panel(1.65, 22.4, 3, 1.9, ("a83a3c","36588f")[i % 2], 0)
        w = m.wall((x+3.1,92.8), (x,93.4))
        w.panel(1.45, 22.4, 3, 1.9, ("a83a3c","36588f")[i % 2], 0)


def scoreboard(m):
    """Blank video board, its brick building and the taller left field lamp tower."""
    m.prism([(-90.2,72.8), (-84,57), (-45.5,84.7), (-49,87.5), (-58.7,91), (-70.3,89.2)], 3.2, 19.2, RED, "bcb5a7")
    m.prism([(-81.5,81), (-78,78.5), (-68.4,86), (-71.5,89.6)], 19.2, 23.4, RED, STONE)
    a, b = (-84.4,59.4), (-50.4,85.9)
    w = m.wall(a, b)
    L = w.length
    w.box(L/2, 19.2, L, 1.9, 27, "343a43", out=-1)
    screen = display("4a6fa3")
    # A plain mosaic of screen fields. No lettering, marks or pictures.
    w.panel(L/2, 20.2, L-1, 3, display("29477f"), .06)
    w.panel(L/2, 42.7, L-1, 2.9, display("29477f"), .06)
    w.panel(L/2, 23.8, L*.58, 18.2, display("b84347"), .06)
    for s in (.105, .895):
        w.panel(L*s, 23.8, L*.185, 18.2, screen, .06)
    if m.detail:
        w.panel(L/2, 24.8, L*.5, 3.2, display("dce3ea"), .12)
        for k in range(5):
            for s in (.105, .895):
                w.panel(L*s, 26+3*k, L*.15, .8, display("dce3ea"), .12)
    # Support frame for the sign that rises above the west part of the board.
    for s in (1, 7, 13, 19, 25):
        for out in (-1.2, -7):
            p = w.xy(s, out)
            m.beam((*p,46 if out > -2 else 19), (*p,55.4), .28, STEEL, 4)
    for z in (50, 55.2):
        for out in (-1.2, -7):
            m.beam(w.pt(1,z,out), w.pt(25,z,out), .26, STEEL, 4)
    w.box(13, 48.6, 23, .5, 5.2, "8f2f35", out=-.6)
    lamp_tower(m, *w.xy(L-8.8,-3.4), atan2(b[1]-a[1], b[0]-a[0]), 19, 72.9, 17, (61.6, 72.2), field_side=-1)


def gates(m):
    """Low green canopies at the diagonal entry plazas. Paving limits are estimates."""
    with m.drape():
        for ring in ([(-137,-56), (-129,-119), (-95,-127), (-84,-102), (-77,-92), (-75,-80), (-96,-49), (-119,-43)],
                     [(45.4,-121), (52,-151), (91,-147), (94,-124), (95.5,-108), (80,-81), (43,-110)],
                     [(-107,68), (-110,86), (-103,110), (-78,121), (-38,108), (-40,95), (-59,88), (-90,70)]):
            m.cap(ring, .12, pavers("cbbba3"))
    for a, b, c, d, z in (
            ((-101.2,106.7), (-99,102.6), (-85,112), (-86.7,116.6), 8.8),
            ((-95.4,99.7), (-92.5,93.8), (-78.5,104.3), (-80.8,108.4), 9.7),
            ((-123.6,-79.3), (-114,-92.8), (-108.6,-89.8), (-118.7,-75), 9.7),
            ((-131.6,-85.2), (-121.7,-98.6), (-117.6,-96.3), (-127.5,-81.7), 8.8),
            ((67,-121.3), (85.4,-125), (86.1,-118.4), (67.7,-116), 9.7),
            ((65.7,-131.8), (83.8,-135), (84,-129.5), (66,-127), 8.8)):
        ring = [a, b, c, d]
        m.prism(ring, z-.55, z, EAVE, cap=MINT, bottom=True)
        long = (a, b, d, c) if hypot(b[0]-a[0], b[1]-a[1]) > hypot(d[0]-a[0], d[1]-a[1]) else (a, d, b, c)
        for t in (.08, .36, .64, .92) if m.detail else (.08, .92):
            p = along(along(long[0], long[1], t), along(long[2], long[3], t), .5)
            m.box(*p, 3.2, .9, .9, z-3.75, RED, bottom=False, top=False)
        if z > 9:
            mid = along(a, c, .5)
            m.light(*mid, z-1, 9, "ffd49a")


def build(m):
    bowl(m)
    canopy(m, ROOF_IN, ROOF_OUT, 39.3, 38.1, 4)
    canopy(m, ROOF_E_IN, ROOF_E_OUT, 34, 33.1, 4)
    back_of_house(m, ring_mix(ROOF_IN, ROOF_OUT, .66), 26.4, [10.4, 15.4, 21, 26])
    back_of_house(m, ring_mix(ROOF_E_IN, ROOF_E_OUT, .66), 21.6, [10.4, 15.4, 21])
    south_and_west(m)
    east(m)
    alley(m)
    scoreboard(m)
    for ring in ([(-117.2,-39), (-113,-45.3), (-104.7,-39.7), (-109.4,-34)],
                 [(-72.7,-101.9), (-64.5,-96.3), (-70.3,-87.7), (-78.5,-92.8)],
                 [(36.4,-120), (44.3,-113), (39,-105.6), (30,-112.6)]):
        tower(m, ring, 32.7 if ring[0][0] < -100 else 31.3, (0, 3))
    for ring in ([(-111.2,-52.3), (-107.4,-58), (-97,-51.1), (-101.2,-45)],
                 [(-88.8,-83.8), (-84.6,-89.6), (-74.4,-82.8), (-78.5,-76.4)],
                 [(44.7,-102), (51.3,-112.6), (56.8,-107.3), (49.6,-98.6)]):
        balconies(m, ring, 26.6)
    # Four lamp towers stand in pairs over the main gates, a fifth in right field.
    for x, y, a in ((-94.5,-45.9,-55), (-72.7,-76,-55), (45,-95.1,35), (74.8,-74.2,35)):
        lamp_tower(m, x, y, a*pi/180, 26)
    lamp_tower(m, 81.2, 48.2, 126*pi/180, 21)
    # The decoder settles vertices within 0.1 m of zero onto the terrain, which
    # suits a building base. Here zero is partway up the bowl, so step past it.
    m.faces = [(*[(x, y, .12 if abs(z) < .11 else z) for x, y, z in f[:3]], f[3]) for f in m.faces]
    gates(m)
