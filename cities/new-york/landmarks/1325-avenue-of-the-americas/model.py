"""Cross-street axes. The taller paired bays face 53rd and 54th Streets."""
from art import glass, metal, window

PLACE = dict(name="1325 Avenue of the Americas", at=[-73.98070177, 40.76288043],
             angle=-29, group="building", view=[-5, 1, 81, 17.42, 44, -4],
             detail=52, replace=[[-4, 0, 23, 28]])

STONE = "c7b9ad"
TRIM = metal("e5ded3")
ROOF = "857f7a"
DARK = glass("394858")
LIGHT = window("627482")


def block(m, left, right, front, back, z, top, color=STONE):
    m.box((left+right)/2, (front+back)/2, z, right-left, back-front,
          top-z, color, top=ROOF, bottom=False)


def bays(m, a, b, n, first, end, seed, ribbon=False):
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        x = (i+.5)*step
        width = step*(.91 if ribbon else .63)
        if ribbon:
            w.panel(x, first*4+2, width, (end-first)*4, glass("596474"), .055)
        for floor in range(first, end):
            z = 2.65+4*floor
            on = (seed*19 + i*29 + floor*13 + floor*i*7 + floor**2) % 47 < 9
            if m.detail or on or not ribbon:
                w.panel(x, z, width, 2.7, LIGHT if on else DARK, .115)
            if m.detail:
                w.panel(x, z-.15, width+.15, .16, TRIM, .165)
        if m.detail:
            w.panel(x, first*4+2, .16, (end-first)*4, TRIM, .19)


def street(m, sign):
    y = -23.25 if sign < 0 else 25.9
    def p(x, out=0):
        return (-5.35-sign*x, y+sign*out)

    for i, x in enumerate((-11.7, -4.4, 4.4, 11.7)):
        bays(m, p(x-1.55), p(x+1.55), 1, 6 if sign<0 else 7, 36, i+sign*7)
    bays(m, p(-2.8), p(2.8), 2, 6 if sign<0 else 7, 35, sign*3, True)
    for j, x in enumerate((-8.7, 8.7)):
        a, tip, b = p(x-2.65), p(x, 1.65), p(x+2.65)
        m.prism([a, tip, b], 25, 149.6, TRIM)
        for k, (u, v) in enumerate(((a, tip), (tip, b))):
            bays(m, u, v, 1, 7 if sign>0 else 6, 36, 21*j+sign+k, True)
        for z in (94, 126, 149.6):
            m.prism([p(x-2.8), p(x, 1.9), p(x+2.8)], z, z+.52, TRIM)
        cx, _ = p(x)
        block(m, cx-3, cx+3, *sorted([y, y-sign*(14.6 if sign>0 else 11.2)]),
              151, 155.5, "d5c8bb")
        w = m.wall(p(x-3), p(x+3))
        w.row(6, 151.6, 2.7, .43, metal("8d8379"), out=.12)
    # Deep central slot between the pairs of upper piers.
    bays(m, p(-2.8, -3), p(2.8, -3), 2, 36, 37, sign+15, True)


def build(m):
    # Podium and the lower eastern galleria wing.
    block(m, -24.45, 13.25, -30.7, 0, 0, 25.9, "b5a597")
    block(m, -24.45, 13.25, 0, 29.9, 0, 27.6, "b5a597")
    block(m, -30.7, -24.45, -1.6, 29.9, 0, 22.9)
    block(m, 13.25, 25, -30.7, 29.9, 0, 19.9)
    block(m, 25, 28.8, 0, 29.9, 0, 19.9)
    block(m, 15, 23, -29, 28, 19.9, 20.25, glass("72909b"))
    if m.detail:
        for y in range(-28, 29, 3):
            m.box(19, y, 20.25, 8, .16, .18, TRIM, bottom=False)
    for sign, y, h in ((-1, -30.7, 25.9), (1, 29.9, 27.6)):
        w = m.wall((-5.6+sign*18.85, y), (-5.6-sign*18.85, y))
        for i in range(10):
            s = (i+.5)*3.77
            w.panel(s, .45, 2.95, 9, LIGHT if i in (4,5) else DARK, .12)
            w.panel(s, 12, 2.48, 8, DARK, .12)
            w.panel(s, 21, 2.48, 1.55, DARK, .12)
            if m.detail:
                w.panel(s, .45, .18, 22.1, TRIM, .2)
                w.box(s, h-1.6, .58, .56, 1.95, TRIM, .21)
        w.box(18.85, 9.6, 10, 3.8, .6, metal("665748"), 1.6)
        w.box(18.85, h-1, 37.9, .8, .5, TRIM)
        g = m.wall((19+sign*5, y), (19-sign*5, y))
        g.arch(5, .2, 9, 16.7, TRIM, .1)
        g.arch(5, .2, 8.2, 16.2, DARK, .2)
        g.row(4, .3, 12, .14, TRIM, 1, .28)
        g.panel(5, 11.9, 8.2, .24, TRIM, .3)
        street(m, sign)

    block(m, -20.1, 9.4, -23.25, 25.9, 23, 143.4)
    for a, b in ((-20.1, -8.15), (-2.55, 9.4)):
        block(m, a, b, -23.25, 25.9, 143.4, 151)
    block(m, -8.15, -2.55, -20.25, 22.9, 143.4, 151)

    # Broad side walls narrow in three steps, exposing the core at each end.
    for side, x, outer in ((-1, -20.1, -24.35), (1, 9.4, 13.15)):
        for a, b, lo, hi, n in ((-22.25, 21.7, 24, 94, 13),
                                 (-19.2, 21.7, 94, 126, 12),
                                 (-15.9, 18.2, 126, 143.5, 10)):
            block(m, min(x, outer), max(x, outer), a, b, lo, hi)
            start, stop = (a,b) if side>0 else (b,a)
            bays(m, (outer,start), (outer,stop), n, 6 if lo==24 else (lo-2)//4,
                 (int(hi)-2)//4, side*8+lo, lo==126)
            for y, direction in ((a,-1), (b,1)):
                l, r = sorted([outer,x], reverse=direction>0)
                bays(m, (l,y), (r,y), 1, 7 if lo==24 else (lo-2)//4,
                     (int(hi)-2)//4, direction*4+side+lo)
            m.box(outer, (a+b)/2, hi-.6, .54, b-a+.28, .6, TRIM)
        for a,b,first in ((-22.25,-19.2,23), (-19.2,-15.9,31),
                          (18.2,21.7,31), (21.7,25.9,7)):
            if b-a>2:
                start, stop = (a,b) if side>0 else (b,a)
                bays(m, (x,start), (x,stop), 1, first, 36, int(a)+side)
        w = m.wall((x,-23.25*side), (x,23.25*side))
        w.row(28, 147.7, 1.95, .52, "948b83", out=.15)
    if m.detail:
        for x in (-12, 1):
            block(m, x-2.7, x+2.7, -9, 8, 151, 152.1, "a69f97")
            for y in (-6, 0, 6):
                m.column(x, y, 152.1, 1.95, .45, metal("656768"), 12)
