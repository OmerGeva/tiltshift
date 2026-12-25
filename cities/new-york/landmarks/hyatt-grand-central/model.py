"""Hyatt Grand Central: a bronze mirror wrapped around the Commodore's H plan.

+Y faces the passage beside the Graybar Building, -Y faces 42nd Street,
+X Lexington Avenue and -X the Park Avenue Viaduct.
"""
from math import cos, pi, sin, tau

from art import ashlar, glass, lit, metal, pavement as pave, silvered, warm, window

W, E, S, N = -40.4, 42.05, -31.32, 31.4
TOP = 89.8
SOUTH, NORTH = 27.0, 22.3            # roofs of the two light courts
FLOOR = (TOP-1.1-SOUTH)/21

# Counterclockwise. The two courts bite into the long sides of the block.
PLAN = [(W, S), (-26.6, S), (-26.6, -8.8), (-19, -8.8), (-19, -11), (20.6, -11),
        (20.6, -8.6), (28.2, -8.6), (28.2, S), (E, S), (E, N), (27.8, N),
        (27.8, 5.1), (20.95, 5.1), (20.95, 19.45), (-19.1, 19.45), (-19.1, 4.9),
        (-26.3, 4.9), (-26.3, N), (W, N)]

PLACE = dict(name="Hyatt Grand Central New York", at=[-73.9763378, 40.7520522],
             angle=-29, group="building", detail=90, view=[-4, -2, 58, 18.15, 50, 62],
             anchor=[.6, 4, 101], replace=[[.8, .1, 10, 10]],
             clear=[[1.5, -34.2, 53, 5.6]],
             reflect=[[(W, S), (E, S)], [(E, S), (E, N)], [(W, N), (W, S)]],
             reflectRange=[14, TOP])

SKIN = silvered("7c6b3e")
SHADE = silvered("635735")           # court walls see less of the sky
LINE = "3b3528"
MULLION = "5b5036"
BELT = "544a33"
ROOM = window("6d6341")
PANE = glass("39423f")
SHOP = warm("4d5450")
CHROME = metal("b3ada2")
SLOPE = glass("8b9594")
BLACK = metal("302e2c")
GRANITE = ashlar("8b8178")
DECK = "aaa49a"
PALE = "bfb9ad"
GRAVEL = "8a857c"
STEEL = metal("8d9290")
RUST = "8d5641"


def occupied(face, floor, room):
    n = face*7919 + floor*3571 + room*1291
    n = (n ^ (n >> 5))*2654435761 & 0xffffffff
    return (n >> 16) % 100 < 7


