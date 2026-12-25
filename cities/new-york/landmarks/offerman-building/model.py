"""The Offerman Building. Two Romanesque street fronts, a glazed rotunda and a glass shop corner.

Axes are true east and north. Plans follow the municipal footprint, roof levels follow
the 2017 city lidar. Storey heights within each front are judged by eye.
"""
from math import cos, pi, sin, tau
from art import (along, ashlar, brick, clear_glass, curtain, glass, metal, pavers,
                 standing_seam, warm, window)

PLACE = dict(name="Offerman Building", at=[-73.98487, 40.69095], angle=0, group="civic",
             order=140, detail=92, view=[-1, -12, 12, 18.72, 40, 14],
             anchor=[-4, -34, 47], replace=[[-.8, 1.3, 5, 5]])

A, B = (-18.1, -30.2), (8.1, -43.3)                 # Fulton Street corners
C, D = (29.6, -22.7), (31.7, 31.7)                  # Duffield Street corners
BODY = [A, B, (15.1, -29.2), (15.5, -22.1), C, D, (20.3, 32.2), (20.2, 30.1),
        (3.6, 30.7), (2.3, -6), (-16, -5.4), (-16.9, -28.6)]
UPPER = [A, B, (15.1, -29.2), (15.5, -22.1), (5, -6.1), (2.3, -6), (-16, -5.4), (-16.9, -28.6)]
LOFT = [(15.5, -22.1), (25.6, -22.5), (27, 29.8), (6.3, 30.5), (5, -6.1)]
SHOPS = [(-31.4, -22.5), (-17.7, -29.2), (-16.9, -28.6), (-16, -5.4), (2.3, -6), (3.6, 30.7),
         (.7, 30.8), (.8, 33.7), (-5.5, 34), (-5.4, 37.6), (-28.8, 38.8)]
WING, ROOF, CROWN, SHOP = 31.8, 36.3, 42, 12.2

BUFF, STONE, CARVED = brick("bfae93"), ashlar("d3c4a8"), "a99679"
GREY, TRIM = brick("9b8e83"), "cdbfab"
RED, SASH = brick("9a7868"), "763c36"
DARK, POOL = glass("40525c"), glass("5a7780")
LIT = [window("b99f78"), window("a8987f"), warm("75695a")]
SILVER, SLATE = metal("c9cfcd"), metal("59666b")
GRAVEL, DECK, TILE = "c3beb2", pavers("8f8d89"), "e2ded2"


