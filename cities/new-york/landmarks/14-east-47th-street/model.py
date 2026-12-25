"""Five broad studio-window bays below a sloping glass attic."""
from art import ashlar, brick, glass, lit, metal, window

PLACE = dict(name="14 East 47th Street", at=[-73.9777968, 40.7560873], angle=-28.77,
             group="building", view=[0, 8, 11.5, 19.75, 44, 196],
             anchor=[0, 9, 24.5], detail=52, replace=[[0, 0, 9, 9]])

W = 12.47           # half of the frontage
FRONT, BACK = 13.95, -2.85
LEDGES = (4.0, 7.5, 10.9, 14.3)
CORNICE = 18.0
RIDGE, DECK = 21.35, 20.3
# Attic side profile, from the glass foot over the ridge to the rear wall.
PROFILE = [(13.42, CORNICE), (12.82, RIDGE), (10.0, 20.55), (8.6, DECK), (BACK, DECK)]

STONE = ashlar("d5cbb7")
TRIM = "e3dac8"
SIDE = brick("b39a83")
IRON = metal("3b4344")
FRAME = metal("4a5250")
ROOF = "a5a29a"
GREY = metal("aab0af")
DARK = ("40565e", "4a626a", "394e57")
ROOM = ("cfa873", "d9b582", "c39a68")
BAYS = 5
STEP = 24.94 / BAYS
# Occupied lights as (storey, bay, third). Storey 4 is the attic.
LIT = {(0, 0, 1), (0, 3, 0), (0, 3, 1), (1, 1, 2), (1, 4, 0), (1, 4, 1),
       (2, 0, 0), (2, 2, 1), (3, 3, 2), (3, 1, 0), (4, 0, 2), (4, 2, 0), (4, 4, 1)}
REAR_LIT = {(0, 3), (1, 1), (2, 4), (3, 0), (4, 2)}


def pane(key, seed):
    return window(ROOM[seed % 3]) if key in LIT else glass(DARK[seed % 3])


def street(m):
    """Stone piers, tripartite sashes and iron balconettes."""
    w = m.wall((W, FRONT), (-W, FRONT))
    mid = w.length / 2
    tops = LEDGES[1:] + (17.25,)
    for j, (z, top) in enumerate(zip(LEDGES, tops)):
        sill, head = z + .42, top - .5
        for i in range(BAYS):
            s = STEP * (i + .5)
            third = 4.06 / 3
            for k in range(3):
                w.panel(s + (k-1)*third, sill, third, head-sill, pane((j, i, k), i+2*j+k), .05)
            if m.detail:
                for x in (-1.5*third, -.5*third, .5*third, 1.5*third):
                    w.panel(s+x, sill, .13, head-sill, FRAME, .11)
                rail = sill + (head-sill)*(.70 if j == 0 else .5)
                for q in (sill, rail, head-.12):
                    w.panel(s, q, 4.19, .12, FRAME, .13)
            if j:
                # The survey finds these shallow ledges about half a metre out.
                w.box(s, z-.08, 4.28, .56, .14, IRON, .30)
                if m.detail:
                    w.panel(s, z+.50, 4.28, .07, IRON, .57)
                    for k in range(15):
                        w.panel(s-2.1+.3*k, z+.06, .05, .44, IRON, .56)
                    for x in (-1.35, 0, 1.35):
                        w.box(s+x, z-.30, .10, .40, .22, IRON, .22)
                else:
                    w.panel(s, z+.06, 4.28, .46, IRON, .57)
    # Piers stand forward of the window plane from sill course to frieze.
    for i in range(BAYS+1):
        s = min(max(STEP*i, .4), w.length-.4)
        w.box(s, 4.25, .8, .34, 13.05, STONE, .13)
    w.box(mid, 3.98, w.length, .50, .30, TRIM, .22)
    w.box(mid, 17.25, w.length, .46, .30, TRIM, .20)
    w.box(mid, 17.55, w.length, 1.05, .45, TRIM, .50)
    if m.detail:
        w.box(mid, 17.36, w.length-.1, .70, .19, STONE, .34)


def shops(m):
    """Two dark restaurant fronts flank the office door. Signs stay blank."""
    w = m.wall((W, FRONT), (-W, FRONT))
    for s in (.45, w.length-.45):
        w.box(s, -.8, .9, .36, 4.78, STONE, .14)
    w.panel(w.length/2, 3.12, 23.1, .82, metal("273732"), .22)
    door = 13.6
    for a, b, n, warm_panes in ((.95, 12.0, 6, (1, 4)), (15.2, 24.0, 5, (0, 3))):
        c = (a+b)/2
        w.panel(c, -.8, b-a, 1.32, metal("304039"), .12)
        step = (b-a)/n
        for k in range(n):
            tint = window("d6a665") if k in warm_panes else glass("49595a")
            w.panel(a+step*(k+.5), .52, step, 2.55, tint, .08)
        if m.detail:
            for k in range(n+1):
                w.panel(min(max(a+step*k, a+.08), b-.08), .52, .15, 2.55, FRAME, .16)
            w.panel(c, 2.36, b-a, .10, FRAME, .17)
    # Marble-lined office entrance and a shallow metal canopy.
    w.panel(door, -.8, 3.2, 3.9, "cfc6b8", .10)
    w.panel(door, 0, 1.9, 2.55, window("c79d68"), .15)
    w.box(door, 3.05, 4.1, 1.35, .26, IRON, .80)
    if m.detail:
        for x in (-.95, 0, .95):
            w.panel(door+x, 0, .09, 2.55, metal("9b9276"), .19)
        w.panel(door, 2.08, 1.9, .08, metal("9b9276"), .19)
        for s in (6.4, 19.6):
            m.light(*w.xy(s, .8), 2.9, 3.2, "ffc685")
        m.light(*w.xy(door, .9), 2.95, 2.4, "ffd6a0", True)


