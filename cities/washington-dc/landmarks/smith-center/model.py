"""Charles E. Smith Center: a glass-fronted arena between two limestone wings."""
from art import (ashlar, curtain, edges, glass, leaf, lit, metal,
                 rectangle, warm, window)

PLACE = dict(
    name="Charles E. Smith Center",
    at=[-77.04935554, 38.89784903],
    angle=0,
    group="arena",
    order=86,
    detail=60,
    # Only the arena's own survey building. The rowhouses begin 3 m to the west.
    replace=[[0, 0, 24, 24]],
    # Stray survey trees inside the walls. Street trees stay.
    clear=[[1, 0, 35, 71], [0, -2, 60, 30]],
    view=[5, -4, 5, 18.5, 57, -48],
)

BASE = -3.4          # the lot falls about 2.8 m from 22nd Street to the alley
HEAD = 9.75          # underside of the deep frames around the big windows
WING, CORE, TOWER = 11.9, 12.35, 14.7

stone = ashlar("d9cfba")
# Plain paint keeps the cladding as quiet as its neighbors at night.
panel = "b1b6b7"
seam = "8d9496"
dark = "566064"
mullion = metal("a9b9b8")
coping = "dedbd1"
deck = "c6c6c0"
granite = "8c8a84"
pane = glass("6f9a99")
lobby = curtain("7ba5a3")
room = window("6f9a99")
frosted = "a3c4be"
solar = glass("26364c")
grid = metal("74828f")

SOUTH = [(-17.93, -36.8), (19.5, -36.8), (19.5, -22.26), (-17.93, -22.26)]
NORTH = [(-17.7, 15.97), (19.73, 15.97), (19.73, 36.8), (-17.7, 36.8)]
ARENA = [(-31.42, -18.95), (-26.0, -18.95), (-26.0, -20.13), (-24.28, -20.13),
         (-24.28, -23.5), (-17.93, -23.5), (-17.93, -22.26), (19.5, -22.26),
         (19.5, -26.46), (23.9, -26.46), (23.9, -25.28), (27.27, -25.28),
         (27.27, -22.26), (31.4, -22.26), (31.4, 15.97), (27.36, 15.97),
         (27.36, 19.56), (23.97, 19.56), (23.97, 20.9), (19.73, 20.9),
         (19.73, 15.97), (-17.7, 15.97), (-17.7, 18.5), (-24.35, 18.5),
         (-24.35, 15.5), (-26.8, 15.5), (-26.8, 13.2), (-31.42, 13.2)]


def inset(ring, d):
    """Move every edge of a right-angled, counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        ax, ay, bx, by = x-px, y-py, nx-x, ny-y
        la, lb = abs(ax)+abs(ay), abs(bx)+abs(by)
        out.append((x-d*(ay/la+by/lb), y+d*(ax/la+bx/lb)))
    return out


def roof(m, ring, top, drop=.55):
    """Coping, the inner face of the parapet, and the membrane behind it."""
    inner = inset(ring, .42)
    m.cap(ring, top, coping, holes=[inner[::-1]])
    for a, b in edges(inner):
        m.quad((*b, top-drop), (*a, top-drop), (*a, top), (*b, top), coping)
    m.cap(inner, top-drop, deck)


def framed(m, ring, a, b, depth, top, paint):
    """Walls with one tall recess on edge a-b, below a solid lintel."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = abs(dx)+abs(dy)
    ix, iy = -dy/n*depth, dx/n*depth
    ia, ib = (a[0]+ix, a[1]+iy), (b[0]+ix, b[1]+iy)
    # Insert the notch after the ring corner that precedes a.
    i = next(i for i, (p, q) in enumerate(edges(ring))
             if abs((q[0]-p[0])*(a[1]-p[1])-(q[1]-p[1])*(a[0]-p[0])) < .02
             and min(p[0], q[0])-.01 <= a[0] <= max(p[0], q[0])+.01
             and min(p[1], q[1])-.01 <= a[1] <= max(p[1], q[1])+.01)
    low = ring[:i+1] + [a, ia, ib, b] + ring[i+1:]
    m.sides(low, BASE, low, HEAD, paint)
    m.quad((*ia, HEAD), (*ib, HEAD), (*b, HEAD), (*a, HEAD), dark)
    m.sides(ring, HEAD, ring, top, paint)
    roof(m, ring, top)
    return m.wall(ia, ib)


