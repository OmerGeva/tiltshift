"""A blue glass pinwheel with stone shafts and folded pinnacles over Times Square."""
from art import curtain, display, glass, metal, warm
from architecture import arcade, marquee

PLACE = dict(name="One Astor Plaza", at=[-73.9864193, 40.75792649], angle=-28.683,
             group="tower", order=89, detail=84, view=[-17, 0, 120.4, 16.94, 53.0, -45],
             anchor=[-18, 0, 229], replace=[[3.34, -0.13, 9, 9]])

ROOF, WING, TIP, FOLD = 213.3, 200.4, 227, 221
# One quarter per side, counterclockwise from the south. The stone shaft runs
# from its outer edge q to the body p. The glass runs from p to g and folds out
# to f. b and c are the feet of the pinnacle's sloping back, on the roof deck.
SIDES = [dict(q=(-33.2, -28.3), p=(-31.2, -24.1), g=(-5.0, -24.1), f=(-3.6, -26.5),
              b=(-33.2, -12.7), c=(-23.1, -12.7), i=(-3.6, -18.5)),
         dict(q=(10.15, -14.8), p=(4.6, -10.7), g=(4.6, 11.2), f=(8.4, 15.1),
              b=(-5.45, -14.8), c=(-5.45, -4.7), i=(.4, 15.1)),
         dict(q=(-3.15, 28.9), p=(-6.1, 23.3), g=(-29.6, 23.3), f=(-33.4, 27.0),
              b=(-3.15, 13.3), c=(-13.3, 13.3), i=(-33.4, 19)),
         dict(q=(-46.9, 15.4), p=(-41.4, 12.5), g=(-41.4, -10.9), f=(-45.0, -14.6),
              b=(-31.3, 15.4), c=(-31.3, 5.3), i=(-37, -14.6))]
# Corner wings, with the number of exposed walls that follow the first point.
WINGS = [([(-3.6, -24.5), (3.75, -24.5), (3.75, -25.9), (8.85, -25.9), (8.85, -14.8),
           (-3.6, -14.8)], 4),
         ([(5.85, 15.1), (5.85, 22.5), (7.45, 22.5), (7.45, 27.9), (-3.15, 27.9),
           (-3.15, 15.1)], 4),
         ([(-33.4, 24.9), (-40.8, 24.9), (-40.8, 26.4), (-45.8, 26.4), (-45.8, 15.4),
           (-33.4, 15.4)], 4),
         ([(-42.9, -14.6), (-42.9, -22.2), (-44.5, -22.2), (-44.5, -27.0), (-33.2, -27.0),
           (-33.2, -14.6)], 4)]
WELL = [(3.5, 12.7), (-19.4, 12.7), (-19.4, -22.1), (-5.45, -22.1), (-5.45, -4.7), (3.5, -9.9)]
NORTH = [(4.6, -10.7), (10.2, -14.8), (10.9, -13.9), (10.9, 23.2), (33, 29), (39, 30.5),
         (-3.1, 30.5), (-3.1, 27.9), (7.45, 27.9), (7.45, 22.5), (5.85, 22.5), (5.85, 15.1),
         (8.4, 15.1), (4.6, 11.2)]
THEATRE = [(10.9, 23.2), (10.9, -13.9), (10.2, -14.8), (8.85, -14.8), (8.85, -25.9),
           (3.75, -25.9), (3.75, -24.5), (-3.6, -24.5), (-3.6, -26.5), (-5, -24.1), (-5, -30.5),
           (39, -30.5), (27.3, -26.9), (27.3, -10.2), (33, -10.2), (33, 29)]
TERRACE = [(33, 29), (33, -10.2), (27.3, -10.2), (27.3, -26.9), (39, -30.5), (40, -22.7),
           (41.1, -23), (41.1, 22.8), (40, 22.4), (39, 30.5)]
FRONT = [(41.1, -23), (46.9, -24.7), (46.9, 24.8), (41.1, 22.8)]

GLASS = curtain("41607d")
SPANDREL = "7592a8"
MULLION = metal("c9d0d1")
STONE = "c3baaa"
SHAFT = "bdb6a9"
DARK = "343b41"


def skin(w, z, top, bays, floor=3.74):
    """Tinted panes, a pale spandrel at each floor and thin bright mullions."""
    c, h = w.length/2, top-z
    w.panel(c, z, w.length, h, GLASS, 0)
    if not w.model.detail:
        return
    n = round(h/floor)
    for j in range(1, n):
        w.panel(c, z+h*j/n-.42, w.length, .84, SPANDREL, .06)
    for j in range(bays+1):
        w.panel(.1+(w.length-.2)*j/bays, z, .2, h, MULLION, .13)