def slope(m, a, b, t, u, tint, out=0):
    """A patch of the leaning attic glass. a, b run west from the east end."""
    (y0, z0), (y1, z1) = PROFILE[:2]

    def at(s, r):
        return (W-s, y0+(y1-y0)*r+out, z0+(z1-z0)*r+out*.18)
    m.quad(at(a, t), at(b, t), at(b, u), at(a, u), tint)


def attic(m):
    for x in (-W, W):
        ring = [(x, y, z) for y, z in PROFILE]
        foot = (x, BACK, CORNICE)
        pts = ring + [foot]
        for p, q in zip(pts[1:], pts[2:]):
            m.tri(*((pts[0], q, p) if x < 0 else (pts[0], p, q))[::-1], SIDE)
    slope(m, 0, 2*W, 0, 1, FRAME)
    for i in range(BAYS):
        for k in range(3):
            a = STEP*i + .16 + (STEP-.32)*k/3
            b = a + (STEP-.32)/3
            slope(m, a+.05, b-.05, .06, .94, pane((4, i, k), i+k), .04)
            if m.detail:
                slope(m, (a+b)/2-.04, (a+b)/2+.04, .06, .94, GREY, .07)
        if m.detail:
            slope(m, STEP*i+.16, STEP*(i+1)-.16, .48, .52, GREY, .08)
    for i in range(BAYS+1):
        s = min(max(STEP*i, .14), 2*W-.14)
        slope(m, s-.14, s+.14, 0, 1.02, GREY, .11)
    m.box(0, 12.82, RIDGE-.05, 2*W, .28, .17, GREY)
    for (y0, z0), (y1, z1) in zip(PROFILE[1:], PROFILE[2:]):
        m.quad((-W, y1, z1), (W, y1, z1), (W, y0, z0), (-W, y0, z0),
               "b7b4ab" if y0 > 9 else ROOF)


def roof(m):
    # Rear parapet and three rows of low equipment near the ridge.
    m.box(0, BACK+.18, DECK, 2*W, .36, .82, SIDE, top=TRIM, bottom=False)
    m.box(.35, 5.0, DECK, 3.9, 3.4, 3.35, brick("a99684"), top="bdb9af", bottom=False)
    for x, wide in ((-7.1, 5.2), (7.0, 5.4)):
        m.box(x, 4.95, DECK, wide, 1.9, 1.55, GREY, top="7f8c90", bottom=False)
        if m.detail:
            m.box(x, 4.95, DECK+1.55, wide+.16, 2.06, .12, "c5c8c4")
            for k in range(3):
                u = x + wide*(k-1)/3
                m.column(u, 4.95, DECK+1.67, .58, .16, FRAME, 10, cap="39464a")
    if m.detail:
        m.box(.35, 5.0, DECK+3.35, 4.1, 3.6, .16, TRIM)
        south = m.wall((-1.6, 3.3), (2.3, 3.3))
        south.panel(1.1, DECK+.1, .95, 2.05, FRAME, .05)
        m.beam((-8.5, 5.9, DECK+.3), (-8.5, 9.4, DECK+.3), .15, GREY, 5)
        for x, y in ((-10.4, .6), (-4.2, -.4), (4.6, .5), (9.9, 1.4)):
            m.column(x, y, DECK, .17, .75, GREY, 7)
            m.column(x, y, DECK+.75, .28, .13, FRAME, 7)
        for x in (-5.2, 5.4):
            m.box(x, .8, DECK, 1.5, 1.1, .5, GREY, bottom=False)


def rear(m):
    """A one-storey dining extension fills the remainder of the lot."""
    y0 = -15.05
    ring = [(-W, y0), (W, y0), (W, BACK), (-W, BACK)]
    m.prism(ring, -.8, 4.0, SIDE, cap="8f918d")
    m.box(0, y0+.15, 4.0, 2*W, .3, .55, SIDE, top=TRIM, bottom=False)
    m.box(-.6, -6.0, 4.0, 2.2, 3.2, 1.6, GREY, top="7f8c90", bottom=False)
    m.box(-10.8, -4.5, 4.0, 1.0, 2.6, 7.6, GREY, bottom=False)
    w = m.wall((-W, BACK), (W, BACK))
    for j in range(5):
        z = 4.95 + 3.35*j
        for i in range(BAYS):
            s = STEP*(i+.5)
            if i == 0 and j < 2:
                continue
            tint = window(ROOM[(i+j) % 3]) if (j, i) in REAR_LIT else glass(DARK[(i+j) % 3])
            w.panel(s, z, 2.7, 2.0, tint, .05)
            if m.detail:
                w.panel(s, z, .1, 2.0, FRAME, .09)
                w.panel(s, z+1, 2.7, .09, FRAME, .1)
                w.panel(s, z-.16, 2.95, .16, TRIM, .08)


def build(m):
    # The front face, exposed side walls and rear wall have separate finishes.
    ring = [(-W, BACK), (W, BACK), (W, FRONT), (-W, FRONT)]
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, -.8, w.length, CORNICE+.8, STONE if i == 2 else SIDE, 0)
    back = m.wall(ring[0], ring[1])
    back.panel(back.length/2, CORNICE, back.length, DECK-CORNICE, SIDE, 0)
    m.box(0, 13.68, CORNICE-.02, 2*W, .56, .04, TRIM, bottom=False)
    street(m)
    shops(m)
    attic(m)
    roof(m)
    rear(m)
