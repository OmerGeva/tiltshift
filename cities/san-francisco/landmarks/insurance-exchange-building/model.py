"""Insurance Exchange Building, 433 California Street. Local metres.

+Y faces California Street and -X faces Leidesdorff Street after rotation.
Roof levels and plan breaks come from the survey. Facade rhythm is drawn by eye.
"""
from art import ashlar, glass, metal, warm, window

PLACE = dict(name="Insurance Exchange Building", at=[-122.4016894, 37.7927174],
             angle=9.13, group="building", order=80, detail=50,
             view=[0, 0, 24, 18.6, 42, 128],
             replace=[[(-17.0, -21.8), (3.9, -22.2), (4.0, -19.2), (13.8, -19.3),
                       (13.9, -9.4), (16.6, -9.4), (17.3, -5.6), (17.0, 20.1),
                       (-16.9, 20.1), (-15.6, 14.6), (-15.2, -16.2)]])

W, E, N, S = -15.5, 17.1, 18.7, -20.6      # wall planes
WING, COURT, BLOCK = 2.5, -2.2, 8.9         # rear light court
BODY = [(W, S), (WING, S), (WING, COURT), (BLOCK, COURT), (BLOCK, -9.6),
        (16.6, -9.6), (16.6, -6), (E, -6), (E, N), (W, N)]
INNER = [(W+1, S+1), (WING-1, S+1), (WING-1, COURT+1), (BLOCK+1, COURT+1), (BLOCK+1, -8.6),
         (15.6, -8.6), (15.6, -5), (E-1, -5), (E-1, N-1), (W+1, N-1)]
ROOF, PARAPET, HOUSE = 46.7, 49.2, 52.1
BASE, ORDER, ATTIC, SHAFT = 6.2, 15.4, 17.1, 21.4   # storey groups
FLOOR = 3.44
DARK = [glass("3d4a53"), glass("46545c"), glass("4f5b60")]


def pane(face, floor, bay):
    """About one room in six is occupied, identically at both scales."""
    k = (face*97 + floor*57 + bay*31 + floor*bay*13 + face*floor*7) % 41
    if k in (3, 11, 19, 28):
        return window("596870")
    if k in (7, 33):
        return warm("6d6a60")
    return DARK[k % 3]


