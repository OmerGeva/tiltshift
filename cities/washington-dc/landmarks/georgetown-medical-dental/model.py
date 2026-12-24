"""Georgetown's Medical-Dental Building: an H of slate-roofed brick ranges.

Local axes follow the surveyed walls. The long spine runs north to south and
ends in a columned front at each side.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, brass, circle, glass, metal, shingle, warm, washed, window

PLACE = dict(
    name="Georgetown University Medical-Dental Building",
    at=[-77.0769907, 38.9119],
    angle=-1.85,
    group="landmark",
    detail=58,
    replace=[[4.45, -2.2, 16.4, 57]],
    view=[4.5, 0, 9, 17.9, 52, 158],
)

W, E = -3.8, 12.7                 # spine walls
MID = (W + E)/2
SOUTH, NORTH = -31.49, 26.99      # gable ends of the spine
FAR_W, FAR_E = -38.87, 48.08      # outer ends of the four wings
WINGS = [(-30.74, -18.33), (11.55, 24.03)]
PORCH = (-2.55, 12.02, 29.55)     # west, east and north faces of the portico
BASE, EAVE, PITCH = -5.6, 17.1, .72
STOREY, SILL = 4.22, .85
STEP = .12                        # door sill, just clear of the terrain snap at zero
BELT, UPPER = 4.45, 13.32         # stone courses
BAYS = 13                         # windows along a wing, a dormer on every other
STUBS = [(-30.7, 4.05, 11.55), (39.7, 4.02, 11.55), (-30.7, -18.33, -10.92)]

RED = brick("93523f")
STONE = ashlar("d8cfbb")
TRIM = "d9d1bf"
SHADE = "c4beb0"
SLATE = shingle("5b6a74")
WHITE = "e6e4dc"
BRIGHT = washed("e9e6dc")          # the floodlit cupola
IRON = metal("2b3033")
LEAD = metal("8b9699")
OAK = "7d5530"
LOUVRE = "5d6466"
CONCRETE = "bdb299"
DARK = [glass("36444c"), glass("3d4b52"), glass("313f48")]
LIT = [window("51534e"), warm("55534c")]


def pane(i, floor, bay):
    """A few occupied rooms, the same at both scales."""
    n = (i*37 + floor*53 + bay*29 + floor*bay*17) % 23
    return LIT[n % 2] if n < 4 else DARK[n % 3]


def opening(w, s, floor, paint, width=1.3):
    """Sash window with a splayed stone head and a sill."""
    z, h = floor*STOREY+SILL, 2.4 if floor < 3 else 2.2
    if not w.model.detail:
        w.panel(s, z, width, h+.3, TRIM, .04)
        w.panel(s, z, width, h, paint, .09)
        return
    a, b, top = width/2+.04, width/2+.2, z+h
    w.model.quad(w.pt(s-a, top, .06), w.pt(s+a, top, .06),
                 w.pt(s+b, top+.4, .06), w.pt(s-b, top+.4, .06), TRIM)
    w.panel(s, z-.14, width+.3, .14, TRIM, .1)
    w.panel(s, z, width, h, WHITE, .05)
    w.panel(s, z+.07, width-.16, h-.14, paint, .09)
    w.panel(s, z+h*.5-.04, width-.16, .08, WHITE, .12)
    w.panel(s, z+.07, .05, h-.14, WHITE, .12)


def storeys(i, w, count, skip=()):
    for floor in range(4):
        for bay in range(count):
            s = w.length*(bay+.5)/count
            x, y = w.xy(s)
            if any(abs(x-a) < 2.2 and min(abs(y-b), abs(y-c)) < .4 for a, b, c in skip):
                continue
            opening(w, s, floor, pane(i, floor, bay))


def courses(m, w):
    c = w.length/2
    w.panel(c, BELT-.17, w.length, .34, TRIM, .12)
    w.panel(c, EAVE-.7, w.length, .58, SHADE if m.detail else WHITE, .1)
    if m.detail:
        w.panel(c, UPPER, w.length, .18, TRIM, .08)
        w.panel(c, BASE, w.length, .35-BASE, STONE, .05)
        n = max(1, round(w.length/.9))
        for j in range(n):
            w.panel(w.length*(j+.5)/n, EAVE-.56, .32, .3, WHITE, .24)


def gable(m, a, b, rise, front=False):
    """Brick pediment inside a white raking cornice."""
    w = m.wall(a, b)
    c = w.length/2
    m.tri(w.pt(0, EAVE), w.pt(w.length, EAVE), w.pt(c, EAVE+rise), RED)
    r = .26 if front else .2
    for u in (0, w.length):
        m.beam(w.pt(u, EAVE-.12, .2), w.pt(c, EAVE+rise-.12, .2), r, WHITE, 4)
    if not front:
        return
    w.box(c, EAVE-.28, w.length+.5, .45, .3, WHITE, .2)
    if m.detail:
        for u, side in ((0, 1), (w.length, -1)):
            for j in range(1, 11):
                t = j/11
                w.box(u+side*c*t, EAVE+rise*t-.62, .28, .24, .24, WHITE, .14)
    # Round vent with four keyed blocks.
    z, n = EAVE+rise*.42, 12 if m.detail else 8
    for radius, paint, out in ((.92, TRIM, .06), (.62, LOUVRE, .1)):
        ring = [w.pt(c+radius*cos(tau*j/n), z+radius*sin(tau*j/n), out) for j in range(n)]
        for p, q in zip(ring[1:], ring[2:]):
            m.tri(ring[0], p, q, paint)
    if m.detail:
        for u, v in ((-.88, 0), (.88, 0), (0, -.88), (0, .88)):
            w.panel(c+u, z+v-.18, .36, .36, TRIM, .08)


def dormer(m, x, y, side):
    """Narrow louvred dormer rising from the eave. side is +1 facing north."""
    half, front, wallh, peak = .78, .25, 2, 2.75
    def p(u, back, h):
        return (x-side*u, y-side*back, EAVE+h)
    low, high, foot = wallh/PITCH, peak/PITCH, front*PITCH
    a, b = p(-half, front, foot), p(half, front, foot)
    c, d, top = p(half, front, wallh), p(-half, front, wallh), p(0, front, peak)
    m.quad(a, b, c, d, WHITE)
    m.tri(d, c, top, WHITE)
    m.tri(b, p(half, low, wallh), c, SLATE)
    m.tri(p(-half, low, wallh), a, d, SLATE)
    over = front-.2
    m.quad(p(half+.16, over, wallh-.1), p(half+.16, low, wallh-.1),
           p(0, high, peak+.06), p(0, over, peak+.06), SLATE)
    m.quad(p(-half-.16, low, wallh-.1), p(-half-.16, over, wallh-.1),
           p(0, over, peak+.06), p(0, high, peak+.06), SLATE)
    w = m.wall(a[:2], b[:2])
    if m.detail:
        w.arch(half, EAVE+.45, .74, 1.4, LOUVRE, .05, 5)
        for u in (0, 2*half):
            m.beam(w.pt(u, EAVE+wallh-.02, .1), w.pt(half, EAVE+peak-.02, .1), .09, WHITE, 4)
        w.panel(half, EAVE+wallh-.14, 2*half+.2, .16, WHITE, .1)
    else:
        w.panel(half, EAVE+.45, .74, 1.3, LOUVRE, .05)


def roofs(m):
    half = (E-W)/2
    r = half*PITCH
    top, o, end = EAVE+r, .35, .4
    for sign, x in ((-1, W), (1, E)):
        a, b = (x+sign*o, SOUTH-end, EAVE-o*PITCH), (x+sign*o, NORTH+end, EAVE-o*PITCH)
        c, d = (MID, NORTH+end, top), (MID, SOUTH-end, top)
        m.quad(*((a, b, c, d) if sign > 0 else (b, a, d, c)), SLATE)
    gable(m, (W, SOUTH), (E, SOUTH), r, True)
    gable(m, (E, NORTH), (W, NORTH), r, True)
    for k, (south, north) in enumerate(WINGS):
        y, deep = (south+north)/2, (north-south)/2
        rise = deep*PITCH
        for sign, inner, far in ((-1, W, FAR_W), (1, E, FAR_E)):
            # Equal pitches put the ridge exactly on the slope of the spine.
            tip = (inner-sign*deep, y, EAVE+rise)
            ridge = (far+sign*.3, y, EAVE+rise)
            for face, edge in ((-1, south), (1, north)):
                q = [(inner+sign*o, edge+face*o, EAVE-o*PITCH),
                     (far+sign*.3, edge+face*o, EAVE-o*PITCH), ridge, tip]
                m.quad(*(q if sign*face < 0 else q[::-1]), SLATE)
            gable(m, *(((far, north), (far, south)) if sign < 0 else
                       ((far, south), (far, north))), rise)
            step = abs(far-inner)/BAYS
            for face, edge in ((-1, south), (1, north)):
                for j in range(6):
                    # Roof housings take the place of these two dormers.
                    if (k, sign, face, j) in ((1, -1, -1, 0), (0, 1, -1, 5)):
                        continue
                    dormer(m, inner+sign*(2*j+1.5)*step, edge, face)
    if m.detail:
        m.beam((MID, SOUTH-end, top+.04), (MID, NORTH+end, top+.04), .12, LEAD, 4)


def balustrade(m, w, z, posts, height=.95, gap=.45):
    """Rails, square posts with small urns, and turned balusters."""
    c = w.length/2
    w.box(c, z, w.length, .26, .16, TRIM, -.18)
    w.box(c, z+height-.16, w.length, .3, .16, TRIM, -.18)
    for s in posts:
        w.box(s, z, .5, .5, height+.06, TRIM, -.18)
        if m.detail:
            x, y = w.xy(s, -.18)
            m.column(x, y, z+height+.06, .1, .22, TRIM, 6, .22, cap=False)
            m.column(x, y, z+height+.28, .22, .42, TRIM, 6, .04)
    if m.detail:
        n = round(w.length/gap)
        for j in range(n):
            x, y = w.xy((j+.5)*w.length/n, -.18)
            m.column(x, y, z+.16, .1, height-.32, TRIM, 4, .06, cap=False)


def square(m, y, half):
    return m.walls([(MID-half, y-half), (MID+half, y-half),
                    (MID+half, y+half), (MID-half, y+half)])


def cupola(m):
    """Square stage, open octagonal belfry and dome over the north crossing."""
    y = sum(WINGS[1])/2
    z = EAVE+(E-W)/2*PITCH+.75
    m.box(MID, y, z-3.4, 4.6, 4.6, 3.4, RED, top=False, bottom=False)
    m.box(MID, y, z, 5, 5, .25, BRIGHT)
    for w in square(m, y, 2.4):
        balustrade(m, w, z+.25, (.18,) if m.detail else (), .85, .4)
    m.box(MID, y, z+.25, 3.4, 3.4, 3.75, BRIGHT, top=False, bottom=False)
    for w in square(m, y, 1.7):
        if m.detail:
            w.arch(1.7, z+1, 1.5, 2.5, TRIM, .05, 8)
        w.arch(1.7, z+1.1, 1.2, 2.25, DARK[2], .09, 8 if m.detail else 3)
    z += 4
    m.box(MID, y, z, 3.8, 3.8, .28, BRIGHT)
    for w in square(m, y, 1.75):
        balustrade(m, w, z+.28, (.18,) if m.detail else (), .75, .4)
    z += .28
    m.column(MID, y, z, 1.32, .75, BRIGHT, 8, phase=pi/8)
    if m.detail:
        corners = circle(MID, y, 1.16, 8, pi/8)
        for x, v in corners:
            m.column(x, v, z+.75, .19, 2.15, BRIGHT, 6, .16, cap=False)
        for w in m.walls(corners):
            # Spandrels leave each arch open to the sky.
            c, r, crown = w.length/2, w.length/2-.14, z+2.9
            for side in (-1, 1):
                for j in range(3):
                    t, u = pi/2*j/3, pi/2*(j+1)/3
                    m.quad(w.pt(c+side*r*cos(t), crown-r+r*sin(t)),
                           w.pt(c+side*r*cos(t), crown), w.pt(c+side*r*cos(u), crown),
                           w.pt(c+side*r*cos(u), crown-r+r*sin(u)), BRIGHT) if side < 0 else \
                        m.quad(w.pt(c+side*r*cos(u), crown), w.pt(c+side*r*cos(t), crown),
                               w.pt(c+side*r*cos(t), crown-r+r*sin(t)),
                               w.pt(c+side*r*cos(u), crown-r+r*sin(u)), BRIGHT)
    else:
        m.column(MID, y, z+.75, 1.25, 2.15, BRIGHT, 8, cap=False, phase=pi/8)
        for w in m.walls(circle(MID, y, 1.25, 8, pi/8)):
            w.panel(w.length/2, z+.85, .56, 1.7, DARK[1], .03)
    m.column(MID, y, z+2.9, 1.52, .35, BRIGHT, 8, phase=pi/8)
    m.dome(MID, y, z+3.25, 1.22, 1.6, BRIGHT, 12 if m.detail else 8, 4 if m.detail else 2)
    gold = brass("b99a5e")
    m.beam((MID, y, z+4.8), (MID, y, z+6.7), .06, gold, 4)
    a, b = (MID-.42, y, z+6.15), (MID+.42, y, z+6.15)
    if m.detail:
        m.beam(a, b, .06, gold, 4)
    else:
        m.wire(a, b, .06, gold)


def doorway(m, w, s, out):
    """Round-headed pair of glazed oak doors in a rusticated arch."""
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, STEP, 2.15, 3.7, TRIM, out+.03, n)
    w.arch(s, STEP, 1.8, 3.48, OAK, out+.06, n)
    if not m.detail:
        w.panel(s, .5, 1.1, 1.9, LIT[1], out+.1)
        return
    for u in (-.4, .4):
        w.panel(s+u, .55, .5, 1.75, LIT[1], out+.1)
    # Fanlight above the transom.
    centre = w.pt(s, 2.66, out+.1)
    for j in range(5):
        a, b = pi*(j+.08)/5, pi*(j+.92)/5
        m.tri(centre, w.pt(s+.72*cos(a), 2.66+.72*sin(a), out+.1),
              w.pt(s+.72*cos(b), 2.66+.72*sin(b), out+.1), DARK[0])


def order(m, w, spots, out, foot, head, r):
    """Tapered columns with a plain flared capital."""
    n = 10 if m.detail else 5
    for s in spots:
        x, y = w.xy(s, out)
        m.column(x, y, foot, r, head-foot, STONE, n, r*.84, cap=False)
        if m.detail:
            m.column(x, y, foot, r*1.28, .22, STONE, n)
            m.column(x, y, head-.72, r*.88, .58, TRIM, 8, r*1.3)
            w.box(s, head-.14, r*2.7, r*2.7, .14, TRIM, out)


def railing(m, w, a, b, z, out):
    if not m.detail:
        return
    for h in (.14, .98):
        m.beam(w.pt(a, z+h, out), w.pt(b, z+h, out), .035, IRON, 3)
    n = max(2, round((b-a)/.3))
    for j in range(n+1):
        s = a+(b-a)*j/n
        w.panel(s, z, .035, .98, IRON, out)


def joints(m, w, out, spots):
    """Rusticated courses, stopped short of each arch."""
    if not m.detail:
        return
    edges = [0]+[q for s in spots for q in (s-1.1, s+1.1)]+[w.length]
    for j in range(1, 7):
        for a, b in zip(edges[::2], edges[1::2]):
            w.panel((a+b)/2, j*.55, b-a, .045, SHADE, out)


def north_front(m):
    """Free-standing portico above an arcaded stone base."""
    west, east, y = PORCH
    foot, head, top = 4.7, 12.45, 13.75
    m.prism([(west, NORTH), (east, NORTH), (east, y), (west, y)], BASE, foot, STONE)
    w = m.wall((east, y), (west, y))
    n = w.length
    spots = [.55+(n-1.1)*j/5 for j in range(6)]
    doors = [(a+b)/2 for a, b in zip(spots, spots[1:])]
    w.panel(n/2, foot-.3, n, .3, TRIM, .1)
    joints(m, w, .04, doors)
    for s in doors:
        doorway(m, w, s, .02)
    order(m, w, spots, -.52, foot, head, .4)
    for a, b in zip(spots, spots[1:]):
        railing(m, w, a+.5, b-.5, foot, -.45)
    x, v = (west+east)/2, (NORTH+y)/2
    m.box(x, v, head, east-west, y-NORTH, top-head, TRIM)
    m.box(x, v+.1, top, east-west+.7, y-NORTH+.5, .3, STONE, top="8d9290")
    if m.detail:
        w.panel(n/2, head+.38, n, .06, SHADE, .04)
    z = top+.3
    balustrade(m, w, z, spots)
    if m.detail:
        for side in (m.wall((east, NORTH), (east, y)), m.wall((west, y), (west, NORTH))):
            balustrade(m, side, z, ())
    back = m.wall((E, NORTH), (W, NORTH))
    # Pilasters answer the end columns.
    for s in (E-east+.5, E-west-.5):
        back.box(s, foot, .7, .3, head-foot, STONE, .15)
    for floor in range(1, 4):
        for bay, s in enumerate(doors):
            opening(back, s+E-east, floor, pane(12, floor, bay))
    for s in (doors[1]+doors[2])/2, (doors[2]+doors[3])/2:
        m.light(*w.xy(s, .5), 2.9, 5, "ffc988", m.detail)


def south_front(m):
    """Plaza front: shallow attached order over five arched doors."""
    w = m.wall((W, SOUTH), (E, SOUTH))
    n, c = w.length, w.length/2
    foot, head, top = 4.62, 12.45, 13.35
    wide, out = n-.9, .85
    w.box(c, BASE, wide, out, foot-BASE, STONE, out/2)
    w.box(c, foot-.28, wide+.16, .2, .28, TRIM, out)
    # The map's broad terrain drops about 2.6 m here, so steps meet the plaza.
    count = 9 if m.detail else 2
    for j in range(count+1):
        deep = 1.2+3.24*j/count
        w.box(c, BASE, wide+.8, deep, STEP-2.7*j/count-BASE, STONE, out+deep/2)
    spots = [.95+(n-1.9)*j/5 for j in range(6)]
    doors = [(a+b)/2 for a, b in zip(spots, spots[1:])]
    if m.detail:
        face = m.wall(w.xy(.45, out), w.xy(n-.45, out))
        joints(m, face, .04, [s-.45 for s in doors])
    for s in doors:
        doorway(m, w, s, out+.02)
    order(m, w, spots, .44, foot, head, .35)
    w.box(c, head, wide, .85, top-head, TRIM, .425)
    w.box(c, top, wide+.5, 1.15, .28, STONE, .575)
    railing(m, w, .55, n-.55, top+.28, 1)
    for floor in range(1, 4):
        for bay, s in enumerate(doors):
            opening(w, s, floor, pane(2, floor, bay))
    for s in (doors[1]+doors[2])/2, (doors[2]+doors[3])/2:
        m.light(*w.xy(s, out+.5), 2.9, 5, "ffc988", m.detail)


def services(m):
    """Later stair towers, roof housings and vents."""
    for x, a, b in STUBS:
        w, top = 2.98, 16.2
        m.box(x, (a+b)/2, BASE, w, b-a, top-BASE, CONCRETE, top="7b7465", bottom=False)
        near, out = (b, a) if a > 0 else (a, b)
        ends = m.wall((x-w/2, out), (x+w/2, out)) if a > 0 else m.wall((x+w/2, out), (x-w/2, out))
        ends.panel(w/2, .8, w-.9, top-2, DARK[2], .05)
        for side in (m.wall((x+w/2, a), (x+w/2, b)), m.wall((x-w/2, b), (x-w/2, a))):
            for floor in range(4 if m.detail else 1):
                side.panel(side.length/2, .3+floor*4.05, side.length-1,
                           3 if m.detail else 15.15, RED, .05)
        if m.detail:
            for floor in range(1, 4):
                ends.panel(w/2, floor*4.05, w-.9, .16, CONCRETE, .08)
            # Pale plenum between the tower and the eave.
            m.box(x+.35, near-.75 if a > 0 else near+.75, top, 1.2, 1.3, 1.5, LEAD)
    # Masonry housings on the south slopes.
    for x, y, w, d, h in ((-5.4, 13.8, 3.2, 4.5, 3.3), (45.1, -28.6, 4.6, 3.9, 3.1)):
        m.box(x, y, EAVE-.4, w, d, h+.4, STONE, top="4c5558")
    if m.detail:
        m.box(45.3, -28.2, EAVE+3.1, 1.6, 1.4, .6, LEAD)
        for x in (39.3, 41.6):
            m.box(x, -28.2, EAVE+1.5, .9, .9, 1.1, WHITE)
        for x, y in ((8.6, 4.5), (8.7, -7), (6.9, -10)):
            m.column(x, y, EAVE+(E-x)*PITCH-.4, .42, 1.1, LEAD, 8)


def build(m):
    (s0, s1), (n0, n1) = WINGS
    ring = [(FAR_W, s0), (W, s0), (W, SOUTH), (E, SOUTH), (E, s0), (FAR_E, s0),
            (FAR_E, s1), (E, s1), (E, n0), (FAR_E, n0), (FAR_E, n1), (E, n1),
            (E, NORTH), (W, NORTH), (W, n1), (FAR_W, n1), (FAR_W, n0), (W, n0),
            (W, s1), (FAR_W, s1)]
    m.prism(ring, BASE, EAVE, RED, cap=False)
    for i, w in enumerate(m.walls(ring)):
        courses(m, w)
        if i in (2, 12):          # the two columned fronts
            continue
        if w.length > 33:
            storeys(i, w, BAYS, STUBS)
        elif w.length > 25:
            storeys(i, w, 11)
        elif w.length > 5:
            storeys(i, w, 4)
        elif w.length > 2:
            for floor in range(4):
                opening(w, w.length/2, floor, DARK[floor % 3], .95)
    roofs(m)
    cupola(m)
    north_front(m)
    south_front(m)
    services(m)
