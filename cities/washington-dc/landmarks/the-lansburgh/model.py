"""The Lansburgh. A terra-cotta store, two smaller historic fronts and the
gabled brick apartments of 1992 around one raised garden court."""
from math import cos, hypot, pi, sin
from art import (Paint, brick, circle, clear_glass, glass, lit, metal, pavers,
                 rectangle, turf, warm)
from details import shrub

PLACE = dict(
    name='The Lansburgh',
    at=[-77.0224548, 38.8956513],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    clear=[[1.5, -8, 20, 54]],
    view=[4, 2, 16, 17.95, 53, -140],
)

BASE = -2.4
terra = "ebe4d3"
terra_dim = "d8cfbb"
copper = metal("6d9f90")
red = brick("b0603f")
dark_red = brick("7c4035")
umber = brick("8d5140")
buff = brick("d5c19d")
cream = "e6dac0"
stone = "cdbfa5"
rim = "d9d2c6"
roof = "d9d6cb"
bronze = metal("4b4743")
crimson = "8f2536"
panes = [glass("4f6570"), glass("5b727c"), glass("465a66")]
bay_glass = [glass("5b8792"), glass("6a96a0"), glass("51798a")]
lamps = [warm("6a6250"), warm("5f6156")]


def pane(*key):
    """One room in six is lit. The same key gives the same room at any scale."""
    n = 0
    for k in key:
        n = (n*31 + int(k*7)+17) * 2654435761 % 4294967296
        n ^= n >> 15
    return lamps[n % 2] if n % 100 < 17 else panes[n % 3]


def opening(w, s, z, width, h, key, trim=cream, out=.05, lights=2, arch=False):
    """Sash with a pale sill, and mullions close up."""
    tint = pane(*key)
    if arch and w.model.detail:
        crown(w, s, z, width, h, tint, out)
    else:
        w.panel(s, z, width, h-.2*arch, tint, out)
    if w.model.detail:
        w.panel(s, z-.17, width+.24, .17, trim, out+.05)
        for i in range(1, lights):
            w.panel(s+width*(i/lights-.5), z, .11, h*(.93 if arch else 1), trim, out+.035)


