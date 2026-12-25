"""OMA's pair of apartment houses. Local +X follows East 23rd Street toward
Lexington Avenue, local +Y points across 23rd Street."""
from math import pi
from art import glass, window, metal

LOT = [(-19.1, -35.2), (3.7, -35.2), (3.7, -4.7), (26.85, -4.7), (26.85, 25.1), (-19.1, 25.1)]
PLACE = dict(name="121 East 22nd Street", at=[-73.9853745, 40.7393598], angle=-28.94,
             group="building", height=77.7, replace=[LOT],
             view=[6, 4, 34, 18.35, 55, 250])

FRAME, EDGE = "373a40", "42464d"
WHITE, ALU, ROOF = "dcdeda", "cfd4d5", "d9dbd6"
DARK, FACET, LIT = glass("6f8da3"), glass("a3c4d6"), window("596d7c")
GROUND, RISE = 5.2, 3.46
# Distance from the lot corner to the facet along 23rd Street and Lexington.
LOW = [(0, 1.2, 1.2), (2, 5.2, 1), (5, 1, 5.4), (8, 7.4, 1), (11, 1, 1.4), (13, 3.2, 6.2)]
HIGH = [(13, 6, 1), (15, 1, 4.8), (18, 5.6, 1)]


def level(k):
    return 0 if k == 0 else GROUND + RISE*(k-1)


def occupied(face, floor, bay):
    n = (face*7919 + floor*104729 + bay*1299709 + floor*bay*611) & 0xffffffff
    n = ((n ^ (n >> 13))*1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) % 100) < 11


def clip(poly, keep):
    """Keep the part of a polygon where a linear function is positive."""
    out = []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        a, b = keep(p), keep(q)
        if a >= 0:
            out.append(p)
        if a*b < 0:
            t = a/(a-b)
            out.append(tuple(u+(v-u)*t for u, v in zip(p, q)))
    return out


def fan(m, points, paint):
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], paint)


def bays(length, n, narrow, wide):
    """Bay edges. The bays widen toward the prismatic corner."""
    widths = [narrow+(wide-narrow)*i/(n-1) for i in range(n)]
    k, out = length/sum(widths), [0]
    for w in widths:
        out.append(out[-1]+w*k)
    return out


def grid(m, wall, grid_edges, cut, first, last, face, flip):
    """A precast grid that ends on a sloping line at the corner.
    s runs from the party wall to the corner, whichever way the wall turns."""
    length = wall.length

    def limit(k):
        for (a, u), (b, v) in zip(cut, cut[1:]):
            if a <= k <= b:
                return length-(u+(v-u)*(k-a)/(b-a))

    def pt(s, z, out=0):
        return wall.pt(length-s if flip else s, z, out)

    def face_(poly, paint, out):
        if len(poly) > 2:
            fan(m, [pt(s, z, out) for s, z in (poly[::-1] if flip else poly)], paint)

    def bar(s, z, w, h, depth):
        wall.box(length-s if flip else s, z, w, depth*2, h, FRAME)

    for k in range(first, last):
        z, top = level(k), level(k+1)
        a, b = limit(k), limit(k+1)
        face_([(0, z), (a, z), (b, top), (0, top)], FRAME, 0)
        sill, head = (.45, 1.0) if k == 0 else (.42, .42)
        for i, (l, r) in enumerate(zip(grid_edges, grid_edges[1:])):
            pier = .62-.3*i/(len(grid_edges)-2)       # slimmer piers near the corner
            box = [(l+pier, z+sill), (r-pier, z+sill), (r-pier, top-head), (l+pier, top-head)]
            pane = clip(box, lambda p: a+(b-a)*(p[1]-z)/(top-z)-.42-p[0])
            on = occupied(face, k, i)
            face_(pane, LIT if on else DARK, .05)
            if m.detail and len(pane) == 4 and pane == box:
                c = l+pier+(r-l-2*pier)*(.36 if (i+k) % 2 else .64)
                h = top-head-z-sill
                wall.panel(length-c if flip else c, z+sill, .09, h, EDGE, .09)
        if m.detail:
            end = min(a, b)-.3
            bar(end/2, z-.2 if k else 0, end, .4, .2)
    if m.detail:
        for i, s in enumerate(grid_edges[:-1]):
            run = [k for k in range(first, last) if min(limit(k), limit(k+1)) > s+.4]
            while run:
                n = 1
                while n < len(run) and run[n] == run[0]+n:
                    n += 1
                z = level(run[0])
                bar(max(s, .2), z, .4, level(run[n-1]+1)-z, .24)
                run = run[n:]


