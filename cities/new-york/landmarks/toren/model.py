"""A silver barcode tower rising from a podium of folded metal fins."""
from art import curtain, edges, glass, metal, warm
from architecture import arcade

PLACE = dict(name="Toren", at=[-73.98278301, 40.6931213], angle=-0.965,
             group="tower", order=185, detail=84, view=[1, 19, 69.6, 17.73, 46.0, 124],
             anchor=[1, 19, 128.9], replace=[[6.66, 11.22, 9, 9]])

# Street wall, then the surveyed roof levels behind it.
SITE = [(20, 41), (-19.9, 41), (-4, 7.4), (15.3, -40.6), (20, -41)]
SCREEN = [(20, 37.1), (20, 41), (-19.9, 41), (-4, 7.4), (-3.75, 6.75), (-8, 17.3),
          (-18.95, 40.4), (19.5, 40.4), (19.5, 37.1)]
TERRACE = [(20, 37.1), (-16, 37.1), (-3.7, 6.65), (11.1, -30.2), (20, -26.8), (20, -20.4),
           (18.1, -20.5), (11.9, -3.6), (12.4, 4.9), (12.4, 23.4), (20, 23.4)]
DECK = [(12.4, 23.4), (12.4, 4.9), (11.9, -3.6), (18.1, -20.5), (20, -20.4), (20, 23.4)]
YARD = [(11.1, -30.2), (15.3, -40.6), (20, -41), (20, -26.8)]
BULKHEAD = [(11.5, -27.2), (12.5, -29.7), (20, -26.8), (20, -23.8)]
TOWER = [(-13.7, 34.5), (-.2, -.2), (12.4, 4.9), (12.4, 34.5)]
PLANT = [(-4.1, 24.7), (5.3, 2.2), (12.3, 4.9), (12.3, 24.7)]

SHOP, ROW = 5.2, 3.56
PALE, MID, SLATE = metal("cbd0ce"), metal("919da3"), metal("647681")
FOLD = [metal("b9bcb9"), metal("a7abaa"), metal("c4c6c2")]
PAVING = "c8c1b5"


