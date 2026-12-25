"""31 Smith Street. A two-story cream terracotta corner block at Livingston Street.

Local x follows Livingston Street, y runs back along Smith Street. The
footprint origin used below is the street corner, shifted by OX, OY.
"""

from art import ashlar, brick, glass, lit, metal, warm, window

PLACE = dict(name="31 Smith Street", at=[-73.98752456, 40.69053454], angle=-26.169,
             group="building", view=[-2.2, -.6, 4.6, 19.95, 57, 60],
             replace=[[0, 0, 22, 11]])

OX, OY = 12.5, 7.2
CREAM = ashlar("e6dcc5")
TRIM = "eee5d0"
SHADE = "b9aa8d"
FRIEZE = "d3c5a7"
BLUE = "2d4557"
BLUE_CAP = "3b586c"
STONE = ashlar("e3d6be")
FRAME = "25272b"
PANE = glass("35434d")
SHOP = glass("405663")
SILL, HEAD = 5.2, 7.5
COPING = 10.15
ROOF = 9.0
RECESS = .3


def p(u, v):
    return u-OX, v-OY


NW, SW, SE, NE = p(-1.51, 14.63), p(0, 0), p(25.85, 0), p(26.22, 14.22)


def layout(length, bays):
    """Major pier lines, and the glazed openings between them."""
    k = (length-.5)/sum(b[0] for b in bays)
    s, majors, minors, opens = .25, [.25], [], []
    for size, n in bays:
        a, b = s+.31, s+size*k-.31
        free = b-a-.36*(n-1)
        parts = [free/4, free/2, free/4] if n == 3 else [free/2]*2
        for i, w in enumerate(parts):
            opens.append((a+w/2, w, n == 3 and i == 1))
            a += w
            if i < n-1:
                minors.append(a+.18)
                a += .36
        s += size*k
        majors.append(s)
    return majors, minors, opens


def upper(m, w, plan, rooms):
    majors, minors, opens = plan
    # Set the openings back behind the terracotta piers.
    for i, (s, width, pair) in enumerate(opens):
        w.panel(s, SILL, width, HEAD-SILL, PANE, -RECESS+.02)
        if i in rooms:
            side = width/2 if pair else width
            at = s-width/4 if pair else s
            w.panel(at, SILL+.12, side-.16, HEAD-SILL-.24, warm(rooms[i]), -RECESS+.05)
        if m.detail:
            w.box(s, SILL+1.13, width, .1, .09, FRAME, -RECESS+.07)
            if pair:
                w.box(s, SILL, .1, .1, HEAD-SILL, FRAME, -RECESS+.08)
            for e in (-1, 1):
                w.box(s+e*(width/2-.04), SILL, .08, .08, HEAD-SILL, FRAME, -RECESS+.06)
    for s in majors[1:-1]:
        w.box(s, SILL, .62, .42, HEAD-SILL, CREAM, -.13)
    for s in minors:
        w.box(s, SILL, .36, .34, HEAD-SILL, CREAM, -.17)
    # Parapet, patterned belt and coping.
    w.box(w.length/2, HEAD, w.length, .36, COPING-HEAD, CREAM, -.18, top=TRIM)
    w.box(w.length/2, 7.8, w.length, .1, .55, FRIEZE, .05)
    for s in minors:
        w.box(s, 8.35, .2, .3, 2.15, TRIM, -.07)
    for s in majors[1:-1]:
        w.box(s, 8.35, .46, .5, 2.32, TRIM, -.1)
        w.box(s, 10.67, .3, .38, .25, TRIM, -.1)
    if not m.detail:
        return
    n = round(w.length/.62)
    step = w.length/n
    for i in range(n):
        s = (i+.5)*step
        a, b, c = (w.pt(s-step*.46, 7.88, .115), w.pt(s+step*.46, 7.88, .115),
                   w.pt(s, 8.27, .115))
        m.tri(a, b, c, SHADE)
    w.box(w.length/2, 8.35, w.length, .14, .08, TRIM, .05)
    w.box(w.length/2, 7.72, w.length, .14, .08, TRIM, .05)
    for s in majors[1:-1]:
        for e in (-.12, .12):
            w.panel(s+e, SILL, .05, HEAD-SILL, SHADE, .095)
            w.panel(s+e, 8.55, .05, 1.95, SHADE, .17)
    for s, width, pair in opens:
        if pair:
            # A plain stepped outline over each wide window.
            half = width*.43
            for e in (-1, 1):
                w.panel(s+e*half, 8.65, .05, .7, SHADE, .02)
                w.panel(s+e*(half-.14), 9.33, .33, .05, SHADE, .02)
                w.panel(s+e*(half-.28), 9.36, .05, .22, SHADE, .02)
            w.panel(s, 9.56, 2*half-.52, .05, SHADE, .02)
        else:
            w.box(s, 9.0, .3, .1, .48, FRIEZE, .03)


