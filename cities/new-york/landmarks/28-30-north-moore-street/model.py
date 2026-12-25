"""28-30 North Moore Street, an 1885 store and loft by Richard Berger.

Local +Y faces the street. Wall coordinates on the front run from the open
east corner to the party wall with 32, the other half of the same facade.
"""
from math import asin, cos, sin, pi
from art import (Model, brick, glass, lit, metal, standing_seam, window)

PLACE = dict(name="28–30 North Moore Street", at=[-74.0075845, 40.7196618],
             angle=-7.45, group="building", view=[0, 9, 16, 19.85, 40, 169],
             anchor=[0, 0, 34], detail=52, replace=[[0, 0, 7, 16]])

ORANGE = brick("b97a5c")
SIDE = brick("a9705a")
DARK = brick("8d4e3b")
STONE = "ae947b"
IRON = metal("4b5052")
PANEL = "3b4144"
BLACK = metal("292d31")
SASH = "3a3531"
PAVING = "b8ae9b"
ROOFING = "77797a"
STUCCO = "6d7073"

W, E, S, N = -5.7, 5.7, -12.7, 12.7
BREAK = 6.85              # the two western bays project slightly
BAYS = (1.45, 3.62, 5.79, 8.05, 10.22)
TIERS = (6.05, 12.55, 19.05)
WIDE = 1.26
ROOF = 27.3
# Lit rooms as (bay, floor), shared by both levels of detail.
LIT = {(1, 0), (4, 1), (0, 2), (3, 3), (2, 4), (3, 5)}


def outline(s, z, w, h, rise, n):
    """Counterclockwise opening with a segmental or semicircular head."""
    half = w/2
    points = [(s-half, z), (s+half, z)]
    if not rise:
        return points + [(s+half, z+h), (s-half, z+h)]
    r = (half*half + rise*rise)/(2*rise)
    t = asin(min(1, half/r))
    if rise >= half:
        t = pi/2
    return points + [(s+r*sin(t-2*t*i/n), z+h-r+r*cos(t-2*t*i/n))
                     for i in range(n+1)]


def fan(wall, points, paint, out):
    m = wall.model
    p = [wall.pt(*q, out) for q in points]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], paint)


def skin(wall, ring, holes, paint, out, depth, z):
    """Brick face with real openings and reveals back to the inner wall."""
    m = wall.model
    flat = Model()
    flat.cap(ring, 0, paint, holes)
    for a, b, c, _ in flat.faces:
        m.tri(*[wall.pt(p[0], p[1], out) for p in (a, b, c)], paint)
    for path in [ring, *holes]:
        for a, b in zip(path, path[1:]+path[:1]):
            if path is ring and a[1] == b[1] == z:
                continue
            tint = paint if path is ring else DARK
            m.quad(wall.pt(*a, out-depth), wall.pt(*b, out-depth),
                   wall.pt(*b, out), wall.pt(*a, out), tint)


def hood(wall, s, z, w, h, rise, out, n, band=.3):
    """Darker brick arch, projecting from the wall."""
    m = wall.model
    a = outline(s, z, w, h, rise, n)[2:]
    b = outline(s, z, w+2*band, h+band, rise+(band if rise >= w/2 else .06), n)[2:]
    for i in range(n):
        m.quad(wall.pt(*a[i], out), wall.pt(*b[i], out),
               wall.pt(*b[i+1], out), wall.pt(*a[i+1], out), DARK)
        if m.detail:
            m.quad(wall.pt(*b[i], out), wall.pt(*b[i], out-.09),
                   wall.pt(*b[i+1], out-.09), wall.pt(*b[i+1], out), DARK)


