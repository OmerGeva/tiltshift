"""240 East 45th Street: a gold-painted brick market front with a stepped parapet.

Local +Y is the East 45th Street frontage, +X runs east towards Second Avenue.
"""
from math import cos, pi
from art import brick, brass, edges, glass, leaf, lit, metal, warm, window

PLACE = dict(name="240 East 45th Street", at=[-73.9714718, 40.7518318], angle=-28.84,
             group="attraction", view=[0, 8, 3.6, 20.7, 57, 250], detail=60,
             anchor=[0, 9, 9.4], replace=[[0, 0, 6, 8]])

HALF, FRONT, REAR = 7.53, 10.98, -10.97      # survey half width and depth
FLOOR, DECK = 4.05, 7.33                     # DECK is the surveyed roof
GOLD = brick("d9a22f")
SIDE = brick("b49a72")
TRIM = "e2ae3c"
IRON = metal("30332f")
FRAME = metal("3f3a35")
ROOF = "8d8f8c"
STEEL = metal("b4bab9")

# Upper bays: centre, width. One pair below the arch, two singles each side.
BAYS = [(-6.15, .95), (-3.3, .95), (0, 2.05), (3.3, .95), (6.15, .95)]
# Street openings from west to east: left, right, sill, kind.
OPENINGS = [(-6.95, -5.45, .75, "shop"), (-5.05, -4.15, 0, "door"),
            (-3.8, -2.35, .75, "shop"), (-1.95, 1.95, 0, "entry"),
            (2.4, 4.1, .45, "shop"), (4.65, 7.1, 0, "gate")]


def skyline():
    """Parapet segments (x0, x1, z0, z1): crow steps around a shallow arch."""
    half = []
    n = 5
    rise = lambda t: 8.12+.38*cos(t*pi/2)
    for i in range(n):
        half.append((1.3*i/n, 1.3*(i+1)/n, rise(i/n), rise((i+1)/n)))
    half += [(1.3, 1.56, 8.24, 8.24), (1.56, 1.78, 8.02, 8.02), (1.78, 2.1, 7.86, 7.86)]
    for centre, top, end in ((3.3, .44, 4.5), (6.15, .62, HALF)):
        cuts = [top+.19*i for i in range(5)]
        z = [8.46-.13*i for i in range(5)]
        for i in reversed(range(1, 5)):
            half.append((centre-cuts[i], centre-cuts[i-1], z[i], z[i]))
        half.append((centre-top, centre+top, z[0], z[0]))
        for i in range(1, 5):
            half.append((centre+cuts[i-1], centre+cuts[i], z[i], z[i]))
        last = centre+cuts[4]
        stop = 6.15-.62-.76 if end < 5 else HALF
        if stop-last > .01:
            half.append((last, stop, 7.86, 7.86))
    return [(-b, -a, q, p) for a, b, p, q in reversed(half)] + half


def parapet(m):
    y, back = FRONT, FRONT-.34
    line = skyline()
    for i, (a, b, p, q) in enumerate(line):
        m.quad((b, y, DECK), (a, y, DECK), (a, y, p), (b, y, q), GOLD)
        m.quad((a, back, DECK), (b, back, DECK), (b, back, q), (a, back, p), "aa8a4c")
        # Brick caps overhang the wall by a few centimetres.
        o = .07
        m.quad((a, back-o, p), (b, back-o, q), (b, y+o, q), (a, y+o, p), TRIM)
        if m.detail:
            m.quad((b, y+o, q-.09), (a, y+o, p-.09), (a, y+o, p), (b, y+o, q), TRIM)
        left = line[i-1][3] if i else DECK
        if p-left > .01:
            m.quad((a, y, left), (a, back, left), (a, back, p), (a, y, p), GOLD)
        right = line[i+1][2] if i+1 < len(line) else DECK
        if q-right > .01:
            m.quad((b, back, right), (b, y, right), (b, y, q), (b, back, q), GOLD)