def crown(w, s, z, width, h, tint, out, rise=.62):
    """Segmental head. The rise is shallow, unlike a semicircular arch."""
    m = w.model
    n = 5 if m.detail else 2
    w.panel(s, z, width, h-rise, tint, out)
    pts = [w.pt(s+width*(.5-i/n), z+h-rise+rise*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(pts[0], a, b, tint)


def disc(w, s, z, r, tint, trim, out=.06):
    n = 12 if w.model.detail else 6
    for radius, paint, d in ((r*1.36, trim, out), (r, tint, out+.04)):
        at = [w.pt(s+radius*cos(2*pi*i/n), z+radius*sin(2*pi*i/n), d) for i in range(n)]
        for a, b in zip(at[1:], at[2:]):
            w.model.tri(at[0], a, b, paint)


def gable(w, outline, z, thick, paint, trim, back=None):
    """Freestanding shaped parapet. The outline runs along the wall as (s, z)."""
    m = w.model
    for (s, a), (t, b) in zip(outline, outline[1:]):
        if t-s < .01:
            m.quad(w.pt(s, a, 0), w.pt(s, b, 0), w.pt(s, b, -thick), w.pt(s, a, -thick), paint)
            continue
        m.quad(w.pt(s, z, 0), w.pt(t, z, 0), w.pt(t, b, 0), w.pt(s, a, 0), paint)
        m.quad(w.pt(t, z, -thick), w.pt(s, z, -thick), w.pt(s, a, -thick), w.pt(t, b, -thick),
               back or paint)
        # The coping stands proud of both faces.
        m.quad(w.pt(s, a+.12, .2), w.pt(t, b+.12, .2), w.pt(t, b+.12, -thick), w.pt(s, a+.12, -thick), trim)
        if m.detail:
            m.quad(w.pt(s, a-.32, .2), w.pt(t, b-.32, .2), w.pt(t, b+.12, .2), w.pt(s, a+.12, .2), trim)
    for (s, top), d in ((outline[0], 0), (outline[-1], 1)):
        a, b = (w.xy(s, -thick), w.xy(s, 0)) if d == 0 else (w.xy(s, 0), w.xy(s, -thick))
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def arc(a, b, z, rise, n):
    return [(a+(b-a)*i/n, z+rise*sin(pi*i/n)) for i in range(n+1)]


def oriel(w, s, z, floors, step, width, depth, key, paint=rim, front=.66):
    """Canted glass bay, one sash to a side on every floor."""
    m = w.model
    half = width/2
    ring = [w.xy(s-half, -.05), w.xy(s-half*front, depth), w.xy(s+half*front, depth), w.xy(s+half, -.05)]
    top = z+floors*step
    m.prism(ring, z, top, paint)
    if m.detail:
        m.cap(ring[::-1], z, paint)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        f = m.wall(a, b)
        if not m.detail:
            f.panel(f.length/2, z+.62, f.length-.2, floors*step-.86, bay_glass[i], .035)
        for j in range(floors):
            tint = pane(*key, j, i//2)
            if tint not in lamps:
                tint = bay_glass[(i+j) % 3]
            if m.detail or tint in lamps:
                f.panel(f.length/2, z+j*step+.62, f.length-.2, step-.86, tint, .035 if m.detail else .07)
            if m.detail and i == 1:
                f.panel(f.length/2, z+j*step+.62, .09, step-.86, paint, .06)


def balcony(w, s, z, width, depth, green="4d7a66"):
    m = w.model
    w.box(s, z-.42, width, depth, .42, rim, depth/2)
    if m.detail:
        for a, b in (((-.5, 0), (-.5, 1)), ((-.5, 1), (.5, 1)), ((.5, 1), (.5, 0))):
            p, q = w.xy(s+a[0]*width, a[1]*depth), w.xy(s+b[0]*width, b[1]*depth)
            f = m.wall(p, q)
            f.panel(f.length/2, z+.9, f.length, .11, green, .02)
            for i in range(max(2, round(f.length/.5))+1):
                f.panel(f.length*i/max(2, round(f.length/.5)), z, .05, .9, green, .02)


def stack(w, s, z, step, floors, width, h, key, trim=cream, lights=2):
    """A column of sashes. Far away one dark strip backs the same lit rooms."""
    if not w.model.detail:
        w.panel(s, z, width, (floors-1)*step+h, panes[1], .05)
    for j in range(floors):
        if w.model.detail:
            opening(w, s, z+j*step, width, h, (*key, j), trim, lights=lights)
        elif pane(*key, j) in lamps:
            w.panel(s, z+j*step, width, h, pane(*key, j), .08)


def shops(w, a, b, z, h, bay, key, frame=bronze):
    n = max(1, round((b-a)/bay))
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        tint = warm("776547") if (i*3+key) % 4 == 0 else glass("35434a")
        w.panel(s, z, step-.75, h, tint, .06)
        if w.model.detail:
            w.panel(s, z+h*.72, step-.75, .13, frame, .1)
            w.panel(s, z, .1, h*.72, frame, .1)


def store(m):
    """The Milburn and Heister store. Twelve arched bays on 8th Street."""
    m.prism([(-32.3, -37.82), (-15.1, -37.82), (-15.1, 41.07), (-32.3, 41.07)],
            BASE, 27.5, terra, cap=roof)
    west = m.wall((-32.3, 41.07), (-32.3, -37.82))
    north = m.wall((-15.1, 41.07), (-32.3, 41.07))
    for f, w in enumerate((west, north)):
        # E Street has a four-light arch beside a three-light arch.
        bays = [(i*w.length/12+.42, (i+1)*w.length/12-.42, 3) for i in range(12)] if f == 0 else [
            (.65, 9.35, 4), (9.95, 16.55, 3)]
        for i, (a, b, n) in enumerate(bays):
            shops(w, a, b, .55, 3.9, b-a, i+f)
            for j in range(5):
                z = 6.35+j*3.72
                if j == 4:
                    # One arched head spans the group.
                    crown(w, (a+b)/2, z, b-a, 3.45, terra_dim, .05, 1.0)
                if not m.detail:
                    w.panel((a+b)/2, z, b-a-.36, 2.6, panes[j % 3], .08)
                for k in range(n):
                    if not m.detail and pane(f, i, j, k) not in lamps:
                        continue
                    wide = (b-a)/n
                    s = a+wide*(k+.5)
                    edge = abs(k-(n-1)/2) > (.6 if n == 3 else 1.2)
                    w.panel(s, z, wide-.36, 2.55 if j < 4 else 2.42 if edge else 2.95,
                            pane(f, i, j, k), .1)
                if m.detail:
                    w.panel((a+b)/2, z-.72, b-a-.3, .42, terra_dim, .06)
            if m.detail:
                w.box(a-.42, 6, .5, .3, 18.7, terra, .06)
        c = w.length/2
        w.box(c, 5.05, w.length+.5, .8, .55, terra, .16)
        w.box(c, 25.75, w.length+.9, 1.0, .5, terra, .22)
        w.box(c, 26.9, w.length+1.7, 1.7, .6, copper, .5)
        if m.detail:
            n = round(w.length/1.32)
            for i in range(n):
                w.box(w.length*(i+.5)/n, 26.4, .36, .72, .48, terra, .5)
    # Two later storeys stand well behind the cornice.
    m.prism([(-29.3, -37.82), (-9.25, -37.82), (-9.25, 20.9), (-15.1, 20.9), (-15.1, 38), (-29.3, 38)],
            BASE, 35.4, buff, cap=roof)
    for f, w in enumerate((m.wall((-29.3, 38), (-29.3, -37.82)), m.wall((-15.1, 38), (-29.3, 38)))):
        n = 18 if f == 0 else 3
        for i in range(n):
            for j in range(2):
                opening(w, w.length*(i+.5)/n, 28.7+j*3.2, 2.1, 1.95, (9+f, i, j))
        w.box(w.length/2, 35.0, w.length+.3, .45, .75, cream, .06)


def south_block(m):
    """Plainer 8th Street block beside the two-storey neighbor."""
    ring = [(-31.68, -51.05), (-9.29, -51.05), (-9.29, -37.8), (-31.68, -37.8)]
    m.prism(ring, BASE, 34.6, red, cap=roof)
    south, east, _, west = m.walls(ring)
    shops(west, .8, 12.45, .5, 3.7, 3.9, 2)
    west.box(6.62, 4.75, 13.25, .5, .5, cream, .1)
    for j in range(9):
        z = 5.95+j*3.12
        for i in range(4):
            opening(west, 1.85+i*3.18, z, 1.75, 1.95, (20, i, j), arch=j == 8)
        # The lower neighbor hides the first floors of the south wall.
        if z > 14:
            for i in range(5):
                opening(south, 2.4+i*4.4, z, 1.8, 1.95, (21, i, j))
    for i in range(3):
        stack(east, 2.4+i*4.2, 5.95, 3.12, 9, 1.8, 1.95, (22, i))
    for z in (14.65, 24.0, 30.3):
        for w in (west, south, east):
            w.panel(w.length/2, z, w.length, .3, cream, .05)
    for w in (west, south):
        w.box(w.length/2, 34.3, w.length+.4, .6, .9, cream, .1)
    gable(east, [(0, 35.2)]+arc(1, 12.25, 35.2, 2.1, 8 if m.detail else 5)+[(13.25, 35.2)],
          34.5, .5, red, cream)


def busch(m):
    """Red 1890 offices with a canted centre, and the dark addition on top."""
    m.prism([(-15.1, 38), (-15.1, 20.9), (13.1, 20.9), (13.1, 38)], BASE, 35.4, buff, cap=roof)
    m.prism([(6.74, 37.5), (6.74, 40.3), (5.4, 40.3), (5.4, 40.62), (-2.52, 40.62), (-3.59, 41.89),
             (-8.25, 41.89), (-9.41, 40.62), (-14.1, 40.62), (-14.1, 40.1), (-15.1, 40.1), (-15.1, 37.5)],
            BASE, 26.9, dark_red)
    bay = m.wall((-3.59, 41.89), (-8.25, 41.89))
    sides = [m.wall((5.4, 40.62), (-2.52, 40.62)), m.wall((-9.41, 40.62), (-14.1, 40.62))]
    cants = [m.wall((-2.52, 40.62), (-3.59, 41.89)), m.wall((-8.25, 41.89), (-9.41, 40.62))]
    for w, k, n in ((bay, 0, 2), (sides[0], 1, 4), (sides[1], 2, 2)):
        shops(w, .3, w.length-.3, .5, 3.7, 3.6, k)
        for j in range(5):
            z = 6.05+j*4.05
            for i in range(n):
                s = w.length*(i+.5)/n
                if j < 3:
                    opening(w, s, z, 1.25, 2.6, (30+k, i, j), "a87362", lights=1, arch=True)
                elif m.detail:
                    w.arch(s, z, 1.25, 2.75, pane(30+k, i, j), .05, 6)
                    w.panel(s, z-.17, 1.5, .17, "a87362", .1)
                else:
                    w.panel(s, z, 1.25, 2.5, pane(30+k, i, j), .05)
            if m.detail:
                w.panel(w.length/2, z-.72, w.length, .26, "a87362", .06)
    for w, k in zip(cants, (3, 4)):
        stack(w, w.length/2, 6.05, 4.05, 5, .85, 2.5, (30+k,), "a87362", lights=1)
    for w in (*sides, bay, *cants):
        w.box(w.length/2, 26.2, w.length+.24, .55, .85, "8f5243", .12)
    gable(bay, [(0, 27.05), (bay.length/2, 28.7), (bay.length, 27.05)], 26.9, .5, dark_red, "a87362")
    m.box(-4.1, 38.65, 26.9, 21.6, 3.1, 8.1, umber, top=roof)
    w = m.wall((6.7, 40.2), (-14.9, 40.2))
    for j in range(2):
        for i in range(6):
            opening(w, 1.8+3.6*i, 28.65+j*3.35, 1.9, 2.0, (36, i, j), stone)
    w.box(w.length/2, 34.75, w.length+.2, .5, .5, stone, .08)


def corner(m):
    """The 1918 five-and-dime front under a red-brick apartment gable."""
    north = m.wall((34.81, 41.33), (6.74, 41.33))
    east = m.wall((34.81, 20.2), (34.81, 41.33))
    m.prism([(6.74, 21.2), (28, 21.2), (28, 12), (34.81, 12), (34.81, 41.33), (6.74, 41.33)], BASE, 10.3, stone, cap=roof)
    for f, w in enumerate((north, east)):
        n = 5 if f == 0 else 4
        step = w.length/n
        shops(w, .2, w.length-.2, .5, 3.2, step/1.5, f, metal("aeb0ad"))
        w.box(w.length/2, 3.85, w.length+.5, .95, .34, metal("9ca0a0"), .22)
        w.panel(w.length/2, 4.19, w.length, .82, crimson, .12)
        w.box(w.length/2, 5.02, w.length+.3, .5, .28, cream, .1)
        for i in range(n):
            for k in range(3):
                w.panel(step*(i+.5)+(k-1)*step*.27, 5.55, step*.25, 2.05, pane(40+f, i, k), .06)
            w.box(step*i+.35, 5.3, .7, .3, 4.3, stone, .06)
            if m.detail:
                w.panel(step*(i+.5), 8.05, step-1.3, .72, cream, .06)
                w.panel(step*(i+.5), 8.95, step-1.3, .3, "b9a98d", .06)
        w.box(w.length/2, 9.85, w.length+.8, .9, .55, cream, .2)
    # The top storey retreats behind the 7th Street cornice.
    ring = [(7.1, 21.2), (34.35, 21.2), (34.35, 40.95), (7.1, 40.95)]
    m.prism(ring, 10.3, 32.2, red, cap=roof)
    m.box(19.3, 30.8, 32.2, 24.4, 19.0, 3.2, red, top=roof)
    north = m.wall((34.35, 40.95), (7.1, 40.95))
    east = m.wall((34.35, 21.2), (34.35, 40.95))
    for f, (w, n) in enumerate(((north, 6), (east, 4))):
        step = w.length/n
        for j in range(7):
            z = 11.0+j*3.05
            for i in range(n):
                wide = 3.2 if (i+f) % 2 == 0 else 2.2
                opening(w, step*(i+.5), z, wide, 1.95, (43+f, i, j), lights=3 if wide > 3 else 2,
                        arch=j == 0 or (f == 1 and j == 6))
                if m.detail and j % 2 and j < 6:
                    w.panel(step*(i+.5), z+1.97, wide, .9, rim, .045)
            if m.detail and j:
                w.panel(w.length/2, z-.52, w.length, .16, cream, .035)
    east.box(east.length/2, 32.0, east.length+.6, 1.1, .75, cream, .3)
    n = 14 if m.detail else 7
    gable(north, [(0, 33.6), (1.2, 33.6)]+arc(1.2, 26.05, 33.6, 5.0, n)+[(26.05, 33.6), (27.25, 33.6)],
          32.1, .6, red, cream)
    for i, s in enumerate((5.2, 9.4, 13.62, 17.85, 22.05)):
        opening(north, s, 33.0, 1.9, 1.85, (46, i))
    disc(north, 13.62, 36.7, .62, panes[0], cream)


def tower(m):
    """Pale half-octagon over the theatre door, with an oversailing flat cap."""
    ring = [(29.5, 11.6), (33.0, 11.6), (35.5, 14.1), (35.5, 18.3), (33.0, 20.8), (29.5, 20.8)]
    m.prism(ring, BASE, 39.6, buff, cap=roof)
    for i, w in enumerate(m.walls(ring)[:5]):
        c = w.length/2
        for j in range(11):
            z = 5.0+j*3.08
            if i in (0, 4) and z < 32:
                continue
            for s in ((c-1.02, c+1.02) if i == 2 else (c,)):
                opening(w, s, z, 1.55, 1.95, (153+i, s, j), rim, lights=1)
            if m.detail and j:
                w.panel(c, z-.55, w.length, .15, "83505a", .03)
    big = [(29.0, 10.8), (33.3, 10.8), (36.3, 13.8), (36.3, 18.6), (33.3, 21.6), (29.0, 21.6)]
    m.prism(ring, 39.6, 40.2, cream, cap=False, roof=big)
    m.prism(big, 40.2, 40.75, cream, cap=roof)
    # Blank rounded marquee. No lettering.
    x, y = 34.9, 16.2
    n = 20 if m.detail else 8
    m.column(x, y, 4.3, 3.1, .3, bronze, n, cap=False)
    m.column(x, y, 4.6, 3.0, 1.35, lit("eee6d2"), n, cap=False)
    m.column(x, y, 5.95, 3.15, .35, bronze, n, 2.6)
    m.cap(circle(x, y, 3.1, n)[::-1], 4.3, warm("80633c"))
    door = m.walls(ring)[2]
    door.panel(door.length/2, .1, 3.3, 3.5, warm("7d6546"), .06)
    m.light(37.2, 16.2, 3.4, 7, "ffc57e")


def pavilion(m, y0, y1, k, peak, stacks, columns):
    """One gabled 7th Street house front with paired glass oriels."""
    x = 33.9
    m.prism([(31.2, y0), (x, y0), (x, y1), (31.2, y1)], BASE, 32.0, red, cap=roof)
    w = m.wall((x, y0), (x, y1))
    c, width = w.length/2, w.length
    m.box(31.4, (y0+y1)/2, 32.0, 3.6, width-1.4, 3.2, red, top=roof)
    shops(w, .5, width-.5, .5, 3.1, 3.7, k, metal("55786d"))
    w.box(c, 3.85, width-.4, .7, .3, bronze, .2)
    for z in (4.6, 5.5, 6.4, 7.3):
        if m.detail:
            w.panel(c, z, width, .27, cream, .04)
    w.box(c, 8.45, width+.1, .35, .32, cream, .06)
    for i, s in enumerate(stacks):
        oriel(w, c+s, 5.1, 8, 3.05, 2.7, 1.0, (60+k, i))
        opening(w, c+s, 29.95, 2.0, 1.85, (61+k, i, 9), rim)
        balcony(w, c+s, 29.6, 2.3, .85)
    for i, s in enumerate(columns):
        for j in range(8):
            z = 5.45+j*3.05
            if j == 1:
                disc(w, c+s, z+1.0, .78, pane(70+k, i, j), cream)
            else:
                opening(w, c+s, z, 1.95, 1.95, (70+k, i, j), arch=j == 7)
        opening(w, c+s, 29.95, 1.7, 1.85, (71+k, i, 9))
    # Curved shoulders rise to a short pointed crown.
    q = width/2
    outline = [(0, 32.8), (.18*q, 32.8), (.3*q, 34.0), (.48*q, 34.9), (.66*q, 35.4),
               (q, peak), (1.34*q, 35.4), (1.52*q, 34.9), (1.7*q, 34.0), (1.82*q, 32.8), (2*q, 32.8)]
    gable(w, outline, 32.0, .6, red, cream)
    disc(w, c, 34.3, .85, panes[1], cream)
    if m.detail:
        # Pale brick crosses scattered through the gable.
        for r in range(3):
            for i in range(-4, 5):
                s, z = c+(i+(r % 2)*.5)*1.55, 32.35+r*1.0
                if abs(s-c) > (.74-.17*r)*q or hypot(s-c, z-34.3) < 1.6:
                    continue
                w.panel(s, z, .54, .18, cream, .03)
                w.panel(s, z-.18, .18, .54, cream, .034)


def seventh(m):
    m.prism([(13.1, -45), (31.5, -45), (31.5, 21.3), (13.1, 21.3)], BASE, 35.4, buff, cap=roof)
    pavilion(m, 1.74, 11.75, 1, 37.9, (-1.6, 1.6), (-3.9, 3.9))
    pavilion(m, -26.4, -8.27, 2, 38.4, (-6.9, -3.9, 3.9, 6.9), (-1.2, 1.2))
    pavilion(m, -45, -28.1, 3, 38.1, (-6.3, -3.4, 3.4, 6.3), (-1.1, 1.1))
    # Balconies hang in the recesses between the houses.
    entry = m.wall((31.5, -8.27), (31.5, 1.74))
    for j in range(9):
        z = 5.4+j*3.05
        for i, s in enumerate((2.6, 7.4)):
            opening(entry, s, z, 2.3, 2.15, (80, i, j), rim)
        balcony(entry, 5, z-.15, 7.6, 1.35)
    entry.panel(5, .2, 6.2, 3.3, warm("7d6546"), .06)
    slot = m.wall((31.5, -28.1), (31.5, -26.4))
    stack(slot, .85, 5.0, 3.05, 10, 1.1, 2.0, (81,), rim, lights=1)
    # Glazed entrance canopy in the surveyed projection.
    m.box(35.1, -3.2, 3.75, 7.2, 3.65, .16, metal("8b9698"), top=clear_glass("a9c4c6"))
    for y in (-4.8, -1.6) if m.detail else ():
        m.column(38.4, y, BASE, .09, 3.75-BASE, bronze, 6, cap=False)
    m.light(36, -3.2, 3.2, 5, "ffd09a")
    # Party wall over the older neighbor to the south.
    south = m.wall((13.1, -45), (33.9, -45))
    for j in range(6):
        for i in range(4):
            opening(south, 3.2+4.8*i, 16.6+j*3.05, 1.8, 1.95, (83, i, j))
    gable(south, [(0, 35.4)]+arc(1.2, 17.2, 35.4, 2.2, 8 if m.detail else 5)+[(18.4, 35.4)],
          35.3, .5, buff, cream)


def court(m):
    """Raised garden. Bay centres follow the surveyed court wall."""
    deck = 3.6
    west = m.wall((-9.25, -37.8), (-9.25, 20.9))
    east = m.wall((13.1, 20.9), (13.1, -45))
    north = m.wall((-9.25, 20.9), (13.1, 20.9))
    for k, (w, at) in enumerate(((west, [-34.8, -27.2, -20.3, -13.2, -9.2, 4.9, 12.0]),
                                 (east, [11.5, 7.8, .9, -7.3, -14.0, -18.4, -25.4, -36.6]))):
        spots = sorted((y+37.8 if k == 0 else 20.9-y) for y in at)
        for i, s in enumerate(spots):
            oriel(w, s, deck+.2, 10, 3.05, 2.7, .95, (90+k, i), cream, .6)
        for i, (a, b) in enumerate(zip([0]+spots, spots+[w.length])):
            if b-a < 5.2:
                continue
            c = (a+b)/2
            stack(w, c, deck+.75, 3.05, 10, 1.8, 2.0, (92+k, i), rim)
            for j in range(1, 10):
                if m.detail and i % 2:
                    balcony(w, c, deck+.6+j*3.05, 2.5, 1.05)
    for i, s in enumerate((3.5, 7.4, 11.2, 15.0, 18.9)):
        if i % 2:
            oriel(north, s, deck+.2, 10, 3.05, 2.6, .9, (94, i), cream, .6)
        else:
            stack(north, s, deck+.75, 3.05, 10, 1.7, 2.0, (95, i), rim)
    gable(north, [(4.6, 35.4)]+arc(4.6, 17.8, 35.4, 1.5, 8 if m.detail else 4)[1:], 35.3, .4, buff, cream)
    # Corner stair turret at the southeast end of the court.
    turret = circle(12.9, -32.1, 2.15, 8, pi/8)
    m.prism(turret, BASE, 36.4, buff, cap=cream)
    for i in (3, 4):
        f = m.walls(turret)[i-1]
        for j in range(10):
            f.panel(f.length/2, deck+.75+j*3.05, .95, 2.0, pane(96, i, j), .04)

    paving = pavers("a9674f")
    m.box(1.93, -7.5, BASE, 22.36, 56.8, deck-BASE, "b59f80", top=paving, bottom=False)
    lawn = turf("6c9150")
    # Lawn in the north, a square bed in the middle and a fountain to the south.
    k = 16 if m.detail else 8
    oval = [(2+4.3*cos(2*pi*i/k), 5.6+5.6*sin(2*pi*i/k)) for i in range(k)]
    m.prism(oval, deck, deck+.14, lawn)
    for x in (-6.4, 10.2):
        for y, d in ((9.5, 17), (-9.5, 11.5), (-22, 10)):
            m.box(x, y, deck, 3.4, d, .55, "bca98c", top=turf("56793f"), bottom=False)
    m.box(1.9, 17.6, deck, 12, 4.6, .45, "bca98c", top=turf("56793f"), bottom=False)
    m.box(1.9, -10, deck, 3.8, 3.4, .35, "bca98c", top=lawn, bottom=False)
    m.column(1.9, -21.2, deck, 2.0, .6, cream, k, cap=Paint("6fb0bd", 68))
    if m.detail:
        m.column(1.9, -21.2, deck+.6, .3, .7, cream, 8, .55)
    m.box(1.9, -28.5, deck, 10.5, 1.4, 1.2, "bca98c", top=turf("4f7440"))
    # White pergola on the arc recorded in the canopy survey.
    n = 14 if m.detail else 6
    cx, cy = 1.8, 5.6
    posts = [pi*(.245+.51*i/n) for i in range(n+1)]
    for r in (8.0, 9.9) if m.detail else (9,):
        for a, b in zip(posts, posts[1:]):
            m.beam((cx+r*cos(a), cy+r*sin(a), 6.45), (cx+r*cos(b), cy+r*sin(b), 6.45), .13 if m.detail else .3, "f3efe4", 4)
    for i, a in enumerate(posts):
        if m.detail:
            m.beam((cx+7.6*cos(a), cy+7.6*sin(a), 6.65), (cx+10.3*cos(a), cy+10.3*sin(a), 6.65), .07, "f3efe4", 4)
        if m.detail and i % 3 == 0:
            for r in (8.0, 9.9):
                m.column(cx+r*cos(a), cy+r*sin(a), deck, .15, 2.85, "f3efe4", 5, cap=False)
    for x, y, h in ((-5.6, 17.2, 5.2), (9.6, 17.0, 5.0), (-6.2, -15.6, 5.6), (10.1, -16.2, 5.3),
                    (-6.3, -26.0, 4.6), (9.8, -25.4, 4.9)):
        m.tree(x, y, deck+.4, h)
    if m.detail:
        for x in (-6.4, 10.2):
            for y in (2.8, 7.5, 12.2, -6, -10.5, -20.5):
                shrub(m, x, y, deck+.5, .95, "557d45", 7)
    m.light(1.9, -10, deck+2.2, 8, "ffcf96")
    m.light(1.9, 9, deck+2.4, 8, "ffcf96")


def plant(m):
    """Open-topped equipment wells joined by stair and lift houses."""
    z = 35.4
    screen = "aaa79d"
    # The wells stand toward the court side of both long wings.
    for x, runs, houses in ((-17, ((14.5, 25), (-16, 18)), ((29.5, 5.5), (-2.8, 6), (-28.2, 6.5))),
                            (20.5, ((10.5, 21), (-19.5, 21)), ((25, 6.5), (-4.5, 7), (-33, 4.6)))):
        for y, length in runs:
            outer = rectangle(x, y, 4.6, length)
            inner = rectangle(x, y, 4.1, length-.5)
            m.sides(outer, z, outer, z+2.3, screen)
            m.sides(inner[::-1], z+.1, inner[::-1], z+2.3, "8a8882")
            m.cap(outer, z+2.3, "c9c6bc", [inner[::-1]])
            m.cap(inner, z+.1, "77766f")
            m.box(x, y+length*.05, z+.1, 2.5, length*.32, 1.75, "a9b2b3", bottom=False)
            if m.detail:
                m.box(x, y-length*.36, z+.1, 2.6, length*.16, 1.5, "b9a77f", bottom=False)
                for i in range(6):
                    m.box(x, y+length*(.05+.32*((i+.5)/6-.5)), z+1.85, 2.3, .16, .07, "6f7a7c", bottom=False)
                for i in range(4):
                    m.column(x+(i % 2-.5)*1.7, y+length*.33+(i//2-.5)*1.7, z+.1, .66, 1.5, "8d9696", 8,
                             cap="4a5254")
        for y, length in houses:
            m.box(x+.4, y, z, 6.8, length, 2.9, "c1bdb1", top="aeaca4", bottom=False)
        # White ducts follow the wells toward the street.
        d = -4.6 if x < 0 else 4.6
        if m.detail:
            m.box(x+d, -2, z+.25, .65, 54, .55, "eceae3", bottom=False)
            for i in range(9 if x > 0 else 4):
                m.box(x+d*(1.36 if x > 0 else .82), 20-i*(5.3 if x > 0 else 13), z+.25,
                      3.0 if x > 0 else 1.7, .55, .5, "eceae3", bottom=False)
    for x, y in ((-24.5, -21.5), (20, -38.8)):
        m.box(x, y, z, 2.6, 4.3, 1.5, "d3d5d0", bottom=False)
        if m.detail:
            for dx in (-.62, .62):
                for dy in (-1, 1):
                    m.column(x+dx, y+dy, z+1.5, .5, .12, "4a5254", 8)
    m.box(1, 30.3, z+.25, 27, .75, .6, "eceae3", bottom=False)
    if m.detail:
        for x in (-6, -1, 5, 9):
            m.box(x, 26.4, z, 1.3, .9, .7, "9a9a94", bottom=False)


def build(m):
    store(m)
    south_block(m)
    busch(m)
    corner(m)
    tower(m)
    seventh(m)
    court(m)
    plant(m)
