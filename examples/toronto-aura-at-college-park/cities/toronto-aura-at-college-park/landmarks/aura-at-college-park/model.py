"""Aura at College Park, 386 and 388 Yonge Street, Toronto. Original interpretation.

X runs east along Gerrard Street West, Y north up Yonge Street. Tier plans are
simplified from the City's massing record. Tier heights follow the published
terrace floors, 13, 48 and 58, at an estimated storey height. No lettering.
"""
from art import clear_glass, edges, glass, leaf, lit, metal, window, warm

LIME, GRANITE, ROOF, DECK = "d9cfc0", "33373c", "aaa69d", "b9b2a5"
PALE, LINE, STEEL = metal("9fb0b8"), metal("5d7482"), metal("8d989d")
LENS, SLAB, DARK = glass("42707f"), glass("3d5669"), glass("223a45")
RETAIL, SHADE, GUARD = glass("587f7c"), glass("172932"), metal("a8c2c0")
LAMP = lit("ffe6bd")

PITCH = 3.1                                  # estimated residential storey
GROUND, SHOP, DECK4 = 5.6, 18., 23.          # retail base, limestone top, garden
T13, T48, T58, T78 = (49+PITCH*(f-13) for f in (13, 48, 58, 78))
LOW, PEAK = 255.5, 271.4                     # crown screens, PEAK is the survey height

# Survey plans, simplified and counterclockwise.
WESTARC = [(-7, -8.3), (-8.3, -5.2), (-9.1, -2.1), (-9.6, 1.1), (-9.9, 4.3), (-9.8, 7.5),
           (-9.4, 10.7), (-8.8, 13.9), (-7.9, 16.9), (-6.7, 19.8), (-5.3, 22.6),
           (-3.6, 25.3), (-1.7, 27.8), (.4, 30.2), (2.7, 32.3)]
EASTARC = [(18, 29), (19.3, 26.2), (20.2, 23.4), (20.9, 20.5), (21.3, 17.6), (21.5, 14.7),
           (21.5, 11.7), (21.2, 8.8), (20.7, 5.9), (19.8, 2.9), (18.7, -.1), (17.3, -3),
           (15.7, -5.7), (13.8, -8.2), (11.7, -10.6), (9.5, -12.8)]
OVAL = (WESTARC+[(8.5, 32.4), (8.6, 29), (11.1, 29)]+EASTARC+[(-2, -12.9), (-2.1, -8.3)])[::-1]
WEST = [(-11.3, -10.6), (-4.8, -10.6), (-4.8, -8.3), (0, -8.3), (1.2, 28.9),
        (-1.4, 28.9), (-1.4, 30.2), (-11.3, 30.2)]
EAST = [(14.4, -10.6), (19.9, -10.6), (22.6, 5.3), (21, 5.6), (25.2, 30.2), (11.1, 30.2),
        (11.1, 29), (9, 29), (9, -8.3), (14.4, -8.3)]
SHOULDER = [(-11.3, -28), (-1.7, -28), (-1.7, -26.6), (2, -26.6), (2, -24.9), (8.1, -24.9),
            (8.1, -26.6), (11.7, -26.6), (11.7, -28), (16.8, -28), (22.6, 5.3), (21, 5.6),
            (25.2, 30.2), (11.1, 30.2), (11.1, 29), (8.6, 29), (8.5, 32.4), (2.7, 32.4),
            (1.2, 30.8), (1.2, 28.9), (-1.4, 28.9), (-1.4, 30.2), (-11.3, 30.2)]
UPPER = [(-59.7, -27), (-37.5, -27), (-37.5, -29.7), (-11.4, -29.7), (-11.4, -27.6),
         (16.9, -27.6), (16.9, -29.7), (35.4, -29.7), (34.6, 22), (31.8, 22), (33.8, 34.3),
         (10.5, 34.3), (10.5, 31.4), (-.7, 31.4), (-.7, 34.7), (-19.8, 34.7),
         (-19.8, 14.4), (-59.7, 14.4)]