def shell(m):
    ring = [(-HALF, REAR), (HALF, REAR), (HALF, FRONT), (-HALF, FRONT)]
    # Only the street front is painted. Side and rear walls are common brick.
    m.cap(ring, DECK, ROOF)
    for i, (a, b) in enumerate(edges(ring)):
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, DECK), (*a, DECK), GOLD if i == 2 else SIDE)
    m.quad((-HALF, FRONT, FLOOR), (HALF, FRONT, FLOOR),
           (HALF, FRONT-.5, FLOOR), (-HALF, FRONT-.5, FLOOR), "a47a29")
    # The shop line sits in shadow behind freestanding brick piers.
    inner = [(-HALF, REAR), (HALF, REAR), (HALF, FRONT-.5), (-HALF, FRONT-.5)]
    m.prism(inner, -.7, FLOOR, SIDE, cap=False)
    edge = -HALF
    for left, right, sill, _ in OPENINGS + [(HALF, HALF, 0, "")]:
        m.box((edge+left)/2, FRONT-.25, -.7, left-edge, .5, FLOOR+.7, GOLD,
              top=False, bottom=False)
        if sill:
            m.box((left+right)/2, FRONT-.27, -.7, right-left, .46, sill+.7, GOLD, bottom=False)
        edge = right
    # Low side and rear parapets with clay coping.
    for x in (-HALF+.14, HALF-.14):
        m.box(x, -.17, DECK, .28, 21.6, .4, SIDE, top="b5785a", bottom=False)
    m.box(0, REAR+.14, DECK, 2*HALF-.56, .28, .4, SIDE, top="b5785a", bottom=False)
    # A blank painted panel shows above the one-storey garage next door.
    east = m.wall((HALF, 5.1), (HALF, 10.6))
    east.panel(2.75, 4.15, 5.5, 3.3, "24507a", .05)
    if m.detail:
        for z in (4.35, 7.17):
            east.panel(2.75, z, 5.1, .07, "d8b95b", .07)
        for s in (.24, 5.26):
            east.panel(s, 4.35, .07, 2.89, "d8b95b", .07)


def street(m, w):
    """Glazed shop bays, sliding entrance and a half-open service gate."""
    for left, right, sill, kind in OPENINGS:
        s, width = HALF-(left+right)/2, right-left
        h = 3.35-sill
        pane = {"shop": warm("6f6248"), "entry": warm("7a6040"),
                "door": glass("2f3b3c"), "gate": glass("2b3638")}[kind]
        w.panel(s, sill, width, h, pane, -.4)
        w.panel(s, 3.35, width, FLOOR-3.35, FRAME, -.4)
        if kind == "entry":
            # Dark side lights frame the lit pair of doors.
            for x in (-1.45, 1.45):
                w.panel(s+x, 0, 1, 2.45, glass("39494a"), -.37)
            w.panel(s, 2.45, width, .13, FRAME, -.34)
        if kind == "gate":
            w.panel(s, 0, width-.3, 1.15, "27618a", -.36)
            w.panel(s, 2.72, width, .63, metal("73797a"), -.36)
        if not m.detail:
            continue
        cuts = {"entry": (-1.95, -.95, 0, .95, 1.95), "gate": (-width/2, .2, width/2),
                "shop": (-width/2, width/2), "door": (-width/2, width/2)}[kind]
        for x in cuts:
            w.box(s+x, sill, .1, .12, 3.35-sill, FRAME, -.31)
        if kind == "shop":
            w.box(s, sill, width+.1, .22, .09, TRIM, -.08)
            w.panel(s, sill+.09, width-.1, .55, "d9d3be", -.36)
            w.panel(s, 2.75, width, .08, FRAME, -.34)
        if kind == "entry":
            for x in (-.1, .1):
                w.box(s+x, .85, .04, .06, .6, brass("cbb27a"), -.24)
    # Black cast posts beside the larger openings.
    for x in (-4, -2.15, 2.15, 4.4):
        w.box(HALF-x, 0, .13, .13, 3.6, IRON, .07)


