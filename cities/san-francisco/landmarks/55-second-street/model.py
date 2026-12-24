"""55 Second Street, San Francisco. Original stylized model in local metres.

-X faces Second Street, +Y Stevenson Street, -Y Jessie Street. Setbacks and
roof heights are rounded from public laser returns. See source.json.
"""
from math import cos, pi, sin
from zlib import crc32
from art import curtain, glass, lit, metal, window, warm

YC = -1.3   # the long elevations mirror about this line
XC = -5.75  # and the short ones about this one
PLACE = dict(name="55 Second Street", at=[-122.4003152, 37.7888303], angle=45.1,
             group="building", order=103, view=[-4, -1, 54, 18.05, 58, 14], detail=54,
             replace=[[(-19.4, -25.7), (-7.8, -26.8), (15.7, -26.0), (16.2, -.2), (23.2, -.1),
                       (23.3, 21.1), (16.1, 21.2), (14.5, 25.1), (-18.3, 25.2), (-19.3, 24.2)]])

STONE = "cfc2ac"
PALE = "e2dccd"
TRIM = "d6ccb9"
TEAL = glass("74b0a5")
MIXED = glass("4f828a")
DARK = glass("29485b")
SILVER = metal("c9d2d2")
ROOF = "b5b1a6"
FLOOR = 3.97
PODIUM = 30.1
TOP = 101.6
SCREEN = 105.5
LONG = (6.95, 10.25, 13.5)