FOURTH = [(-59.4, -26.4), (31.6, -26.4), (31.6, 21.4), (33.2, 33.6), (10.8, 33.6),
          (10.8, 31.2), (-.9, 31.2), (-.9, 33.9), (-16.8, 33.9), (-16.8, 14.1), (-59.4, 14.1)]
STREET = [(-46.3, -25.4), (-20, -25.4), (-20, -27.4), (29.5, -27.4), (33.4, -22.5), (33, 20.2),
          (31, 21.2), (32.8, 33.2), (11, 33.2), (11, 31.2), (-1.2, 31.2), (-1.2, 33.4),
          (-19.4, 33.4), (-19.4, 20.4), (-46.3, 20.4)]
CORNER = [(29.6, -29.6), (35.3, -23.9)]     # recessed street corner below the top band

PLACE = dict(
    name="Aura at College Park", at=[-79.38285, 43.6593], angle=16.45, group="building",
    view=[-2, 3, 122, 16.85, 60, 128], detail=70, anchor=[6, 10, 272],
    replace=[UPPER],
    lot=dict(ground=[[-63.4, -31.8], [38, -31.8], [37.8, 38.2], [-25, 38.2],
                     [-25, 22], [-63.4, 22]], surface="plaza"))


def occupied(a, b, c):
    return (a*53+b*37+c*c*11+b*c*7+c*29+a*b*13) % 89


def rooms(m, w, face, z, top, share=8, inset=.7):
    """Scattered occupied rooms, identical at both scales."""
    n = max(1, round((w.length-.6)/2.9))
    step = w.length/n
    for f in range(int((top-z)/PITCH+.05)):
        for i in range(n):
            k = occupied(face, i, f+round(z/PITCH))
            if k < share:
                w.panel(step*(i+.5), z+f*PITCH+.55, step-inset, 1.9,
                        (window if k % 3 else warm)("6c8291"), .07)


def frame(m, w, z, top, *, tint=PALE):
    """Pale piers and a pale band on every sixth storey, finer lines up close."""
    for s in (.2, w.length-.2):
        w.panel(s, z, .4, top-z, tint, .11)
    for i in range(0, int((top-z)/PITCH)+1, 6):
        if z+i*PITCH < top-1:
            w.panel(w.length/2, z+i*PITCH-.2, w.length, .5, tint, .1)
    if m.detail:
        for i in range(1, int((top-z)/PITCH+.05)):
            if i % 6:
                w.panel(w.length/2, z+i*PITCH-.1, w.length, .28, LINE, .08)
        n = max(1, round(w.length/2.9))
        for i in range(1, n):
            w.panel(w.length*i/n, z, .13, top-z, LINE, .095)


def balcony(m, w, a, b, z, depth=1.65, ends=True):
    """A thin slab and a pale glass guard, drawn from outside only."""
    p, q = w.pt(a, z, depth), w.pt(b, z, depth)
    r, s = w.pt(a, z, 0), w.pt(b, z, 0)
    up = lambda v, h: (v[0], v[1], v[2]+h)
    m.quad(p, q, up(q, 1.25), up(p, 1.25), GUARD)
    m.quad(r, s, q, p, LIME)
    if m.detail:
        m.quad(up(p, .22), up(q, .22), up(s, .22), up(r, .22), DECK)
    if ends:
        m.quad(r, p, up(p, 1.25), up(r, 1.25), GUARD)
        m.quad(q, s, up(s, 1.25), up(q, 1.25), GUARD)
    if m.detail:
        w.panel((a+b)/2, z, b-a, .25, LIME, depth+.03)


def slab(m, ring, top, outer, face):
    """One straight residential slab beside the curved tower."""
    m.prism(ring, T13, top, SLAB, ROOF)
    m.prism(ring, top, top+1, PALE, ROOF)
    for i in outer:
        w = m.wall(ring[i], ring[(i+1) % len(ring)])
        frame(m, w, T13, top)
        rooms(m, w, face+i, T13, top)


