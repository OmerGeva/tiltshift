"""Bay Wellington Tower, 181 Bay Street, Toronto.

Local +X follows Wellington Street eastward and +Y faces it. Plan rings come
from the City's massing record 2606. Tier heights and bays are estimates.
"""
from math import hypot
from art import ashlar, clear_glass, edges, glass, metal, warm

SHAFT = [(-35.6, -12.7), (-33.4, -14.9), (-30.3, -14.9), (-30.2, -17.9), (-28, -20.05),
         (-3.3, -19.9), (-1, -17.6), (1.3, -19.9), (26, -19.7), (28.2, -17.4), (28.2, -14.4),
         (31.2, -14.4), (33.4, -12.1), (33.25, 12.6), (31, 14.8), (28, 14.8), (28, 17.8),
         (25.8, 20), (1, 19.85), (-1.3, 17.55), (-3.55, 19.75), (-28.3, 19.6), (-30.45, 17.4),
         (-30.45, 14.4), (-33.45, 14.35), (-35.65, 12.1)]
# Ground outline. The galleria side is filled below the first office floors.
BASE = [(-35.6, -12.7), (-33.4, -14.9), (-30.3, -14.9), (-30.2, -17.9), (-28, -20.05),
        (33.45, -19.6), (33.25, 14.85), (28, 14.8), (28, 17.8), (25.8, 20), (1, 19.85),
        (-3.55, 19.75), (-28.3, 19.6), (-30.45, 17.4), (-30.45, 14.4), (-33.45, 14.35), (-35.65, 12.1)]
TIER_C = [(-35.55, -7.8), (-30.3, -13), (-30.3, -14.9), (-28.3, -14.95), (-23.1, -20), (-8.1, -19.95),
          (-2.9, -14.65), (.9, -14.6), (6.1, -19.85), (21.1, -19.7), (26.4, -14.4), (28.2, -14.4),
          (28.2, -12.6), (33.35, -7.25), (33.25, 7.7), (28, 12.9), (28, 14.8), (26.1, 14.8),
          (20.85, 19.95), (5.9, 19.85), (.7, 14.55), (-3.15, 14.55), (-8.4, 19.75), (-23.4, 19.65),
          (-28.6, 14.4), (-30.5, 14.35), (-30.5, 12.5), (-35.6, 7.2)]
TIER_B = [(-31.8, -7.75), (-28.35, -11.1), (-28.35, -13), (-26.5, -13), (-23.1, -16.25), (-8.15, -16.15),
          (-4.8, -12.75), (-2.95, -12.75), (-2.95, -10.9), (.9, -10.9), (.9, -12.75), (2.75, -12.75),
          (6.15, -16.05), (21.1, -15.95), (24.45, -12.55), (26.25, -12.55), (26.25, -10.7), (29.65, -7.3),
          (29.55, 7.7), (26.15, 11), (26.15, 12.85), (24.25, 12.85), (20.85, 16.25), (5.9, 16.1),
          (2.55, 12.7), (.75, 12.65), (.7, 10.85), (-3.15, 10.75), (-3.15, 12.65), (-5, 12.65),
          (-8.4, 15.95), (-23.35, 15.85), (-26.7, 12.45), (-28.55, 12.45), (-28.55, 10.6), (-31.85, 7.2)]
WEST_A = [(-28.05, -7.7), (-26.55, -9.15), (-24.65, -9.15), (-24.65, -11.05), (-23.15, -12.55),
          (-8.2, -12.45), (-6.75, -10.9), (-6.75, -9.05), (-4.85, -9.05), (-3.35, -7.5), (-3.4, 7.45),
          (-4.95, 8.85), (-6.85, 8.85), (-6.85, 10.8), (-8.35, 12.25), (-23.3, 12.15), (-24.8, 10.65),
          (-24.8, 8.75), (-26.7, 8.75), (-28.15, 7.25)]
EAST_A = [(1.25, -7.5), (2.7, -8.95), (4.65, -8.95), (4.65, -10.85), (6.1, -12.35), (21.05, -12.15),
          (22.55, -10.7), (22.55, -8.85), (24.4, -8.75), (25.85, -7.3), (25.75, 7.65), (24.3, 9.15),
          (22.35, 9.15), (22.35, 11), (20.9, 12.45), (5.95, 12.35), (4.45, 10.9), (4.45, 8.95),
          (2.6, 8.95), (1.15, 7.45)]
WEST_CAP = [(-25.1, -6.6), (-22.1, -9.6), (-9.3, -9.5), (-6.3, -6.4), (-6.4, 6.3), (-9.4, 9.3),
            (-22.2, 9.2), (-25.2, 6.2)]
EAST_CAP = [(4.2, -6.4), (7.2, -9.3), (19.9, -9.3), (22.9, -6.2), (22.8, 6.5), (19.8, 9.5),
            (7.1, 9.4), (4.1, 6.4)]
