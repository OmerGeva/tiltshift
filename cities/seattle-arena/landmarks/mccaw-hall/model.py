"""Marion Oliver McCaw Hall, Seattle Center.

Frame: +X east, +Y north, origin at 122.3502 W 47.6241 N. Zero is the
promenade at 33.3 m in the USGS 2021 survey. Mercer Street lies on the north.
"""
from math import hypot
from art import clear_glass, glass, metal, standing_seam, warm, washed

# The glazed lobby, surveyed from the north prow down to the south end.
CURVE = [(-41, 27.6), (-44.2, 28.7), (-48.4, 28.3), (-51.6, 26), (-53.4, 24),
         (-55.5, 20), (-56.9, 16), (-57.7, 12), (-57.6, 8), (-57.2, 2),
         (-56.5, -4), (-55.5, -10), (-54.4, -16), (-53.9, -22), (-53.9, -28),
         (-54.1, -36), (-54.8, -42), (-55.5, -48), (-56.4, -53.5)]
EAST = 29.8
MASK = CURVE+[(-49.3, -53.5), (-49.3, -70.6), (-32, -70.6), (-32, -53.5), (6.3, -53.5),
              (6.3, -73.2), (EAST, -73.2), (EAST, 31.8), (27.4, 31.8), (27.4, 39.6),
              (2, 39.6), (2, 31.7), (-27.4, 31.7), (-27.4, 23.5), (-41, 23.5)]
GROUND = [(-73, -54.6), (-50.3, -54.6), (-50.3, -71.6), (-30.4, -71.6), (-30.4, -54.5),
          (5.3, -54.5), (5.3, -73.8), (30, -73.8), (30, 32.8), (28.4, 32.8), (28.4, 40.6),
          (1, 40.6), (1, 32.8), (-40, 32.8), (-40, 30.4), (-73, 30.4)]

PLACE = dict(name="McCaw Hall", at=[-122.3502, 47.6241], angle=0,
             group="attraction", view=[-20, -14, 10, 18.2, 58, 128],
             anchor=[-20, -10, 30], detail=60, replace=[MASK])

CLAD = standing_seam("8b8c9d")
CLAD_DARK = metal("6c6e7d")
TRIM = metal("a7a9b5")
ROOF = "e5e6e4"
GRAVEL = "a9abad"
CREAM = washed("ded8ca")
LINING = "cfc9bb"
SLAB = "d3d0c8"
STEEL = metal("c3c8cb")
PANE = clear_glass("a9cfda")
DARK = glass("33414d")
ROOM = warm("5f605f")
LOBBY = warm("d8d3c7")
STACK = 21.2
SOFFIT = washed("c2c2c0")