def inset(ring, d):
    """Move every edge of a convex ring inward by the same distance."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        k = ((u-x)**2+(v-y)**2)**.5
        dx, dy = (u-x)/k, (v-y)/k
        lines.append((x-dy*d, y+dx*d, dx, dy))
    out = []
    for (x, y, a, b), (u, v, c, e) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t, y+b*t))
    return out


def parapet(m, ring, z, top, d, side, coping):
    """An upstand around a recessed roof."""
    inner = inset(ring, d)
    m.sides(ring, z, ring, top, side)
    m.sides(inner[::-1], z, inner[::-1], top, side)
    m.cap(ring, top, coping, [inner])


def folds(m, a, b, rows, seed=0):
    """Fins lean out on one storey and back on the next, so each column kinks."""
    w = m.wall(a, b)
    n = max(1, round(w.length/1.95))
    step = w.length/n
    for j in range(n):
        reach = (.62, .85, .5, .74, .95)[(j*3+seed) % 5]
        for r in rows:
            k = (j*7+r*5+seed) % 11
            size = step*(.48, .62, .72, .55)[k % 4]
            s = step*(j+.5)+(k % 3-1)*step*.07
            lo, hi = (.1, reach) if (r+seed) % 2 else (reach, .1)
            l, q, z, t = s-size/2, s+size/2, SHOP+r*ROW, SHOP+(r+1)*ROW
            paint = FOLD[k % 3]
            m.quad(w.pt(l, z, lo), w.pt(q, z, lo), w.pt(q, t, hi), w.pt(l, t, hi), paint)
            if m.detail:
                m.quad(w.pt(l, z), w.pt(l, z, lo), w.pt(l, t, hi), w.pt(l, t), paint)
                m.quad(w.pt(q, z, lo), w.pt(q, z), w.pt(q, t), w.pt(q, t, hi), paint)
                if hi > lo:
                    m.quad(w.pt(l, t, hi), w.pt(q, t, hi), w.pt(q, t), w.pt(l, t), paint)
                else:
                    m.quad(w.pt(l, z), w.pt(q, z), w.pt(q, z, lo), w.pt(l, z, lo), paint)


def podium(m):
    arcade(m, SITE, SHOP, "7b878b", glass("40545e"), bay=5.1)
    for i, w in enumerate(m.walls(SITE)):
        n = max(1, round(w.length/5.1))
        for j in range(n):
            if (j*3+i) % 5 < 2:
                w.panel(w.length*(j+.5)/n, .35, w.length/n*.81, SHOP-1.07, warm("5a6a6c"), .1)
    pane = curtain("3d5a69")
    m.prism(SCREEN, SHOP, 15.88, pane, "b4b9b7")
    m.cap([(19.5, 40.4), (-18.95, 40.4), (-8, 17.3), (-16, 37.1), (19.5, 37.1)], 9.13, PAVING)
    m.prism(TERRACE, SHOP, 19.44, pane, PAVING)
    m.prism(DECK, SHOP, 15.49, pane, PAVING)
    m.prism(YARD, SHOP, 15.91, pane, "8e9493")
    parapet(m, YARD, 15.91, 19.74, .4, MID, "b4b9b7")
    m.prism(BULKHEAD, 19.44, 23.4, MID, "bdbbb3")

    folds(m, (20, 41), (-19.9, 41), range(3))
    folds(m, (-19.9, 41), (-4, 7.4), range(3), 1)
    folds(m, (20, 37.1), (-16, 37.1), [3], 2)
    folds(m, (-16, 37.1), (-3.7, 6.65), [3], 3)
    folds(m, (-3.7, 6.65), (15.3, -40.6), range(4), 1)
    folds(m, (15.3, -40.6), (20, -41), range(4))
    folds(m, (20, -41), (20, -20.4), range(4), 1)
    folds(m, (20, -20.4), (20, 23.4), range(3), 1)
    folds(m, (20, 23.4), (20, 37.1), range(4), 1)
    folds(m, (20, 37.1), (20, 41), range(3), 1)

    # Pool skylights, twin cooling fans and the planted terrace.
    for y, d in ((19.6, 2.5), (12.4, 2.5), (3, 5.2)):
        m.box(16.6, y, 15.49, 5, d, .5, "e4e5df", bottom=False)
        m.box(16.6, y, 15.99, 4.4, d-.6, .08, glass("3f5b69"), bottom=False)
        if m.detail:
            for k in range(1, 5):
                m.box(14.4+k*.88, y, 16.07, .12, d-.6, .06, "e4e5df", bottom=False)
    m.box(16.7, -35.5, 15.91, 3, 7.6, 3.1, "c2c0b6", bottom=False)
    for y in (-33.6, -37.4):
        m.column(16.7, y, 19.01, 1.25, .5, "9da5a5", 14 if m.detail else 8, cap="4d5a60")
    for k in range(5):
        m.tree(2.7+k*1.9, -5.6+k*.55, 19.44, 2.7+.3*(k % 2))
    if m.detail:
        for a, b in (((-3.7, 6.65), (11.1, -30.2)), ((18.1, -20.5), (11.9, -3.6))):
            w = m.wall(a, b)
            w.box(w.length/2, 19.44, w.length, .35, .6, "b4b9b7", -.2)
            w.box(w.length*.52, 19.44, w.length*.5, .6, .7, "71855f", -.9)
        for k in range(11):
            y = -8.6-k*.92
            x = 11.9+(-3.6-y)*6.2/16.9+.35
            m.box((x+19.6)/2, y, 18.1, 19.6-x, .16, .2, "8d8175")
        m.box(14, -23.3, 19.44, 5.2, 2.4, 1.7, SLATE, .37, "8e9493")


def tower(m):
    base, top, floors = 19.44, 122.77, 33
    h = (top-base)/floors
    m.prism(TOWER, base, top-.75, curtain("46667d"), "b9b8b1")
    parapet(m, TOWER, top-.75, top, .45, PALE, "c5c9c6")
    for k, w in enumerate(m.walls(TOWER)):
        n = round(w.length/1.26)
        step = w.length/n
        corner = 3 if n > 15 else 0
        for j in range(n):
            edge = min(j, n-1-j)
            if edge < corner:
                continue
            a = -((j*5+k*3) % 7)
            i = 0
            while a < floors:
                seed = (j*11+i*7+k*5) % 13
                # Lower floors change often. The upper third has long bars.
                solid = 3+seed % 4+(3 if a > 20 else 0)
                gap = 1+(seed*5) % 3+(2 if a > 20 else 0)
                lo, hi = max(a, 0), min(floors, a+solid)
                if hi > lo:
                    w.panel((j+.5)*step, base+lo*h, step*.9, (hi-lo)*h-.1,
                            (PALE, MID, PALE, SLATE, MID)[seed % 5], .2)
                a += solid+gap
                i += 1
        # Corner living rooms have wide panes between shallow floor bands.
        for end in ((0, 1) if corner else ()):
            for f in range(floors):
                bays = (3, 3, 2, 3, 2)[(f//3+k+2*end) % 5]
                wide = bays*step
                s = wide/2 if end == 0 else w.length-wide/2
                w.panel(s, base+f*h, wide-.1, .66, PALE if (f//2+k) % 3 else MID, .17)
                if bays == 2 and f % 3 == 0:
                    s = 2.5*step if end == 0 else w.length-2.5*step
                    w.panel(s, base+f*h, step*.9, 3*h-.1, (PALE, MID)[f//3 % 2], .2)
        if m.detail:
            for f in range(1, floors):
                w.panel(w.length/2, base+f*h-.08, w.length, .16, metal("788b97"), .07)

    m.prism(PLANT, top-.75, 127.5, metal("8b9ba2"), "a5a9a7")
    parapet(m, PLANT, 127.5, 128.92, .4, metal("8b9ba2"), "c5c9c6")
    m.box(8.2, 21.6, 127.5, 2.4, 1.8, 1.1, "d3d5d0", bottom=False)
    if m.detail:
        m.box(4.6, 17.6, 127.5, 1.1, 1.8, .8, "d3d5d0", bottom=False)
        for y, r in ((15.9, .9), (13.9, .55), (12.4, .55)):
            m.column(7.8, y, 127.5, r, 1.1, "808b90", 12, cap="b9bdb9")
        for w in m.walls(PLANT):
            for j in range(1, 5):
                w.panel(w.length/2, top+j*1.12, w.length, .16, metal("a9b5b9"), .08)


def build(m):
    podium(m)
    tower(m)
