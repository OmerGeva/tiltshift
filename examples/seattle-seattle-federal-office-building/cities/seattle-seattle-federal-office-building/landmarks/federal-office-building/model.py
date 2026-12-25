"""Seattle's stepped brick federal block of 1933, 909 First Avenue."""
from art import ashlar, brass, brick, glass, lit, metal, rectangle, warm

PLACE = dict(name="Seattle Federal Office Building", at=[-122.3364849, 47.6040989],
             group="attraction", angle=121.7, view=[0, -4, 14, 18.3, 57, 272], detail=80,
             replace=[[-33.4, -35.2, 33.4, 35.2]],
             lot=dict(ground=[-34.8, -37.8, 34.8, 36.5], surface="plaza"))

BRICK = brick("a5513c")
TERRA = ashlar("dccfb4")
PALE = ashlar("eae0c9")
GRANITE = ashlar("a9aaa7")
GLASS = glass("46545c")
ALUMINUM = metal("d3d8da")
SASH = metal("8d9490")
ROOF = "b3ab9d"
COURT = "cfcbc0"
BRONZE = brass("8a6a45")
DARK = glass("2b3033")
ROOM = warm("9a8a6c")

BASE, STEP, WINDOW = 5.6, 3.4, 2.25
INSET = .45                      # window plane behind the pier faces


def fin(face, s, w, z, top, depth, tint, cap=None):
    """A pier against a wall. Its back and foot are never seen."""
    a, b = s-w/2, s+w/2
    p = [(a, 0), (a, depth), (b, depth), (b, 0)]
    for (i, d), (j, e) in zip(p, p[1:]):
        face.model.quad(face.pt(i, z, d), face.pt(j, z, e), face.pt(j, top, e), face.pt(i, top, d), tint)
    face.model.quad(*[face.pt(i, top, d) for i, d in (p[1], p[2], p[3], p[0])], cap or tint)


def shell(m, ring, inner, z, top, roof, tint, cap=TERRA, deck=ROOF):
    """Walls, coping, parapet back and a sunken roof."""
    m.prism(ring, z, top, tint, cap=False)
    m.cap(ring, top, cap, holes=[inner])
    m.sides(inner[::-1], roof, inner[::-1], top, cap)
    m.cap(inner, roof, deck)


def block(m, x0, x1, y0, y1, z, top, roof, tint=BRICK):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    shell(m, rectangle(x, y, w, d), rectangle(x, y, w-.9, d-.9), z, top, roof, tint)


def bank(m, face, s0, s1, n, rows, parapet, key, pier=.7, z0=BASE, arches=True, rise=.5):
    """Bays of tall windows between brick piers, under a terra cotta parapet."""
    bay = (s1-s0)/n
    mid, wide = (s0+s1)/2, s1-s0
    head = z0+(rows-1)*STEP+WINDOW
    face.panel(mid, z0, wide, head-z0, GLASS, .04)
    for r in range(1, rows):
        face.panel(mid, z0+r*STEP-STEP+WINDOW, wide, STEP-WINDOW, ALUMINUM, .09)
    face.panel(mid, head+.95, wide, parapet-head-.95, TERRA, .09)
    for i in range(n):
        s = s0+(i+.5)*bay
        for r in range(rows):
            if (r*7+i*5+key*11+r*i*3) % 19 < 3:
                face.panel(s, z0+r*STEP+.08, bay-pier-.1, WINDOW-.16, ROOM, .07)
        if m.detail:
            face.panel(s, z0, .12, head-z0, SASH, .11)
            for r in range(rows):
                face.panel(s, z0+r*STEP+1.05, bay-pier, .1, SASH, .11)
            face.panel(s, head, bay-pier, .22, PALE, .16)
            if arches:
                for t in (-.24, .24):
                    face.arch(s+t*(bay-pier), head+.9, (bay-pier)*.36, .55, BRICK, .13, 4)
            fin(face, s, .22, head+1.35, parapet+rise*.45, .3, PALE)
    for i in range(1, n):
        s = s0+i*bay
        fin(face, s, pier, z0, head+.5, INSET, BRICK)
        fin(face, s, pier*.78, head+.5, parapet+rise, INSET+.04, PALE)
        if m.detail:
            fin(face, s, pier*.34, head-1.1, parapet+rise+.3, INSET+.12, PALE)


