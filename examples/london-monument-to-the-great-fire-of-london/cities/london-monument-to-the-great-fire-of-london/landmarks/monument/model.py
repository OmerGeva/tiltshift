"""The Monument, Fish Street Hill. Local +X is the entrance, -X the carved panel."""
from math import cos, sin, pi, tau
from art import ashlar, brass, glass, metal, pavers, warm, washed

FT = .3048
PLACE = dict(name="Monument to the Great Fire of London", at=[-0.0859515, 51.5101414],
             angle=-25, group="attraction", view=[0, 0, 30, 18.7, 60, 105], detail=62,
             replace=[[(-4.15, -4.15), (4.15, -4.15), (4.15, 4.15), (-4.15, 4.15)]],
             lot=dict(ground=[-5.3, -5.3, 6.1, 5.3], surface="plaza"))

STONE = ashlar("d8d0be")
PLAIN = washed("d3cab8")
SHAFT = washed("cbc2b0")
PALE = washed("d8d0be")
WORN = washed("a79e8c")
TABLET = washed("beb5a3")
CARVED = washed("bcb29f")
BLACK = "4b4a48"
STEEL = metal("8d9496")
GOLD = brass("e2ac3c")
FLAME = brass("f4c659")
OAK = "6f4a2c"
PANE = glass("39424a")
LAMP = warm("ffcf8c")

# Published levels in feet: 40 pedestal, 120 column with a 99 shaft, 202 in all.
PED, DECK, TIP = 40*FT, 160*FT, 202*FT
SHAFT0 = PED+3.2
SHAFT1 = SHAFT0+99*FT
BASE_R, NECK_R = 7.5*FT, 1.98


def put(side, u, out, z):
    """Side 0 faces the entrance, 1 north, 2 the relief, 3 south."""
    x, y = ((out, u), (-u, out), (-out, -u), (u, -out))[side]
    return x, y, z


def block(m, side, u, out, z, w, d, h, tint, **kw):
    """Width along the face, depth outward from its middle."""
    m.box(*put(side, u, out, z), *((d, w) if side % 2 == 0 else (w, d)), h, tint, **kw)


def square(r):
    return [(-r, -r), (r, -r), (r, r), (-r, r)]


def taper(m, z0, r0, z1, r1, tint, cap=False):
    m.prism(square(r0), z0, z1, tint, cap=None if cap else False, roof=square(r1))


def blob(m, p, rx, ry, rz, tint, n=6, rows=4, angle=0):
    m.ellipsoid(*p, rx, ry, rz, tint, n=n, rows=rows, angle=angle)


def person(m, u, z, h, lean=0, reach=0, out=3.17):
    """An anonymous standing or seated mass in the carved panel."""
    foot, neck = put(2, u, out, z), put(2, u+lean, out+.06, z+h*.8)
    m.beam(foot, neck, h*.2, CARVED, 5, h*.12)
    blob(m, put(2, u+lean*1.15, out+.1, z+h*.9), h*.1, h*.1, h*.12, CARVED, 5, 3)
    # One arm reaches toward the middle of the scene.
    way = -1 if u > 0 else 1
    m.beam(put(2, u+lean*.9, out+.12, z+h*.7), put(2, u+lean+way*h*.27, out+.16, z+h*(.62+.4*reach)),
           h*.05, CARVED, 4, h*.03)


def pedestal(m):
    base = 14*FT
    taper(m, 0, base, .5, base, STONE)
    taper(m, .5, base-.1, 3.35, base-.14, STONE)
    taper(m, 3.35, base-.03, 3.62, base-.03, WORN)
    m.cap(square(base-.03), 3.62, WORN)
    for z0, r0, z1, r1 in ((3.62, 3.95, 3.95, 3.85), (3.95, 3.85, 4.35, 3.42)):
        taper(m, z0, r0, z1, r1, PLAIN, cap=True)
    half = 10.5*FT
    taper(m, 4.35, half-.2, 10.55, half-.2, TABLET)
    for side in range(4):
        for u in (-half+.3, half-.3):
            block(m, side, u, half-.12, 4.35, .6, .24, 6.2, PLAIN, bottom=False)
        for z, h in ((4.35, .55), (10.0, .55)):
            block(m, side, 0, half-.12, z, 2*half-1.2, .24, h, PLAIN)
        if m.detail:
            # Moulded inner edge around each blank tablet.
            for u in (-half+.68, half-.68):
                block(m, side, u, half-.1, 4.9, .14, .3, 5.1, CARVED)
            for z in (4.9, 9.86):
                block(m, side, 0, half-.1, z, 2*half-1.5, .3, .14, CARVED)
    # Heavy cornice below the dragons.
    for z0, r0, z1, r1, paint in ((10.55, 3.2, 10.8, 3.35, PLAIN), (10.8, 3.35, 11.45, 3.95, CARVED),
                                  (11.45, 4.2, 11.8, 4.25, PLAIN), (11.8, 4.25, PED, 4.0, WORN)):
        taper(m, z0, r0, z1, r1, paint, cap=True)
    m.quad(*[(x, y, 11.45) for x, y in square(4.2)[::-1]], WORN)
    if m.detail:
        for side in range(4):
            for i in range(15):
                block(m, side, (i-7)*.5, 3.78, 11.1, .24, .5, .33, PALE)


