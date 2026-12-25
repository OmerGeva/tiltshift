"""National Theatre, South Bank, London. Denys Lasdun, 1976.

+X runs downstream along the Thames, +Y faces the river and -Y faces Upper
Ground. The outline and orientation come from the generalized Ordnance Survey
building. Levels, setbacks and roof forms are estimates. See source.json.
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from random import Random

from art import brick, glass, metal, pavers, rectangle, warm, washed

SITE = [(-70.5, -43), (-15.7, -43), (-15.7, -60.4), (29.2, -60.4), (29.2, -16),
        (41, -16), (41, 71), (-34.2, 71), (-34.2, 54), (-70.5, 54)]
def olivier(s, t):
    """The Olivier sits at 45 degrees. s runs across its axis, t into the site."""
    k = sqrt(.5)
    return (-34.2 + k * (t + s), 71 + k * (s - t))


def turned(points):
    """Points given as (s, t), returned counterclockwise."""
    ring = [olivier(*p) for p in points]
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))
    return ring if area > 0 else ring[::-1]


# The lower promenade and the prow terrace reach past the generalized outline.
PROMENADE = [(-76.5, 21), (-70.5, 21), (-70.5, 54), (-34.2, 54), (-34.2, 59), (-76.5, 59)]
PROW = [(-45.2, 59.4), (-34.7, 59.4), (-34.7, 71.5), (-21, 71.5), olivier(15, -.6), olivier(15, -9),
        olivier(8, -16), olivier(-8, -16), olivier(-15, -9), olivier(-15, -.6)]
PLACE = dict(
    name="National Theatre",
    at=[-0.1137, 51.5070],
    angle=29.25,
    group="attraction",
    view=[-18, 19, 9, 17.8, 58, 128],
    detail=60,
    replace=[SITE, PROMENADE, PROW],
    lot=dict(ground=[(-72, -44.5), (-17.2, -44.5), (-17.2, -61.9), (30.7, -61.9), (30.7, -17.5),
                     (42.5, -17.5), (42.5, 72.5), (-20.5, 72.5), olivier(16.5, 1.5), olivier(16.5, -9.5), olivier(9, -17.5),
                     olivier(4.5, -26), olivier(-4.5, -26), olivier(-9, -17.5), olivier(-16.5, -9.5),
                     (-49, 60.5), (-78, 60.5), (-78, 19.5), (-72, 19.5)], surface="plaza"),
)

STONE = "b9b0a2"                 # board-marked concrete
PALE = "c6beb0"
SOFFIT = "7d766c"
SEAM = "a69d90"
JOINT = washed("a99f91")
TOWER = washed("b7aea0")
BLOCK = brick("a09688")          # grey concrete blockwork of the workshops
DECK = "aaa294"
OCHRE = "b69570"                 # gravel roofs
LEAD = metal("9a9488")
RIB = "857f74"
FRAME = metal("55585a")
PANE = glass("37444b")
ROOM = warm("52585a")            # the same glass, occupied at night
VOID = "3d3b38"
GREEN = "71804f"
HEDGE = "5d7242"
RAIL = "d9dbd8"

T1, T2, T3, T4 = 7.0, 11.4, 16.0, 19.6      # tops of the four strata
FLY, LYTTELTON = 40.0, 34.0                 # fly towers
R1 = [(-70.5, 14), (30, 14), (30, 68.5), (16, 68.5), (16, 71), (-34.2, 71), (-34.2, 59), (-76.5, 59),
      (-76.5, 21), (-70.5, 21)]
R2 = [(-70.5, -43), (29.2, -43), (29.2, -16), (41, -16), (41, 71), (18, 71), (18, 67.5),
      (-30.5, 67.5), (-30.5, 49.5), (-67, 49.5), (-67, 14), (-70.5, 14)]
R3 = [(-22, -27), (28, -27), (28, -14), (38, -14), (38, 64), (-27, 64), (-27, 26), (-22, 26)]
R4 = [(-21.5, 12), (29, 12), (29, 46), (15, 46), (15, 60.5), (-23.5, 60.5), (-23.5, 26), (-21.5, 26)]
WELL = [(-17, -14), (-5, -14), (-5, 4), (-17, 4)]


def inset(ring, d):
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n1 = (-(q[1]-p[1]) / a, (q[0]-p[0]) / a)
        n2 = (-(r[1]-q[1]) / b, (r[0]-q[0]) / b)
        k = d / (1 + n1[0]*n2[0] + n1[1]*n2[1])
        out.append((q[0] + k*(n1[0]+n2[0]), q[1] + k*(n1[1]+n2[1])))
    return out


def tray(m, ring, z0, z1, floor, tint, deck, holes=(), rim=.5, soffit=True):
    """A solid band with a real parapet around a lower deck."""
    inner = inset(ring, rim)
    m.sides(ring, z0, ring, z1, tint)
    m.cap(ring, z1, PALE, [inner[::-1]])
    back = inner[::-1]
    m.sides(back, floor, back, z1, SEAM)
    m.cap(inner, floor, deck, holes)
    if soffit:
        m.cap(ring[::-1], z0, SOFFIT, holes)


def glazing(m, a, b, z, h, seed, pitch=2.6, share=.3, out=.08):
    """Panes in a wall. The same rooms are lit at both levels of detail."""
    w = m.wall(a, b)
    n = max(1, round((w.length - .6) / pitch))
    step = (w.length - .6) / n
    dice = Random(seed)
    lit = [dice.random() < share for _ in range(n)]
    w.panel(w.length / 2, z, w.length - .6, h, PANE, out)
    for i, on in enumerate(lit):
        if on:
            w.panel(.3 + step * (i + .5), z + .12, step - .3, h - .24, ROOM, out + .07)
    if m.detail:
        for i in range(n + 1):
            w.box(.3 + step * i, z, .12, .16, h, FRAME, out + .1)


def storey(m, ring, z0, z1, seed, sides, piers=7.6, share=.3):
    """Recessed wall under a terrace, glazed between broad concrete piers."""
    m.prism(ring, z0, z1, STONE, cap=False)
    for k in sides:
        a, b = ring[k], ring[(k+1) % len(ring)]
        w = m.wall(a, b)
        n = max(1, round(w.length / piers))
        step = w.length / n
        for i in range(n):
            if (i + k) % 4 == 3:
                continue                       # a blank concrete bay
            glazing(m, w.xy(step * i + .9), w.xy(step * (i+1) - .9), z0 + .35, z1 - z0 - .6,
                    seed + 97*k + i, 2.1, share)
            if m.detail:
                w.box(step * i, z0, 1.5, 1.5, z1 - z0, PALE, .5, top=False)


def railing(m, ring, z, sides):
    if not m.detail:
        return
    path = inset(ring, .25)
    for k in sides:
        a, b = path[k], path[(k+1) % len(path)]
        m.wire((*a, z + .55), (*b, z + .55), .045, RAIL)
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1]) / 4))
        for i in range(n + 1):
            x, y = a[0] + (b[0]-a[0])*i/n, a[1] + (b[1]-a[1])*i/n
            m.wire((x, y, z), (x, y, z + .55), .035, RAIL)


def lifts(m, ring, z0, z1, step=3.0):
    """Quiet construction joints between concrete pours."""
    if not m.detail:
        return
    for w in m.walls(ring):
        z = z0 + step
        while z < z1 - 1:
            w.panel(w.length / 2, z, w.length, .1, JOINT, .025)
            z += step
        for i in range(1, round(w.length / 4.5)):
            w.panel(w.length * i / round(w.length / 4.5), z0, .09, z1 - z0, JOINT, .03)


def ground(m):
    m.prism([tuple(p) for p in PLACE["lot"]["ground"]], 0, .06, pavers("a8a196"))
    # Foyers behind the ground-floor columns.
    foyer = [(-62, 14), (29.4, 14), (29.4, 60), (10, 60), (-27, 60), (-27, 46), (-62, 46)]
    storey(m, foyer, .06, 5.2, 11, (2, 3, 4, 5, 6), share=.62)
    for x in (-73, -62, -51, -40):
        m.box(x, 56, .06, 2.4, .9, 5.14, STONE, top=False, bottom=False)
    for x in (-31, -20, -8, 4, 14):
        m.box(x, 68, .06, .9, 2.4, 5.14, STONE, top=False, bottom=False)
    m.box(-74.5, 32, .06, .9, 2.4, 5.14, STONE, top=False, bottom=False)
    for x, y in ((-50, 48.5), (-31, 57), (-18, 64), (6, 64)):
        m.light(x, y, 3.6, 7, "ffc98c")


def workshops(m):
    ring = [(-70.5, -43), (29.2, -43), (29.2, 14), (-70.5, 14)]
    m.prism(inset(ring, .5), .06, 9.6, STONE, cap=False)
    # Blockwork rests on a splayed concrete plinth, with a slot between them.
    for a, b in (((-70.5, 14), (-70.5, -43)), ((-70.5, -43), (-15.7, -43)), ((29.2, -43), (29.2, -16))):
        w = m.wall(a, b)
        mid = w.length / 2
        m.box(*w.xy(mid, -.1), .06, w.length, .5, 2.3, PALE, w.angle)
        w.panel(mid, 2.36, w.length - 1, .5, VOID, -.35)
        w.box(mid, 2.9, w.length, .5, .8, PALE, 0)
        w.panel(mid, 3.7, w.length, 7.2, BLOCK, .32)
        if m.detail:
            for i in range(1, 6):
                w.panel(w.length * i / 6, 3.7, .1, 7.2, "7e766b", .35)
            for i in range(round(w.length / 6)):
                w.box(3 + 6 * i, 2.3, 1.2, .5, .65, PALE, -.02)
    w = m.wall((-70.5, -43), (-15.7, -43))
    w.panel(25, .1, 6.6, 5.6, "4a4b49", .42)            # scene dock, left blank
    w.box(25, 5.7, 7.4, .9, .5, PALE, .35)
    for i, s in enumerate((10, 17.5, 20.5)):
        w.panel(s, 6.6, 1.6, .9, ROOM if i == 1 else PANE, .4)
        w.box(s, 7.5, 2, .9, .25, PALE, .5)
    m.box(-70.3, -42.8, 3.8, 1.1, 1.1, 6.9, metal("858987"), pi / 4)
    # Three long rows of north lights over the shops.
    lamp = Random(5)
    for row in range(3):
        y, x0, x1 = -41.6 + 4.4 * row, -68, 27.5
        a, b, c, low, top = y, y + 1.5, y + 3.9, 10.45, 13.3
        m.quad((x0, a, low), (x1, a, low), (x1, b, top), (x0, b, top), glass("7f9696"))
        m.quad((x0, b, top), (x1, b, top), (x1, c, low), (x0, c, low), metal("8f9793"))
        m.tri((x0, c, low), (x0, a, low), (x0, b, top), LEAD)
        m.tri((x1, a, low), (x1, c, low), (x1, b, top), LEAD)
        n = 32
        for i in range(n):
            x = x0 + (x1 - x0) * i / n
            if lamp.random() < .14:
                e = x + (x1 - x0) / n - .3
                m.quad((x+.3, a + .1, low + .35), (e, a + .1, low + .35),
                       (e, b - .12, top - .1), (x+.3, b - .12, top - .1), warm("8a9b97"))
            if m.detail:
                m.beam((x, a - .02, low), (x, b, top + .05), .06, RAIL, 3)
                m.beam((x, b, top + .05), (x, c, low + .05), .06, RIB, 3)
    if m.detail:
        for x in range(-64, 26, 7):
            m.box(x, -41.95, 10.4, 4, .35, .45, HEDGE)


def strata(m):
    tray(m, R1, 5.2, T1, 5.9, STONE, DECK)
    lyt = [(-62, 14), (-28, 14), (-28, 44.5), (-62, 44.5)]
    storey(m, lyt, 5.9, 9.6, 211, (2, 3), share=.5)
    upper = [(-24, 14), (31, 14), (31, 66), (22, 66), (22, 60), (-24, 60)]
    storey(m, upper, 5.9, 9.6, 307, (2, 3, 4, 5), share=.45)
    tray(m, R2, 9.6, T2, 10.4, STONE, DECK)
    third = [(-20.5, -25.5), (26.5, -25.5), (26.5, -12), (34, -12), (34, 59), (-22.5, 59), (-22.5, 26), (-20.5, 26)]
    m.prism(third, 10.4, 14.2, STONE, cap=False)
    for k, (a, b) in enumerate(zip(third, third[1:] + third[:1])):
        if k != 1:
            glazing(m, a, b, 11.5, 2.3, 400 + k, 2.6, .22)
    # Shafts break the glass line around the prow.
    for x, y in ((-22.5, 48), (-22.5, 39), (-22.5, 30), (-11, 59), (-2, 59), (7, 59)):
        m.box(x, y, 10.4, 3.6, 3.6, 3.8, STONE, top=False, bottom=False)
    tray(m, R3, 14.2, T3, 15.0, STONE, DECK, [WELL[::-1]])
    # Service court between the two stages.
    court = WELL[::-1]
    m.sides(court, 10.5, court, 15.0, SEAM)
    m.cap(WELL, 10.5, VOID)
    for k, w in enumerate(m.walls(court)):
        for i in range(max(2, round(w.length / 3))):
            n = max(2, round(w.length / 3))
            w.panel(w.length * (i + .5) / n, 11.6, 2, 1.8, ROOM if (i + 3*k) % 5 == 1 else PANE, .06)
    fourth = inset(R4, 3.2)
    m.prism(fourth, 15.0, 17.8, SOFFIT, cap=False)
    for k in (4, 5):
        a, b = fourth[k], fourth[k+1]
        glazing(m, a, b, 15.4, 1.9, 500 + k, 2.8, .25)
    tray(m, R4, 17.8, T4, 18.6, STONE, DECK)
    railing(m, R1, T1, (2, 4, 5, 6, 7, 8))
    railing(m, R2, T2, (3, 4, 5, 6, 7, 8, 9))
    railing(m, R3, T3, (3, 4, 5))
    # Roof finishes sit inside the parapets.
    m.box(4.5, -20.5, 15.02, 45, 11, .06, OCHRE)
    m.box(11, -1, 15.02, 28, 22, .06, OCHRE)
    m.box(-65.6, -11, 10.42, 7, 40, .06, OCHRE)


def east_front(m):
    """Leaning columns carry the upper floors over the stage door."""
    wall = m.wall((29.4, -16), (29.4, 60))
    wall.box(38, 3.3, 76, 1.8, 1.4, STONE, .9)
    for i in range(9):
        glazing(m, wall.xy(2 + 8.2*i), wall.xy(8.6 + 8.2*i), 5.0, 2.9, 600 + i, 2.2, .35, .15)
        glazing(m, wall.xy(2 + 8.2*i), wall.xy(8.6 + 8.2*i), .3, 2.6, 640 + i, 2.2, .2, .15)
    m.prism([(29.2, -16), (31, -14), (31, 60), (29.4, 60)], 7.8, 9.6, SOFFIT, cap=False)
    for i in range(11):
        y = -12 + 8 * i
        foot, head = [(30.6, y-.45), (32.4, y-.45), (32.4, y+.45), (30.6, y+.45)], None
        head = [(x + 7.0, v) for x, v in foot]
        m.sides(foot, .06, head, 9.6, PALE)
        if m.detail:
            m.box(35.5, y, 9.1, 10.5, .7, .5, SOFFIT, top=False)


def olivier_house(m):
    house = turned([(-8, 25), (8, 25), (18.5, 35), (18.5, 45), (14, 51), (-14, 51), (-18.5, 45), (-18.5, 35)])
    m.prism(house, 18.6, 22.6, STONE, cap=PALE)
    base = inset(house, 1.1)
    apex = (*olivier(0, 43), 26.2)
    for a, b in zip(base, base[1:] + base[:1]):
        m.tri((*a, 22.7), (*b, 22.7), apex, LEAD)
        if m.detail:
            m.beam((*a, 22.75), apex, .11, RIB, 3)
            for f in (.25, .5, .75):
                p = (a[0] + (b[0]-a[0])*f, a[1] + (b[1]-a[1])*f, 22.75)
                m.beam(p, tuple(u + (v-u)*.94 for u, v in zip(p, apex)), .06, RIB, 3)
    ring = turned([(-16, 49), (-10.5, 49), (-10.5, 53.5), (-4.5, 51.5), (4.5, 51.5), (10.5, 53.5),
                   (10.5, 49), (16, 49), (16, 59), (9.5, 67), (-9.5, 67), (-16, 59)])
    tray(m, ring, 15.0, FLY, FLY - 2.2, TOWER, "8c867b", rim=.6, soffit=False)
    lifts(m, ring, 20, FLY)
    # Plant on the fly tower: a louvred slot and two small vents.
    a = -pi / 4
    m.box(*olivier(0, 57.5), FLY - 2.2, 17, 4, 1.5, metal("77776f"), a + pi / 2)
    for s in range(-7, 8, 2) if m.detail else ():
        m.box(*olivier(s, 57.5), FLY - .7, .3, 4, .4, PALE, a + pi / 2)
    for s in (-3, 3):
        m.column(*olivier(s, 63.5), FLY - 2.2, .7, 2.9, metal("85857d"), 8 if m.detail else 6)
    # Paired shafts either side of the prow.
    for side in (-1, 1):
        for s, t, w, d, top in ((6.5, 18, 4.2, 5, 25.8), (12.3, 23, 4.2, 5, 25.8)):
            sq = turned([(side*s - w/2, t - d/2), (side*s + w/2 - 1, t - d/2), (side*s + w/2, t - d/2 + 1),
                         (side*s + w/2, t + d/2), (side*s - w/2, t + d/2)])
            tray(m, sq, 10.4, top, top - .8, TOWER, VOID, rim=.4, soffit=False)
            lifts(m, sq, 20, top)
    # The prow parapet ties the shafts to the auditorium.
    prow = turned([(-4.6, 19), (4.6, 19), (10.4, 24), (10.4, 29), (-10.4, 29), (-10.4, 24)])
    tray(m, prow, 15.0, 21.6, 20.8, STONE, DECK, soffit=False)
    # Blank dark screen facing the river.
    m.box(3, 60.85, 18.3, 19, .5, 3.4, metal("4c4d4c"))
    m.box(3, 61.13, 18.5, 18.4, .08, 3, glass("22282b"))


def lyttelton_house(m):
    fly = [(-58, -27), (-32, -27), (-32, -7), (-58, -7)]
    tray(m, fly, 10.4, LYTTELTON, LYTTELTON - 3, TOWER, OCHRE, rim=.6, soffit=False)
    lifts(m, fly, 11.4, LYTTELTON)
    m.box(-45, -25.2, LYTTELTON - 3, 23, 2, 1.7, metal("77776f"))
    for i in range(12 if m.detail else 0):
        m.box(-55.5 + i*1.9, -25.2, LYTTELTON - 1.3, .3, 2.4, .5, PALE)
    m.box(-45, -11, LYTTELTON - 3, 2.6, 2, 1.6, PALE)
    # Ribbed metal roof falling toward the river.
    x0, x1, y0, y1 = -60, -30, -7, 20
    base = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(base, 10.4, 12.4, STONE, cap=PALE)
    a, b, c, d = (x0+1, y0, 12.5), (x1-1, y0, 12.5), (x1-1, y1-1, 12.5), (x0+1, y1-1, 12.5)
    p, q, r, s = (-56, y0, 17.6), (-34, y0, 17.6), (-37, 13, 14.2), (-53, 13, 14.2)
    m.quad(s, r, q, p, LEAD)
    m.quad(b, c, r, q, LEAD)
    m.quad(c, d, s, r, LEAD)
    m.quad(d, a, p, s, LEAD)
    if m.detail:
        for i in range(12):
            f = i / 11
            m.beam((-53 + 16*f, 13, 14.25), (-56 + 22*f, y0, 17.65), .07, RIB, 3)
            m.beam((-53 + 16*f, 13, 14.25), (x0+1 + 28*f, y1-1, 12.55), .07, RIB, 3)
        for u, v in ((d, s), (c, r)):
            m.beam(u, v, .13, RIB, 3)
    shaft = rectangle(-63, -4.5, 4.4, 4.4)
    tray(m, shaft, 10.4, 20.5, 19.6, STONE, VOID, rim=.4, soffit=False)
    # Planted roof terrace.
    for x, w in ((-58, 9), (-35.5, 8)):
        m.box(x, 34, 10.42, w, 18, .7, SEAM, top=GREEN)
        if m.detail:
            dice = Random(int(-x))
            for i in range(16):
                m.box(x + dice.uniform(-.38, .38)*w, 34 + dice.uniform(-7.5, 7.5), 11.12,
                      1.6, 1.4, .3 + .5*dice.random(), HEDGE, dice.random())
    for x, y, w, d in ((-47, 27, 11, 1.4), (-47, 41, 11, 1.4), (-51.8, 34, 1.4, 12.6), (-42.2, 34, 1.4, 12.6)):
        m.box(x, y, 10.42, w, d, .8, SEAM, top=HEDGE)
    m.box(-47, 34, 10.42, 8, 12, .08, PALE)
    # Round stair at the bridge end.
    n = 16 if m.detail else 8
    m.column(-68.4, 19, .06, 1, 6, STONE, n, cap=False)
    m.column(-68.4, 19, 7.0, 2.7, 4.4, STONE, n, cap=VOID)


def roof_plant(m):
    # Slotted vent tower at the downstream side.
    x, y = 26, 1
    m.box(x, y, 15, 7, 7, 13, STONE, top=PALE, bottom=False)
    for w in m.walls(rectangle(x, y, 7, 7)):
        for i in range(6 if m.detail else 3):
            n = 6 if m.detail else 3
            w.panel(7 * (i + .5) / n, 17, 3.6 / n, 6, VOID, .06)
    m.box(12, -7, 15.05, 5, 5, 5, STONE, top=VOID)
    m.quad((14.5, -9.5, 20), (14.5, -4.5, 20), (21, -4.5, 15.1), (21, -9.5, 15.1), PALE)
    for a in ([(14.5, -9.5, 20), (21, -9.5, 15.1), (14.5, -9.5, 15.1)],
              [(14.5, -4.5, 20), (14.5, -4.5, 15.1), (21, -4.5, 15.1)]):
        m.tri(*a, STONE)
    # Ducts and coolers between the auditoria.
    m.box(-26, 5, 10.45, 2, 38, 1.5, metal("b0b4b2"))
    m.box(-28.5, -4, 10.45, 1.4, 22, 1, metal("8e9391"))
    for i in range(5 if m.detail else 0):
        m.box(-26, -11 + 8*i, 11.95, 2.6, 2.2, .6, metal("c6c9c6"))
    for x, y in ((0, -21), (5, -21), (19, -20)):
        m.box(x, y, 15.08, 3.4, 2.4, 1.7, metal("b3b5b0"))
    # Glazed pavilion on the downstream terrace.
    ring = [(20, 48), (33, 48), (35, 50), (35, 57.5), (33, 59.5), (20, 59.5), (18, 57.5), (18, 50)]
    m.prism(ring, 15, 18.9, STONE, cap=False)
    for k, w in enumerate(m.walls(ring)):
        glazing(m, w.a, w.b, 15.3, 3.3, 700 + k, 2.4, .35)
    m.prism(inset(ring, -.4), 18.9, 19.8, PALE, cap="cfc3a8")


def river_steps(m):
    """Low prow terrace on the Olivier axis, with a stair to the embankment."""
    tray(m, PROW, 3.0, 5.4, 4.4, PALE, DECK, rim=.45)
    m.prism(inset(PROW, 2.6), .06, 3.0, SOFFIT, cap=False)
    n = 14 if m.detail else 5
    a = -pi / 4
    for i in range(n):
        m.box(*olivier(0, -16 - 7.5*(i + .5)/n), .06, 7.5/n, 5, 4.4*(1 - i/n), DECK, a, bottom=False)
    for s in (-2.8, 2.8):
        ends = [(*olivier(s, t), z) for t, z in ((-16, 5.2), (-23.5, .9))]
        m.beam(*ends, .42, PALE, 4)
    for s, t in ((-8, -7), (0, -10), (8, -7)):
        m.box(*olivier(s, t), 4.42, 3.2, 2.2, .6, PALE, a, top=HEDGE)


def rayne_centre(m):
    """The 2014 production building, wrapped in narrow metal fins."""
    x0, x1, y0, y1, top = -15.7, 29.2, -60.4, -44.4, 14.5
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(inset(ring, .7), .06, 3.4, "5a5a57", cap=False)
    tray(m, ring, 3.4, top, top - .7, metal("77756d"), "bdb6a8", rim=.5)
    m.box(4, -52.5, top - .68, 30, 5, .06, VOID)
    m.box(4, -52.5, top - .6, 29, 1.2, 1.1, glass("89979a"))
    for k, w in enumerate(m.walls(ring)):
        glazing(m, w.xy(2, -.7), w.xy(w.length - 2, -.7), .5, 2.5, 800 + k, 3, .25)
        if k == 2:
            continue
        count = round(w.length / 3)
        for i in range(count):
            for level in range(2):
                if (i*7 + level*5 + k*3) % 6 == 1:
                    w.panel(w.length*(i + .5)/count, 5.2 + 4.4*level, 1.5, 2.2, ROOM, .06)
        fins = round(w.length / (.75 if m.detail else 3))
        for i in range(fins + 1):
            w.box(w.length*i/fins, 3.4, .14 if m.detail else .3, .4, top - 3.5, metal("9b978c"), .2)
    m.box(6, -43.7, .06, 40, 1.4, 9, STONE, bottom=False)


def build(m):
    ground(m)
    workshops(m)
    strata(m)
    east_front(m)
    olivier_house(m)
    lyttelton_house(m)
    roof_plant(m)
    river_steps(m)
    rayne_centre(m)