def glazing(m, w, z, top, cols, rows, paint, rooms=(), s0=0, s1=None):
    """One sheet of glass, its frame, and the few bays that are lit."""
    s1 = w.length if s1 is None else s1
    c, r = (s1-s0)/cols, (top-z)/rows
    w.panel((s0+s1)/2, z, s1-s0, top-z, paint, .05)
    for i, j in rooms:
        w.panel(s0+c*(i+.5), z+r*j+.1, c-.2, r-.2, room, .09)
    if m.detail:
        for i in range(cols+1):
            s = min(max(s0+c*i, s0+.08), s1-.08)
            w.panel(s, z, .13, top-z, mullion, .16)
        for j in range(rows+1):
            w.panel((s0+s1)/2, min(max(z+r*j-.05, z), top-.1), s1-s0, .1, mullion, .13)


def joints(m, w, z, top, step, rows=3, out=.03):
    """The large reveals between the metal cladding panels."""
    if not m.detail:
        return
    n = max(1, round(w.length/step))
    for i in range(1, n):
        w.panel(w.length*i/n, z, .07, top-z, seam, out)
    for j in range(1, rows+1):
        w.panel(w.length/2, z+(top-z)*j/(rows+1), w.length, .07, seam, out+.01)


def doors(m, w, s, z, pairs, height=2.5):
    wide = pairs*2.1
    w.panel(s, z, wide+.3, height+.3, dark, .2)
    for i in range(pairs*2):
        w.panel(s-wide/2+(i+.5)*1.05, z+.08, .9, height-.1, warm("8fb3ae"), .25)


def tower(m, x0, y0, x1, y1, faces):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, BASE, TOWER, panel, cap=coping)
    for i in faces:
        w = m.wall(ring[i], ring[(i+1) % 4])
        joints(m, w, .2, TOWER, 1.9, 5)
        if m.detail and i in (0, 2):
            w.panel(w.length*.5, 11.5, .95, 1.75, dark, .06)
            for j in range(6):
                w.panel(w.length*.5, 11.62+j*.27, .85, .1, panel, .09)


def panels(m, x0, y0, x1, y1, z, cols, rows):
    """A field of solar panels, just clear of the roof membrane."""
    m.box((x0+x1)/2, (y0+y1)/2, z+.12, x1-x0, y1-y0, .2, solar, bottom=False)
    if m.detail:
        top = z+.35
        for i in range(1, cols):
            x = x0+(x1-x0)*i/cols
            m.quad((x-.05, y0, top), (x+.05, y0, top), (x+.05, y1, top), (x-.05, y1, top), grid)
        for j in range(1, rows):
            y = y0+(y1-y0)*j/rows
            m.quad((x0, y-.06, top), (x1, y-.06, top), (x1, y+.06, top), (x0, y+.06, top), grid)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .3, dark, 12 if m.detail else 8, cap="3c4447")
    if m.detail:
        for a in ((r*.85, 0), (0, r*.85)):
            m.beam((x-a[0], y-a[1], z+.36), (x+a[0], y+a[1], z+.36), .07, panel, 4)


def canopy(m, ring, cut, z):
    """A thin sheet of glass on a pale steel edge, over a side entrance."""
    m.prism(ring, z, z+.2, mullion, cap=frosted, bottom=True)
    if m.detail:
        (x0, y0), (x1, y1) = cut
        for i in (1, 2):
            x, y = x0+(x1-x0)*i/3, y0+(y1-y0)*i/3
            m.beam((x0, y, z+.24), (x, y, z+.24), .07, mullion, 4)


