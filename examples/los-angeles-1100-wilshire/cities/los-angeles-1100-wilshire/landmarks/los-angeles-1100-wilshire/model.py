"""1100 Wilshire. A folded glass triangle standing on a stone parking block.

Local -Y faces Wilshire Boulevard and -X faces Bixel Street. Zero is the
Wilshire sidewalk. The site falls about five metres to the rear street, which
this flat lot leaves out.
"""
from math import hypot, pi
from art import clear_glass, edges, glass, metal, pavers, warm, water


PODIUM = [(-26.82, -16.85), (-22.2, -21.5), (26.85, -24.0), (26.85, 23.88), (-22.2, 23.88), (-26.82, 19.4)]
TOWER = [(-27.3, -21.35), (26.9, -24.15), (11.2, -8.4), (11.1, -4.5),
         (-4.6, 11.9), (-8.6, 11.7), (-20.6, 23.9), (-27.3, 23.9)]

PLACE = dict(name="1100 Wilshire", at=[-118.2638735, 34.05218349], angle=155.3,
             group="attraction", view=[0, 0, 74, 17.55, 60, 66], detail=60,
             replace=[PODIUM],
             lot=dict(ground=[(-27.9, -17.3), (-22.6, -22.6), (27.0, -25.1), (27.0, 24.9),
                              (-22.6, 24.9), (-27.9, 19.8)], surface="plaza"))

DECK, PARAPET = 53.15, 53.95
ROOF, TOP = 150.4, 151.75
FIRST, FLOOR, FLOORS = 57.4, 4.25, 22     # 22 facade bands including the plant storey
SLOT_TOP = FIRST+20*FLOOR
BAY = 2.05

STONE = "ac8375"
JOINT = "94705f"
COPING = "c5a596"
SHADOW = metal("4b4240")
BLUE = glass("23405f")
SIDE = glass("1d3551")
FRAME = metal("101c2b")
BLIND = glass("728995")
BUFF = "b7a287"
WHITE = metal("deded8")
ROOFING = "d9d9d2"
PLANT = metal("9da5a7")
HEDGE = "5b7748"
# Lamps show after dark. By day the panes stay close to the blue glass.
ROOMS = (warm("3a5268"), warm("4a5b68"), warm("435768"))


def pick(*v):
    """A repeatable value in 0..99 for one bay."""
    h = 2166136261
    for n in v:
        h = ((h ^ (n+17))*16777619) & 0xffffffff
        h ^= h >> 13
    return h % 100


