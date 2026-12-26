"""Shakespeare Tower on the Barbican Estate, City of London.

Three flats pinwheel around a core. Each has a face of five concrete piers, an
end with upswept balconies and a blank fin wall. Outline points are metres east
and north of the centre of the Ordnance Survey shape. Heights are estimates
within the published 123 m.
"""
from math import hypot
from art import glass, metal, rectangle, warm

NW, W, SW, SE = (-19.82, 2.88), (-17.38, -5.14), (-15.53, -6.89), (6.78, -15.15)
NE, N, NOTCH = (18.13, 16.44), (7.75, 13.31), (7.0, 11.03)
OUTLINE = [NW, W, SW, SE, NE, N, NOTCH]


def toward(a, b, d):
    k = d/hypot(b[0]-a[0], b[1]-a[1])
    return a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k


def offset(ring, amounts):
    """Move each edge outward and meet its neighbours. Negative goes inward."""
    lines = []
    for (a, b), d in zip(zip(ring, ring[1:]+ring[:1]), amounts):
        x, y = b[0]-a[0], b[1]-a[1]
        n = hypot(x, y)
        lines.append((a[0]+y/n*d, a[1]-x/n*d, x/n, y/n))
    out = []
    for (x, y, u, v), (p, q, r, s) in zip(lines[-1:]+lines[:-1], lines):
        t = ((p-x)*s-(q-y)*r)/(u*s-v*r)
        out.append((round(x+u*t, 3), round(y+v*t, 3)))
    return out


PLACE = dict(name="Shakespeare Tower", at=[-0.09489344, 51.52023783], angle=0,
             group="attraction", view=[0, 0, 58, 17.75, 60, 104], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=offset(OUTLINE, [1.1]*7), surface="plaza"))

PIER = "bdb09a"
FIN = "c2b59f"
BALCONY = "a5987f"
SOFFIT = "81766a"
WALL = "aa9d89"
ROOF = "8f877b"
PANE = glass("42474a")
RAIL = "93a09d"
TIMBER = "705743"
LAMP = (warm("d8b98a"), warm("cfae82"), warm("e0c59a"))
STEEL = metal("4b4d4e")

BASE, STOREY = 6.2, 2.66
END = 38                                   # storeys of upswept balconies
BODY = 115.4
CORNER = toward(SE, NE, 8.6)               # fin between the south and east flats

# start, end, pier centres, pier tops, storeys in each bay
SOUTH = (SW, SE, [.65, 5.95, 11.25, 16.55, 21.85],
         [123, 121.7, 120.4, 119.1, 117.4], [41, 41, 40, 39])
EAST = (CORNER, NE, [2.2, 7.4, 12.6, 17.8, 23.05],
        [122.1, 120.9, 119.7, 118.4, 117.1], [41, 41, 40, 39])
NORTH = (NOTCH, NW, [5.75, 10.85, 15.95, 21.05, 26.1],
         [115.9, 117.1, 118.4, 119.9, 121.8], [39, 40, 41, 41])


def level(k):
    return BASE+STOREY*k


def lit(face, bay, floor):
    n = (face*37+bay*53+floor*29+(floor*floor+7*bay)*(face+3)) % 101
    return LAMP[n % 3] if n < 17 else None


def strip(m, wall, a, b, points, tint, ends=False):
    """Extrude a section of (out, height) points along part of a wall."""
    for i, ((o, z), (p, h)) in enumerate(zip(points, points[1:])):
        color = tint(i) if callable(tint) else tint
        m.quad(wall.pt(a, z, o), wall.pt(a, h, p), wall.pt(b, h, p), wall.pt(b, z, o), color)
    if ends:
        for s, turn in ((a, False), (b, True)):
            q = [wall.pt(s, z, o) for o, z in points]
            for i in range(1, len(q)-1):
                m.tri(*((q[0], q[i+1], q[i]) if turn else (q[0], q[i], q[i+1])), BALCONY)


def balcony(m, wall, a, b, z, tint=BALCONY):
    """The straight balconies running behind the piers."""
    section = [(-.22, z+.86), (-.22, z), (-1.75, z)]
    if m.detail:
        section = [(-1.75, z+.14), (-.4, z+.14), (-.4, z+.86)]+section
    strip(m, wall, a, b, section[::-1], lambda i: SOFFIT if i == 0 else tint)


def upswept(m, wall, a, b, z):
    """A curved trough at the end of each flat."""
    section = [(-2.05, z), (-.95, z), (-.22, z+.45), (0, z+1.42), (-.26, z+1.42)]
    if m.detail:
        section = [(-2.05, z), (-1.05, z), (-.52, z+.13), (-.17, z+.48),
                   (0, z+1.42), (-.26, z+1.42), (-.45, z+.18), (-2.05, z+.18)]
    strip(m, wall, a, b, section, lambda i: SOFFIT if i == 0 else BALCONY, True)