def quoins(m, face, s, w, top, out):
    """Stepped terra cotta running down each side of a pylon."""
    face.panel(s, top-1.75, w, 1.75, PALE, out)
    steps = [(.31, 1.0), (.22, 1.0), (.29, .85), (.13, 1.7)] if m.detail else [(.27, 2.7)]
    z = top-1.75
    for part, h in steps:
        z -= h
        for side in (-1, 1):
            face.panel(s+side*w*(1-part)/2, z, w*part, h, PALE, out)
    if m.detail:
        face.panel(s, top-1.25, w*.24, .7, TERRA, out+.05)
        for side in (-1, 1):
            face.panel(s+side*w*.33, top-1.1, w*.12, .5, TERRA, out+.05)


def pylon(m, x0, x1, y0, y1, top, faces, z=BASE):
    """A blank brick pier with a chamfered crown. Faces: south, east, north, west."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    ring = rectangle(x, y, w, d)
    m.prism(ring, z, top-.5, BRICK, cap=False)
    crown = rectangle(x, y, w-1, d-1) if min(w, d) > 1.3 else rectangle(x, y, w*.6, d*.6)
    m.prism(ring, top-.5, top, PALE, roof=crown)
    walls = m.walls(ring)
    for i in range(4):
        if i in faces:
            quoins(m, walls[i], walls[i].length/2, walls[i].length, top-.5, .05)
        else:                    # Plain terra cotta behind the parapet
            walls[i].panel(walls[i].length/2, top-2.6, walls[i].length, 2.1, TERRA, .04)


def ground_storey(m):
    outer = rectangle(0, 0, 67.2, 70.8)
    m.prism(outer, 0, BASE, TERRA, cap=False)
    # The court roof lies over the garage. A narrow light well remains behind the front block.
    opening = [(-16.4, -18), (16.4, -18), (16.4, 24), (14.4, 24), (14.4, 34.9),
               (-14.4, 34.9), (-14.4, 24), (-16.4, 24)]
    m.cap(outer, BASE, TERRA, holes=[opening])
    m.cap([(-16.4, -7), (16.4, -7), (16.4, 24), (14.4, 24), (14.4, 34.9),
           (-14.4, 34.9), (-14.4, 24), (-16.4, 24)], 5.4, COURT)
    m.cap(rectangle(0, -12.5, 32.8, 11), .06, "777871")
    m.wall((-16.4, -7), (16.4, -7)).panel(16.4, .06, 32.8, 5.34, GRANITE, 0)
    south, east, north, west = m.walls(outer)
    for f in (south, east, north, west):
        fin(f, f.length/2, f.length+.3, 4.95, 5.42, .15, PALE)
        f.panel(f.length/2, 0, f.length, .95, GRANITE, .05)
    # Marion and Madison side windows
    for f, flip in ((east, 1), (west, -1)):
        for i, y in enumerate(SIDE_BAYS):
            s = f.length/2+flip*y
            on = i % 7 == 2
            if m.detail or on:
                f.panel(s, 1.55, 1.55, 2.85, ROOM if on else GLASS, .07)
            if m.detail:
                f.panel(s, 3.45, 1.55, .12, SASH, .1)
                f.panel(s, 1.55, .1, 2.85, SASH, .1)
    for i, x in enumerate(FRONT_BAYS):
        for side in (-1, 1):
            s, on = 33.6+side*x, (i*3+side) % 7 == 1
            if m.detail:
                south.arch(s, 1.15, 2.02, 3.5, PALE, .06, 6)
                south.arch(s, 1.25, 1.8, 3.28, ROOM if on else GLASS, .1, 6)
                south.panel(s, 3.2, 1.8, .13, SASH, .13)
                for t in (-.45, .45):
                    south.panel(s+t, 1.25, .09, 1.95, SASH, .13)
            else:
                south.panel(s, 1.25, 1.8, 3.1, ROOM if on else GLASS, .1)
    # Western Avenue: granite between the wings, over three dock arches.
    # Only their crowns show, since the street there lies 5.5 m lower.
    north.panel(33.6, 0, 28.8, 4.95, GRANITE, .09)
    for i in range(8):
        s, on = 33.6+(i-3.5)*3.45, i == 5
        north.panel(s, 2.7, 1.2, 1.83, ROOM if on else GLASS, .14)
        if m.detail:
            north.panel(s, 3.55, 1.2, .1, SASH, .17)
    for x in (-7.3, 0, 7.3):
        p = [(-2.75, 0), (2.75, 0), (1.9, .6), (0, 1.0), (-1.9, .6)]
        for (a, b), (c, d) in zip(p[1:], p[2:]):
            m.tri(north.pt(33.6+x-2.75, 0, .13), north.pt(33.6+x+a, b, .13), north.pt(33.6+x+c, d, .13), DARK)
    for side in (-1, 1):
        for i, x in enumerate(REAR_BAYS):
            north.panel(33.6+side*x, 1.55, 1.5 if i in (0, 4) else 1.1, 2.85, ROOM if i == 2+side else GLASS, .07)


FRONT_BAYS = [9.45, 11.95, 17.65, 20.05, 23.5, 25.9, 28.3]
SIDE_BAYS = ([-29.85, -26.7, -23.55] + [-17+3.4*(i+.5) for i in range(12)] + [25.9, 28.0, 30.1])
REAR_BAYS = [18.6, 21.5, 24.0, 26.5, 29.4]


def entrance(m, face):
    """Three portals between fluted terra cotta piers. The panels carry no lettering."""
    c = face.length/2
    face.panel(c, 0, 10.8, 8.9, PALE, .06)
    for i in (-1, 0, 1):
        s = c+i*3.6
        if m.detail:
            face.arch(s, .55, 1.9, 3.9, TERRA, .1, 6)
            face.arch(s, .55, 1.55, 3.66, warm("8f7650"), .14, 6)
            for t in (-.5, 0, .5):
                face.panel(s+t, .55, .09, 2.6, BRONZE, .18)
            face.panel(s, 3.05, 1.55, .16, BRONZE, .19)
            face.panel(s, 4.75, 2.1, 1.0, TERRA, .1)
            face.panel(s, 6.0, 1.9, 2.1, GLASS, .1)
            face.panel(s, 6.0, .1, 2.1, SASH, .13)
        else:
            face.panel(s, .55, 1.55, 3.5, warm("8f7650"), .14)
            face.panel(s, 6.0, 1.9, 2.1, GLASS, .1)
    for i in (-1.5, -.5, .5, 1.5):
        fin(face, c+i*3.6, .95, 0, 9.6, .72, PALE)
        if m.detail:
            fin(face, c+i*3.6, .4, .5, 10.5, .9, TERRA)
    for k in range(3 if m.detail else 1):
        fin(face, c, 11.2-k*.3, k*.18, .18+k*.18, 1.85-k*.42, GRANITE)
    for side in (-1, 1):
        x, y = face.xy(c+side*6.5, 1.0)
        m.box(x, y, 0, 1.2, 1.5, 1.15, GRANITE, bottom=False)
        if m.detail:
            m.lathe(x, y, [(.22, 1.15), (.3, 1.35), (.2, 1.55), (.52, 2.6), (.56, 2.7), (.3, 2.6)], BRONZE, 8)
            u, w = face.xy(c+side*1.8, 1.05)
            m.column(u, w, 2.6, .2, .8, lit("ffd394"), 8)
            m.column(u, w, 3.4, .25, .18, BRONZE, 8, .08)
        m.light(*face.xy(c+side*1.8, 1.6), 2.9, 6.5, "ffca86")


def wings(m):
    for side in (-1, 1):
        def ring(points):
            p = [(side*x, y) for x, y in points]
            return p if side > 0 else p[::-1]
        outline = [(16.4, -18), (33.15, -18), (33.15, 34.95), (14.4, 34.95), (14.4, 24), (16.4, 24)]
        inner = [(16.85, -17.9), (32.7, -17.9), (32.7, 34.5), (14.85, 34.5), (14.85, 24.45), (16.85, 24.45)]
        shell(m, ring(outline), ring(inner), BASE, 21.3, 19.4, BRICK)
        # Marion or Madison Street
        ends = [(side*33.15, -18), (side*33.15, 35)]
        f = m.wall(*ends[::side])
        def at(y): return (y+18) if side > 0 else (35-y)
        def run(y0, y1): return sorted((at(y0), at(y1)))
        bank(m, f, *run(-17.0, 23.8), 12, 4, 21.3, 2+side, .95)
        bank(m, f, *run(24.85, 31.15), 3, 4, 21.3, 5+side, .55)
        # Court side
        ends = [(side*16.4, 24), (side*16.4, -18)]
        g = m.wall(*ends[::side])
        def back(y): return (24-y) if side > 0 else (y+18)
        bank(m, g, *sorted((back(-17.2), back(23.2))), 12, 4, 21.3, 8+side, .95, arches=False)
        h = m.wall((side*14.4, 35 if side > 0 else 24), (side*14.4, 24 if side > 0 else 35))
        bank(m, h, 3.4 if side > 0 else 1.6, 9.4 if side > 0 else 7.6, 2, 4, 21.3, side, .8, arches=False)
        # Western Avenue end, with three narrow centre bays set between stronger piers
        n = m.wall((33.15 if side > 0 else -14.4, 34.95), (14.4 if side > 0 else -33.15, 34.95))
        c = n.length/2
        bank(m, n, c-6.4, c-3.75, 1, 4, 21.3, 3, .9)
        bank(m, n, c-3.45, c+3.45, 3, 4, 21.3, 4+side, .7, arches=False, rise=.8)
        bank(m, n, c+3.75, c+6.4, 1, 4, 21.3, 6, .9)
        for s in (c-3.6, c+3.6):
            fin(n, s, .8, BASE, 19.2, INSET+.15, BRICK)
            fin(n, s, .65, 19.2, 22.3, INSET+.2, PALE)
        x = sorted((side*29.9, side*33.6))
        pylon(m, *x, 31.4, 35.4, 22.4, (1, 2) if side > 0 else (2, 3))
        x = sorted((side*14.2, side*17.6))
        pylon(m, *x, 32.0, 35.4, 22.4, (2, 3) if side > 0 else (1, 2))
        x = sorted((side*31.9, side*33.6))
        pylon(m, *x, 23.85, 24.75, 22.0, (1,) if side > 0 else (3,))
        # Machine rooms seen from above
        if side < 0:
            m.box(-23.5, 20.7, 19.4, 6.4, 8.4, 6.1, TERRA, top=ROOF, bottom=False)
        else:
            m.box(23.9, 20.7, 19.4, 9.4, 8.4, 4.3, TERRA, top=ROOF, bottom=False)
            m.box(23.2, 20.7, 23.7, 5.2, 7.4, 1.9, TERRA, top=ROOF, bottom=False)


def shoulders(m):
    """Six storey corners."""
    for side in (-1, 1):
        x0, x1 = sorted((side*22.2, side*33.15))
        block(m, x0, x1, -34.95, -18, BASE, 24.9, 22.4)
        s = m.wall((x0, -34.95), (x1, -34.95))
        bank(m, s, *((.1, 7.3) if side > 0 else (3.65, 10.85)), 3, 5, 24.9, 1+side, .72)
        f = m.wall((side*33.15, -35*side), (side*33.15, -18*side)) if side > 0 else \
            m.wall((-33.15, -18), (-33.15, -35))
        bank(m, f, *((3.6, 13.0) if side > 0 else (4.0, 13.4)), 3, 5, 24.9, 7+side, 1.0)
        x = sorted((side*29.5, side*33.6))
        pylon(m, *x, -35.4, -31.4, 26.8, (0, 1) if side > 0 else (0, 3))
        x = sorted((side*30.0, side*33.6))
        pylon(m, *x, -22.0, -17.9, 26.4, (1, 2) if side > 0 else (2, 3))


def centre(m):
    block(m, -22.2, 22.2, -35.15, -18, BASE, 31.7, 29.2)
    front = m.wall((-22.2, -35.15), (22.2, -35.15))
    for side in (-1, 1):
        for x0, x1, key in ((8.2, 13.2, 2), (16.4, 21.3, 9)):
            a, b = sorted((22.2+side*x0, 22.2+side*x1))
            bank(m, front, a, b, 2, 7, 31.7, key+side, .8)
        x = sorted((side*13.2, side*16.3))
        pylon(m, *x, -35.7, -33.9, 34.0, (0,))
        x = sorted((side*21.3, side*22.45))
        pylon(m, *x, -35.7, -33.9, 33.3, (0,))
        # Set-back upper return walls over the six storey corners
        r = m.wall((22.2, -35), (22.2, -18)) if side > 0 else m.wall((-22.2, -18), (-22.2, -35))
        bank(m, r, *((3, 14) if side > 0 else (3, 14)), 4, 2, 31.7, 4+side, 1.1, z0=BASE+5*STEP)
    # Pale upper stage behind the front parapet
    block(m, -17, 17, -28.4, -17.94, 29.2, 35.4, 33.5, TERRA)
    back = m.wall((22.2, -17.94), (-22.2, -17.94))
    back.panel(22.2, 29, 34, 4.5, BRICK, .02)
    for side in (-1, 1):
        a, b = sorted((22.2+side*7.4, 22.2+side*12.2))
        bank(m, back, a, b, 2, 8, 35.4, 5+side, .8)
        x = sorted((side*12.4, side*16.4))
        pylon(m, *x, -19.3, -17.5, 36.6, (2,))
    # Stair turret toward Madison Street
    m.box(19.2, -21.6, 29.2, 3.2, 3.6, 7.8, TERRA, top=PALE, bottom=False)
    if m.detail:
        m.wall((20.8, -19.8), (17.6, -19.8)).panel(1.6, 34.1, 1, 1.6, GLASS, .05)


def crown(m):
    """Eleven storey centre, fluted stage and stepped pyramid."""
    m.prism(rectangle(0, -26.65, 14.3, 17.9), BASE, 29.7, BRICK, cap=False)
    m.prism(rectangle(0, -26.65, 14.3, 17.9), 29.7, 35, TERRA, cap=PALE)
    f = m.wall((-7.15, -35.6), (7.15, -35.6))
    c = f.length/2
    bank(m, f, c-5.4, c+5.4, 3, 7, 30.3, 6, .95, arches=False, rise=0)
    f.panel(c, 30.2, 10.8, 4.5, DARK, .12)
    for i in range(10):
        s = c+(i-4.5)*1.2
        major = i % 3 == 0
        fin(f, s, .95 if major else .42, 29.5, 35.6 if major else 34.8, .62 if major else .4, PALE)
    for side in (-1, 1):
        fin(f, c+side*5.4, 1.0, BASE, 29.5, .6, BRICK)
        fin(f, c+side*6.6, .9, BASE, 32.6, .6, BRICK)
        fin(f, c+side*6.6, .75, 32.6, 34.9, .6, PALE)
    r = m.wall((7.15, -17.7), (-7.15, -17.7))
    bank(m, r, c-4.2, c+4.2, 3, 8, 35, 3, .75, arches=False)
    for side in (-1, 1):
        fin(r, c+side*4.45, .9, BASE, 34.6, .6, BRICK, PALE)
        fin(r, c+side*5.9, .8, BASE, 33.6, .5, BRICK, PALE)
        w = m.wall((7.15, -35.5), (7.15, -17.7)) if side > 0 else m.wall((-7.15, -17.7), (-7.15, -35.5))
        for i in range(5):
            fin(w, 1.3+i*3.8, .7, 31.8, 35.5, .3, PALE)
    for k in range(5):
        z = 35+k*.84
        m.prism(rectangle(0, -26.65, 12.7-k*1.6, 16.9-k*1.2), z, z+.84, PALE if k % 2 else TERRA, cap=PALE)
    # Flagpole, seen in the survey just west of centre
    x, y, top = -1.6, -30.8, 47.9
    m.column(x, y, 39.2, .15, top-39.2, metal("e3e4e1"), 6, .08)
    a = (x, y)
    def flag(s, z, w, h, tint):
        for q in (m.wall(a, (x+2.5, y)), m.wall((x+2.5, y), a)):
            q.panel(s if q.a == a else q.length-s, z, w, h, tint, .02)
    for i in range(5):
        flag(1.4, 46.05+i*.3, 2.3, .3, "b4343d" if i % 2 == 0 else "eeeae0")


def roofs(m):
    # Skylights over the garage, and the two larger housings among them
    m.box(.3, 20.2, 5.4, 4.8, 9.6, 3.1, TERRA, top=ROOF, bottom=False)
    m.box(.3, 10.0, 5.4, 8.6, 6.2, 4.3, "9ea5a5", top="878f90", bottom=False)
    for x in (-7.6, 7.0):
        m.box(x, 13, 5.4, 6.4, 36, .5, "c4c2b9", top="bdbcb4", bottom=False)
        for k in range(6 if m.detail else 0):
            m.box(x, -1.5+k*5.8, 5.9, 4.6, 2.2, .25, "d5d3ca", top=glass("8b979b"), bottom=False)
    if m.detail:
        for side in (-1, 1):
            for y in (-12, 0, 11, 29):
                m.box(side*25, y, 19.4, 1.4, 1.4, .8, metal("a3a7a5"), bottom=False)
            for x in (10.5, 18):
                m.box(side*x, -31.4, 29.2, 1.6, 1.6, 1, metal("a3a7a5"), bottom=False)


def build(m):
    ground_storey(m)
    wings(m)
    shoulders(m)
    centre(m)
    crown(m)
    entrance(m, m.wall((-33.6, -35.45), (33.6, -35.45)))
    roofs(m)
