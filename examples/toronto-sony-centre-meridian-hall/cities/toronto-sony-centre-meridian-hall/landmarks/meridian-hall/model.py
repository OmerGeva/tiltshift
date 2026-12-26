"""Meridian Hall, 1 Front Street East, Toronto. Front Street lies on negative Y, Yonge on +X.

Heights count from the surveyed foyer floor. The L Tower and its podium are separate.
"""
from art import (edges, glass, lit, metal, pavers, rectangle, standing_seam,
                 turf, warm, leaf)

# The canopy reaches past this line, over the drop-off lane.
GROUND = [(-39.8, -56.5), (-8.7, -49.0), (3.4, -46.2), (16.6, -43.0), (30.6, -29.4), (34, -25.6),
          (39.4, -14.2), (39.4, 10), (34, 12.7), (30.4, 12.8), (30.4, 31.1), (15.8, 31.1),
          (15.8, 49.7), (-18.1, 49.7), (-36.1, 47.7), (-36.1, -12.7), (-38.3, -12.7)]
WALK = [(-13.01, -43.14), (-35.43, -48.93), (-34.04, -14.03), (-37.22, -13.89),
        (-38.87, -55.46), (-11.65, -48.43)]

PLACE = dict(name="Meridian Hall", at=[-79.376124143, 43.646625976], angle=198.45,
             group="attraction", view=[0, -8, 7, 17.8, 60, 134], detail=60,
             replace=[[(-24.4, -43.91), (29.2, -28.28), (29.63, -24.6), (30.05, -24.6),
                       (30.05, 22), (12, 22), (12, 48.65), (-17.1, 48.65),
                       (-17.1, 46.67), (-35.1, 44.6), (-35.1, 33.5), (-31.7, 33.5),
                       (-31.7, -24.6), (-24.4, -23.9)], WALK,
                      [(-10.5, -39.8), (-8.0, -48.5), (3.3, -46.1), (15.7, -43.2), (12.8, -33.1)]],
             lot=dict(ground=GROUND, surface="plaza"))

STONE = "ddd0b8"
JOINT = "cbbda4"
PALE = "e4d9c3"
FLY = "d2c6b0"
GRANITE = "3a3b3d"
COPPER = standing_seam("39594f")
RIB = metal("4f7a6c")
PATINA = metal("78a792")
BRONZE = metal("4c4038")
SOFFIT = metal("b3aca1")
PANEL = "b9b6ad"
ROOF = "b8b3a8"
WHITE_ROOF = "dcdad2"
BLUE = metal("6f96a8")
DARK = glass("2c3a43")
ROOM = warm("a98b66")
BULB = lit("ffcf86")

BOX, HALL_FRONT, HALL_BACK, FLYTOP = 14.4, 22.4, 18.4, 23.3
SLAB, SLAB_TOP = 4.15, 4.6


def arc(x0, x1, y0, rise, n):
    """A shallow bow from x0 to x1. `rise` is the offset at its middle."""
    return [(x0+(x1-x0)*i/n, y0+rise*(1-(2*i/n-1)**2)) for i in range(n+1)]


