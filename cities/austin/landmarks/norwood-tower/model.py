"""Norwood Tower · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, brass, glass, metal, rectangle, warm, washed
from details import roundel

PLACE = {'name': 'Norwood Tower',
 'at': [-97.74325572, 30.2697345],
 'angle': -18.39,
 'group': 'building',
 'order': 72,
 'view': [10.47, -25.81, 23.81, 19.2, 38, -25.61],
 'detail': 67,
 'replace': [[-3.33, -4.28, 3, 3]],
 'anchor': [12.4, -27.7, 58.65]}

STONE = "e9dfca"
TRIM = "f6eedb"
SHADE = "cfc3ad"
ROSE = "c9ab99"
GRANITE = "6d7077"
IRON = "8f9192"
DARK = glass("33434f")
ROOM = warm("33475a")
GILT = brass("d9ab4c")

BASE = -4.57
SHOULDER = 42.2       # corner terraces, 13 storeys
PARAPET = 43.2
ARM = 47.5            # parapet of the cruciform stage
STOREY = 3.04


def sill(floor):
    return 4.5+(floor-2)*STOREY


def room(side, bay, floor):
    """The same occupied rooms, about one in five, at both detail levels."""
    return ((bay*37+floor*floor*11+side*23+bay*floor*7) % 47) < 10


def opening(w, s, z, width, h, fill, out, head=0):
    """A pane with a flat or low segmental head."""
    m = w.model
    w.panel(s, z, width, h-head, fill, out)
    if head:
        a, b = w.pt(s-width/2, z+h-head, out), w.pt(s+width/2, z+h-head, out)
        c, d = w.pt(s+width*.25, z+h, out), w.pt(s-width*.25, z+h, out)
        m.quad(a, b, c, d, fill)


def pier(m, w, s, z, width, depth, h, tint, out=0):
    """Projecting pier. Its buried back and underside need no faces."""
    a, b = w.pt(s-width/2, z, -.02), w.pt(s+width/2, z, -.02)
    c, d = w.pt(s+width/2, z, out+depth/2), w.pt(s-width/2, z, out+depth/2)
    up = lambda p: (p[0], p[1], z+h)
    for p, q in ((a, d), (d, c), (c, b)):
        m.quad(p, q, up(q), up(p), tint)
    m.quad(up(d), up(c), up(b), up(a), tint)


def cap(m, w, s, z, size, h, out=0):
    """Faceted finial. One tapered solid carries the outline at a distance."""
    x, y = w.xy(s, out)
    if not m.detail:
        m.column(x, y, z, size*.71, h, TRIM, 4, 0, cap=False, phase=pi/4)
        return
    m.column(x, y, z, size*.71, h*.45, TRIM, 4, size*.62, phase=pi/4)
    m.column(x, y, z+h*.45, size*.78, h*.55, TRIM, 4, .04, phase=pi/4)


def parapet(m, w, a, b, z, top, bays, *, solid=True):
    """Upstand with blind tracery and small finials between the piers."""
    width = b-a
    if solid:
        w.box((a+b)/2, z, width, .36, top-z, STONE, -.18)
    if m.detail:
        w.box((a+b)/2, top-.13, width, .5, .17, TRIM, -.1)
        step = width/bays
        for i in range(bays):
            for k in (-1, 0, 1):
                s = a+(i+.5+k*.26)*step
                w.panel(s, top-1.15, step*.17, .86, SHADE, .05)
                if k:
                    x, y = w.xy(a+(i+.5+k*.13)*step, .02)
                    m.column(x, y, top, .13, .62, TRIM, 4, .02, phase=pi/4)


def flag(m, w, s, stripes, canton, drop):
    """Angled staff over the pavement, with a hanging flag at both scales."""
    foot, tip = w.pt(s, .15, .75), w.pt(s, 3.15, 3.0)
    m.beam(foot, tip, .055, "30363b", 4)
    def p(u, v):
        # Hung from the outer half of the staff, in one plane.
        t = .96-.62*u
        return w.pt(s, .15+3*t, .72+2.25*t-1.6*v)
    for i, tint in enumerate(stripes):
        a, b = i/len(stripes), (i+1)/len(stripes)
        lo = .4 if a < drop-.05 else 0
        q = [p(lo, a), p(1, a), p(1, b), p(lo, b)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)
    q = [p(0, 0), p(.4, 0), p(.4, drop), p(0, drop)]
    m.quad(*q, canton)
    m.quad(*q[::-1], canton)


def shaft_face(m, w, side, bays, middle):
    """Three lights per bay between continuous piers. Middle bays rise one storey."""
    pitch = w.length/bays
    first, last = middle
    light = pitch*.71
    for i in range(bays):
        u = (i+.5)*pitch
        tall = first <= i < last
        final = 14 if tall else 13
        for f in range(2 if side == 0 else 1, final+1):
            z = sill(f)
            arched = f == final
            fill = ROOM if room(side, i, f) else DARK
            opening(w, u, z, light, 2.12 if arched else 1.95, fill, .05, .42 if arched else 0)
            if m.detail:
                w.panel(u, z-.17, light, .15, TRIM, .12)
                if f < final:
                    w.panel(u, z+1.97, light, .11, SHADE, .09)
                if f == 12:
                    for k in (-1, 0, 1):
                        w.panel(u+k*light/3, z+2.19, .5, .52, ROSE, .11)
        # Two slim ribs keep the three-part rhythm in both meshes.
        low = 4.35 if side == 0 else sill(1)-.2
        high = ARM-.1 if tall else PARAPET-.1
        for k in (-1, 1):
            s = u+k*light/6
            if m.detail:
                pier(m, w, s, low, .17, .2, high-low, STONE, .1)
            else:
                w.panel(s, low, .2, high-low, STONE, .13)
    for j in range(bays+1):
        tall = first <= j <= last
        end = j in (0, bays)
        s = min(max(j*pitch, .42), w.length-.42)
        top = ARM+.45 if tall else PARAPET+.25
        w.box(s, BASE, .92 if not end else .84, .5, top-BASE, STONE, .13)
        if m.detail:
            w.panel(s, 8.4, .34, top-9.2, TRIM, .42)
        cap(m, w, s, top, .78, .95, .1)
    parapet(m, w, .84, first*pitch-.46, SHOULDER, PARAPET, first)
    parapet(m, w, last*pitch+.46, w.length-.84, SHOULDER, PARAPET, bays-last)


def street_front(m, w):
    """Shopfronts, three brass entrances and the traceried lower band."""
    pitch = w.length/7
    for j in range(8):
        s = min(max(j*pitch, .5), w.length-.5)
        pier(m, w, s, BASE, 1.12, .8, 3.72, GRANITE, .2)
        pier(m, w, s, -.85, 1.05, .72, 5.0, STONE, .18)
        # Lower buttresses stop with a gilded finial at the fourth floor.
        pier(m, w, s, 4.15, .8, .7, 3.55, STONE, .27)
        cap(m, w, s, 7.7, .72, 1.25, .3)
        if m.detail:
            x, y = w.xy(s, .3)
            m.column(x, y, 8.9, .14, .24, GILT, 5, .03)
            x, y = w.xy(s, .56)
            m.column(x, y, 1.75, .1, .8, TRIM, 6, .4)
            w.box(s, 2.55, .62, .3, 1.35, TRIM, .58)
    for i in range(7):
        u = (i+.5)*pitch
        width = pitch-1.05
        entry = 2 <= i <= 4
        if entry:
            opening(w, u, -2.55, width, 4.55, warm("b08d55"), .05, .5 if i == 3 else 0)
            w.panel(u, -2.75, width*.8, 2.95, glass("2f2d2a"), .12)
            w.panel(u, .2, width*.86, .32, GILT, .2)
            for k in (-1, 0, 1):
                w.panel(u+k*width*.4, -2.75, .17, 2.95, GILT, .2)
        else:
            w.panel(u, -1.0, width, 2.95, DARK, .05)
            w.panel(u, BASE, width, BASE*-1-1.0, GRANITE, .07)
            if m.detail:
                w.panel(u, -1.0, .1, 2.95, "514b45", .09)
        w.panel(u, 2.2, width, 1.65, ROSE, .1)
        # Pierced balustrade below the third-floor windows.
        w.panel(u, 6.6, width, .8, SHADE, .3)
        if m.detail:
            w.box(u, 2.02, width, .36, .2, TRIM, .18)
            w.box(u, 6.5, width, .42, .14, TRIM, .25)
            w.box(u, 7.32, width, .42, .14, TRIM, .25)
            for k in (-1, 0, 1):
                c = u+k*width/3
                roundel(w, c, 6.98, .34, ROSE, TRIM, .34, .1, 8)
                for sign in (-1, 1):
                    path = [w.pt(c+sign*width/6*(1-2*t*t), 2.22+1.55*t, .17) for t in (0, .5, .8, 1)]
                    for a, b in zip(path, path[1:]):
                        m.wire(a, b, .045, TRIM)
                w.panel(c+width/6, 2.22, .09, 1.6, TRIM, .19)
    w.box(w.length/2, 3.88, w.length+.8, 1.0, .3, TRIM, .28)
    if m.detail:
        # Gilt-roofed stone canopy over the central entrance.
        x, y = w.xy(w.length/2, .95)
        m.column(x, y, 3.0, .12, .75, TRIM, 6, .52)
        m.column(x, y, 3.75, .52, .95, STONE, 6)
        m.column(x, y, 4.7, .6, .12, TRIM, 6)
        m.column(x, y, 4.82, .55, .72, GILT, 6, .04)
    flag(m, w, 3*pitch, ["b8414a", "f4efe3"]*3+["b8414a"], "38507d", 4/7)
    flag(m, w, 4*pitch, ["f4efe3", "b8414a"], "38507d", 1)


def clock_bay(m, w):
    """Only the Seventh Street front has the gilt-ringed, rose-window clock."""
    pitch = w.length/7
    s = w.length/2
    w.box(s, 44.0, pitch-.5, .62, 4.75, STONE, -.02)
    for k in (-1, 1):
        w.box(s+k*pitch/2, 44.0, .88, .85, 5.15, STONE, .13)
        cap(m, w, s+k*pitch/2, 49.15, .85, 1.35, .13)
    w.box(s, 48.72, pitch-.6, .74, .2, TRIM, 0)
    r = 1.24
    roundel(w, s, 46.35, r, washed("eadcbd"), GILT, .36, .15, 24 if m.detail else 12)
    if m.detail:
        def at(a, d):
            return w.pt(s+d*sin(a), 46.35+d*cos(a), .42)
        for i in range(12):
            a = tau*i/12
            m.beam(at(a, r*.7), at(a, r*.84), .05, GILT, 4)
            m.wire(at(a, .22), at(a+tau/24, r*.58), .035, SHADE)
            m.wire(at(a, .22), at(a-tau/24, r*.58), .035, SHADE)
        roundel(w, s, 46.35, .24, SHADE, TRIM, .43, .08, 8)
        for i in range(6):
            x, y = w.xy(s+(i-2.5)*.42, 0)
            m.column(x, y, 48.9, .11, .45, TRIM, 4, .02, phase=pi/4)


def fire_escape(m, w, pitch):
    """Iron stair on the alley side, crossing two of the raised bays."""
    a, b = 4.25*pitch, 5.75*pitch
    for f in range(2, 15):
        z = sill(f)-.2
        if m.detail:
            w.box((a+b)/2, z, b-a, .85, .07, IRON, .85)
            for h in (.5, 1.0):
                m.wire(w.pt(a, z+h, 1.28), w.pt(b, z+h, 1.28), .03, IRON)
            for s in (a, b):
                m.wire(w.pt(s, z, 1.28), w.pt(s, z+1, 1.28), .03, IRON)
        if f < 14:
            p, q = (a+.5, b-.5) if f % 2 else (b-.5, a+.5)
            for d in ((.75, 1.15) if m.detail else (1.0,)):
                m.wire(w.pt(p, z+.05, d), w.pt(q, z+STOREY, d), .055 if m.detail else .1, IRON)


def skylight(m, x, y, z, w, d, rise, tint):
    """Low glazed hip on the penthouse wings."""
    a = [(*p, z) for p in rectangle(x, y, w, d)]
    p, q = (x, y-d/2+w*.35, z+rise), (x, y+d/2-w*.35, z+rise)
    m.tri(a[0], a[1], p, tint)
    m.quad(a[1], a[2], q, p, tint)
    m.tri(a[2], a[3], q, tint)
    m.quad(a[3], a[0], p, q, tint)
    if m.detail:
        for i in range(1, 6):
            t = i/6
            v = y+(t-.5)*(d-w*.8)
            for k in (-1, 1):
                m.wire((x+k*w/2, v, z+.03), (x, v, z+rise+.03), .035, "e5e5de")


def penthouse(m, x, y, shaft):
    south, east, north, west = shaft
    half = 1.5*south.length/7+.2
    wide = 2*east.length/8+.2
    left, bottom = shaft[0].a
    right, top = shaft[1].b
    # Lidar separates the lower north and south roofs from the glazed cross wing.
    m.prism(rectangle(x, y, right-left, 2*wide), SHOULDER, 46.95, STONE, cap="d9d4c8")
    for lo, hi, roof in [(bottom, y-wide, 45.1), (y+wide, top, 46.4)]:
        m.prism(rectangle(x, (lo+hi)/2, 2*half, hi-lo), SHOULDER, roof, STONE, cap="c5bdac")
    for w, n, k in [(south, 7, 2), (east, 8, 2), (north, 7, 2), (west, 8, 2)]:
        p = w.length/n
        parapet(m, w, k*p+.46, w.length-k*p-.46, 45.1, ARM, n-2*k)
    for index, (a, b) in enumerate([
            ((x+half, bottom), (x+half, y-wide)), ((x+half, y-wide), (right, y-wide)),
            ((right, y+wide), (x+half, y+wide)), ((x+half, y+wide), (x+half, top)),
            ((x-half, top), (x-half, y+wide)), ((x-half, y+wide), (left, y+wide)),
            ((left, y-wide), (x-half, y-wide)), ((x-half, y-wide), (x-half, bottom))]):
        w = m.wall(a, b)
        for j in range(2):
            s = w.length*(j+.5)/2
            opening(w, s, 42.4, w.length*.31, 2.35, ROOM if index in (0, 6) and j == 0 else DARK, .05, .4)
            if m.detail:
                for k in (-1, 1):
                    w.box(s+k*w.length*.052, 42.4, .14, .16, 4.9, STONE, .08)
        parapet(m, w, .1, w.length-.1, 45.1, ARM, 2)
        w.box(w.length/2, SHOULDER, .6, .4, ARM+.2-SHOULDER, STONE, .1)
        cap(m, w, w.length/2, ARM+.2, .56, .85, .1)
    skylight(m, left+3.2, y, 47.0, 4.7, 2*wide-1.4, 1.1, "e9e8e2")
    skylight(m, right-3.2, y, 47.0, 4.7, 2*wide-1.4, 1.1, glass("a9c1c8"))


def crown(m, x, y):
    """Elevator storey with tall slots, pierced parapet and equipment above."""
    plan = rectangle(x, y, 10.3, 12.9)
    m.prism(plan, 45.0, 52.35, STONE, cap="bdb6a7")
    for side, w in enumerate(m.walls(plan)):
        p = w.length/4
        for i in range(4):
            u = (i+.5)*p
            opening(w, u, 47.95, p*.62, 3.75, ROOM if (i+side) % 5 == 1 else DARK, .05, .45)
            for k in (-1, 1):
                if m.detail:
                    w.box(u+k*p*.105, 47.95, .2, .18, 3.75, STONE, .09)
                else:
                    w.panel(u+k*p*.105, 47.95, .22, 3.75, STONE, .11)
            if m.detail:
                for k in (-1, 0, 1):
                    roundel(w, u+k*p*.23, 52.95, .28, SHADE, TRIM, .08, .08, 8)
        w.box(w.length/2, 52.35, w.length, .32, 1.2, STONE, -.16)
        for z in (52.2, 53.45) if m.detail else ():
            w.box(w.length/2, z, w.length, .5, .17, TRIM, -.04)
        for j in range(4):
            w.box(j*p, 45.1, .62, .52, 8.75, STONE, .12) if j == 0 else pier(m, w, j*p, 45.1, .62, .52, 8.75, STONE, .12)
            cap(m, w, j*p, 53.85, .66, 1.1, .1)
    m.box(12.5, -27.95, 52.35, 5.4, 9.4, 2.55, SHADE, top="d3cfc4", bottom=False)
    m.box(13.6, -29.3, 54.9, 1.7, 2.2, 1.15, metal("aab0ae"), bottom=False)
    m.column(11.5, -25.6, 54.9, .62, .95, metal("9aa19f"), 8)
    if m.detail:
        m.column(11.5, -25.6, 55.85, .42, .12, "4c5559", 8)
        m.box(11.3, -31.0, 54.9, 1.3, 1.1, .8, metal("b9bdb8"), bottom=False)
    # A slender roof antenna keeps the recorded overall height.
    m.beam((12.6, -28.4, 54.9), (12.6, -28.4, 57.5), .07, "596268", 4)
    m.beam((11.9, -28.4, 56.9), (13.3, -28.4, 56.9), .045, "596268", 4)


def fan(m, x, y, z, r, h):
    m.box(x, y, z, 2*r+.5, 2*r+.5, h, metal("a9aeac"), bottom=False)
    m.column(x, y, z+h, r, .45, metal("c0c4c1"), 12, cap="414b50")


def windows(m, w, z, h, count, width, side, floors=1, step=3.7):
    for f in range(floors):
        for i in range(count):
            s = w.length*(i+.5)/count
            w.panel(s, z+f*step, width, h, ROOM if room(side+4, i, f+3) else DARK, .06)
            if m.detail:
                w.panel(s, z+f*step-.14, width+.24, .14, TRIM, .11)


def garage(m):
    """Pale Motoramp podium, open perimeter deck and an inset covered level."""
    x0, x1, y0, y1 = -24.4, .5, -43.45, -1.2
    plan = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(plan, BASE, 12.8, ashlar("ded3bf"), cap="aaa69d")
    south, _, _, west = m.walls(plan)
    for w in (south, west):
        w.box(w.length/2, 12.8, w.length, .4, 1.4, "ded3bf", -.2)
        w.box(w.length/2, 13.85, w.length+.3, .75, .4, TRIM, .05)
        w.box(w.length/2, 3.25, w.length+.1, .4, .32, TRIM, .1)
    for i in range(5):
        s = south.length*(i+.5)/5
        south.arch(s, -2.35, 3.0, 4.7, DARK, .07, 8 if m.detail else 5)
        if m.detail:
            path = [south.pt(s+1.62*cos(pi*j/8), .85+1.62*sin(pi*j/8), .12) for j in range(9)]
            for a, b in zip(path, path[1:]):
                m.wire(a, b, .11, TRIM)
    # The Colorado Street openings are estimates.
    for f in range(4):
        for i in range(10):
            s = west.length*(i+.5)/10
            z = -1.2 if f == 0 else 1.05+f*3.0
            west.panel(s, z, 2.9, 3.5 if f == 0 else 1.55, "5b5f60", .06)
    cover = rectangle(-13.7, -21.15, 17.6, 39.1)
    m.prism(cover, 12.8, 18.75, "8b8a84", cap=False)
    m.box(-13.7, -21.15, 18.75, 17.9, 39.4, .45, "c9c5ba", top="aeaca4")
    for w in m.walls(cover):
        n = max(3, round(w.length/5))
        for j in range(n+1):
            w.panel(min(max(j*w.length/n, .3), w.length-.3), 12.8, .6, 5.95, "d5cdbc", .08)
        w.panel(w.length/2, 15.75, w.length, .6, "d5cdbc", .1)
    if m.detail:
        for i in range(1, 13):
            m.wire((-22.4, -40.7+i*3.02, 19.23), (-5.0, -40.7+i*3.02, 19.23), .035, "94928b")
        for x, y in [(-17, -31), (-10, -25), (-16, -14), (-9, -8)]:
            m.box(x, y, 19.2, 1.3, .8, .12, "cfccc3", bottom=False)
    m.box(-1.55, -24.85, 12.8, 2.9, 3.2, 3.3, "d8cfbd", top="b6b0a4", bottom=False)


def annexes(m):
    """Separate measured roof levels north of the tower and garage."""
    pale = "ded6c7"
    middle = [(-24.6, -1.2), (.5, -1.2), (10.7, -1.2), (10.7, 15.5), (-24.6, 15.5)]
    m.prism(middle, BASE, 13.4, pale, cap="cbbfa8")
    north = [(-24.6, 15.5), (10, 15.5), (10, 28.5), (5, 28.5), (5, 41.4), (-24.6, 41.4)]
    m.prism(north, BASE, 11.4, "e4ddd0", cap="dedcd5")
    court = [(.5, -15.2), (24.4, -15.2), (24.4, -1.8), (.5, -1.8)]
    m.prism(court, BASE, 12.8, pale, cap="a58e80")
    m.box(11.8, -1.85, 12.8, 16.4, 3.1, 4.0, pale, top="d3cec3", bottom=False)
    m.box(14.2, 1.8, BASE, 7.2, 4.2, 17.2-BASE, pale, top="d3cec3", bottom=False)
    for ring, z in [(middle, 13.4), (north, 11.4), (court, 12.8)]:
        for w in m.walls(ring):
            if w.length > 4:
                w.box(w.length/2, z-.1, w.length, .32, .55, TRIM, -.14)
    walls = m.walls(middle)
    windows(m, walls[4], 1.1, 1.75, 5, 1.7, 0, 3)
    windows(m, walls[2], 5.0, 1.6, 4, 1.7, 1, 2)
    walls = m.walls(north)
    windows(m, walls[5], 4.9, 1.7, 7, 1.8, 2, 2, 3.3)
    windows(m, walls[4], 4.9, 1.7, 8, 1.8, 3, 2, 3.3)
    windows(m, walls[1], 4.9, 1.7, 4, 1.7, 4, 2, 3.3)
    windows(m, walls[3], 4.9, 1.7, 4, 1.7, 5, 2, 3.3)
    windows(m, m.wall((24.4, -15.2), (24.4, -1.8)), 5.0, 1.2, 3, 1.1, 6, 2)
    # Cooling tower, condenser row and stair house seen on the middle roof.
    m.box(-17, 4.8, 13.4, 5.5, 6.4, 2.7, pale, top="d9d6cd", bottom=False)
    fan(m, 1.6, 10.9, 13.4, 1.55, 4.5)
    m.box(1.8, 5.0, 13.4, 5.2, 1.7, 1.2, metal("a9b0b0"), bottom=False)
    m.box(1.8, 2.5, 13.4, 5.2, 1.7, 1.2, metal("a9b0b0"), bottom=False)
    if m.detail:
        for i in range(5):
            m.column(-.3+i*1.05, 5.0, 14.6, .38, .1, "4e595d", 7)
    for x, y in [(-18, 36), (-10, 35.5), (-18.5, 29), (-3, 31.5), (-8, 24.5), (1, 20)]:
        m.box(x, y, 11.4, 1.5, 1.9, 1.1, metal("b7bbb7"), bottom=False)


def build(m):
    x, y = 12.55, -29.1
    garage(m)
    annexes(m)
    plan = rectangle(x, y, 24.1, 27.9)
    m.prism(plan, BASE, SHOULDER, ashlar(STONE), cap="b7ad9b")
    shaft = m.walls(plan)
    for side, (w, bays, middle) in enumerate(zip(shaft, (7, 8, 7, 8), ((2, 5), (2, 6), (2, 5), (2, 6)))):
        shaft_face(m, w, side, bays, middle)
    street_front(m, shaft[0])
    penthouse(m, x, y, shaft)
    clock_bay(m, shaft[0])
    fire_escape(m, shaft[1], shaft[1].length/8)
    crown(m, 12.3, -29.15)
    # Low planting on the documented roof garden. The southeast terrace stays open.
    for dx, dy, n in [(-9, -10.6, 3), (-9, 10.6, 2), (9, 10.6, 3)]:
        m.box(x+dx, y+dy, SHOULDER, 4.1, 1.1, .5, "a88f78", bottom=False)
        for i in range(n):
            m.tree(x+dx+(i-(n-1)/2)*1.35, y+dy, SHOULDER+.45, 1.7+.3*(i % 2), "oak")
    for u, v, z, r in [(x, -45.3, 1.2, 6.5), (x, -44.4, 46.3, 3.2)]:
        m.light(u, v, z, r, "ffdaa3")
