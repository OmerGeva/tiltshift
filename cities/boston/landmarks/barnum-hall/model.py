"""Barnum Hall, Tufts University. Dark rubble museum of 1883 under a flat roof.

Local +Y faces the academic quad. The survey record joins Barnum, its two
wings and Dana Laboratory in one outline, so the attached volumes are here too.
"""
from math import pi, sin, cos
from random import Random
from art import ashlar, glass, pavers, warm, window
from architecture import steps
from details import archway, shrub

PLACE = dict(name="Barnum Hall", group="civic", at=[-71.1206967, 42.40771868], angle=-27.7,
             replace=[[-1, -4.3, 7, 7]], view=[-1.5, -2, 4.5, 19.35, 54, 212], detail=60)

FOOT = -4.2
SLATE = ashlar("767d86")          # Somerville blue slate rubble
FLECKS = ("666e79", "858c94", "8a8987", "6d747e")
FIELD = ashlar("8d8f8a")          # paler mixed fieldstone on Dana
FIELDS = ("a09d95", "7b8584", "a89689", "aaa79d")
VOUSSOIR = "8b9299"
SILL = "8c8d8c"
FASCIA = "c9cac7"
PRECAST = "cdc4b0"
RIB = "ddd5c3"
GRAVEL = "b5aa9b"
MEMBRANE = "959b9d"
FRAME = "2b3135"
DARK = glass("41525e")
LIT = window("4f5b60")
CONCRETE = "bdb8ac"
WHITE = "e3e6e6"


def offset(ring, d):
    """Move every edge of a rectilinear counterclockwise ring inwards by d."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % n]
        dx, dy = 0, 0
        for (p, q), (r, s) in ((a, (x, y)), ((x, y), b)):
            if abs(r-p) > abs(s-q):
                dy = d if r > p else -d
            else:
                dx = -d if s > q else d
        out.append((x+dx, y+dy))
    return out


def block(m, ring, stone, band, roof, rim, fascia, cap=GRAVEL):
    """Stone walls, a plain precast band, and a roof set below its parapet."""
    outer, inner = offset(ring, -.09), offset(ring, .3)
    m.prism(ring, FOOT, band, stone, cap=False)
    m.prism(outer, band, rim, fascia, cap=False)
    n = len(ring)
    for i in range(n):
        j = (i+1) % n
        m.quad((*outer[i], rim), (*outer[j], rim), (*inner[j], rim), (*inner[i], rim), fascia)
        m.quad((*inner[j], roof), (*inner[i], roof), (*inner[i], rim), (*inner[j], rim), fascia)
    if cap:
        m.cap(inner, roof, cap)


def rubble(w, z, top, tints, seed, start=0, end=None, density=.95):
    """Scattered irregular stones, close views only."""
    if not w.model.detail:
        return
    rng = Random(seed)
    end = w.length if end is None else end
    for _ in range(round((end-start)*(top-z)*density)):
        a, b, k = rng.choice(((.4, .2, .1), (.3, .2, -.1), (.2, .2, .1)))
        s = round(rng.uniform(start+a, end-a)*5)/5
        h = round(rng.uniform(z+b, top-b)*5)/5
        w.model.quad(w.pt(s-a, h-b+k, .035), w.pt(s+a-.1, h-b, .035),
                     w.pt(s+a, h+b-k, .035), w.pt(s-a+.1, h+b, .035), rng.choice(tints))


def sash(w, s, z, width, h, pane, bars=1):
    """Dark metal sash set in stone, with one cross bar and a light sill."""
    if w.model.detail:
        w.panel(s, z-.05, width+.16, h+.13, FRAME, .07)
        w.box(s, z-.2, width+.34, .22, .17, SILL, .07)
        w.panel(s, z+h+.08, width+.42, .27, SILL, .06)
    w.panel(s, z, width, h, pane, .1)
    if w.model.detail:
        w.panel(s, z+h*.52, width, .07, FRAME, .125)
        for i in range(bars):
            w.panel(s+width*((i+1)/(bars+1)-.5), z, .055, h, FRAME, .125)


def cluster(w, s, z, count, pitch, width, h, seed):
    """A row of narrow windows between stone mullions."""
    for i in range(count):
        on = (seed*7+i*5) % 11 in (2, 6)
        sash(w, s+(i-(count-1)/2)*pitch, z, width, h, LIT if on else DARK, 0)


def precast(w, start, bays, seed, z=.25, top=9.05, pitch=1.4):
    """Dana's window wall. Three storeys of framed sashes over blank panels."""
    m = w.model
    width = bays*pitch
    mid = start+width/2
    storey = (top-z)/3
    w.panel(mid, z, width+.3, top-z, PRECAST, .06)
    for f in range(3):
        base = z+f*storey
        for i in range(bays):
            on = (seed*5+f*7+i*3) % 13 in (1, 5, 8)
            s = start+(i+.5)*pitch
            w.panel(s, base+1.18, pitch*.68, 1.36, LIT if on else DARK, .1)
            if m.detail:
                w.panel(s, base+.27, pitch*.7, .82, "c1b7a2", .085)
                w.panel(s, base+1.8, pitch*.68, .06, "a99167", .125)
        if m.detail:
            w.box(mid, base-.03, width+.36, .34, .24, RIB, .1)
    for i in range(bays+1) if m.detail else ():
        w.box(start+i*pitch, z, .2, .36, top-z, RIB, .09)