def auditorium_box(m):
    front = arc(-31.7, 30.05, -24.65, 1.96, 8)
    ring = front+[(30.05, 30.8), (-31.7, 30.8)]
    m.prism(ring, 5, BOX, STONE, cap=False)
    # Dark glazing sits back below the heavy limestone. The rear is solid.
    for x, side in ((30.05, 1), (-31.7, -1)):
        a, b = ((x, -24.65), (x, 12)) if side > 0 else ((x, 12), (x, -24.65))
        w = m.wall(a, b)
        m.quad(w.pt(0, 5, 0), w.pt(0, 5, -.7), w.pt(w.length, 5, -.7), w.pt(w.length, 5, 0), BRONZE)
        w.panel(w.length/2, 0, w.length, 5, DARK, -.7)
        for i in range(6):
            w.box(.45+i*(w.length-.9)/5, 0, .9, .75, 5, PALE, -.36, top=False)
        pitch = (w.length-.9)/5
        for i in range(5):
            for k in range(3):
                s = .45+pitch*(i+(k+.75)/3.5)
                if (i*3+k*5+(side > 0)) % 7 == 2:
                    w.panel(s, .75, pitch/3.5-.25, 3.6, ROOM, -.64)
                if m.detail:
                    w.panel(s-pitch/7, .6, .1, 4.4, BRONZE, -.61)
            if m.detail:
                w.panel(.45+pitch*(i+.5), .6, pitch-.9, .1, BRONZE, -.6)
        c, d = ((x, 12), (x, 30.8)) if side > 0 else ((x, 30.8), (x, 12))
        m.wall(c, d).panel(9.4, 0, 18.8, 5, STONE, 0)
    # Rear returns either side of the stage house.
    m.wall((30.05, 30.8), (15.55, 30.8)).panel(7.25, 0, 14.5, 5, STONE, 0)
    m.cap(ring, BOX, ROOF)
    # Copper coping projects over the stone.
    for a, b in list(edges(ring))[:-1][:9]+[((-31.7, 30.8), (-31.7, -24.65))]:
        w = m.wall(a, b)
        w.box(w.length/2, BOX-.12, w.length+.3, .75, .32, metal("5c6a62"), .1)
    west = m.wall((30.05, -24.65), (30.05, 30.8))
    if m.detail:
        # Wide limestone courses, drawn as fine joints.
        for a, b in list(edges(front))[:-1]+[((30.05, -24.65), (30.05, 30.8)),
                                            ((-31.7, 30.8), (-31.7, -24.65))]:
            w = m.wall(a, b)
            for z in (8.1, 11.2):
                w.panel(w.length/2, z, w.length, .07, JOINT, .06)
    west.panel(6.2, 10.55, 8.4, 2.7, "e9dfcb", .07)     # blank sign panel
    if m.detail:
        for s in (7, 18.5, 30, 41):
            west.box(s, BOX+.2, .12, 1.1, .1, BRONZE, .45)
            west.box(s, BOX-.05, .5, .5, .5, BRONZE, 1.05)
        for x in (-22, -11, 0, 11, 22):
            m.box(x, -23.7, BOX+.1, .5, .5, .5, BRONZE)
        for i in range(3):
            for j in range(8):
                m.box(-30-i*-1.35, 1+j*2.05, BOX, .95, 1.45, .55, "71564a", bottom=False)
    m.box(21.2, 25.6, BOX, 3, 2.8, 2.3, "d5cdbd", bottom=False)


def hall(m):
    """Fan-shaped copper auditorium. The roof falls 4 m toward the stage."""
    front = arc(-29.5, 27.36, -10.85, -1.41, 8)
    ring = front+[(13.31, 30.78), (-15.58, 30.78)]

    def top(y):
        return HALL_FRONT-(HALL_FRONT-HALL_BACK)*(y+10.85)/39.65 if y > -10.85 else HALL_FRONT
    for i, (a, b) in enumerate(edges(ring)):
        if i == 9:
            continue
        tint = PANEL if i < 8 else COPPER
        m.quad((*a, BOX), (*b, BOX), (*b, top(b[1])), (*a, top(a[1])), tint)
    # The facade is flat topped, so the bow and the sloping plane meet at one crease.
    m.cap(front, HALL_FRONT, WHITE_ROOF)
    m.quad((*front[0], HALL_FRONT), (*front[-1], HALL_FRONT), (13.31, 30.78, top(30.78)),
           (-15.58, 30.78, top(30.78)), WHITE_ROOF)
    for a, b in edges(front):
        if a == front[-1]:
            break
        w = m.wall(a, b)
        w.box(w.length/2, HALL_FRONT-.3, w.length+.2, .9, .42, PATINA, .25)
        for k in range(3):
            w.box((k+.5)*w.length/3, BOX, .16, .34, HALL_FRONT-BOX-.25,
                  BRONZE, .12, top=False) if m.detail else \
                w.panel((k+.5)*w.length/3, BOX, .2, HALL_FRONT-BOX-.3, BRONZE, .1)
    for a, b in ((front[-1], (13.31, 30.78)), ((-15.58, 30.78), front[0])):
        w = m.wall(a, b)
        n = 27 if m.detail else 13
        for k in range(n+1):
            s = w.length*k/n
            h = top(w.xy(s)[1])-BOX
            if m.detail:
                w.box(s, BOX, .13, .5, h-.05, RIB, .22, top=PATINA)
            else:
                w.panel(s, BOX, .24, h-.1, RIB, .12)
        m.beam((*w.xy(0, .2), top(a[1])), (*w.xy(w.length, .2), top(b[1])), .2, PATINA, 4)