def skin(m, w, face, low, high, tint):
    """Mirror glass, with a tall pane and a shorter spandrel on each floor."""
    s, span = w.length/2, w.length
    w.panel(s, low, span, high-low, tint, 0)
    bays = max(1, round(span/1.44))
    pitch = span/bays
    # Broad square panes on the base, then the guest floors.
    floors = [z for z in (9.8, 14.1, 18.4, 22.7) if low-.1 <= z < high-2]
    floors += [SOUTH+j*FLOOR for j in range(21) if low-.1 <= SOUTH+j*FLOOR < high-2]
    for z in floors:
        rise = FLOOR if z >= SOUTH else 4.3
        if m.detail:
            w.panel(s, z-.06, span, .13, LINE, .05)
            w.panel(s, z+rise*(.34 if z >= SOUTH else .5), span, .09, MULLION, .05)
        else:
            w.panel(s, z-.1, span, .42, BELT, .05)
        level = round(z*10)
        for i in range(bays//2):
            if occupied(face, level, i):
                w.panel((2*i+1)*pitch, z+rise*.38, pitch*1.72, rise*.55, ROOM, .03)
    for i in range(0, bays+1, 1 if m.detail else 4):
        x = min(max(i*pitch, .07), span-.07)
        w.panel(x, low, .12 if m.detail else .19, high-low, MULLION if m.detail else BELT, .075)
    w.panel(s, high-.24, span, .24, LINE, .09)


def inset(ring, d):
    """Move each edge of a right-angled ring inward."""
    result = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            if abs(dx) > abs(dy):
                v = y + (d if dx > 0 else -d)
            else:
                u = x - (d if dy > 0 else -d)
        result.append((u, v))
    return result


def tower(m):
    for i, w in enumerate(m.walls(PLAN)):
        court = 1 <= i <= 7 or 11 <= i <= 17
        low = SOUTH if 1 <= i <= 7 else NORTH if 11 <= i <= 17 else 0
        if i in (0, 8):            # these stand on the full-width street base
            low = SOUTH
        elif i in (10, 18):
            low = NORTH
        elif i == 9:
            low = 14.1
        elif i == 19:
            low = 9.8
        skin(m, w, i, low, TOP, SHADE if court else SKIN)
    # 42nd Street front, continuous below the court roof.
    skin(m, m.wall((W, S), (28.2, S)), 30, 5.4, SOUTH, SKIN)
    skin(m, m.wall((28.2, S), (E, S)), 31, 14.1, SOUTH, SKIN)
    skin(m, m.wall((E, N), (W, N)), 32, 0, NORTH, SHADE)
    # A sunken service walk runs behind the glass parapet.
    rim = inset(PLAN, .5)
    m.cap(PLAN, TOP, "77716a", holes=[rim[::-1]])
    for a, b in zip(rim, rim[1:]+rim[:1]):
        m.quad((*b, TOP-1), (*a, TOP-1), (*a, TOP), (*b, TOP), GRAVEL)
    m.cap(rim, TOP-1, GRAVEL)


def courts(m):
    m.cap([PLAN[1], PLAN[8], *PLAN[7:1:-1]], SOUTH, "a8a196")
    m.cap([PLAN[18], *PLAN[17:10:-1]], NORTH, GRAVEL)
    # Darker sunken terrace with its bulkhead against the south tower wall.
    m.box(1, -16, SOUTH, 24, 10, .12, "7d776f", bottom=False)
    m.box(.6, -13.9, SOUTH, 5.2, 5.8, 3.1, "a99c89", top="cdc5b6", bottom=False)
    if m.detail:
        for x, y, u, v in ((1, -21.1, 24.4, .3), (-11.1, -16, .3, 10), (13.1, -16, .3, 10)):
            m.box(x, y, SOUTH, u, v, .75, PALE, bottom=False)
        for x, u in ((-2, 8.4), (13.5, 4.3)):
            m.box(x, -28.8, SOUTH, u, 2.4, .35, STEEL, top="4c4b49", bottom=False)
        for x in (-15, -7.6, 8):
            m.box(x, 26, NORTH, 4.2, 2.6, 1.7, STEEL, top="6d6f6d", bottom=False)
    for x in (-14, 9):
        m.box(x, 23, NORTH, 6, 3, 2.3, STEEL, top="6d6f6d", bottom=False)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .45, STEEL, 14 if m.detail else 8, cap="2d3030")
    if m.detail:
        for j in range(6):
            a = tau*j/6
            m.tri((x, y, z+.52), (x+r*.9*cos(a), y+r*.9*sin(a), z+.52),
                  (x+r*.9*cos(a+.55), y+r*.9*sin(a+.55), z+.52), PALE)
        m.column(x, y, z+.45, r*.2, .16, STEEL, 6)