def awning(m, w):
    """Blue-grey glass panes. The centre swells and drops over the entrance."""
    xs = [0, 1.72, 3.44, 5.16, 6.35, 7.53, 8.71, 9.9, 11.62, 13.34, 15.06]

    def lip(s):
        t = max(0, 1-((s-HALF)/2.37)**2)
        return 3.02-.2*t, 1.4+.42*t
    points = [(w.pt(s, 3.92, .3), w.pt(s, *lip(s))) for s in xs]
    for i, ((a, b), (c, d)) in enumerate(zip(points, points[1:])):
        m.quad(b, d, c, a, glass(("475d68", "50666f", "41565f")[i % 3]))
        # The underside is visible from the pavement.
        a, b, c, d = ((*p[:2], p[2]-.06) for p in (a, b, c, d))
        m.quad(a, c, d, b, glass("44545c"))
        m.beam(b, d, .05, FRAME, 4)
        if i in (0, 3, 6, 9):
            m.light(*w.pt((xs[i]+xs[i+1])/2, 2.6, .9), 2.6, "ffc070")
    if m.detail:
        for a, b in points:
            m.beam(a, b, .033, metal("77817f"), 4)
        for s in (.12, 3.3, 5.35, 9.7, 11.75, 14.95):
            # Curled iron props below the glass.
            path = [w.pt(s, 2.35, .06), w.pt(s, 2.42, .48), w.pt(s, 2.7, .86), w.pt(s, 3.1, 1.12)]
            m.rail(path, .025, IRON, 3)
        # An empty iron sign frame, with no lettering.
        for s in (6.7, 8.36):
            m.beam(w.pt(s, 3.2, 1.45), w.pt(s, 4.4, 1.3), .024, IRON, 3)
        m.rail([w.pt(6.7, 4.4, 1.3), w.pt(7.53, 4.72, 1.3), w.pt(8.36, 4.4, 1.3)], .024, IRON, 3)
        for z in (3.55, 4.05):
            m.beam(w.pt(6.7, z, 1.4), w.pt(8.36, z, 1.4), .026, brass("c9a650"), 3)


def upper(m, w):
    # Gutter-like cornice with a weathered sloping top.
    a, b = 0, w.length
    m.quad(w.pt(a, 4, .36), w.pt(b, 4, .36), w.pt(b, 4.28, .42), w.pt(a, 4.28, .42), TRIM)
    m.quad(w.pt(a, 4.28, .42), w.pt(b, 4.28, .42), w.pt(b, 4.42, 0), w.pt(a, 4.42, 0), TRIM)
    m.quad(w.pt(b, 4, 0), w.pt(b, 4, .36), w.pt(a, 4, .36), w.pt(a, 4, 0), "a47a29")
    for s, turn in ((a, 1), (b, -1)):
        p = [w.pt(s, 4, 0), w.pt(s, 4, .36), w.pt(s, 4.28, .42), w.pt(s, 4.42, 0)][::turn]
        m.quad(*p, TRIM)
    for i, (x, width) in enumerate(BAYS):
        s = HALF-x
        w.panel(s, 5.02, width+.14, 1.62, FRAME, .025)
        parts = 2 if width > 1.5 else 1
        each = width/parts
        for j in range(parts):
            u = s+(j-(parts-1)/2)*each
            # One occupied room upstairs. The rest stay dark.
            pane = window("71807c") if i == 3 else glass("55666a")
            w.panel(u, 5.12, each-.12, 1.42, pane, .055)
            if m.detail:
                w.panel(u, 5.8, each-.08, .07, FRAME, .085)
            w.box(u, 4.98, each-.1, .3, .22, "aaa493", .22, top="5b4b36")
            if m.detail:
                for k in range(3 if parts == 1 else 4):
                    t = (k+.5)/(3 if parts == 1 else 4)-.5
                    p = w.pt(u+t*(each-.2), 5.29+.05*((k+i) % 2), .25)
                    m.ellipsoid(*p, .16, .13, .17, leaf(("4d6a3c", "5e7847")[(k+i) % 2]), 5, 3)
        w.box(s, 4.86, width+.42, .15, .12, TRIM, .06)
        # Open wrought-iron hood projecting over every window.
        lo, hi = s-width/2-.24, s+width/2+.24
        for q in (lo, hi):
            m.beam(w.pt(q, 6.94, .05), w.pt(q, 6.62, .92), .035, IRON, 4)
            if m.detail:
                m.rail([w.pt(q, 5.86, .05), w.pt(q, 5.93, .3), w.pt(q, 6.22, .42),
                        w.pt(q, 6.5, .62), w.pt(q, 6.62, .92)], .026, IRON, 3)
                m.rail([w.pt(q, 6.3, .06), w.pt(q, 6.36, .24), w.pt(q, 6.52, .22),
                        w.pt(q, 6.52, .08)], .02, IRON, 3)
        m.beam(w.pt(lo, 6.62, .92), w.pt(hi, 6.62, .92), .035, IRON, 4)
        if m.detail:
            m.beam(w.pt(lo, 6.78, .48), w.pt(hi, 6.78, .48), .02, IRON, 3)
            n = 4 if parts == 2 else 2
            for k in range(1, n):
                q = lo+(hi-lo)*k/n
                m.beam(w.pt(q, 6.94, .05), w.pt(q, 6.62, .92), .02, IRON, 3)
    # Plain cloth banners perpendicular to the wall, without print.
    for x, tint in ((-4.72, "c85f62"), (-1.85, "ddd0a4"), (1.85, "8195b5"), (4.72, "a5b67d")):
        s = HALF-x
        w.box(s, 5.2, .045, .82, 1.62, tint, .62)
        for z in (5.17, 6.85):
            m.beam(w.pt(s, z, 0), w.pt(s, z, 1.09), .028, metal("d7d4c9"), 4)
    # Three small floodlights at the two outer dips and above the arch.
    for x, z in ((-4.72, 7.96), (0, 8.6), (4.72, 7.96)):
        s = HALF-x
        w.box(s, z, .36, .3, .15, FRAME, .3)
        w.panel(s, z+.03, .28, .09, lit("ffe5af"), .47)
        m.light(*w.pt(s, z-.5, .5), 2.4, "ffd48a")
        if m.detail:
            m.beam(w.pt(s, z+.07, -.2), w.pt(s, z+.07, .2), .03, FRAME, 3)
    if m.detail:
        w.panel(w.length/2, 7.55, w.length, .07, TRIM, .035)


