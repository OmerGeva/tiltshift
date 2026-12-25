"""Ray and Maria Stata Center. Tilting brick and metal towers around a raised brick terrace."""
from math import cos, sin, radians, sqrt, floor
import numpy as np
import mapbox_earcut as earcut
from art import (brick, metal, glass, warm, pavers, silvered, circle, edges)

PLACE = dict(name="Ray and Maria Stata Center", group="civic", order=30,
             at=[-71.09048624, 42.36170687], angle=0, view=[-8, -6, 14, 17.75, 56, -28],
             # Two survey fragments sit wholly inside the site. The rest of the
             # outline is joined to the main MIT buildings, so only it is clipped.
             replace=[[4.1, -26.9, 5, 5], [-20.8, -20, 5, 5]],
             buildingCut=[[(-79.6, -6.6), (-67.6, -32.8), (-46, -26), (-40, 14), (-62, 12)],
                          [(-68.2, -32), (-54, -52), (-24, -58), (-8, -58), (-8, -30), (-40, -10)],
                          [(-46, -26), (-30, -36), (54, -12), (54, 48), (-20, 48), (-46, 18)]],
             clear=[[13, -39, 8, 8], [28, -42, 8, 8], [10, 46, 6, 6], [-5, -53, 5, 5]], detail=90)

BRICK = brick("c98352")
BRICK_LOW = brick("bd774a")
STEEL = metal("a3abb2")
PALE = metal("bcc3c8")
DULL = metal("8f979c")
YELLOW = metal("f3b916")
MIRROR = silvered("a9bccb")
ROOF = "d8d7d1"
PLANT = "bdbfbc"
DECK = pavers("cda182")
SKY = glass("4b6272")
PANE = glass("405262")
LIT = warm("ffd58a")
FRAME = "dcdedd"
SILLS = [1.9] + [6.6+4.1*i for i in range(8)]


def zs(ring, z):
    return [(*p, h) for p, h in zip(ring, z if isinstance(z, (list, tuple)) else [z]*len(ring))]


def loft(m, low, z0, high, z1, paint, roof=ROOF):
    """Each corner can lean and end at its own height. Rings run counterclockwise."""
    a, b = zs(low, z0), zs(high, z1)
    for (p, q), (s, t) in zip(edges(a), edges(b)):
        m.quad(p, q, t, s, paint)
    if roof:
        flat = np.array(high, dtype=np.float64)
        for tri in earcut.triangulate_float64(flat, np.array([len(high)], dtype=np.uint32)).reshape(-1, 3):
            m.tri(*[b[i] for i in tri], roof)
    return [(p, q, t, s) for (p, q), (s, t) in zip(edges(a), edges(b))]


def pane(m, face, u, z, w, h, seed, box=0):
    """One casement on a sloping face. Boxed windows project from the metal skins."""
    a, b, c, d = [np.array(p, dtype=float) for p in face]
    v0 = (z-(a[2]+b[2])/2)/((c[2]+d[2]-a[2]-b[2])/2)
    v1 = v0+h/((c[2]+d[2]-a[2]-b[2])/2)
    if v0 < .01 or v1 > .985:
        return
    wide = np.linalg.norm(b-a)*(1-v0)+np.linalg.norm(c-d)*v0
    k = w/2/wide
    if u-k < .01 or u+k > .99:
        return
    def at(s, t, out):
        p = a*(1-s)*(1-t)+b*s*(1-t)+c*s*t+d*(1-s)*t
        return tuple(p+normal*out)
    normal = np.cross(b-a, (d+c-a-b)/2)
    normal /= np.linalg.norm(normal)
    paint = LIT if (seed*2654435761 >> 7) % 100 < 21 else PANE
    out = max(box, .05)
    if m.detail:
        e, f = .12/wide, .12*(v1-v0)/h
        ring = [(u-k-e, v0-f), (u+k+e, v0-f), (u+k+e, v1+f), (u-k-e, v1+f)]
        if box:
            for (p, q) in edges(ring):
                m.quad(at(*p, 0), at(*q, 0), at(*q, out), at(*p, out), DULL)
        m.quad(*[at(*p, out) for p in ring], FRAME)
        m.quad(*[at(s, t, out+.05) for s, t in ((u-k, v0), (u+k, v0), (u+k, v1), (u-k, v1))], paint)
        m.quad(*[at(s, t, out+.09) for s, t in ((u-k*.09, v0), (u+k*.09, v0), (u+k*.09, v1), (u-k*.09, v1))], FRAME)
    else:
        m.quad(*[at(s, t, .12) for s, t in ((u-k, v0), (u+k, v0), (u+k, v1), (u-k, v1))], paint)


