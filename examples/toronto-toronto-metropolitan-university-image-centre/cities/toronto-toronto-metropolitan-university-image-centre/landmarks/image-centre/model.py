"""The Image Centre and School of Image Arts, 33 Gould Street, Toronto."""
from art import floodlit, glass, metal, warm


OUTLINE = [(-16.1, -40.4), (2.2, -40.4), (2.2, -44.6), (7.6, -44.6), (7.6, -43.2),
           (20.2, -42.7), (20.2, 39.2), (-7.5, 39.2), (-7.5, 39.8), (-21.1, 39.8),
           (-21.1, 5.9), (-24.4, 5.9), (-26.7, 3.4), (-26.7, -3.5), (-24.4, -5.2),
           (-21, -9.3), (-16.1, -9.3)]
# Service lanes run right beside the west and south walls, so the paving stops there.
GROUND = [(-16.3, -40.6), (2, -40.6), (2, -44.75), (7.8, -44.75), (7.8, -43.4),
          (21.2, -42.9), (21.2, 40.2), (-6.5, 40.2), (-6.5, 40.8), (-22.1, 40.8),
          (-22.1, 6.9), (-24.9, 6.9), (-27, 3.8), (-27, -3.8), (-24.7, -5.5),
          (-21.2, -9.6), (-16.3, -9.6)]