def build(m):
    def face(side, plane):
        """Outward wall. Its s coordinate is world X or Y, whichever runs along it."""
        far = 60
        a, b, turn = {"w": ((plane, far), (plane, -far), -1), "e": ((plane, -far), (plane, far), 1),
                      "s": ((-far, plane), (far, plane), 1), "n": ((far, plane), (-far, plane), -1)}[side]
        wall = m.wall(a, b)
        return wall, lambda q: far+turn*q

    def pane(f, q, z, w, h, paint, out):
        f[0].panel(f[1](q), z, w, h, paint, out)

    def slab(f, q, z, w, h, depth, paint):
        f[0].box(f[1](q), z, w, depth, h, paint, depth/2)

    def room(key, floor):
        n = crc32(f"{key}/{floor}".encode()) % 100
        return (warm("3b5662") if n < 7 else window("31505f")) if n < 19 else None

    def bay(side, plane, q, lo, hi, w=1.95, louver=False):
        """A teal strip with one dark sash per storey and a slim central rib."""
        f = face(side, plane)
        pane(f, q, lo, w, hi-lo, TEAL, .06)
        first = round((lo-PODIUM)/FLOOR)
        k = first
        while PODIUM+k*FLOOR+3.3 < hi+.1:
            z = PODIUM+k*FLOOR+1.12
            if z >= lo:
                light = room(f"{side}{q:.1f}", k)
                if light:
                    pane(f, q-w*.245, z, w*.47, 2.12, light, .12)
                if not light:
                    pane(f, q, z, w*.96, 2.12, DARK, .12)
                elif m.detail:
                    pane(f, q+w*.245, z, w*.47, 2.12, DARK, .12)
            k += 1
        if m.detail:
            slab(f, q, lo, .13, hi-lo, .3, SILVER)
        if louver:
            pane(f, q, TOP-.2, w, SCREEN-TOP-.4, metal("8fa0a2"), .13)
            if m.detail:
                for i in range(-2, 3):
                    slab(f, q+i*.37, TOP-.2, .09, SCREEN-TOP-.4, .24, SILVER)

    def glazing(side, plane, q, w, lo, hi, ribs):
        """The broad glass channel in the middle of each elevation."""
        f = face(side, plane)
        pane(f, q, lo, w, hi-lo, MIXED, .07)
        k = round((lo-PODIUM)/FLOOR)
        step = w/ribs
        while PODIUM+k*FLOOR+3.3 < hi+.1:
            z = PODIUM+k*FLOOR+1.12
            if z >= lo:
                if m.detail:
                    pane(f, q, z, w-.1, 2.12, DARK, .12)
                    pane(f, q, z-1.05, w-.1, .98, TEAL, .12)
                for i in range(ribs):
                    light = room(f"c{side}{q:.1f}{i}", k)
                    if light:
                        pane(f, q+(i-(ribs-1)/2)*step, z, step*.72, 2.12, light, .17)
            k += 1
        for i in range(ribs+1):
            if m.detail:
                slab(f, q+(i-ribs/2)*step, lo, .17, hi-lo, .42, SILVER)

    def block(x0, x1, half, lo, hi, cap=ROOF, bands=True):
        """A symmetrical granite volume with its coping and pale stone courses."""
        w, d = x1-x0, 2*half
        x = (x0+x1)/2
        m.box(x, YC, lo, w, d, hi-lo, STONE, top=cap, bottom=False)
        if m.detail and bands:
            z = PODIUM+2*FLOOR
            while z < hi-1:
                if z > lo+.3:
                    m.box(x, YC, z-.24, w+.06, d+.06, .42, PALE, top=False, bottom=False)
                z += 2*FLOOR

    def parapet(x0, x1, half, z, h=.75, t=.42):
        for s in (-1, 1):
            m.box((x0+x1)/2, YC+s*(half-t/2), z, x1-x0+.1, t+.1, h, TRIM, bottom=False)
        for x in (x0+t/2, x1-t/2):
            m.box(x, YC, z, t+.1, 2*half-2*t, h, TRIM, bottom=False)

    # Podium, with the galleria wing toward the old California Farmers building.
    m.box(-2.2, YC, -2, 34.8, 51.4, 32, STONE, top=ROOF, bottom=False)
    m.box(18.95, 10.3, -2, 7.5, 21.8, 31.9, STONE, top=ROOF, bottom=False)
    # Tower volumes, widest at the bottom.
    block(-19.7, 11.6, 21.6, 30, 54.2)
    block(-15.8, 4.5, 24.5, 30, 62)
    block(7.9, 14.9, 18.85, 30, 62.2)
    block(-15.8, 4.5, 22.65, 62, 70)
    block(7.9, 11.9, 18.85, 62.2, 70)
    block(-19.7, 8.02, 20.0, 54.2, 77.8)
    block(-19.7, 8.02, 18.7, 77.8, TOP-.5)
    block(-15.8, 4.35, 20.8, 70, TOP-.5)

    if m.detail:
        parapet(-15.8, 4.5, 24.5, 62, .5)
        parapet(7.9, 14.9, 18.85, 62.2, .5)
    # The top edge: parapet at both scales, then tall screens above the lamp bays.
    for s in (-1, 1):
        m.box(XC, YC+s*20.58, TOP-.5, 20.2, .45, .6, TRIM, bottom=False)
        for x in (-19.47, 7.79):
            m.box(x, YC+s*17.0, TOP-.5, .46, 3.4, .6, TRIM, bottom=False)
            m.box(x, YC+s*10.4, TOP-.5, .46, 10.4, SCREEN-TOP+.5, STONE, bottom=False)
        m.box(-5.84, YC+s*15.55, TOP-.5, 27.2, .5, SCREEN-TOP+.5, STONE, bottom=False)

    # Long elevations.
    for s in (-1, 1):
        for i, o in enumerate(LONG):
            y = YC+s*o
            bay("w", -19.7, y, 30.6, TOP-.6, louver=True)
            bay("e", 14.9, y, 30.6, 61.3)
            bay("e", 11.9, y, 62.6, 69.4)
            bay("e", 8.02, y, 70.4, TOP-.6, louver=True)
        y = YC+s*16.9
        bay("w", -19.7, y, 30.6, TOP-1.2)
        bay("e", 14.9, y, 30.6, 61.3)
        bay("e", 11.9, y, 62.6, 69.4)
        bay("e", 8.02, y, 70.4, TOP-1.2)
        bay("w", -19.7, YC+s*20.0, 30.6, 52.8, 1.75)
        bay("w", -19.7, YC+s*3.5, 30.6, 60.4)
        bay("e", 14.9, YC+s*3.5, 30.6, 60.4)
    glazing("w", -19.7, YC, 2.5, 30.6, 62.2, 2)
    glazing("w", -19.7, YC, 9.8, 62.2, TOP-.1, 6)
    glazing("e", 14.9, YC, 2.5, 30.6, 61.3, 2)
    glazing("e", 8.02, YC, 9.8, 70.4, TOP-.1, 6)
    # Short elevations follow three shallow steps.
    for side, s in (("s", -1), ("n", 1)):
        for lo, hi, half in ((30.6, 61.3, 24.5), (62.6, 69.4, 22.65), (70.4, TOP-.8, 20.8)):
            for o in (-7.75, -4.45, 4.45, 7.75):
                bay(side, YC+s*half, XC+o, lo, hi)
            glazing(side, YC+s*half, XC, 4.7, lo, hi, 3)
        for lo, hi, half in ((30.6, 53.3, 21.6), (54.6, 77, 20.0), (78.2, TOP-1.2, 18.7)):
            for x in (-17.75, 6.3):
                bay(side, YC+s*half, x, lo, hi, 1.8)
        bay(side, YC+s*21.6, 9.6, 30.6, 53.3, 1.8)
        bay(side, YC+s*18.85, 13.3, 30.6, 61.3, 1.8)
        bay(side, YC+s*18.85, 9.9, 62.6, 69.4, 1.8)

    podium(m, face, pane, slab, room)
    torches(m)
    crown(m)