def inset(ring, d):
    """Mitred inward offset of a counterclockwise ring."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n = (-(q[1]-p[1])/a, (q[0]-p[0])/a)
        k = (-(r[1]-q[1])/b, (r[0]-q[0])/b)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((q[0]+(n[0]+k[0])*s, q[1]+(n[1]+k[1])*s))
    return out


def block(m, ring, z, roof, lip, wall=CLAD, cap=ROOF):
    """A box with a real parapet around its roof."""
    inner = inset(ring, .4)
    m.sides(ring, z, ring, roof+lip, wall)
    m.cap(ring, roof+lip, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], roof+lip, TRIM)
    m.cap(inner, roof, cap)


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def bays(step):
    """Even bays along the curve. Coarser bays reuse the same points."""
    d = [0]
    for a, b in zip(CURVE, CURVE[1:]):
        d.append(d[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    n, out, j = 48, [], 0
    for i in range(0, n+1, step):
        t = d[-1]*i/n
        while j < len(d)-2 and d[j+1] < t:
            j += 1
        f = (t-d[j])/(d[j+1]-d[j])
        out.append(tuple(p+(q-p)*f for p, q in zip(CURVE[j], CURVE[j+1])))
    return out


def lobby(m):
    skin = bays(1 if m.detail else 2)
    half = bays(2)
    ring = half+[(6.3, -53.5), (6.3, 16.6), (-26.6, 16.6), (-26.6, 23.5), (-41, 23.5)]
    # Solid hall behind the lobby. Its west wall follows the glass.
    back = [(-41, 23.5)]+[(x+5.2, min(y, 23.5)) for x, y in half if -52 < y < 23.4]+[(-50.8, -53.5)]
    solid = back+ring[len(half):-1]
    m.sides(solid, 0, solid, 19.3, CLAD)
    for a, b in zip(back, back[1:]):
        w = m.wall(a, b)
        # Keep the north return plain so the prow does not glow as one sheet.
        w.panel(w.length/2, .1, w.length, 19.1, LINING if abs(a[1]-b[1]) < 1 else CREAM, .06)
    block(m, ring, 19, 19.7, .5, TRIM)
    # Lobby balconies and a scatter of lit rooms behind the glass.
    inner = back[1:]
    for f, z in enumerate((4.7, 9.2, 13.7)):
        for i, (a, b) in enumerate(zip(inner, inner[1:])):
            out = 2.7
            p, q = (a[0]-out, a[1]), (b[0]-out, b[1])
            m.quad((*p, z), (*q, z), (*b, z), (*a, z), SLAB)
            m.quad((*p, z-.45), (*q, z-.45), (*q, z), (*p, z), SLAB)
            if (i*5+f*7+i*f) % 11 < 5:
                w = m.wall(a, b)
                w.panel(w.length/2, z+.35, w.length*.62, 3.1, LOBBY, .12)
    for i, (a, b) in enumerate(zip(inner, inner[1:])):
        if i % 3 != 1:
            w = m.wall(a, b)
            w.panel(w.length/2, .3, w.length*.7, 3.5, LOBBY, .12)
    for i, (x, y) in enumerate(half[2:-1]):
        if i % 2 == 0:
            m.beam((x+1.5, y, 0), (x+1.5, y, 19), .23, STEEL, 6 if m.detail else 4)
    for a, b in zip(skin, skin[1:]):
        m.quad((*a, .1), (*b, .1), (*b, 19.1), (*a, 19.1), PANE)
        w = m.wall(a, b)
        w.panel(w.length/2, 4.66, w.length, .3, CLAD_DARK, .05)
        for z in (9.7, 14.5):
            w.panel(w.length/2, z, w.length, .13 if m.detail else .17, STEEL, .05)
    for i, (x, y) in enumerate(skin):
        if m.detail:
            m.wire((x, y, .1), (x, y, 20.7), .055, STEEL)
    # South return of the glass box.
    m.quad((-56.4, -53.5, .1), (-50.8, -53.5, .1), (-50.8, -53.5, 19.1), (-56.4, -53.5, 19.1), PANE)
    m.quad((-41, 23.5, .1), (-41, 27.6, .1), (-41, 27.6, 19.1), (-41, 23.5, 19.1), PANE)
    # Entries face the promenade through plain grey portals.
    for y, x in ((13.5, -57.6), (-38, -54.4)):
        m.box(x-1.1, y, 0, 3.2, 7.4, 4.1, CLAD_DARK, bottom=False)
        m.box(x-2.75, y, .1, .1, 5.6, 3, ROOM, top=False, bottom=False)
        m.box(x-4.5, y, 4.15, 6.4, 9, .16, STEEL)
        if m.detail:
            for t in (-4, 4):
                m.column(x-7.2, y+t, 0, .13, 4.15, STEEL, 6)
            for t in (-1.4, 0, 1.4):
                m.box(x-2.83, y+t, .1, .1, .12, 3, CLAD_DARK, top=False, bottom=False)
        m.light(x-4, y, 3.4, 7, "ffd49a")
    for y in (20, 2, -10, -24, -48):
        m.light(-60, y, 3, 8, "ffdcae")


def auditorium(m):
    # Shallow ridge measured at y -14, falling evenly to both sides.
    w, e, s, r, n = -36.5, 6, -36, -13.9, 8.4
    low, top = 19.3, 26.55
    m.quad((w, s, low), (e, s, low), (e, r, top), (w, r, top), GRAVEL)
    m.quad((w, r, top), (e, r, top), (e, n, low), (w, n, low), GRAVEL)
    m.tri((w, n, low), (w, s, low), (w, r, top), CLAD)
    m.box(-39.3, -14, 19.7, 5.5, 28.6, 1.65, TRIM, top=ROOF, bottom=False)
    for x, y, a, b in ((-37.7, 16.2, 7.2, 7.4), (-30, -39.7, 7, 8.5), (4, -44, 6.8, 9)):
        block(m, rect(x-a/2, y-b/2, x+a/2, y+b/2), 19.6, 22.95, .3)
    m.box(-12, -42, 19.6, 24, 6, .5, TRIM, top=ROOF, bottom=False)


def tower(m):
    ring = [(6.3, -32), (EAST, -32), (EAST, 8.6), (23.3, 8.6), (23.3, 3.2), (6.3, 3.2)]
    block(m, ring, 0, 36.4, 1.1)
    m.box(17.8, -14.2, 36.35, 5, 15, .5, metal("9aa3a8"), bottom=False)
    if m.detail:
        for y in range(-20, -7, 3):
            m.box(17.8, y, 36.86, 4.7, .16, .1, TRIM, bottom=False)
        for a, b in (((7, -31.3), (15.3, -21.7)), ((29.1, -31.3), (20.3, -21.7)),
                     ((7, 2.5), (15.3, -6.7)), ((29.1, 2.5), (20.3, -6.7))):
            m.wire((*a, 36.44), (*b, 36.44), .06, TRIM)
        for w in m.walls(ring):
            for z in (21.4, 28.9):
                w.panel(w.length/2, z, w.length, .1, CLAD_DARK, .04)
    block(m, [(6.3, 3.2), (23.3, 3.2), (23.3, 8.6), (EAST, 8.6), (EAST, 16.6), (6.3, 16.6)],
          0, 17.7, 1.8)


def ribbon(m, a, b, n, z=.35, h=2.8):
    """Street glazing with a few lit bays, the same at both scales."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, h, DARK, .05)
    for i in range(n):
        s = w.length*(i+.5)/n
        if (i*7+3) % 10 < 3:
            w.panel(s, z+.1, w.length/n*.86, h-.2, ROOM, .1)
    if m.detail:
        for i in range(n+1):
            w.box(min(max(w.length*i/n, .1), w.length-.1), z, .11, .16, h, TRIM, .1)