def inset(ring, d):
    """Move each edge of a counterclockwise ring inward."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        a, b = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        ux, uy, vx, vy = (bx-ax)/a, (by-ay)/a, (cx-bx)/b, (cy-by)/b
        turn = ux*vy-uy*vx
        # Intersect the two shifted lines.
        px, py, qx, qy = bx-uy*d, by+ux*d, bx-vy*d, by+vx*d
        t = ((qx-px)*vy-(qy-py)*vx)/turn
        out.append((px+ux*t, py+uy*t))
    return out


def ribbons(m, face, s0, s1, levels, seed):
    """Long parking openings, one per garage floor."""
    w, mid = s1-s0, (s0+s1)/2
    for i in range(levels):
        z = 49.0-i*3.25
        face.panel(mid, z, w, 1.28, SHADOW, .07)
        if m.detail:
            face.box(mid, z-.12, w, .24, .12, COPING, .07)
            face.panel(mid, z+.62, w, .1, JOINT, .12)
        k = pick(seed, i)
        if k < 38:      # a few garage lamps, never a whole floor
            face.panel(s0+2+(w-4)*k/38, z+.86, 1.5, .26, warm("5a5450"), .17)


def podium(m):
    m.prism(PODIUM, 0, DECK, STONE, pavers("b9b2a6"))
    front, party, back, rear_cut, bixel, corner = m.walls(PODIUM)[1:] + m.walls(PODIUM)[:1]
    # Parapets only where the pool terrace meets the edge.
    for a, b in (((26.6, -23.6), (26.6, 23.4)), ((26.85, 23.63), (-20.7, 23.63))):
        dx, dy = b[0]-a[0], b[1]-a[1]
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, DECK, abs(dx) or .5, abs(dy) or .5,
              PARAPET-DECK, STONE, top=COPING, bottom=False)
    # The dark reveal beneath the glass.
    for face in (front, bixel, corner, rear_cut):
        face.panel(face.length/2, 52.2, face.length, .95, SHADOW, .05)
    ribbons(m, front, 8, 44.5, 12, 1)
    ribbons(m, back, 1.7, 27.2, 13, 2)
    ribbons(m, bixel, 6, 30.5, 12, 3)
    if m.detail:
        for face in (front, party, back, bixel):
            n = round(face.length/8.1)
            for i in range(1, n):
                face.panel(face.length*i/n, 9.4, .09, 42.6, JOINT, .04)
            for z in range(12, 52, 13):
                face.panel(face.length/2, z+.1, face.length, .09, JOINT, .04)
    street(m, front, bixel, corner, back)


def street(m, front, bixel, corner, back):
    """Shops and mezzanine. The band above stays blank, without lettering."""
    for f, (face, n) in enumerate(((front, 8), (bixel, 6), (corner, 1))):
        step = face.length/n
        for i in range(n):
            s = (i+.5)*step
            w = step-1.15
            lit = f == 2 or pick(f+40, i) < 38
            face.panel(s, .35, w, 3.75, warm("55595a") if lit else glass("34434e"), .08)
            face.panel(s, 5.35, w, 2.5, glass("3a4a55"), .08)
            if pick(f+50, i) < 22:
                face.panel(s-w/4, 5.35, w/2, 2.5, ROOMS[i % 3], .14)
            if m.detail:
                for t in (-.25, 0, .25):
                    face.panel(s+t*w, .35, .1, 7.5, FRAME, .2)
                face.panel(s, 3.0, w, .1, FRAME, .2)
                face.panel(s, 0, step, .35, SHADOW, .1)
            if lit:
                m.light(*face.xy(s, 1.0), 2.6, 5.4, "ffcf96")
        face.box(face.length/2, 4.2, face.length-.3, .5, .95, SHADOW, .2)
        face.panel(face.length/2, 8.1, face.length, .4, COPING, .09)
    corner.box(corner.length/2, 4.0, 5.2, 1.1, .3, metal("77706a"), .55)
    # Garage doors on the lower street.
    for s in (13.5, 21):
        back.panel(s, 0, 5.6, 4.1, SHADOW, .08)
        if m.detail:
            back.box(s, 4.1, 6.1, .35, .35, COPING, .12)


def body(m):
    """The balcony slot is a real recess, 20 floors tall."""
    a, b = TOWER[3], TOWER[4]
    face = m.wall(a, b)
    s0, s1, deep = 12.35, 14.65, 1.5
    notch = TOWER[:4] + [face.xy(s0), face.xy(s0, -deep), face.xy(s1, -deep), face.xy(s1)] + TOWER[4:]
    m.prism(TOWER, DECK, FIRST, SIDE, cap=False, bottom=True)
    m.prism(notch, FIRST, SLOT_TOP, BLUE, cap=False)
    m.sides(TOWER, SLOT_TOP, TOWER, TOP, BLUE)
    ends = [face.pt(s, 0, d)[:2] for s, d in ((s0, 0), (s1, 0), (s1, -deep), (s0, -deep))]
    m.quad(*[(*p, SLOT_TOP) for p in ends[::-1]], BUFF)
    m.quad(*[(*p, FIRST) for p in ends], BUFF)
    mid = (s0+s1)/2
    for i in range(20):
        z = FIRST+i*FLOOR
        face.box(mid, z, s1-s0, 1.36, 1.32, BUFF, -.72)
        face.panel(mid, z+1.32, 1.9, FLOOR-1.6,
                   ROOMS[i % 3] if pick(70, i) < 17 else glass("2c3a45"), -deep+.08)


def windows(m):
    """Same occupied rooms at both scales. Pale runs are drawn blinds."""
    gap = 1 if m.detail else 1.6
    for f, face in enumerate(m.walls(TOWER)):
        n = max(1, round(face.length/BAY))
        w = face.length/n
        slot = {5, 6, 7} if f == 3 else set()
        cut = (12.35, 14.65) if f == 3 else None
        def clear(i, k=1):
            return not cut or (i+k)*w <= cut[0]-.05 or i*w >= cut[1]+.05
        for j in range(FLOORS):
            z = FIRST+j*FLOOR
            if j < 21:
                i = 0
                while i < n:
                    k = 2+pick(f, j, i, 9) % 5
                    k = min(k, n-i)
                    if n > 2 and pick(f, j, i, 3) < 24 and (j >= 20 or clear(i, k)):
                        face.panel((i+k/2)*w, z+2.25, k*w-.14, 1.45, BLIND, .06*gap)
                    i += k
                for i in range(n):
                    if pick(f*7+3, j, i, 31) < 11 and (j >= 20 or clear(i)):
                        face.panel((i+.5)*w, z+.62, w-.18, 3.08, ROOMS[pick(i, j) % 3], .1*gap)
            spans = [(0, face.length)] if not cut or j >= 20 else [(0, cut[0]), (cut[1], face.length)]
            for u, v in spans:
                face.panel((u+v)/2, z-.13, v-u, .26 if m.detail else .4, FRAME, .15*gap)
                if m.detail:
                    face.panel((u+v)/2, z+2.13, v-u, .09, FRAME, .15)
        every = 1 if m.detail else 4
        for i in range(0, n+1, every):
            s = min(max(i*w, .06), face.length-.06)
            strong = i % 4 == 0
            low, high = DECK+.1, TOP-.2
            if cut and cut[0] < s < cut[1]:
                low = SLOT_TOP
            face.panel(s, low, (.2 if strong else .1) if m.detail else .3, high-low, FRAME, .16*gap)
        face.panel(face.length/2, TOP-.28, face.length, .28, metal("33485e"), .2)
    # Stone-coloured rooms under the two sharp tips, beside the terrace.
    faces = m.walls(TOWER)
    faces[1].panel(3.3, DECK, 6.2, 3.7, BUFF, .3)
    faces[5].panel(faces[5].length-3, DECK, 5.4, 3.7, BUFF, .3)


def terrace(m):
    z = DECK
    m.box(16.75, 10.75, z, 5.1, 14.3, .12, WHITE, bottom=False)
    m.quad((14.6, 4, z+.16), (18.9, 4, z+.16), (18.9, 17.5, z+.16), (14.6, 17.5, z+.16), water("67b9cd"))
    m.box(7.9, 19.3, z, 7.4, 6.2, .75, COPING, bottom=False)
    m.box(9.3, 18.9, z+.75, 3.9, 3.7, .06, water("7cc5d4"), bottom=False)
    # Two terrace canopies.
    shade = [(-10.9, 15), (-7.4, 12.7), (-2.9, 13), (-3.2, 20.5), (-11.4, 20.5)]
    m.prism(shade, 56.1, 56.35, WHITE, bottom=True)
    face = m.wall(TOWER[3], TOWER[4])
    face.box(face.length/2-.4, 55.5, face.length-2.2, 2.7, .26, WHITE, 1.5)
    for x, y, w, d in ((25.4, 10, 1.1, 24), (20.3, -5.1, 6.6, 1.5), (3, 22.4, 1.8, 1.5),
                       (-14, 22.5, 9.5, 1.2), (18.6, -9.2, 1.7, 6)):
        m.box(x, y, z, w, d, .95, HEDGE, bottom=False)
    for x, y, h, kind in ((20.8, -8.2, 6.2, "palm"), (17.7, -4.6, 5.6, "palm"), (22.8, -2.6, 4.1, ""),
                          (20.2, -.8, 3.6, ""), (24.1, -10.8, 3.4, ""), (1.1, 20.6, 5.5, "palm"),
                          (2.8, 16.5, 5.1, "palm"), (-13.8, 21.2, 3.2, "")):
        m.tree(x, y, z, h, kind)
    m.light(16.7, 10.8, z+.8, 8.5, "79d5e6")
    m.light(4, 11, z+2.2, 8, "ffd3a0")
    if m.detail:
        for i in range(8):      # poolside loungers and cabanas
            m.box(22.6, 2.2+i*2.1, z, 2, .75, .42, WHITE, bottom=False)
        for x, y in ((-10.4, 19.8), (-4, 19.8), (-3.6, 13.8)):
            m.column(x, y, z, .1, 2.95, PLANT, 6, cap=False)
        for i in range(7):
            s = 1.9+i*3
            face.box(s, z, .12, .12, 2.35, PLANT, 2.65)
            face.box(s+1.4, z, 1.7, .8, .55, BUFF, 2.0)
        for a, b in (((26.6, -21), (26.6, 23.4)), ((26.6, 23.63), (-18, 23.63))):
            m.quad((*a, PARAPET), (*b, PARAPET), (*b, PARAPET+.55), (*a, PARAPET+.55), clear_glass("a9c4cc"))


def roof(m):
    inner = inset(TOWER, .45)
    well = [(-23.3, -18.1), (-12, -18.1), (-12, -11.4), (-23.3, -11.4)]
    m.cap(inner, ROOF, ROOFING, [well[::-1]])
    m.cap(TOWER, TOP, metal("a9b2b8"), [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, WHITE)
    # Cooling plant, sunk more than six metres below the roof.
    m.sides(well[::-1], 144, well[::-1], ROOF, PLANT)
    m.cap(well, 144, SHADOW)
    for x in (-21.2, -17.6, -14):
        m.box(x, -14.75, 144, 3, 5.4, 4.2, PLANT, bottom=False)
        if m.detail:
            for y in (-16, -13.5):
                m.column(x, y, 148.2, .95, .25, SHADOW, 10)
    # Raised landing deck. Outline only, with no letter.
    m.box(-6.7, -1.3, ROOF, 16.6, 16.6, .85, WHITE, angle=pi/4, top="e4e3dc", bottom=False)
    if m.detail:
        ring = [(-6.7, -10.1), (2.1, -1.3), (-6.7, 7.5), (-15.5, -1.3)]
        for a, b in edges(ring):
            nx, ny = (b[1]-a[1])/12.45*.3, -(b[0]-a[0])/12.45*.3
            m.quad((*a, 151.29), (a[0]+nx, a[1]+ny, 151.29), (b[0]+nx, b[1]+ny, 151.29), (*b, 151.29), "b8685c")
    for x, y, w, d, top in ((-22.5, -.2, 3, 4.2, 151.85), (-22.5, -6.1, 3, 4, 151.85), (-22.4, 17.5, 1.9, 2.5, 152.05),
                            (4.1, -15.5, 15, 1.5, 151.6), (9.9, -15.4, 3.4, 2.2, 152.55),
                            (1.2, -17.6, 2.8, 1.2, 152.9), (6.3, -17.7, 4.2, 1.2, 152.7)):
        m.box(x, y, ROOF, w, d, top-ROOF, PLANT, bottom=False)
    # Antennas and beacons on the rear corner reach 154.8 m.
    for x, y, h in ((-22.6, 17.5, 154.75), (-21.7, 18.4, 154.4), (-19.1, 15.6, 154.4)):
        m.beam((x, y, ROOF), (x, y, h), .09 if m.detail else .13, WHITE, 5 if m.detail else 3)
    for x, y, z in ((-22.6, 17.5, 154.6), (25.4, -23.5, 151.9), (-26.8, -20.8, 151.9)):
        m.light(x, y, z, 1.5, "ff5548", True)


def build(m):
    podium(m)
    body(m)
    windows(m)
    terrace(m)
    roof(m)