def podium(m, face, pane, slab, room):
    """Shops, belt course, four office floors, square attic windows, deep cornice."""
    west = [YC+s*o for s in (-1, 1) for o in (3.5, *LONG, 16.9, 20.15, 23.3)]
    short = [-17.75, XC-7.75, XC-4.45, XC+4.45, XC+7.75, 6.3, 9.6, 12.9]
    east = [YC-o for o in (3.5, *LONG, 16.9, 20.15, 23.3)]
    for side, plane, bays, mid in (("w", -19.6, west, YC), ("s", YC-25.7, short, XC),
                                   ("n", YC+25.7, short, XC), ("e", 15.2, east, None)):
        f = face(side, plane)
        for q in bays:
            pane(f, q, 10.5, 1.95, 15.3, TEAL if m.detail else MIXED, .06)
            light = room(f"attic{side}{q:.1f}", 0)
            pane(f, q, 26.9, 2.05, 1.95, light or DARK, .07)
            for k in range(4):
                light = room(f"p{side}{q:.1f}", k)
                if light:
                    pane(f, q-.48, 11.5+k*3.9, .92, 2.15, light, .12)
                if m.detail:
                    if light:
                        pane(f, q+.48, 11.5+k*3.9, .92, 2.15, DARK, .12)
                    else:
                        pane(f, q, 11.5+k*3.9, 1.87, 2.15, DARK, .12)
            if m.detail:
                slab(f, q, 10.5, .12, 15.3, .28, SILVER)
                slab(f, q, 26.6, 2.3, .28, .3, PALE)
        if mid is not None:
            w = 2.5 if side == "w" else 4.7
            pane(f, mid, 10.2, w, 19.8, MIXED, .07)
            if m.detail:
                for k in range(5):
                    pane(f, mid, 11.5+k*3.9, w-.1, 2.15, DARK, .12)
            for e in (-1, 1) if m.detail else ():
                slab(f, mid+e*w/2, 10.2, .18, 19.8, .4, SILVER)
        # Paired shopfronts, with lights in separate glazed bays.
        ordered = sorted(bays)
        if side == "w":
            shops = [(YC+s*o, 4.9) for s in (-1, 1) for o in (6.7, 13.4, 20.2)]
        elif side == "e":
            shops = [(q, 2.0) for q in ordered]
        else:
            shops = [(-17.75, 2.0), (XC-6.1, 4.9), (XC, 3.6), (XC+6.1, 4.9), (8.0, 4.9), (12.9, 2.0)]
        for i, (q, w) in enumerate(shops):
            pane(f, q, .25, w, 8.1, DARK, .07)
            if m.detail:
                pane(f, q, 3.9, w, 1.9, TEAL, .11)
            if side != "e" and w > 3:
                for j in (-1, 1):
                    if (i+j) % 3:
                        pane(f, q+j*w*.3, .7, w*.27, 2.7, warm("ae9a78"), .12)
            if m.detail:
                for j in range(-1, 2) if w > 3 else (0,):
                    slab(f, q+j*w/4, .25, .11, 8.1, .24, SILVER)
                slab(f, q, 3.55, w, .28, .26, SILVER)

    # Broken cornice and belt leave the glass channels open.
    def courses(z, h, out, paint):
        for s in (-1, 1):
            for x0, x1 in ((-19.6-out, XC-2.7), (XC+2.7, 15.2+out)):
                m.box((x0+x1)/2, YC+s*(25.7+out/2), z, x1-x0, out, h, paint)
            m.box(-19.6-out/2, YC+s*13.75, z, out, 23.9, h, paint)
        m.box(15.2+out/2, -13.8, z, out, 26.4, h, paint)
    courses(29.45, .7, .75, PALE)
    courses(9.05, .65, .38, TRIM)
    if m.detail:
        courses(29.0, .45, .4, TRIM)
        courses(25.95, .3, .12, PALE)
        courses(18.0, .4, .05, PALE)
        for s in (-1, 1):
            m.box(-2.2, YC+s*25.5, 30, 34.6, .35, .45, TRIM, bottom=False)
        m.box(-19.4, YC, 30, .35, 50.6, .45, TRIM, bottom=False)
        m.box(18.95, 21.0, 29.9, 7.5, .35, .45, TRIM, bottom=False)
        m.box(22.5, 10.3, 29.9, .35, 21, .45, TRIM, bottom=False)

    # Second Street portal: a plain stepped hood with no sign.
    f = face("w", -19.6)
    for s in (-1, 1):
        slab(f, YC+s*2.35, -.5, .9, 9.6, .55, TRIM)
    pane(f, YC, 0, 3.8, 8.6, DARK, .1)
    pane(f, YC, .2, 2.4, 2.8, warm("c49b64"), .15)
    for i in range(3 if m.detail else 1):
        slab(f, YC, 8.7+i*.5, 5.2+i*.45, .5 if m.detail else 1.5, 1.0+i*.35, TRIM)

    # Arched ends of the public galleria.
    for side, plane in (("s", -.6), ("n", 21.2)):
        wall, at = face(side, plane)
        s = at(19.2)
        if m.detail:
            wall.arch(s, .1, 5.0, 13.8, PALE, .06, 12)
        wall.arch(s, .1, 4.4, 13.4, DARK, .11, 12 if m.detail else 6)
        for j in (-1, 1):
            wall.panel(s+j*1.05, .5, 1.25, 4.2, warm("c4975b"), .16)
            wall.panel(s+j*1.05, 18, 1.5, 9.6, TEAL if m.detail else MIXED, .06)
        if m.detail:
            for z in (3.2, 6.2, 9.2):
                wall.box(s, z, 4.4, .2, .16, SILVER, .16)
            for j in (-1, 0, 1):
                wall.box(s+j*1.1, .1, .12, .2, 11, SILVER, .16)
            for j in (-1, 1):
                for z in (19.2, 23.1):
                    wall.panel(s+j*1.05, z, 1.42, 2.15, DARK, .11)


