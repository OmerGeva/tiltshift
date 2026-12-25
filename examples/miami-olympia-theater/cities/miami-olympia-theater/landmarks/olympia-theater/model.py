"""The Olympia Theater and Office Building, East Flagler Street, Miami.

Flagler Street is on the negative Y side. SE 2nd Avenue is on negative X,
where the theater wing continues away from the office block along +Y.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, ceramic, circle, edges, glass, metal, warm, washed

FOOTPRINT = [(-15.5, -9.4), (15.2, -9.4), (15.2, 11.1), (20.3, 11.1), (20.3, 12.5),
             (30.5, 12.5), (30.5, 41.6), (14.5, 41.6), (14.5, 40), (-15.5, 40)]

MARQUEE = [(-5.7, -13), (5.7, -13), (5.7, -9.4), (-5.7, -9.4)]

PLACE = dict(name="Olympia Theater", at=[-80.190479065, 25.774070921],
             group="attraction", angle=181.9, view=[-4, 4, 17, 19.15, 57, 229],
             detail=60, replace=[FOOTPRINT, MARQUEE],
             lot=dict(surface="plaza", ground=[
                 (-16.4, -10.4), (-6.1, -10.4), (-6.1, -13.3), (6.1, -13.3), (6.1, -10.4), (15.9, -10.4), (15.9, 10.4), (21, 10.4), (21, 11.8),
                 (31.2, 11.8), (31.2, 42.3), (13.8, 42.3), (13.8, 40.8), (-16.4, 40.8)]))

BRICK = brick("a26f55")
SHADE = brick("8d5e48")
TERRA = ashlar("e3d2b1")
TRIM = ceramic("eddfc2")
FRIEZE = ashlar("cdb890")
STUCCO = "cdb2a2"
COPING = "d8cdbb"
GRANITE = ashlar("77736f")
GLASS = glass("3d4b55")
SHOP = glass("36454d")
FRAME = "e6dcc8"
IRON = metal("38393a")
ROOF = "b5b1a8"
TAR = "55555a"
UNIT = metal("a9afb0")
DARK = "3b3d40"
LAMP = "f0c98b"

W, E, N = -15.15, 15.1, -9.1      # office wall planes
S1, S2, STEP = 6.6, 9.35, -2.6    # its stepped south side
RIDGE = 24


def slab(m, a, b, z, za, zb, tint):
    """One upright wall panel with its own height at each end."""
    m.quad((*a, z), (*b, z), (*b, zb), (*a, za), tint)


def curb(m, a, b, za, zb, h, tint, w=.34):
    """Parapet above a roof edge. The roof lies to the left of a to b."""
    length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    nx, ny = -(b[1]-a[1])/length*w, (b[0]-a[0])/length*w
    c, d = (a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny)
    slab(m, a, b, za, za+h, zb+h, tint)
    m.quad((*a, za+h), (*b, zb+h), (*d, zb+h), (*c, za+h), COPING)
    m.quad((*d, zb), (*c, za), (*c, za+h), (*d, zb+h), tint)


def gable(face, s, z, outline, tint, out=.1, thick=.5, coping=TRIM):
    """Curved gable. Outline is half the profile, from the shoulder to the crest."""
    m = face.model
    pts = [(-x, h) for x, h in outline]+[(x, h) for x, h in outline[::-1] if x]
    for (x, h), (u, k) in zip(pts, pts[1:]):
        a, b = s+x, s+u
        if u-x > .01:
            m.quad(face.pt(a, z, out), face.pt(b, z, out), face.pt(b, k, out), face.pt(a, h, out), tint)
            m.quad(face.pt(b, z, out-thick), face.pt(a, z, out-thick),
                   face.pt(a, h, out-thick), face.pt(b, k, out-thick), tint)
        m.quad(face.pt(a, h, out+.12), face.pt(b, k, out+.12),
               face.pt(b, k, out-thick), face.pt(a, h, out-thick), coping)
        if m.detail:
            m.quad(face.pt(a, h-.2, out+.12), face.pt(b, k-.2, out+.12),
                   face.pt(b, k, out+.12), face.pt(a, h, out+.12), coping)


def urn(m, x, y, z, h):
    if m.detail:
        m.lathe(x, y, [(.17, z), (.1, z+.2*h), (.25, z+.55*h), (.1, z+.8*h), (0, z+h)], TRIM, 6)
    else:
        m.column(x, y, z, .2, h, TRIM, 4, 0)


def sash(face, s, z, w, h, on):
    """One over one timber window, with a masonry sill."""
    if face.model.detail:
        face.panel(s, z-.07, w+.2, h+.14, FRAME, .03)
        face.box(s, z-.24, w+.34, .24, .17, TERRA, .06)
    face.panel(s, z, w, h, warm("a5977b") if on else GLASS, .07)
    if face.model.detail:
        face.panel(s, z+h*.49, w, .08, FRAME, .1)


def headpiece(face, s, z, w):
    """Shaped terra cotta window head with a plain shield."""
    m = face.model
    face.panel(s, z, w+.5, .3, TERRA, .1)
    if m.detail:
        gable(face, s, z+.3, [(w/2+.1, z+.42), (w/2-.12, z+.75), (.32, z+.9), (0, z+1.2)], TERRA, .11, .1)
        face.panel(s, z+.32, .42, .55, FRIEZE, .19)
        for side in (-1, 1):
            face.panel(s+side*(w/2+.16), z-2, .17, 2, TERRA, .09)
    else:
        m.tri(face.pt(s-w/2, z+.3, .1), face.pt(s+w/2, z+.3, .1), face.pt(s, z+1.15, .1), TERRA)


def office_bays(face, bays, side, floors=range(2, 11)):
    for f in floors:
        z = {2: 6.05, 10: 31.85}.get(f, 9.5+(f-3)*3.17)
        for i, (s, w) in enumerate(bays):
            on = (side*41+i*i*13+f*f*29+i*f*7) % 31 < 5
            sash(face, s, z, w, 1.78, on)
            if f == 10:
                headpiece(face, s, z+1.84, w)


def belts(m, face, length=None, start=0):
    """Terra cotta courses follow each finished face at the measured parapet."""
    length = length or face.length
    s = start+length/2
    rows = [(4.75, .75, .28, TERRA), (30.72, .72, .36, TERRA),
            (35.15, 1.35, .14, FRIEZE), (36.5, .95, .42, TRIM)]
    if m.detail:
        rows += [(8.5, .28, .14, TERRA), (30.5, .22, .18, TRIM), (36.3, .2, .27, TRIM), (34.98, .17, .22, TRIM)]
    for z, h, out, tint in rows:
        face.box(s, z, length+2*out, out+.3, h, tint, (out-.3)/2)


def street_level(m, face, bays, doors=()):
    """Plain modern shopfronts below a blank sign band."""
    for i, (s, w) in enumerate(bays):
        face.panel(s, .45, w, 3.05, SHOP if i not in doors else warm("b99f73"), .06)
        face.panel(s, 3.75, w+.35, .8, TERRA, .08)
        if m.detail:
            face.box(s, 3.48, w+.1, .2, .14, IRON, .08)
            for t in (-.25, .25):
                face.panel(s+t*w, .45, .08, 3.05, IRON, .1)
    face.panel(face.length/2, 0, face.length, .45, GRANITE, .05)


def office(m):
    plan = [(W, N), (E, N), (E, S1), (STEP, S1), (STEP, S2), (-10.9, S2), (W, S2)]
    paints = [BRICK, STUCCO, STUCCO, STUCCO, STUCCO, BRICK, BRICK]
    for i, (a, b) in enumerate(edges(plan)):
        slab(m, a, b, 0, 35.3, 35.3, paints[i])
        curb(m, a, b, 35.3, 35.3, .9 if 1 <= i <= 4 else 2.1, paints[i])
    m.cap(plan, 35.3, ROOF)

    front = m.wall((W, N), (E, N))
    side = m.wall((W, S2), (W, N))
    back = m.wall((-10.9, S2), (W, S2))
    mid = -W
    north = [(mid+u, 1.85 if abs(u) > 5 else 1.55) for u in (-12.6, -9.3, -6, -2.5, 0, 2.5, 6, 9.3, 12.6)]
    east = [(side.length*(i+.5)/5, 1.75) for i in range(5)]
    office_bays(front, north, 1)
    office_bays(side, east, 2)
    office_bays(back, [(2.1, 1.75)], 3, range(7, 11))

    belts(m, front)
    belts(m, side)
    for z, h, out, tint in [(30.72, .72, .36, TERRA), (35.15, 1.35, .14, FRIEZE), (36.5, .95, .42, TRIM)]:
        back.box(back.length/2, z, back.length, out+.3, h, tint, (out-.3)/2)

    # Three center bays break through the cornice under a scrolled gable.
    front.box(mid, 34.9, 8.4, .7, 2.6, BRICK, .15)
    gable(front, mid, 37.4, [(4.2, 37.55), (3.1, 37.7), (2.55, 38.1), (2.1, 38.65), (1.5, 38.8),
                             (1.1, 39.3), (.55, 39.55), (0, 39.62)], BRICK, .5, .7)
    front.panel(mid, 37.35, .95, 1.4, TRIM, .56)
    for u in (-4.75, -3.75, 3.75, 4.75):
        x, y = front.xy(mid+u, .2)
        urn(m, x, y, 37.45, .85)
    if m.detail:
        front.panel(mid, 37.55, .5, .9, FRIEZE, .6)
        for u in (-4.25, 4.25):
            front.box(mid+u, 31.44, .95, .3, 3.5, SHADE, .1)
        for u in (-1.25, 1.25):
            x, y = front.xy(mid+u, .5)
            for k in range(8):                        # turned shafts, in alternating drums
                m.column(x, y, 31.44+k*.72, .15 if k % 2 else .2, .72, TRIM, 6, cap=False, phase=k*.5)
            urn(m, x, y, 37.2, .7)
        for face, marks in ((front, (.42, 4.2, 7.5, front.length-7.5, front.length-4.2, front.length-.42)),
                            (side, (.42, side.length-.42))):
            for s in marks:
                face.box(s, 31.44, .62, .22, 3.35, SHADE, .07)
                face.box(s, 34.6, .8, .34, .38, TRIM, .09)
        for s in [i*.95+.7 for i in range(30)]:       # a light rhythm for the frieze
            if abs(s-mid) > 4.4:
                front.panel(s, 35.5, .42, .62, TERRA, .17)
        for i in range(19):
            side.panel(i*.97+.5, 35.5, .42, .62, TERRA, .17)

    # Former office doorway surround at second floor on 2nd Avenue.
    s = east[2][0]
    side.panel(s, 5.55, 2.65, 2.75, TERRA, .02)
    if m.detail:
        gable(side, s, 8.3, [(1.4, 8.45), (.8, 8.75), (.35, 9.1), (0, 9.35)], TERRA, .16, .14)
        for u in (-1.18, 1.18):
            side.box(s+u, 5.55, .24, .25, 2.8, TRIM, .1)

    street_level(m, front, [(2.6, 3.9), (7.1, 3.9), (12.05, 3.3), (mid+.2, 5), (18.6, 3.3),
                            (23.2, 3.9), (27.7, 3.9)], (2, 3))
    street_level(m, side, [(2.2, 3.1), (5.85, 3.1), (9.4, 3), (12.95, 3.1), (16.5, 3.1)], (2,))
    marquee(m, front, mid)
    office_roof(m)

    # Enclosed stair on the south side slopes above the theater roof.
    a, b = (7.5, S1), (14.5, S1)
    c, d = (14.5, 9.3), (7.5, 9.3)
    slab(m, b, c, 0, 31.6, 31.6, STUCCO)
    slab(m, c, d, 0, 31.6, 28.3, STUCCO)
    slab(m, d, a, 0, 28.3, 28.3, STUCCO)
    m.quad((*a, 28.3), (*b, 31.6), (*c, 31.6), (*d, 28.3), ROOF)


def marquee(m, face, s):
    """Flat canopy with blank sign faces."""
    w, reach = 11.2, 3.75
    face.box(s, 5.2, w, reach, .4, IRON, reach/2)
    face.box(s, 5.6, w, .28, 1.4, IRON, reach-.14)
    for e in (-1, 1):
        face.box(s+e*(w/2-.14), 5.6, .28, reach-.28, 1.4, IRON, (reach-.28)/2)
    blank = washed("f1e2c0")
    face.panel(s, 5.75, w-.5, 1.1, blank, reach+.04)
    for x, sign in ((s-w/2, -1), (s+w/2, 1)):
        a, b = face.xy(x+sign*.04, .25), face.xy(x+sign*.04, reach-.25)
        if sign < 0:
            a, b = b, a
        # The panel is seen from outside the canopy at each end.
        slab(m, b, a, 5.75, 6.85, 6.85, blank)
    for u in (-3.6, 0, 3.6):
        x, y = face.xy(s+u, 2.1)
        m.light(x, y, 4.7, 4.6, "ffc98a")
    if m.detail:
        for i in range(12):
            face.box(s-5.05+i*.918, 5.12, .2, .2, .09, washed("ffe2a8"), reach-.4)


def office_roof(m):
    # Elevator and tank room, with lower rooms to both sides.
    m.box(-6.2, -.15, 35.3, 7, 8.6, 6.55, STUCCO, top=ROOF, bottom=False)
    ring = [(-9.7, -4.45), (-2.7, -4.45), (-2.7, 4.15), (-9.7, 4.15)]
    for a, b in edges(ring):
        curb(m, a, b, 41.85, 41.85, .9, STUCCO, .3)
    m.box(-6.2, 5.25, 35.3, 7, 2.2, 3.1, STUCCO, top=ROOF, bottom=False)
    m.box(-6.4, -5.35, 35.3, 5, 1.8, 2.5, STUCCO, top=ROOF, bottom=False)
    m.box(7.3, -2.6, 36.35, 2, 2.6, 2.6, UNIT, top=DARK)
    m.box(.2, 1, 36.9, 5.8, .75, .75, UNIT)
    m.box(-13.3, 4.7, 35.3, 1, 1.1, 2, UNIT, bottom=False)
    if m.detail:
        for x, y in ((6.5, -3.6), (8.1, -3.6), (6.5, -1.6), (8.1, -1.6)):
            m.box(x, y, 35.3, .14, .14, 1.05, IRON, top=False, bottom=False)
        for y in (-3.5, -.2):
            m.beam((-2.6, y, 36.45), (8.4, y, 36.45), .1, UNIT, 4)
        for x in (3, 5.4):
            m.beam((x, -3.6, 36.35), (x, 2.3, 36.35), .1, UNIT, 4)
        for x in (-1.8, 2.2):
            m.box(x, 1, 35.3, .16, .5, 1.6, IRON, top=False, bottom=False)
        m.column(7.3, -2.6, 38.95, .75, .12, IRON, 8)
        m.box(4.3, 4.6, 35.3, 1.4, 1, 1.8, UNIT, bottom=False)
        door = m.wall((-9.7, 4.15), (-9.7, -4.45))
        door.panel(5.5, 35.4, 1, 2.1, IRON)


def eave(u, v):
    """Dark auditorium roof. The rows nearest the foyer sit under a higher shell."""
    lift = 1.27*min(1, max(0, (3-u)/5.6))
    return 22.63-.232*abs(v-RIDGE)+lift


def auditorium(m):
    north = [(-9.2, 9.4), (-2.6, 9.4), (-2.6, 7.95), (3, 7.95), (7.4, 7.95), (7.4, 9.5),
             (13.3, 9.6), (15.6, 11.2), (20.2, 11.2)]
    south = 38.4
    for a, b in zip(north, north[1:]):
        za, zb = eave(*a), eave(*b)
        slab(m, a, b, 0, za, zb, STUCCO)
        curb(m, a, b, za, zb, .48, STUCCO, .3)
        if b[0]-a[0] > .1:
            r, q = (a[0], RIDGE), (b[0], RIDGE)
            c, d = (a[0], south), (b[0], south)
            m.quad((*a, za), (*b, zb), (*q, eave(*q)), (*r, eave(*r)), TAR)
            m.quad((*r, eave(*r)), (*q, eave(*q)), (*d, eave(*d)), (*c, eave(*c)), TAR)
            e, f = (a[0], 40), (b[0], 40)
            m.quad((*c, eave(*c)), (*d, eave(*d)), (*f, eave(*d)), (*e, eave(*c)), TAR)
            slab(m, f, e, 0, eave(*d), eave(*c), STUCCO)
            curb(m, f, e, eave(*d), eave(*c), .55, STUCCO, .3)
    # Party walls at the foyer and at the stage.
    for (a, za), (b, zb) in zip([(40, 21.5), (RIDGE, 24.65), (9.4, 21.5)], [(RIDGE, 24.65), (9.4, 21.5)]):
        slab(m, (-9.5, a), (-9.5, b), 18.7, za, zb, STUCCO)
        slab(m, (-9.05, b), (-9.05, a), 19.5, zb, za, STUCCO)
        m.quad((-9.5, a, za), (-9.5, b, zb), (-9.05, b, zb), (-9.05, a, za), COPING)
    m.box(20.2, 25.6, 0, .55, 28.8, 23.4, STUCCO, top=COPING, bottom=False)


def stage(m):
    ring = [(20.4, 12.8), (30.35, 12.8), (30.35, 36.2), (20.4, 36.2)]
    for i, (a, b) in enumerate(edges(ring)):
        slab(m, a, b, 0, 22.35, 22.35, STUCCO)
        if i < 3:
            curb(m, a, b, 22.35, 22.35, .65, STUCCO)
    m.cap(ring, 22.35, "85827d")
    m.box(22.45, 38.85, 0, 15.8, 5.4, 17.4, STUCCO, top=ROOF, bottom=False)
    # The large air duct wraps the stage roof to the cooling tower.
    duct = [(24.1, 12.4), (24.3, 14.7), (27.5, 16.7), (28.65, 18.6), (28.65, 35.7)]
    for a, b in zip(duct, duct[1:]):
        m.beam((*a, 23.75), (*b, 23.75), .95, UNIT, 6 if m.detail else 4)
    m.box(26.5, 32.4, 22.35, 5, 5, .85, DARK, bottom=False)
    m.column(26.5, 32.4, 23.2, 2.85, 3.35, UNIT, 8, cap=UNIT, phase=pi/8)
    m.column(26.5, 32.4, 26.57, 1.55, .08, DARK, 10 if m.detail else 6)
    for y in (20.2, 24.1, 28):
        m.box(25.6, y, 22.35, 3, 1.7, .72, "a7765f", bottom=False)
    if m.detail:
        for i in range(4):
            a = pi/8+i*tau/8
            m.beam((26.5-2.5*cos(a*2), 32.4-2.5*sin(a*2), 26.72),
                   (26.5+2.5*cos(a*2), 32.4+2.5*sin(a*2), 26.72), .06, IRON, 3)


def quatrefoil(face, s, z):
    m = face.model
    for r, tint, out in ((.92, TERRA, .07), (.68, GLASS, .12)):
        n = 16 if m.detail else 8
        pts = [(r*(1+.16*cos(4*tau*i/n))*sin(tau*i/n)*.86, r*(1+.16*cos(4*tau*i/n))*cos(tau*i/n)*1.1)
               for i in range(n)]
        for (a, b), (c, d) in edges(pts):
            m.tri(face.pt(s, z, out), face.pt(s+c, z+d, out), face.pt(s+a, z+b, out), tint)
    if m.detail:
        face.panel(s, z-.72, .06, 1.44, FRAME, .15)
        face.panel(s, z-.03, 1.1, .06, FRAME, .15)


def balconet(face, s, z, w):
    if not face.model.detail:
        return
    m = face.model
    face.box(s, z-.14, w+.2, .5, .14, TERRA, .25)
    for h in (.12, .85):
        m.beam(face.pt(s-w/2, z+h, .46), face.pt(s+w/2, z+h, .46), .035, IRON, 3)
    n = 7
    for i in range(n):
        t = s-w/2+w*i/(n-1)
        m.wire(face.pt(t, z, .46), face.pt(t, z+.95, .46), .022, IRON)


def arched(face, s, z, w, h, on, bars=2):
    n = 8 if face.model.detail else 4
    face.arch(s, z, w+.62, h+.36, TERRA, .06, n)
    face.arch(s, z, w, h, warm("a88f63") if on else GLASS, .11, n)
    if face.model.detail:
        for i in range(bars):
            face.panel(s+w*((i+1)/(bars+1)-.5), z, .07, h-.3, FRAME, .15)
        for t in (.34, .66):
            face.panel(s, z+h*t, w, .07, FRAME, .15)
        face.panel(s, z+h+.06, .3, .45, TRIM, .16)


def theater_front(m):
    """Seven bays to 2nd Avenue, around the foyer and mezzanine."""
    a, b = (-15.2, 39.35), (-15.2, 9.35)
    face = m.wall(a, b)
    slab(m, a, b, 0, 18.75, 18.75, BRICK)
    curb(m, a, b, 18.75, 18.75, .5, BRICK, .4)
    slab(m, (-9.2, 39.35), a, 0, 18.75, 18.75, BRICK)
    curb(m, (-9.2, 39.35), a, 18.75, 18.75, .5, BRICK, .4)
    m.quad((*b, 18.75), (-9.2, 9.35, 18.75), (-9.2, 39.35, 18.75), (*a, 18.75), ROOF)
    bays = [39.35-(11.7+4.2*i) for i in range(7)]
    length = face.length
    rows = [(4.7, .5, .3, TERRA), (13.45, .5, .26, TERRA), (17.55, .85, .1, FRIEZE), (18.4, .72, .3, TRIM)]
    for z, h, out, tint in rows:
        face.box(length/2, z, length, out+.3, h, tint, (out-.3)/2)

    for i, s in enumerate(bays):
        end = i in (0, 6)
        if end:
            # Slightly projecting end pavilions and their high stone surrounds.
            face.box(s, 0, 4.55, .5, 18.75, BRICK, -.05, top=False)
            f = m.wall(face.xy(0, .2), face.xy(length, .2))
            f.panel(s, 5.2, 2.5, 3.5, TERRA, .06)
            f.panel(s, 5.35, 1.45, 3.05, GLASS, .11)
            gable(f, s, 8.7, [(1.45, 8.85), (1.05, 9.15), (.72, 9.85), (.3, 10.05), (0, 10.5)], TERRA, .16, .14)
            quatrefoil(f, s, 12)
            f.box(s, 13.45, 4.7, .55, .5, TERRA, .02)
            arched(f, s, 14.35, 1.15, 2.7, False, 1)
            gable(f, s, 17.55, [(2.2, 19.3), (1.65, 19.45), (1.2, 20), (.7, 20.25), (.35, 20.55), (0, 20.65)], BRICK, .12, .5)
            for u in (-1.65, 1.65):
                f.panel(s+u, 13.95, .42, 4.9, TRIM, .15)
            if m.detail:
                for u in (-1.18, 1.18):
                    f.box(s+u, 5.2, .4, .3, .85, TRIM, .15)
                    f.box(s+u*.83, 8.25, .36, .3, .4, TRIM, .15)
                f.panel(s, 8.95, .62, .75, FRIEZE, .2)
                for t in (.33, .66):
                    f.panel(s, 5.35+3.05*t, 1.45, .06, FRAME, .15)
                f.panel(s, 5.35, .07, 3.05, FRAME, .15)
                for u in (-1.65, 1.65):
                    x, y = f.xy(s+u, -.1)
                    urn(m, x, y, 19.4, .55)
            balconet(f, s, 5.35, 1.6)
            balconet(f, s, 14.35, 1.2)
        else:
            arched(face, s, 5.25, 2, 4.35, i in (1, 3, 4))
            balconet(face, s, 5.3, 2.2)
            quatrefoil(face, s, 11.85)
    for i in (1, 2, 4, 5):
        # Triplets sit between the pavilions and the center bay.
        n = [-1.45, 0, 1.45]
        s = (bays[1]+bays[2])/2 if i < 3 else (bays[4]+bays[5])/2
        if i in (1, 4):
            for j, t in enumerate(n):
                arched(face, s+t*1.35-(.42 if i == 1 else -.42), 14.5, .95, 2.45, i == 4 and j == 1, 1)
                balconet(face, s+t*1.35-(.42 if i == 1 else -.42), 14.5, 1.05)

    # Center bay projects from the upper floor on four brackets.
    s = bays[3]
    face.box(s, 13.3, 5.5, 1.1, 5.7, BRICK, .3)
    face.box(s, 13.3, 5.75, 1.25, .62, TERRA, .33)
    bay = m.wall(face.xy(0, .85), face.xy(length, .85))
    gable(bay, s, 19, [(2.75, 19.15), (2.3, 19.35), (1.95, 19.95), (1.5, 20.45), (1.05, 20.6),
                       (.7, 21), (0, 21.2)], BRICK, .02, .6)
    bay.panel(s, 14.55, 3.4, 2.65, TERRA, .05)
    for i in range(3):
        bay.panel(s+(i-1)*1.03, 14.8, .82, 2.1, warm("a5977b") if i == 1 else GLASS, .1)
    x, y = bay.xy(s, -.2)
    urn(m, x, y, 21.1, .75)
    if m.detail:
        for u in (-2.35, -.8, .8, 2.35):
            face.box(s+u, 12.55, .34, .75, .8, TRIM, .38)
        bay.panel(s, 17.2, 3.7, .2, TRIM, .12)
        for i in range(3):
            bay.panel(s+(i-1)*1.03, 15.95, .82, .06, FRAME, .14)
        for i in range(30):
            t = .5+i
            if abs(t-s) > 3 and 2.6+2.3 < t < length-4.9:
                face.panel(t, 17.72, .5, .5, TERRA, .13)

    # Seven shop bays, with a blank canopy over the middle entrance.
    street_level(m, face, [(s, 3.35) for s in bays], (3,))
    face.box(s, 3.75, 5, 1.5, .75, IRON, .75)
    face.panel(s, 3.88, 4.6, .5, washed("e8d6b0"), 1.55)
    for i in (1, 3, 5):
        x, y = face.xy(bays[i], .9)
        m.light(x, y, 3.4, 4, "ffc98a")

    # Foyer roof equipment and the room behind the center gable.
    m.box(-13.2, 23.9, 18.75, 3.5, 3.6, 2.35, STUCCO, top=ROOF, bottom=False)
    m.column(-12, 12, 19.5, 1.15, 2.2, UNIT, 10 if m.detail else 6, cap=DARK)
    m.box(-11.6, 28.6, 18.75, 2, 1.7, 2.6, UNIT, bottom=False)
    m.box(-11.5, 31, 18.75, 2, 1.5, 3.1, "b48163", bottom=False)
    m.box(-10.7, 15, 18.75, 1.1, 1.8, 1.6, UNIT, bottom=False)
    if m.detail:
        for x, y in circle(-12, 12, .9, 4):
            m.box(x, y, 18.75, .12, .12, .8, IRON, top=False, bottom=False)


def build(m):
    office(m)
    auditorium(m)
    stage(m)
    theater_front(m)