def porch(m):
    """Deep round arch below a stone balcony. The inscription stays blank."""
    left, right, front, back = 3.4, -2.8, 3.3, .5
    c, floor, spring, r, top = 3.1, .95, 3.05, 1.55, 5.35
    w = m.wall((left, front), (right, front))
    n = 10 if m.detail else 6
    # Piers and spandrels leave a real opening.
    for a, b in ((0, c-r), (c+r, w.length)):
        w.panel((a+b)/2, FOOT, b-a, spring-FOOT, SLATE, 0)
        w.panel((a+b)/2, spring, b-a, top-spring, SLATE, 0)
    w.panel(c, FOOT, 2*r, floor-FOOT, SLATE, 0)

    def at(i, out=0, top_edge=False):
        a = pi*i/n
        return w.pt(c-r*cos(a), top if top_edge else spring+r*sin(a), out)
    depth = -1.75
    for i in range(n):
        m.quad(at(i), at(i+1), at(i+1, top_edge=True), at(i, top_edge=True), SLATE)
        m.quad(at(i, depth), at(i+1, depth), at(i+1), at(i), "454b53")
    for s, sign in ((c-r, 1), (c+r, -1)):
        q = [w.pt(s, floor, depth), w.pt(s, floor, 0), w.pt(s, spring, 0), w.pt(s, spring, depth)]
        m.quad(*(q[::-1] if sign > 0 else q), "50565e")
    m.quad(w.pt(c-r, floor, 0), w.pt(c+r, floor, 0), w.pt(c+r, floor, depth), w.pt(c-r, floor, depth), CONCRETE)
    # Glazed doors and the fanlight at the back of the vault.
    w.panel(c, floor, 2*r, spring-floor, warm("6f5a48"), depth)
    for i in range(n):
        m.tri(w.pt(c, spring, depth), at(i+1, depth), at(i, depth), DARK)
    w.panel(c, spring-.1, 2*r, .2, FRAME, depth+.05)
    if m.detail:
        for d in (-1.5, -.78, 0, .78, 1.5):
            w.panel(c+d, floor, .11, spring-floor, FRAME, depth+.05)
        for d in (-.12, .12):
            w.panel(c+d, floor+.9, .05, .7, "c9c4b8", depth+.09)
        archway(w, c, spring, r, .82, .18, VOUSSOIR, "7b828a", .09, 14)
        for a, b in ((0, .65), (5.55, w.length)):
            rubble(w, .2, top, FLECKS, round(a+4), a, b)
    for a, b in (((right, front), (right, back)), ((left, back), (left, front))):
        side = m.wall(a, b)
        side.panel(side.length/2, FOOT, side.length, top-FOOT, SLATE, 0)
        rubble(side, .2, top, FLECKS, round(a[0]+20))
    # Band, posts, squat balusters and coping.
    y = (front+back)/2
    m.box(.3, y+.08, top, 6.5, 2.96, .6, "6d7178", bottom=False)
    z, h = 5.95, .9
    if m.detail:
        for x in (-2.55, .3, 3.15):
            m.box(x, front-.2, z, .72, .5, h, "6a6e74", top=False, bottom=False)
        for lo in (-2.2, .65):
            for i in range(4):
                m.column(lo+.43+i*.5, front-.2, z, .15, h, "777a7d", 6, cap=False)
        for x in (-2.6, 3.2):
            m.box(x, y-.35, z, .4, 1.9, h, "686d74", top=False, bottom=False)
    else:
        m.box(.3, front-.2, z, 6.2, .4, h, "5f646b", top=False, bottom=False)
    m.box(.3, front-.2, z+h, 6.5, .62, .33, "7f8285")
    for x in (-2.6, 3.2):
        m.box(x, y-.3, z+h, .55, 2.0, .33, "7f8285")
    steps(w, c, floor, 3.5, 2.1, .85, CONCRETE, count=5, base=-.5, rails=.62)
    m.light(.3, 4.3, 3.3, 8, "ffbf7c")


