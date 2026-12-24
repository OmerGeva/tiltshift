"""555TEN — staggered blue glass plates above a silver school podium."""
from random import Random
from art import glass, metal, warm, water, clear_glass

PLACE = dict(name="555TEN", at=[-73.9964987, 40.7587587], angle=-29.42,
             group="tower", detail=90, view=[0, 3, 94, 17.28, 54, 72],
             anchor=[0, 4, 186], replace=[[0, 4, 14, 18]])

BASE = [(-16.85, -26.5), (13.25, -26.5), (13.25, 34.45),
        (-7.85, 34.45), (-7.85, 9.4), (-16.85, 9.4)]
SHAFT = [(-14, -21), (9, -21), (9, 3), (13.25, 3),
         (13.25, 30), (-9.5, 30), (-9.5, 3), (-14, 3)]
SILVER = metal("bbcbd1")
INK = metal("324c60")
DECK = metal("acaaa1")


def glazing(m, ring, low, high, floors, school=False):
    rng = Random(555 + floors)
    dy = (high-low)/floors
    for wall in m.walls(ring):
        span = wall.length
        count = round(span / (3.6 if school else 3.05))
        bay = span/count
        for level in range(floors):
            z = low+level*dy
            wall.panel(span/2, z, span, .33 if school else .21,
                       SILVER if school else metal("456581"), .045)
            for i in range(count):
                value = rng.random()
                if value < (.08 if school else .20):
                    paint = warm("7895a9" if value < .13 else "65849e")
                elif m.detail and value > .73:
                    paint = glass("92afc1" if school else "537796")
                else:
                    continue
                wall.panel((i+.5)*bay, z+.52, bay-.32, dy-.86, paint, .07)
        for i in range(count+1):
            x = min(span-.1, max(.1, i*bay))
            wall.panel(x, low, .18 if school else .12, high-low,
                       SILVER if school else INK, .11)
            if m.detail and i < count:
                wall.panel(x+bay*.54, low, .075, high-low, INK, .1)
                if i % 3 == 1:
                    wall.panel(x+.16, low, .095, high-low, SILVER, .13)


def build(m):
    m.prism(BASE, -.6, 6, glass("304b5e"), cap=False)
    for w in m.walls(BASE):
        n = round(w.length/4)
        for i in range(n):
            s = (i+.5)*w.length/n
            if i % 4 != 1:
                w.panel(s, .45, w.length/n-.48, 3.8, warm("536571"), .08)
            if m.detail:
                w.box(s-w.length/n/2+.16, 0, .32, .3, 5, SILVER)
        w.panel(w.length/2, 4.85, w.length, 1.12, SILVER, .12)
    m.box(14.6, 14, 4.3, 3.3, 10, .42, INK, top=SILVER)
    m.box(14.7, 14, 4.18, 3, 9.7, .12, warm("bd996d"))
    m.box(2, 35.25, 4, 7, 2, .32, SILVER)
    m.prism(BASE, 6, 33, glass("799aaf"), cap=False)
    glazing(m, BASE, 6, 33, 6, True)
    m.prism(BASE, 33, 37, INK, cap=DECK)
    for w in m.walls(BASE):
        w.panel(w.length/2, 36.45, w.length, .55, SILVER, .08)
        w.row(round(w.length/4), 33, 3.5, .44, SILVER, out=.1)
        if m.detail:
            for i in range(8):
                w.panel(w.length/2, 33.2+i*.4, w.length, .1, metal("658091"))
    # Set back the lounge to leave an open colonnade below the apartments.
    m.box(1, 4, 37, 16, 44, 5, glass("29475c"))
    for x, ys in [(-12, [-19, -11, -3, 2]), (7, [-19, -11, -3]),
                  (11, [5, 13, 21, 28]), (-6, [28])]:
        for y in ys:
            m.box(x, y, 37, .85, .85, 5, SILVER)
    m.prism(SHAFT, 42, 178.5, glass("6288a8"), cap=DECK, bottom=True)
    glazing(m, SHAFT, 42, 178.5, 42)
    # The higher northern screen leaves a pool terrace at the other end.
    crown = [(-9.5, -6), (9, -6), (9, 3), (13.25, 3), (13.25, 30), (-9.5, 30)]
    m.prism(crown, 178.5, 185.62, glass("537897"), cap=metal("81939d"))
    for w in m.walls(crown):
        w.row(round(w.length/1.6), 178.5, 7.12, .16, INK, out=.08)
        w.panel(w.length/2, 185.3, w.length, .32, SILVER, .11)
    m.box(1, 13, 185.62, 12, 21, .22, INK)
    m.box(-4, -14, 178.5, 14, 6, .32, SILVER, top=water("49bad0"))
    rail = [(-9.5, 3), (-14, 3), (-14, -21), (9, -21), (9, -6)]
    for a, b in zip(rail, rail[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, 178.5, w.length, 1.55, clear_glass("9dc6d8"))
    if m.detail:
        for y in (6, 13, 20):
            for x in (-2, 4):
                m.box(x, y, 185.84, 4, 5, .55, SILVER)
                m.column(x, y, 186.39, 1.55, .15, INK, 12)
        for x in range(-10, 5, 2):
            m.box(x, -19, 178.5, .92, 2.1, .42, metal("ede1c7"))