def entrance(m):
    front = 14*FT-.12
    block(m, 0, 0, front, .45, 1.75, .3, 2.65, PALE)
    block(m, 0, 0, front+.12, .45, 1.3, .14, 2.35, OAK)
    for u in (-.31, .31):
        block(m, 0, u, front+.17, 1.55, .42, .09, 1.05, LAMP)
    for i in range(2):
        block(m, 0, 0, front+.55-.18*i, .06+.19*i, 2.3, 1.1-.36*i, .19, PALE)
    # Oval light set into the head of the entrance tablet.
    z, r = 9.1, 10.5*FT-.17
    n = 12 if m.detail else 6
    for a, b, d, paint in ((.52, .68, 0, PALE), (.33, .47, .07, PANE)):
        ring = [put(0, a*cos(tau*i/n), r+d, z+b*sin(tau*i/n)) for i in range(n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i], ring[i+1], paint)
    if m.detail:
        # Victorian railings either side of the steps.
        for s in (-1, 1):
            line = [(front+.15, s*3.85), (front+1.35, s*3.85), (front+1.35, s*1.3)]
            for (x0, y0), (x1, y1) in zip(line, line[1:]):
                for z in (.3, 1.25):
                    m.wire((x0, y0, z), (x1, y1, z), .035, PALE)
                k = 5 if x0 != x1 else 10
                for i in range(k+1):
                    x, y = x0+(x1-x0)*i/k, y0+(y1-y0)*i/k
                    m.wire((x, y, .06), (x, y, 1.42), .025, PALE)


def relief(m):
    """Broad masses of Cibber's 1670s composition, with no emblems."""
    if not m.detail:
        for u, z, w, h in ((-1.45, 5.0, 1.7, 2.3), (1.45, 5.1, 1.8, 2.5), (.05, 7.9, 1.7, 1.45)):
            block(m, 2, u, 3.1, z, w, .3, h, CARVED)
        return
    # Burning houses on one side, new building opposite.
    for u, z, w, h in ((-2.05, 7.3, .75, 1.9), (-1.35, 7.3, .6, 1.4),
                       (2.05, 7.5, .8, 2.1), (1.35, 7.5, .55, 1.5)):
        block(m, 2, u, 3.06, z, w, .16, h, CARVED)
        for k in range(2):
            block(m, 2, u, 3.15, z+.35+.6*k, w*.4, .05, .3, WORN)
    for i in range(3):
        block(m, 2, 1.45, 3.12, 4.95+.17*i, 2.1-.3*i, .4-.08*i, .17, PALE)
    for u, z, h, lean, reach in ((-2.1, 5.7, 1.35, .15, 1), (-1.62, 5.5, 1.85, .3, .1), (-1.12, 5.05, 1.2, -.3, 0),
                                 (-.45, 5.25, 1.8, .2, 1), (.4, 4.95, 1.2, -.3, .4), (.88, 5.3, 1.6, -.25, 0),
                                 (1.42, 5.45, 2.15, -.1, .5), (1.95, 5.45, 1.75, .12, 1), (2.25, 5.45, 1.35, -.1, 0)):
        person(m, u, z, h, lean, reach)
    for u, z, r in ((-.65, 8.05, .4), (-.15, 7.95, .45), (.4, 8.05, .42), (.75, 8.25, .3)):
        blob(m, put(2, u, 3.05, z), .22, r, r*.55, CARVED)
    person(m, -.35, 8.25, 1.25, -.1)
    person(m, .4, 8.3, 1.2, .1)
    blob(m, put(2, -1.35, 3.1, 5.15), .24, .5, .25, WORN)
    blob(m, put(2, .1, 3.1, 5.1), .22, .4, .2, WORN)