def mercer(m):
    # Flush street wall, then the deeper box carried on square piers.
    block(m, [(-27.4, 16.6), (2, 16.6), (2, 31.7), (-27.4, 31.7)], 0, 15.2, .5)
    ribbon(m, (1.9, 31.7), (-27.4, 31.7), 18)
    ribbon(m, (-27.4, 31.7), (-27.4, 23.6), 5)
    block(m, rect(2, 16.6, 27.4, 39.6), 4.4, 15.1, .7)
    m.quad((2, 39.6, 4.4), (27.4, 39.6, 4.4), (27.4, 16.6, 4.4), (2, 16.6, 4.4), SOFFIT)
    m.sides(rect(2, 16.6, 27.4, 32), 0, rect(2, 16.6, 27.4, 32), 4.4, CLAD_DARK)
    ribbon(m, (27.3, 32), (2.1, 32), 16, .3, 3.6)
    for x in (2.8, 14.7, 26.6):
        m.box(x, 38.8, 0, 1.2, 1.2, 4.4, CLAD_DARK, top=False, bottom=False)
    for x in (8, 21):
        m.light(x, 36, 3.8, 6.5, "ffd9a6")
    block(m, rect(27.4, 16.6, EAST, 31.8), 0, 9.1, .3)
    # Upper landing of the garage crossing. The public bridge is outside the lot.
    m.box(-34, 27.6, 5.9, 13, 8, .4, TRIM, top=ROOF)
    m.box(-34, 27.4, 2.5, 13, 7.6, .4, SLAB)
    m.box(-34, 25, 0, 12.6, 3, 5.9, DARK, top=False, bottom=False)
    for x in (-39.8, -28.2):
        m.column(x, 30.8, 0, .28, 5.9, STEEL, 8 if m.detail else 5, cap=False)
    m.box(12, 20.9, 15.1, 3, 2.6, 1.1, TRIM, bottom=False)
    m.box(22.6, 18.6, 15.1, 5, 2.6, 1.9, TRIM, bottom=False)
    if m.detail:
        w = m.wall((27.4, 39.6), (2, 39.6))
        w.panel(w.length/2, 9.7, w.length, .1, CLAD_DARK, .04)
        w = m.wall((2, 31.7), (-27.4, 31.7))
        w.panel(w.length/2, 9.3, w.length, .1, CLAD_DARK, .04)


