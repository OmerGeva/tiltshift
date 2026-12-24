"""Lee and Joe Jamail Texas Swimming Center · Austin, Texas.

Local axes follow the pool hall. +X runs down East MLK Boulevard toward
Red River Street, and +Y runs north along the long side of the hall.
"""
from art import (
    brick, clear_glass, edges, glass, leaf, lit_stone, metal, pavers, rectangle,
    standing_seam, warm, water,
)
from details import bench, lamp

PLACE = {'name': 'Lee and Joe Jamail Texas Swimming Center',
 'at': [-97.7333408, 30.2798473],
 'angle': -17.4,
 'group': 'attraction',
 'order': 77,
 'view': [-24, -3, 5, 17.95, 50, 38],
 'detail': 85,
 'replace': [[-2, 0, 40, 40], [-44.3, 0, 20, 30]],
 'clear': [[-15, 0, 90, 68], [-75, -3, 32, 54], [36, 0, 11, 16]],
 'anchor': [-2, 0, 24]}

BASE = -6.5
DECK = -1.6
PLAZA = 6.12


def lean(m, ring, base, top, wall, cap):
    """Vertical walls under a roof plane whose height varies with x and y."""
    for a, b in edges(ring):
        m.quad((*a, base), (*b, base), (*b, top(*b)), (*a, top(*a)), wall)
    p = [(*q, top(*q)) for q in ring]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], cap)


def coffers(face, spots, width, z, h, tone, line):
    """Shallow blank panels, read mainly from the shadow at the head."""
    for s in spots:
        face.panel(s, z, width, h, tone, .05)
        face.panel(s, z+h-.24, width, .24, line, .09)
        if face.model.detail:
            for e in (-1, 1):
                face.panel(s+e*(width/2-.07), z, .14, h-.24, line, .09)


def rails(m, path, z, tint, h=1.05):
    """Open guard with a clear gap between the rails."""
    for a, b in zip(path, path[1:]):
        for k in (.55, 1):
            m.beam((*a, z+h*k), (*b, z+h*k), .045, tint, 4)
        n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/2.6))
        for i in range(n):
            t = i/n
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z, .09, .09, h, tint, bottom=False)