def windows(m, faces, seed, only=None, box=0, low=0, high=99, bay=4.1):
    for i, f in enumerate(faces):
        if only is not None and i not in only:
            continue
        length = sqrt(sum((p-q)**2 for p, q in zip(f[0], f[1])))
        n = floor((length-.6)/bay) or (1 if length > 2.7 else 0)
        for j, z in enumerate(SILLS):
            if z < low or z+2.2 > high:
                continue
            for k in range(n):
                shift = (((seed+i*3+j*5+k) % 5)-2)*.022 if box else 0
                pane(m, f, (k+.5)/n+shift, z, 1.65, 2.2, seed*977+i*131+j*17+k*7+1, box)


def folded(m, inner, outer, paint, accents={}):
    """Corrugated plates, alternately ridge and valley, with a visible underside."""
    for i in range(len(inner)-1):
        a, b, c, d = inner[i], inner[i+1], outer[i+1], outer[i]
        p = accents.get(i, paint)
        # Orient the upper sheet to the sky whichever way the edge runs.
        up = np.cross(np.subtract(b, a), np.subtract(d, a))[2] > 0
        top = [a, b, c, d] if up else [a, d, c, b]
        m.quad(*top, p)
        # Share the top's diagonal, or the two twisted sheets would cross.
        e, f, g, h = [(x, y, z-.35) for x, y, z in top]
        m.tri(g, f, e, DULL)
        m.tri(h, g, e, DULL)
        m.quad((*d[:2], d[2]-.35), (*c[:2], c[2]-.35), c, d, STEEL)
        m.quad(d, c, (*c[:2], c[2]-.35), (*d[:2], d[2]-.35), STEEL)


def drum(m, x, y, r0, z0, r1, z1, paint, dx=0, dy=0, rise=0, cap=ROOF):
    n = 24 if m.detail else 14
    low, high = circle(x, y, r0, n), circle(x+dx, y+dy, r1, n)
    return loft(m, low, z0, high, [z1+rise*(q[0]-x-dx)/r1 for q in high], paint, cap)


def drum_windows(m, faces, picks, sills, seed):
    n = len(faces)
    for j, z in enumerate(sills):
        for t in picks:
            k = round(t*n) % n
            pane(m, faces[k], .5, z, 1.35 if m.detail else 1.5, 2.1, seed+j*19+int(t*100)*7, .45)


