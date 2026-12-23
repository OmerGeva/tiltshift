"""101 Park Avenue. Four short shoulders interrupt the diagonal glass blades."""
from art import metal, mirror, warm, lit, pavers, ashlar

# Street axes. Start at the south end of the Park Avenue return.
TOWER = [(-35.3, -.4), (-15, -20.7), (1.4, -20.7), (21.7, -.4),
         (21.7, 2.5), (8.3, 2.5), (8.3, 7), (-11.6, 26.9),
         (-28, 26.9), (-48.2, 7), (-48.2, 4), (-35.3, 4)]
PLACE = dict(name="101 Park Avenue", at=[-73.97765, 40.75085], angle=-29,
             group="tower", detail=80, view=[-12, 2, 104, 17.19, 43, 69],
             anchor=[-12, 2, 192], replace=[[0, 3, 8, 8]],
             reflect=[[TOWER[i], TOWER[i+1]] for i in (0, 2, 6, 8)],
             reflectRange=[19, 191.5])

INK = "172839"
STEEL = metal("91a7b3")
STONE = ashlar("d1c6b8")
BLUE = mirror("173957")
SMOKE = mirror("14293d")
ROOF = "66727a"


def curtain_wall(m, w, bottom, top, tint):
    mid = w.length / 2
    w.panel(mid, bottom, w.length, top-bottom, tint, 0)
    w.panel(mid, top-.48, w.length, .48, INK, .065)
    if not m.detail:
        return
    bays = round(w.length / (1.45 if abs(w.sn*w.cs) > .4 else 1.04))
    for j in range(1, bays):
        w.panel(j*w.length/bays, bottom, .085, top-bottom, "294153", .065)
    for z in range(6, 192, 4):
        if bottom < z < top-.5:
            w.panel(mid, z-.24, w.length, .38, INK, .115)
    w.panel(.09, bottom, .18, top-bottom, "527184", .15)


def entrance(m, w):
    # Three inclined glass bays retreat under the deep lintel.
    c = w.length/2
    w.panel(c, 0, w.length, 5, warm("486372"), -1)
    w.box(c, 4.6, w.length, 3.2, .85, STEEL, .45)
    w.box(c, 17.9, w.length, 6, 1.1, INK, -3)
    for i in range(4):
        s = c + (i-1.5)*8
        w.box(s, 5.45, 1.32, 1.8, 12.45, STONE)
        if i < 3:
            m.quad(w.pt(s+.65, 5.45), w.pt(s+7.35, 5.45),
                   w.pt(s+7.35, 18, -5), w.pt(s+.65, 18, -5), warm("7995a0"))
            if m.detail:
                for j in range(1, 10):
                    w.box(s+4, 5.45+j*1.25, 6.8, .2, .16, INK, .1-j*.5)
            m.light(*w.xy(s+4, 1), 3.8, 7, "ffc27a")
    for side in (-1, 1):
        w.box(c+side*13.5, 0, w.length/2-12.65, 6, 18, SMOKE, -3)
    if m.detail:
        for s in (c-8, c, c+8):
            w.box(s, 1, 3.6, .65, 3.5, warm("344d5e"), -.44)
            for d in (-1.7, 0, 1.7):
                w.box(s+d, 1, .12, .22, 3.5, STEEL, -.11)
        for j in range(17):
            w.box(c+(j-8)*1.5, .9, .13, .25, 3.7, INK, -.84)
        w.panel(c, 4.53, 24, .12, lit("ffe8ac"), 2.08)


def plaza(m):
    for j in range(5):
        m.box(-24, -12, .19*j, 49-1.02*j, 42-1.02*j, .19,
              "a79e95", top=pavers("d6cdbc"), bottom=False)
    m.box(13, -26.3, 0, 26, 10.6, .32, pavers("b8b4ad"), bottom=False)
    for x in (-18, -10, -2, 6, 14, 22):
        z = .95 if x < 0 else .32
        m.box(x, -28.7, z, 4.7, 2.2, .6, STONE, top="50674c")
        m.tree(x, -28.7, z+.6, 6.8+(x%3))
    if m.detail:
        for y in (-26, -22, -18, -14, -10, -6):
            m.box(-28, y, .95, 36, .18, .04, "9c9a97", bottom=False)
        for x in (-42, -25):
            m.beam((x, -33, 1), (x, -30.6, 1.94), .083, lit("ffe2ad"))
            for y, z in [(-32.8, .19), (-30.7, .95)]:
                m.column(x, y, z, .07, .94, STEEL, 6)


def build(m):
    plaza(m)
    # Only the outer sides of the east podium face the street.
    wing = [TOWER[2], (26.6, -20.7), (36.6, -30.3), (36.6, -6.6),
            (28.9, -6.6), (28.9, 26.9), *TOWER[7:2:-1]]
    m.cap(wing, 30.1, ROOF)
    for w in m.walls(wing)[:6]:
        curtain_wall(m, w, 0, 30.1, SMOKE)
    m.box(32.75, 1.7, 0, 7.7, 16.6, 4.7, INK, top=ROOF, bottom=False)
    entrance(m, m.walls(TOWER)[0])
    for i, w in enumerate(m.walls(TOWER)):
        bottom = 19 if i == 0 else 30.1 if 2 <= i <= 6 else 0
        top = {1:183.8, 3:184.1, 4:184.1, 5:184.1, 7:183.2,
               9:183.9, 10:183.9, 11:183.9}.get(i, 191.5)
        curtain_wall(m, w, bottom, top, BLUE if top > 190 else SMOKE)

    # Exposed roof terraces and the inset upper walls between the blades.
    shoulders = [(1, 2, 183.8, [(-15, -14.4), (1.4, -14.4)]),
                 (3, 6, 184.1, [(1.4, -.4), (-6, 7)]),
                 (7, 8, 183.2, [(-11.6, 21.3), (-28, 21.3)]),
                 (9, 0, 183.9, [(-28, 7), (-20.6, -.4)])]
    crown = []
    for a, b, z, inset in shoulders:
        rim = TOWER[a:b+1] if b else TOWER[a:]+TOWER[:1]
        m.cap(rim+inset[::-1], z, ROOF)
        crown.extend([rim[0], *inset, rim[-1]])
        for w in m.walls([rim[0], *inset, rim[-1]])[:-1]:
            curtain_wall(m, w, z, 191.5, SMOKE)
    m.cap(crown, 191.5, "80909a")
    m.column(-4, -1.3, 191.5, 3.55, 4.3, STEEL, 16, cap=INK)
    m.box(-7, -5, 191.5, 5, 4, 2.7, ROOF, .785, bottom=False)
    if m.detail:
        m.edge(crown, 191.56, .15, STEEL)
        for x, y in [(-22, 11), (-15, 4), (-2, -11)]:
            m.box(x, y, 191.5, 5, 7, 1.2, "556674", .785, bottom=False)
            for d in (-1, 1):
                m.column(x+d, y-d, 192.7, 1.28, .24, STEEL, 10, cap=INK)
        for offset in (-.6, .6):
            m.beam((-26+offset, 9+offset, 191.85), (-6+offset, -11+offset, 191.85),
                   .21, STEEL, 6)
        for x in (15, 21):
            m.box(x, 16, 30.1, 4, 10, 1.4, STEEL, top="495865", bottom=False)