def stage(m):
    # Limestone fly tower with a dark copper brim and a sunken roof.
    x, y, w, d = -.78, 39.72, 32.66, 17.87
    m.box(x, y, 0, w, d, FLYTOP-.35, FLY, top=False, bottom=False)
    m.prism(rectangle(x, y, w+.3, d+.3), FLYTOP-.35, FLYTOP, metal("4f6058"), cap=ROOF)
    if m.detail:
        for px, py in ((-9, 36), (-2, 43), (6, 37), (10, 44)):
            m.box(px, py, FLYTOP, 1.1, 1.1, .3, "8b8982", bottom=False)
    # Ribbed metal shaft at the corner toward the tower.
    m.box(14.3, 29.2, BOX, 3.6, 3, FLYTOP-BOX-.6, standing_seam("8b9298"), bottom=False)
    # East service block. Its parapet rises gently toward Scott Street.
    a, b, c, e = -31.67, -17.11, 30.78, 46.67
    lo, hi = 21.2, 22.35
    m.quad((a, c, 0), (b, c, 0), (b, c, lo), (a, c, hi), FLY)
    m.quad((a, e, 0), (a, c, 0), (a, c, hi), (a, e, hi), FLY)
    m.quad((b, e, 0), (a, e, 0), (a, e, hi), (b, e, lo), FLY)
    deck = 20.2
    m.cap([(a, c), (b, c), (b, e), (a, e)], deck, "77746e")
    m.quad((a+.35, c, deck), (a+.35, e, deck), (a+.35, e, hi), (a+.35, c, hi), FLY)
    m.quad((a+.35, c+.35, hi), (b, c+.35, lo), (b, c+.35, deck), (a+.35, c+.35, deck), FLY)
    m.quad((b, e-.35, lo), (a+.35, e-.35, hi), (a+.35, e-.35, deck), (b, e-.35, deck), FLY)
    m.quad((a, c, hi), (a+.35, c, hi), (a+.35, e, hi), (a, e, hi), PALE)
    for v in (c, e-.35):
        m.quad((a, v, hi), (b, v, lo), (b, v+.35, lo), (a, v+.35, hi), PALE)
    for u, v in ((-28.4, 34.6), (-22, 34.6), (-25, 41.5)):
        m.box(u, v, deck, 3.7, 3.4, 1.35, metal("9ba1a2"), bottom=False)
        if m.detail:
            m.column(u, v, deck+1.35, 1.25, .2, "4b4f51", 12)
    m.box(-33.4, 39.06, 0, 3.5, 11.1, 3.8, STONE, top=ROOF, bottom=False)
    if m.detail:
        back = m.wall((15.55, 48.65), (-17.11, 48.65))
        for s in (7, 13, 19):
            back.panel(s, .1, 4, 4.1, metal("6d7274"), .06)
        back.panel(26, .1, 1.5, 2.3, BRONZE, .06)


