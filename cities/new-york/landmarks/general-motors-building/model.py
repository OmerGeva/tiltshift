"""Projecting white marble piers, dark bay windows and a sunken fan deck."""
from art import ashlar, circle, curtain, glass, metal, rectangle, warm

PLACE = dict(name="General Motors Building", at=[-73.9722872, 40.76355615], angle=-29.027,
             group="tower", order=171, detail=84, view=[-5, 0, 116.1, 16.9, 49.0, 84],
             anchor=[-5, 0, 215], replace=[[1.79, -0.0, 9, 9]])

# Outer face of the marble. The middle of each long side steps forward.
PLAN = [(-49.6, -15), (-19, -15), (-19, -18.6), (17.4, -18.6), (17.4, -15.5), (41.1, -15.5),
        (41.1, 14.6), (17.4, 14.6), (17.4, 17.7), (-19, 17.7), (-19, 14.7), (-49.6, 14.7)]
BASE, PODIUM, OFFICE, LINTEL, TOP = -3.4, 12.6, 204.8, 213.3, 215
DECK, WELL = 214.2, 206.2

MARBLE = ashlar("eeebe3")
OFFICES = curtain("35434d")
SPANDREL = metal("46525a")
SLOT = "242c32"
ZINC = metal("8b979c")


def inset(ring, d):
    """Move every side of a right-angled ring inward by the same distance."""
    out = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        # Counterclockwise: the interior lies to the left of each side.
        if abs(ay-y) < .01:
            out.append((x+(d if by < y else -d), y+(d if x > ax else -d)))
        else:
            out.append((x+(d if y < ay else -d), y+(d if bx > x else -d)))
    return out


def pier(m, w, s, z, top, wide=1.42, front=.86):
    """A canted shaft standing proud of the glass. Its back stays open."""
    path = [w.xy(s-wide/2, -.72), w.xy(s-front/2), w.xy(s+front/2), w.xy(s+wide/2, -.72)]
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), MARBLE)


def tower(m):
    pane = inset(PLAN, .7)
    m.sides(pane, BASE, pane, OFFICE, OFFICES)
    back = inset(PLAN, 1.5)
    m.cap(pane, OFFICE, SLOT, [back])
    m.sides(back, OFFICE, back, LINTEL, SLOT)
    for i, w in enumerate(m.walls(PLAN)):
        a, b = PLAN[i], PLAN[(i+1) % len(PLAN)]
        # Only the Fifth Avenue end reaches the plaza. The podium hides the rest.
        foot = BASE if i in (0, 10, 11) else PODIUM-.9
        if w.length < 5:
            # Glazed slot beside each step, with marble on the outer corner alone.
            s = w.length-.5 if abs(b[1]) > abs(a[1]) else .5
            w.panel(s, foot, 1, LINTEL-foot, MARBLE, 0)
        else:
            n = round(w.length/2.95)
            for j in range(1, n):
                pier(m, w, w.length*j/n, foot, LINTEL)
            for s in (.5, w.length-.5):
                w.panel(s, foot, 1, LINTEL-foot, MARBLE, 0)
                # Inner cheek of the solid corner.
                c = 1 if s < 1 else w.length-1
                p, q = w.xy(c), w.xy(c, -.72)
                if s > 1:
                    p, q = q, p
                m.quad((*p, foot), (*q, foot), (*q, LINTEL), (*p, LINTEL), MARBLE)
        if m.detail:
            step = (OFFICE-PODIUM)/46
            for j in range(47):
                w.panel(w.length/2, PODIUM+j*step-.42, w.length-1.4, .84, SPANDREL, -.64)
    # The marble frame closes over the open slots of the plant storeys.
    m.cap(PLAN[::-1], LINTEL, MARBLE, [back[::-1]])
    m.sides(PLAN, LINTEL, PLAN, TOP, MARBLE)
    rim = inset(PLAN, .65)
    m.cap(PLAN, TOP, MARBLE, [rim])
    m.sides(rim[::-1], DECK, rim[::-1], TOP, "c9c7bf")
    # Lobby glass between the Fifth Avenue piers.
    w = m.walls(PLAN)[11]
    for j in range(10):
        w.panel(w.length*(j+.5)/10, .35, 1.5, 7.4,
                warm("8a7a62") if 2 <= j <= 7 else glass("34434a"), -.6)
    if m.detail:
        w.panel(w.length/2, 7.75, w.length-1.4, .5, ZINC, -.56)


