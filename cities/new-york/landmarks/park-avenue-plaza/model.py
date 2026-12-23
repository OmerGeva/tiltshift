"""Park Avenue Plaza. Local north follows Park Avenue towards 53rd."""
from art import curtain, glass, metal, rectangle, silvered, warm

PLACE = dict(name="Park Avenue Plaza", at=[-73.97367234, 40.75913434],
             angle=-29.1, group="tower", detail=84, replace=[[0, 0, 12, 12]],
             view=[4, -4, 100, 17.23, 49, -49])

# Survey facets in street coordinates. Each V terminates on a podium terrace.
SHAFT = [(-14.7, -34.5), (-2.5, -34.5), (0, -32), (2.5, -34.5),
         (9.3, -34.5), (30.8, -13), (30.8, -6.6), (28, -3.8),
         (30.8, -1), (30.8, 5.1), (9.3, 26.6), (2.5, 26.6),
         (0, 24.1), (-2.5, 26.6), (-14.7, 26.6)]
BASE = [SHAFT[0], (30.8, -34.5), (30.8, 26.6), (-39.6, 26.6),
        (-39.6, -3.8), (-14.7, -3.8)]
SILL = metal("8ea8a6")
SLATE = "526369"


def entrance(m, y, sign):
    x = 6
    m.box(x, y + sign*1.25, 4.4, 11, 2.9, .24, SILL)
    for dx in (-3.4, 0, 3.4):
        m.column(x+dx, y, .05, 1.42, 3.35, silvered("365652"), 12, cap=SILL)
        if m.detail:
            m.column(x+dx, y, 3.4, 1.49, .23, SILL, 12)
            for u in (-.8, .8):
                m.box(x+dx+u, y+sign*1.18, .1, .1, .12, 3.25, SILL)
    for dx in (-5.2, 5.2):
        m.box(x+dx, y+sign*.24, 0, .28, .45, 9.5, SILL)
    m.light(x, y+sign*1.9, 3.9, 7, "ffddad")


def podium(m):
    m.prism(BASE, 0, 9.5, silvered("436762"), cap=False)
    m.prism(BASE, 9.5, 27, glass("315558"), cap=False)
    m.prism(BASE, 27, 30.7, "263f44", cap=False)
    for i, w in enumerate(m.walls(BASE)):
        n = round(w.length/2.1)
        step = w.length/n
        for j in range(n):
            if i < 3 and (j+2*i) % 5 in (1, 2):
                w.panel((j+.5)*step, .55, step-.28, 7.95, warm("68847a"), .1)
            if m.detail:
                w.panel(j*step+.1, 0, .15, 30.7, SILL, .19)
        for z in (4.4, 9.3, 26.8, 30.45):
            w.panel(w.length/2, z, w.length, .2, SILL, .14)
        if m.detail:
            for j in range(1, 5):
                w.panel(w.length/2, 9.5+3.5*j, w.length, .35, SLATE, .08)
            for j in range(8):
                w.panel(w.length/2, 27.2+j*.4, w.length, .11, "698083", .09)
    for k, corner in [(1, 2), (4, None), (6, 7), (9, None), (11, 12)]:
        tip = SHAFT[corner] if corner else BASE[1 if k == 4 else 2]
        end = SHAFT[k+2 if corner else k+1]
        m.cap([SHAFT[k], end, tip] if corner else [SHAFT[k], tip, end], 30.7, "889796")
    m.box(-27.15, 11.4, 30.7, 24.9, 30.4, 1.3, SLATE, top="899395", bottom=False)
    for x, y, w, d, h in [(-30.2, -2, 5.4, 3.6, 3), (-30.1, 9.6, 3.8, 11.8, 3.8),
                          (-24.2, 9.6, 4.7, 11.8, 2.8), (-27, 18, 10, 5, 2.8)]:
        m.box(x, y, 32, w, d, h, SLATE, top=SILL, bottom=False)
    entrance(m, -34.5, -1)
    entrance(m, 26.6, 1)


def roof(m):
    # Mechanical courts recessed into the crown.
    wells = [(-7.95, -3.8, 13.3, 25.8, 168.6), (19.3, -3.6, 5.2, 5.8, 170.2),
             (19.3, -10.75, 7.6, 2.9, 170.1), (19.3, 3.4, 7.6, 2.6, 170.1)]
    cuts = []
    for x, y, w, d, z in wells:
        ring = rectangle(x, y, w, d)
        cuts.append(ring)
        m.cap(ring, z, "344449")
        m.prism(ring[::-1], z, 174.7, SLATE, cap=False)
    m.cap(SHAFT, 174.7, "97a4a2", holes=cuts)
    m.box(2.85, -3.8, 174.7, 8.3, 9.2, 1.6, SLATE, top=SILL, bottom=False)
    m.box(10.4, -3.7, 174.7, 6.8, 14.8, 4.7, SLATE, top="bcc6c3", bottom=False)
    m.box(-11.55, -3.8, 168.6, .34, 25.7, 6.9, SILL, bottom=False)
    if m.detail:
        for j in range(4):
            y = -13.3+6.3*j
            m.box(-6.5, y, 168.6, 7.4, 5.6, 3.5, SLATE, top=SILL, bottom=False)
            m.column(-6.5, y, 172.1, 2.35, .45, "394849", 12)
            m.column(-6.5, y, 172.55, .62, .18, SILL, 8)
        for j in range(9):
            m.box(10.4, -3.7, 175+j*.45, 6.99, 14.99, .12, "859797", bottom=False)


def build(m):
    podium(m)
    m.prism(SHAFT, 30.7, 166.8, curtain("285957"), cap=False)
    m.prism(SHAFT, 166.8, 174.7, silvered("46736d"), cap=False)
    for w in m.walls(SHAFT):
        n = max(2, round(w.length/2.05))
        for j in range(n):
            if m.detail or j == 0:
                w.panel(.1+j*w.length/n, 30.7, .14, 144, SILL, .13)
        for z in (31, 166.7, 174.35):
            w.panel(w.length/2, z, w.length, .28, SILL, .08)
    roof(m)
