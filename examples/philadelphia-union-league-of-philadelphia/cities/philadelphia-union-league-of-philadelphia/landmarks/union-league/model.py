"""The Union League clubhouse, from Broad Street through to 15th Street.

The survey was read on the block's own axes: u runs toward Broad Street and
v toward Sansom Street. at() turns those into model metres, Broad Street on -Y.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, lit, metal, shingle, standing_seam, warm


def at(u, v):
    return v-29.5, -(u+9)


def area(u0, v0, u1, v1):
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]


PLACE = dict(name="Union League of Philadelphia", at=[-75.16499939, 39.95002516],
             group="attraction", angle=80.9, view=[0, -36, 9, 18.45, 54, -112], detail=70,
             replace=[[at(-70.4, 13.2), at(7.2, 13.2), at(7.2, 13.7), at(44.4, 13.7), at(44.4, 25.5),
                       at(48.8, 25.5), at(48.8, 34), at(44.4, 34), at(44.4, 45), at(21, 45),
                       at(21, 45.8), at(-70.4, 45.8)]],
             lot=dict(ground=[at(-73.8, 12.4), at(51, 12.4), at(51, 46.6), at(-73.8, 46.6)], surface="plaza"))

BRICK = brick("ad5a43")
BROWN = "8a6f61"
BROWN_LIGHT = "9d8272"
GROOVE = "6b554b"
SLATE = shingle("66717a")
LEAD = metal("89938f")
IRON = metal("33363a")
FLAT = "a39f95"
LIME = ashlar("ddcfb8")
LIME_EDGE = "e8dcc6"
LIME_SHADE = "b9aa92"
COPPER = standing_seam("8fa496")
COPPER_EDGE = metal("9db3a3")
MEMBRANE = "d5d5cf"
STUCCO = "d6cbb6"
PLANT = metal("a9afb0")
DARK = glass("3b454e")
ROOM = warm("a99676")


def block(m, u0, v0, u1, v1, z0, z1, tint, top=None):
    m.prism(area(u0, v0, u1, v1), z0, z1, tint, cap=top)


def pane(seed):
    """The same few rooms are occupied at both levels of detail."""
    return ROOM if (seed*37+seed*seed*11) % 23 < 5 else DARK


def bars(face, s, z, w, h, tint, out, sash=.52):
    face.panel(s, z, .09, h, tint, out)
    face.panel(s, z+h*sash, w, .09, tint, out)


def opening(face, s, z, w, h, seed, stone, hood=0, arch=False, sill=True, out=.24):
    m = face.model
    tint = pane(seed)
    if arch and m.detail:
        face.arch(s, z-.05, w+.62, h+.36, stone, out-.08, 6)
        face.arch(s, z, w, h, tint, out, 6)
    else:
        if m.detail:
            face.panel(s, z-.05, w+.62, h+.38, stone, out-.08)
        face.panel(s, z, w, h, tint, out)
    if m.detail:
        bars(face, s, z, w, h, stone, out+.07)
        if sill:
            face.box(s, z-.27, w+.8, .34, .22, stone, .13)
        if hood:
            face.box(s, z+h+.3, w+.95, .62, .24, stone, .24)
        if hood == 2:      # shallow pediment
            a, b, c = face.pt(s-w/2-.45, z+h+.54, .4), face.pt(s+w/2+.45, z+h+.54, .4), face.pt(s, z+h+1, .4)
            a2, b2, c2 = (face.pt(t, zz, 0) for t, zz in ((s-w/2-.45, z+h+.54), (s+w/2+.45, z+h+.54), (s, z+h+1)))
            m.tri(a, b, c, stone)
            m.quad(a, c, c2, a2, stone)
            m.quad(c, b, b2, c2, stone)


def dormer(face, s, z, w, h, seed, body, cover, front, back):
    """A window house on a mansard with a segmental hood. front/back are depths."""
    m = face.model
    mid, depth = (front+back)/2, front-back
    face.box(s, z, w, depth, h, body, mid, top=False)
    n = 6 if m.detail else 2
    rise, half = w*.24, w/2+.2
    arc = [(s+half*cos(pi*i/n), z+h+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(face.pt(a, za, front+.2), face.pt(b, zb, front+.2), face.pt(b, zb, back), face.pt(a, za, back), cover)
        m.tri(face.pt(s, z+h, front+.2), face.pt(a, za, front+.2), face.pt(b, zb, front+.2), body)
    face.panel(s, z+.3, w*.56, h-.42, pane(seed), front+.05)
    if m.detail:
        bars(face, s, z+.3, w*.56, h-.42, body, front+.09)
        m.quad(face.pt(s-half, z+h, back), face.pt(s+half, z+h, back),
               face.pt(s+half, z+h, front+.2), face.pt(s-half, z+h, front+.2), body)


def cornice(m, ring_at, z, h, reach, tint, top=None, gap=1.1, skip=(), opening=None):
    """Stepped cornice. ring_at(d) is the wall outline pushed out by d."""
    for i, face in enumerate(m.walls(ring_at(reach*.35))):
        face.panel(face.length/2, z, face.length, h*.5, STUCCO if opening and i in skip else tint, 0)
    outer = ring_at(reach)
    if not opening:
        m.prism(outer, z+h*.5, z+h, tint, cap=False, bottom=True)
    m.cap(outer, z+h, top or tint, [opening] if opening else ())
    if opening:
        for i, face in enumerate(m.walls(outer)):
            face.panel(face.length/2, z+h*.5, face.length, h*.5, STUCCO if i in skip else tint, 0)
        m.cap([(x, y) for x, y in outer][::-1], z+h*.5, tint, [opening])
    if not m.detail:
        return
    for i, face in enumerate(m.walls(ring_at(reach*.35))):
        if i in skip:
            continue
        n = max(1, round(face.length/gap))
        for k in range(n):
            face.box((k+.5)*face.length/n, z+h*.24, gap*.36, reach*.5, h*.26, tint, reach*.22, top=False)


def grow(u0, v0, u1, v1):
    return lambda d: area(u0-d, v0-d, u1+d, v1+d)


def pier(face, s, z, w, h, out=.16):
    """Rusticated brownstone strip."""
    face.box(s, z, w, .5, h, BROWN_LIGHT, out-.25)
    if face.model.detail:
        n = round(h/.62)
        for i in range(1, n):
            face.panel(s, z+h*i/n, w, .08, GROOVE, out+.07)


def parapet(m, a, b, z, h, tint, shade, step=3.1):
    """Stone balustrade between two (u, v) points, with sunk panels."""
    face = m.wall(at(*a), at(*b))
    face.box(face.length/2, z, face.length, .34, h, tint)
    if m.detail:
        n = max(1, round(face.length/step))
        for i in range(n):
            s = (i+.5)*face.length/n
            face.panel(s, z+h*.25, face.length/n-.75, h*.48, shade, .21)
            face.box(i*face.length/n, z, .5, .5, h+.1, tint)
        face.box(face.length-.2, z, .5, .5, h+.1, tint)


def cresting(m, a, b, z, h=.95):
    p, q = at(*a), at(*b)
    for k in (.12, h*.8):
        m.wire((*p, z+k), (*q, z+k), .035, IRON)
    if m.detail:
        length = abs(a[0]-b[0])+abs(a[1]-b[1])
        n = round(length/1.1)
        for i in range(n+1):
            x, y = (s+(t-s)*i/n for s, t in zip(p, q))
            m.wire((x, y, z), (x, y, z+h+(.2 if i % 3 == 0 else 0)), .032, IRON)


# ---- 1865 house on Broad Street ------------------------------------------

def basement(face, places, z=.9):
    for i, s in enumerate(places):
        if face.model.detail:
            face.arch(s, z-.08, 1.75, 1.95, BROWN_LIGHT, .3, 6)
        face.arch(s, z, 1.25, 1.6, DARK, .37, 6 if face.model.detail else 2)


def old_house(m):
    walls = grow(12, 20.3, 43, 38.8)
    m.prism(walls(.22), -.4, 3.3, BROWN, cap=BROWN_LIGHT)
    m.prism(walls(0), 3.3, 14, BRICK, cap=False)
    m.prism(walls(.1), 9.05, 9.5, BROWN, bottom=True)
    cornice(m, walls, 13.7, 1.3, .95, BROWN, FLAT, 1, skip=(3,))
    south, east, north, _ = m.walls(walls(0))
    # Broad Street. Two bays either side of the projecting middle.
    for i, s in enumerate((2.5, 5, 13.7, 16.2)):
        opening(east, s, 4.6, 1.35, 3.1, 11+i, BROWN_LIGHT, hood=2)
        opening(east, s, 10.1, 1.35, 2.75, 17+i, BROWN_LIGHT, hood=1)
    basement(east, (2.8, 15.7))
    for s in (.65, 17.85):
        pier(east, s, 3.3, 1.2, 10.4)
    for j, face in enumerate((south, north)):
        for i, k in enumerate((2.6, 6.9, 11.4, 15.9, 20.4, 24.9)):
            if j == 0 and 10 < 31-k-.8 < 18:   # behind the lift tower
                continue
            s = 31-k if j == 0 else k
            opening(face, s, 10.1, 1.25, 2.6, 31+i+j*7, BROWN_LIGHT, hood=1)
        pier(face, 30.35 if j == 0 else .65, 9.5, 1.2, 4.2)
        pier(face, 21.4 if j == 0 else 9.4, 9.5, .7, 4.2)

    # Middle bay with its taller roof
    bay = grow(42.6, 26.4, 44.3, 33.2)
    m.prism(bay(0), 0, 14, BRICK, cap=False)
    front = m.walls(bay(0))[1]
    for s in (.65, 6.15):
        pier(front, s, 3.6, 1.2, 10.1)
    cornice(m, bay, 13.7, 1.32, .92, BROWN, BROWN_LIGHT, 1, skip=(3,))
    opening(front, 3.4, 10.2, 1.7, 2.75, 5, BROWN_LIGHT, hood=1)
    front.panel(3.4, 3.7, 2.2, 4, IRON, .12)
    front.panel(3.4, 6.3, 1.9, 1.2, lit("eebd78"), .17)

    # Slate mansard, iron cresting and flat roof
    m.prism(area(11.4, 19.75, 43.55, 39.35), 15, 18.35, SLATE, cap=FLAT, roof=area(11.8, 21.2, 42, 37.9))
    block(m, 11.7, 21, 42.2, 38.1, 18.35, 18.9, BROWN, FLAT)
    m.prism(area(38.5, 26, 44.85, 33.6), 15.02, 19.35, SLATE, cap=False, roof=area(38.7, 26.9, 43.5, 32.7))
    block(m, 38.6, 26.7, 43.7, 32.9, 19.35, 19.95, BROWN, FLAT)
    for a, b in (((13, 21.2), (38.6, 21.2)), ((42, 21.2), (42, 26.7)), ((42, 32.9), (42, 37.9)), ((38.6, 37.9), (13, 37.9)),
                 ((38.6, 21.2), (42, 21.2)), ((42, 37.9), (38.6, 37.9))):
        cresting(m, a, b, 18.9)
    for a, b in (((38.7, 26.9), (43.5, 26.9)), ((43.5, 26.9), (43.5, 32.7)), ((43.5, 32.7), (38.7, 32.7))):
        cresting(m, a, b, 19.95)
    for a, b in (((12, 19.75), (23, 19.75)), ((28.6, 19.75), (43.5, 19.75)), ((43.5, 19.75), (43.5, 26)),
                 ((44.9, 26), (44.9, 33.6)), ((43.5, 33.6), (43.5, 39.35)), ((43.5, 39.35), (21, 39.35))):
        parapet(m, a, b, 15, .78, BROWN_LIGHT, GROOVE)
    broad = m.wall(at(43.3, 20), at(43.3, 39.1))
    for i, s in enumerate((2.6, 5, 14.1, 16.5)):
        dormer(broad, s, 15.2, 1.75, 2.35, 51+i, BROWN_LIGHT, LEAD, .05, -1.4)
    dormer(m.wall(at(44.7, 26), at(44.7, 33.6)), 3.8, 15.2, 2.3, 3, 58, BROWN_LIGHT, LEAD, .02, -1.5)
    s_roof, n_roof = m.wall(at(12, 20.1), at(43, 20.1)), m.wall(at(43, 39), at(12, 39))
    for i, u in enumerate((40.6, 35.4, 30, 26.2, 22.2, 17.4)):
        dormer(n_roof, 43-u, 15.2, 1.6, 2.15, 61+i, BROWN_LIGHT, LEAD, 0, -1.35)
        if not 21 < u < 30.5:
            dormer(s_roof, u-12, 15.2, 1.6, 2.15, 71+i, BROWN_LIGHT, LEAD, 0, -1.35)
    for v in (20.65, 38.45):
        for u in (38, 32.9, 19.6, 15):
            block(m, u-.62, v-.45, u+.62, v+.45, 15, 20.4, BRICK, BROWN)
            block(m, u-.74, v-.57, u+.74, v+.57, 20.4, 20.75, BRICK, GROOVE)


def wing(m, u0, v0, u1, v1, top, street, places, seed):
    """Low brick range. street is the wall index facing Sansom or Moravian."""
    outline = grow(u0, v0, u1, v1)
    m.prism(outline(.2), -.4, 3.3, BROWN, cap=BROWN_LIGHT)
    m.prism(outline(0), 3.3, top-1, BRICK, cap=False)
    cornice(m, outline, top-1.05, 1.05, .6, BROWN, FLAT, .95)
    face = m.walls(outline(0))[street]
    basement(face, places)
    for i, s in enumerate(places):
        opening(face, s, 4.6, 1.25, min(2.95, top-6.1), seed+i, BROWN_LIGHT, hood=1)
    return face


def low_ranges(m):
    # Broad Street ends of the two side ranges
    for south, v0, v1, seed in ((True, 14.2, 20.3, 80), (False, 38.8, 44.3, 90)):
        side = 0 if south else 2
        face = wing(m, 32.6, v0, 43.8, v1, 9, side, (3, 7.7), seed)
        for s in (.6, 5.4, 10.6):
            pier(face, s, 3.3, 1.05, 4.65)
        front = m.walls(area(32.6, v0, 43.8, v1))[1]
        opening(front, front.length/2, 4.6, 1.5, 3, seed+4, BROWN_LIGHT, hood=2)
        basement(front, (front.length/2,))
        for s in (.6, front.length-.6):
            pier(front, s, 3.3, 1.05, 4.65)
        out = v0-.25 if south else v1+.25
        inner = v1 if south else v0
        corner, back = (44.05, out), (32.4, out)
        if south:
            parapet(m, back, corner, 9, .8, BROWN_LIGHT, GROOVE)
            parapet(m, corner, (44.05, inner), 9, .8, BROWN_LIGHT, GROOVE)
        else:
            parapet(m, corner, back, 9, .8, BROWN_LIGHT, GROOVE)
            parapet(m, (44.05, inner), corner, 9, .8, BROWN_LIGHT, GROOVE)
    wing(m, 21, 38.8, 32.6, 44.1, 9, 2, (2, 5.8, 9.6), 100)
    wing(m, 21, 14.5, 32.6, 20.3, 7.2, 0, (1.2, 10.4), 106)
    wing(m, 7.4, 14.1, 21, 20.3, 9, 0, (2.2, 5.2, 8.2, 11.2), 110)

    # Two-storey block on Sansom Street and the links to the later building
    tall = grow(9.7, 38.8, 20.8, 45.4)
    m.prism(tall(.18), -.4, 3.3, BROWN, cap=BROWN_LIGHT)
    m.prism(tall(0), 3.3, 13.8, BRICK, cap=False)
    cornice(m, tall, 13.7, 1.1, .65, BROWN, FLAT, .95, skip=(0,))
    for k, places in ((1, (3.4,)), (2, (2.2, 5.5, 8.8)), (3, (3.2,))):
        face = m.walls(tall(0))[k]
        for i, s in enumerate(places):
            opening(face, s, 10, 1.25, 2.6, 121+k*5+i, BROWN_LIGHT, hood=1)
            if k == 2:
                opening(face, s, 4.7, 1.25, 2.8, 131+i, BROWN_LIGHT, hood=1)
    block(m, 6.9, 19.2, 12, 38.8, 0, 15.1, BRICK, FLAT)
    block(m, 6.9, 23.5, 12, 27.3, 15.1, 18.4, BROWN, FLAT)
    block(m, 6.9, 38.8, 9.7, 44.6, 0, 8.6, BRICK, FLAT)

    # Lift tower on the Moravian Street side
    lift = grow(23.5, 15.8, 28.4, 21.2)
    m.prism(lift(0), 6.8, 23.4, BRICK, cap=False)
    cornice(m, lift, 23.2, 1.1, .4, BROWN, FLAT, 1)
    block(m, 25.7, 18.2, 27, 19.4, 24.3, 27.3, BRICK, BROWN)
    block(m, 21.8, 23.6, 27.8, 28, 18.9, 23, PLANT, FLAT)
    if m.detail:
        for k in (0, 1, 3):
            face = m.walls(lift(0))[k]
            for z in (12, 16.4, 20):
                face.panel(face.length/2, z, 1, 1.9, DARK, .08)
        for u, v in ((17.8, 30), (31.2, 31.7), (33.4, 27.4)):
            block(m, u-.9, v-.7, u+.9, v+.7, 18.9, 19.9, PLANT)


def swept_stair(m, turn):
    """One arm of the double stair, a quarter ellipse down to the pavement."""
    steps = 15 if m.detail else 6
    mid = 29.8

    def path(t, off):
        # Offset the centre line by its own normal
        a = t*pi/2
        du, dv = 4.7*sin(a), 3.6*cos(a)
        size = (du*du+dv*dv)**.5
        return at(45.5+4.7*(1-cos(a))-off*dv/size, mid+turn*(3.7+3.6*sin(a)+off*du/size))

    for i in range(steps):
        a, b = i/steps, (i+1)/steps
        z = 3.5*(1-(i+1)/(steps+1))
        tread = [path(a, -1.05), path(b, -1.05), path(b, 1.05), path(a, 1.05)]
        if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(tread, tread[1:]+tread[:1])) < 0:
            tread.reverse()
        m.prism(tread, 0, z, BROWN_LIGHT)
    n = 10 if m.detail else 5
    for off in (-1.2, 1.2):
        for i in range(n):
            a, b = i/n, (i+1)/n
            za, zb = 3.5*(1-a), 3.5*(1-b)
            for lo, hi, half in ((None, .3, .15), (.82, 1.05, .2)):
                ring = [path(a, off-half), path(b, off-half), path(b, off+half), path(a, off+half)]
                top = [za+hi, zb+hi, zb+hi, za+hi]
                low = [0]*4 if lo is None else [za+lo, zb+lo, zb+lo, za+lo]
                if sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(ring, ring[1:]+ring[:1])) < 0:
                    ring, top, low = ring[::-1], top[::-1], low[::-1]
                for k in range(4):
                    if k in (0, 2):
                        j = (k+1) % 4
                        m.quad((*ring[k], low[k]), (*ring[j], low[j]), (*ring[j], top[j]), (*ring[k], top[k]), BROWN_LIGHT)
                m.quad(*[(*p, t) for p, t in zip(ring, top)], BROWN_LIGHT)
            if m.detail:
                for t in (.25, .75):
                    x, y = path((i+t)/n, off)
                    z = 3.5*(1-(i+t)/n)
                    m.column(x, y, z+.28, .1, .56, BROWN_LIGHT, 5, cap=False)
        x, y = path(1, off)
        m.box(x, y, 0, .62, .62, 1.4, BROWN_LIGHT)


def portico(m):
    u0, u1, v0, v1 = 44.3, 48.6, 26.3, 33.3
    block(m, u0, v0, u1, v1, -.4, 3.5, BROWN, BROWN_LIGHT)
    face = m.walls(area(u0, v0, u1, v1))[1]
    face.arch(3.5, 0, 1.5, 2.6, IRON, .08, 6 if m.detail else 2)
    for s in (.55, 6.45):
        pier(face, s, 0, .95, 3.3)
    # Paired columns carry the balcony
    for v in (26.9, 28.1, 31.5, 32.7):
        x, y = at(46.4, v)
        m.column(x, y, 3.5, .3, 5, BROWN, 12 if m.detail else 6, .25, cap=False)
        if m.detail:
            m.box(x, y, 3.5, .74, .74, .35, BROWN_LIGHT)
            m.box(x, y, 8.15, .72, .72, .35, BROWN_LIGHT)
    for v in (26.9, 32.7):
        x, y = at(44.55, v)
        m.box(x, y, 3.5, .7, .5, 5, BROWN)
    deck = grow(44.3, 26.5, 46.8, 33.1)
    cornice(m, deck, 8.5, 1.1, .5, BROWN, BROWN_LIGHT, .8, skip=(3,))
    for low, a, b in ((9.6, (44.4, 26.2), (47.1, 26.2)), (9.6, (47.1, 26.2), (47.1, 33.4)), (9.6, (47.1, 33.4), (44.4, 33.4)),
                      (3.5, (48.4, 26.5), (48.4, 33.1))):
        side = m.wall(at(*a), at(*b))
        side.box(side.length/2, low, side.length, .3, .18, BROWN_LIGHT)
        side.box(side.length/2, low+.72, side.length, .34, .18, BROWN_LIGHT)
        for s in (0, side.length):
            side.box(s, low, .46, .46, 1, BROWN_LIGHT)
        if m.detail:
            n = round(side.length/.42)
            for i in range(1, n):
                m.column(*side.xy(i*side.length/n), low+.18, .1, .54, BROWN_LIGHT, 5, cap=False)
    for v in (26.7, 32.9):
        x, y = at(48.2, v)
        m.column(x, y, 4.4, .07, 1.9, IRON, 6)
        m.column(x, y, 6.3, .16, .62, lit("ffc676"), 6, .26)
        m.column(x, y, 6.92, .3, .25, IRON, 6, .05)
        m.light(x, y, 6.6, 6.5, "ffc27a")
    swept_stair(m, 1)
    swept_stair(m, -1)
    # Bare raking flagstaffs on the balcony
    for v in (27, 32.6):
        x, y = at(46.9, v)
        tip = at(51, v+(.5 if v > 30 else -.5))
        m.beam((x, y, 10.2), (*tip, 12.7), .07, metal("d8d6cf"), 5, .04)


def statues(m):
    """Plain figures standing for the two regimental memorials of 1898 and 1908."""
    for u, v in ((47.3, 41.2), (47.3, 17.8)):
        x, y = at(u, v)
        m.box(x, y, 0, 2, 2, .4, "a09a8f")
        m.box(x, y, .4, 1.2, 1.2, 1.5, "aaa398")
        tint = metal("4b5148")
        n = 8 if m.detail else 5
        m.column(x, y, 1.9, .3, 1, tint, n, .24, cap=False)
        m.column(x, y, 2.9, .24, .75, tint, n, .3)
        m.column(x, y, 3.65, .15, .3, tint, n)
        if m.detail:
            m.column(x, y, 3.95, .17, .28, tint, n)
            m.beam((x+.36, y-.2, 1.9), (x+.36, y-.2, 3.7), .04, tint, 4)


def flag(m):
    x, y = at(39.4, 28.4)
    m.column(x, y, 19.9, .1, 11.2, metal("d8d6cf"), 6, .06)
    # An outdoor flag, simplified to stripes and a plain blue field.
    def p(s, z):
        return (x+.1-s*.25, y+s, z-.12*s+.13*sin(s*2.4))
    red, white, blue = "b4383d", "eeeae0", "33466f"
    n = 7 if m.detail else 3
    cut = 1.3
    for i in range(n):
        z0, z1 = 28.9+1.9*i/n, 28.9+1.9*(i+1)/n
        for a, b in ((0, cut), (cut, 2.1), (2.1, 3)):
            tint = blue if a == 0 and i >= n//2 else (red if i % 2 == 0 else white)
            q = [p(a, z0), p(b, z0), p(b, z1), p(a, z1)]
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)


# ---- 1911 building on 15th Street ----------------------------------------

W, S, E, N = -70, 13.5, 6.9, 45.5


def stone_face(face, bays, seed, west=False):
    m = face.model
    L = face.length
    if m.detail:
        for z in (.55, 1.1, 1.65, 2.2):
            face.panel(L/2, z, L+.4, .07, LIME_SHADE, .26)
        for i in range(8):
            face.panel(L/2, 3.35+i*.56, L, .07, LIME_SHADE, .09)
        for s in (1, L-1):
            for i in range(22):
                face.panel(s, 9.2+i*.63, 2, .07, LIME_SHADE, .09)
        face.box(L/2, 19.35, L, .3, .32, LIME_EDGE, .04)
    for i in range(bays):
        s = 1.6+(L-3.2)*(i+.5)/bays
        k = seed+i*4
        if west and i == bays//2:
            for z, h, w in ((9.3, 3.7, 1.6), (15.4, 2.6, 1.3), (20.4, 1.9, 1.15)):
                opening(face, s, z, w, h, k+int(z), LIME_EDGE, hood=1 if z < 20 else 0)
            continue
        face.panel(s, .75, 1.35, 1.45, IRON, .3)
        opening(face, s, 3.5, 1.7, 3.1, k, LIME_EDGE, arch=True)
        opening(face, s, 9.3, 1.6, 3.7, k+1, LIME_EDGE, hood=1)
        opening(face, s, 15.4, 1.3, 2.6, k+2, LIME_EDGE)
        opening(face, s, 20.4, 1.15, 1.9, k+3, LIME_EDGE, sill=False)
        if m.detail:
            face.box(s, 6.55, .42, .4, .75, LIME_EDGE, .12)         # keystone
            face.box(s, 8.5, 2.3, .4, .52, LIME_SHADE, .1)          # blind balustrade
            face.box(s, 14.85, 1.9, .55, .2, LIME_EDGE, .25)
            face.panel(s, 15.4, 1.35, .75, IRON, .36)


def annex(m):
    body = grow(W, S, E, N)
    m.prism(area(W-.22, S-.22, E, N+.22), -.4, 2.75, LIME, cap=LIME_EDGE)
    m.prism(area(W-.42, S-.42, E, N+.42), 7.75, 8.25, LIME_EDGE, bottom=True)
    south, east, north, west = m.walls(body(0))
    for face in (south, north, west):
        face.panel(face.length/2, 2.75, face.length, 21.2, LIME, 0)
    east.panel(east.length/2, 0, east.length, 25, STUCCO, 0)
    stone_face(south, 11, 200)
    stone_face(north, 11, 260)
    stone_face(west, 5, 320, True)
    for i, s in enumerate((5.5, 11.5, 20, 26)):        # sparse rear openings
        opening(east, s, 20.4, 1.2, 1.9, 350+i, LIME_EDGE)
    def lip(d):
        return area(W-d, S-d, E+.06, N+d)

    wells = [area(-59, 28.7, -39.8, 31.9), area(-25, 28.2, -1.8, 31.9)]
    outer, crown = area(-69.6, 13.9, 6.9, 45.1), area(-66.8, 16.1, 6.7, 43.1)
    cornice(m, lip, 23.1, 1.9, .95, LIME_EDGE, COPPER_EDGE, 1.35, skip=(1,), opening=outer)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*outer[i], 25), (*outer[j], 25), (*crown[j], 29.9), (*crown[i], 29.9), STUCCO if i == 1 else COPPER)
    m.cap(crown, 29.6, MEMBRANE, wells)
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
        rim = m.wall(crown[a], crown[b])
        rim.box(rim.length/2, 29.55, rim.length, .4, .6, COPPER_EDGE if a != 1 else STUCCO, -.2)
    for ring, floor, tint in zip(wells, (17, 20.4), ("c9ccc8", "88877f")):
        m.sides(ring[::-1], floor, ring[::-1], 29.6, "c6bfb0")
        m.cap(ring, floor, tint)
    # Glazed lantern low in the western well, two bridges across the eastern one
    ridge = at(-58.4, 30.3), at(-40.4, 30.3)
    a, b, c, d = area(-58.4, 28.9, -40.4, 31.7)
    m.quad((*a, 17.2), (*b, 17.2), (*ridge[1], 18.3), (*ridge[0], 18.3), glass("8fa9b8"))
    m.quad((*c, 17.2), (*d, 17.2), (*ridge[0], 18.3), (*ridge[1], 18.3), glass("8fa9b8"))
    for u in (-17.6, -9.6):
        block(m, u-.5, 28.2, u+.5, 31.9, 24.4, 25.3, MEMBRANE)
    for i, u in enumerate((-66.4+6.8*k+3 for k in range(11))):
        dormer(m.wall(at(u-1.2, 14.2), at(u+1.2, 14.2)), 1.2, 25.3, 2, 2.4, 401+i, COPPER_EDGE, COPPER_EDGE, 0, -1.3)
        dormer(m.wall(at(u+1.2, 44.8), at(u-1.2, 44.8)), 1.2, 25.3, 2, 2.4, 421+i, COPPER_EDGE, COPPER_EDGE, 0, -1.3)
    for i, v in enumerate((18.4, 23.95, 29.5, 35.05, 40.6)):
        dormer(m.wall(at(-69.2, v+1.2), at(-69.2, v-1.2)), 1.2, 25.3, 2, 2.4, 441+i, COPPER_EDGE, COPPER_EDGE, 0, -1.5)
    annex_roof(m)


def fan(m, u, v, z, r):
    x, y = at(u, v)
    m.column(x, y, z, r, .45, metal("868d8f"), 12 if m.detail else 8, cap=IRON)


def annex_roof(m):
    z = 29.6
    # Survey-height plant spine, stair heads and the boiler flue
    block(m, -37.6, 19.3, -29.6, 42.2, z, 32.9, "c5c4bd", MEMBRANE)
    block(m, -36.2, 26.7, -32.4, 38.3, 32.9, 36.3, PLANT, "888d8c")
    block(m, -35.6, 21.4, -29.8, 26.2, 32.9, 35.2, LIME_SHADE, MEMBRANE)
    x, y = at(-34.2, 23.9)
    m.column(x, y, 35.2, 1.45, 9.8, brick("9b7a67"), 16 if m.detail else 8, 1.3, cap=IRON)
    block(m, -27.4, 33.1, -19.4, 38.4, z, 33, "cfcdc4", MEMBRANE)
    block(m, -26, 34.5, -23.2, 37, 33, 34.6, PLANT)
    for v0, v1 in ((19.6, 23.4), (36.4, 40.4)):
        block(m, .8, v0, 6.6, v1, z, 33.8, STUCCO, MEMBRANE)
    for v in (28.7, 34.9):
        fan(m, -34.3, v, 36.3, 1.5)
    # Smaller plant seen in the 2025 overhead. Heights here are estimates.
    block(m, -16, 35.5, -6.4, 38.4, z+.4, z+1.9, PLANT)
    block(m, -49.5, 24.4, -39, 25.7, z+.3, z+1.4, metal("66859f"))
    for u, v, w, d, h in ((-46, 37.5, 1.7, 5.4, 1.5), (-42.5, 37.5, 2, 6.5, 1.8), (-50, 34.9, 1.5, 3.2, 1.3),
                          (-55, 39.7, 2.2, 1.6, 1.2), (-26.5, 25.2, 5, 1.8, 1.7)):
        block(m, u-w/2, v-d/2, u+w/2, v+d/2, z, z+h, PLANT)
    if m.detail:
        for i in range(6):
            for v in (36.2, 37.7):
                fan(m, -15.2+i*1.6, v, z+1.9, .55)
        for u, v in ((-60, 38), (-52, 20.5), (-47, 20), (-13, 21), (-22, 20), (-6, 26)):
            block(m, u-.5, v-.5, u+.5, v+.5, z, z+.9, PLANT)


def west_door(m):
    """Columned frontispiece on 15th Street with a blank frieze."""
    face = m.wall(at(W, N), at(W, S))
    s = face.length/2
    for t in (-2.35, 2.35):
        face.box(s+t, 1.3, 1.5, 1.4, 5.3, LIME, .5)
        x, y = face.xy(s+t, 1.45)
        m.column(x, y, 1.3, .46, 5.3, LIME_EDGE, 12 if m.detail else 6, .4)
        if m.detail:
            for z in (2, 3.1, 4.2, 5.3):
                m.column(x, y, z, .53, .5, LIME_EDGE, 12)
    face.arch(s, 1.3, 2.9, 5, IRON, .1, 8 if m.detail else 3)
    face.panel(s, 1.35, 1.7, 2.35, warm("b98a55"), .16)
    face.box(s, 6.6, 6.5, 2.2, 1, LIME_EDGE, .85)
    face.box(s, 7.6, 7.3, 2.7, .45, LIME_EDGE, .95)
    face.box(s, 8.05, 6.3, .35, .95, LIME_EDGE, 1.85)
    for t in (-3, 3):
        face.box(s+t, 8.05, .4, 1.9, .95, LIME_EDGE, .95)
    for i in range(6):
        face.box(s, 0, 3.6, 4-.42*i, .22*(i+1), LIME_SHADE, (4-.42*i)/2-.2)
    for t in (-2.6, 2.6):
        face.box(s+t, 0, .9, 3.5, 1.35, LIME, 1.75)
        x, y = face.xy(s+t, 2.9)
        m.column(x, y, 1.35, .35, .55, LIME_EDGE, 8, .6, cap="566b43")
        m.light(*face.xy(s+t, 2.9), 3.2, 5, "ffc27a")
    for lo, hi in ((.4, s-3.1), (s+3.1, face.length-.4)):
        face.box((lo+hi)/2, 0, hi-lo, .35, .85, LIME, 2.9)


def build(m):
    annex(m)
    west_door(m)
    old_house(m)
    low_ranges(m)
    portico(m)
    statues(m)
    flag(m)