def roof(m):
    x0, x1, y0, y1, c = -43.2, 35, -9.8, 9.6, 3.6
    well = [(x0+c, y0), (x1-c, y0), (x1, y0+c), (x1, y1-c),
            (x1-c, y1), (x0+c, y1), (x0, y1-c), (x0, y0+c)]
    m.cap(inset(PLAN, .65), DECK, "a3a29d", [well])
    m.sides(well[::-1], WELL, well[::-1], DECK, "8d8e8b")
    m.cap(well, WELL, "777b7c")

    # Six cooling fans fill the Madison Avenue end.
    m.box(21.2, 0, WELL, 21.6, 14.8, 5.7, metal("71838e"), bottom=False)
    n = 16 if m.detail else 8
    for i in range(3):
        for j in (-1, 1):
            x, y, z = 21.2+(i-1)*6.9, j*3.5, WELL+5.7
            m.column(x, y, z, 3, .75, metal("8c9ca5"), n, cap=False)
            m.cap(circle(x, y, 3, n), z+.75, metal("a4b1b8"), [circle(x, y, 2.62, n)])
            m.cap(circle(x, y, 2.62, n), z+.3, "35434c")
            if m.detail:
                for k in range(3):
                    m.box(x, y, z+.4, 5.1, .3, .1, metal("7f9099"), k*1.0472, bottom=False)
                m.column(x, y, z+.5, .62, .24, metal("b4bfc4"), 8)

    # Lift and stair housings cross the middle, then the lower plant to the west.
    m.box(-12.6, -.9, WELL, 9, 15.4, 7.2, "8a8c8c", bottom=False)
    m.box(-3.2, .5, WELL, 7.2, 13.2, 8.4, "a69c92", top="a39488", bottom=False)
    m.box(4, .4, WELL, 5.6, 10.6, 6.2, "85898a", bottom=False)
    m.box(-28.4, 1.5, WELL, 19.6, 12.4, 3.4, "7f8485", top="8e9190", bottom=False)
    m.box(-22.6, 3, WELL+3.4, 6.2, 7.2, .5, "d2d1ca", bottom=False)
    for x in (-27.6, -21.8):
        m.column(x, -7.1, WELL, 1.9, 5.1, metal("66747b"), n)
    if m.detail:
        for x, y, a, b, h in [(-34, 4.6, 4.6, 2.2, 1.9), (-34.2, .2, 5, 1.8, 1.6),
                              (-28.6, 5.4, 2.6, 2.8, 2.4), (-28.2, 1, 2.2, 2.2, 1.5)]:
            m.box(x, y, WELL+3.4, a, b, h, ZINC, bottom=False)
        m.box(-3, 1.2, WELL+8.4, 1.3, 1.3, .3, "c6bfb5", bottom=False)
        for y in (-5.6, 5.6):
            m.box(8.6, y, WELL, 3.4, 1.5, 4.3, ZINC, bottom=False)


def podium(m):
    ring = [(-42.7, -30.4), (50, -30.4), (50, 30.4), (-42.7, 30.4)]
    stone, green = "d5d5cf", glass("35534f")
    m.sides(ring, BASE, ring, PODIUM, green)
    # Sunken roof courts at the corners, with a glazed strip on 59th Street.
    courts = [(-31, -22.6, 17, 10.6), (31, -22.6, 21, 10.6), (-31, 22.4, 17, 10.6),
              (31, 22.4, 21, 10.6)]
    holes = [rectangle(*c) for c in courts]
    m.cap(ring, PODIUM, "c5c4bd", holes)
    for h in holes:
        m.sides(h[::-1], PODIUM-1.3, h[::-1], PODIUM, "aaa9a3")
        m.cap(h, PODIUM-1.3, "6c7072")
    m.box(0, 23.6, PODIUM, 27, 5.4, .5, ZINC, top=glass("4c6f69"), bottom=False)
    for x in (-8, 11):
        m.box(x, -23.4, PODIUM, 5, 4, .7, ZINC, top="596367", bottom=False)
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, PODIUM-1.75, w.length+.3, 1.75, stone, .15)
        m.quad(w.pt(-.15, PODIUM, .15), w.pt(w.length+.15, PODIUM, .15),
               w.pt(w.length, PODIUM), w.pt(0, PODIUM), stone)
        w.panel(w.length/2, BASE, w.length+.16, .45-BASE, "aaa9a2", .08)
        n = round(w.length/5.1)
        for j in range(n):
            s = w.length*(j+.5)/n
            # Skip the bays behind the tower on the plaza side.
            if i == 3 and abs(w.xy(s)[1]) < 17:
                continue
            if (3*j+2*i) % 7 in (0, 2, 3):
                w.panel(s, .5, w.length/n-.5, 4.5, warm("80755f"), .05)
            if m.detail:
                w.panel(s-w.length/n/2, .45, .18, PODIUM-2.2, ZINC, .11)
                w.panel(s, .45, .09, PODIUM-2.2, ZINC, .09)
        w.panel(w.length/2, 5.1, w.length, .55, metal("a9b2b2"), .1)


def build(m):
    podium(m)
    tower(m)
    roof(m)