def build(m):
    wall = brick("dccbb0")
    tone = brick("d3c1a4")
    line = "93846e"
    coping = metal("8a8072")
    gravel = "c2b8a4"
    pale = lit_stone("ded0b8")
    dark = metal("41474a")
    pane = glass("33444c")
    paving = pavers("b89c8a")

    # Main pool hall, a nearly blank box with a low parapet.
    hall = [(-28.6,-34), (9,-34), (9,-32), (17.5,-32), (17.5,-34), (24.4,-34),
            (24.4,33.6), (18.2,33.6), (18.2,32), (6.2,32), (6.2,34.5), (-28.6,34.5)]
    inner = [(-28.2,-33.6), (8.6,-33.6), (8.6,-31.6), (17.9,-31.6), (17.9,-33.6), (24,-33.6),
             (24,33.2), (18.6,33.2), (18.6,31.6), (5.8,31.6), (5.8,34.1), (-28.2,34.1)]
    m.prism(hall, BASE, 19.5, wall, cap=False)
    m.cap(hall, 19.5, coping, holes=[inner])
    m.sides(inner[::-1], 19.05, inner[::-1], 19.5, wall)
    m.cap(inner, 19.05, gravel)

    south = m.wall((-28.6,-34), (9,-34))
    coffers(south, [3.76+7.52*i for i in range(5)], 6.9, 10.7, 3.7, tone, line)
    east = m.wall((24.4,-34), (24.4,33.6))
    coffers(east, [4.22+8.45*i for i in range(8)], 7.8, 10.7, 3.7, tone, line)
    north = m.wall((6.2,34.5), (-28.6,34.5))
    coffers(north, [3.6+6.9*i for i in range(5)], 6.3, 10.7, 3.7, tone, line)

    # Tall recessed bays beside the entrance. Only a few panes are occupied.
    for k, i in enumerate((1, 2, 5, 6)):
        s = 4.22+8.45*i
        width = 5.8
        if i == 2:
            s, width = s-.45, 5.2
        east.panel(s, .2, width, 9.1, pane, .06)
        for e in (-1, 1):
            east.box(s+e*(width/2+.35), .2, .7, .55, 9.5, wall, .2)
        east.box(s, 9.3, width+1.4, .55, .4, wall, .2)
        for j, z in ((k%3, 4.1),):
            east.panel(s-width/3+j*width/3, z, width/3-.3, 2.5, warm("596068"), .1)
        if m.detail:
            for j in (-1, 1):
                east.panel(s+j*width/6, .2, .14, 9.1, dark, .13)
            for z in (3.7, 6.7):
                east.panel(s, z, width, .16, dark, .13)

    # Two chamfered stair towers. Their roofs slope up toward the hall.
    for x0, x1, near, bend, tip, sign in ((11.7,17.5,32,39,40.5,-1), (12.2,18.2,31,37.3,40.1,1)):
        def top(x, y, near=near, bend=bend):
            return max(19.35, 19.35+3.25*(bend-abs(y))/(bend-near))
        a = [(x0,near*sign), (x1,near*sign), (x1,bend*sign), (x0,bend*sign)]
        b = [(x0,bend*sign), (x1,bend*sign), (x1-1.5,tip*sign), (x0+1.4,tip*sign)]
        if sign < 0:
            a, b = a[::-1], b[::-1]
        # The hidden wall between the two pieces is left out.
        for ring in (a, b):
            for p, q in edges(ring):
                if abs(p[1]) == bend and abs(q[1]) == bend:
                    continue
                low = 19 if abs(p[1]) == near and abs(q[1]) == near else BASE
                m.quad((*p,low), (*q,low), (*q,top(*q)), (*p,top(*p)), wall)
            m.quad(*[(*p, top(*p)) for p in ring], standing_seam("8b8779"))
        if m.detail:
            path = [(x0,near*sign), (x0,bend*sign), (x0+1.4,tip*sign), (x1-1.5,tip*sign),
                    (x1,bend*sign), (x1,near*sign)]
            for p, q in zip(path, path[1:]):
                m.beam((*p, top(*p)+.05), (*q, top(*q)+.05), .13, coping, 4)

    # Lower west wing. A ribbed plane rises to a flat monitor above the hall.
    profile = [(-59,13.8), (-51.2,13.8), (-37.7,21.4), (-29.7,21.4)]
    y0, y1 = -22.2, 22.2
    m.quad((-59,y1,BASE), (-59,y0,BASE), (-59,y0,13.8), (-59,y1,13.8), wall)
    m.quad((-29.7,y0,19), (-29.7,y1,19), (-29.7,y1,21.4), (-29.7,y0,21.4), wall)
    m.box(-29.15, 0, BASE, 1.1, 44.4, 19.05-BASE, wall, top=gravel, bottom=False)
    for (a, h), (b, k), roof in zip(profile, profile[1:], (gravel, standing_seam("727d7e"), gravel)):
        m.quad((a,y0,BASE), (b,y0,BASE), (b,y0,k), (a,y0,h), wall)
        m.quad((b,y1,BASE), (a,y1,BASE), (a,y1,h), (b,y1,k), wall)
        m.quad((a,y0,h), (b,y0,k), (b,y1,k), (a,y1,h), roof)
        for y in (y0+.2, y1-.2):
            m.beam((a,y,h+.18), (b,y,k+.18), .24, coping, 4)
    m.box(-58.8, 0, 13.8, .4, 44.4, .45, wall, top=coping, bottom=False)
    m.box(-29.9, 0, 21.4, .4, 44.4, .45, wall, top=coping, bottom=False)
    if m.detail:
        # Seams run down the slope, spaced wide enough to stay calm.
        for i in range(1, 18):
            y = y0+i*44.4/18
            m.beam((-51.2,y,13.88), (-37.7,y,21.48), .07, "8f9998", 4)
    deckside = m.wall((-59,y1), (-59,y0))
    coffers(deckside, [4.44+8.88*i for i in range(5)], 8.2, 7.2, 3.7, tone, line)
    for i, s in enumerate((8.9, 22.2, 35.5)):
        deckside.panel(s, DECK, 3.4, 2.7, warm("55646b") if i == 1 else pane, .07)
        deckside.box(s, DECK+2.8, 4.4, 1.3, .22, coping, .6)

    # Entrance pavilion with a glazed slope between its front wall and the hall.
    x0, x1, y0, y1 = 24.4, 30.7, -10.5, 8.5
    for a, b in (((x0,y0),(x1,y0)), ((x1,y1),(x0,y1))):
        za, zb = (10, 11.95) if a[0] == x0 else (11.95, 10)
        m.quad((*a,BASE), (*b,BASE), (*b,zb), (*a,za), wall)
    m.quad((x0,y0,9.75), (28.6,y0,11.6), (28.6,y1,11.6), (x0,y1,9.75), glass("6d838b"))
    m.box(29.65, (y0+y1)/2, 11.6, 2.1, y1-y0, .35, pale, top=gravel, bottom=False)
    front = m.wall((x1,y0), (x1,y1))
    front.panel(9.5, BASE, 19, 11.6-BASE, pale, 0)
    front.panel(9.5, PLAZA, 9.6, 2.6, pane, .06)
    for i in (1, 2, 4):
        front.panel(5.5+1.6*i, PLAZA+.1, 1.35, 2.35, warm("6b6a5e"), .1)
    front.box(9.5, 8.95, 11, 1.7, .3, coping, .85)
    if m.detail:
        for i in range(7):
            front.panel(4.7+1.6*i, PLAZA, .12, 2.6, dark, .14)
        for i in range(1, 9):
            y = y0+19*i/9
            m.beam((x0,y,9.8), (28.6,y,11.65), .06, "b8bdb8", 4)
        m.light(32, -1, 8.7, 6.5, "ffd29a")

    # Brick plaza at the upper entrance, then a gentle fall to the sidewalk.
    fan = [(x1,-7.4), (33.5,-8.6), (36.5,-10.9), (41,-11.8), (41,11), (37,9.6), (34,6.6), (x1,4.9)]
    m.prism(fan, BASE, PLAZA, brick("a18f79"), paving)
    a, b, c, d = (41,-11.8,PLAZA), (51,-9.5,4.85), (51,9,5.45), (41,11,PLAZA)
    m.quad(a, b, c, d, paving)
    m.quad((41,-11.8,0), (51,-9.5,0), b, a, brick("a18f79"))
    m.quad((51,9,0), (41,11,0), d, c, brick("a18f79"))
    if m.detail:
        rails(m, fan[:4], PLAZA, dark)
        rails(m, fan[4:], PLAZA, dark)
        for y in (-6.6, 4.6):
            lamp(m, 34.4, y, PLAZA)
        bench(m, 38.6, 0, PLAZA, a=1.5708)
    for x, y, h in ((38.6,-9.1,7.8), (39.2,8.2,7.2)):
        m.tree(x, y, PLAZA-.2, h, "live oak")

    # Planted banks and low walls beside the MLK frontage.
    bank = [(19.3,-44.7), (29.5,-44.7), (33,-42.5), (40,-40.5), (42,-34), (33,-31), (28.3,-32.5), (23.8,-39.2)]
    m.prism(bank, BASE, 3.05, wall, leaf("9ccb76"))
    m.prism([(6.2,-40.3), (8.4,-43.2), (12.6,-45.1), (12.8,-41.2), (11.2,-38.9), (6.2,-38.9)],
            BASE, 3.5, wall, leaf("9ccb76"))
    m.box(-14, -43.8, BASE, 26, .45, 6.4, wall, top=pale)
    terrace = [(-41,-22), (-42.5,-31.5), (-36.5,-37.5), (-31.5,-42.8), (-29,-40.8), (-33.4,-35.8), (-28.6,-35.8), (-28.6,-22)]
    m.prism(terrace, BASE, -.05, wall, pavers("c9bda8"))
    m.prism([(-48.5,-22), (-49,-27.5), (-44,-32.2), (-42.5,-31.5), (-41,-22)], BASE, -1, wall, pavers("c9bda8"))

    # Outdoor pool. Five lanes run fifty metres and five more finish halfway.
    deck = [(-91.6,-25.8), (-87.4,-30.4), (-75,-32.4), (-53.4,-31.3), (-47.5,-27), (-48.5,-22), (-58.9,-22),
            (-58.9,27), (-59.2,34.6), (-64.2,34.6), (-72.4,26.3), (-77.8,25.9), (-78,18.1),
            (-82.7,13.2), (-91.2,4.6), (-91.5,-19)]
    pool = [(-87.3,-24.2), (-75.7,-24.2), (-75.7,-28), (-64.3,-28), (-64.3,22.3), (-75.7,22.3), (-75.7,-1.2), (-87.3,-1.2)]
    m.prism(deck, BASE, DECK, wall, cap=False)
    m.cap(deck, DECK, pavers("d8cdb9"), holes=[pool])
    m.sides(pool[::-1], DECK-.2, pool[::-1], DECK, lit_stone("e9e3d2"))
    m.cap(pool, DECK-.2, water("43b4d6"))
    for x0, x1, y0, y1 in ((-75.7,-64.3,-28,22.3), (-87.3,-75.7,-24.2,-1.2)):
        for i in range(1, 5):
            x = x0+(x1-x0)*i/5
            m.box(x, (y0+y1)/2, DECK-.19, .13, y1-y0-.6, .1, "e9eee6" if i%2 else "4a7fae", bottom=False)
        if m.detail:
            for i in range(5):
                x = x0+(x1-x0)*(i+.5)/5
                m.box(x, (y0+y1)/2, DECK-.195, .24, y1-y0-4, .02, "2b6f94", bottom=False)
                for y in (y0-.65, y1+.65):
                    m.box(x, y, DECK, .7, .75, .62, "eee9dc", top="5a6a72", bottom=False)
    m.box(-75.7, -12.7, DECK-.19, .34, 22.6, .2, "f0ebdf", bottom=False)

    # A small shade roof in the notch of the pool and a bench for swimmers.
    m.box(-79.3, 8.4, DECK+2.7, 4.2, 9.4, .2, metal("77808a"))
    if m.detail:
        for x in (-81, -77.6):
            for y in (4.3, 12.5):
                m.box(x, y, DECK, .14, .14, 2.7, dark, bottom=False)
        for y in (6, 10.8):
            bench(m, -79.6, y, DECK, a=1.5708)
        rails(m, deck[9:]+deck[:4], DECK, "a7aba6", 1.5)
        for x, y in ((-61.6,-26), (-61.6,-2), (-61.6,24.4), (-89.3,-10)):
            m.box(x, y, DECK, .16, .16, 6.2, dark, bottom=False)
            m.light(x, y, DECK+6.2, 13, "ffe0b0", True)
