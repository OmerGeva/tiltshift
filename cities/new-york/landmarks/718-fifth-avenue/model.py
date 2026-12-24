"""718 Fifth Avenue, looking along the arcade from the corner."""
from math import cos, sin, tau
from art import ashlar, glass, metal, window, warm

PLACE = dict(name="718 Fifth Avenue", at=[-73.97486145, 40.76233406],
             angle=-28.94, group="building", detail=105,
             replace=[[0, 0, 29, 6.8]], view=[5, 0, 10, 19.54, 46, -105])

STONE = ashlar("e3d5c1")
EDGE = "f5e7d2"
SHADOW = "aa9279"
IRON = metal("292833")
PANE = glass("344353")
SHADE = "202e49"


def sash(m, w, s, z, occupied, balcony):
    w.panel(s, z, 1.34, 2.34, SHADOW)
    w.panel(s, z+.07, 1.16, 2.2, window("a39173") if occupied else PANE, .075)
    if m.detail:
        w.panel(s, z+.08, .05, 2.18, IRON, .11)
        w.panel(s, z+.77, 1.2, .065, IRON, .12)
        w.box(s, z-.07, 1.48, .24, .12, EDGE, .06)
        if balcony:
            for h in (.13, .85):
                w.box(s, z+h, 1.38, .07, .06, IRON, .25)
            for k in range(-3, 4):
                w.panel(s+k*.21, z+.17, .04, .68, IRON, .26)
        for k in (-.74, .74):
            m.beam(w.pt(s+k, z+1.02, .1), w.pt(s+k, z+1.02, .82), .035, IRON, 4)
    m.quad(w.pt(s-.76, z+1, .85), w.pt(s+.76, z+1, .85),
           w.pt(s+.76, z+2.44, .12), w.pt(s-.76, z+2.44, .12), SHADE)
    w.panel(s, z+.84, 1.52, .17, SHADE, .85)


def portal(m, w, s, entry=False):
    width = 2.06 if entry else 1.86
    w.arch(s, 0, width+.5, 5.39, SHADOW, .05)
    w.arch(s, 0, width+.32, 5.29, EDGE, .09)
    w.arch(s, 0, width, 5.13, IRON, .13)
    w.arch(s, .15, width-.22, 4.85, warm("d8b584") if entry else PANE, .17)
    w.panel(s, .1, width-.17, 3.75, PANE, .21)
    if m.detail:
        for k in (-1, 1):
            w.box(s+k*(width/2+.1), 0, .16, .23, 4.12, EDGE, .07)
            w.box(s+k*(width/2+.1), 4, .29, .3, .14, EDGE, .1)
        w.box(s, 5.04, .32, .27, .44, EDGE, .1)
        for z in (.15, 2.64, 3.12, 3.76):
            w.panel(s, z, width, .105, IRON, .25)
        for i in range(-3, 4):
            w.panel(s+i*.235, .17, .052, 3.6, IRON, .27)
        if entry:
            for k in (-1, 1):
                w.box(s+k*.11, 1, .045, .09, .63, metal("cf9d55"), .33)


def build(m):
    x, y = 15.92, 3.91
    m.box(0, 0, 0, 2*x, 2*y, 21, STONE, top="8f8983")
    for z, lip, h, paint in [(5.78, .12, .14, SHADOW), (5.92, .32, .22, EDGE),
                              (20.86, .14, .14, SHADOW), (21, .35, .23, EDGE)]:
        m.box(0, 0, z, 2*x+lip, 2*y+lip, h, paint, top="928e89" if z==21 else None)
    for k in (-1, 1):
        m.box(0, k*(y-.12), 21.23, 2*x, .24, .37, STONE, top=EDGE, bottom=False)
        m.box(k*(x-.12), 0, 21.23, .24, 2*y-.48, .37, STONE, top=EDGE, bottom=False)
    m.box(-11, -.65, 21.23, 5.4, 4, 2.05, "b8aa99", bottom=False)
    m.box(-11, -.65, 23.28, 5.65, 4.25, .14, metal("797779"))
    for i in range(3):
        a = -6+i*2.35
        m.box(a, -.8, 21.23, 1.95, 2.5, .93, metal("bcbab2"), bottom=False)
        if m.detail:
            for b in (-1.36, -.24):
                m.column(a, b, 22.16, .48, .1, metal("484a50"), 12)
                m.column(a, b, 22.26, .14, .05, "969699", 8)
    front = m.wall((x, -y), (x, y))
    side = m.wall((x, y), (-x, y))
    for w, count in [(front, 3), (side, 10)]:
        pitch = (w.length-1)/count
        for i in range(count):
            s = .5+(i+.5)*pitch
            for j in range(4):
                occupied = (i*7+j*3+i*j+count) % 11 < 3
                sash(m, w, s, 6.42+j*3.67, occupied, j==0)
            if w is side:
                portal(m, w, s)
                if i in (1, 4, 7):
                    w.panel(s, 1, 1.08, 1.42, warm("deb788"), .23)
    portal(m, front, y, True)
    for k in (-1, 1):
        s = y+k*2.57
        front.box(s, 3.68, 2.68, .22, .15, EDGE, .05)
        front.panel(s, .68, 1.22, 2.22, SHADOW)
        front.panel(s, .78, 1.06, 2.02, IRON, .08)
        front.panel(s, .89, .89, 1.8, warm("ebc796"), .12)
        m.light(*front.pt(y+k*1.44, 2.1, .55), 3.2, "ffc384")
        if m.detail:
            front.box(s, .88, .72, .21, .42, "beb29d", .13)
            for j in range(16):
                def rim(t):
                    a = tau*t/16
                    return front.pt(s+.36*cos(a), 4.76+.36*sin(a), .07)
                m.tri(front.pt(s, 4.76, .07), rim(j), rim(j+1), SHADOW)
            a = y+k*1.44
            front.box(a, .54, .08, .12, 1.35, IRON, .12)
            front.box(a, 1.86, .23, .25, .43, warm("ffd19a"), .21)
            front.box(a, 2.29, .31, .31, .11, IRON, .21)