def foyer(m):
    """Recessed glass lobby, bronze colonnade and the lifted Front Street canopy."""
    w = m.wall((-24.4, -43.91), (29.2, -28.28))
    slab = [(-24.4, -43.91), (29.2, -28.28), (29.63, -24.5), (14.6, -23.1), (-.8, -22.6),
            (-16.3, -23.1), (-24.37, -23.8)]
    m.prism(slab, SLAB, SLAB_TOP, BRONZE, cap=WHITE_ROOF)
    m.cap(slab[::-1], SLAB, "a59c8f")
    m.prism(slab, 0, .1, "9b9a95")
    inner = [w.xy(1.2, -3.2), w.xy(54, -3.2), (26.4, -23), (-24, -23)]
    m.prism(inner, .1, SLAB, DARK, cap=False)
    # Wing bays. A few lit rooms and black granite piers.
    for i in range(11):
        s = 2.4+i*5
        if 14 < s < 39:
            continue
        w.panel(s, .1, .7, SLAB-.1, GRANITE, -3.1)
        if i in (1, 8, 10):
            w.panel(s+1.35, .5, 1.7, 3, ROOM, -3.1)
        if m.detail:
            w.panel(s+2.45, .1, .09, SLAB-.1, BRONZE, -3.08)
            w.panel(s+2.4, 2.9, 4.3, .09, BRONZE, -3.07)
    for s in (.9, 5.9, 10.9, 41.6, 46.4, 51.2, 55):
        w.box(s, .1, .17, .17, SLAB-.1, BRONZE, -.45, top=False)
    side = m.wall((-24, -23), w.xy(1.2, -3.2))
    for i in range(4):
        side.panel(2.2+i*4.3, .1, .5, SLAB-.1, GRANITE, .05)
    side.panel(8.7, .6, 1.6, 3, ROOM, .05)
    # Entrance block: blank fascia, eight door bays and four blank display panels.
    w.box(26.6, .1, 23, 2.4, SLAB-.1, GRANITE, -2.1, top=False)
    w.panel(26.6, 3.3, 15.4, .75, BRONZE, -.84)
    for i in range(8):
        s = 19.95+i*1.9
        w.panel(s, .15, 1.72, 3.05, ROOM if i not in (0, 3, 6) else DARK, -.85)
        if m.detail:
            w.panel(s, 2.35, 1.72, .1, BRONZE, -.81)
            w.panel(s, .15, .09, 2.2, BRONZE, -.81)
    for s in (16.4, 36.8):
        w.panel(s, .6, 2, 2.6, warm("cdbb98"), -.84)     # blank display
    # A dark throat fills the wedge between flat roof and soffit.
    rear, out, left, right = -7.64, 13.5, 14.5, 38.7

    def under(o):
        return SLAB_TOP+2.9*(o+6.1)/19.6

    def over(o):
        return 6.35+2.25*(o-rear)/(out-rear)
    m.quad(w.pt(left+.6, SLAB_TOP, -.6), w.pt(right-.6, SLAB_TOP, -.6),
           w.pt(right-.6, under(-.6), -.6), w.pt(left+.6, under(-.6), -.6), BRONZE)
    # Canopy: a tilted wedge open to the street.
    skin = "443d38"
    m.quad(w.pt(left, over(out), out), w.pt(right, over(out), out),
           w.pt(right, over(rear), rear), w.pt(left, over(rear), rear), WHITE_ROOF)
    m.quad(w.pt(left, under(out), out), w.pt(right, under(out), out),
           w.pt(right, over(out), out), w.pt(left, over(out), out), skin)
    m.quad(w.pt(left, under(-6.1), -6.1), w.pt(right, under(-6.1), -6.1),
           w.pt(right, under(out), out), w.pt(left, under(out), out), SOFFIT)
    m.quad(w.pt(left, SLAB_TOP, rear), w.pt(left, SLAB_TOP, -6.1), w.pt(left, over(-6.1), -6.1),
           w.pt(left, over(rear), rear), skin)
    m.quad(w.pt(left, under(-6.1), -6.1), w.pt(left, under(out), out), w.pt(left, over(out), out),
           w.pt(left, over(-6.1), -6.1), skin)
    m.quad(w.pt(right, SLAB_TOP, -6.1), w.pt(right, SLAB_TOP, rear), w.pt(right, over(rear), rear),
           w.pt(right, over(-6.1), -6.1), skin)
    m.quad(w.pt(right, under(out), out), w.pt(right, under(-6.1), -6.1),
           w.pt(right, over(-6.1), -6.1), w.pt(right, over(out), out), skin)
    m.quad(w.pt(right, SLAB_TOP, rear), w.pt(left, SLAB_TOP, rear),
           w.pt(left, over(rear), rear), w.pt(right, over(rear), rear), skin)

    def below(s, o0, o1, width, tint, gap):
        m.quad(w.pt(s-width/2, under(o0)-gap, o0), w.pt(s+width/2, under(o0)-gap, o0),
               w.pt(s+width/2, under(o1)-gap, o1), w.pt(s-width/2, under(o1)-gap, o1), tint)
    for i in range(12):
        s = left+1.1+i*2
        if m.detail:
            below(s, -.4, 13, .42, "8d867c", .05)
            for j in range(12):
                below(s, .3+j*1.08, .5+j*1.08, .22, BULB, .1)
        else:
            below(s, .2, 12.6, .05, BULB, .1)
    for s in (18.5, 26.6, 34.7):
        m.light(*w.pt(s, 1.6, 5), 4.4, "ffc97e")
    if m.detail:
        for i in range(9):
            s = left+2.6+i*2.38
            m.quad(w.pt(s-.16, over(-.4)+.03, -.4), w.pt(s+.16, over(-.4)+.03, -.4),
                   w.pt(s+.16, over(-1.6)+.03, -1.6), w.pt(s-.16, over(-1.6)+.03, -1.6), "716d67")


