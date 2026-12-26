"""Comcast Center, 1701 John F. Kennedy Boulevard, Philadelphia.

Local +Y faces Arch Street and -Y the plaza on Kennedy Boulevard. The floors
stand plumb on a cross-shaped plan. The mirrored faces are screens that run
past the floors, wider toward the street, so the four glazed corners narrow
on the way down.
"""
from zlib import crc32

from art import clear_glass, curtain, glass, glow, lit, metal, mirror, pavers, standing_seam, warm, washed

PLACE = dict(name="Comcast Center", at=[-75.16850496, 39.95478823], angle=-8.8,
             group="building", view=[0, 0, 134, 16.72, 62, -36], detail=52,
             replace=[
                 [(-29.9, -20.95), (-20, -20.95), (-20, -43.95), (19.4, -43.95), (19.4, -20.95),
                  (29.5, -20.95), (29.5, 20.95), (-49, 20), (-49, -11), (-42, -11), (-42, -19.2), (-29.9, -19.2)],
                 [(-17.2, -66.1), (16.2, -66.1), (16.2, -52.8), (-17.2, -52.8)]],
             lot=dict(surface="plaza",
                      ground=[(-28, -68), (31, -68), (31, 22), (-50, 22), (-50, -12), (-43, -12),
                              (-43, -22), (-28, -22)]))

FACE = mirror("9dbccb")
BACK = glass("63808a")
CORNER = curtain("6d8b90")
SPANDREL = glow("a9babb")
VEIL = washed("a8c1c4")
MULLION = metal("7f9caa")
CLEAR = clear_glass("b5d6d8")
STEEL = metal("c3cbca")
DARK = glass("334650")
ROOF = metal("8d9698")
STONE = "c9c5ba"
WOOD = washed("9c6b4b")
FLOOR = 4.07

SHAFT = (22.85, 13.45)
LONG = dict(half=19.8, foot=29.2, face=20.9, top=265.2)     # north and south
SHORT = dict(half=11.3, foot=20.6, face=29.6, top=249.6)    # east and west
CROWN = 296.6
COLUMNS = (-19.5, -13.2, -4.4, 4.4, 13.2, 19.0)


def frame(side):
    """Map (along, out) on one of the four sides to local x, y. 0 south, 1 east, 2 north, 3 west."""
    return [lambda u, o: (u, -o), lambda u, o: (o, u), lambda u, o: (-u, o), lambda u, o: (-o, -u)][side]


def wall(m, at, u0, u1, out, z0, z1, tint, v0=None, v1=None):
    """Upright face looking outward. v0 and v1 give a different width at the top."""
    v0, v1 = u0 if v0 is None else v0, u1 if v1 is None else v1
    m.quad((*at(u0, out), z0), (*at(u1, out), z0), (*at(v1, out), z1), (*at(v0, out), z1), tint)