def pane(key, share=4):
    """A stable scatter of occupied rooms, the same at both scales."""
    n = (key*7919+(key//7)*104729+13) % 97
    return LIT[n % 3] if n % share == 0 else DARK


def sash(w, s, z, wide, high, tint, frame=SASH, cross=True):
    w.panel(s, z-.09, wide+.22, high+.2, frame, .055)
    w.panel(s, z, wide, high, tint, .1)
    if w.model.detail and cross:
        w.panel(s, z+high*.47, wide, .09, frame, .14)


def ring(w, s, z, r, wide, tint, out=.3, back=.03, n=9):
    """The projecting voussoirs of a round arch, springing at z."""
    m = w.model
    n = n if m.detail else 4
    def at(j, q, d):
        a = pi*j/n
        return w.pt(s+q*cos(a), z+q*sin(a), d)
    for j in range(n):
        m.quad(at(j, r, out), at(j, r+wide, out), at(j+1, r+wide, out), at(j+1, r, out), tint)
        if m.detail:
            m.quad(at(j, r+wide, out), at(j, r+wide, back), at(j+1, r+wide, back),
                   at(j+1, r+wide, out), tint)
            m.quad(at(j, r, back), at(j, r, out), at(j+1, r, out), at(j+1, r, back), CARVED)


def cluster(w, s, z, top, r=.3, count=3, tint=STONE, out=.18):
    """Engaged shafts bundled together, with a carved capital."""
    m = w.model
    if not m.detail:
        w.box(s, z, r*2*count, r*2, top-z, tint, out)
        return
    for j in range(count):
        m.column(*w.xy(s+(j-(count-1)/2)*r*1.85, out), z, r, top-z, tint, 7)
    w.box(s, top-.75, r*2*count+.16, r*2+.24, .75, CARVED, out)


def balustrade(w, a, b, z, high):
    m, c = w.model, (a+b)/2
    w.box(c, z, b-a, .42, .24, STONE)
    w.box(c, z+high-.22, b-a, .5, .22, STONE)
    if not m.detail:
        w.panel(c, z+.24, b-a, high-.46, CARVED, .02)
        return
    n = round((b-a)/.62)
    for j in range(n):
        m.box(*w.xy(a+(b-a)*(j+.5)/n), z+.24, .24, .24, high-.46, STONE, w.angle, False, False)


def belt(w, a, b, z, high, out=.3, teeth=0, tint=STONE):
    c = (a+b)/2
    w.box(c, z, b-a, out*2, high, tint)
    if teeth and w.model.detail:
        n = round((b-a)/teeth)
        for j in range(n):
            w.panel(a+(b-a)*(j+.5)/n, z-.42, teeth*.52, .42, CARVED, .13)


def fulton(m):
    w = m.wall(A, B)
    # The rebuilt shopfront. All sign panels stay blank.
    for k, (a, b) in enumerate(((.7, 9.7), (19.6, 28.6))):
        c = (a+b)/2
        w.panel(c, 0, b-a+.7, 8.2, ashlar("b9b4aa"), .06)
        for j in range(2):
            s = a+(b-a)*(j+.5)/2
            w.panel(s, .15, 3.7, 3.9, warm("6d7470") if (j+k) % 2 == 0 else POOL, .12)
            w.panel(s, 5, 3.7, 2.1, POOL, .12)
            if m.detail:
                w.box(s, 4.1, 3.9, .34, .5, SLATE, .16)
                for u in (-.93, 0, .93):
                    w.panel(s+u, 5, .07, 2.1, SLATE, .16)
                    w.panel(s+u, .15, .08, 3.9, SLATE, .16)
        belt(w, a-.4, b+.4, 7.95, .3, .22)
        # Paired show windows below the arcade.
        for j in range(2):
            s, r = a+(b-a)*(j+.5)/2, 1.78
            w.arch(s, 8.5, r*2, 4.35, POOL if (j+k) % 2 else warm("667872"), .09,
                   10 if m.detail else 5)
            ring(w, s, 8.5+4.35-r, r, .44, STONE)
            if m.detail:
                for u in (-.9, 0, .9):
                    w.panel(s+u, 8.5, .07, 3.9 if u == 0 else 3.4, SASH, .13)
                w.panel(s, 10.3, r*2, .07, SASH, .14)
        cluster(w, c, 8.3, 11.1, .24, 2)
        belt(w, a-.5, b+.5, 14, .38, .3, .7)
        # Four round-headed lights between squat columns.
        for j in range(4):
            s = a+(b-a)*(j+.5)/4
            tint = pane(300+k*10+j)
            w.arch(s, 14.75, 1.42, 3.1, SASH, .06, 7 if m.detail else 4)
            w.arch(s, 14.85, 1.2, 2.9, tint, .11, 7 if m.detail else 4)
            if m.detail:
                ring(w, s, 17.15, .72, .27, STONE, .2, n=6)
                w.panel(s, 16.2, 1.2, .08, SASH, .15)
        if m.detail:
            for j in range(5):
                x = a+(b-a)*j/4
                m.column(*w.xy(min(max(x, a+.2), b-.2), .1), 14.4, .27, 2.7, STONE, 7)
        belt(w, a-.5, b+.5, 18.8, .5, .36, .6)
        # Three storeys in each pair of tall arches, with bowed sills.
        for j in range(2):
            s, r = a+(b-a)*(j+.5)/2, 1.72
            for f, z in enumerate((19.7, 23.4)):
                for i, u in enumerate((-.83, .83)):
                    sash(w, s+u, z, 1.38, 2.65, pane(410+f*40+k*10+j*3+i))
                if m.detail:
                    m.column(*w.xy(s, .15), z-.1, .15, 2.85, STONE, 6)
                w.box(s, z+2.85, r*2, .62, .5, STONE)
                if m.detail:
                    w.box(s, z+2.95, r*1.15, .95, .3, STONE)
            w.arch(s, 27.2, r*2, 3.2, SASH, .06, 10 if m.detail else 5)
            w.arch(s, 27.35, r*2-.35, 2.9, pane(520+k*10+j, 3), .11, 10 if m.detail else 5)
            ring(w, s, 30.4-r, r, .52, STONE, .34)
            if m.detail:
                for u in (-.72, .72):
                    w.panel(s+u, 27.35, .13, 2.5, SASH, .16)
        cluster(w, c, 19.3, 28.5, .23, 2)
        belt(w, a-.5, b+.5, 31.75, .7, .42, .55)
        for j in range(4):
            s = a+(b-a)*(j+.5)/4
            sash(w, s, 33, 1.28, 1.55, pane(700+k*10+j), cross=False)
        if m.detail:
            for j in range(5):
                x = min(max(a+(b-a)*j/4, a+.3), b-.3)
                w.box(x, 32.45, .5, .3, 2.5, STONE, .12)
        belt(w, a-.5, b+.5, 35.55, .5, .4, .5)
        balustrade(w, a-.1, b+.1, 36.1, 1.35)

    # Central entrance arch, three tall storeys and the raised pavilion.
    c, r = 14.65, 3.2
    w.panel(c, 0, 8.7, 8.2, ashlar("b9b4aa"), .06)
    w.arch(c, 0, r*2+.9, 14, "8b5a51", .1, 16 if m.detail else 8)
    w.arch(c, .1, r*2, 13.4, POOL, .15, 16 if m.detail else 8)
    w.panel(c, .15, r*2-.3, 3.7, warm("71766e"), .19)
    ring(w, c, 14-r-.45, r+.45, .72, STONE, .42, n=16)
    if m.detail:
        for j in range(-2, 3):
            x = j*1.12
            w.panel(c+x, .1, .08, 10.1+(r*r-x*x)**.5, SASH, .21)
        for z in (3.9, 5.7, 7.5, 9.3, 11.1):
            w.panel(c, z, r*2-.35 if z > 10.5 else r*2, .1, SASH, .22)
    belt(w, 10.2, 19.1, 15.2, .35, .34, .55)
    for j in range(3):
        sash(w, c+(j-1)*2, 15.9, 1.62, 1.85, pane(810+j), cross=False)
    if m.detail:
        for j in range(4):
            m.column(*w.xy(c+(j-1.5)*2, .14), 15.6, .22, 2.3, STONE, 7)
    belt(w, 10.2, 19.1, 18.4, .6, .4, .55)
    for f, z in enumerate((19.6, 23.3, 27)):
        for j in range(3):
            sash(w, c+(j-1)*2.08, z, 1.72, 2.7, pane(850+f*7+j))
        if m.detail:
            for j in (-.5, .5):
                m.column(*w.xy(c+j*2.08, .15), z-.1, .17, 2.9, STONE, 6)
            w.box(c, z+3, 4.3, 1, .3, STONE)
        w.box(c, z+2.9, 6.6, .66, .5, STONE)
    r = 2.75
    w.arch(c, 31.1, r*2, 3.4, SASH, .06, 14 if m.detail else 7)
    w.arch(c, 31.25, r*2-.36, 3.1, pane(903, 2), .11, 14 if m.detail else 7)
    ring(w, c, 34.5-r, r, .75, STONE, .42, n=14)
    if m.detail:
        for u in (-1, 1):
            w.box(c+u, 31.2, .22, .2, 2.8, SASH, .16)
        # Stepped relief around the great arch, drawn as short courses.
        for i in range(5):
            for side in (-1, 1):
                w.panel(c+side*(3.75-.16*(i % 2)), 33.4+i*.42, .36, .15, CARVED, .05)
    belt(w, 11.6, 17.7, 36.4, .32, .32)
    w.panel(c, 36.75, 5.5, 2.75, CARVED, .07)
    for j in range(3):
        sash(w, c+(j-1)*1.45, 37.2, 1.15, 1.75, pane(940+j, 3), cross=False)
    if m.detail:
        for j in (-.5, .5):
            m.column(*w.xy(c+j*1.45, .15), 37.1, .15, 1.95, STONE, 6)
    belt(w, 10.6, 18.7, 40.5, .35, .34)
    balustrade(w, 10.6, 18.7, 41, 1.4)
    # Shafts mark every change of bay. The inner pair becomes the two finials.
    for s in (1, 28.3):
        cluster(w, s, 19.3, 31.7)
        cluster(w, s, 32.45, 38.1)
    for s in (10.15, 19.15):
        cluster(w, s, 8.3, 18.3)
        cluster(w, s, 19, 31.7)
        cluster(w, s, 32.45, 39.4, .34, 2)
        x, y = w.xy(s, .12)
        n = 10 if m.detail else 6
        m.column(x, y, 39.4, .56, 3.1, STONE, n)
        m.column(x, y, 42.5, .56, .4, CARVED, n, .8)
        m.column(x, y, 42.9, .74, 1.4, "965847", n, .42)
        m.column(x, y, 44.3, .42, .6, "965847", n, .08)


def duffield(m):
    w = m.wall(C, D)
    bays = [3.6+5.6*(j+.5) for j in range(4)]+[28.4+5.6*(j+.5) for j in range(4)]
    for k, s in enumerate(bays):
        # Low outer arches frame two taller ones in each group of four.
        r = 2.1 if k % 4 in (1, 2) else 1.62
        top = 6.7 if k % 4 in (1, 2) else 5.6
        w.arch(s, 0, r*2, top, warm("69736f") if k in (0, 3, 6) else POOL, .09,
               10 if m.detail else 5)
        ring(w, s, top-r, r, .5, TRIM, .27)
        if m.detail:
            w.panel(s, 3.1, r*2, .2, SLATE, .14)
            for u in (-.7, .7):
                w.panel(s+u, 0, .1, top-.45, SLATE, .15)
            for u in (-1, 1):
                m.column(*w.xy(s+u*(r+.25), .1), 0, .34, 1.5, "aca39a", 7)
        for f, (z, high) in enumerate(((8.6, 3.7), (15, 3.5), (19.6, 3.3))):
            carved = f == 0 and k < 4
            for i, u in enumerate((-.78, .78)):
                sash(w, s+u, z, 1.22, high, pane(1000+f*50+k*4+i))
                if m.detail:
                    w.panel(s+u, z+high*.74, 1.22, .09, SASH, .145)
            if carved:
                w.box(s, z+2.5, 3.4, .5, .3, TRIM)
                if m.detail:
                    m.column(*w.xy(s, .12), z, .17, 2.5, TRIM, 7)
            else:
                w.box(s, z+high+.05, 3.2, .3, .34, TRIM)
            w.box(s, z-.36, 3.2, .34, .24, TRIM)
        # The fifth floor is the head of each tall recessed bay.
        w.arch(s, 24.55, 3.1, 2.2, SASH, .06, 9 if m.detail else 5)
        w.arch(s, 24.65, 2.8, 1.98, pane(1200+k), .11, 9 if m.detail else 5)
        ring(w, s, 25.2, 1.55, .55, GREY, .13)
        ring(w, s, 25.2, 2.1, .2, TRIM, .3)
        if m.detail:
            for u in (-.5, .5):
                w.panel(s+u, 24.65, .1, 1.85, SASH, .15)
    # Broad pilasters, flat enough to keep the brick face continuous.
    for s in [3.6+5.6*j for j in range(5)]+[28.4+5.6*j for j in range(5)]:
        w.box(s, 14.7 if s < 27 else 8.1, 1.75, .28, 8.9 if s < 27 else 15.5, GREY)
    w.box(14.8, 12.75, 22.6, .5, 1.5, STONE)
    for z in (12.6, 14.25):
        belt(w, 3.4, 26.2, z, .18, .32, tint=TRIM)
    # Single lights in the end bays and beside the central stair.
    for s in (1.7, 52.7):
        for f, (z, high) in enumerate(((8.6, 3.3), (15, 3.1), (19.6, 3), (24.6, 1.8))):
            sash(w, s, z, 1.15, high, pane(1300+f*5+int(s), 6))
            w.box(s, z-.3, 1.6, .3, .2, TRIM)
        w.panel(s, 1, 1.35, 3.1, DARK, .08)
    for f, z in enumerate((9.4, 16.2, 20.4)):
        w.arch(27.2, z, 1.05, 2, SASH, .06, 6 if m.detail else 4)
        w.arch(27.2, z+.08, .85, 1.82, pane(1350+f), .1, 6 if m.detail else 4)
    for z, h, d in ((7.65, .42, .32), (23.35, .28, .3), (24.05, .4, .4), (28.15, .3, .28)):
        belt(w, 0, w.length, z, h, d, tint=TRIM)
    for j in range(23):
        s = 1.35+(w.length-2.7)*j/22
        w.arch(s, 28.65, 1.28, 2.15, SASH, .055, 6 if m.detail else 3)
        w.arch(s, 28.73, 1.08, 1.96, pane(1400+j), .1, 6 if m.detail else 3)
        if m.detail:
            w.panel(s, 29.6, 1.08, .08, SASH, .14)
    # A blank shield under the attic and small brick corbels at the crown.
    w.box(27.2, 26.6, .95, .3, 1.1, "85493e", .16)
    if m.detail:
        for j in range(60):
            w.panel(w.length*(j+.5)/60, 31.85, .42, .52, "857a71", .1)
    w.box(w.length/2, 32.35, w.length, .5, .3, TRIM)
    # Residential entrance canopy, on the two southern bays.
    w.box(7, 3.45, 5.8, 1.7, .22, SLATE, .85)
    m.light(*w.xy(7, 1.2), 3.2, 4.2, "ffc98d")


def plain(m):
    """Red party walls and the smaller windows of the rear elevations."""
    groups = (((-16, -5.4), (-16.9, -28.6), (15, 19.5, 23.7, 28), 4, 1), (B, (15.1, -29.2), (19.5, 23.7, 28), 2, 2),
              ((3.6, 30.7), (2.3, -6), (14.7, 18.9, 23.1, 27.6), 11, 3))
    for a, b, levels, count, seed in groups:
        w = m.wall(a, b)
        for f, z in enumerate(levels):
            for j in range(count):
                s = w.length*(j+.5)/count
                sash(w, s, z, 1.25, 2.1, pane(1500+seed*200+f*17+j), "6b625d")
                if m.detail:
                    w.panel(s, z-.24, 1.7, .16, TRIM, .09)
        if seed < 3:
            n = count+1
            for j in range(n):
                sash(w, w.length*(j+.5)/n, 32.8, 1.15, 1.75, pane(2300+seed*9+j), "6b625d")


def shops(m):
    """The 2014 glass corner: two retail floors beneath a flat roof."""
    m.prism(SHOPS, -3, SHOP, "b9bab4", GRAVEL)
    for a, b in ((SHOPS[-1], SHOPS[0]), (SHOPS[0], SHOPS[1])):
        w = m.wall(a, b)
        mid = w.length/2
        w.panel(mid, .2, w.length-.7, 4.7, curtain("688a88"), .06)
        w.panel(mid, 6.7, w.length-.7, 4.5, curtain("4f6d72"), .06)
        w.box(mid, 5, w.length+.3, .5, 1.5, "dfe1dc", .02)
        w.box(mid, 11.35, w.length+.3, .55, 1.65, "dfe1dc", -.02)
        w.panel(mid, 8.75, w.length-.7, .9, SLATE, .1)
        n = round(w.length/7.6)
        for j in range(n+1):
            w.box(.3+(w.length-.6)*j/n, 0, .5, .44, 11.4, SILVER, .06)
        if m.detail:
            fine = n*4
            for j in range(fine):
                if j % 4:
                    x = .3+(w.length-.6)*j/fine
                    w.panel(x, .2, .09, 4.7, SILVER, .12)
                    w.panel(x, 6.7, .09, 4.5, SILVER, .13)
            w.panel(mid, 3.6, w.length-.7, .1, SILVER, .125)
    # Service penthouse, cooling enclosure and low skylight frames behind the parapet.
    m.prism([(-25.6, 10.5), (-10.9, 10.4), (-10.4, 24), (-8.4, 24), (-8.1, 33.5), (-9.9, 37),
             (-24.8, 37.6)], SHOP, 17.6, "b7b8b0", "d0ccc0")
    hood = [(-23.7, 14.9), (-14.4, 14.8), (-14.1, 24.3), (-23.4, 24.4)]
    m.prism(hood, 17.6, 21.9, metal("9aa3a2"), "4a5357")
    if m.detail:
        for w in m.walls(hood):
            for j in range(7):
                w.panel(w.length/2, 17.9+j*.56, w.length, .14, SILVER, .06)
            w.box(w.length/2, 21.9, w.length, .3, .2, "d8dad4")
        for x in (-21.2, -16.6):
            m.column(x, 19.6, 21.92, 1.9, .2, SLATE, 14)
            m.column(x, 19.6, 22.12, .5, .16, SILVER, 8)
        for x, y in ((-20, 29), (-13.5, 31), (-13, 21), (-5, 14), (-4.5, 6)):
            m.box(x, y, 17.6 if y > 20 else SHOP, 1.7, 2.2, 1.1, SILVER, bottom=False)


def rooftop(m):
    # Setback top floor, with the shared deck on its roof.
    for i, (a, b) in enumerate(zip(LOFT[:4], LOFT[1:])):
        m.quad((*a, WING), (*b, WING), (*b, 36.2), (*a, 36.2), RED if i == 0 else curtain("637f86"))
    m.cap(LOFT, 36.2, DECK)
    if m.detail:
        for i, w in enumerate(m.walls(LOFT)[:4]):
            if i == 0:
                continue
            n = round(w.length/2.6)
            for j in range(n+1):
                w.panel(.06+(w.length-.12)*j/n, WING, .12, 4.4, SLATE, .05)
            w.box(w.length/2, 35.95, w.length, .36, .25, SILVER)
            if i in (1, 3):
                w.panel(w.length/2, 36.3, w.length, 1, clear_glass("a9c9c8"), -.12)
    # Lawn, planted edges and a field of pale paving squares.
    def patch(x, y, wide, deep, z, tint):
        k = .0257*y                                 # follow the wing's slight skew
        m.quad((x+k-wide/2, y-deep/2, z), (x+k+wide/2, y-deep/2, z),
               (x+k+wide/2, y+deep/2, z), (x+k-wide/2, y+deep/2, z), tint)
    patch(15.6, 20, 8.4, 11.6, 36.26, "4a6b4c")
    patch(14.3, 7.2, 6.2, 12.6, 36.26, TILE)
    for x in (7.3, 23.6):
        patch(x, 5, 2.2, 19, 36.26, "566f4e")
    if m.detail:
        for i in range(5):
            for j in range(20):
                patch(18.2+i*.92, 13-j*1.05, .5, .5, 36.27, TILE)
        for x in (7.3, 23.6):
            for y in (-1, 5, 11):
                m.box(x+.0257*y, y, 36.26, .9, 2.2, .6, "a48f73", bottom=False)
        m.box(13.5, 8.6, 36.26, 2.6, .8, .9, SLATE, bottom=False)
    # The rotunda skylight is a low glass cone with radiating ribs.
    x, y, r = 7, -16.3, 4.95
    n = 24 if m.detail else 12
    m.column(x, y, ROOF-.1, r, .8, SILVER, n)
    m.column(x, y, ROOF+.72, r-.1, 2.75, glass("5d7879"), n, .35)
    m.column(x, y, ROOF+3.4, .45, .45, SILVER, 8)
    if m.detail:
        for j in range(n):
            a = tau*j/n
            m.beam((x+(r-.1)*cos(a), y+(r-.1)*sin(a), ROOF+.78),
                   (x+.35*cos(a), y+.35*sin(a), ROOF+3.5), .055, SILVER, 3)
    # Pavilion roof behind the raised centre, and the darker eastern plant room.
    f = m.wall(A, B)
    def slab(a, b, front, back, z, top, side, cap):
        m.prism([f.xy(a, -front), f.xy(b, -front), f.xy(b, -back), f.xy(a, -back)], z, top, side, cap)
    slab(10.2, 19.2, 0, 13, ROOF, 41, BUFF, "a5a39c")
    ridge = [f.xy(14.7, -.6), f.xy(14.7, -13)]
    left = [f.xy(10.2, -.6), f.xy(10.2, -13)]
    right = [f.xy(19.2, -.6), f.xy(19.2, -13)]
    seam = standing_seam("abaeaa")
    m.quad((*left[0], 41.6), (*ridge[0], 42.3), (*ridge[1], 42.3), (*left[1], 41.6), seam)
    m.quad((*ridge[0], 42.3), (*right[0], 41.6), (*right[1], 41.6), (*ridge[1], 42.3), seam)
    for (p, q), flip in ((left, 1), (right, 0)):
        a, b = (q, p) if flip else (p, q)
        m.quad((*a, 41), (*b, 41), (*b, 41.6), (*a, 41.6), BUFF)
    for e, turn in ((0, 0), (1, 1)):
        path = [left[e], right[e]] if not turn else [right[e], left[e]]
        m.quad((*path[0], 41), (*path[1], 41), (*path[1], 41.6), (*path[0], 41.6), BUFF)
        m.tri((*path[0], 41.6), (*path[1], 41.6), (*ridge[e], 42.3), BUFF)
    slab(23.6, 29.1, 2, 13.4, ROOF, 41.7, metal("6d6a66"), standing_seam("a3a7a4"))
    # Cooling units, ducts and stair heads at their surveyed roof positions.
    for x, y in ((.7, -21.6), (4.7, -23.7)):
        m.box(x, y, ROOF, 3.2, 3.2, 5.9, SILVER, f.angle, bottom=False)
        if m.detail:
            m.column(x, y, 42.2, 1.25, .35, SLATE, 12)
    m.box(-3.1, -18.7, ROOF, 3.6, 3, 1.8, SILVER, f.angle, bottom=False)
    m.box(*f.xy(6.2, -8.2), ROOF, 1.1, 10, 1, SILVER, f.angle, bottom=False)
    m.box(13.6, -19.9, ROOF-.1, 2.2, 2.6, 1.9, SLATE, bottom=False)
    m.box(20.6, -19.6, WING, 10.4, 5.2, 7.6, RED, -.04, GRAVEL, False)
    m.box(19.8, -20.4, 39.4, 6, 3.2, 2.5, SILVER, -.04, bottom=False)
    m.box(23.4, 29.7, WING, 8.8, 4.2, 6.4, RED, -.04, GRAVEL, False)
    if m.detail:
        for x in (18.3, 21.3):
            m.column(x, -20.4, 41.9, 1.1, .2, SLATE, 12)
    # Timber water tank on a braced frame.
    x, y, r = 12.4, -26.7, 2.45
    legs = [(x+1.6*i, y+1.6*j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for i, p in enumerate(legs):
        m.beam((*p, ROOF), (*p, 41.4), .13, SLATE, 4)
        if m.detail:
            q = legs[i-1]
            m.beam((*p, ROOF+.4), (*q, 41.1), .06, SLATE, 3)
            m.beam((*q, ROOF+.4), (*p, 41.1), .06, SLATE, 3)
    n = 16 if m.detail else 9
    m.box(x, y, 41.3, 4.2, 4.2, .25, SLATE)
    m.column(x, y, 41.55, r, 4.7, "a98a69", n, cap=False)
    m.column(x, y, 46.25, r+.15, 1.55, "b39c7d", n, .08)
    if m.detail:
        for z in (42.2, 43.3, 44.4, 45.5):
            m.column(x, y, z, r+.035, .09, SLATE, n, cap=False)


def build(m):
    # A single shell carries the wings. Coloured faces are chosen per elevation.
    for i, (a, b) in enumerate(zip(BODY, BODY[1:]+BODY[:1])):
        tint = BUFF if i == 0 else GREY if i == 4 else RED
        m.quad((*a, -3), (*b, -3), (*b, WING), (*a, WING), tint)
    m.cap(BODY, WING, GRAVEL)
    for i, (a, b) in enumerate(zip(UPPER, UPPER[1:]+UPPER[:1])):
        if i != 3:                                  # this edge meets the setback top floor
            m.quad((*a, WING), (*b, WING), (*b, ROOF), (*a, ROOF), BUFF if i == 0 else RED)
    m.cap(UPPER, ROOF, GRAVEL)
    # Parapets around the wing terrace and the taller Fulton Street roof.
    for i, top, tint in ((4, 34, GREY), (3, 33.9, RED), (8, 33.8, RED)):
        w = m.wall(BODY[i], BODY[i+1])
        w.box(w.length/2, WING, w.length, .5, top-WING, tint, -.25, TRIM)
    for i in (1, 2, 5, 6, 7):
        w = m.wall(UPPER[i], UPPER[(i+1) % len(UPPER)])
        w.box(w.length/2, ROOF, w.length, .4, 1, RED, -.2, TRIM)
    fulton(m)
    duffield(m)
    plain(m)
    shops(m)
    rooftop(m)