def opening(wall, s, z, w, h, rise, occupied, out, n):
    m = wall.model
    pane = window("8c9691") if occupied else glass("3f4d57")
    if not m.detail:
        fan(wall, outline(s, z, w, h, rise, n), pane, out)
        return
    fan(wall, outline(s, z, w, h, rise, n), SASH, out)
    fan(wall, outline(s, z+.09, w-.18, h-.18, max(0, rise-.02) if rise < .6 else w/2-.09, n),
        pane, out+.03)
    wall.panel(s, z+h*.48, w-.14, .1, SASH, out+.06)
    for q in (.24, .72):
        wall.panel(s, z+h*q, w-.18, .035, SASH, out+.05)
    for x in (-1, 1):
        wall.panel(s+x*w/6, z+.07, .035, h-.14-rise*.35, SASH, out+.05)


def upper_front(m, wall):
    near = m.detail
    n = 8 if near else 4
    groups = ((0, BREAK, 0, BAYS[:3]), (BREAK, wall.length, .14, BAYS[3:]))
    for left, right, out, bays in groups:
        holes, faces = [], []
        for t, base in enumerate(TIERS):
            for s in bays:
                bay = BAYS.index(s)
                for level, z, h, rise in ((2*t, base+.42, 2.15, 0),
                                          (2*t+1, base+3.66, 2.12,
                                           WIDE/2 if t == 2 else .3)):
                    spec = (s, z, WIDE, h, rise)
                    holes.append(outline(*spec, n))
                    faces.append((spec, (bay, level) in LIT))
        ring = [(left, 5.9), (right, 5.9), (right, 26), (left, 26)]
        if near:
            skin(wall, ring, holes, ORANGE, out, .3+out, 5.9)
        else:
            skin(wall, ring, [], ORANGE, out, .3+out, 5.9)
        for spec, occupied in faces:
            opening(wall, *spec, occupied, -.25 if near else out+.04, n)
            s, z, w, h, rise = spec
            if rise:
                hood(wall, s, z, w, h, rise, out+.09, n)
        middle, width = (left+right)/2, right-left
        for t, base in enumerate(TIERS):
            # Stone sill course below each two-storey arcade.
            wall.box(middle, base+.2, width, .1, .2, STONE, out+.05)
            for s in bays:
                wall.panel(s, base+2.57, WIDE+.24, .28, STONE, out+.05)
                wall.panel(s, base+2.98, WIDE, .56, DARK, out+.04)
                if near:
                    wall.panel(s, base+3.09, WIDE-.24, .34, ORANGE, out+.07)
                    wall.box(s, base+3.55, WIDE+.12, .12, .11, STONE, out+.05)
            # Rough imposts catch neighbouring arches on the lower tiers.
            if t < 2:
                posts = [(bays[0]-WIDE/2-.32, .44)]
                posts += [((a+b)/2, b-a-WIDE-.12) for a, b in zip(bays, bays[1:])]
                posts += [(bays[-1]+WIDE/2+.3, .46)]
                for s, w in posts:
                    wall.box(s, base+5.2, w, .12, .42, STONE, out+.05)
                    if near:
                        wall.box(s, base+5.62, w*.66, .1, .15, STONE, out+.04)
        # Three-dimensional brick arcade, with taller slots over the pavilion.
        count = 9 if not out else 6
        pitch = width/count
        floor = 26.45 if not out else 26.3
        wall.box(middle, 26, width, .5, 2.12+out*1.3, ORANGE, out-.25)
        wall.box(middle, 25.94, width, .12, .15, DARK, out+.06)
        for i in range(count):
            s = left + (i+.5)*pitch
            h = 27.45-floor
            fan(wall, outline(s, floor, pitch*.55, h, pitch*.275, 6 if near else 2),
                brick("633a30"), out+.03)
            if near:
                hood(wall, s, floor, pitch*.55, h, pitch*.275, out+.1, 6, .1)
        wall.box(middle, 27.72, width+.05, .16, .13, DARK, out+.08)
        wall.box(middle, 28.12+out*1.3, width+.1, .66, .13, STONE, out-.2)
    # Cast tie-rod plates on the eastern piers.
    if near:
        for s in ((BAYS[0]+BAYS[1])/2, (BAYS[1]+BAYS[2])/2):
            for base in TIERS:
                z = base+3.2
                wall.panel(s, z-.55, .1, 1.1, BLACK, .08)
                for dz, r in ((-.25, .17), (.12, .28), (.42, .16)):
                    m.quad(wall.pt(s-r, z+dz, .1), wall.pt(s, z+dz-.16, .1),
                           wall.pt(s+r, z+dz, .1), wall.pt(s, z+dz+.16, .1), BLACK)