def ramp(m):
    """Accessible route that doubles back around a planted bed."""
    path = [((3.4, 1.0), (3.4, 2.5), .95), ((7.4, 1.0), (7.4, 2.5), .75), ((8.9, 1.0), (7.4, 2.5), .7),
            ((8.9, 6.3), (7.4, 4.8), .5), ((4.1, 6.3), (4.1, 4.8), .22)]
    for (a, b, z), (c, d, t) in zip(path, path[1:]):
        m.quad((*b, z), (*d, t), (*c, t), (*a, z), CONCRETE)
        m.quad((*b, -.6), (*d, -.6), (*d, t), (*b, z), "a7a298")
        m.quad((*c, -.6), (*a, -.6), (*a, z), (*c, t), "a7a298")
        if m.detail:
            for p, q in ((b, d), (a, c)):
                if p[1] == q[1] == 1.0:
                    continue
                for h in (.45, .9):
                    m.wire((*p, z+h), (*q, t+h), .03, "c8cccc")
                m.wire((*q, t), (*q, t+.9), .035, "c8cccc")


def front(m):
    """Main elevation of 1883, between the glazed links."""
    w = m.wall((8.5, .5), (-7.6, .5))
    rubble(w, .1, 8.75, FLECKS, 1)
    centre = 8.2
    for i, d in enumerate((-4.75, -1.5, 0, 1.5, 4.75)):
        sash(w, centre+d, 6.45, .95, 2.0, LIT if i == 3 else DARK)
    for d in (-4.85, 4.85):
        s = centre+d
        if m.detail:
            archway(w, s, 2.95, 1.1, .7, .1, VOUSSOIR, "7b828a", .08, 12)
            w.panel(s, .85, 2.2, 2.1, FRAME, .07)
        w.arch(s, .95, 2.1, 3.05, LIT if d > 0 else DARK, .1, 10 if m.detail else 4)
        if m.detail:
            w.panel(s, 2.62, 2.2, .3, SILL, .14)
            w.panel(s, .95, .08, 1.7, FRAME, .14)
            w.box(s, .72, 2.5, .24, .19, SILL, .07)
            # Plain pale lozenge beside each arch.
            q, z = centre+d*.78, 5.5
            m.quad(w.pt(q, z-.25, .06), w.pt(q+.25, z, .06), w.pt(q, z+.25, .06), w.pt(q-.25, z, .06), "bcc3c6")
    # Recessed full-height glazing beside the east wing.
    slot = m.wall((10.5, -.5), (8.5, -.5))
    slot.panel(1, .6, 1.8, 8.0, glass("668c8b"), .06)
    if m.detail:
        for z in (2.9, 4.6, 6.6):
            slot.panel(1, z, 1.8, .12, FRAME, .1)
        slot.panel(1, 4.0, 1.8, .6, PRECAST, .12)