def base(m, w, plan, entry, awning, sign, rooms):
    """Dark framed shopfront under a pale stone band, after the 2025 work."""
    majors, _, _ = plan
    L = w.length
    w.box(L/2, 3.65, L, .36, 1.12, STONE, -.18)
    w.box(L/2, 4.75, L, .44, .3, BLUE, -.14)
    w.box(L/2, 5.02, L, .56, .18, BLUE_CAP, -.08)
    w.box(L/2, -.8, L, .34, 1.08, FRAME, -.17)
    for s in majors[1:-1]:
        w.box(s, .28, .55, .34, 3.37, STONE, -.17)
    pane = 0
    for a, b in zip(majors, majors[1:]):
        lo = a+(.0 if a == majors[0] else .28)
        hi = b-(.0 if b == majors[-1] else .28)
        n = max(2, round((hi-lo)/1.7))
        width = (hi-lo)/n
        w.panel((lo+hi)/2, .28, hi-lo, 3.37, SHOP, -RECESS+.03)
        for i in range(n):
            s = lo+width*(i+.5)
            if pane in rooms:
                w.panel(s, .45, width-.2, 2.95, window(rooms[pane]), -RECESS+.06)
            if i:
                w.box(s-width/2, .28, .12, .16, 3.37, FRAME, -RECESS+.12)
            if m.detail and pane not in entry:
                w.box(s, .28, width, .14, .12, FRAME, -RECESS+.11)
            if pane in entry:
                w.box(s, 2.55, width, .2, .13, FRAME, -RECESS+.13)
                if m.detail:
                    w.box(s, -.02, width-.1, .12, .3, "555b60", -.02)
                    w.box(s, .28, .08, .16, 2.27, FRAME, -RECESS+.14)
                    for e in (-.16, .16):
                        w.box(s+e, 1.05, .04, .08, .75, metal("b9c0c4"), -RECESS+.27)
            pane += 1
        w.box((lo+hi)/2, 3.5, hi-lo, .2, .15, FRAME, -.12)
    if m.detail:
        w.panel(L/2, 4.19, L, .025, SHADE, .012)
        for i in range(1, round(L/1.2)):
            w.panel(i*L/round(L/1.2), 3.65, .025, 1.1, SHADE, .012)
        for s in majors[1:-1]:
            w.box(s, 4.78, .44, .2, .24, BLUE_CAP, .14)
    # Canvas hood at the separate doorway to the upper floor.
    s, width = awning
    a, b = s-width/2, s+width/2
    back, front = .03, 1.25
    m.quad(w.pt(a, 2.75, front), w.pt(b, 2.75, front), w.pt(b, 3.5, back), w.pt(a, 3.5, back), "22304f")
    m.quad(w.pt(a, 2.45, front), w.pt(b, 2.45, front), w.pt(b, 2.75, front), w.pt(a, 2.75, front), "1b2742")
    for q, turn in ((a, False), (b, True)):
        side = [w.pt(q, 2.45, back), w.pt(q, 2.45, front), w.pt(q, 2.75, front), w.pt(q, 3.5, back)]
        m.quad(*(side[::-1] if turn else side), "1b2742")
    m.quad(w.pt(a, 2.45, back), w.pt(b, 2.45, back), w.pt(b, 2.45, front), w.pt(a, 2.45, front), "1b2742")
    # Blank sign shape. No mark or lettering.
    w.box(sign, 3.98, 3.1, .16, .5, lit("c32942"), .09)
    m.light(*w.xy(sign, 1.1), 2.2, 4.2, "ffc98d")


def corner(m, x, y, a, small=False):
    """Square clustered pier rising through the parapet in short steps."""
    size = .62 if small else .92
    m.box(x, y, SILL, size, size, HEAD-SILL, CREAM, a, top=False)
    m.box(x, y, HEAD, size+.06, size+.06, 2.95, TRIM, a)
    m.box(x, y, 10.45, size*.8, size*.8, .3 if small else .55, TRIM, a)
    if not small:
        m.box(x, y, 11.0, .5, .5, .42, TRIM, a)
        if m.detail:
            for w in m.walls([(x-.49, y-.49), (x+.49, y-.49), (x+.49, y+.49), (x-.49, y+.49)]):
                for e in (-.24, 0, .24):
                    w.panel(.49+e, 8.55, .06, 1.75, SHADE, .012)