def plant_floor(w, z, top):
    """The deep louvred storey, carried on square stone piers in four bays."""
    d, n = -2.4, w.length
    w.panel(n/2, z, n, top-z, DARK, d)
    m = w.model
    m.quad(w.pt(0, z), w.pt(n, z), w.pt(n, z, d), w.pt(0, z, d), SHAFT)
    m.quad(w.pt(0, top, d), w.pt(n, top, d), w.pt(n, top), w.pt(0, top), SHAFT)
    for j in range(5):
        w.box(.6+(n-1.2)*j/4, z, 1.2, 2.3, top-z, SHAFT, -1.2, top=False)


def tower(m):
    for s in SIDES:
        q, p, g, f, b, c, i = (s[k] for k in "qpgfbci")
        shaft, face, fold = m.wall(q, p), m.wall(p, g), m.wall(g, f)
        shaft.panel(shaft.length/2, -3.4, shaft.length, ROOF+3.4, SHAFT, 0)
        face.panel(face.length/2, -3.4, face.length, 4, DARK, 0)
        skin(face, .6, 43.4, 12)
        plant_floor(face, 43.4, 49.2)
        skin(face, 49.2, 206.4, 12)
        face.panel(face.length/2, 206.4, face.length, ROOF-206.4, SHAFT, 0)
        skin(fold, -3.4, ROOF, 2)
        # Full-height stone returns close the reveals beside the corner wings.
        for a, z in ((b, q), (f, i)):
            w = m.wall(a, z)
            w.panel(w.length/2, -3.4, w.length, ROOF+3.4, SHAFT, 0)
        top = (*q, TIP)
        v = {k: (*s[k], ROOF) for k in "qpgfbci"}
        for a, z in ("qp", "pc", "cb", "bq"):
            m.tri(v[a], v[z], top, SHAFT)
        top = (*f, FOLD)
        m.tri(v["g"], v["f"], top, GLASS)
        m.tri(v["f"], v["i"], top, SHAFT)
        m.tri(v["i"], v["g"], top, SHAFT)
    # The survey's inner corners close the deck between adjoining quarters.
    deck = []
    for s, corner in zip(SIDES, [(-3.6, -14.8), (-3.15, 15.1), (-33.4, 15.4), (-33.2, -14.6)]):
        deck += [s[k] for k in "qpgf"]+[corner]
        a = m.wall(s["i"], corner)
        if a.length > .2:
            a.panel(a.length/2, WING-1, a.length, ROOF-WING+1, SHAFT, 0)
    m.cap(deck, ROOF, "a5a196", [WELL])
    for ring, count in WINGS:
        for w in m.walls(ring)[:count]:
            skin(w, -3.4, WING, max(1, round(w.length/2.5)))
        m.cap(ring, WING, "c3c4be")


def roof(m):
    """Cooling cells sit down inside the open east half of the crown."""
    m.sides(WELL[::-1], 199.2, WELL[::-1], ROOF, "8f908b")
    m.cap(WELL, 199.2, "62686a")
    m.box(-14.5, -4.7, 199.2, 8.6, 33.6, 9.8, "aaa494", bottom=False)
    for y in (8.0, -.4, -8.8, -17.2):
        m.column(-14.5, y, 209, 3.5, 1.2, "c4bfae", 16 if m.detail else 8, cap=DARK)
        if m.detail:
            m.column(-14.5, y, 210.2, .8, .3, "d5d3c9", 8)
            for j in range(3):
                m.box(-14.5, y, 210.24, 6.6, .3, .12, "8d9493", 1.047*j, bottom=False)
    m.box(-2.8, 8.2, 199.2, 9, 5.2, 8.6, "b8b8b0", bottom=False)
    if m.detail:
        for x in (-5, -.6):
            m.column(x, 8.2, 207.8, 1.8, .7, "d0d0c8", 12, cap=DARK)
        for y in (-3, 0, 3):
            m.box(-3.4, y, 210.6, 13.6, .32, .4, "9a9d99")
        # Hatches and a slim mast on the west deck, placed by eye.
        for x, y in ((-26.5, 7), (-32, -5), (-29, -5)):
            m.box(x, y, ROOF, 2.2, 3.8, .7, "c9c5b8", top=DARK, bottom=False)
    m.beam((-21, 9, ROOF), (-21, 9, 233), .28, "a9afb0", 4, .1)