def corner(m, x, y, keys, first, last, face):
    """Flat glass facets between the two folding lines."""
    north = [(x-a, y, level(k)) for k, a, _ in keys]
    east = [(x, y-b, level(k)) for k, _, b in keys]
    for i in range(len(keys)-1):
        n0, n1, e0, e1 = north[i], north[i+1], east[i], east[i+1]
        if keys[i][1] + keys[i+1][2] > keys[i][2] + keys[i+1][1]:
            tris, ridge = [(e0, n0, e1), (n0, n1, e1)], (n0, e1)
        else:
            tris, ridge = [(e0, n0, n1), (e0, n1, e1)], (e0, n1)
        for j, tri in enumerate(tris):
            for k in range(keys[i][0], keys[i+1][0]):
                z, top = level(k), level(k+1)
                part = clip(clip(list(tri), lambda p: p[2]-z), lambda p: top-p[2])
                if len(part) > 2:
                    fan(m, part, LIT if occupied(face, k, j) else FACET)
        for a, b in ((n0, n1), (e0, e1), ridge, (n1, e1)):
            m.beam(a, b, .27, FRAME, 5 if m.detail else 3)
        if m.detail:
            for k in range(keys[i][0]+1, keys[i+1][0]):
                t = (level(k)-n0[2])/(n1[2]-n0[2])
                z = level(k)
                ends = []                              # slab line across the facets
                for p, q in ((n0, n1), ridge, (e0, e1)):
                    ends.append(tuple(u+(v-u)*t for u, v in zip(p, q))[:2]+(z,))
                m.rail(ends, .13, FRAME, 4)


def court(m, a, b, levels, face, folds):
    """Pale ribbons with bright metal spandrels folding in and out."""
    wall = m.wall(a, b)
    n = max(2, round(wall.length/2.9))
    for k, (z, top) in enumerate(zip(levels, levels[1:])):
        wall.panel(wall.length/2, z, wall.length, top-z, ALU, 0)
        for i in range(n):
            w = wall.length/n
            wall.panel(w*(i+.5), z+1.25, w-.16, top-z-1.65,
                       LIT if occupied(face, k, i) else DARK, .05)
        if m.detail and folds:
            peak = wall.length*(.24+.52*((k*5) % 7)/6)
            out = .55+.3*(k % 3)
            low, high = z-.35, z+1.12
            for s, e, u, v in ((0, peak, .08, out), (peak, wall.length, out, .08)):
                m.quad(wall.pt(s, low, .08), wall.pt(e, low, .08),
                       wall.pt(e, high, v), wall.pt(s, high, u), ALU)
                m.quad(wall.pt(s, high, u), wall.pt(e, high, v),
                       wall.pt(e, high, .02), wall.pt(s, high, .02), WHITE)


def parapet(m, ring, z, paint, h=1.0):
    for wall in m.walls(ring):
        wall.box(wall.length/2, z, wall.length, .3, h, paint, out=-.16)


def planter(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .5, "8a8279")
    m.box(x, y, z+.5, w-.2, d-.2, .55, "5f7a49")