def build(m):
    stone, smooth = ashlar("d8cebb"), "dacfbc"
    trim, shade = "e0d7c6", "c3b8a4"
    copper, soffit = metal("a99f8f"), metal("6f7a78")
    deck, white = "c3b29b", "dedbd2"
    iron = metal("b3a995")

    # Colonnade wall sits back between solid corners. Everything above overhangs it.
    back = .75
    low = [(W, S)] + BODY[1:-2] + [(E, N), (W, N)]
    m.sides(low, -1.5, low, BASE, smooth)
    niche = [(W+back, S)] + BODY[1:-2] + [(E, N-back), (W+back, N-back)]
    m.sides(niche, BASE, niche, ORDER, smooth)
    m.cap(low, BASE, trim)
    m.sides(BODY, ORDER, BODY, PARAPET, stone)
    m.cap(BODY[::-1], ORDER, shade)
    m.cap(BODY, PARAPET, trim, [INNER[::-1]])
    m.sides(INNER[::-1], ROOF, INNER[::-1], PARAPET, smooth)
    m.cap(INNER, ROOF, deck)

    front, west = m.wall((E, N), (W, N)), m.wall((W, N), (W, S))
    fronts = ((0, front, 9, 2.9), (1, west, 11, 2.7))
    for f, wall, count, pier in fronts:
        L = wall.length
        step = (L-2*pier)/count
        for s in (pier/2, L-pier/2):
            wide = pier if f == 0 else pier-back
            at = s if f == 0 else (s+back/2 if s < L/2 else s-back/2)
            wall.box(at, BASE, wide, back, ORDER-BASE, smooth, -back/2)
            if m.detail:
                for d in (-.62, .62):
                    wall.box(at+d, BASE+.05, .96, .16, .5, trim, .06)
                    wall.box(at+d, BASE+.55, .8, .1, 7.45, trim, .04)
                    wall.box(at+d, 14.2, .98, .24, 1.15, shade, .08)
        for i in range(count):
            s = pier+step*(i+.5)
            # Street level: shopfronts on California, broad dark bays on Leidesdorff.
            if f == 0 and i == 2:
                wall.panel(s, 0, 1.9, 4.6, metal("9a7443"), .06)
                wall.panel(s, .1, 1.35, 3.3, warm("a88654"), .1)
            else:
                wall.panel(s, .95, 1.95, 3.7, pane(f+6, 0, i), .06)
            # Two storeys behind the giant order, with a carved belt between.
            wall.panel(s, 6.95, 1.75, 4.0, pane(f, 1, i), .06-back)
            wall.panel(s, 12.2, 1.75, 2.75, pane(f, 2, i), .06-back)
            wall.box(s, 11.05, step-.9, .3, 1.05, trim, .1-back)
            # Attic windows alternate with raised panels.
            wall.panel(s, 17.6, 1.65, 2.35, pane(f, 3, i), .06)
            for k in range(7):
                z = SHAFT+.75+k*FLOOR
                wall.panel(s, z, 1.6, 2.2, pane(f, 4+k, i), .06)
                if m.detail:
                    wall.box(s, z-.16, 1.85, .22, .16, trim, .09)
                    wall.panel(s, z+1.07, 1.6, .08, "4c4a45", .09)
            if m.detail:
                wall.box(s, 11.95, step-.75, .4, .16, trim, .14-back)
                for z, h in ((6.95, 4.0), (12.2, 2.75)):
                    wall.panel(s, z+h*.6, 1.75, .09, "4c4a45", .09-back)
                for d in (-.96, .96):
                    wall.box(s+d, 17.45, .2, .12, 2.6, trim, .06)
        for i in range(count+1):
            s = pier+step*i
            if 0 < i < count:
                if f == 0:
                    x, y = wall.xy(s, -.33)
                    m.column(x, y, BASE+.45, .55, 7.65, trim, 14 if m.detail else 8, .47, False)
                    m.column(x, y, 14.1, .47, 1.2, shade, 14 if m.detail else 8, .72, False)
                    if m.detail:
                        m.box(x, y, BASE, 1.3, .7, .22, trim)
                        m.column(x, y, BASE+.22, .66, .23, trim, 14, .6)
                        m.column(x, y, 14.05, .54, .14, trim, 14)
                        wall.box(s, 15.2, 1.35, .95, .2, trim, -.3)
                        for a in (-.42, 0, .42):
                            wall.box(s+a, 14.45, .2, .18, .5, trim, .24)
                else:
                    wall.box(s, BASE, .95, back-.1, ORDER-BASE, trim, -back/2)
                    if m.detail:
                        wall.box(s, 14.2, 1.15, .3, 1.15, shade, -.02)
                        wall.box(s, BASE, 1.15, .24, .45, trim, -.02)
            if m.detail and 0 < i < count:
                wall.box(s, 17.75, .8, .1, 2.05, trim, .05)
        if m.detail:
            # Channelled base, granite plinth, dentils below the attic cornice.
            for z in (1.75, 2.55, 3.35, 4.15):
                for i in range(count+1):
                    s = pier+step*i
                    a = 0 if i == 0 else s-step/2+1.02
                    b = L if i == count else s+step/2-1.02
                    wall.panel((a+b)/2, z, b-a, .07, shade, .035)
            for i in range(count+1):
                s = pier+step*i
                a = 0 if i == 0 else s-step/2+1.02
                b = L if i == count else s+step/2-1.02
                wall.box((a+b)/2, -1.4, b-a, .16, 2.4, "75635d", .05)
            for i in range(round(L/.75)):
                wall.box((i+.5)*L/round(L/.75), 20.45, .32, .2, .28, trim, .12)

    # Belt courses turn both street corners. The front owns the shared corner.
    def course(z, h, out, tint):
        front.box(front.length/2+out/2, z, front.length+out, out+.1, h, tint, out/2-.05)
        west.box(west.length/2, z, west.length, out+.1, h, tint, out/2-.05)
    course(5.35, .25, .16, trim)
    course(5.6, .6, .3, trim)
    course(ORDER, .8, .14, trim)
    course(16.25, .4, .36, trim)
    course(16.65, .45, .72, trim)
    course(20.75, .3, .4, trim)
    course(21.05, .4, .8, trim)

    # Deep crown on California, returning only a short way along Leidesdorff.
    # The rear carries the same crown, leaving a plain parapet between them.
    def crown(x0, x1, y0, y1, z, h, tint):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint)
    for y0, y1, right in ((14.4, N, E), (S, -16.4, WING)):
        up = y1 == N
        def ledge(out, z, h, tint):
            crown(W-out, right+(0 if up else out), y0 if up else y0-out,
                  y1+out if up else y1, z, h, tint)
        def shelf(out, z, h, tint):
            # Hollow at the roof: a street strip and a short west return.
            a, b = (N-1.6, N+out) if up else (S-out, S+1.6)
            crown(W-out, right+(0 if up else out), a, b, z, h, tint)
            c, d = (y0, N-1.6) if up else (S+1.6, y1)
            crown(W-out, W+1.05, c, d, z, h, tint)
        shelf(.22, 45.75, .35, trim)
        shelf(.42, 46.45, .3, trim)
        shelf(1.3, 47.75, .45, soffit)
        shelf(1.45, 48.2, .6, copper)
        shelf(1.6, 48.8, .52, copper)
        if m.detail:
            y, d = (N, 1) if up else (S, -1)
            n = round((right-W)/1.18)
            for i in range(n):
                x = W+(i+.5)*(right-W)/n
                m.box(x, y+d*.6, 46.95, .42, 1.2, .8, soffit)
            n = round((right-W)/.56)
            for i in range(n):
                m.box(W+(i+.5)*(right-W)/n, y+d*.28, 46.1, .28, .3, .35, trim)
            for i in range(4):
                m.box(W-.6, y0+.5+i*1.1, 46.95, 1.2, .42, .8, soffit)
            for i in range(7):
                m.box(W-.28, y0+.3+i*.58, 46.1, .3, .28, .35, trim)

    # Rear and court windows. Lower rear rooms are hidden by the block behind.
    rear = ((2, (W, S), (WING, S), 5, 6), (3, (WING, S), (WING, COURT), 5, 2),
            (4, (WING, COURT), (BLOCK, COURT), 2, 2), (5, (BLOCK, COURT), (BLOCK, -9.6), 2, 2),
            (6, (BLOCK, -9.6), (16.6, -9.6), 2, 2))
    for f, a, b, count, first in rear:
        wall = m.wall(a, b)
        for k in range(first-3, 7):
            for i in range(count):
                s = wall.length*(i+.5)/count
                z = SHAFT+.75+k*FLOOR
                wall.panel(s, z, 1.45, 2.1, pane(f, 4+k, i), .06)

    # Low annex floors in the light court.
    m.box(5.7, -10.75, -1.5, 6.4, 17.1, 12.8, smooth, top=deck, bottom=False)
    m.box(11.4, -12.15, -1.5, 5, 5.1, 16.1, smooth, top=white, bottom=False)
    m.box(11.4, -17, -1.5, 5, 4.6, 13.4, smooth, top=white, bottom=False)

    # Raised eleventh-storey roof, side bays and stepped roof enclosures.
    house = [(-7, COURT+.1), (BLOCK+.1, COURT+.1), (BLOCK+.1, -6.9), (16.5, -6.9),
             (16.5, -5.9), (E-.1, -5.9), (E-.1, 7), (10.5, 7), (10.5, 13.5), (-7, 13.5)]
    m.prism(house, ROOF, HOUSE, smooth, deck)
    m.box(13.75, 10.25, ROOF, 6.5, 6.5, 3.6, smooth, top=deck, bottom=False)
    m.box(12.75, -8.2, ROOF, 7.5, 2.6, 3.7, smooth, top=deck, bottom=False)
    m.box(-11, 9.25, ROOF, 5, 3.5, 4.5, white, top="a5a49e", bottom=False)
    m.box(-9.7, 2, ROOF, 2.6, 8, 4.6, white, bottom=False)
    m.box(-7.5, -3.25, ROOF, 9, 2.5, 4.6, white, bottom=False)
    for x in (-4.25, .55, 5.5):
        m.box(x, 9.5, HOUSE, 3.2, 2.8, .75, "aaa79f", top=glass("87918f"), bottom=False)
    if m.detail:
        m.box(4.4, -1.8, HOUSE, 8.8, .45, .7, trim, bottom=False)
        m.box(9.5, -4.4, HOUSE, .45, 4.8, .7, trim, bottom=False)
        m.box(-7.3, -6.1, ROOF, 1.3, 1.7, .9, metal("b7b5ad"), bottom=False)
        m.box(-.4, -9.6, ROOF, 2, 1.8, 1.4, metal("c4c2ba"), bottom=False)
        for x in (-12.5, -8, 0, 4.3, 9.5):
            m.box(x, 16.5, ROOF, .7, .7, 2.0, metal("d5d2ca"), bottom=False)
        for y in (-18.3, -13.8, -8.5):
            m.box(-13.6, y, ROOF, .7, .7, 1.4, metal("d5d2ca"), bottom=False)

    # Leidesdorff awning, left blank, and the exterior fire escape.
    m.box(W-.9, 5.2, 4.0, 1.8, 6.4, 1.5, "263b63")
    for k in range(8):
        z = 17.3 if k == 0 else SHAFT+.55+(k-1)*FLOOR
        m.box(W-.72, 6.6, z, 1.25, 5.8, .12, iron)
        if m.detail:
            for h in (.5, 1.0):
                m.rail([(W-.1, 9.5, z+h), (W-1.32, 9.5, z+h), (W-1.32, 3.7, z+h),
                        (W-.1, 3.7, z+h)], .035, iron, 3)
            for y in (9.5, 7.6, 5.6, 3.7):
                m.beam((W-1.32, y, z), (W-1.32, y, z+1), .035, iron, 3)
        if k < 7:
            top = SHAFT+.55+k*FLOOR
            a, b = (4.4, 8.6) if k % 2 else (8.6, 4.4)
            for x in ((W-.45, W-1.05) if m.detail else (W-.75,)):
                m.beam((x, a, z+.1), (x, b, top), .07, iron, 4)
            if m.detail:
                for i in range(1, 9):
                    t = i/9
                    m.box(W-.75, a+(b-a)*t, z+(top-z)*t, .6, .25, .05, iron)
    m.light(5.4, N+1.2, 3.8, 5, "ffc98d")