def storefront(m, wall):
    near = m.detail
    length = wall.length
    wall.panel(length/2, .88, length, 4.42, PANEL, -.27)
    # Paneled piers around a wide eastern group and the pavilion pair.
    for s, w in ((.36, .72), (6.93, .74), (11.12, .56)):
        wall.box(s, .9, w, .58, 4.25, IRON, -.02)
        if near:
            for z in (.95, 2.1, 3.25, 4.4, 4.98):
                wall.box(s, z, w+.08, .68, .12, IRON, -.02)
    for s in (2.69, 4.65, 9.05):
        if near:
            m.column(*wall.xy(s, .04), 1.4, .17, 3.4, IRON, 10, .145, cap=False)
            for z, w, h in ((.9, .46, .5), (4.72, .43, .16), (4.88, .52, .22)):
                wall.box(s, z, w, .46, h, IRON, .04)
        else:
            wall.box(s, .9, .32, .32, 4.2, IRON, .04)
    openings = ((1.63, 1.7), (3.67, 1.5), (5.63, 1.52), (8.1, 1.42), (9.97, 1.4))
    for i, (s, w) in enumerate(openings):
        wall.panel(s, 3.7, w, 1.2, window("9d8c6b") if i in (1, 3) else glass("46525a"), -.2)
        door = i in (0, 3, 4)
        wall.panel(s, 1.08 if door else 1.65, w, 2.4 if door else 1.8,
                   glass("35434b"), -.2)
        if near:
            wall.panel(s, 3.7, .06, 1.2, IRON, -.16)
            wall.panel(s, 4.27, w, .06, IRON, -.16)
            if door:
                wall.panel(s, 1, .1, 2.5, IRON, -.15)
                wall.panel(s, 1, w, .62, IRON, -.16)
    wall.box(length/2, 5.12, length, .62, .48, IRON, -.02)
    wall.box(length/2, 5.6, length+.05, .86, .32, IRON, .05)

    # Loading platform, now an entrance terrace with a slim guardrail.
    wall.box(length/2, -.3, length, 2.04, 1.2, metal("62676a"), .73, top="8c8e8c")
    if near:
        for i in range(3):
            wall.box(.75, -.3, 1.3, .3, .95-i*.28, "8b8d8a", 1.9+i*.3)
        for z in (1.18, 1.45, 1.72, 1.98):
            m.wire(wall.pt(1.5, z, 1.68), wall.pt(length-.08, z, 1.68), .018, BLACK)
        for i in range(7):
            s = 1.5+i*(length-1.58)/6
            m.beam(wall.pt(s, .9, 1.68), wall.pt(s, 2, 1.68), .03, BLACK, 4)

    # The surveyed street canopy falls gently toward the curb.
    a, b, c, d = (wall.pt(s, z, out) for s, z, out in
                  ((0, 6, .1), (0, 5.42, 3.05), (length, 5.42, 3.05), (length, 6, .1)))
    m.quad(d, c, b, a, standing_seam("747c7b"))
    low = [(x, y, z-.12) for x, y, z in (a, b, c, d)]
    m.quad(*low, metal("4e5656"))
    m.quad(low[1], b, c, low[2], IRON)
    m.quad(low[0], a, b, low[1], IRON)
    m.quad(d, low[3], low[2], c, IRON)
    if near:
        for i in range(7):
            s = .12+i*(length-.24)/6
            m.beam(wall.pt(s, 5.78, .12), wall.pt(s, 5.22, 2.98), .055, IRON, 4)
        for s in (.35, 4.71, 6.92, length-.35):
            m.wire(wall.pt(s, 8.6, .18), wall.pt(s, 5.52, 2.8), .022, BLACK)
        for s in (1.63, 8.1):
            wall.panel(s, 3.38, .5, .12, lit("ffd59a"), .02)