def fan_unit(m, x, y, w, d, h, tint, fans):
    m.box(x, y, DECK+.22, w, d, h, tint, bottom=False)
    for u in (-w*.36, w*.36):
        m.box(x+u, y, DECK, .12, d, .22, FRAME, top=False, bottom=False)
    for i in range(fans):
        v = y+d*((i+.5)/fans-.5)
        r = min(w, d/fans)*.36
        m.column(x, v, DECK+.22+h, r, .07, FRAME, 10 if m.detail else 6)
        if m.detail:
            m.column(x, v, DECK+.29+h, r*.32, .03, tint, 6)


def roof(m):
    # Street-side membrane, a low seam, then the patched rear field.
    m.box(0, 7.25, DECK, 14.5, 6.6, .05, "a3a5a1", bottom=False)
    m.box(0, 3.85, DECK, 14.5, .2, .22, "777a78", bottom=False)
    fan_unit(m, -3.7, 6.75, 1.1, 1.25, .85, "d6d9d4", 2)
    fan_unit(m, -3.95, 5.25, 1.1, 1.25, .85, "ccd0cc", 2)
    # Surveyed cooling unit on the eastern edge.
    fan_unit(m, 5.29, 2.65, 2.42, 1.76, 1.5, "98877a", 2)
    # Skylight or hatch in the middle of the rear roof.
    m.box(-.6, -6, DECK, 1.5, 2.3, .55, "767c7c", top="a2aaa9", bottom=False)
    # Green equipment and kitchen exhaust near the northeast corner.
    m.box(5.7, 6.5, DECK+.05, 1.35, 1.5, 1.25, metal("49624f"), bottom=False)
    m.column(6.1, 8.7, DECK+.05, .32, 1.25, STEEL, 10)
    m.column(6.1, 8.7, DECK+1.3, .52, .35, STEEL, 10, .3)
    m.beam((4.2, 3.2, DECK+.45), (5.4, 8.6, DECK+.45), .16, STEEL, 6)
    if not m.detail:
        return
    m.beam((6.85, -10, DECK+.2), (6.85, 1.2, DECK+.2), .1, STEEL, 5)
    for x, y, w, d in ((-3.6, -1.2, 5.2, 7.6), (2.1, -2.5, 3.2, 8.2), (3.7, -8.8, 4.8, 2.6)):
        m.box(x, y, DECK, w, d, .025, "7f8280", bottom=False)
    for x, y in ((1.2, 5.8), (-5.8, 9.2), (-5.7, -4.6), (3.6, -5.9), (-3, -8.9)):
        m.column(x, y, DECK, .11, .62, STEEL, 6)
    m.box(-.6, -6, DECK+.55, .06, 2.3, .05, FRAME, bottom=False)


def build(m):
    front = m.wall((HALF, FRONT), (-HALF, FRONT))
    shell(m)
    parapet(m)
    street(m, front)
    awning(m, front)
    upper(m, front)
    roof(m)
    if m.detail:
        # Two clipped shrubs mark the entrance, as in the street photographs.
        for x in (-2.75, 2.75):
            m.column(x, FRONT+.5, 0, .24, .45, "6b4d3b", 8, .31)
            m.column(x, FRONT+.5, .45, .33, 1.05, leaf("456b3a"), 7, .06)