def dish(m):
    x, y, z = 13, -9.1, TOP-1
    m.column(x, y, z, .28, 5.2, STEEL, 6)
    if m.detail:
        for u, v in ((-1.2, .9), (1.2, .9), (0, -1.1)):
            m.beam((x+u, y+v, z), (x, y, z+3.6), .1, STEEL, 4)
    # Shallow bowl, tipped toward the southern sky.
    t = .75
    def at(r, a, d):
        u, v = r*cos(a), r*sin(a)
        return (x+u, y-.5-d*cos(t)-v*sin(t), z+5.8+d*sin(t)-v*cos(t))
    n = 16 if m.detail else 9
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        for r, d, q, e in ((0, 0, 1.2, .18), (1.2, .18, 2.15, .62)):
            face = at(r, a, d), at(q, a, e), at(q, b, e), at(r, b, d)
            for shape, tint in ((face, "f2efe6"), (face[::-1], "c5c4bd")):
                if r:
                    m.quad(*shape, tint)
                else:
                    pts = [shape[j] for j in ((0, 1, 2) if shape is face else (1, 2, 3))]
                    m.tri(*pts, tint)
    if m.detail:
        for a in (.5, 2.6, 4.7):
            m.beam(at(2.1, a, .6), at(0, 0, 1.9), .05, STEEL, 3)


def roofs(m):
    z = TOP-1
    # Lexington Avenue wing and the link back to the central penthouse.
    east = [(15.9, -3.25), (30.85, -3.25), (30.85, -27.9), (40.2, -27.9), (40.2, 5.05),
            (36.8, 5.05), (36.8, 6.7), (40.2, 6.7), (40.2, 26.7), (30.4, 26.7),
            (30.4, 5.1), (15.9, 5.1)]
    m.prism(east, z, 92.9, "716b61", cap=DECK)
    m.box(.65, 4, z, 30.5, 14.75, 99.7-z, "9a9387", top=PALE, bottom=False)
    m.box(.65, -5.35, z, 30.5, 3.95, 97.8-z, "857e73", top=DECK, bottom=False)
    m.box(.65, 13.77, z, 30.5, 4.8, 97.6-z, "857e73", top=DECK, bottom=False)
    m.box(-16.25, -4.4, z, 3.3, 3.5, 92.4-z, "857e73", top=DECK, bottom=False)
    # Water-stained plant room, three fan cells and a rust-colored frame.
    m.prism([(-38.2, 14.3), (-29.6, 14.3), (-29.6, 16.9), (-27.4, 16.9), (-27.4, 23),
             (-29.6, 23), (-29.6, 25.4), (-31.9, 25.4), (-31.9, 26.8), (-38.2, 26.8)],
            z, 94.4, "8f8474", cap="bea07f")
    m.box(-33.2, -15.6, z, 8.6, 26.6, .5, DECK, bottom=False)
    for x, y in ((-33.57, 2.1), (-33.77, 6.67), (-33.7, 11.28)):
        m.box(x, y, z+.9, 5.4, 4.3, 4.3, "77766f", top="a4a39b")
        fan(m, x, y, z+5.2, 1.85)
        if m.detail:
            for u in (-2.2, 2.2):
                m.box(x+u, y, z, .3, 4, .9, BLACK, bottom=False)
            for h in (1.5, 2.4, 3.3):
                m.box(x, y, z+h, 5.52, 4.36, .28, "4b4c49", top=False, bottom=False)
    for x, y, base in ((-2.67, -5.21, 97.8), (-12.25, -5.2, 97.8), (13, 13.81, 97.6)):
        m.box(x, y, base, 2.22, 2.08, 1.9, "d3d0c6", bottom=False)
        if m.detail:
            fan(m, x, y, base+1.9, .75)
    # Open boiler stack in a braced frame, behind the plant room.
    x, y, r, top = -29.4, 28.55, 1.85, 106
    n = 18 if m.detail else 10
    ring = [(x+r*cos(tau*i/n), y+r*sin(tau*i/n)) for i in range(n)]
    m.prism(ring, z, top, "5f5149", cap=False)
    core = [(x+.82*(a-x), y+.82*(b-y)) for a, b in ring]
    m.cap(ring, top, "77675b", holes=[core[::-1]])
    m.prism(core[::-1], top-3, top, "2a2725", cap=False)
    m.cap(core, top-3, "171615")
    if m.detail:
        feet = [(x+2.05*cos(tau*i/6), y+2.05*sin(tau*i/6)) for i in range(6)]
        for i, (a, b) in enumerate(feet):
            c = feet[(i+1) % 6]
            m.beam((a, b, z), (a, b, top-.5), .12, RUST, 4)
            for j in range(5):
                h = z+j*3.3
                m.beam((a, b, h), (*c, h+3.3), .07, RUST, 3)
                m.beam((a, b, h+3.3), (*c, h+3.3), .07, RUST, 3)
        for u, v, w, d in ((-33.4, -2.2, 5.6, .35), (-33.4, -6.8, 5.6, .35),
                           (-36, -4.5, .35, 4.6), (-30.8, -4.5, .35, 4.6),
                           (-33.4, -4.5, .35, 4.6)):
            m.box(u, v, z+1.4, w, d, .4, RUST)
        for u, v in ((-36, -2.2), (-30.8, -2.2), (-36, -6.8), (-30.8, -6.8)):
            m.box(u, v, z, .3, .3, 1.4, RUST, bottom=False)
        for u, v, a, b, h in ((-9.4, 8.6, 1, 1, .8), (3.2, 8, .8, .8, .7), (11.7, 5.6, 1, 2, 1),
                              (-6.5, 14.4, 1, .9, 2.9), (7.8, 13.8, 1.2, 1, 2.9)):
            m.box(u, v, 99.7 if v < 11 else 97.6, a, b, h if v < 11 else 1, STEEL, bottom=False)
        for w in m.walls([(15.9, 11.37), (-14.6, 11.37), (-14.6, -3.37), (15.9, -3.37)][::-1]):
            w.panel(w.length/2, 99.3, w.length, .4, PALE, .06)
        # Window-washing track, set just inside the parapet.
        m.edge(inset(PLAN, 1.25), TOP-.55, .07, STEEL, 3)
    dish(m)