def dragon(m, i):
    a = pi/4+i*pi/2
    ca, sa = cos(a), sin(a)

    def p(r, t, z):
        return r*ca-t*sa, r*sa+t*ca, PED+z

    blob(m, p(4.35, 0, .55), .85, .48, .58, CARVED, 7 if m.detail else 5, 4 if m.detail else 3, a)
    m.beam(p(4.65, 0, .8), p(5.05, 0, 1.5), .3, CARVED, 5, .2)
    blob(m, p(5.2, 0, 1.55), .38, .2, .21, CARVED, 6 if m.detail else 4, 3, a)
    for s in (-1, 1):
        root, tail = p(4.55, s*.3, .75), p(3.75, s*.45, .7)
        tip, mid = p(4.0, s*.85, 2.35), p(3.55, s*.75, 1.55)
        for face in ((root, tip, mid), (root, mid, tail)):
            m.tri(*face, CARVED)
            m.tri(*face[::-1], CARVED)
        if m.detail:
            for end in (tip, mid):
                m.beam(root, end, .06, WORN, 3, .025)
            m.beam(p(4.8, s*.3, .5), p(5.2, s*.42, .04), .14, CARVED, 4, .1)
            blob(m, p(4.1, s*.42, .35), .4, .2, .34, CARVED, 6, 3, a)
            m.beam(p(5.1, s*.1, 1.68), p(4.95, s*.17, 1.95), .06, CARVED, 3, .02)
    if m.detail:
        path = [p(3.7, 0, .4), p(3.45, .35, .55), p(3.5, .6, .95), p(3.8, .55, 1.1)]
        for j, (q, r) in enumerate(zip(path, path[1:])):
            m.beam(q, r, .13-.03*j, CARVED, 4, .1-.03*j)


def column_base(m):
    taper(m, PED, 2.95, PED+1.75, 2.85, PLAIN, cap=True)
    n = 28 if m.detail else 16
    m.lathe(0, 0, [(2.7, PED+1.75), (2.86, PED+2.0), (2.86, PED+2.3), (2.6, PED+2.6),
                   (2.55, PED+2.85), (2.34, SHAFT0)], PLAIN, n)
    for side in range(4):
        # Swag between the dragons, gathered under a plain shield.
        count = 9 if m.detail else 3
        for i in range(count):
            t = 2*i/(count-1)-1
            z = PED+1.25-.3*sin(pi*abs(t))
            w = 3.6/count
            blob(m, put(side, 1.8*t, 2.95, z), *((.3, w*.62) if side % 2 == 0 else (w*.62, .3)),
                 .3, CARVED, 6 if m.detail else 5, 3)
        block(m, side, 0, 3.15, PED+.65, .72, .24, .85, PALE)
    for i in range(4):
        dragon(m, i)


def shaft(m):
    """24 flutes, with a flat fillet centred on every face."""
    def ring(r):
        points = []
        for i in range(24):
            a = i*tau/24
            points += [(r*cos(a+q), r*sin(a+q)) for q in (-.032, .032)]
            if m.detail:
                points += [((r-.15)*cos(a+q), (r-.15)*sin(a+q)) for q in (.088, tau/24-.088)]
            else:
                points.append(((r-.16)*cos(a+tau/48), (r-.16)*sin(a+tau/48)))
        return points

    # A slight entasis narrows most in the upper third.
    levels = [(0, BASE_R), (.35, 2.24), (.7, 2.11), (1, NECK_R)] if m.detail else [(0, BASE_R), (.45, 2.21), (1, NECK_R)]
    span = SHAFT1-SHAFT0
    for (t0, r0), (t1, r1) in zip(levels, levels[1:]):
        m.prism(ring(r0), SHAFT0+span*t0, SHAFT0+span*t1, SHAFT, cap=False, roof=ring(r1))

    def radius(t):
        for (t0, r0), (t1, r1) in zip(levels, levels[1:]):
            if t <= t1:
                return r0+(r1-r0)*(t-t0)/(t1-t0)

    # Eight slit lights on each face follow the spiral stair.
    for side in range(4):
        for i in range(8):
            t = .07+.115*i+.022*side
            lit = (i*3+side*5) % 7 in (0, 3)
            block(m, side, 0, radius(t)-.02, SHAFT0+span*t, .15, .1, .95, LAMP if lit else PANE)


def capital(m):
    n = 28 if m.detail else 16
    z = SHAFT1
    m.lathe(0, 0, [(NECK_R, z), (2.16, z+.1), (2.16, z+.28), (2.0, z+.38), (2.06, z+1.05),
                   (2.22, z+1.2), (2.3, z+1.38), (2.78, z+2.15)], PLAIN, n)
    half = 2.95
    m.quad(*[(x, y, z+2.15) for x, y in square(half-.15)[::-1]], WORN)
    taper(m, z+2.15, half-.15, z+2.55, half-.1, PLAIN)
    taper(m, z+2.55, half-.1, z+2.85, half+.12, PALE)
    taper(m, z+2.85, half+.16, DECK, half+.16, BLACK, cap=True)
    if m.detail:
        for i in range(24):
            a = tau*(i+.5)/24
            blob(m, (2.5*cos(a), 2.5*sin(a), z+1.74), .17, .2, .34, PALE, 5, 4, a)
            m.beam((2.05*cos(a), 2.05*sin(a), z+.45), (2.13*cos(a), 2.13*sin(a), z+1.0), .09, CARVED, 4)
        for i in range(4):
            # Round flowers under the corners of the platform.
            a = pi/4+i*pi/2
            blob(m, (3.35*cos(a), 3.35*sin(a), z+2.1), .45, .45, .16, PALE, 8, 4)