def terrace(m):
    cx, cy = 49, -22
    steps = [radians(262-162*i/14) for i in range(15)]
    def arc(r):
        return [(cx+r*cos(a), cy+r*sin(a)) for a in steps]
    deck = [(-10.3, -55.6), (-.4, -55.4), (.3, -63.2), (8.7, -59.1), (8.6, -55.9), (42.6, -41.4)]
    deck += arc(17)+[(48.3, -4), (48.6, .5), (53, 2), (52, 7), (46.5, 14), (44.5, 20), (34, 19.5),
                     (20, 13), (-16, 15), (-42, 3), (-47, -10), (-46, -26), (-34, -37), (-10.8, -35.5)]
    m.prism(deck, 0, 6, BRICK_LOW, cap=DECK)
    if m.detail:
        # Shallow brick tiers of the outdoor amphitheater, open to the east.
        for i in range(7):
            a, b, z = arc(17-1.35*i), arc(17-1.35*(i+1)), 6-.85*(i+1)
            for j in range(14):
                m.quad((*a[j], z), (*b[j], z), (*b[j+1], z), (*a[j+1], z), "d3a27e")
                m.quad((*b[j], z-.85), (*b[j+1], z-.85), (*b[j+1], z), (*b[j], z), BRICK_LOW)
    else:
        a, b = arc(17), arc(7.55)
        for j in range(14):
            m.quad((*a[j], 5.9), (*b[j], .05), (*b[j+1], .05), (*a[j+1], 5.9), "cc9873")
    for t in (steps[0], steps[-1]):
        # Sloping cheek walls follow the seats down to the path.
        u, v = (cos(t), sin(t)), (-.3*sin(t), .3*cos(t))
        ring = [(cx+k*u[0]+s*v[0], cy+k*u[1]+s*v[1]) for k, s in ((7.4, -1), (17, -1), (17, 1), (7.4, 1))]
        loft(m, ring, 0, ring, [.9, 6.5, 6.5, .9], BRICK_LOW, FRAME)
    m.cap([(6, -37), (28, -28), (34, -37.5), (36.5, -42.6), (10, -53.6)], 6.06, "86a05c")
    # Child care court: a brick box with a sunken roof and square lantern.
    m.prism([(-31, -36.5), (-11, -36), (-11, -57), (-29.5, -57.5)], 0, 8.2, BRICK, cap=DECK)
    for x, y, w, d in ((-20.8, -36.9, 19.4, 1.7), (-20.2, -56.5, 18.2, 1.7), (-29.6, -47, 1.7, 18.4), (-11.8, -46.7, 1.7, 18.2)):
        m.box(x, y, 8, w, d, 2.1, BRICK)
    m.box(-20, -47, 8.2, 7.4, 7.4, 4, BRICK)
    m.box(-20, -47, 12.2, 3.8, 3.8, .5, SKY)
    # Stair from the south court up to the terrace. Its run is estimated from photos.
    n = 12 if m.detail else 5
    for i in range(n):
        y, d = -78+20.5*i/n, 20.5/n
        m.box(-14, y+d/2, 0, 5.4, d, 6*(i+1)/n, "d3a27e", bottom=False)
    for x in (-17, -11):
        m.quad((x+.25, -78.5, 0), (x+.25, -57.5, 0), (x+.25, -57.5, 7.1), (x+.25, -78.5, 1.1), BRICK)
        m.quad((x-.25, -57.5, 0), (x-.25, -78.5, 0), (x-.25, -78.5, 1.1), (x-.25, -57.5, 7.1), BRICK)
        m.quad((x-.25, -78.5, 1.1), (x+.25, -78.5, 1.1), (x+.25, -57.5, 7.1), (x-.25, -57.5, 7.1), FRAME)
        m.quad((x-.25, -78.5, 0), (x+.25, -78.5, 0), (x+.25, -78.5, 1.1), (x-.25, -78.5, 1.1), BRICK)
    # Student street doors toward the North Court, and rooflights in the deck.
    for a, b in (((48.3, -4), (48.6, .5)), ((53, 2), (52, 7)), ((52, 7), (46.5, 14))):
        w = m.wall(a, b)
        w.panel(w.length/2, .2, w.length*.78, 4.3, SKY, .08)
        if m.detail:
            for k in range(5):
                w.panel(w.length*(.11+.195*k), .2, .13, 4.3, FRAME, .14)
            w.panel(w.length/2, 2.7, w.length*.78, .12, FRAME, .14)
    m.light(51.5, 9, 3.5, 11, "ffc27c")
    m.box(43.5, 5.5, 6, 5, 4.6, 2.2, BRICK, .1, top=SKY)
    m.box(48.5, -1.6, 6, 3.6, 4.2, .5, SKY, .1)
    m.box(14.5, -37.5, 6, 4.2, 3.4, 2.4, STEEL, .5, top=SKY)
    if m.detail:
        for x, y, h in ((11, -42, 8.2), (16, -45, 8.8), (27, -40, 6)):
            m.tree(x, y, 6, h, "pine" if x < 20 else "")
        for a, b in edges(deck[:6]):
            if b != deck[0]:
                m.rail([(*a, 7.05), (*b, 7.05)], .05, STEEL, 3)