def grounds(m):
    # The covered walk turns the Scott Street corner around a planted court.
    m.prism(WALK, 0, .1, "9b9a95")
    m.prism(WALK, SLAB, SLAB_TOP, BRONZE, cap=WHITE_ROOF)
    m.cap(WALK[::-1], SLAB, "a59c8f")
    for a, b, n in (((-12.4, -47.9), (-37.9, -54.5), 5), ((-38.1, -50), (-36.8, -14.8), 7)):
        for i in range(n+1):
            t = i/n
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, .1, .17, .17, SLAB-.1, BRONZE, top=False,
                  bottom=False)
    m.prism([(-34.6, -46.5), (-26.2, -43.8), (-26.2, -26), (-33.7, -26)], 0, .32, PALE,
            cap=turf("6f8b52"))
    for x, y, h in ((-31.6, -41.5, 6.2), (-29.4, -34.8, 7), (-31.4, -28.8, 5.8)):
        m.tree(x, y, .3, h, "maple")
    # Raised side terraces.
    for x, y0, y1 in ((31.55, -24.6, 12.7), (-33.2, -13.5, 30.7)):
        m.box(x, (y0+y1)/2, 0, 2.9, y1-y0, .3, PALE, top=pavers("a9a49a"), bottom=False)
    m.box(-34.5, 8.6, .3, .3, 44, .75, PALE, bottom=False)
    for y0, y1 in ((-24.4, -19), (-14, 12.5)):
        m.box(32.75, (y0+y1)/2, .3, .8, y1-y0, .55, leaf("6b4a3a"), bottom=False)
    # Pale blue Yonge Street entrance, a long wedge with its door at the high end.
    x0, x1, y0, y1, low, high = 35.5, 38.5, -13, 9, 1.3, 4.5
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, high), (x1, y0, low), BLUE)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, low), (x0, y1, high), BLUE)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, high), (x1, y1, high), BLUE)
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, low), (x0, y0, low), BLUE)
    m.quad((x0, y0, low), (x1, y0, low), (x1, y1, high), (x0, y1, high), metal("7ea5b6"))
    face = m.wall((x1, y0), (x1, y1))
    face.panel(18.9, .05, 4.1, 2.35, DARK, .05)
    face.panel(18.9, 2.4, 4.1, .6, "e8e6df", .06)          # blank lintel
    face.panel(19.9, .1, 1.2, 2.2, ROOM, .09)
    if m.detail:
        for s in (17.8, 19.2, 20.6):
            face.panel(s, .05, .09, 2.35, BRONZE, .12)
        for i in range(1, 13):
            s = i*1.25
            face.panel(s, 0, .04, low+(high-low)*s/22-.05, metal("6c94a7"), .04)
    m.light(39.1, 6.3, 2.2, 4, "ffd7a0")


def build(m):
    auditorium_box(m)
    hall(m)
    stage(m)
    foyer(m)
    grounds(m)