GROUND = [(-36.7, -13.1), (-31.4, -18.4), (-28.4, -21.1), (34.5, -20.7), (34.3, 15.9), (29.1, 15.9),
          (29.1, 18.3), (26.2, 21.1), (-28.8, 20.7), (-31.5, 17.9), (-31.5, 15.5), (-33.9, 15.4), (-36.7, 12.6)]

PLACE = dict(name="Bay Wellington Tower", at=[-79.3783291, 43.647345], angle=16.6,
             group="attraction", view=[-1, 0, 98, 17.2, 58, 142], detail=60,
             replace=[BASE], lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("c2b6a8")
PALE = ashlar("d0c5b7")
ROOF = ashlar("aa9d8e")
PANE = glass("416c69")
DARK = glass("263c40")
FRAME = metal("8fa39c")
STEEL = metal("59605f")
LAMPS = [warm("a3a48f"), warm("8f9e90"), warm("aa9f86")]

FLOOR = 3.96
SILL, HEAD = .92, 3.12
BASE_TOP, SHAFT_TOP = 13.6, 153.2
TIER = 3*FLOOR+.42
TOP_C, TOP_B, TOP_A = (SHAFT_TOP+TIER*i for i in (1, 2, 3))
CAP_TOP, SUMMIT = 194.7, 195.9


def inset(ring, d):
    """Miter a counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy, vx, vy = x-ax, y-ay, bx-x, by-y
        u, v = hypot(ux, uy), hypot(vx, vy)
        ux, uy, vx, vy = ux/u, uy/u, vx/v, vy/v
        k = d/(1+ux*vx+uy*vy)
        out.append((x-(uy+vy)*k, y+(ux+vx)*k))
    return out


def turns_in(a, b, c):
    return (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]) < -.3


def parapet(m, ring, z, top, hole=()):
    """Shallow roof tray with a broad, connected stone coping."""
    inner = inset(ring, .55)
    m.cap(ring, top, PALE, [inner])
    if m.detail:
        m.sides(inner[::-1], z, inner[::-1], top, STONE)
    m.cap(inner, z if m.detail else top-.02, ROOF, hole)


def offices(m, ring, z, floors, top, seed):
    """Glass behind one stone plane. Crossing bands and piers form the punched bays."""
    panes = inset(ring, .3)
    m.sides(panes, z, panes, top-.3, PANE)
    count = len(ring)
    for j in range(count):
        a, b = ring[j], ring[(j+1) % count]
        wall, pane = m.wall(a, b), m.wall(panes[j], panes[(j+1) % count])
        length, s = wall.length, wall.length/2
        square = min(abs(wall.cs), abs(wall.sn)) < .05
        punched = square and length > 6
        low = z
        for f in range(floors):
            sill = z+f*FLOOR+SILL
            wall.panel(s, low, length, sill-low, STONE, 0)
            low = z+f*FLOOR+HEAD
        wall.panel(s, low, length, top-low, STONE, 0)
        if punched:
            n = max(2, round(length/3))
            step, pier = length/n, .92
            for i in range(n+1):
                w = pier/2 if i in (0, n) else pier
                t = pier/4 if i == 0 else length-pier/4 if i == n else i*step
                wall.panel(t, z, w, top-z, STONE, 0)
        else:
            n = max(1, round(length/1.8))
            step, pier = length/n, .2
            if turns_in(ring[j-1], a, b):
                wall.panel(.4, z, .8, top-z, STONE, 0)
            if turns_in(a, b, ring[(j+2) % count]):
                wall.panel(length-.4, z, .8, top-z, STONE, 0)
        if m.detail:
            # Close the thin gap at each corner so sky cannot show through it.
            outer, inner = a, panes[j]
            for p, q in ((outer, inner), (inner, outer)):
                m.quad((*p, z), (*q, z), (*q, top-.3), (*p, top-.3), PANE)
            for i in range(n if punched else n-1):
                t = (i+.5)*step if punched else (i+1)*step
                wall.panel(t, z+SILL, .13, top-z-SILL-.6, FRAME, -.1)
        if length < 2.5:
            continue
        # Individual occupied rooms, identical in both versions.
        for f in range(floors):
            for i in range(n):
                key = (seed*131+j*977+f*379+i*613+(f*i+j)*(f+3)*37) % 1009
                if key % 100 < 8:
                    pane.panel(pane.length*(i+.5)/n, z+f*FLOOR+SILL-.04, step-.45 if punched else step-.1,
                               HEAD-SILL+.08, LAMPS[key % 3], .08)


def street_level(m):
    # The Wellington Street arcade steps back behind a row of square piers.
    core = BASE[:7]+[(28, 14.8), (28, 16.5), (-30.45, 16.5)]+BASE[-3:]
    m.prism(core, 0, 8.2, DARK, cap=False)
    m.cap([(-30.45, 14.4), (28, 14.8), (28, 17.8), (25.8, 20), (-28.3, 19.6), (-30.45, 17.4)][::-1], 8.2, STONE)
    for i in range(18):
        x = -24.9+i*3
        if -5.2 < x < 2.6:
            continue
        m.box(x, 19.25, 0, .95, .95, 8.25, STONE, .006, top=False, bottom=False)
    for x, y in ((-29.4, 17.3), (27.1, 17.6), (-28, 18.95), (25.5, 19.3)):
        m.box(x, y, 0, 1.05, 1.05, 8.25, STONE, top=False, bottom=False)
    # Stone and storefront bays round the other three sides.
    for (a, b) in edges(BASE):
        if max(a[1], b[1]) > 15:
            continue
        wall = m.wall(a, b)
        n = max(1, round(wall.length/6))
        wall.panel(wall.length/2, 0, wall.length, .8, STONE, .02)
        wall.panel(wall.length/2, 6.6, wall.length, 1.6, STONE, .02)
        for i in range(n+1):
            t = min(max(i*wall.length/n, .5), wall.length-.5)
            wall.panel(t, 0, 1, 8.2, STONE, .02)
    # Two floors above the arcade carry the shaft's bay rhythm.
    m.sides(BASE, 8.2, BASE, BASE_TOP, STONE)
    m.cap(BASE, BASE_TOP, ROOF)
    for j, (a, b) in enumerate(edges(BASE)):
        wall = m.wall(a, b)
        if wall.length < 6:
            continue
        n = max(2, round(wall.length/3))
        for i in range(n):
            lit = (i*7+j*5) % 11 == 2
            if m.detail or lit:
                wall.panel((i+.5)*wall.length/n, 9.2, 2.05, 3.05, LAMPS[i % 3] if lit else PANE, .04)
    # The recess between the lobes begins above a sloping glazed bay.
    left, right, apex = (-3.55, 19.75), (1, 19.85), (-1.3, 17.55)
    m.quad((*right, BASE_TOP), (*left, BASE_TOP), (*left, 21), (*right, 21), PANE)
    m.tri((*right, 21), (*left, 21), (*apex, 25.4), PANE)
    for z in (13.6, 17.1, 20.6):
        m.wall(right, left).panel(2.275, z, 4.55, .8, STONE, .06)
    # Three glazed canopies above the pavement doors.
    for x, w in ((-27.2, 5), (-1.5, 10.6), (23.7, 5)):
        m.box(x, 20.35, 5.6, w, 1.35, .22, STEEL, top=clear_glass("9fc0bb"))
        if m.detail:
            for i in range(5):
                m.box(x+(i-2)*(w-.12)/4, 20.35, 5.82, .12, 1.35, .12, PALE, bottom=False)
    for x in (-21, -9, -1.3, 8, 20):
        m.light(x, 18.2, 5, 6, "ffd29a")


def crown(m, ring, wells, plant):
    m.sides(ring, TOP_A-.9, ring, CAP_TOP, STONE)
    roof = CAP_TOP-1.1
    parapet(m, ring, roof, CAP_TOP)
    level = roof+.06 if m.detail else CAP_TOP+.05
    for x, y, w, d in wells:
        m.box(x, y, level-.05, w, d, .1, STEEL, top=DARK, bottom=False)
        if m.detail:
            n = max(2, round(max(w, d)/1.7))
            for i in range(n+1):
                t = (i/n-.5)
                if w > d:
                    m.box(x+t*(w-.16), y, level+.05, .16, d, .16, PALE, bottom=False)
                else:
                    m.box(x, y+t*(d-.16), level+.05, w, .16, .16, PALE, bottom=False)
    if plant:
        x, y = plant
        m.column(x, y, roof, .75, SUMMIT-roof-.35, metal("aaa294"), 10)
        m.column(x, y, SUMMIT-.35, 1, .35, PALE, 10)


def build(m):
    street_level(m)
    floors = 35
    offices(m, SHAFT, BASE_TOP, floors, SHAFT_TOP+.9, 1)
    parapet(m, SHAFT, SHAFT_TOP, SHAFT_TOP+.9)
    offices(m, TIER_C, SHAFT_TOP, 3, TOP_C+.9, 2)
    parapet(m, TIER_C, TOP_C, TOP_C+.9)
    offices(m, TIER_B, TOP_C, 3, TOP_B+.9, 3)
    parapet(m, TIER_B, TOP_B, TOP_B+.9)
    # A narrow lower neck joins the two peaks.
    m.box(-1.1, 0, TOP_B, 4.9, 5.2, TIER-4, STONE, top=ROOF, bottom=False)
    for i, ring in enumerate((WEST_A, EAST_A)):
        offices(m, ring, TOP_B, 3, TOP_A, 4+i)
        parapet(m, ring, TOP_A-.9, TOP_A)
    crown(m, WEST_CAP, [(-21.4, 6.7, 4.4, 2), (-22.6, -5.8, 2, 3), (-14.4, -7.9, 5, 1.6)], (-16, 3))
    crown(m, EAST_CAP, [(7.2, 1.2, 2.2, 10), (19.9, 0, 2.6, 9), (12.8, -7.2, 10, 2.5), (12.6, 7.4, 3, 2.4)], None)