def east(m):
    # North corner: eight storeys of ordered brick above a slightly wider base.
    low = [(20.4, 13.6), (33, 29.9), (18.2, 41.6), (5.8, 25)]
    ring = [(20.2, 14.4), (32, 29.8), (18.3, 40.5), (6.5, 25.1)]
    base = loft(m, low, 0, low, 10.2, BRICK_LOW, BRICK)
    body = loft(m, ring, 10.2, ring, 36.4, BRICK)
    windows(m, base, 11, (0, 1, 2), high=10)
    windows(m, body, 12, (0, 1, 2))
    top = [(18.6, 16.6), (28.6, 29.5), (18, 37.6), (8, 24.7)]
    loft(m, top, 36.4, top, 41, BRICK, PLANT)
    # South-east tower with its brick shoulder.
    low = [(20, -6.6), (31.6, -12.6), (39.4, 1.9), (27.8, 8.1)]
    ring = [(20.6, -5.2), (31.1, -11.3), (38.2, 2), (27.7, 8)]
    base = loft(m, low, 0, low, 22.4, BRICK, BRICK)
    body = loft(m, ring, 22.4, ring, 37.6, BRICK)
    windows(m, base, 21, (0, 1, 2), high=22.3)
    windows(m, body, 22, (0, 1, 2), low=22)
    m.box(29.8, -1.4, 37.6, 5, 4.2, .9, SKY, .52)
    # Folded metal slab between the two brick towers.
    f = loft(m, [(27, 8), (36, 9), (37.4, 17), (31, 24), (24, 20)], 0,
             [(27, 8), (35.4, 10), (36.4, 16.4), (30.4, 23), (24, 20)], [21, 21.5, 20.6, 21.4, 21], STEEL)
    windows(m, f, 31, (1, 2), .55, high=20)
    f = loft(m, [(26, 8), (33.8, 10.5), (34, 16), (29, 22), (23, 19)], 20,
             [(26, 8), (32.6, 9.6), (33.8, 18.4), (28, 20.8), (22, 18)], [37, 38.2, 39, 37.6, 37], PALE)
    windows(m, f, 32, (1, 2), .55, low=22)
    # Main white roof and north-west brick tower facing Vassar Street.
    slab = [(9, 0), (13, -4), (21, -5), (27, 8), (22, 17), (8, 31), (-10, 31), (-14, 18.4), (5, 17.6), (10, 12)]
    f = loft(m, slab, 0, slab, 36, STEEL)
    windows(m, f, 41, (7, 8, 9), .4, low=18)
    ring = [(-18.6, 19), (-8.6, 18.4), (-8.4, 31), (-16.9, 33)]
    f = loft(m, ring, 0, ring, 36.2, BRICK)
    windows(m, f, 42, (0, 2, 3))
    m.box(-1, 27, 36, 11.5, 6.6, 4.8, STEEL, -.02, top=PLANT)
    # Crumpled north tower. Its upper half kicks out over the garage canopies.
    ring = [(-9.4, 30), (4, 30), (3.4, 38.4), (.2, 36.4), (-1.8, 39), (-4.6, 35.6), (-8.4, 36.6)]
    mid = [(-9.4, 30), (4, 30), (2.6, 37), (.1, 34.8), (-2.6, 37), (-4.4, 34.2), (-9.2, 35)]
    f = loft(m, ring, 12.6, mid, 23.5, PALE)
    windows(m, f, 51, (2, 3, 4, 5, 6), .6, low=13, bay=3.1)
    m.cap(ring[::-1], 12.6, DULL)
    kick = [(-9.4, 30), (4, 30), (4.2, 38), (.5, 35.4), (-2.4, 38.6), (-4.8, 34.6), (-9.4, 36)]
    crown = [(-9.4, 30), (4, 30), (4.8, 39.8), (.2, 37), (-1.6, 40.6), (-4.6, 36.2), (-8.6, 37.8)]
    f = loft(m, kick, 22.5, crown, [38, 38, 39.5, 37.8, 40.8, 38, 39.2], STEEL)
    windows(m, f, 52, (2, 3, 4, 5, 6), .6, low=22, bay=3.1)
    f = loft(m, [(3.6, 30), (13, 32), (15.4, 37.6), (7, 45), (2.6, 41.4)], 0,
             [(4.6, 30), (13, 32), (14, 37), (6.6, 43.8), (3.4, 40.8)], [24, 24, 24.8, 25.6, 24.2], STEEL)
    windows(m, f, 53, (2, 3), .5)
    f = loft(m, [(4.6, 29), (11, 28), (14.6, 34), (11, 38.4), (4.4, 37.6)], 23,
             [(4.6, 29), (11, 28), (15.6, 34.6), (11.6, 39.4), (3.8, 36.6)], [39, 40, 41.2, 39.4, 40], PALE)
    windows(m, f, 54, (2, 3), .55, low=24, bay=3.4)
    folded(m, [(4, 39, 10.4), (-.5, 38.8, 12.4), (-5, 36.8, 9.8), (-9.5, 36, 12), (-13.6, 33.6, 9)],
           [(2.6, 45.6, 5), (-2, 47, 8.2), (-6.5, 44, 4.6), (-11, 43.4, 7.7), (-15.6, 38, 4.2)], STEEL)
    m.quad((3, 38.2, .1), (-13, 33.4, .1), (-13, 33.4, 8.6), (3, 38.2, 9.6), "39434a")
    # Terrace side: splayed foot, then two shifted blocks leaning over the kiva.
    foot = [(4.4, -10), (16, -9.6), (16, 4), (9, 8), (3.4, 3), (6.4, -2)]
    neck = [(7.4, -6.6), (15, -7.4), (15, 4), (9, 7.6), (6.6, 2), (8.4, -1.6)]
    f = loft(m, foot, 6, neck, 23, PALE)
    windows(m, f, 61, (0, 3, 4, 5), .75, low=7, bay=3.2)
    head = [(4.4, -7), (14.4, -8.6), (15, 4), (8, 8), (3.6, 3), (6.2, -1.8)]
    crown = [(2.6, -6), (14, -8), (15, 4), (8, 8.6), (1.6, 3), (4.4, -1.4)]
    f = loft(m, head, 22, crown, [37.6, 38.8, 36.6, 36.8, 38, 36.4], STEEL)
    windows(m, f, 62, (0, 3, 4, 5), .75, low=22, bay=3.2)
    m.cap(head[::-1], 22, DULL)
    folded(m, [(10.4, -8, 18.4), (19, -7.4, 20), (29.4, -11, 15.4)],
           [(17.6, -15.6, 11.2), (23.4, -20.6, 8.4), (28, -15.2, 11)], STEEL)
    m.quad((13, -9.8, 6), (22, -12, 6), (22, -12, 13), (13, -9.8, 14), SKY)