def screen(m, side, spec, base, hole=None, behind=None):
    """One mirrored face, its opening, and the free edges that pass the floors."""
    at = frame(side)
    half, foot, face, top = spec["half"], spec["foot"], spec["face"], spec["top"]

    def w(z):
        return foot + (half-foot)*z/top

    def strip(z0, z1, a=None, b=None):
        """Between two heights. a and b limit it to one side of an opening."""
        wall(m, at, -w(z0) if a is None else a, w(z0) if b is None else b, face, z0, z1, FACE,
             -w(z1) if a is None else a, w(z1) if b is None else b)

    start = base
    if behind:          # the winter garden and atria cover the middle
        z, edge = behind
        strip(base, z, b=-edge)
        strip(base, z, a=edge)
        start = z
    if hole:
        r, z0, z1, deep = hole
        strip(start, z0)
        strip(z0, z1, b=-r)
        strip(z0, z1, a=r)
        strip(z1, top)
        wall(m, at, -r, r, deep, z0, z1, CORNER)
        m.quad((*at(-r, face), z0), (*at(r, face), z0), (*at(r, deep), z0), (*at(-r, deep), z0), ROOF)
        m.quad((*at(-r, deep), z1), (*at(r, deep), z1), (*at(r, face), z1), (*at(-r, face), z1), BACK)
        m.quad((*at(-r, face), z0), (*at(-r, deep), z0), (*at(-r, deep), z1), (*at(-r, face), z1), BACK)
        m.quad((*at(r, deep), z0), (*at(r, face), z0), (*at(r, face), z1), (*at(r, deep), z1), BACK)
    else:
        strip(start, top)
    # Floor joints, and single occupied rooms set among the dark ones.
    for f in range(4, int(top/FLOOR)):
        z = f*FLOOR
        gap = hole[0] if hole and hole[1]-.5 < z < hole[2]+.5 else 19.4 if behind and z < behind[0] else 0
        spans = ((-w(z), -gap), (gap, w(z))) if gap else ((-w(z), w(z)),)
        if m.detail or f % 4 == 0:
            for a, b in spans:
                wall(m, at, a, b, face+.05, z-.14, z+.14, MULLION)
        for i in range(-9, 10):
            u = i*3.05
            if crc32(b"%d/%d/%d" % (side, f, i)) % 37 == 0 and gap+1.4 < abs(u) < w(z+FLOOR)-1.4:
                wall(m, at, u-1.2, u+1.2, face+.06, z+.8, z+2.9, warm("a6cbe2"))
    for s in (-1, 1):       # rear and narrow edge of the free-standing part
        a, b, c = (*at(s*half, face-.28), base), (*at(s*w(base), face-.28), base), (*at(s*half, face-.28), top)
        m.tri(*((a, b, c) if s < 0 else (b, a, c)), BACK)
        e = [(*at(s*w(base), face-.28), base), (*at(s*w(base), face), base),
             (*at(s*half, face), top), (*at(s*half, face-.28), top)]
        m.quad(*(e if s < 0 else e[::-1]), STEEL)
    return at