def podium(m):
    for ring, top, cap in ((NORTH, 39.6, "a9a79d"), (THEATRE, 35.6, "99968c"),
                           (TERRACE, 30.5, "aaa79c")):
        m.prism(ring, -3.4, top, STONE, cap)
    m.box(7.9, 2.8, 39.6, 3.8, 15, .22, "71895a", bottom=False)
    m.box(22, -4.4, 35.6, 17, 7.6, .22, "71895a", bottom=False)
    m.box(22, 14, 35.6, 17, 11, .22, "938467", bottom=False)
    if m.detail:
        for x, y, w, d, h, tint in ((14.5, 3.8, 3.6, 8.2, 2.6, "d8cfae"),
                                    (22.5, 4.2, 7, 3.6, 2.2, "8f9797"),
                                    (15, -21, 6.6, 3, 2.1, "9ba2a2")):
            m.box(x, y, 35.6, w, d, h, tint, bottom=False)
        for y in (-12, -4, 4, 12):
            m.box(37, y, 30.5, 2.6, 5.4, .35, "7d837d", bottom=False)
    # The Broadway lobby is a separate dark glass box, four tall rows high.
    m.prism(FRONT, 6.8, 26.9, glass("3a4d5b"), "8c8f8b")
    arcade(m, FRONT, 6.8, "4b4a48", warm("7a634b"), bay=6.2, sides=[1])
    w = m.wall(*FRONT[1:3])
    step, row = w.length/16, 5.0
    # Lit rooms are single panes. The blank banner covers seven upper bays.
    for j, k in ((0, 2), (1, 2), (2, 3), (3, 1), (5, 1), (6, 1), (9, 1), (12, 1),
                 (13, 2), (14, 3), (15, 2)):
        w.panel(step*(j+.5), 6.95+row*k, step-.3, row-.35, warm("725d49"), .05)
    w.panel(step*8, 17.1, step*7-.3, 9.3, display("b98a3c"), .06)
    w.panel(step*7.5, 7.0, step*6-.3, 4.6, display("7f97a6"), .06)
    for j in range(17):
        if m.detail or j in (0, 16):
            w.box(.12+(w.length-.24)*j/16, 6.8, .24, .3, 20.1, MULLION, .15)
    if m.detail:
        for k in range(5):
            w.panel(w.length/2, 6.65+row*k, w.length, .3, "2c3236", .1)
    # Canted screens close both street corners. Color fields are invented.
    for ring in ([(46.9, 24.8), (39, 30.5), (40, 22.4)], [(39, -30.5), (46.9, -24.7), (40, -22.7)]):
        m.prism(ring, 11.2, 27.2, DARK, "6e7475", bottom=True)
        screen = m.wall(*ring[:2])
        for k, tint in enumerate(("4d5a9e", "b35e81", "ee915c")):
            screen.panel(screen.length/2, 11.7+5*k, screen.length-.6, 5, display(tint), .08)
    for s in (6.6, w.length-6.6):
        w.box(s, 7.6, 13, .7, 2.5, DARK, .55)
        w.panel(s, 7.8, 12.6, 2.1, display("7568a8"), .94)


def street(m):
    """Theatre doors, the through-block arcade and the alley shopfronts."""
    for wall, s, top in ((m.wall((39, 30.5), (-3.1, 30.5)), 34, 39.6),
                         (m.wall((-5, -30.5), (39, -30.5)), 9, 35.6)):
        if m.detail:
            for j in range(1, 8):
                wall.panel(wall.length/2, 7.2+4*j, wall.length, .13, "a0978a", .05)
            for j in range(1, 7):
                wall.panel(wall.length*j/7, 7.2, .13, top-7.2, "a0978a", .06)
        wall.panel(s, .2, 12, 4.8, glass("333a3e"), .06)
        for j in (0, 2, 3):
            wall.panel(s-4.5+3*j, .3, 2.4, 3.8, warm("7a634b"), .1)
        marquee(wall, s, 5, 13, 2.6, 1.5, "3b3d40", metal("c6b98f"), bulbs=5)
    for k in (0, 2, 3):
        w = m.wall(SIDES[k]["p"], SIDES[k]["g"])
        w.panel(w.length/2, .2, w.length-.4, 7, DARK, .16)
        for j in range(6):
            tint = warm("75604a") if (j+k) % 3 else glass("455761")
            w.panel(w.length*(j+.5)/6, .3, w.length/6-.7, 5.6, tint, .2)
        w.box(w.length/2, 7, w.length, .9, .5, SHAFT, .45)


def build(m):
    tower(m)
    roof(m)
    podium(m)
    street(m)