def court(m):
    # Upper terrace around the kiva, with glazed roofs to either side.
    up = [(-30, -9), (-21, -13), (-13.5, -13), (-13, -21), (-6, -25), (-2, -22), (5, -13.5), (13.5, -9.5), (13, -2), (6, 8), (-13, 8), (-26, 2)]
    m.prism(up, 6, 12, BRICK, cap=DECK)
    glaze = [(-4.4, 5.6), (7, 4.4), (10.6, 9), (6, 18), (-5, 18)]
    m.prism(glaze, 11, 17, STEEL, cap=SKY)
    west = [(-48.6, -25), (-35, -25.6), (-31.6, -9.6), (-39.6, -2), (-49, -8)]
    m.prism(west, 0, 17, STEEL, cap=SKY)
    if m.detail:
        for k in range(6):
            m.box(1.2, 7.4+k*1.8, 17.02, 10-.25*k, .16, .16, FRAME, bottom=False)
            m.box(-40.6, -22.6+k*2.9, 17.02, 13, .16, .16, FRAME, bottom=False)
    # Yellow kiva and its offset lantern.
    f = drum(m, -5.8, -.4, 7.9, 12, 6.7, 22, YELLOW, .5, .3, cap="f0cf62")
    if m.detail:
        pane(m, f[17], .5, 16.6, 1.8, 2.6, 3)
    drum(m, -2, -1, 3.6, 22, 2.9, 27, YELLOW, .3, 0, cap=SKY)
    for x, y in ((-12.8, -5.4), (-5.2, -9.4), (1.8, -7)):
        m.light(x, y, 13.4, 6, "ffb74a")
    # Paired silver turrets behind it.
    for x, y, r, h, s in ((-8.4, 11.6, 4.9, 42.8, 71), (-16.4, 14.6, 3.7, 41.6, 72)):
        f = drum(m, x, y, r*1.03, 12, r*.92, 25, STEEL, .4, 0, cap=None)
        drum_windows(m, f, (.55, .68, .82), (14.8, 18.9), s*31)
        f = drum(m, x+.2, y, r*1.06, 25, r, h, PALE, -.3, -.4, .9)
        drum_windows(m, f, (.57, .7, .84), (27.4, 32), s*37)
    # Brick hall below the long, tilted screen wall.
    hall = [(-39.4, 6), (-29.4, .4), (-14, 8), (-17, 18)]
    m.prism(hall, 6, 20.4, BRICK, cap=DECK)
    w = m.wall((-29.4, .4), (-14, 8))
    w.panel(w.length*.5, 12.4, w.length*.72, 5.2, SKY, .1)
    for k in (1, 4):
        w.panel(w.length*(.2+.12*k), 12.6, 1.5, 2.7, LIT, .17)
    if m.detail:
        for k in range(8):
            w.panel(w.length*(.14+.103*k), 12.4, .14, 5.2, FRAME, .24)
        w.panel(w.length*.5, 15.5, w.length*.72, .14, FRAME, .24)
    m.box(-24.4, 9.6, 20.4, 6.4, 5.4, 7.2, BRICK, .46, top=PLANT)
    a, b = (-41.4, 6.6), (-17.6, 19.2)
    n = (-.47*.8, .88*.8)
    screen = [(a[0]-n[0], a[1]-n[1]), (b[0]-n[0], b[1]-n[1]), (b[0]+n[0], b[1]+n[1]), (a[0]+n[0], a[1]+n[1])]
    loft(m, screen, 0, screen, [36, 32.6, 32.6, 36], PALE)
    # Vassar Street cones, each a smaller drum sliding off a broad one.
    f = drum(m, -38.6, 14.6, 6.7, 0, 5.9, 14, STEEL, .2, -.2)
    drum_windows(m, f, (.13, .24, .35, .46), (1.9, 6.6), 811)
    f = drum(m, -38.2, 14.4, 5, 14, 5.4, 22.8, PALE, -.3, 0, 1)
    drum_windows(m, f, (.22, .4), (16,), 813)
    f = drum(m, -25.6, 21.4, 6.9, 0, 6.2, 9.6, STEEL)
    drum_windows(m, f, (.13, .24, .35, .46), (1.9, 6), 821)
    f = drum(m, -25.2, 21.6, 6.6, 9.6, 5.9, 21.4, PALE, .3, -.3)
    drum_windows(m, f, (.13, .24, .35), (11, 15.4), 823)
    drum(m, -23.8, 20.8, 4.4, 21.4, 3.5, 28.8, STEEL, .2, 0, -.8)
    # Curling white shell on the terrace.
    loft(m, [(-41, 3), (-34, -5), (-29.4, .4), (-32.6, 9), (-39.6, 7.6)], 12,
         [(-39.4, 3), (-34.6, -3), (-31, 1.6), (-33.6, 8), (-39, 6.6)], [31.4, 29.4, 26, 33.4, 33.4], PALE, PALE)
    # Flared brick star.
    foot = [(-32.4, -20.5), (-27.6, -28.4), (-24, -25.4), (-17.4, -26), (-18.4, -20), (-17.2, -13.4), (-24.4, -13), (-30.4, -12.6)]
    head = [(-29, -20.4), (-26.6, -24.6), (-23.8, -23.4), (-20.4, -23), (-20.8, -19.4), (-20.2, -15.2), (-24.4, -15), (-27.8, -14.8)]
    f = loft(m, foot, 6, head, 23.4, BRICK, BRICK)
    windows(m, f, 91, (1, 3, 5), low=8, high=20, bay=5)
    cap = [(-28.8, -19.6), (-25.4, -23.4), (-20.8, -20), (-24, -15)]
    loft(m, cap, 23, cap, [29.2, 29.6, 28.6, 28.8], BRICK, DULL)
    # Mirrored pavilion bending along the lower terrace, with a funnel.
    spine = [(10, -12), (9.6, -19), (5.6, -25.6), (-.4, -30), (-7.4, -32.6)]
    def side(k):
        return [(x+k*u, y+k*v) for (x, y), (u, v) in zip(spine, ((1, .1), (.95, -.35), (.75, -.65), (.55, -.85), (.4, -.92)))]
    prof = [(4.1, 6), (4.5, 9.5), (3.7, 13.2), (1.2, 16.3), (-2, 15.8), (-3.9, 12.6), (-4.1, 6)]
    for (r, z), (s, t) in zip(prof, prof[1:]):
        p, q = side(r), side(s)
        for i in range(4):
            m.quad((*p[i+1], z), (*p[i], z), (*q[i], t), (*q[i+1], t), MIRROR)
    for i, flip in ((0, 1), (4, -1)):
        pts = [(*side(r)[i], z) for r, z in prof]
        for a, b in zip(pts[1:], pts[2:]):
            m.tri(*([pts[0], a, b][::flip]), SKY)
    wall = side(4.7)
    for i in (1, 2, 3):
        w = m.wall(wall[i+1], wall[i])
        w.panel(w.length/2, 6.3, w.length*.66, 2.5, PANE, .15)
    drum(m, 3.4, -28.4, 1.7, 6, 2.1, 23.2, MIRROR, .2, 0, cap="39434a")
    # Glass wedge and small deck lanterns.
    loft(m, [(-13, -24), (-6.4, -30), (-3, -23.4), (-7.4, -20)], 6, [(-11.4, -23), (-6.6, -27), (-4, -23.2), (-7.6, -20.6)], [12.6, 13, 16.4, 16], STEEL, SKY)
    m.box(-8, -18, 12, 3.6, 3.6, 3, BRICK, .3, top=SKY)
    if m.detail:
        for x, y in ((-18, -8), (-13.6, -11), (3.4, -10.4)):
            m.tree(x, y, 12, 4.2)