def levels(z, top, step=PITCH):
    return [z+i*step for i in range(int((top-z)/step+.05))]


def tower(m):
    m.prism(OVAL, T13, T78, LENS, ROOF)
    slab(m, WEST, T48, (0, 6, 7), 3)
    slab(m, EAST, T58, (0, 1, 3, 4), 17)
    # Long balcony stacks on the park and Yonge Street faces.
    w = m.wall((-11.3, 30.2), (-11.3, -10.6))
    for z in levels(T13+PITCH, T48-3.5*PITCH):
        balcony(m, w, 1.3, 31.1, z)
    w = m.wall((21, 5.6), (25.2, 30.2))
    for z in levels(T13+PITCH, T58-4.5*PITCH):
        balcony(m, w, .3, w.length-.2, z)
    # Loggia stack at the centre of the Gerrard Street face.
    w = m.wall((1.9, -12.9), (8, -12.9))
    m.quad(w.pt(0, T13, .04), w.pt(6.1, T13, .04), w.pt(6.1, T48+2*PITCH, .04),
           w.pt(0, T48+2*PITCH, .04), SHADE)
    for z in levels(T13, T48+2*PITCH):
        balcony(m, w, 0, 6.1, z, .6, m.detail)
    # Small balconies in the four slots between the slabs and the curved tower.
    for a, b, top in (((-4.8, -8.3), (-2.1, -8.3), T48-PITCH), ((11.9, -8.3), (14.4, -8.3), T58-3*PITCH),
                      ((1.2, 28.9), (-1.4, 28.9), T48-4*PITCH), ((11.1, 29), (8.6, 29), T58-3*PITCH)):
        w = m.wall(a, b)
        w.panel(w.length/2, T13, w.length, top-T13+PITCH, SHADE, .06)
        for i, z in enumerate(levels(T13, top)):
            if m.detail or i % 3 == 0:
                balcony(m, w, 0, w.length, z, 1.7, False)


def exposed(p, q):
    """Lowest visible height of a curved bay, behind the two slabs."""
    x, y = (p[0]+q[0])/2, (p[1]+q[1])/2
    if y < -8.4 and x < 10 or y > 29.5 and x > 1.3:
        return T13
    return T48+1 if x < 2 else T58+1


def rim(y, west):
    t = (y+8.3)/40.7 if west else (29-y)/41.9
    return LOW+(PEAK-LOW)*min(1, max(0, t))


def curve(m):
    """Storey lines, rooms and the vertical light lines of the curved glass."""
    for i, (p, q) in enumerate(edges(OVAL)):
        w = m.wall(p, q)
        z = exposed(p, q)
        if w.length > 1.9 and not (p[1] > 28.9 > q[1] or p[1] < -8.2 and q[1] < -8.2 and w.length < 5.1 and p[0] < -1):
            base = z if z == T13 else T13+PITCH*(int((z-T13)/PITCH)+1)
            if not (w.length > 8 and p[1] < -12):
                rooms(m, w, 41+i, base, T78, 9)
            else:
                rooms(m, w, 41+i, T48+2*PITCH, T78, 8)
            if m.detail:
                for f in range(1, int((T78-base)/PITCH)+1):
                    w.panel(w.length/2, base+f*PITCH-.12, w.length, .26, LINE, .05)
                w.panel(.05, z, .16, T78-z, LINE, .065)