PLACE = dict(name="The Image Centre", at=[-79.379170200, 43.657436321],
             group="attraction", angle=16.6, view=[-4, 8, 5, 18.05, 57, 121],
             detail=54, replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

# Levels in metres. Only TOWER is surveyed.
TOWER, MAIN, RING, SOUTH_RING, BOX = 17.8, 15.0, 12.4, 11.7, 8.9
SOFFIT, FLOOR = 4.1, 8.2
BAY, CELL, ROW = 1.55, 3.1, 1.9

ROOF, WHITE = "e4e5e0", metal("dfe3e3")
FIN, DARK = metal("cfd5d6"), metal("4b5359")
PALE, DEEP = glass("8fa9b4"), glass("5b717c")
SMOKE, LOUVRE = glass("566168"), metal("a9afb1")
ROOM, LOBBY = warm("8a9fa7"), warm("717d81")
JOINT, BASE = "d2d7d8", "b4b9b9"
CONCRETE, PLANT = "aaa79d", metal("b9bfc1")
# A calm invented light scene for the coloured skin. White by day.
GLOW = [floodlit(c) for c in ("5b48a6", "7a4bb2", "4062b0", "9d4b9c", "3a80ab", "b5743a")]


def pick(*k):
    """A small repeatable hash, the same at both detail levels."""
    n = 2166136261
    for v in k:
        n = ((n ^ (v+97))*16777619) & 0xffffffff
        n ^= n >> 13
    return n


def box_ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def lid(m, ring, top, inset, drop=.4, tint=ROOF):
    """A white parapet around a slightly sunken roof."""
    w, s = (min(p[i] for p in ring)+inset for i in (0, 1))
    e, n = (max(p[i] for p in ring)-inset for i in (0, 1))
    inner = box_ring(w, s, e, n)
    m.cap(ring, top, WHITE, [inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, top-drop), (*a, top-drop), (*a, top), (*b, top), WHITE)
    m.cap(inner, top-drop, tint)


def skin(m, a, b, low, high, key):
    """Frosted glass over coloured lamps, in a sheet of separate panels."""
    face = m.wall(a, b)
    n = max(1, round(face.length/CELL))
    step = face.length/n
    z, r = low, int(low/ROW)
    while z < high-.01:
        top = min(high, (r+1)*ROW)
        if high-top < .3:
            top = high
        for i in range(n):
            # Colours drift in broad patches, with a few contrasting panels.
            k = pick(key, i, r)
            c = (i//4+r//2+key) % 4 if k % 5 else k//5 % 6
            face.panel(step*(i+.5), z, step, top-z, GLOW[c], 0)
        if m.detail and z > low:
            face.panel(face.length/2, z-.03, face.length, .06, JOINT, .03)
        z, r = top, r+1
    if m.detail:
        for i in range(1, 2*n):
            face.panel(step*i/2, low, .06, high-low, JOINT, .03)
    return face


def glazing(m, a, b, floors, key, tint, fins=True, share=30, room=ROOM):
    """Dark panes behind fins. Rooms light up in short groups of bays."""
    face = m.wall(a, b)
    n = max(1, round(face.length/BAY))
    step = face.length/n
    low, high = floors[0], floors[-1]
    face.panel(face.length/2, low, face.length, high-low, tint, 0)
    for f, (z, top) in enumerate(zip(floors, floors[1:])):
        for i in range(n):
            if pick(key, f, i//3) % 100 < share and pick(key, f, i, 7) % 5:
                face.panel(step*(i+.5), z+.3, step-.16, top-z-.6, room, .04)
        if f:
            face.panel(face.length/2, z-.13, face.length, .26, FIN, .07)
    if fins and m.detail:
        for i in range(n+1):
            face.box(min(max(step*i, .05), face.length-.05), low, .09, .26, high-low, FIN, .1)
    return face


def core(m):
    """The old warehouse in its new skin, with the taller studio to the north."""
    tower = box_ring(-16, 19.5, 14.5, 37.2)
    lid(m, tower, TOWER, .45)
    skin(m, (14.5, 37.2), (-16, 37.2), RING-.4, TOWER, 1)
    skin(m, (14.5, 19.5), (14.5, 37.2), RING-.4, TOWER, 2)
    skin(m, (-16, 19.5), (14.5, 19.5), MAIN-.4, TOWER, 3)
    west = skin(m, (-16, 37.2), (-16, 19.5), BOX-.4, TOWER, 4)
    hall = [(-16, -40.4), (2.3, -40.4), (2.3, -43.2), (14.5, -43.2), (14.5, 19.5), (-16, 19.5)]
    m.cap(hall, MAIN, WHITE, [[(-15.55, 19.5), (14.05, 19.5), (14.05, -42.75),
                              (2.75, -42.75), (2.75, -39.95), (-15.55, -39.95)]])
    inner = [(-15.55, -39.95), (2.75, -39.95), (2.75, -42.75), (14.05, -42.75), (14.05, 19.5), (-15.55, 19.5)]
    for a, b in zip(inner[-1:]+inner[:4], inner[:5]):
        m.quad((*b, MAIN-.4), (*a, MAIN-.4), (*a, MAIN), (*b, MAIN), WHITE)
    m.cap(inner, MAIN-.4, ROOF)
    skin(m, (14.5, -43.2), (14.5, 19.5), SOUTH_RING-.4, MAIN, 5)
    skin(m, (-16, 19.5), (-16, 6.7), BOX-.4, MAIN, 6)
    lane = skin(m, (-16, 6.7), (-16, -40.4), 3.2, MAIN, 7)
    skin(m, (-16, -40.4), (2.3, -40.4), 3.2, MAIN, 8)
    skin(m, (2.3, -40.4), (2.3, -43.2), 3.2, MAIN, 9)
    skin(m, (2.3, -43.2), (14.5, -43.2), 3.2, MAIN, 10)
    for a, b in [((-16, 6.7), (-16, -40.4)), ((-16, -40.4), (2.3, -40.4)),
                 ((2.3, -40.4), (2.3, -43.2)), ((2.3, -43.2), (14.5, -43.2))]:
        f = m.wall(a, b)
        f.panel(f.length/2, 0, f.length, 3.2, BASE, 0)
    for face, s, z, w, h in [(west, 3.6, 9.4, 3.1, 2.9), (west, 10.1, 9.4, 3.1, 2.9),
                             (lane, 3.6, 4.7, 3.1, 3.3)]:
        face.panel(s, z, w, h, LOUVRE, .08)
        if m.detail:
            for i in range(1, 8):
                face.panel(s, z+h*i/8, w, .07, DARK, .11)
    for s, w in [(19.5, 3.4), (25.2, 3.4), (33, 1.3)]:
        lane.panel(s, 0, w, 2.8, DARK, .06)
    m.box(4.95, -43.9, 0, 5.3, 1.4, 4.2, BASE, top=ROOF, bottom=False)


def ring(m):
    """A band of glass around the Gould and Bond corner, open below it."""
    # Bond Street. The northern bays float over a deep porch.
    glazing(m, (20.1, 14), (20.1, 39.1), (SOFFIT, FLOOR, RING-.35), 21, PALE)
    glazing(m, (20.1, -13.2), (20.1, 14), (.35, SOFFIT, FLOOR, RING-.35), 22, PALE)
    glazing(m, (20.1, -42.6), (20.1, -13.2), (.35, SOFFIT, FLOOR, SOUTH_RING-.35), 23, PALE)
    # Gould Street and the short glass return above the entrance box.
    glazing(m, (20.1, 39.1), (-.1, 39.1), (SOFFIT, FLOOR, RING-.35), 24, PALE)
    glazing(m, (-.1, 39.1), (-7.5, 39.1), (.35, SOFFIT, FLOOR, RING-.35), 25, PALE)
    glazing(m, (-7.5, 39.1), (-16.6, 39.1), (BOX, RING-.35), 26, PALE)
    glazing(m, (-16.6, 39.1), (-16.6, 37.2), (BOX, RING-.35), 27, PALE)
    m.wall((-16.6, 37.2), (-16, 37.2)).panel(.3, BOX, .6, RING-BOX, WHITE, 0)
    # The end toward the lane is plain frosted glass.
    end = m.wall((14.5, -42.6), (20.1, -42.6))
    end.panel(2.8, 0, 5.6, SOUTH_RING, WHITE, 0)
    end.panel(3.4, 0, 1.5, 2.5, DARK, .06)
    # Thin white copings, with a step where the southern roof drops.
    for a, b, top in [((20.1, -42.6), (20.1, -13.2), SOUTH_RING), ((20.1, -13.2), (20.1, 39.1), RING),
                      ((20.1, 39.1), (-16.6, 39.1), RING), ((-16.6, 39.1), (-16.6, 37.2), RING)]:
        f = m.wall(a, b)
        f.panel(f.length/2, top-.35, f.length, .35, WHITE, .0)
    m.cap(box_ring(14.5, -42.6, 20.1, -13.2), SOUTH_RING, ROOF)
    m.cap([(14.5, -13.2), (20.1, -13.2), (20.1, 39.1), (-16.6, 39.1), (-16.6, 37.2), (14.5, 37.2)], RING, ROOF)
    m.wall((14.5, -13.2), (20.1, -13.2)).panel(2.8, SOUTH_RING, 5.6, RING-SOUTH_RING, WHITE, 0)
    # Plinth under the glass that reaches the pavement.
    for a, b in [((20.1, -42.6), (20.1, 14)), ((-.1, 39.1), (-7.5, 39.1))]:
        f = m.wall(a, b)
        f.panel(f.length/2, 0, f.length, .35, BASE, 0)


def porch(m):
    """Recessed cafe and entry glass below the floating corner."""
    m.quad((15.2, 14, SOFFIT), (15.2, 39.1, SOFFIT), (20.1, 39.1, SOFFIT), (20.1, 14, SOFFIT), WHITE)
    m.quad((-.1, 37.2, SOFFIT), (-.1, 39.1, SOFFIT), (15.2, 39.1, SOFFIT), (15.2, 37.2, SOFFIT), WHITE)
    glazing(m, (15.2, 14), (15.2, 37.2), (0, SOFFIT), 31, DEEP, share=45, room=LOBBY)
    glazing(m, (15.2, 37.2), (-.1, 37.2), (0, SOFFIT), 32, DEEP, share=45, room=LOBBY)
    glazing(m, (20.1, 14), (15.2, 14), (0, SOFFIT), 33, DEEP, fins=False)
    glazing(m, (-.1, 37.2), (-.1, 39.1), (0, SOFFIT), 34, DEEP, fins=False)
    for y in (22.3, 30.6, 38):
        m.column(19.2, y, 0, .28, SOFFIT, WHITE, 8, cap=False)
    for x in (4.6, 11.9):
        m.column(x, 38.3, 0, .28, SOFFIT, WHITE, 8, cap=False)
    m.light(18, 33, 3.2, 7, "ffd9a6")
    m.light(18, 20, 3.2, 6, "ffd9a6")


def entrance(m):
    """The two-storey gallery front beside the pond, wrapping onto Gould."""
    low, sill = 3.8, 7
    corners = [(-7.5, 39.8), (-21.1, 39.8), (-21.1, 6.7), (-16, 6.7)]
    for i, (a, b) in enumerate(zip(corners, corners[1:])):
        f = glazing(m, a, b, (low, sill), 41+i, SMOKE, share=48, room=LOBBY)
        f.panel(f.length/2, sill, f.length, BOX-sill-.25, glass("4a555c"), .02)
        f.panel(f.length/2, low-.2, f.length, .25, WHITE, .06)
        f.panel(f.length/2, sill-.09, f.length, .18, DARK, .09)
        if m.detail:
            n = round(f.length/BAY)
            for j in range(n+1):
                s = min(max(f.length*j/n, .05), f.length-.05)
                f.box(s, sill, .09, .26, BOX-sill-.25, metal("7f898e"), .1)
    # A crisp projecting roof edge.
    slab = [(-21.45, 6.5), (-16, 6.5), (-16, 37.2), (-16.6, 37.2), (-16.6, 39.1), (-7.3, 39.1), (-7.3, 40.1), (-21.45, 40.1)]
    m.prism(slab, BOX-.25, BOX, WHITE, cap=ROOF, bottom=True)
    m.wall((-7.5, 39.1), (-7.5, 39.8)).panel(.35, low, .7, BOX-low, WHITE, 0)
    # The corner door stands back beneath the gallery.
    m.quad((-20.9, 29.2, low), (-20.9, 39.8, low), (-16.6, 39.8, low), (-16.6, 29.2, low), WHITE)
    glazing(m, (-20.5, 29.2), (-20.5, 7.4), (.25, low-.2), 51, DEEP, share=55, room=LOBBY)
    glazing(m, (-16.6, 39.1), (-16.6, 29.2), (0, low), 52, DEEP, share=60, room=LOBBY)
    glazing(m, (-16.6, 29.2), (-20.5, 29.2), (0, low), 53, DEEP, share=60, room=LOBBY)
    glazing(m, (-7.5, 39.1), (-16.6, 39.1), (.25, low), 54, DEEP, share=45, room=LOBBY)
    f = m.wall((-20.5, 29.2), (-20.5, 7.4))
    f.panel(f.length/2, 0, f.length, .25, BASE, 0)
    f = m.wall((-7.5, 39.1), (-16.6, 39.1))
    f.panel(f.length/2, 0, f.length, .25, BASE, 0)
    m.wall((-20.5, 7.4), (-16, 7.4)).panel(2.25, 0, 4.5, low, BASE, 0)
    m.column(-20.3, 38.9, 0, .26, low, WHITE, 8, cap=False)
    # A blank panel hangs beside the doors where the real one has lettering.
    m.box(-18.9, 29.6, .9, 1.2, .12, 2.2, DARK, bottom=False)
    m.light(-19, 35, 3, 8, "ffd9a6")
    m.light(-22, 18, 2.6, 6, "ffe3bd")


def plant(m):
    """Chillers and ducts on the white roof, and the low sheds by the pond."""
    z = MAIN-.4
    # Two banks of fans stand on an open frame.
    for x in (3.3, 7.4):
        m.box(x, -9.3, z+.7, 2.7, 10.8, 1.5, PLANT, top=metal("8d9598"), bottom=False)
        if m.detail:
            for i in range(6):
                for s in (-.65, .65):
                    m.column(x+s, -14+1.88*i, z+2.2, .52, .12, DARK, 8)
    for y in (-15, -9.3, -3.6):
        m.box(5.4, y, z+.35, 9.6, .3, .35, DARK, bottom=False)
    m.box(1.4, 15.2, z, 2.6, 5.6, 2, PLANT, bottom=False)
    m.box(8.6, 15.4, z, 9.2, 5, .55, "d5d7d2", bottom=False)
    m.box(-13.7, 7.2, z, 2.4, 9, .9, "eceeea", bottom=False)
    m.box(-4.7, -30.4, z, 5.4, 3.1, 1.1, "eceeea", bottom=False)
    m.box(-1.6, -21.6, z, 1.4, 2.6, 1.2, PLANT, bottom=False)
    if m.detail:
        for x, y, r, h in [(-1.8, -17.8, .35, 1.5), (-5.6, 14.3, .4, 1.2), (-7.2, 16.4, .3, 1),
                           (9.9, -36.5, .55, .8), (5.6, -37.6, .3, .9), (5.4, 2.5, .3, .8)]:
            m.column(x, y, z, r, h, PLANT, 8)
        for y, top in [(28, RING), (13.6, RING), (-6.6, RING), (-34, SOUTH_RING)]:
            m.box(17, y, top, 1.7, 1.1, .5, PLANT, bottom=False)
        m.box(-13.7, 34.7, TOWER-.4, 2, 1.6, .5, DARK, bottom=False)
        for x in (-4.4, 14.1):
            m.box(x if x < 0 else 8.6, 15.2 if x < 0 else 12.7, z, .5 if x < 0 else 9.2, 6 if x < 0 else .3, .7, "c9ccc8", bottom=False)
    shed = [(-21, -9.2), (-16, -9.2), (-16, 3.4), (-20.7, 3.4), (-20.7, 5.9), (-24.3, 5.9), (-24.3, 3.4),
            (-25.4, 3.4), (-25.4, 0), (-26.7, 0), (-26.7, -3.5), (-24.4, -3.5), (-24.4, -5.2), (-21, -5.2)]
    m.prism(shed, 0, 3, CONCRETE, cap="9b978c")
    if m.detail:
        for y in (-7.4, -1.2, 1.9):
            m.box(-18.6, y, 3, 3.6, .9, .35, "8c887e", bottom=False)
        m.wall((-26.7, 0), (-26.7, -3.5)).panel(1.75, 0, 2.2, 2.4, "6d5444", .05)


def build(m):
    core(m)
    ring(m)
    porch(m)
    entrance(m)
    plant(m)