def corners(m):
    """The pleated glass corners, with a pale line at every floor."""
    sx, sy = SHAFT
    lx, ly, sh, so = LONG["half"], LONG["face"]-.28, SHORT["half"], SHORT["face"]-.28
    for side, half, near, far, top in (
            # side, distance along it, from, to, height
            (1, lx, sy, ly, LONG["top"]), (3, lx, sy, ly, LONG["top"]),
            (0, sh, sx, so, SHORT["top"]), (2, sh, sx, so, SHORT["top"])):
        at = frame(side)
        for a, b in ((near, far), (-far, -near)):
            wall(m, at, a, b, half, 0, top, CORNER)
            if m.detail:
                for f in range(4, int(top/FLOOR)):
                    wall(m, at, a, b, half+.06, f*FLOOR-.38, f*FLOOR+.3, SPANDREL)
    for side, inner, outer, out, low in (
            (0, lx, sx, sy, SHORT["top"]), (2, lx, sx, sy, SHORT["top"]),
            (1, sh, sy, sx, LONG["top"]), (3, sh, sy, sx, LONG["top"])):
        at = frame(side)
        for a, b in ((inner, outer), (-outer, -inner)):
            wall(m, at, a, b, out, 0, 265.2, CORNER)
            # Wider, fewer lines at a distance keep the same overall brightness.
            step, up = (1, .3) if m.detail else (3, 1.66)
            for f in range(4, 65, step):
                wall(m, at, a, b, out+.06, f*FLOOR-.38, f*FLOOR+up, SPANDREL)
    # The three open storeys above the shorter wings.
    for side in (1, 3):
        at = frame(side)
        wall(m, at, -sh, sh, sx, SHORT["top"], 265.2, CORNER)
        for i in range(5):
            u = -8.8+4.4*i
            wall(m, at, u-1.95, u+1.95, sx+.06, 251, 262.6, warm("87918d") if i == 1+side//3 else DARK)


def crown(m):
    """Clear screens round the machinery, open at the four corners."""
    x, y = SHAFT
    m.box(0, 0, 265.2, 2*x, 2*y, .3, ROOF, bottom=False)
    m.box(0, 0, 265.5, 41.7, 23.1, 28.4, glass("6b7d82"), top=ROOF, bottom=False)
    for side, w, d in ((0, x, y), (1, y, x), (2, x, y), (3, y, x)):
        at = frame(side)
        wall(m, at, -w+2.2, w-2.2, d, 265.5, CROWN-.4, VEIL)
        m.quad((*at(w-2.2, d-.12), 265.5), (*at(-w+2.2, d-.12), 265.5),
               (*at(-w+2.2, d-.12), CROWN-.4), (*at(w-2.2, d-.12), CROWN-.4), VEIL)
        wall(m, at, -w, -w+2.2, d, 265.5, CROWN-.4, CLEAR)
        wall(m, at, w-2.2, w, d, 265.5, CROWN-.4, CLEAR)
        for u in (-w+.16, w-2.2):
            for v in ((u, u+1.9) if m.detail else (u,)):
                px, py = at(v, d-.18)
                m.box(px, py, 265.5, .3, .3, CROWN-265.9, STEEL, bottom=False)
        for i in range(1, 8):
            z = 265.5+i*3.9
            wall(m, at, -w, w, d+.05, z, z+.2, STEEL)
            for s in (-1, 1) if m.detail else ():
                a, b = at(s*(w-2.1), d-.2), at(s*(w-.1), d-.2)
                m.beam((*a, z), (*b, z+1.95), .07, STEEL, 3)
        px, py = at(0, d-.25)
        m.box(px, py, CROWN-.45, 2*w if side % 2 == 0 else .5, .5 if side % 2 == 0 else 2*w, .45, STEEL)
    # Four cooling wells and their raised frames.
    for cx in (-9.7, -3.3, 3, 9.5):
        m.box(cx, 0, 293.9, 5.3, 7.6, .7, STEEL, top=DARK, bottom=False)
        for s in (-1, 1):
            m.box(cx, s*4.3, 293.9, 4.6, .8, 2.7, STEEL, bottom=False)
        if m.detail:
            for s in (-1.7, 1.7):
                m.column(cx, s, 294.6, 1.35, .3, ROOF, 12, cap=DARK)
    if m.detail:
        for s in (-1, 1):       # window-washing track
            m.box(0, s*10.2, 293.9, 38, .4, .45, STEEL, bottom=False)


def glazed_hall(m, face, z0, z1, belts, back):
    """A clear volume on the plaza side with white posts behind the glass."""
    w, e, rear = -20, 19.4, -21.05
    m.quad((w, face, z0), (e, face, z0), (e, face, z1), (w, face, z1), CLEAR)
    m.quad((e, face, z0), (e, rear, z0), (e, rear, z1), (e, face, z1), CLEAR)
    m.quad((w, rear, z0), (w, face, z0), (w, face, z1), (w, rear, z1), CLEAR)
    m.quad((w, rear, z0), (e, rear, z0), (e, rear, z1), (w, rear, z1), back)
    m.box((w+e)/2, (face+rear)/2, z1-.7, e-w, rear-face, .7, STEEL, top=ROOF)
    for x in COLUMNS:
        m.box(x, face+.65, z0, .62, .62, z1-z0-.7, "e4e6df", top=False, bottom=False)
    for z in belts:
        m.box((w+e)/2, face+.1, z, e-w+.1, .5, .55, STEEL)
        for x in (w, e):
            m.box(x, (face+rear)/2, z, .3, rear-face, .55, STEEL)
    if m.detail:
        n = round((z1-z0)/2.05)
        for i in range(1, n):
            z = z0+(z1-z0)*i/n
            m.quad((w, face-.05, z), (e, face-.05, z), (e, face-.05, z+.13), (w, face-.05, z+.13), STEEL)
            for x, a, b in ((e+.05, face, rear), (w-.05, rear, face)):
                m.quad((x, a, z), (x, b, z), (x, b, z+.13), (x, a, z+.13), STEEL)


def lobby(m):
    glazed_hall(m, -25.7, 37.4, 78.5, (51.1, 64.8), DARK)
    glazed_hall(m, -37.6, .1, 37.4, (14.3,), WOOD)
    # Occupied rooms seen through the three stacked atria.
    for f in range(9):
        z = 38.6+f*4.45
        for i in range(8):
            if (f*5+i*3+f*i) % 7 < 2:
                x = -16.6+i*4.7
                m.quad((x-1.5, -21.2, z), (x+1.5, -21.2, z), (x+1.5, -21.2, z+1.7), (x-1.5, -21.2, z+1.7), warm("8b8577"))
        if m.detail and f % 3:
            m.box(-.3, -21.7, z-.75, 39, 1.1, .3, STEEL)
    # Three tall openings in the timber wall of the hall.
    for x in (-8.8, 0, 8.8):
        m.box(x, -21.25, .1, 6.1, .3, 11.2, DARK, bottom=False)
        if m.detail:
            for z in (15.2, 21.9, 28.6):
                m.box(x, -21.25, z, 6.6, .3, 3.4, warm("a88a63") if (x+z) % 3 < 1.1 else DARK)
    # Flat entrance canopy, 14.6 m up.
    m.box(-.35, -40.75, 14.35, 39.1, 5.9, .25, CLEAR)
    m.box(-.35, -43.8, 14.2, 39.3, .3, .5, STEEL)
    for x in COLUMNS:
        m.box(x, -40.7, 14.05, .28, 6, .4, STEEL)
        if m.detail:
            m.wire((x, -43.6, 14.6), (x, -37.6, 19.4), .05, STEEL)
    # Lower glass rooms beside the hall.
    for x, w in ((23.1, 6.6), (-23.4, 6.7)):
        m.box(x, -23.35, 0, w, 4.8, 14.5, CORNER, top=ROOF, bottom=False)
        m.box(x, -23.45, 14.2, w+.2, 5, .45, STEEL)
    m.light(0, -31, 6, 17, "ffcf95")
    m.light(0, -43, 5, 13, "ffd9ab")


def base(m):
    # Fourteen-metre shop storey on the streets.
    for side, spec in ((1, SHORT), (2, LONG)):
        at, w, out = frame(side), spec["foot"]-.7, spec["face"]+.08
        wall(m, at, -w, w, out, 0, 13.7, CORNER)
        wall(m, at, -w, w, out+.05, 13.7, 14.6, STEEL)
        n = 9 if side == 1 else 12
        for i in range(n+1):
            u = -w+2*w*i/n
            if m.detail:
                wall(m, at, max(-w, u-.22), min(w, u+.22), out+.06, 0, 13.7, STEEL)
            if i < n:
                shop = warm("a59372") if (i*5+side) % 4 == 0 else DARK
                c = u+w/n
                wall(m, at, c-w/n+.5, c+w/n-.5, out+.05, .3, 4.3, shop)
        wall(m, at, -w, w, out+.07, 4.7, 5.2, STEEL)
    m.box(15.4, 21.7, 10.6, 17, 1.4, .3, STEEL)


def podium(m):
    """The low block between the shaft and the neighbouring church annex."""
    green = "7f9168"
    m.box(-34.45, 16.6, 0, 29.1, 6.8, 14.6, STONE, top=ROOF, bottom=False)
    m.box(-39.4, 2.85, 0, 19.2, 20.7, 10.3, STONE, top=standing_seam("a9aca6"), bottom=False)
    m.box(-39.4, -9.25, 0, 19.2, 3.5, 5, STONE, top=ROOF, bottom=False)
    m.box(-35.8, -15.1, 0, 12.4, 8.2, 9.9, STONE, top=green, bottom=False)
    m.box(-24.7, -15.9, 0, 9.8, 9.2, 9.9, CORNER, top=green, bottom=False)
    m.box(-24.9, 12.3, 0, 9.8, 2, 10.3, STONE, top=ROOF, bottom=False)
    north = m.wall((-29.4, 20), (-49, 20))
    south = m.wall((-42, -19.2), (-20, -19.2))
    for face, n, h in ((north, 5, 14.6), (south, 6, 9.9)):
        w = face.length/n
        for i in range(n):
            s = (i+.5)*w
            face.panel(s, .4, w-.9, 4, warm("a59372") if i % 4 == 1 else DARK, .08)
            for z in (5.9, 10.3):
                if z+2.6 < h:
                    face.panel(s, z, w-1.1, 2.9, warm("948b77") if (i*3+int(z)) % 7 == 2 else DARK, .08)
        if m.detail:
            face.box(face.length/2, h-.3, face.length+.2, .5, .5, "ddd9ce")
            face.box(face.length/2, 4.7, face.length, .5, .35, "ddd9ce")
    if m.detail:
        for x, y, w, d, h in ((-41, 6, 5, 3.4, 2), (-35.5, -1.5, 3.4, 3.4, 1.7), (-44.8, -2, 2.6, 4.2, 1.5)):
            m.box(x, y, 10.3, w, d, h, STEEL, top=ROOF, bottom=False)


def plaza(m):
    """The café trellis on its plinth, with a long pool on the building side."""
    m.box(-.5, -59.4, 0, 34.6, 14.2, .45, "bdb8ac", top=pavers("c9c1b2"), bottom=False)
    m.box(-.5, -51.3, 0, 33, 1.6, .28, "a9a59b", top=glass("7fa6b4"), bottom=False)
    for y, z, x0, x1 in ((-53.6, 4.9, -17, 3), (-57.5, 7.2, -17, 16), (-60.5, 7.2, -17, 16), (-65.4, 6.4, -17, 16)):
        m.box((x0+x1)/2, y, z-.25, x1-x0, .3, .25, STEEL)
        for i in range(5):
            x = x0+.6+(x1-x0-1.2)*i/4
            m.box(x, y, .45, .24, .24, z-.7, STEEL, bottom=False)
    n = 23 if m.detail else 6
    for i in range(n):
        x = -16.7+32.4*i/(n-1)
        m.beam((x, -57.4, 7.2), (x, -60.6, 7.2), .09, STEEL, 3)
        m.beam((x, -60.6, 5.5), (x, -65.8, 6.6), .09, STEEL, 3)
        if x < 3:
            m.beam((x, -53.4, 4.9), (x, -57.4, 5.4), .09, STEEL, 3)
    m.box(-.5, -63.1, 5.7, 32.8, 4.4, .12, glass("a97f73"))
    m.box(-6, -59, .45, 13, 3, 2.9, DARK, top=STEEL, bottom=False)
    m.box(-6, -57.45, 1.3, 11.4, .1, 1.3, warm("b29a70"))
    for x in (24.6, 28.6):
        for y in (-41, -46):
            m.tree(x, y, 0, 6.6)
    m.light(-3, -58, 3.5, 9, "ffd29a")


def build(m):
    screen(m, 0, LONG, 0, hole=(12.2, 224, 252.6, 14.6), behind=(78.5, 19.4))
    screen(m, 2, LONG, 0, hole=(9.4, 244.4, 252.8, 14.6))
    screen(m, 1, SHORT, 0)
    screen(m, 3, SHORT, 10)
    corners(m)
    for y in (-1, 1):       # wing roofs
        m.box(0, y*17.2, 264.9, 39.6, 7.4, .3, ROOF, bottom=False)
    for x in (-1, 1):
        m.box(x*26.2, 0, 249.3, 6.8, 22.6, .3, ROOF, bottom=False)
    crown(m)
    lobby(m)
    base(m)
    podium(m)
    plaza(m)