def screen(m, path, west):
    """A raked glass screen, one on each side of the roof."""
    cx, cy = 6, 10
    inner = []
    for x, y in path:
        d = ((cx-x)**2+(cy-y)**2)**.5
        inner.append((x+(cx-x)*.45/d, y+(cy-y)*.45/d))
    for (p, q), (r, s) in zip(zip(path, path[1:]), zip(inner, inner[1:])):
        a, b = rim(p[1], west), rim(q[1], west)
        m.quad((*p, T78), (*q, T78), (*q, b), (*p, a), LENS)
        m.quad((*s, T78), (*r, T78), (*r, a), (*s, b), LINE)
        m.quad((*p, a), (*q, b), (*s, b), (*r, a), PALE)
        if m.detail:
            w = m.wall(p, q)
            w.panel(.05, T78, .16, min(a, b)-T78-.1, LINE, .065)
            for k in range(1, 7):
                z = T78+k*PITCH
                if z < min(a, b)-.4:
                    w.panel(w.length/2, z, w.length, .22, LINE, .05)
    for v, u in ((path[0], inner[0]), (path[-1], inner[-1])):
        z = rim(v[1], west)
        for a, b in ((v, u), (u, v)):
            m.quad((*a, T78), (*b, T78), (*b, z), (*a, z), LINE)


def crown(m):
    west = ([(-2.1, -8.3)]+WESTARC+[(8.5, 32.4), (8.6, 29)])[::-1]
    east = ([(11.1, 29)]+EASTARC+[(-2, -12.9), (-2.1, -8.3)])[::-1]
    screen(m, west, True)
    screen(m, east, False)
    # Uneven vertical light lines falling from the crown.
    for path, side in ((west, True), (east, False)):
        for i, (p, q) in enumerate(zip(path[1:], path[2:])):
            w = m.wall(p, q)
            if w.length < 2.5:
                continue
            for j, s in enumerate((.3, 6.1) if w.length > 9 else (.3,)):
                top = rim(w.xy(s)[1], side)-.5
                fall = (24, 15, 33, 19, 41, 22, 29)[(i*3+j*2+side) % 7]
                w.panel(s, top-fall, .3, fall, LAMP, .13)
    # Plant room, open cooling well and parked window-cleaning crane.
    m.prism([(-2, -8), (13.2, -8), (15, -5.4), (18, 0), (19.9, 6), (20.7, 12), (20.4, 19.6),
             (-2, 19.6)], T78, 254.6, STEEL, ROOF)
    for x in (12.2, 16.4):
        m.column(x, 24.4, T78, 1.9, 2.5, STEEL, 12 if m.detail else 8, cap="4b5257")
    m.box(8.6, 14, 254.6, 2.6, 3, 3.2, "d4d2ca")
    m.beam((8.6, 14, 258.3), (6, -7, 258.3), .38, "d4d2ca", 4)
    if m.detail:
        m.box(6, -7, 256.9, 2.6, .7, 1.1, STEEL)
        m.box(11.6, 16, 254.6, 2.2, 1.8, 1.2, "d4d2ca")
        for x, y in EASTARC[2:-2:2]:
            m.beam((x-.5, y, rim(y, False)-1.2), (x-4, y+.4, 254.7), .12, STEEL, 3)
        for x, y in WESTARC[1:-2:2]:
            m.beam((x+.5, y, rim(y, True)-1.2), (x+3.1, y-.2, T78), .12, STEEL, 3)
    m.box(18.1, 28.1, 256, .5, .5, .8, lit("ff4b3e"))