def corner(m):
    """Granite piers and two tiers of show windows at Lexington Avenue."""
    walls = ((m.wall((28.2, S), (E, S)), 3), (m.wall((E, S), (E, -3.3)), 6))
    for face, (w, n) in enumerate(walls):
        c, pitch = w.length/2, w.length/n
        w.panel(c, 0, w.length, 14.1, GRANITE, 0)
        for i in range(n):
            s = (i+.5)*pitch
            w.panel(s, .5, pitch*.76, 3.7, SHOP if (i+face) % 3 else PANE, .06)
            for z in (5.9, 10.1):
                on = occupied(40+face, round(z), i) or (i+face) % 4 == 1
                w.panel(s, z, pitch*.78, 3.3, SHOP if on else PANE, .06)
                if m.detail:
                    for k in (-.13, .13):
                        w.panel(s+k*pitch, z, .1, 3.3, BLACK, .1)
        if m.detail:
            for i in range(n+1):
                s = min(max(i*pitch, .45), w.length-.45)
                w.box(s, 5.3, .8, .5, 8.5, CHROME, .2)
            w.box(c, 4.55, w.length, .5, .7, GRANITE, .25)
            w.box(c, 9.3, w.length, .36, .7, GRANITE, .18)
            w.box(c, 13.7, w.length, .5, .4, BLACK, .2)
    # The rest of the Lexington frontage has glass above low dark shops.
    w = m.wall((E, -3.3), (E, N))
    w.panel(w.length/2, 0, w.length, 5.4, BLACK, 0)
    skin(m, w, 33, 5.4, 14.1, SKIN)
    for i in range(7):
        s = (i+.5)*w.length/7
        w.panel(s, .5, 4.1, 3.9, SHOP if i in (1, 2, 5) else PANE, .06)
        if m.detail:
            w.panel(s, .5, .12, 3.9, CHROME, .1)
            w.box(s+w.length/14-.3, 0, .55, .5, 5.2, CHROME, .1)