def dana(m):
    ring = [(-29, 4.1), (-26, 4.1), (-26, -1.5), (-7.6, -1.5), (-7.6, 17.5), (-29, 17.5)]
    block(m, ring, FIELD, 9.1, 9.75, 10.22, PRECAST)
    side = m.wall((-7.6, .5), (-7.6, 17.5))
    rubble(side, .1, 9.0, FIELDS, 11, 3.1, density=1.0)
    precast(side, 9.1, 5, 2)
    # Open stair behind three bands of glass, with a red wall inside.
    side.panel(1.52, FOOT, 2.96, 9.1-FOOT, PRECAST, .05)
    for z, h in ((.1, 1.8), (2.6, 2.7), (6.05, 2.5)):
        for i in range(3):
            side.panel(.56+i*.97, z, .89, h, glass("873f3f") if i == 1 else glass("6b7f86"), .1)
    if m.detail:
        for z in (2.7, 6.1):
            m.beam(side.pt(.2, z+.1, .13), side.pt(2.8, z+1.5, .13), .07, "d9dcd8", 4)
    # Plain entry hood.
    door = 6.0
    side.panel(door, .1, 1.9, 2.55, warm("6c5f52"), .1)
    side.box(door, 2.65, 2.7, 1.1, .55, PRECAST, .5)
    for d in (-1.2, 1.2):
        side.box(door+d, -.4, .28, 1.1, 3.1, PRECAST, .5)
    if m.detail:
        for d in (-.93, 0, .93):
            side.panel(door+d, .1, .1, 2.55, FRAME, .14)
        side.panel(door, 2.1, 1.9, .1, FRAME, .14)
    m.light(-6.2, 6.5, 2.4, 6, "ffc88a")
    quad = m.wall((-7.6, 17.5), (-29, 17.5))
    rubble(quad, .1, 9.0, FIELDS, 12, density=.4)
    precast(quad, 1.9, 5, 4)
    precast(quad, 12.5, 5, 7)
    street = m.wall((-29, 17.5), (-29, 4.1))
    rubble(street, -.4, 9.0, FIELDS, 13, density=.4)
    precast(street, 3.2, 5, 5)
    # Roof plant located from the survey returns.
    m.box(-14.5, 8.6, 9.75, .9, 4.8, .45, "575d60", bottom=False)
    m.box(-17.1, 1.5, 9.75, .8, 2.6, .42, "62686b", bottom=False)
    m.box(-25.5, 5.4, 9.75, 1.9, 1.0, .85, WHITE, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(-21.5+(i % 3)*1.35, 5.6+(i//3)*1.3, 9.75, .55, .55, .4, "60666a", bottom=False)


def wings(m):
    block(m, [(-26.2, -16.4), (-10.7, -16.4), (-10.7, -1.5), (-26.2, -1.5)], SLATE, 9.95, 10.9, 11.12, FASCIA)
    block(m, [(10.5, -18), (26.4, -18), (26.4, .3), (10.5, .3)], SLATE, 8.8, 9.98, 10.24, FASCIA)
    faces = [((-26.2, -1.5), (-26.2, -16.4), 3, 4, 9.9, 21), ((-26.2, -16.4), (-12, -16.4), 3, 4, 9.9, 22),
             ((26.4, .3), (10.5, .3), 4, 2, 8.75, 23), ((26.4, -18), (26.4, .3), 4, 3, 8.75, 24),
             ((11.7, -18), (26.4, -18), 3, 3, 8.75, 25)]
    for a, b, groups, count, top, seed in faces:
        w = m.wall(a, b)
        rubble(w, -.6, top, FLECKS, seed, density=.35)
        for g in range(groups):
            s = w.length*(g+.5)/groups
            cluster(w, s, 1.0, count, 1.02, .78, 2.35, seed+g)
            cluster(w, s, 5.15, count, 1.02, .78, 2.75, seed+g+3)
    for x, y, d in ((13.2, -6.6, .7), (13.2, -10, .7), (18.3, -3, .5), (23.7, -10, .5), (19.4, -14.6, .5),
                    (-22.5, -5, .5), (-22.2, -10.4, .5), (-15, -5.3, .5), (-16, -12.4, .8)):
        if m.detail:
            z = 9.98 if x > 0 else 10.9
            m.box(x, y, z, d, d+.35, .3, "5b6164", bottom=False)


def rear(m):
    """Taller lawn side. The ground drops away, exposing the lower level."""
    block(m, [(-12, -26.2), (11.7, -26.2), (11.7, -17.8), (-10.7, -17.8),
              (-10.7, -20), (-12, -20)], SLATE, 8.75, 9.64, 10.0, FASCIA)
    w = m.wall((-12, -26.2), (11.7, -26.2))
    rubble(w, -1.3, 8.7, FLECKS, 31, density=.35)
    for g in range(4):
        s = w.length*(g+.5)/4
        cluster(w, s, -.85, 3, 1.3, .95, 1.1, g+1)
        cluster(w, s, 1.35, 3, 1.3, .95, 2.5, g+4)
        cluster(w, s, 5.1, 3, 1.3, .95, 3.0, g+9)
    for a, b, s in (((-12, -20), (-12, -26.2), 3.1), ((11.7, -26.2), (11.7, -18), 4.1)):
        w = m.wall(a, b)
        rubble(w, -1, 8.7, FLECKS, round(a[1]+80), density=.35)
        cluster(w, s, 1.35, 2, 1.5, .95, 2.5, 3)
        cluster(w, s, 5.1, 2, 1.5, .95, 3.0, 6)


def rooftop(m):
    """Penthouse, ridged skylight and air handler, all placed from lidar."""
    roof, top = 9.64, 13.33
    shell = "c5c0b4"
    pent = [(-10.7, -21.2), (-5.5, -21.2), (-5.5, -17.6), (.4, -17.6), (.4, -4.5), (-10.7, -4.5)]
    m.prism(pent, roof, top-.25, shell, cap=False)
    m.prism(offset(pent, -.1), top-.25, top, "d8d5cc", cap=GRAVEL)
    f = m.wall((.4, -4.5), (-10.7, -4.5))
    if m.detail:
        f.panel(2.0, 11.7, 2.7, 1.15, "6d6a62", .05)
        for i in range(6):
            f.panel(2.0, 11.76+i*.18, 2.6, .08, "a9a498", .08)
        for w in (f, m.wall((.4, -14), (.4, -4.5))):
            for i in range(1, 5):
                w.panel(w.length*i/5, roof+.05, .06, top-roof-.4, "aaa598", .04)
    m.box(-9, -6.3, top, 2.9, 1.4, .75, WHITE, bottom=False)
    m.box(-9.2, -10.8, top, 2.4, 3.4, 1.0, "8f9698", bottom=False)
    m.column(-9.2, -10.8, top+1.0, .8, .28, WHITE, 12 if m.detail else 6)
    m.box(-9.2, -13.6, top, 2.3, 1.2, .5, WHITE, bottom=False)
    # Air handler and its ducts.
    m.box(6.25, -9.3, roof+.25, 8.0, 5.5, 2.85, WHITE)
    for y in (-7.4, -10.6):
        m.box(1.35, y, roof+.6, 1.8, 1.5, 2.2, "ccd2d3")
    m.box(5.45, -5.4, roof, 3.1, 1.5, .8, "a5a79f", bottom=False)
    if m.detail:
        unit = m.wall((10.25, -6.55), (2.25, -6.55))
        for i in range(1, 7):
            unit.panel(8*i/7, roof+.4, .07, 2.5, "aeb6b9", .04)
        for i in range(8):
            m.quad((2.9+i, -12.0, roof+3.13), (3.0+i, -12.0, roof+3.13),
                   (3.0+i, -6.6, roof+3.13), (2.9+i, -6.6, roof+3.13), "c4cbcd")
    # Glazed ridge. The north slope stops at the penthouse.
    ridge, zr = -17.55, 13.2
    pane, bar = "dfe5e3", "f4f4f0"
    a, b, n = -5.5, 10.0, .45
    south, zs, north, zn = -20.3, 11.4, -14.7, 10.8
    m.quad((a, south, zs), (b, south, zs), (b, ridge, zr), (a, ridge, zr), pane)
    m.quad((b, north, zn), (n, north, zn), (n, ridge, zr), (b, ridge, zr), glass("8fa3a6"))
    m.quad((a, south, roof), (b, south, roof), (b, south, zs), (a, south, zs), shell)
    m.quad((b, north, roof), (n, north, roof), (n, north, zn), (b, north, zn), shell)
    for tri in (((b, south), (b, ridge), zs, zr), ((b, ridge), (b, north), zr, zn)):
        p, q, z, t = tri
        m.quad((*p, roof), (*q, roof), (*q, t), (*p, z), shell)
    m.box((a+b)/2, ridge, zr-.03, b-a, .24, .12, bar)
    if m.detail:
        for i in range(17):
            x = a+(b-a-.1)*i/16
            m.quad((x, south, zs+.05), (x+.1, south, zs+.05), (x+.1, ridge, zr+.05), (x, ridge, zr+.05), bar)
            if x > n:
                m.quad((x+.1, north, zn+.05), (x, north, zn+.05), (x, ridge, zr+.05), (x+.1, ridge, zr+.05), bar)


def build(m):
    # Core below the penthouse. Its hidden sides touch the wings.
    core = [(-10.7, -18), (10.5, -18), (10.5, -.5), (8.5, -.5), (8.5, .5), (-7.6, .5), (-7.6, -1.5), (-10.7, -1.5)]
    block(m, core, SLATE, 8.8, 9.64, 10.1, FASCIA, cap=MEMBRANE)
    dana(m)
    wings(m)
    rear(m)
    rooftop(m)
    front(m)
    porch(m)
    ramp(m)
    with m.drape():
        brick = pavers("a9604d")
        m.cap([(-7.4, 4.6), (-3, 4.6), (-3, 3.4), (3.4, 3.4), (3.4, 9.2), (-7.4, 9.2)], .16, brick)
    if m.detail:
        for x, y, r in ((5.2, 3.7, .75), (6.5, 3.6, .65), (-4.6, 1.8, .85), (-5.9, 2.2, .7), (12.5, 1.9, .7),
                        (15.2, 1.8, .6), (18.4, 1.9, .75), (22, 1.8, .65)):
            shrub(m, x, y, .15, r, "577f4c", 8)