def shoulder(m):
    """Terraced storeys five to thirteen, down to Gerrard Street."""
    m.prism(SHOULDER, GROUND, T13, SLAB, DECK)
    outer = {0: 3, 8: 5, 9: 7, 11: 9, 12: 11, 21: 13, 22: 15}
    for i, face in outer.items():
        w = m.wall(SHOULDER[i], SHOULDER[(i+1) % len(SHOULDER)])
        if i in (0, 8):                      # these piers stand on Gerrard Street
            frame(m, w, GROUND, T13)
        else:
            frame(m, w, DECK4+1.2, T13)
        rooms(m, w, face, DECK4+1.2, T13, 9)
        w.panel(w.length/2, T13, w.length, 1.1, GUARD, 0)
    for a, b in (((-1.7, -26.6), (2, -26.6)), ((2, -24.9), (8.1, -24.9)), ((8.1, -26.6), (11.7, -26.6))):
        m.wall(a, b).panel(((b[0]-a[0])/2), GROUND, b[0]-a[0], T13-GROUND, DARK, .05)
    # The curved tower's north bay runs down to the entrance.
    for i in (15, 16, 17, 18):
        w = m.wall(SHOULDER[i], SHOULDER[i+1])
        w.panel(w.length/2, GROUND, w.length, T13-GROUND, LENS, .05)
        if m.detail and i == 16:
            for z in levels(DECK4+.3, T13):
                w.panel(w.length/2, z, w.length, .26, LINE, .08)
    # Three deep terraces wrap each corner.
    for z in (30.6, 36.8, 43):
        for ring in ([(-13, 28.9), (-13, -30), (0, -30), (0, -26.7), (-1.7, -26.7), (-1.7, -28),
                      (-11.3, -28), (-11.3, 28.9)],
                     [(9.9, -30), (18.5, -30), (23.4, -2), (21.4, -1.7), (16.8, -28), (11.6, -28),
                      (11.6, -26.7), (9.9, -26.7)],
                     [(22.7, 5.3), (27.3, 31.9), (13.7, 31.9), (13.7, 30.2), (25.2, 30.2), (21, 5.6)]):
            m.prism(ring, z, z+.5, LIME, DECK, bottom=True)
            for a, b in list(edges(ring))[:3]:
                w = m.wall(a, b)
                w.panel(w.length/2, z+.5, w.length, .95, GUARD, -.05)
                if m.detail:
                    v = m.wall(b, a)
                    v.panel(v.length/2, z+.5, v.length, .95, GUARD, .1)
        balcony(m, m.wall((2, -24.9), (8.1, -24.9)), 0, 6.1, z, 1.5, False)


def podium(m):
    # Shops behind dark granite piers.
    m.prism(STREET, 0, GROUND, GRANITE, ROOF)
    for k, (a, b) in enumerate(edges(STREET)):
        w = m.wall(a, b)
        n = round(w.length/5.6)
        for i in range(n):
            s = w.length*(i+.5)/n
            on = occupied(k, i, 5) % 5 < 2
            if on or m.detail:
                w.panel(s, .5, w.length/n-1.4, 3.7, window("6b7f80") if on else SHADE, .06)
            if m.detail:
                w.panel(s, .5, .12, 3.7, STEEL, .1)
                w.panel(s, 3.2, w.length/n-1.4, .12, STEEL, .1)
    # Two retail storeys, recessed behind the display at the street corner.
    i = UPPER.index((35.4, -29.7))
    body = UPPER[:i]+CORNER+UPPER[i+1:]
    m.prism(body, GROUND, 11.8, RETAIL, cap=False, bottom=True)
    m.prism(UPPER, 11.8, SHOP, RETAIL, LIME, bottom=True)
    stone = {1: 1, 2: 1, 3: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1, 11: 1, 13: 1, 14: 1, 15: 1}
    for k, (a, b) in enumerate(edges(UPPER)):
        w = m.wall(a, b)
        c = w.length/2
        if k in stone:
            for z, h in ((GROUND, 1.5), (11.3, 1.4), (16.8, 1.7)):
                if z < 7 and k in (6, 7):    # leave the corner cut open below
                    d = w.length-5.8
                    w.box(d/2 if k == 6 else w.length-d/2, z, d, .4, h, LIME)
                else:
                    w.box(c, z, w.length+.3, .4, h, LIME)
        else:
            w.panel(c, GROUND, w.length, SHOP-GROUND, DARK, .04)
        n = max(1, round(w.length/3.4))
        for f, z in enumerate((7.4, 13)):
            for i in range(n):
                if k in (6, 7) and f == 0 and (i > n-3 if k == 6 else i < 2):
                    continue
                if occupied(k+61, i, f) % 9 < 3 and w.length > 5:
                    w.panel(w.length*(i+.5)/n, z, w.length/n-.35, 3.4, window("7f9590"), .06)
        if m.detail:
            for i in range(1, n):
                if k in (6, 7) and (i > n-2 if k == 6 else i < 2):
                    w.panel(w.length*i/n, 12.7, .13, 4.1, LINE, .09)
                else:
                    w.panel(w.length*i/n, 7.1, .13, 9.7, LINE, .09)
            for z in (9.2, 14.8):
                if k not in (6, 7) or z > 12:
                    w.panel(c, z, w.length, .13, LINE, .085)
    # Blank display across the cut corner.
    w = m.wall(*CORNER)
    w.box(w.length/2, 5.9, 7.4, .5, 5.2, STEEL, .2)
    w.panel(w.length/2, 6.2, 6.9, 4.6, "aeb4b5", .5)
    # Dark fourth storey, garden roof and the limestone plant block to the west.
    m.prism(FOURTH, SHOP, DECK4, DARK, DECK)
    for k, (a, b) in enumerate(edges(FOURTH)):
        w = m.wall(a, b)
        w.panel(w.length/2, DECK4, w.length, 1.1, GUARD, 0)
        v = m.wall(b, a)
        v.panel(v.length/2, DECK4, v.length, 1.1, GUARD, .1)
        n = max(1, round(w.length/3.4))
        for i in range(n):
            if occupied(k+83, i, 2) % 11 < 2 and w.length > 9:
                w.panel(w.length*(i+.5)/n, 19, w.length/n-.4, 2.6, window("6b8088"), .06)
            if m.detail and i:
                w.panel(w.length*i/n, SHOP, .13, DECK4-SHOP, LINE, .08)
    box = [(-57.4, -24.1), (-38.6, -24.1), (-38.6, -4.6), (-35.5, -4.6), (-35.5, 13.4), (-57.4, 13.4)]
    m.prism(box, DECK4, 29, LIME, ROOF)
    # Raised rooftop units in the north half of the plant block.
    for x, y, w, d in ((-51.8, 9.3, 7, 4.4), (-51.8, .4, 7.6, 5), (-41.7, 4.6, 7.6, 14)):
        m.box(x, y, 29, w, d, 2.4, STEEL)
        if m.detail:                         # louvres
            for i in range(5):
                m.box(x, y-d*.4+d*.2*i, 31.4, w-.5, d*.09, .14, "5a6266")