def north_tower(m):
    x0, x1, y0, y1, xc, yc = -19.1, 26.85, -4.7, 25.1, 2., 7.
    for (ex, ny, keys, lo, hi, west) in ((x1, y1, LOW, 0, 13, 10.6), (x1-3, y1-3, HIGH, 13, 18, 12.8)):
        full_n, full_e = bays(x1-x0, 14, 2.5, 4), bays(y1-y0, 9, 2.6, 4)
        inset = x1-ex
        gn = [s for s in full_n if s < ex-x0-1] + [ex-x0]
        ge = [s for s in full_e if s < ny-y0-1] + [ny-y0]
        # Walls run with their outside on the right.
        grid(m, m.wall((ex, ny), (x0, ny)), gn, [(k, a) for k, a, _ in keys], lo, hi, 1, True)
        grid(m, m.wall((ex, y0), (ex, ny)), ge, [(k, b) for k, _, b in keys], lo, hi, 2, False)
        corner(m, ex, ny, keys, lo, hi, 3)
        z, top = level(lo), level(hi)
        stories = [level(k) for k in range(lo, hi+1)]
        court(m, (x0, west), (xc, yc), stories, 4+lo, True)
        court(m, (xc, yc), (xc, y0), stories, 5+lo, True)
        south, party = m.wall((xc, y0), (ex, y0)), m.wall((x0, ny), (x0, west))
        south.panel(south.length/2, z, south.length, top-z, WHITE, 0)
        party.panel(party.length/2, z, party.length, top-z, WHITE, 0)
        if lo:
            for k in range(lo, hi):
                for i, s in enumerate((7.2, 14.8)):
                    south.panel(s, level(k)+1, .9, 1.5, LIT if occupied(6, k, i) else DARK, .05)
        _, a, b = keys[-1]
        ring = [(x0, west), (xc, yc), (xc, y0), (ex, y0), (ex, ny-b), (ex-a, ny), (x0, ny)]
        m.cap(ring, top, ROOF)
        if hi == 18:
            parapet(m, ring, top, FRAME, .8)
        elif m.detail:
            for p, q in ((ring[3], ring[4]), (ring[4], ring[5]), (ring[5], ring[6])):
                m.rail([(*p, top+1), (*q, top+1)], .05, metal("a5acb0"), 4)
            planter(m, x1-1.5, 2, top, 1, 3)
            planter(m, x1-1.5, 11, top, 1, 3)
            planter(m, -8, y1-1.5, top, 4, 1)
    storefront = m.wall((x1-2, y1), (x0, y1))
    storefront.box(storefront.length/2, 4.25, storefront.length, 1.1, .28, FRAME, out=.4)
    avenue = m.wall((x1, y0), (x1, y1-2))
    avenue.box(avenue.length/2, 4.25, avenue.length, 1.1, .28, FRAME, out=.4)

    z = level(18)
    # Lift house, then the taller open cooling screen on a white base.
    m.box(-2, 15.6, z, 10.4, 7, 7.2, FRAME, top=ROOF, bottom=False)
    m.box(9.2, 8.4, z, 10.4, 10.6, 3.2, WHITE, top=ROOF, bottom=False)
    ring = [(4., 3.1), (14.4, 3.1), (14.4, 13.7), (4., 13.7)]
    inner = [(4.35, 3.45), (14.05, 3.45), (14.05, 13.35), (4.35, 13.35)]
    m.prism(ring, z+3.2, 77.7, FRAME, cap=False)
    for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, 77.7), (*b, 77.7), (*d, 77.7), (*c, 77.7), EDGE)
        m.quad((*d, 75.6), (*c, 75.6), (*c, 77.7), (*d, 77.7), EDGE)
    m.cap(inner, 75.6, "8b9295")
    for y in (6.1, 10.7):
        m.column(9.2, y, 75.6, 1.9, 1.25, metal("b8bfc2"), 16 if m.detail else 8, cap="555d63")
    if m.detail:
        for w in m.walls(ring):
            for i in range(5):
                for j in range(4):
                    w.panel(1.1+w.length*.198*i, z+3.65+2.55*j, 1.6, 2.1, "565f67", .05)
        for w in m.walls([(-7.2, 12.1), (3.2, 12.1), (3.2, 19.1), (-7.2, 19.1)]):
            n = 5 if w.length > 8 else 3
            for j in range(2):
                w.row(n, z+.7+3.2*j, 2.5, 1.5, DARK, .4)
        for y in (6.1, 10.7):
            for a in (0, pi/3, 2*pi/3):
                m.box(9.2, y, 76.87, 3.3, .3, .05, "a5adb0", a)
        for x, y in ((-5, 14), (-2.6, 17), (.8, 14.4)):
            m.box(x, y, z+7.2, 1.7, 1.2, 1.1, metal("b8c0c2"))
        for x, y, w, d in ((-13, 18.2, 5, 1.1), (-14, 14.4, 3.6, 1), (19.6, 1, 1.1, 5),
                           (10, -2.6, 6, 1.1), (18, 10, 1.1, 4)):
            planter(m, x, y, z, w, d)
        for x, y in ((-10, 20), (4.5, 19), (18.5, 17)):
            m.box(x, y, z, 2, 1, .9, metal("aeb6b9"))