def wing(m):
    # Vassar Street brick block, joined to Building 36 along its west edge.
    ring = [(-77.6, -8.6), (-68.2, -29.6), (-56.6, -22), (-53, -25), (-47.6, -24.6), (-49, -9), (-41.4, -5), (-40.6, 2.6), (-49.4, 13.6), (-61, 5.6), (-70, 1), (-77.8, -4)]
    f = loft(m, ring, 0, ring, 36, BRICK)
    windows(m, f, 101, (1, 6, 7, 8, 9))
    top = [(-76, -14.4), (-69.4, -26.4), (-57, -20.4), (-56.2, -15), (-63, -11)]
    loft(m, top, 36, top, 41.4, BRICK, PLANT)
    m.box(-66, -17.6, 41.4, 7, 5, 1.6, DULL, -.45)
    # Glass slot between the block and the first cone.
    slot = [(-42.6, 4.4), (-39.4, 6.6), (-43.8, 9.6), (-45.6, 8)]
    m.prism(slot, 0, 35, STEEL, cap=ROOF)
    w = m.wall((-39.4, 6.6), (-43.8, 9.6))
    for j in range(8):
        w.panel(w.length/2, .6+4.2*j, w.length*.9, 3.8, SKY, .1)
    # Small crumpled tower and canopy at the west end.
    f = loft(m, [(-78.4, -5), (-70, -6), (-66.6, 2.6), (-71.6, 5.4), (-74, 2.4)], 9,
             [(-77.6, -4), (-70, -6), (-67.4, 1.8), (-72.8, 4), (-74.8, 1.4)], [37, 37, 38.4, 39, 37.4], STEEL)
    windows(m, f, 111, (2, 3, 4), .55, low=10, bay=3.2)
    m.cap([(-74, 2.4), (-71.6, 5.4), (-66.6, 2.6), (-70, -6), (-78.4, -5)], 9, DULL)
    folded(m, [(-60, 6.2, 13), (-64.4, 3.8, 11.4), (-68.4, 1.8, 13.6), (-73, -1.4, 10)],
           [(-61.4, 9.6, 9.6), (-66, 8.6, 7.8), (-71.2, 7.4, 9.8), (-76.4, 3.2, 5.6)], STEEL)
    # Dark metal bay, round metal tower and south brick tower.
    f = loft(m, [(-46, -9), (-41, -15), (-36.4, -11.6), (-37.4, -5), (-43, -2.6)], 12,
             [(-46.4, -9), (-41.4, -16), (-35.8, -12), (-36.6, -4.6), (-43, -2.6)], [36.4, 37.6, 38.2, 37, 36.4], DULL)
    windows(m, f, 121, (0, 1, 2), .55, low=18, bay=3.2)
    ring = [(-55, -23.8), (-55.4, -38), (-43.6, -38), (-43, -24)]
    f = loft(m, ring, 0, ring, 36.6, BRICK)
    windows(m, f, 131, (0,))
    m.box(-48.6, -30.4, 36.6, 7.4, 11, 4.6, BRICK, .05, top=PLANT)
    f = drum(m, -37, -30.8, 5.5, 0, 5, 20, STEEL, .3, .2)
    f += drum(m, -36.8, -30.4, 5.5, 20, 5.1, 39, PALE, .4, 0, .7)
    half = len(f)//2
    drum_windows(m, f[:half], (.02, .14, .78, .9), (6.6, 10.7, 14.8), 141)
    drum_windows(m, f[half:], (.02, .14, .78, .9), (23, 27.1, 31.2), 142)
    m.box(-43, -30.8, 0, 3, 7.6, 37.4, STEEL, 0, top=ROOF)
    low = [(-54.4, -51.4), (-32, -51.8), (-31.2, -37.6), (-53.6, -36.6)]
    ring = [(-52, -50.2), (-32.8, -50.4), (-32, -38), (-51.4, -37)]
    base = loft(m, low, 0, low, 20.2, BRICK, BRICK)
    body = loft(m, ring, 20.2, ring, 38.4, BRICK)
    windows(m, base, 151, (0, 1, 3), high=20)
    windows(m, body, 152, (0, 1, 2, 3), low=22)
    m.box(-46.6, -43.4, 38.4, 5.2, 6, .8, SKY)
    m.box(-38, -43, 38.4, 5.4, 6.6, 1.7, PLANT)


