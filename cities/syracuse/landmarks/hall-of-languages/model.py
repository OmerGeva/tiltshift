"""Hall of Languages · Syracuse University, Syracuse, New York.

Local axes run along the building: +X east, +Y to the north front. Zero is the
surveyed grade at the middle of the block, 172.6 m on the lidar's vertical datum.
"""
from math import cos, pi, sin
from art import ashlar, brass, glass, lit_stone, metal, shingle, warm
from architecture import steps
from details import roundel

PLACE = {'name': 'Hall of Languages',
 'at': [-76.134523, 43.038566],
 'angle': -.35,
 'group': 'attraction',
 'view': [0, 0, 11, 19.05, 60, 157],
 'detail': 67,
 'replace': [],
 'anchor': [0, 11.7, 33]}

STONE = ashlar("c6c5bd")
PALE = lit_stone("d8d6cc")
TRIM = "d0d1cc"
SLATE = shingle("4b5361")
ROOF = "62686f"
DARK = glass("4b5a66")
ROOM = warm("5b676e")
IRON = metal("8fa09f")

# Eave outlines, from the survey. Walls stand .7 m inside them.
CENTRE = [(-8.9,-12.8),(8.9,-12.8),(8.9,7.6),(8.2,7.6),(8.2,13.4),(4.7,13.4),
          (4.7,15.3),(-4.7,15.3),(-4.7,13.4),(-8.2,13.4),(-8.2,7.6),(-8.9,7.6)]
EAST = [(2,-9.5),(13.9,-9.5),(13.9,-15.1),(26.6,-15.1),(26.6,-8.3),(27.3,-8.3),
        (27.3,8.3),(26.6,8.3),(26.6,14.5),(19.9,14.5),(19.9,15.2),(13.7,15.2),
        (13.7,11.3),(2,11.3)]