def fire_escape(m, wall):
    # Balconies join one eastern bay to the first pavilion bay.
    left, right, depth = 4.92, 8.85, 1.08
    levels = [base+z for base in TIERS for z in (.18, 3.43)]
    for i, z in enumerate(levels):
        wall.box((left+right)/2, z, right-left, depth-.16, .07, BLACK, .16+(depth-.16)/2)
        if not m.detail:
            continue
        for h in (.36, .68, 1):
            for p, q in (((left, .14), (left, depth)), ((left, depth), (right, depth)),
                         ((right, depth), (right, .14))):
                m.wire(wall.pt(p[0], z+h, p[1]), wall.pt(q[0], z+h, q[1]), .018, BLACK)
        for j in range(6):
            s = left+(right-left)*j/5
            m.wire(wall.pt(s, z, depth), wall.pt(s, z+1, depth), .02, BLACK)
        for s in (left+.2, right-.2):
            m.beam(wall.pt(s, z, depth-.1), wall.pt(s, z-.7, .16), .025, BLACK, 4)
        if i < len(levels)-1:
            top = levels[i+1]
            for out in (.45, .9):
                m.beam(wall.pt(5.7, z+.07, out), wall.pt(7.9, top, out), .035, BLACK, 4)
            for j in range(1, 11):
                t = j/11
                s, h = 5.7+2.2*t, z+.07+(top-z-.07)*t
                m.wire(wall.pt(s, h, .45), wall.pt(s, h, .9), .025, BLACK)
    if m.detail:
        # Gooseneck ladder over the parapet.
        for s in (5.05, 5.45):
            m.wire(wall.pt(s, levels[-1], .42), wall.pt(s, 29, .42), .025, BLACK)
        for i in range(18):
            z = levels[-1]+.4+i*.33
            m.wire(wall.pt(5.05, z, .42), wall.pt(5.45, z, .42), .017, BLACK)