def roof(m):
    def box(u, v, z, w, d, h, tint, top=None):
        m.box(*p(u, v), z, w, d, h, tint, top=top, bottom=False)

    # The rear strip has a warmer surface than the main ribbed roof.
    m.quad((*p(4.5, 10.25), 9.03), (*p(18.8, 10.25), 9.03),
           (*p(18.8, 13.7), 9.03), (*p(4.5, 13.7), 9.03), "a79a91")
    box(11.6, 10.1, ROOF, 14.2, .24, 1.65, "a7a49c", "c9c7bf")
    if m.detail:
        for i in range(7):
            u = 5.4+2*i
            m.beam((*p(u, 9.98), 10.45), (*p(u, 9.0), ROOF), .06, "747a7b", 4)
        for i in range(1, 11):
            u = 1.55*i+.7
            m.box(*p(u, 5.2), ROOF, .06, 8.2, .035, "a9a9a2", bottom=False)
        for u, v in ((4.9, 8.8), (9.6, 5.9)):
            m.column(*p(u, v), ROOF, .1, .45, "62686a", 6)
    box(12.0, 11.7, 9.03, 1.0, 1.2, .55, "d2d3cc")
    # Raised east roof, stair bulkhead and the pale pair of long units.
    box(22.6, 3.4, ROOF, 6.0, 4.9, 1.65, "9b8f86", "8b7d77")
    for v in (2.15, 4.55):
        box(20.45, v, 10.65, .95, 2.2, .5, metal("c9d2d0"))
    box(24.45, 7.25, ROOF, 2.5, 3.1, 2.9, brick("8f7a6d"), "77736e")
    # Cooling tower at the city's mapped position, and a neighboring unit.
    box(20.2, 10.15, ROOF+.35, 1.8, 2.6, 1.55, metal("aeb9ba"))
    m.column(*p(20.2, 10.15), 10.9, .65, .22, "5d686b", 12 if m.detail else 8)
    box(22.5, 11.2, ROOF+.35, 1.3, 1.5, 3.0, metal("a5afae"))
    if m.detail:
        for u in (19.55, 20.85):
            box(u, 10.15, ROOF, .14, 2.6, .35, "51595c")
        for u in (22.0, 23.0):
            box(u, 11.2, ROOF, .14, 1.5, .35, "51595c")
        for i in range(5):
            box(20.2, 10.15, 9.6+.24*i, 1.86, 2.66, .06, "7d898b")
        w = m.wall(p(23.2, 5.7), p(25.7, 5.7))
        w.panel(1.2, 10.7, .8, 1.0, "4d5556", .03)
    # Small dish just behind the Livingston parapet.
    m.column(*p(19.0, .95), ROOF, .05, 1.35, "7b8283", 5)
    m.ellipsoid(*p(19.0, .8), 10.55, .5, .14, .5, "c6cac7", 10 if m.detail else 7, 4)


def build(m):
    # Recessed core. The street skins are added in front of it.
    ring = [p(RECESS, RECESS), p(25.85, RECESS), p(26.22, 14.22), p(-1.51+RECESS, 14.61)]
    m.prism(ring, -.8, ROOF, "b8aa95", cap="aeada5")
    # Party wall parapets at the north and east edges.
    for a, b in ((SE, NE), (NE, NW)):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length-.3, .28, .95, "bfb5a4", -.16, top="d5cec0")
    livingston, smith = m.wall(SW, SE), m.wall(NW, SW)
    a = layout(livingston.length, [(5.5, 3), (5.5, 3), (3.7, 2), (5.5, 3), (5.5, 3)])
    b = layout(smith.length, [(1, 3)]*3)
    upper(m, livingston, a, {1: "5d5a54", 6: "56585a", 12: "605a50"})
    upper(m, smith, b, {4: "5a5955", 8: "625b50"})
    base(m, livingston, a, {7, 13}, (24.45, 2.1), 3.0,
         {0: "5b5c58", 2: "565b5c", 4: "605d55", 7: "5a5a55", 9: "575b5b"})
    base(m, smith, b, {0}, (1.3, 2.0), 11.6,
         {3: "5e5c56", 5: "585b5a", 8: "5c5a54"})
    corner(m, SW[0]+.36, SW[1]+.36, 0)
    corner(m, SE[0]-.3, SE[1]+.22, 0, True)
    corner(m, NW[0]+.3, NW[1]-.3, 0, True)
    roof(m)
