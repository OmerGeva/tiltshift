"""Original metric model. Local +X follows the library's long axis (north-east),
+Y its north-west side. The recipe origin is the centre of the podium.
Roof edges and heights come from the 2 m lidar grid. Facade work is by eye."""
from art import glass, window, metal, lit, washed

PLACE = dict(name="Otto G. Richter Library", at=[-80.2786377, 25.7212166], angle=42,
             group="attraction", view=[-8, -3, 11, 18.35, 57, -62], replace=[])

WHITE = "f8f5ed"
CREAM = "ebe6da"
SHADE = "d5d8d6"     # the other face of each pleat
PANEL = "d3ccbd"
ROOF = "b9b7b0"
BASE_ROOF = "e6e6e2"
TAN = "b0957a"
DARK = glass("3c5560")
TEAL = glass("4f8f92")
ROOM = window("e8c78e")
STEEL = metal("9aa5aa")
PLANT = "a4a9a8"


def rect(u0, u1, v0, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def block(m, u0, u1, v0, v1, z0, z1, paint, top=None, bottom=False):
    m.box((u0+u1)/2, (v0+v1)/2, z0, u1-u0, v1-v0, z1-z0, paint, top=top, bottom=bottom)


def ribbon(m, a, b, z, h, seed, bay=7.0):
    """One storey: sill, wide panes, a spandrel, then a shallow clerestory."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    step = w.length/n
    for i in range(n):
        s = (i+.5)*step
        w.panel(s, z+.95, step-.9, 1.55, DARK)
        w.panel(s, z+h-1.25, step-.9, .65, DARK)
        for j in range(4):
            if (i*7+j*5+seed*11) % 13 < 2:
                w.panel(s+(j-1.5)*(step-.9)/4, z+1.0, (step-.9)/4-.12, 1.45, ROOM, .08)
        if m.detail:
            for j in range(1, 4):
                w.panel(s+(j-2)*(step-.9)/4, z+.95, .09, 1.55, STEEL, .1)
            w.box(i*step, z, .5, .5, h, WHITE, out=.12, top=False)


def pleats(u0, u1, v, sign, n=13):
    """Two unequal faces per bay. Rotating by 180 degrees gives the far side."""
    pitch = (u1-u0)/n
    pts = []
    for i in range(n):
        a = i*pitch
        pts += [(a, 0), (a+pitch*.56, 1.0)]
    pts.append((u1-u0, 0))
    if sign > 0:
        return [(u0+a, v+d) for a, d in pts]
    return [(u1-a, v-d) for a, d in pts]


def stacks(m):
    u0, u1, v0, v1, z0, top, deck = -58, -28.8, -18.8, 20.7, 10.7, 32.6, 31.8
    south, north = pleats(u0, u1, v0, 1), pleats(u0, u1, v1, -1)
    ring = south+north
    inner = rect(u0+.6, u1-.6, v0+1.45, v1-1.45)
    for side in (south, north):
        for k, (a, b) in enumerate(zip(side, side[1:])):
            m.quad((*a, z0), (*b, z0), (*b, top), (*a, top), WHITE if k % 2 else SHADE)
            if k % 2 and k < len(side)-2:
                w = m.wall(a, b)
                bay = k//2
                for f in range(7):
                    occupied = (bay*5+f*7+(side is north)*4) % 17 < 3
                    w.panel(w.length*.5, z0+1.05+f*3.12, .5, 1.05,
                            ROOM if occupied else DARK, .04)
    for a, b in ((south[-1], north[0]), (north[-1], south[0])):
        m.quad((*a, z0), (*b, z0), (*b, top), (*a, top), WHITE)
    m.cap(ring, top, WHITE, holes=[inner])
    m.sides(inner[::-1], deck, inner[::-1], top, CREAM)
    m.cap(inner, deck, ROOF)
    # The stair bay on the inner end wall is a shallow vertical fold.
    block(m, -29.2, -28.05, -4, 8, 15.1, 32.6, WHITE)
    # Lift enclosure at the outer end, then the penthouse and plant.
    block(m, -60, -52, -3.9, 4.8, -.5, 38.2, WHITE, ROOF)
    block(m, -54, -52.4, -.8, .8, 38.2, 38.9, CREAM, PLANT)
    block(m, -48.5, -37.6, -4.8, 7.9, deck, 36.2, CREAM, ROOF)
    block(m, -48.2, -39.5, 9.4, 18, deck, 33.4, PLANT)
    block(m, -38, -33, 9.2, 18, deck, 34.5, "a9aca9")
    block(m, -34, -30.8, -13.8, -8.4, deck, 34.8, PLANT)
    block(m, -47, -36.5, -14.5, -8, deck, 32.7, CREAM, ROOF)
    m.beam((-35, 4, deck), (-35, 4, 37), .1, STEEL, 4)
    if m.detail:
        for v in (11.6, 15.6):
            m.column(-35.5, v, 34.5, 1.5, .25, "777f82", 12)
        for x, y, w, d in ((-55, -10, 2, 5), (-55, 12, 2, 4), (-32, 2, 1.8, 5)):
            m.box(x, y, deck, w, d, .75, PLANT, bottom=False)


def podium(m):
    outline = [(-67.3, -26.5), (56, -26.5), (56, 30), (-67.3, 30),
               (-67.3, 12), (-59.8, 12), (-59.8, -10), (-67.3, -10)]
    core = [(-66.9, -26.1), (55.6, -26.1), (55.6, 29.6), (-66.9, 29.6),
            (-66.9, 12.4), (-59.4, 12.4), (-59.4, -10.4), (-66.9, -10.4)]
    m.prism(outline, 5.4, 6, WHITE, BASE_ROOF)
    m.sides(core, 4.85, core, 5.4, PANEL)
    m.cap([(x, y) for x, y in core][::-1], 4.85, CREAM)
    if m.detail:     # deep interlocking blocks below the roof edge
        for a, b in zip(outline, outline[1:]+outline[:1]):
            w = m.wall(a, b)
            n = max(2, round(w.length/1.5))
            for i in range(n):
                w.box((i+.5)*w.length/n, 4.95, .8, .42, .45, WHITE, out=-.21, top=False)
    # West rooms are nearly solid. A broad public passage divides them from
    # the glazed reading rooms, which stand back behind a line of piers.
    west = [(-66.3, -25.2), (-31.5, -25.2), (-31.5, 28.7), (-66.3, 28.7),
            (-66.3, 13), (-59, 13), (-59, -11), (-66.3, -11)]
    m.sides(west, -.6, west, 4.85, PANEL)
    east = rect(-22.5, 54.6, -21.8, 25.6)
    m.sides(east, -.6, east, 4.85, CREAM)
    for a, b, seed in ((east[0], east[1], 1), (east[1], east[2], 2), (east[2], east[3], 3)):
        w = m.wall(a, b)
        n = round(w.length/7)
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            w.panel(s, .45, step-.8, 3.9, DARK)
            for j in range(4):
                if (i*5+j*3+seed) % 11 < 3:
                    w.panel(s+(j-1.5)*(step-.8)/4, .5, (step-.8)/4-.12, 2.4, ROOM, .08)
            if m.detail:
                for j in range(1, 4):
                    w.panel(s+(j-2)*(step-.8)/4, .45, .1, 3.9, STEEL, .1)
                w.panel(s, 3, step-.8, .1, STEEL, .11)
    for v in (-25.3, 28.8):
        for i in range(12):
            u = -22+i*7
            if v > 0 or not -17 < u < -4:
                m.box(u, v, -.6, .65, .65, 5.45, WHITE, top=False, bottom=False)
    # Sparse downlights in the passage. The ceiling itself stays unlit.
    for v in (-22, -8, 6, 20):
        m.light(-27, v, .8, 3.8, "ffd09a")
        if m.detail:
            m.box(-27, v, 4.68, .7, .7, .12, lit("ffdcae"), top=False)
    if m.detail:
        for a, b in (((-31.5, -25.2), (-31.5, 28.7)), ((-22.5, 25.6), (-22.5, -21.8))):
            w = m.wall(a, b)
            for i in range(5):
                w.panel((i+.5)*w.length/5, .3, 4.5, 2.8, DARK)
        w = m.wall(west[0], west[1])
        for i in range(1, 9):
            w.panel(i*w.length/9, 0, .1, 4.8, "b7b1a5")
        for u in range(-21, 56, 3):      # overhang ribs visible from the lawn
            block(m, u-.12, u+.12, -26, -21.8, 4.55, 4.85, WHITE, top=False, bottom=True)


def reading_rooms(m):
    # Second storey carries on below the stacks. The third belongs to the wing.
    second = rect(-56.6, 22, -17.9, 19.6)
    m.sides(second, 6, second, 10.15, CREAM)
    third = rect(-28.8, 22, -17.9, 19.6)
    m.sides(third, 10.7, third, 14.5, CREAM)
    block(m, -58, 23.3, -19.4, 21.1, 10.15, 10.7, WHITE, ROOF, True)
    block(m, -28.8, 23.3, -19.4, 21.1, 14.5, 15.1, WHITE, ROOF, True)
    ribbon(m, second[0], second[1], 6, 4.15, 1)
    ribbon(m, second[2], second[3], 6, 4.15, 2)
    ribbon(m, third[0], third[1], 10.7, 3.8, 3)
    ribbon(m, third[2], third[3], 10.7, 3.8, 4)
    ribbon(m, (22, 6), (22, 19.6), 10.7, 3.8, 5)
    # Roof plant and the cluster of low round units.
    block(m, -9.6, .8, -6.4, 3.4, 15.1, 18.2, CREAM, ROOF)
    if m.detail:
        block(m, -8.6, -3.8, -5.2, 2.2, 18.2, 18.4, PLANT)
        for u, v in ((11, 11), (14, -9), (4, 14), (-22, 14)):
            m.box(u, v, 15.1, 1.2, 1.2, .55, PLANT, bottom=False)
    for i in range(4):
        for j in range(5):
            m.column(-19+i*2, -6.4+j*2+(i % 2), 15.1, .78, .9, "dfe1de", 10 if m.detail else 6)


def tray(m, u0, u1, v0, v1, edge, middle, inset):
    """A tan roof with a pale curb around its slightly higher centre."""
    block(m, u0, u1, v0, v1, edge-.55, edge, WHITE, TAN, True)
    a, b, c, d = u0+inset, u1-inset, v0+inset, v1-inset
    block(m, a, b, c, d, edge, middle, WHITE, "ded9cd")
    block(m, a+.35, b-.35, c+.35, d-.35, middle, middle+.04, TAN)


def east_wing(m):
    for u0, u1, v0, v1, z0, z1 in ((22, 47.3, 6, 19.7, 6, 9.95),
                                 (22, 39.5, -18, -12.6, 6, 10.1),
                                 (22, 55.6, -11.3, 4.8, 6, 12.95)):
        block(m, u0, u1, v0, v1, z0, z1, CREAM, top=False)
    tray(m, 23.3, 48.7, 6, 21, 10.5, 10.8, 1.8)
    tray(m, 23.3, 40.8, -19.4, -12.6, 10.55, 10.7, 1.5)
    tray(m, 23.3, 56.8, -12.6, 6, 13.5, 14.0, 2.2)
    ribbon(m, (47.3, 19.7), (22, 19.7), 6, 3.95, 6)
    ribbon(m, (47.3, 6), (47.3, 19.7), 6, 3.95, 7)
    ribbon(m, (22, -18), (39.5, -18), 6, 4.0, 8)
    ribbon(m, (39.5, -11.3), (55.6, -11.3), 6, 4.0, 9)
    ribbon(m, (55.6, -11.3), (55.6, 4.8), 6, 4.0, 10)
    ribbon(m, (39.5, -11.3), (55.6, -11.3), 9.7, 3.25, 11)
    ribbon(m, (55.6, -11.3), (55.6, 4.8), 9.7, 3.25, 12)
    ribbon(m, (55.6, 4.8), (48.7, 4.8), 9.7, 3.25, 13)


def clock_tower(m):
    u0, u1, v0, v1 = -14, -7, -31, -16
    # Glass shaft with concrete corner piers and a solid back.
    block(m, u0+.3, u1-.3, v0+.35, v1-3, 3.6, 20.35, TEAL, top=False, bottom=True)
    block(m, u0, u1, v1-3.2, v1, 6, 20.35, WHITE, top=False)
    block(m, u0, u0+.9, v0, v0+1.3, -.6, 17, WHITE)
    block(m, u1-.9, u1, v0, v0+1.3, -.6, 17, WHITE)
    block(m, u0+.9, u1-.9, v0+.1, v0+.9, 2.95, 3.95, WHITE, bottom=True)
    for x0, x1 in ((u0, u0+.45), (u1-.45, u1)):
        block(m, x0, x1, v0+1.3, v0+3.1, 3, 17, WHITE)
        block(m, x0, x1, v0+4.3, v0+7, 3, 17, WHITE)
        block(m, x0, x1, v0+3.1, v0+4.3, 3, 6.4, WHITE)
        block(m, x0, x1, v0+3.1, v0+4.3, 14.6, 17, WHITE)
        block(m, x0, x1, v0+7, v1-3.2, 3, 7.4, WHITE)
        block(m, x0+.05, x1-.05, v0+7, v0+7.8, -.6, 3, WHITE, top=False)
    lobby = rect(u0+.9, u1-.9, v0+2.6, v0+6.5)
    m.sides(lobby, -.6, lobby, 3.6, DARK)
    front = m.wall((u0+.9, v0+.35), (u1-.9, v0+.35))
    sides = [m.wall((u1-.3, v0+.35), (u1-.3, v1-3.2)), m.wall((u0+.3, v1-3.2), (u0+.3, v0+.35))]
    levels = [5.2, 6.6, 8.7, 11, 12.2, 13.4, 15.2, 16.9, 18.0, 19.3]
    for w, cells in ((front, 3), (sides[0], 6), (sides[1], 6)):
        if m.detail:
            for i in range(cells+1):
                w.box(i*w.length/cells, 3.9, .11, .12, 16.4, STEEL, out=.04, top=False)
            for z in levels:
                w.box(w.length/2, z, w.length, .12, .11, STEEL, out=.04)
        else:
            for z in levels[2::3]:
                w.panel(w.length/2, z, w.length, .16, STEEL, .05)
    # A few separate landings remain lit, with dark glass around them.
    for s, z in ((.9, 6.8), (2.6, 11.2), (4.3, 8.9), (2.6, 15.4)):
        front.panel(s, z, 1.35, 1.0, ROOM, .03)
    for w in sides:
        w.panel(w.length*.72, 12.4, 1.4, .9, ROOM, .03)
        w.panel(w.length*.55, 9.1, 1.4, 1.0, ROOM, .03)
    # Square clock, set in the upper centre bay.
    x, z, r = front.length/2, 18.15, 1.2
    front.panel(x, z-r, 2*r, 2*r, washed("d9e4dc"), .14)
    from math import sin, cos, tau
    ink = "35434a"
    for i in range(12):
        size = .22 if i % 3 == 0 else .12
        front.panel(x+.95*sin(tau*i/12), z+.95*cos(tau*i/12)-size/2, size, size, ink, .17)
    for turn, length, width in ((10/12+.014, .55, .11), (.167, .8, .08)):
        a, b = sin(tau*turn), cos(tau*turn)
        p = [(-b*width/2, a*width/2), (b*width/2, -a*width/2),
             (b*width/2+a*length, -a*width/2+b*length),
             (-b*width/2+a*length, a*width/2+b*length)]
        m.quad(*[front.pt(x+s, z+t, .2) for s, t in p], ink)
    # The deep flat canopy narrows below, toward the shaft.
    outer, inner = rect(-15.5, -5.5, -33.1, -14.8), rect(u0-.1, u1+.1, v0-.1, v1+.1)
    m.prism(inner, 20.3, 20.85, CREAM, cap=False, roof=outer)
    m.prism(outer, 20.85, 21.4, WHITE, "d2d0c9")
    block(m, -10.8, -7.6, -19.4, -16.2, 21.4, 22.8, WHITE, ROOF)
    m.light(-10.5, -30, .8, 4, "ffd09a")


def build(m):
    podium(m)
    reading_rooms(m)
    east_wing(m)
    stacks(m)
    clock_tower(m)