def rear(m):
    wall = m.wall((W, S), (E, S))
    for floor in range(7):
        z = 1.2 if not floor else TIERS[(floor-1)//2]+(.45 if floor % 2 else 3.6)
        for bay in range(4):
            s = 1.55+bay*2.76
            on = (floor, bay) in ((1, 2), (3, 0), (4, 3), (6, 1))
            wall.panel(s, z, 1.2, 2, window("8c9691") if on else glass("3f4d57"), .04)
            if m.detail:
                wall.panel(s, z+.96, 1.2, .08, SASH, .08)
                wall.box(s, z-.15, 1.42, .16, .15, STONE, .05)
                wall.panel(s, z+2, 1.42, .24, DARK, .06)


def roof(m):
    near = m.detail
    m.cap([(W, S), (E, S), (E, N-.3), (W, N-.3)], ROOF, PAVING)
    # Low side and rear parapets, close to the 2017 roof returns.
    for x, y, w, d, h in ((E-.17, -.2, .34, 25, .28), (0, S+.17, 10.72, .34, .3),
                          (W+.12, -8.2, .24, 8.5, .8), (W+.12, 8.7, .24, 6.8, .9)):
        m.box(x, y, ROOF, w, d, h, SIDE, top=STONE, bottom=False)
    # Broad stair and mechanical house, with its smaller lift overrun.
    m.box(-2.35, .85, ROOF, 6.6, 8.7, 2.5, STUCCO, top=ROOFING, bottom=False)
    m.box(-2.35, .85, ROOF+2.5, 6.8, 8.9, .1, BLACK, top=ROOFING)
    m.box(-2.45, 1, ROOF+2.6, 3, 3.8, 2.8, "7c7f80", top="8b8d8c", bottom=False)
    front = m.wall((.95, 5.2), (-5.65, 5.2))
    side = m.wall((.95, -3.5), (.95, 5.2))
    front.panel(2.3, ROOF+.12, 3.4, 2.05, glass("41535d"), .04)
    side.panel(6.65, ROOF+.12, 2.2, 2.05, window("928b75"), .04)
    if near:
        for i in range(5):
            front.panel(.6+i*.85, ROOF+.1, .08, 2.1, BLACK, .08)
        for s in (5.55, 6.65, 7.75):
            side.panel(s, ROOF+.1, .08, 2.1, BLACK, .08)
        m.column(-3.1, -.55, 32.7, .16, .75, metal("a5a9a8"), 8)
        m.box(-5.1, -2.5, 29.9, .75, .75, 1.6, "7b8182", bottom=False)
    # Privacy fence between the two terraces and beside the condenser yard.
    m.box(3.18, 2.45, ROOF, 4.35, .12, 1.45, "755a46", bottom=False)
    m.box(-1.72, -8.1, ROOF, .1, 9, 1.35, "5d5f5f", bottom=False)
    m.box(-3.75, -8.15, ROOF, 3.7, 8.7, .04, "696d6e", bottom=False)
    for i in range(6):
        y = -4.75-i*1.45
        for x in (-4.85, -2.85):
            m.box(x, y, ROOF+.04, .85, .9, .75, "868c8d", bottom=False)
            if near:
                m.column(x, y, ROOF+.79, .32, .035, "424a4d", 10)
                m.column(x, y, ROOF+.825, .1, .02, "8e9493", 6)
    # A bench, table and outdoor kitchen on the street terrace.
    m.box(-3.4, 8, ROOF, 1.1, 2.6, .68, "685342", bottom=False)
    m.box(3.3, 11, ROOF, 2.7, .75, .95, "8b7864", top="c8c1b3", bottom=False)
    m.box(4.95, 9.8, ROOF, .7, 2.2, 1.35, "71804f", bottom=False)
    m.box(-.75, -5.25, ROOF, .8, 1.6, .65, "d8d8d2", bottom=False)
    m.box(2.7, -2.5, ROOF, 1.6, .8, .7, "7b6552", bottom=False)
    if near:
        # Square terrace slabs, kept clear of the bulkhead and equipment.
        joint = "9b9282"
        for i in range(1, 6):
            x = 1.1+i*.72
            m.box(x, -.2, ROOF, .035, 24.8, .012, joint, bottom=False)
        for i in range(34):
            y = -12.1+i*.72
            left = -1.6 if y < -3.6 else 1.1 if y < 5.3 else -5.4
            m.box((left+5.3)/2, y, ROOF, 5.3-left, .035, .012, joint, bottom=False)
        for i in range(1, 9):
            m.box(1.1-i*.72, 8.65, ROOF, .035, 6.6, .012, joint, bottom=False)
        for x, y in ((4.9, -6.8), (4.9, .3), (4.9, -11.4), (-.8, -10.9)):
            m.box(x, y, ROOF, .6, .6, .5, "54585a", top="4b3d32", bottom=False)
            m.ellipsoid(x, y, ROOF+.78, .38, .38, .42, "6b7d4b", 7, 4)
        for z in (.55, .85, 1.12):
            m.wire((E-.17, -12.4, ROOF+z), (E-.17, 11.8, ROOF+z), .016, BLACK)
            m.wire((-1.5, S+.17, ROOF+z), (E-.17, S+.17, ROOF+z), .016, BLACK)
        for i in range(14):
            y = -12.4+i*24.2/13
            m.wire((E-.17, y, ROOF+.25), (E-.17, y, ROOF+1.12), .023, BLACK)


def build(m):
    # The open east wall is blank brick. Its west neighbour shares the front.
    body = [(W, S), (E, S), (E, N-.3), (W, N-.3)]
    m.prism(body, -.3, ROOF, SIDE, cap=False)
    front = m.wall((E, N), (W, N))
    storefront(m, front)
    upper_front(m, front)
    fire_escape(m, front)
    rear(m)
    roof(m)