def restaurant(m):
    """Glazed dining room hung over the 42nd Street sidewalk, 52 m long."""
    w = m.wall((W, S), (28.2, S))
    w.panel(w.length/2, 0, w.length, 5.4, BLACK, 0)
    for i in range(16):
        s = (i+.5)*w.length/16
        w.panel(s, .3, 3.45, 3.7, SHOP if i % 5 in (1, 2) else PANE, .06)
        if m.detail:
            w.panel(s, .3, .1, 3.7, CHROME, .1)
            m.column(*w.xy(s+w.length/32-.1, .5), 0, .38, 5.1, CHROME, 10, cap=False)
    out = 5
    # The western third sits lower, over the hotel's street entrance.
    for a, b, top, low in ((-24.3, -6.6, 11.7, 5.4), (-6.6, 27.7, 14.3, 5.4)):
        w = m.wall((a, S), (b, S))
        span, c = w.length, w.length/2
        eave = 8.7
        arc = [(out-.75*(1-cos(t)), eave+1.35*sin(t)) for t in (0, pi/8, pi/4, 3*pi/8)]
        arc.append((.05, top))
        profile = [(.05, low-.4), (out, low), *arc]
        for (o, z), (p, q) in zip(profile[2:], profile[3:]):
            m.quad(w.pt(0, z, o), w.pt(span, z, o), w.pt(span, q, p), w.pt(0, q, p),
                   SLOPE)
        m.quad(w.pt(0, low-.4, .05), w.pt(span, low-.4, .05), w.pt(span, low, out),
               w.pt(0, low, out), "8f6f5d")
        for s, flip in ((0, False), (span, True)):
            edge = [w.pt(s, z, o) for o, z in profile]
            for j in range(1, len(edge)-1):
                tri = (edge[0], edge[j], edge[j+1])
                m.tri(*(tri if flip else tri[::-1]), PANE)
        bays = round(span/1.75)
        pitch = span/bays
        w.panel(c, low, span, .85, BLACK, out+.02)
        w.panel(c, low+.85, span, eave-low-.85, PANE, out+.02)
        for i in range(bays):
            if a < -7 and i < 5:
                continue
            if i % 6 in (1, 2, 4):
                w.panel((i+.5)*pitch, low+.95, pitch*.9, eave-low-1.05,
                        warm("5d6a68"), out+.05)
        if a < -7:              # pale louvers by the doors
            w.panel(2.5*pitch, low+.1, 5*pitch, eave-low-.2, "d8d3c9", out+.06)
            if m.detail:
                for i in range(18):
                    w.panel((i+.5)*5*pitch/18, low+.1, .13, eave-low-.2, "8c877f", out+.1)
        if m.detail:
            for i in range(bays+1):
                s = min(max(i*pitch, .05), span-.05)
                w.panel(s, low, .1, eave-low, LINE, out+.09)
                for (o, z), (p, q) in zip(arc, arc[1:]):
                    m.quad(w.pt(s-.05, z+.04, o+.03), w.pt(s+.05, z+.04, o+.03),
                           w.pt(s+.05, q+.04, p+.03), w.pt(s-.05, q+.04, p+.03), "687271")
            for j in range(1, 6):
                (o, z), (p, q) = arc[3], arc[4]
                k = j/6
                x, y = o+(p-o)*k, z+(q-z)*k
                m.quad(w.pt(0, y+.05, x+.03), w.pt(span, y+.05, x+.03),
                       w.pt(span, y+.13, x-.03), w.pt(0, y+.13, x-.03), "687271")
        for i in range(2 if a < -7 else 5):          # tapering steel brackets
            s = (i+.5)*span/(2 if a < -7 else 5)
            if not m.detail:
                continue
            for d, flip in ((-.3, False), (.3, True)):
                tri = [w.pt(s+d, 2.7, .05), w.pt(s+d, low, out-.5), w.pt(s+d, low-.3, .05)]
                m.tri(*(tri if flip else tri[::-1]), BLACK)
            m.quad(w.pt(s-.3, 2.7, .05), w.pt(s+.3, 2.7, .05),
                   w.pt(s+.3, low, out-.5), w.pt(s-.3, low, out-.5), BLACK)
        if m.detail:
            for i in range(3):
                m.light(*w.xy((i+.5)*span/3, 3), 3.6, 6.5, "ffc27c")