def torches(m):
    """Twenty bowl lamps on slim brackets, the building's night signature."""
    spots = [(x, YC+s*o, dx, 0) for x, dx in ((-19.7, -1), (8.02, 1)) for s in (-1, 1) for o in LONG]
    spots += [(XC+o, YC+s*20.8, 0, s) for s in (-1, 1) for o in (-7.75, -4.45, 4.45, 7.75)]
    n = 12 if m.detail else 5
    for x, y, dx, dy in spots:
        x, y = x+dx*1.1, y+dy*1.1
        if m.detail:
            m.column(x, y, 88.0, .34, 1.25, metal("a9afaa"), n, upper=1.08, cap=False)
            m.column(x, y, 89.25, 1.13, .3, metal("c6cbc5"), n, cap=lit("ffd79b"))
            m.column(x, y, 88.75, .96, .16, metal("e0e2dc"), n, cap=False)
            m.column(x, y, 83.0, .17, 5.0, SILVER, 6, cap=False)
            m.column(x, y, 82.3, .3, .8, metal("a9afaa"), 6)
            m.box(x-dx*.45, y-dy*.45, 82.7, .22+abs(dx)*.8, .22+abs(dy)*.8, .25, metal("a9afaa"))
        else:
            m.column(x, y, 88.0, .4, 1.55, metal("bcc2bc"), n, upper=1.13, cap=lit("ffd79b"))
            m.box(x, y, 82.4, .3, .3, 5.6, SILVER, top=False, bottom=False)