def inset(ring, d):
    """Move every side of a right-angled counterclockwise outline inward."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        qx, qy = ring[(i+1) % n]
        for ax, ay, bx, by in ((px, py, x, y), (x, y, qx, qy)):
            if abs(ax-bx) < 1e-9:
                x -= d if by > ay else -d
            else:
                y += d if bx > ax else -d
        out.append((x, y))
    return out


def square(x, y, r):
    return [(x-r, y-r), (x+r, y-r), (x+r, y+r), (x-r, y+r)]


def build(m):
    count = [0]

    def pane():
        """A few scattered rooms are occupied. Same rooms at both scales."""
        count[0] += 1
        k = count[0]
        return ROOM if (k*k*7+k*13) % 29 < 6 else DARK

    def window(w, s, z, width, h, arched=True, paint=None):
        fill = paint or pane()
        if not m.detail:
            if arched:
                w.arch(s, z, width, h, fill, .07, 3)
            else:
                w.panel(s, z, width, h, fill, .07)
            return
        if arched:
            w.arch(s, z-.05, width+.5, h+.3, PALE, .05, 8)
            w.arch(s, z, width, h, fill, .1, 8)
            w.box(s, z+h-.03, .3, .3, .4, TRIM)
        else:
            w.panel(s, z-.05, width+.36, h+.28, PALE, .05)
            w.panel(s, z, width, h, fill, .1)
        w.box(s, z-.2, width+.55, .36, .18, TRIM)
        w.panel(s, z, .09, h-.05, TRIM, .14)
        if h > 1.9:
            w.panel(s, z+h*.52, width, .09, TRIM, .15)

    def cornice(eaves, z):
        """Bracketed metal eave. Its outer edge is the surveyed line."""
        if m.detail:
            m.prism(inset(eaves, .5), z-1.25, z-1.0, PALE)
            m.prism(inset(eaves, .35), z-.55, z-.3, TRIM, bottom=True)
        m.prism(eaves, z-.3, z, TRIM, bottom=m.detail)

    def belt(plan, z, d):
        """String course. The distant version drops the unseen caps."""
        m.prism(inset(plan, -d), z, z+.3, PALE, cap=None if m.detail else False)

    def brackets(w, z):
        n = max(1, round(w.length/1.15))
        for i in range(n):
            w.box((i+.5)*w.length/n, z-.95, .22, .9, .4, TRIM)

    def pilasters(w, z, top):
        for s in (.42, w.length-.42):
            w.box(s, z, .84, .24, top-z, STONE)

    def chimney(x, y, z, top, r):
        if not m.detail:
            m.box(x, y, z, 2*r, 2*r, top-.25-z, STONE, top=False, bottom=False)
            m.box(x, y, top-.25, 2*r+.2, 2*r+.2, .25, TRIM, bottom=False)
            return
        m.box(x, y, z, 2*r, 2*r, top-1.35-z, STONE, top=False, bottom=False)
        m.box(x, y, top-1.35, 2*r+.35, 2*r+.35, .25, TRIM)
        m.box(x, y, top-1.1, 2*r-.2, 2*r-.2, .85, STONE, top=False, bottom=False)
        m.box(x, y, top-.25, 2*r+.1, 2*r+.1, .25, TRIM)
        for w in m.walls(square(x, y, r-.1)):
            w.arch(w.length/2, top-1.08, r*.75, .72, "343a40", .03, 6)

    def dome(x, y, profile, crest):
        """Square convex roof with pale hips, crowned with iron cresting."""
        for (r, z), (q, top) in zip(profile, profile[1:]):
            a, b = square(x, y, r), square(x, y, q)
            m.sides(a, z, b, top, SLATE)
            if m.detail:
                for p, o in zip(a, b):
                    m.beam((*p, z), (*o, top), .1, TRIM, 4)
        r, z = profile[-1]
        m.prism(square(x, y, r+.02), z, z+.12, TRIM, cap=False, roof=square(x, y, r+.18))
        m.prism(square(x, y, r+.18), z+.12, z+.38, TRIM, cap=ROOF)
        z += .38
        ring = square(x, y, r+.05)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.wire((*a, z+crest*.7), (*b, z+crest*.7), .035, IRON)
            m.wire((*a, z), (*a, z+crest), .05, IRON)
            if m.detail:
                m.wire((*a, z+crest*.3), (*b, z+crest*.3), .025, IRON)
                for j in range(1, 6):
                    p = [u+(v-u)*j/6 for u, v in zip(a, b)]
                    m.wire((*p, z), (*p, z+crest*(1 if j % 2 else .7)), .025, IRON)

    # ---- Wings: two storeys on a raised basement, with a glazed slate attic.
    for side in (1, -1):
        eaves = EAST if side > 0 else [(-x, y) for x, y in EAST[::-1]]
        plan = inset(eaves, .7)
        m.prism(plan, -3.6, 14.0, STONE, cap=False)
        for z, d in ((2.75, .15), (7.65, .12)):
            if m.detail or z > 5:
                belt(plan, z, d)
        cornice(eaves, 14.15)
        low, attic = inset(eaves, .5), inset(eaves, 1.15)
        m.sides(low, 14.15, attic, 14.95, SLATE)
        m.sides(attic, 14.95, attic, 16.45, TRIM)
        rim, deck = inset(eaves, .95), inset(eaves, 5)
        m.prism(rim, 16.45, 16.75, TRIM, cap=False, bottom=True)
        m.sides(rim, 16.75, deck, 17.45, ROOF)
        m.cap(deck, 17.45, ROOF)
        def span(x0, x1, y0, y1):
            x0, x1 = sorted((side*x0, side*x1))
            return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.prism(span(3, 21.6, -4.45, 6.2), 17.44, 18.2, ROOF, roof=span(3, 17, -1.5, 3.2))

        for wall, top in zip(m.walls(plan), m.walls(attic)):
            (ax, ay), (bx, by) = wall.a, wall.b
            mx, my, n = abs(ax+bx)/2, (ay+by)/2, wall.length
            if mx < 7 or n < 1.2 and mx < 25:
                continue
            across = abs(ay-by) < .01
            if m.detail and n > 1.2:
                pilasters(wall, -1.2, 12.9)
                brackets(wall, 14.15)
            # Columns of windows on each frontage.
            if across and mx < 13:                 # recess beside the centre
                spots = [side*10.95-1.45, side*10.95+1.45]
                bays = [abs(v-ax) for v in spots]
            elif across and my > 14.2:             # tower bay
                bays = [n/2]
            elif across and my > 0:                # north ends
                bays = [n*.3, n*.7]
            elif across:                           # south ends
                bays = [n*.2, n*.5, n*.8]
            elif mx > 26.5:                        # long side between chimneys
                bays = [n/2-3, n/2, n/2+3]
            elif mx > 25:
                bays = [n*.3, n*.7] if n > 3 else []
            elif n > 3:                            # narrow return walls
                bays = [n/2]
            else:
                bays = []
            for s in bays:
                rear = across and my < 0 and mx < 13
                if not rear:
                    window(wall, s, .75, 1.15, 1.6, False)
                    window(wall, s, 3.65, 1.2, 3.3)
                window(wall, s, 8.55, 1.2, 3.25)
            if not across and mx > 26.5:
                for s in (n/2-5.05, n/2+5.05):
                    roundel(wall, s, 6.75, .42, DARK, PALE, .1, .17, 12 if m.detail else 6)
                    if m.detail:
                        wall.arch(s, 1.0, 1.4, 3.5, PALE, .06, 6)
                    wall.arch(s, 1.0, 1.1, 3.25, "42544f", .11, 6 if m.detail else 3)
                    steps(wall, s, 1.0, 1.7, 1.5, 1.2 if side < 0 else 2.4, STONE,
                          count=6 if m.detail else 2, out=.1)
                # Broad pier below each chimney.
                for s in (n/2-6.9, n/2+6.9):
                    wall.box(s, -3.6, 1.5, .36, 16.5, STONE)
            # Attic lights behind the eave.
            k = top.length
            if k > 2.4:
                q = max(1, round((k-.6)/1.55))
                for i in range(q):
                    top.panel(.3+(k-.6)*(i+.5)/q, 15.2, 1.12, 1.02, pane(), .05)
            if m.detail and (mx > 26.5 or across and mx > 19 and n > 4):
                # One little round-headed dormer over each broad front.
                s = k/2
                top.box(s, 14.4, 1.5, 1.1, 1.25, TRIM, .2)
                top.arch(s, 14.5, 1.4, 1.75, TRIM, .79, 8)
                top.arch(s, 14.65, .85, 1.3, DARK, .83, 8)
        for y in (6.9, -6.9):
            chimney(side*25.95, y, 14, 19.45, .87)
        chimney(side*15.1, -12.6, 14, 19.45, .5)

        # End towers: plain base, tall round-headed lantern, slate dome.
        x, y = side*16.85, 12.45
        m.box(x, y, 14.1, 4.6, 4.5, 3.1, STONE, bottom=False)
        m.box(x, y, 17.2, 4.8, 4.7, .3, PALE)
        core = square(x, y, 1.93)
        m.prism(core, 17.5, 21.1, STONE, cap=False)
        for w in m.walls(core):
            s = w.length/2
            window(w, s, 18.0, 1.15, 2.85)
            if m.detail:
                for j in (-.38, .38):
                    w.arch(s+j, 14.95, .4, 1.55, DARK, .42, 4)
                pilasters(w, 17.5, 21.1)
                w.arch(s, 20.4, 2.1, 1.45, TRIM, .37, 10)
                w.arch(s, 20.4, 1.45, 1.05, STONE, .4, 10)
        m.prism(square(x, y, 2.1), 21.05, 21.4, TRIM, cap=False, roof=square(x, y, 2.3))
        m.prism(square(x, y, 2.3), 21.4, 21.8, TRIM)
        dome(x, y, [(1.98, 21.8), (1.95, 22.6), (1.78, 23.5), (1.5, 24.4), (1.12, 25.12)], .6)

        # Lean-to glass vestibule in the rear recess.
        x0, x1 = sorted((side*9.0, side*13.2))
        frame = metal("a9b0b0")
        front, back = -12.1, -8.8
        m.quad((x0, front, -1.2), (x1, front, -1.2), (x1, front, 6.5), (x0, front, 6.5), DARK)
        m.quad((x0, front, 6.5), (x1, front, 6.5), (x1, back, 8.4), (x0, back, 8.4), glass("6f8791"))
        for x in (x0, x1):
            a, b, c, d = (x, front, -1.2), (x, back, -1.2), (x, back, 8.4), (x, front, 6.5)
            m.quad(*((a, b, c, d) if x == x1 else (b, a, d, c)), DARK)
        for i in range(5 if m.detail else 2):
            x = x0+(x1-x0)*i/(4 if m.detail else 1)
            m.box(x, front, -1.2, .14, .16, 7.7, frame)
            m.beam((x, front, 6.55), (x, back, 8.45), .08, frame, 4)
        for z in (1.6, 4.2, 6.4) if m.detail else (6.4,):
            m.box((x0+x1)/2, front, z, x1-x0, .2, .16, frame)

    # ---- Centre: one storey higher, steep slate mansard and four chimneys.
    plan = inset(CENTRE, .7)
    m.prism(plan, -3.6, 18.8, STONE, cap=False)
    for z, d in ((2.75, .15), (7.65, .12), (12.6, .12)):
        if m.detail or z > 5:
            belt(plan, z, d)
    cornice(CENTRE, 19.0)
    base = [(-8.3, -12.2), (8.3, -12.2), (8.3, 12.8), (-8.3, 12.8)]
    crown = [(-7.15, -11.1), (7.15, -11.1), (7.15, 11.0), (-7.15, 11.0)]
    m.sides(base, 19.0, crown, 23.25, SLATE)
    rim = inset(crown, -.3)
    m.prism(rim, 23.25, 23.7, TRIM, cap=False, bottom=True)
    top = [(-2, -5), (2, -5), (2, 5), (-2, 5)]
    m.sides(rim, 23.7, top, 25.0, ROOF)
    m.cap(top, 25.0, ROOF)
    for x, y in ((7.45, 7.0), (8.2, -5.9)):
        for side in (-1, 1):
            chimney(side*x, y, 18.6, 25.5, .8)
    # Raised curb with four skylights, plus the roof hatch.
    m.box(-.45, -4.0, 24.1, 9.6, 1.9, 1.5, TRIM, bottom=False, top=ROOF)
    for i in range(4):
        m.box(-3.95+i*2.35, -4.0, 25.6, 1.4, 1.35, .12, glass("a9bcc5"), bottom=False)
    m.box(1.6, 2.7, 24.6, 1.5, 2.5, 1.2, metal("b8bcbc"), bottom=False)
    for i, wall in enumerate(m.walls(plan)):
        n = wall.length
        if m.detail and n > 1.3:
            pilasters(wall, -1.2, 17.7)
            brackets(wall, 19.0)
        if i == 0:
            for j in range(5):
                s = (j+.5)*n/5
                window(wall, s, .75, 1.15, 1.6, False)
                for z in (3.65, 8.55, 13.4):
                    window(wall, s, z, 1.2, 3.25)
        elif i in (4, 8):
            window(wall, n/2, .75, 1.15, 1.5, False)
            for z in (3.65, 8.55, 13.4):
                window(wall, n/2, z, 1.2, 3.25)
        elif i in (3, 9):
            for z in (3.65, 8.55, 13.4):
                window(wall, n/2, z, 1.1, 3.25)
        elif i in (1, 11):
            # Upper lights over the wing roofs, hidden from the street.
            continue
        elif i == 6:
            for j, width in ((-2.45, 1.25), (0, 1.3), (2.45, 1.25)):
                window(wall, n/2+j, 8.55, width, 3.25)
                window(wall, n/2+j, 13.4, width if j else 1.75, 3.25 if j else 3.6)
            portal(m, wall, n/2, window)
    # Dormer strips on the rear mansard.
    rear = m.wall((-7.7, -11.85), (7.7, -11.85))
    for s in (4.3, 10.6):
        rear.box(s, 19.3, 2.2, 1.5, 3.3, TRIM, .1, top=ROOF)
        rear.panel(s, 20.0, 1.6, 2.0, pane(), .9)

    clock_tower(m, dome, window, pilasters)


def portal(m, w, s, window):
    """Round-headed entrance, flanking lights and a swept cornice. No text."""
    out = .62
    w.box(s, 1.55, 8.6, out, 5.75, STONE, out/2)
    w.arch(s, 1.6, 2.7, 5.35, PALE, out+.05, 12 if m.detail else 6)
    w.arch(s, 1.6, 2.1, 5.0, "e2dcc6", out+.1, 12 if m.detail else 6)
    w.panel(s, 1.6, 1.8, 2.75, "355650", out+.15)
    w.panel(s, 4.35, 1.8, .6, DARK, out+.15)
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*.45, 2.6, .56, 1.5, DARK, out+.19)
            w.arch(s+side*.43, 5.2, .45, .95, DARK, out+.15, 6)
        w.panel(s, 1.6, .05, 2.75, "20342f", out+.2)
    for side in (-1, 1):
        w.arch(s+side*2.55, 2.5, .95, 3.9, DARK, out+.06, 8 if m.detail else 4)
        for j in (1.65, 3.65):
            w.box(s+side*j, 1.55, .6, .3, 4.1, PALE, out+.1)
            if m.detail:
                w.box(s+side*j, 1.55, .78, .5, .55, PALE, out+.1)
                w.box(s+side*j, 5.05, .8, .5, .6, TRIM, out+.1)
        # Straight ends of the entablature.
        w.box(s+side*3.3, 7.05, 2.7, 1.3, .35, TRIM, .45)
        m.beam(w.pt(s+side*3.65, 4.25, out+.2), w.pt(s+side*3.65, 4.3, out+.6), .06, "3e5356")
        m.light(*w.pt(s+side*3.65, 4.55, out+.65), 5.5, "ffd8a0", True)
    n = 10 if m.detail else 5
    arc = [(-2*cos(pi*i/n), 7.22+.95*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        near, far = 1.1, 0
        m.quad(w.pt(s+a, z+.18, near), w.pt(s+b, t+.18, near), w.pt(s+b, t+.18, far), w.pt(s+a, z+.18, far), TRIM)
        m.quad(w.pt(s+a, z-.17, near), w.pt(s+b, t-.17, near), w.pt(s+b, t+.18, near), w.pt(s+a, z+.18, near), TRIM)
        m.quad(w.pt(s+a, 7.0, .7), w.pt(s+b, 7.0, .7), w.pt(s+b, t, .7), w.pt(s+a, z, .7), PALE)
    steps(w, s, 1.55, 9.2, 2.3, 1.5, "a8a59c", count=9 if m.detail else 3, out=out)
    if m.detail:
        for side in (-1, 1):
            a, b = w.pt(s+side*1.35, 2.45, out+.25), w.pt(s+side*1.35, 1.1, out+2.3)
            m.beam(a, b, .045, "2a3033")
            for p in (a, b):
                m.beam((p[0], p[1], p[2]-.95), p, .06, "2a3033")


def clock_tower(m, dome, window, pilasters):
    """The 1886 centre tower: clock, louvred belfry, parapet and slate dome."""
    x, y = -.05, 11.75
    core = square(x, y, 2.6)
    m.prism(core, 18.9, 23.3, STONE, cap=False)
    m.prism(square(x, y, 2.75), 23.3, 23.55, TRIM, bottom=True)
    m.prism(square(x, y, 2.95), 23.55, 23.9, TRIM, bottom=True)
    front = m.walls(core)[2]
    s = front.length/2
    if m.detail:
        for w in m.walls(core):
            pilasters(w, 19.0, 23.3)
    for j in (-1.45, 1.45):
        front.box(s+j, 19.0, .42, .4, 4.3, PALE, .1)
    # Scrolled shoulders, simplified to stepped stone buttresses.
    for side in (-1, 1):
        for a, b, h in ((2.6, 3.25, 2.0), (3.25, 3.75, 1.2), (3.75, 4.15, .55)):
            front.box(s+side*(a+b)/2, 19.0, b-a, .7, h, STONE, -.4, top=TRIM)
    for j in (-.42, .42):
        front.arch(s+j, 19.35, .68, 1.65, ROOM, .12, 8 if m.detail else 4)
    if m.detail:
        front.clock(s, 22.05, .84, .16, hour=10, minute=9)
    else:
        z, r = 22.05, .84
        for i in range(10):
            a, b = 2*pi*i/10, 2*pi*(i+1)/10
            from art import washed
            m.tri(front.pt(s, z, .16), front.pt(s+r*cos(a), z+r*sin(a), .16),
                  front.pt(s+r*cos(b), z+r*sin(b), .16), washed("fff2d0"))
    # Curved hood over the dial.
    n = 8 if m.detail else 4
    arc = [(s-1.3*cos(pi*i/n), 23.3+.75*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad(front.pt(a, z+.2, .75), front.pt(b, t+.2, .75), front.pt(b, t+.2, -.3), front.pt(a, z+.2, -.3), TRIM)
        m.quad(front.pt(a, z-.12, .75), front.pt(b, t-.12, .75), front.pt(b, t+.2, .75), front.pt(a, z+.2, .75), TRIM)
        m.quad(front.pt(a, 23.2, .5), front.pt(b, 23.2, .5), front.pt(b, t, .5), front.pt(a, z, .5), PALE)

    bell = square(x, y, 2.3)
    white = "d3d2cb"
    m.prism(bell, 23.9, 26.7, white, cap=False)
    for w in m.walls(bell):
        for j in (-1.15, 0, 1.15):
            c = w.length/2+j
            if m.detail:
                w.arch(c, 24.5, .82, 1.35, TRIM, .04, 8)
            w.arch(c, 24.6, .56, 1.12, "59636a", .08, 8 if m.detail else 4)
            if m.detail:
                for k in range(3):
                    w.panel(c, 24.72+k*.24, .54, .06, "9aa0a0", .11)
        if m.detail:
            pilasters(w, 23.9, 26.5)
            for j in range(8):
                w.box((j+.5)*w.length/8, 26.42, .16, .8, .28, TRIM)
    m.prism(square(x, y, 2.5), 26.45, 26.75, TRIM, cap=False, roof=square(x, y, 2.85), bottom=True)
    m.prism(square(x, y, 2.88), 26.75, 27.2, TRIM)
    m.prism(square(x, y, 2.35), 27.2, 28.15, white, cap=False)
    m.prism(square(x, y, 2.55), 28.15, 28.4, TRIM, bottom=True)
    dome(x, y, [(2.25, 28.4), (2.23, 29.1), (2.1, 29.85), (1.88, 30.6), (1.56, 31.27)], .65)