def south_house(m):
    x0, x1, y0 = -19.1, 3.7, -35.2
    floors = [0, 4.8] + [4.8+3.15*k for k in range(1, 13)]
    back = [(x1, -21.4), (-7.5, -17.6), (x0, -19.6)]
    front, n = m.wall((x0, y0), (x1, y0)), 7
    w = front.length/n
    for k in range(11):
        z, top = floors[k], floors[k+1]
        if k == 0 or not m.detail:
            front.panel(front.length/2, z, front.length, top-z, FRAME, 0)
        for i in range(n):
            l, r = i*w, (i+1)*w
            if k == 0:
                front.panel((l+r)/2, .4, w-.7, 3.5, LIT if i in (2, 5) else DARK, .05)
                continue
            # Neighboring openings taper opposite ways, so the grid ripples.
            up = (i+k) % 2
            lo_l, lo_r = (l+.5, r-1.15) if up else (l+1.15, r-.5)
            hi_l, hi_r = (l+1.15, r-.5) if up else (l+.5, r-1.15)
            glassy = [(lo_l, z+.55), (lo_r, z+.55), (hi_r, top-.6), (hi_l, top-.6)]
            deep = -.55 if m.detail else .05
            m.quad(*[front.pt(s, h, deep) for s, h in glassy],
                   LIT if occupied(8, k, i) else DARK)
            if m.detail:
                outer = [(l, z), (r, z), (r, top), (l, top)]
                mouth = [(l+.22, z+.25), (r-.22, z+.25), (r-.22, top-.25), (l+.22, top-.25)]
                for j in range(4):
                    q = (j+1) % 4
                    m.quad(front.pt(*outer[j]), front.pt(*outer[q]),
                           front.pt(*mouth[q]), front.pt(*mouth[j]), FRAME)
                    m.quad(front.pt(*mouth[j]), front.pt(*mouth[q]),
                           front.pt(*glassy[q], deep), front.pt(*glassy[j], deep), EDGE)
    step, top = floors[11], floors[13]
    for a, b in zip(back, back[1:]):
        court(m, a, b, floors, 9, True)
    for wall, z, t in ((m.wall((x1, y0), back[0]), 0, step), (m.wall(back[2], (x0, y0)), 0, step),
                       (m.wall((x1, -30.4), back[0]), step, top), (m.wall(back[2], (x0, -30.4)), step, top)):
        wall.panel(wall.length/2, z, wall.length, t-z, WHITE, 0)
    m.quad((x0, y0, step), (x1, y0, step), (x1, -30.4, step), (x0, -30.4, step), ROOF)
    court(m, (x0, -30.4), (x1, -30.4), floors[11:], 10, False)
    ring = [(x0, -30.4), (x1, -30.4), *back]
    m.cap(ring, top, ROOF)
    parapet(m, ring, top, WHITE, .7)
    m.box(-9, -24.2, top, 9, 5.6, 3.8, FRAME, top="b9bdbd", bottom=False)
    if m.detail:
        front.box(front.length/2, step, front.length, .25, 1, FRAME, out=-.14)
        front.box(front.length/2, 4.2, 5, 1.6, .25, FRAME, out=.8)
        for x in (-16, -8, 0):
            planter(m, x, -33.9, step, 3.4, 1)
        for x in (-11, -7):
            m.box(x, -24.2, top+3.8, 2, 2.4, .9, metal("aab2b5"))
        m.box(0, -25, top, 1.8, 1.2, 1, metal("aab2b5"))


def garden(m):
    """The real court drops below grade. Here its paving sits at street level."""
    m.prism([(-19.1, -19.6), (-7.5, -17.6), (3.7, -21.4), (3.7, -4.7), (2, -4.7), (2, 7), (-19.1, 10.6)],
            0, .3, "b9b9b2")
    m.box(-9, -9.5, .3, 15, 4.2, .35, "6e8056")
    for w in (m.wall((3.7, -21.4), (3.7, -4.7)), m.wall((-19.1, 10.6), (-19.1, -19.6))):
        w.box(w.length/2, 0, w.length, .25, 3.2, WHITE, out=-.14)
    if m.detail:
        for x in (-14, -9, -4):
            m.tree(x, -9.5, .6, 5.5)
        for x in (-13, -8, -3):
            m.box(x, .5, .3, 2.6, .7, .45, "8a8279")


def build(m):
    north_tower(m)
    south_house(m)
    garden(m)