def viaduct_door(m):
    """Taxi entrance, one storey up beside the elevated road."""
    deck = DECK_LEVEL
    w = m.wall((W, N), (W, S))
    w.panel(w.length/2, 0, w.length, 9.8, BLACK, 0)
    if m.detail:
        for i in range(10):
            w.panel((i+.5)*w.length/10, .5, 4.6, 4.6, PANE, .06)
    c, half = N+1, 10.4
    m.box(W-2.15, -1, deck-.9, 4.3, 30, .9, "8d8378", top="b67c5c")
    for i in range(9):
        w.panel(c+(i-4)*2.3, deck+.05, 2.05, 3.2, SHOP if i % 3 else PANE, .08)
    for i in range(5):
        m.column(*w.xy(c+(i-2)*4.7, 2.7), deck, .42, 3.5, CHROME, 12 if m.detail else 6, cap=False)
    arc = [(3.3, deck+3.4), (3.15, deck+4.15), (2.6, deck+4.75), (.05, deck+6.7)]
    for (o, z), (p, q) in zip(arc, arc[1:]):
        m.quad(w.pt(c-half, z, o), w.pt(c+half, z, o), w.pt(c+half, q, p), w.pt(c-half, q, p),
               SLOPE)
    m.quad(w.pt(c-half, deck+3.4, .05), w.pt(c+half, deck+3.4, .05),
           w.pt(c+half, deck+3.4, 3.3), w.pt(c-half, deck+3.4, 3.3), "a9714c")
    for s, flip in ((c-half, False), (c+half, True)):
        edge = [w.pt(s, deck+3.4, .05), *[w.pt(s, z, o) for o, z in arc]]
        for j in range(1, len(edge)-1):
            tri = (edge[0], edge[j], edge[j+1])
            m.tri(*(tri if flip else tri[::-1]), PANE)
    w.panel(c, deck+3.4, 2*half, .16, lit("ffcf8a"), 3.34)
    if m.detail:
        for i in range(14):
            s = c-half+.05+i*(2*half-.1)/13
            for (o, z), (p, q) in zip(arc, arc[1:]):
                m.quad(w.pt(s-.05, z+.04, o+.03), w.pt(s+.05, z+.04, o+.03),
                       w.pt(s+.05, q+.04, p+.03), w.pt(s-.05, q+.04, p+.03), LINE)
        for s in (c-6, c+6):
            m.light(*w.xy(s, 2.4), deck+2.6, 6, "ffb871")


DECK_LEVEL = 9.8


def pavement(m):
    """Carry the city sidewalk up to the building line on both streets."""
    with m.drape():
        m.cap([(W-1.8, S), (W-1.8, -35.5), (43, -35.41), (43.74, -34.96), (44.3, -34.3),
               (44.55, -33.5), (44.55, 31.4), (E, 31.4), (E, S)], .17, pave("b9b2a7"))


def flags(m):
    for x, tint in ((9, "b94a4a"), (12, "35456f"), (15, "3a3a3e")):
        a, b = (x, S-.1, 18.6), (x, S-3.6, 22)
        m.beam(a, b, .06, CHROME, 4)
        for side in (0, 1):
            q = [(x, S-3.5, 21.9), (x, S-1.5, 19.95), (x+.35, S-1.7, 17.5), (x+.3, S-3.4, 19.2)]
            m.quad(*(q[::-1] if side else q), tint)


def build(m):
    tower(m)
    courts(m)
    roofs(m)
    pavement(m)
    corner(m)
    restaurant(m)
    viaduct_door(m)
    if m.detail:
        flags(m)