def hall(m):
    # North Court auditorium with a round rooflight and folded entrance roof.
    ring = [(30.4, 23), (33.6, 17.8), (40, 16), (44.6, 20.4), (48.4, 28.6), (46.4, 34.6), (38, 36), (32.6, 31.4)]
    high = [(31, 23.4), (34, 18.6), (39.6, 17), (43.4, 21.2), (46.6, 28.6), (45.2, 33.4), (38, 35), (33, 31)]
    loft(m, ring, 0, high, [min(12.8, 7.2+.2*(x-34)+.28*(y-18)) for x, y in high], STEEL, PALE)
    drum(m, 41, 28, 4.5, 9.6, 4.3, 13.6, PALE, cap=SKY)
    teal = metal("4fae93")
    folded(m, [(31, 32.6, 7.6), (34.5, 35.4, 9.4), (38, 35.8, 7), (42, 35, 9.4), (46.2, 33.8, 7)],
           [(29.8, 38.4, 4.2), (34, 42.8, 6.8), (38.6, 42, 4.2), (43.2, 43.6, 7.2), (48.6, 38.4, 4.2)], STEEL, {1: teal, 2: teal})
    w = m.wall((46, 35.4), (33, 35.6))
    w.panel(w.length/2, .2, w.length*.9, 5.4, SKY, .7)
    if m.detail:
        for k in range(8):
            w.panel(w.length*(.06+.126*k), .2, .14, 5.4, FRAME, .78)
        for x, y, z in ((34.4, 41.4, 6), (43, 42, 6.2), (30.6, 37.4, 4)):
            m.beam((x, y, 0), (x, y, z), .14, DULL)
    m.light(39, 39, 3.4, 9, "ffd6a0")


def build(m):
    terrace(m)
    wing(m)
    court(m)
    east(m)
    hall(m)