def build(m):
    # F Street and G Street wings: limestone frames around wide glass bays.
    south = framed(m, SOUTH, (-14.7, -36.8), (16.3, -36.8), 1.15, WING, stone)
    glazing(m, south, .1, 8.55, 14, 5, pane, [(1, 2), (2, 2), (6, 3), (10, 1), (11, 1)])
    north = framed(m, NORTH, (16.5, 36.8), (-14.5, 36.8), 1.15, WING, stone)
    glazing(m, north, -.9, 8.55, 14, 5, pane, [(2, 3), (3, 3), (7, 2), (12, 2)])
    for w in (south, north):
        w.panel(w.length/2, 8.55, w.length, HEAD-8.55, dark, .06)

    # The metal frame and curtain wall of the arena lobby on 22nd Street.
    east = framed(m, ARENA, (31.4, -19.5), (31.4, 13.2), 1.25, CORE, panel)
    glazing(m, east, .55, HEAD, 15, 6, lobby)
    east.panel(east.length/2, 3.95, east.length, .34, mullion, .19)
    # Panel joints on the exposed frame, its returns and the plain alley side.
    front = m.wall((31.4, -22.26), (31.4, 15.97))
    if m.detail:
        for i in range(1, 12):
            front.panel(front.length*i/12, HEAD, .07, CORE-HEAD, seam)
        front.panel(front.length/2, 11.05, front.length, .07, seam, .04)
        for s in (1.38, front.length-1.38):
            for z in (2.4, 4.85, 7.3):
                front.panel(s, z, 2.7, .07, seam)
    alley = m.wall((-31.42, 13.2), (-31.42, -18.95))
    joints(m, alley, BASE, CORE, 2.7, 4)
    for s, wide in ((8.1, 3.4), (12.5, 3.4), (26.8, 1.4)):
        alley.panel(s, -2.1, wide, 3.2, dark, .07)
    for i in range(5):
        alley.panel(4.0+i*6.05, 6.35, 2.3, 1.45, room if i == 3 else pane, .07)

    # Tall glass slots separate the towers from the wings and the lobby.
    slots = [((19.5, -26.46), (23.9, -26.46), 3, 1), ((27.27, -25.28), (27.27, -22.26), 2, 0),
             ((27.36, 15.97), (27.36, 19.56), 2, 0), ((23.97, 20.9), (19.73, 20.9), 3, 1)]
    for a, b, cols, entry in slots:
        w = m.wall(a, b)
        glazing(m, w, .35, 11.5, cols, 6, pane, [(1, 3)] if entry else [(0, 4)])
        doors(m, w, w.length/2, .35, 1)

    # Four stair towers mark the corners of the arena.
    tower(m, 23.9, -28.0, 27.71, -25.28, (0, 1, 3))
    tower(m, 23.97, 19.56, 27.85, 22.28, (1, 2, 3))
    tower(m, -27.05, -26.59, -24.28, -20.13, (0, 1, 3))
    tower(m, -26.8, 15.5, -24.35, 21.72, (1, 2, 3))
    m.column(25.8, -26.65, TOWER, .34, .8, panel, 10)
    m.column(25.8, -26.65, TOWER+.8, .52, .2, dark, 10)
    # The low service block by the alley.
    low = rectangle(-28.68, 17.2, 3.75, 7.96)
    m.prism(low, BASE, 6.6, panel, cap=deck)

    # Athletic entrances tucked behind the towers, each with a cut glass canopy.
    for a, b, z in [((-24.28, -23.5), (-17.93, -23.5), -.75), ((-17.7, 18.5), (-24.35, 18.5), -1.6)]:
        w = m.wall(a, b)
        glazing(m, w, z, 7.4, 4, 4, pane, [(2, 2)])
        doors(m, w, w.length/2, z, 2)
        m.light(*w.xy(w.length/2, 1.8), z+2.8, 7, "ffcf91")
    canopy(m, [(-24.28, -33.0), (-17.93, -33.0), (-17.93, -31.6), (-24.28, -26.59)],
           [(-24.28, -26.59), (-17.93, -31.6)], 3.1)
    canopy(m, [(-24.35, 21.72), (-17.7, 26.7), (-17.7, 28.1), (-24.35, 28.1)],
           [(-24.35, 21.72), (-17.7, 26.7)], 2.5)
    for y in (-32.6, 27.7):
        m.column(-23.9, y, BASE, .13, 6.5 if y < 0 else 5.9, mullion, 6, cap=False)

    # Main entrance: a cantilevered glass canopy over the doors.
    x0, x1, y0, y1, z = 30.2, 34.6, -10.1, 3.8, 4.35
    m.box(x0+.45, -3.15, .3, .9, 11.2, 3.35, dark, top=dark, bottom=False)
    entry = m.wall((x0+.9, -8.75), (x0+.9, 2.45))
    doors(m, entry, entry.length/2, .32, 5, 2.65)
    m.box((x0+x1)/2, (y0+y1)/2, z+.12, x1-x0, y1-y0, .1, frosted)
    for y in (y0, y1):
        m.box((x0+x1)/2, y, z, x1-x0, .16, .3, mullion)
    m.box(x1, (y0+y1)/2, z, .18, y1-y0+.16, .34, mullion)
    if m.detail:
        for i in range(1, 6):
            y = y0+(y1-y0)*i/6
            m.beam((x0, y, z+.27), (x1, y, z+.27), .08, mullion, 4)
        for i in range(4):
            y = y0+(y1-y0)*(i+.5)/4
            m.box(32.7, y, z-.12, .3, .3, .07, lit("ffe3b0"))
    m.light(33.0, -3.15, 3.5, 11, "ffd49a")

    # Planted beds along the lobby and the F Street windows, on the real slope.
    with m.drape():
        for x, y, w, d in [(32.6, -15.6, 1.7, 7.4), (32.6, 9.4, 1.7, 7.0),
                           (-6.5, -38.0, 14.5, 1.5), (9.8, -38.0, 12.5, 1.5)]:
            m.box(x, y, 0, w, d, .5, granite, bottom=False)
            m.box(x, y, .5, w-.4, d-.4, .55, leaf("55704a"), bottom=False)

    # Roof: central plant house with an open cooling yard at its south end.
    top = CORE-.55
    m.box(1, -2.5, top, 14.2, 23, 3.45, "c9c6bc", top=deck, bottom=False)
    m.box(-5.95, -17, top, .3, 6, 2.9, "b9b0a2", bottom=False)
    m.box(7.95, -17, top, .3, 6, 2.9, "b9b0a2", bottom=False)
    m.box(1, -19.85, top, 13.6, .3, 2.9, "b9b0a2", bottom=False)
    for x in (-3, 5):
        m.box(x, -17.8, top, 5, 2.9, 2, panel, bottom=False)
        fan(m, x, -17.8, top+2, 1.15)
    if m.detail:
        m.beam((-3, -15.6, top+2.1), (5, -15.6, top+2.1), .16, coping, 6)
        house = m.wall((8.1, -14), (8.1, 9))
        for s in (7, 16):
            house.panel(s, top+.8, 2.6, 1.6, dark, .05)
    # Solar fields surround it on every roof.
    for x0, y0, x1, y1, cols, rows in [
            (9, -2.6, 15.6, 9.2, 4, 10), (16.6, -2.6, 23.2, 9.2, 4, 10),
            (9, -15.2, 15.6, -4.6, 4, 9), (16.6, -15.2, 23.2, -4.6, 4, 9),
            (-20.6, -2.6, -7, 6, 8, 7), (-22.4, -11, -7, -4.6, 9, 5),
            (-19, -15.2, -7, -11, 7, 4)]:
        panels(m, x0, y0, x1, y1, top, cols, rows)
    roof_z = WING-.55
    panels(m, -13, 26.4, 16, 34, roof_z, 17, 7)
    panels(m, -13, 17.2, 16, 25.4, roof_z, 17, 8)
    panels(m, -13.6, -33.2, 15.2, -25.2, roof_z, 17, 8)
    # Three curbed roof lights and the chiller by the alley.
    for y in (-8.6, -2, 4.4):
        m.box(-28.1, y, top, 1.9, 3.3, .55, coping, top="f2f1ea", bottom=False)
    m.box(-21.7, 10.2, top, 9.2, 2.5, 1.5, panel, bottom=False)
    if m.detail:
        for i in range(6):
            for y in (9.6, 10.8):
                m.column(-25.4+i*1.48, y, top+1.5, .45, .12, dark, 8, cap="3c4447")
        for x, y in [(-29, 11), (28, 12), (28, -18), (28, 3), (-15, 13), (13, 13)]:
            m.column(x, y, top, .22, .6, dark, 6)
