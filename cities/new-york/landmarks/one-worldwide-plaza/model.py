"""One Worldwide Plaza, Eighth Avenue at West 49th Street."""
from math import cos, sin, tau
from art import ashlar, brick, floodlit, glass, lit, metal, warm, window

PLACE = dict(name="One Worldwide Plaza", at=[-73.9869513, 40.76224342],
             angle=-29.2, group="building", replace=[[0, 0, 70, 45]],
             view=[0, 0, 116, 17.14, 61, -20], detail=65)

MAIZE = brick("d7a886")
RUST = brick("ab6954")
STONE = ashlar("ac9693")
PALE = floodlit("f2e5d4")
SLATE = metal("504f54")
PANE = glass("445c6c")
OFFICE = window("506779")


def octagon(r, cut):
    a = r-cut
    return [(-a, -r), (a, -r), (r, -a), (r, a),
            (a, r), (-a, r), (-r, a), (-r, -a)]


def elevation(m, wall, bottom, top, floors, bays, face, strips=0):
    pitch = wall.length/bays
    rise = (top-bottom)/floors
    for j in range(bays):
        s = pitch*(j+.5)
        if abs(j+.5-bays/2) < strips/2:
            wall.panel(s, bottom, pitch*.77, top-bottom, RUST, .08)
        for k in range(0, floors, 1 if m.detail else 3):
            count = 1 if m.detail else min(3, floors-k)
            pane = OFFICE if (k*7+j*3+face*5+k*j//2) % 13 < 5 else PANE
            wall.panel(s, bottom+rise*(k+.22), pitch*.59,
                       rise*(count-.46), pane, .17)


def podium(m):
    # Each face turns through its two retail wings and a bowed stone entrance.
    ring = []
    for i in range(4):
        a, b, half = (44, 30.2, 13.5) if i%2 == 0 else (30.2, 44, 11.4)
        def point(s, d):
            return ((s, -d), (d, s), (-s, d), (-d, -s))[i]
        arc = [point(half*j/3, b+.6-2.5*(j/3)**2) for j in range(-3, 4)]
        ring.extend([point(-a, b), point(-half, b), *arc, point(half, b)])
        for side in (-1, 1):
            start, end = sorted((side*a, side*half))
            w = m.wall(point(start, b), point(end, b))
            n = round(w.length/5)
            for j in range(n):
                s = (j+.5)*w.length/n
                w.panel(s, .25, w.length/n*.76, 4.4, warm("547075"), .1)
                w.panel(s, 5.4, w.length/n*.82, 6.1, PANE, .1)
                if m.detail:
                    w.panel(s, 5.4, .17, 6.1, SLATE, .2)
                    w.panel(s, 9.7, w.length/n*.82, .18, SLATE, .2)
            if m.detail:
                for z in (12.4, 14.9):
                    w.row(2*n, z, 1.6, 1.45, OFFICE, out=.11)
            for z in (4.8, 11.7, 16.9):
                w.panel(w.length/2, z, w.length, .36, "796866", .12)
        # Raised central bays continue above the three-story storefronts.
        back = 24.5 if i%2 == 0 else 39
        m.prism([*arc, point(half, back), point(-half, back)], 18.1, 26.8, STONE, SLATE)
        for j, (p, q) in enumerate(zip(arc, arc[1:])):
            w = m.wall(p, q)
            s = w.length/2
            w.panel(s, .18, w.length*.76, 8.5 if j in (2, 3) else 7.5, PANE, .11)
            if m.detail:
                w.panel(s, .3, w.length*.58, 4.5, warm("695650"), .21)
                w.panel(s, 0, .21, 4.8, SLATE, .31)
                if j in (1, 4):
                    w.box(s, 5.3, .54, .48, 1.35, lit("ffe7ac"), .35)
                for z in (12, 15, 19, 23):
                    w.row(2, z, 1.85, 1.34, OFFICE, out=.12)
            for z in (10.8, 17.5, 25.8):
                w.panel(s, z, w.length, .48, "806d69", .12)
    m.prism(ring, -.7, 18.1, STONE, SLATE)


def shaft(m):
    # Faceted corners retreat at 161 m while the central piers continue upward.
    for z, end, cut, floors, white in (
            (18.1, 161.2, 2.6, 36, 2), (161.2, 185.3, 9, 6, 2)):
        ring = octagon(25, cut)
        m.prism(ring, z, end, MAIZE, SLATE)
        for i, w in enumerate(m.walls(ring)):
            n = round(w.length/3.08)
            if z > 100:
                w.panel(w.length/2, end-9, w.length, 9, ashlar("f3e7d2"), .06)
            w.panel(w.length/2, end-.8, w.length, .8, PALE, .11)
            if i%2:
                elevation(m, w, z, end, floors, n, i)
                continue
            # The end wings obscure the lower Eighth Avenue and plaza bays.
            skip = (14 if i in (2, 6) else 2) if z < 20 else 0
            start = z+skip*(end-z)/floors
            if skip == 14:
                pitch = w.length/n
                for j in (0, n-1):
                    for k in range(14):
                        w.panel((j+.5)*pitch, z+4*k+.86, pitch*.59, 2.16,
                                OFFICE if k%3 == 0 else PANE, .15)
                for j in (1, 2, n-3, n-2):
                    for k in range(9 if j in (1, n-2) else 12, 14):
                        w.panel((j+.5)*pitch, z+4*k+.86, pitch*.59, 2.16, PANE, .15)
            elevation(m, w, start, end-white*4, floors-skip-white, n, i, 9)
            elevation(m, w, end-white*4, end, white, n, i)
    for side in (-1, 1):
        for z, end, x, y, floors in ((18.1, 54.6, 39, 19, 9),
                                      (54.6, 66.7, 36.8, 15, 3),
                                      (66.7, 74.5, 35, 12.2, 2)):
            root = 24.8
            path = [(side*u, side*v) for u, v in
                    [(root, -y), (x, -y), (x, y), (root, y)]]
            m.prism(path, z, end, PALE if floors == 2 else MAIZE, SLATE)
            for i, w in enumerate(m.walls(path)[:3]):
                n = round(w.length/3.1)
                elevation(m, w, z, end, floors, n, i, n-4 if i == 1 else 0)
                w.panel(w.length/2, end-.7, w.length, .7, PALE, .22)


def crown(m):
    m.prism(octagon(21.4, 7), 185.3, 189.9, PALE, SLATE)
    for w in m.walls(octagon(21.4, 7)):
        w.row(round(w.length/3), 186.3, 2.32, 1.72, PANE, out=.12)
    grille = octagon(20, 6.5)
    m.prism(grille, 189.9, 193.4, SLATE)
    for w in m.walls(grille):
        if m.detail:
            w.row(round(w.length/1.1), 190, 3.3, .36, metal("98847b"), out=.12)

    foot, neck = octagon(19, 5.7), octagon(8.2, 2.6)
    m.prism(foot, 193.4, 219.6, floodlit("568a7d"), False, neck)
    m.prism(neck, 219.6, 224.9, metal("456665"))
    m.prism(octagon(8.5, 2.65), 223.9, 224.9, metal("aac4b8"))
    lantern = octagon(6.7, 2)
    m.prism(lantern, 224.9, 237.7, lit("fff4d8"), False, octagon(.12, .04))
    for i, (lower, upper, cap) in enumerate(zip(m.walls(foot), m.walls(neck), m.walls(lantern))):
        upper.row(1 if i%2 else 3, 220.3, 3, 2.1, warm("8ea9a7"), out=.13)
        if not m.detail:
            continue
        for j in range(1 if i%2 else 6):
            t = j/6
            m.wire(cap.pt(t*cap.length, 224.9, .09), (0, 0, 237.7), .095, "526363")
        seams = 5 if i%2 else 17
        for j in range(seams):
            t = j/seams
            m.wire(lower.pt(t*lower.length, 193.4, .09),
                   upper.pt(t*upper.length, 219.6, .09), .073, "426964")
        # Circular dormers on the sloping faces, with proud copper surrounds.
        for height, n, radius in [(200, 1 if i%2 else 3, 1.43),
                                  (216.5, 1 if i%2 else 4, .82)]:
            t = (height-193.4)/26.2
            for j in range(n):
                u = (j+.5)/n
                x, y = lower.xy(u*lower.length)
                a, b = upper.xy(u*upper.length)
                def rim(k, r):
                    s = r*cos(tau*k/10)
                    h = r*sin(tau*k/10)
                    d = .43-.41*h
                    return (x+(a-x)*t+s*lower.cs+d*lower.sn,
                            y+(b-y)*t+s*lower.sn-d*lower.cs, height+h)
                for k in range(10):
                    m.quad(rim(k, radius), rim(k+1, radius),
                           rim(k+1, radius*.67), rim(k, radius*.67), "405654")
                    m.tri(rim(k, 0), rim(k, radius*.67), rim(k+1, radius*.67), PANE)


def build(m):
    podium(m)
    shaft(m)
    crown(m)