def service(m):
    ring = rect(6.3, -73.2, EAST, -32)
    block(m, ring, 0, 14.9, .35)
    m.box(18, -54, 14.9, .5, 25, .35, TRIM, bottom=False)
    sw = rect(-49.3, -70.6, -32, -53.5)
    block(m, sw, 0, 14.5, .5)
    # High workshop glazing looks over the service court.
    for a, b, n in (((-49.3, -70.6), (-32, -70.6), 8), ((-32, -70.6), (-32, -62), 4)):
        w = m.wall(a, b)
        w.panel(w.length/2, 10.6, w.length-1.4, 2.5, DARK, .05)
        for i in range(n):
            if (i*3+n) % 7 < 2:
                w.panel(.7+(w.length-1.4)*(i+.5)/n, 10.7, (w.length-1.4)/n*.86, 2.3, ROOM, .1)
        if m.detail:
            for i in range(n+1):
                w.box(.7+(w.length-1.4)*i/n, 10.6, .12, .14, 2.5, TRIM, .09)
            w.panel(w.length/2, 11.8, w.length-1.4, .09, TRIM, .13)
    # Tall flue frame against the service court wall.
    for y in (-66.1, -63.3):
        m.box(-31.4, y, 0, .5, .5, STACK, STEEL, bottom=False)
    m.box(-31.4, -64.7, STACK-.5, .5, 2.4, .5, STEEL)
    if m.detail:
        for z in (4, 8, 12):
            m.box(-31.4, -64.7, z, .3, 2.4, .25, STEEL)
        w = m.wall((-32, -53.5), (6.3, -53.5))
        for z in (6.4, 12.8):
            w.panel(w.length/2, z, w.length, .1, CLAD_DARK, .04)
        for x, y in ((-46, -58), (-37, -64), (12, -45), (24, -60), (11, 27), (-8, 25), (-47, -40), (-46, 6)):
            z = 19.7 if x < -45 and y > -50 else 14.9
            m.box(x, y, z-.4, 1.1, 1.1, 1.1, TRIM, bottom=False)


def frames(m):
    """Bare steel frames across the promenade, surveyed in pairs. The mesh artwork is omitted."""
    ys = (28.2, 22.3, 10.2, 4, -8.2, -14.2, -26.4, -32.7, -44.8, -51)
    top = 14.4
    for i, y in enumerate(ys):
        x = -70.8 if i == 0 else -72.2
        m.column(x, y, 0, .38, top+.3, STEEL, 10 if m.detail else 5)
        far = next(a[0]+(b[0]-a[0])*(a[1]-y)/(a[1]-b[1])
                   for a, b in zip(CURVE[2:], CURVE[3:]) if a[1] >= y >= b[1])
        m.box((x+far)/2, y, top-.5, far-x, .32, .5, STEEL)
    for a, b in zip(ys[::2], ys[1::2]):
        for z in (4.9, 10.3):
            m.box(-72.2, (a+b)/2, z, .25, a-b, .4, STEEL)


def build(m):
    lobby(m)
    auditorium(m)
    tower(m)
    mercer(m)
    service(m)
    frames(m)