def flank(m, face, side):
    start, end, piers, tops, storeys = side
    wall = m.wall(start, end)
    for s, top in zip(piers, tops):
        wall.box(s, 0, 1.25, .95, top, PIER, -.475)
    if m.detail:
        # Oval openings near the heads of the middle piers.
        for s, top in list(zip(piers, tops))[1:4]:
            for drop in (2.5, 4.6):
                wall.arch(s, top-drop, .42, .95, PANE, .02, 6)
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        mid, low = (a+b)/2, min(tops[i:i+2])-1.25
        z = level(storeys[i])
        wall.box(mid, z, b-a, .5, low-z, WALL, -.55)
        if m.detail:
            wall.panel(mid, z+.42, 1.65, 1.15, PANE, -.27)
            for t in (-.82, .05, .86):
                wall.panel(mid+t, BASE, .1, BODY-BASE, TIMBER, -1.66)
            wall.panel(b-1.02, BASE, .75, BODY-BASE, WALL, -1.64)
        for k in range(storeys[i]):
            glow = lit(face, i, k)
            if glow and level(k) < BODY-2.5:
                wall.panel(mid+(-.95 if (k+i) % 2 else .75), level(k)+.75, 1.6, 1.5, glow, -1.6)
    for k in range(max(storeys)):
        bays = [i for i in range(4) if storeys[i] > k]
        balcony(m, wall, piers[bays[0]], piers[bays[-1]+1], level(k))
    return wall


def end_face(m, face, a, b, reach, wide):
    """Upswept balconies, the penthouse wall above and the blank fin."""
    wall = m.wall(a, b)
    first, last = reach
    for k in range(END):
        upswept(m, wall, first, last, level(k))
        glow = lit(face, 5, k)
        if glow:
            wall.panel((first+last)/2+(1.1 if k % 2 else -1.2), level(k)+.8, 1.9, 1.5, glow, -1.62)
    z, mid = level(END), (first+last)/2
    wall.box(mid, z, last-first-1.3, 1.7, 8.5, WALL, -1.6)
    if m.detail:
        wall.panel(mid+.9, z+1.3, 1.9, 1.3, PANE, -.71)
        wall.panel(mid-.2, z+7.1, wide, .5, PANE, -.71)


def fin(m, start, along, length, thick, top):
    """A thin blank wall. It runs from start toward along, thickening leftward."""
    x, y = along[0]-start[0], along[1]-start[1]
    n = hypot(x, y)
    u, v = x/n, y/n
    ring = [start, (start[0]+u*length, start[1]+v*length)]
    ring += [(ring[1][0]-v*thick, ring[1][1]+u*thick), (start[0]-v*thick, start[1]+u*thick)]
    m.prism(ring, 0, top, FIN)


def build(m):
    # Recessed rooms, lobby and the penthouse storeys stepped in above them.
    south, east = m.wall(SW, SE), m.wall(CORNER, NE)
    inner = offset(OUTLINE, [-2.05, -1, -1.7, -1.7, -2.05, -.4, -1.7])
    m.prism(inner, 0, BODY, PANE, ROOF)
    m.prism(offset(OUTLINE, [-4.6, -3, -3.1, -3.1, -5.2, -2.6, -3.1]), BODY, 117.6, WALL, ROOF)

    flank(m, 0, SOUTH)
    flank(m, 1, EAST)
    north = flank(m, 2, NORTH)
    end_face(m, 0, SE, CORNER, (.25, 8), 3.6)
    end_face(m, 1, NE, N, (.25, 10.2), 4.6)
    end_face(m, 2, NW, W, (.25, 7.8), 3.4)

    # Fins at the inner end of every flat.
    fin(m, CORNER, (CORNER[0]-7.75, CORNER[1]+2.87), 5.2, -.95, 117.3)
    fin(m, N, NOTCH, 5.3, 1.05, 116.3)
    fin(m, W, (W[0]+26.82, W[1]+8.15), 5.2, .8, 116.6)

    # Glazed balconies beside the north fin and the angled ones at the west.
    angled = m.wall(W, SW)
    for k in range(41):
        balcony(m, north, .15, 5.2, level(k), RAIL)
    for k in range(43):
        balcony(m, angled, .1, angled.length-.05, level(k))
    m.prism([(-16.7, -4.4), (-14.85, -6.15), (-13, -4.2), (-14.9, -2.4)], BODY-1, 121.5, WALL)

    # Tank room, lift room, guard rails and aerials.
    turn = south.angle
    m.box(-.6, -.6, 117.6, 9.4, 7.6, 2.2, WALL, turn, ROOF, False)
    m.box(-1.9, -.1, 119.8, 5.2, 6.1, 1.5, FIN, turn, ROOF, False)
    rail = rectangle(-1.9, -.1, 5.0, 5.9, turn)
    for a, b in zip(rail, rail[1:]+rail[:1]):
        m.wire((*a, 122.2), (*b, 122.2), .035, STEEL)
        m.wire((*a, 121.3), (*a, 122.2), .035, STEEL)
    for x, y, top in ((2.3, -2.4, 122.8), (1.1, -3.0, 122.3), (3.1, .3, 122)):
        m.wire((x, y, 119.8), (x, y, top), .06, STEEL)

    # Entrance glow under the first balconies.
    for wall, s in ((south, 11), (north, 13), (east, 12)):
        m.light(*wall.xy(s, .6), 3.2, 6.5, "ffd29a")