def lookout(m):
    n = 28 if m.detail else 16
    d = DECK
    m.lathe(0, 0, [(2.02, d), (2.02, d+.3), (1.84, d+.42), (1.8, d+3.75), (2.0, d+3.95), (2.1, d+4.15),
                   (2.1, d+4.3), (1.9, d+4.4), (1.88, d+4.72), (1.74, d+4.85), (1.6, d+5.45),
                   (1.25, d+6.0), (.93, d+6.35), (.88, d+6.75), (1.12, d+7.1), (1.26, d+7.25),
                   (1.26, d+7.38), (0, d+7.4)], PLAIN, n)
    block(m, 0, 0, 1.8, d+.05, .95, .24, 2.25, PALE)
    block(m, 0, 0, 1.88, d+.05, .7, .14, 2.05, OAK)
    # Stainless balustrade and the light birdcage hung from the drum.
    r = 2.92
    for side in range(4):
        for z, w in ((1.2, .045), (.12, .025)):
            m.wire(put(side, -r, r, d+z), put(side, r, r, d+z), w, STEEL)
        k = 16 if m.detail else 4
        for i in range(k):
            u = r*(2*i/k-1)
            m.wire(put(side, u, r, d), put(side, u, r+(.05 if m.detail else 0), d+1.2), .02 if m.detail else .035, STEEL)
        ribs = (-1, -.6, -.2, .2, .6) if m.detail else (-1, 0)
        for u in ribs:
            b = pi/4*u
            foot = put(side, u*r, r, d+1.2)
            shoulder = put(side, u*r*.88, r*.92, d+2.5)
            a = b+side*pi/2
            head = (2.02*cos(a), 2.02*sin(a), d+3.95)
            m.wire(foot, shoulder, .03, STEEL)
            m.wire(shoulder, head, .03, STEEL)
        if m.detail:
            for z, q in ((1.85, .96), (2.5, .92)):
                m.wire(put(side, -r*q, r*q, d+z), put(side, r*q, r*q, d+z), .012, STEEL)


def urn(m):
    n = 20 if m.detail else 10
    z = DECK+7.38
    m.lathe(0, 0, [(1.02, z), (1.0, z+.16), (.68, z+.42), (.45, z+.7), (.56, z+.82), (.66, z+.95),
                   (1.05, z+1.4), (1.1, z+1.65), (.98, z+1.9), (.6, z+2.2), (.43, z+2.6), (.42, z+2.85),
                   (.6, z+3.1), (.5, z+3.25), (.78, z+3.5), (.9, z+3.72)], GOLD, n)
    # The ball of flame ends exactly at 202 feet.
    centre = z+4.35
    top = TIP-centre
    blob(m, (0, 0, centre), .84, .84, top if not m.detail else top-.18, FLAME, 12 if m.detail else 9, 7 if m.detail else 5)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            blob(m, (1.1*cos(a), 1.1*sin(a), z+1.62-.12*(i % 2)), .16, .24, .2, FLAME, 5, 3, a)
            if i % 2:
                blob(m, (.58*cos(a), .58*sin(a), z+3.0), .12, .15, .16, FLAME, 5, 3, a)
        for row, (lat, count) in enumerate(((-.35, 14), (.05, 16), (.45, 14), (.85, 9), (1.25, 4))):
            for i in range(count):
                a = tau*(i+.5*(row % 2))/count
                r0, r1 = .74, 1.04
                q = lat+.22
                foot = (r0*cos(lat)*cos(a), r0*cos(lat)*sin(a), centre+r0*sin(lat))
                end = (r1*cos(q)*cos(a+.12), r1*cos(q)*sin(a+.12), min(TIP-.03, centre+r1*sin(q)))
                m.beam(foot, end, .13, FLAME, 3, .015)
        m.beam((0, 0, centre+.4), (0, 0, TIP), .14, FLAME, 4, .015)


def build(m):
    m.box(.4, 0, 0, 11.4, 10.6, .06, pavers("bdb5a6"), bottom=False)
    pedestal(m)
    entrance(m)
    relief(m)
    column_base(m)
    shaft(m)
    capital(m)
    lookout(m)
    urn(m)
    # Ground lights on each face and a small wash at the platform.
    for side in range(4):
        m.light(*put(side, 0, 4.75, .3), 7, "ffd9a0")
    m.light(0, 0, DECK+7.5, 4.5, "ffc46a")