def crown(m):
    """Bow-fronted penthouse, plant, maintenance boom and four masts."""
    lo, hi = TOP-.5, 108.5
    steps = 10 if m.detail else 6
    # Counterclockwise. The arc bulges west toward Second Street.
    arc = [(-16.9-2.0*sin(pi*i/steps), YC+7.6*cos(pi*i/steps)) for i in range(steps+1)]
    ring = [(7.0, YC-7.6), (7.0, YC+7.6)] + arc
    m.prism(ring, lo, hi, metal("b9beb8"), cap="b9b5aa")
    for (a, b) in zip(arc, arc[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, lo, w.length, hi-lo-.5, curtain("527f86"), .06)
        if m.detail:
            w.box(0, lo, .15, .3, hi-lo, SILVER, .12)
            w.panel(w.length/2, lo+3.4, w.length, .35, SILVER, .1)
    e = m.wall((7.0, YC-7.6), (7.0, YC+7.6))
    e.panel(7.6, lo+.2, 14, hi-lo-.8, curtain("527f86"), .06)
    if m.detail:
        for i in range(7):
            e.box(.6+i*2.33, lo+.2, .15, .3, hi-lo-.8, SILVER, .12)
        rim = [(x*.995-.03, YC+(y-YC)*.985) for x, y in ring]
        for a, b in zip(rim, rim[1:]+rim[:1]):
            w = m.wall(a, b)
            w.box(w.length/2, hi, w.length, .3, .3, TRIM)
        m.box(3, -5, hi, 1.8, 2.6, .7, "9b9e99")

    # Plant placed from laser clusters around the penthouse.
    m.box(-6.2, 8.2, lo, 3.6, 4.4, 6.9, metal("aaaea8"), bottom=False)
    m.box(-12.8, 10.4, lo, 6.5, 6.6, 2.9, metal("979f9d"), bottom=False)
    m.box(-5.0, -11.2, lo, 6.6, 4.6, 6.4, metal("a5aaa5"), bottom=False)
    m.box(-2.2, -14.8, lo, 1.8, 3, 6.4, metal("b2b6b0"), bottom=False)
    m.box(-10.5, -12.4, lo, 2, 4.6, 3, metal("8b9492"), bottom=False)
    m.box(4, 11.4, lo, 4.2, 1.8, 1.9, metal("929a96"), bottom=False)
    m.box(4, -11.8, lo, 4.2, 2.6, 1.5, metal("929a96"), bottom=False)
    if m.detail:
        m.column(-12.8, 10.4, lo+2.9, 2.5, .5, metal("727d7e"), 16, cap="4b5659")
        for i in range(4):
            a = pi*i/4
            m.beam((-12.8-2.2*cos(a), 10.4-2.2*sin(a), lo+3.45),
                   (-12.8+2.2*cos(a), 10.4+2.2*sin(a), lo+3.45), .11, SILVER, 4)

    # Facade-maintenance boom, parked over the penthouse.
    m.box(-5.9, -3.6, 109.7, .9, 16, .8, metal("d0d2cb"))
    m.box(-5.9, 4.7, hi, 1.7, 1.4, 3.3, metal("bfc3bd"), bottom=False)
    m.box(-5.9, -6, hi, 1.7, 1.4, 1.2, metal("bfc3bd"), bottom=False)

    for x in (-9, -3):
        for s in (-1, 1):
            m.beam((x, YC+s*20.2, TOP-.5), (x, YC+s*20.2, 115.4), .17, metal("e2e5e1"),
                   6 if m.detail else 4, .06)