def garden(m):
    for x, y, w, d in ((-24.5, -6.5, 17, 10), (-24.5, 6.6, 19, 5.4), (-24, -21.2, 20, 2.2)):
        m.box(x, y, DECK4, w, d, .5, LIME, top=leaf("71804f"), bottom=False)
    m.box(-23.5, -16, DECK4, 18, 5, .08, "8b8378", bottom=False)
    for x, y, h in ((-30, -8, 5), (-24.5, -5, 5.6), (-19, -8.2, 4.8), (-30, 6.8, 3.6), (-20, 6.4, 3.8)):
        m.tree(x, y, DECK4+.4, h)
    if m.detail:
        for x in (-29, -23.5, -18):
            m.box(x, -16, DECK4+.08, 2.6, .7, .5, "a98c68")


def street(m):
    """Glass canopies, the west colonnade and stone fins facing the park."""
    for x, y, w, d in ((4.8, -30.8, 48.4, 2), (-13, 36.1, 22.3, 2.8), (29.5, 35.9, 9.8, 3),
                       (-61.2, -6.6, 2.8, 38.4), (36, -.4, 2.2, 42)):
        m.box(x, y, 4.9, w, d, .16, metal("7fa3a0"))
    for y in (-25.4, -15.6, -5.8, 4, 13):
        m.box(-58.7, y, 0, 1.1, 1.1, GROUND, GRANITE)
    for x in (-45.4, -36.9, -28.4):
        m.box(x, 17.5, 0, 1.1, 5.9, 11, LIME)
    for x in (-41, -32.6, -24):
        m.box(x, 17.6, GROUND, 5.4, 4, .3, glass("6b8b8c"))


def build(m):
    podium(m)
    shoulder(m)
    tower(m)
    curve(m)
    crown(m)
    garden(m)
    street(m)
