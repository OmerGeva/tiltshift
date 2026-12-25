"""Museum of the American Revolution, Third and Chestnut Streets, Philadelphia.

+X runs south along Third Street and +Y runs east, so Third Street is on the
negative Y side and Chestnut Street is at negative X. Wall lines and roof
levels follow the federal laser survey. Zero is the entrance plaza. Openings,
ornament and the alley front are drawn by eye.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, glass, metal, standing_seam, warm

PLACE = dict(
    name="Museum of the American Revolution",
    at=[-75.14567316, 39.94819896],
    angle=-99.756,
    group="attraction",
    view=[-2, -4, 9, 18.55, 58, 132],
    detail=70,
    replace=[[[-29.5, -13.65], [-8.4, -13.65], [-8.4, -26.3], [26.85, -26.3], [26.85, -21.2],
              [28.95, -21.2], [28.95, 26.4], [-25.25, 26.4], [-25.25, 14.1], [-29.5, 14.1]]],
    lot=dict(ground=[[-31.8, -17.2], [-11.7, -17.2], [-11.7, -27.6], [27.0, -27.6], [27.0, -21.5],
                     [29.05, -21.5], [29.05, 27.2], [-25.5, 27.2], [-25.5, 15.2], [-31.8, 15.2]],
             surface="plaza"),
)

BRICK = brick("9f6050")
SHADE = brick("834c3f")
RING = "8a4a3b"
STONE = ashlar("dcd5c6")
PALE = ashlar("e9e3d6")
GRANITE = ashlar("b3afa7")
BRONZE = metal("4b4038")
DOME = standing_seam("75644f")
RELIEF = metal("66543f")
FRAME = metal("2b2a2a")
PANE = glass("394a55")
LAMP = warm("4b5558")
ROOF = "cfcfcb"
SEDUM = "77734f"
TERRACE = "c8c1b2"
GREY = metal("9a9d9e")

BAND, LEDGE, RAIL, UPPER, TOP = 5.2, 12.3, 13.7, 17.2, 19.4


def sides(m, x0, y0, x1, y1):
    """Street-facing walls, each walked left to right as seen from outside."""
    return dict(w=m.wall((x0, y0), (x1, y0)), s=m.wall((x1, y0), (x1, y1)),
                e=m.wall((x1, y1), (x0, y1)), n=m.wall((x0, y1), (x0, y0)))


def block(m, x0, y0, x1, y1, z, roof, top, wall, cover, cope=.28, thick=.42, open=""):
    """Walls, a roof and its parapet. `open` skips the parapet on some sides."""
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, roof-z, wall, top=cover, bottom=False)
    for k, w in sides(m, x0, y0, x1, y1).items():
        if k in open:
            continue
        n = w.length - (2*thick if k in "ns" else 0)
        if top-cope > roof+.02:
            w.box(w.length/2, roof, n, thick, top-cope-roof, wall, -thick/2, top=False)
        w.box(w.length/2, max(roof, top-cope), n+(.16 if k in "we" else 0), thick+.08,
              min(cope, top-roof), PALE, -thick/2+.04)


def window(m, w, s, z, width, h, nx, ny, lit=False, out=.06, stone=0):
    if stone:
        w.panel(s, z-stone, width+2*stone, h+2*stone, STONE, out-.03)
    w.panel(s, z, width, h, LAMP if lit else PANE, out)
    if m.detail:
        t = .07
        for i in range(nx+1):
            w.panel(s-width/2+t/2+(width-t)*i/nx, z, t, h, FRAME, out+.03)
        for i in range(ny+1):
            w.panel(s, z+(h-t)*i/ny, width, t, FRAME, out+.035)


def portal(m, w, s0, s1, z1, depth, s, r, spring, back=STONE):
    """A brick bay standing `depth` forward with a deep round-headed recess."""
    n = 14 if m.detail else 7
    p = lambda a, z, o=depth: w.pt(a, z, o)
    for a, b in ((s0, s-r), (s+r, s1)):
        m.quad(p(a, 0), p(b, 0), p(b, z1), p(a, z1), BRICK)
    arc = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(p(a, za), p(b, zb), p(b, z1), p(a, z1), BRICK)
        m.quad(p(a, za, .04), p(b, zb, .04), p(b, zb), p(a, za), SHADE)
    m.quad(p(s-r, 0, .04), p(s-r, spring, .04), p(s-r, spring), p(s-r, 0), SHADE)
    m.quad(p(s+r, 0), p(s+r, spring), p(s+r, spring, .04), p(s+r, 0, .04), SHADE)
    m.quad(p(s0, 0, 0), p(s0, 0), p(s0, z1), p(s0, z1, 0), BRICK)
    m.quad(p(s1, 0), p(s1, 0, 0), p(s1, z1, 0), p(s1, z1), BRICK)
    w.arch(s, 0, 2*r, spring+r, back, .045, n)
    if m.detail:                       # header courses around the arch
        for q, tint in ((r+.03, RING), (r+.36, RING)):
            pts = [(s-q*cos(pi*i/n), spring+q*sin(pi*i/n)) for i in range(n+1)]
            pts2 = [(s-(q+.24)*cos(pi*i/n), spring+(q+.24)*sin(pi*i/n)) for i in range(n+1)]
            for a, b, c, d in zip(pts, pts[1:], pts2[1:], pts2):
                m.quad(p(*a, depth+.03), p(*b, depth+.03), p(*c, depth+.03), p(*d, depth+.03), tint)
        for t in (-1, 1):
            w.box(s+t*(r+.36), spring-.28, .8, .16, .3, PALE, depth+.02)
    w.box(s, spring+r-.12, .5, .3, .95, PALE, depth+.02)


def ledge(m, w, s, width, out):
    """The blank stone sign course over a street portal."""
    w.box(s, LEDGE, width-.4, out+.12, 1.05, STONE, out/2+.02, top=False)
    w.box(s, LEDGE+1.05, width, out+.75, .35, PALE, out/2+.2)
    if m.detail:
        w.box(s, LEDGE, width-.1, out+.35, .16, PALE, out/2+.08)


def pavilion(m, ring, crown, z, roof_z, tint):
    """Bronze vestibule. `ring` runs counterclockwise with its back on the wall."""
    def grow(k):
        cx, cy = sum(p[0] for p in ring)/len(ring), sum(p[1] for p in ring)/len(ring)
        return [(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in ring]
    m.prism(ring, 0, z, PANE, cap=False)
    m.prism(grow(1.05), z-.75, z-.2, BRONZE, bottom=True)
    m.prism(grow(1.12), z-.2, z, BRONZE, bottom=True)
    if crown:
        m.prism(grow(1.02), z, roof_z, DOME, roof=[crown]*len(ring), cap=False)
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, 0, w.length, .5, BRONZE, .04)
        w.panel(w.length/2, .7, w.length*.72, 2.1, LAMP, .05)
        if m.detail:
            m.column(*ring[i], 0, .17, z-.75, BRONZE, 6, cap=False)
            for j in range(4):
                w.panel(w.length*(.14+.24*j), .5, .07, z-1.25, BRONZE, .09)
            for h in (1.3, 2.1, 2.9, 3.6):
                w.panel(w.length/2, h, w.length*.8, .07 if h < 2.9 else .13, BRONZE, .095)


def banner(m, w, s, tint, base):
    """Plain cloth between two brackets. No museum artwork."""
    for z in (6.15, 11.05):
        w.box(s, z, .1, 1.15, .1, FRAME, base+.57)
    a, b = w.pt(s, 6.25, base+.25), w.pt(s, 6.25, base+1.1)
    up = lambda p: (p[0], p[1], 11.05)
    m.quad(a, b, up(b), up(a), tint)
    m.quad(b, a, up(a), up(b), tint)


def third_street(m):
    """Three arched gallery bays over the shop and cafe, with a roof terrace."""
    x0, x1, y0, y1 = -8.4, 26.85, -26.0, -21.2
    block(m, x0, y0, x1, y1, 0, 12.75, RAIL, BRICK, TERRACE, open="e")
    front = sides(m, x0, y0, x1, y1)
    w = front["w"]
    for i, x in enumerate((-2.45, 9.2, 20.85)):
        s, half = x-x0, 5.3
        portal(m, w, s-half, s+half, 11.35, .3, s, 3.35, 7.35, BRICK)
        # Pale niche on the string course, blank inside.
        n = 12 if m.detail else 6
        w.arch(s, BAND+.45, 2.7, 4.35, PALE, .08, n)
        w.arch(s, BAND+.7, 1.95, 3.7, STONE, .11, n)
        if m.detail:
            w.arch(s, BAND+.7, 1.5, 3.45, ashlar("c7bfaf"), .13, n)
            for t in (-2.35, 2.35):
                w.panel(s+t, 7.1, 2., .28, PALE, .09)
        # Shopfront in the lower half of each recess.
        w.box(s, 0, 7.7, .5, BAND, STONE, .2, top=False)
        for j, t in enumerate((-2.45, 0, 2.45)):
            on = (i, j) in ((0, 1), (1, 0), (1, 1), (2, 2))
            window(m, w, s+t, .35, 1.95, 4.2, 2, 4, on, .49)
        if m.detail:
            for t in (-3.68, -1.225, 1.225, 3.68):
                w.box(s+t, 0, .34, .2, 4.75, PALE, .5)
        w.box(s, 11.35, 10.6, .62, .95, STONE, .1, top=False)
        w.box(s, LEDGE, 10.8, .95, .22, PALE, .16)
        w.box(s, 12.52, 10.6, .34, .9, BRICK, .14, top=PALE)
        w.box(s, BAND, 10.66, .4, .42, PALE, .17)
        m.light(x, -27.0, 2.6, 4.4, "ffcf97")
    for s in (0.32, 11.77, 23.42, 34.93):
        w.panel(s, BAND, .62, .42, PALE, .05)
        w.panel(s, 11.35, .62, 1.05, STONE, .05)
    for i, x in enumerate((25.4, 15.3, 3.1, -7.1)):
        banner(m, w, x-x0, ("35507c", "8d3337", "35507c", "8d3337")[i], .3)
    # Corner panel toward the plaza, left without its inscription.
    n = front["n"]
    n.panel(2.25, 6.2, 3.35, 5.0, PALE, .07)
    for f in (n, front["s"]):
        f.panel(f.length/2, BAND, f.length, .42, PALE, .05)
        f.panel(f.length/2, 11.35, f.length, 1.05, STONE, .05)
        f.panel(f.length/2, 0, f.length, .6, GRANITE, .05)
    window(m, front["s"], 2.4, .3, 1.3, 2.6, 1, 2, False)


def gallery(m):
    """Set-back glazed level behind the terrace, on its brick base."""
    x0, x1, y0, y1 = -10.65, 28.95, -21.2, -13.1
    block(m, x0, y0, x1, y1, 0, 12.75, RAIL, BRICK, ROOF, open="we")
    f = sides(m, x0, y0, x1, y1)
    for k in "ns":
        f[k].panel(f[k].length/2, BAND, f[k].length, .42, PALE, .05)
        f[k].panel(f[k].length/2, 12.0, f[k].length, .35, PALE, .05)
        f[k].panel(f[k].length/2, 0, f[k].length, .6, GRANITE, .05)
    window(m, f["n"], 4.0, .15, 1.8, 4.1, 2, 4, True, .1, .36)
    for a, b in ((x0+.42, -8.4), (26.85, x1-.42)):   # parapet ends past the terrace
        m.box((a+b)/2, y0+.21, 12.75, b-a, .42, .67, BRICK, top=False)
        m.box((a+b)/2, y0+.17, 13.42, b-a, .5, .28, PALE)
    x0, x1 = -8.65, 26.9
    block(m, x0, y0, x1, y1, 12.75, 16.95, UPPER, STONE, ROOF, cope=.4)
    f = sides(m, x0, y0, x1, y1)
    for g in range(3):
        for j in range(3):
            s = (2.75, 14.35, 26.9)[g] + j*2.93
            window(m, f["w"], s, 13.35, 2.15, 2.85, 2, 3, (g, j) in ((0, 1), (1, 2), (2, 0)))
    if m.detail:
        for s in (1.27, 9.96, 12.87, 21.6, 25.4, 34.2):
            f["w"].box(s, 12.75, .42, .3, 3.9, PALE, .1)
        f["w"].box(f["w"].length/2, 16.45, f["w"].length+.1, .24, .18, PALE, .06)
    for k in "ns":
        for i, s in enumerate((2.3, 5.55)):
            window(m, f[k], s, 14.0, 2.3, 2.0, 2, 2, k == "n" and i == 1)


def hall(m):
    """The main brick block with an open-roofed corner terrace."""
    x0, x1, y0, y1 = -28.85, 28.95, -13.1, 14.1
    tx0, tx1, ty = -24.5, -15.2, -8.7        # terrace void
    m.box(0.05, .5, 0, x1-x0, y1-y0, 12.7, BRICK, top=TERRACE, bottom=False)
    ring = [(x0, y0), (tx0, y0), (tx0, ty), (tx1, ty), (tx1, y0), (x1, y0),
            (x1, -4.4), (26.8, -4.4), (26.8, 5.4), (x1, 5.4), (x1, y1), (x0, y1)]
    m.prism(ring, 12.7, 19.12, BRICK, cap=ROOF)
    # Coping: broad enough to read as the pale roofline from the street.
    f = sides(m, x0, y0, x1, y1)
    for k in "wen":
        w = f[k]
        w.box(w.length/2, 18.75, w.length+(.2 if k in "we" else -.8), .5, .65, PALE, -.15)
    for a, b in ((0, 8.7), (18.5, 27.2)):
        f["s"].box((a+b)/2, 18.75, b-a, .5, .65, PALE, -.15)

    # Three open bays toward the plaza, with beams back to the hall.
    w = f["w"]
    cuts = (-24.5, -23.75, -21.55, -20.6, -18.55, -17.6, -15.5, -15.2)
    for a, b in ((cuts[0], cuts[1]), (cuts[2], cuts[3]), (cuts[4], cuts[5]), (cuts[6], cuts[7])):
        m.box((a+b)/2, y0+.55, 12.7, b-a, 1.1, 5.5, BRICK, top=False)
        m.box((a+b)/2, (y0+ty)/2, 18.2, b-a, ty-y0, .92, PALE, top=ROOF)
        if m.detail:
            for t in (a+.13, b-.13):
                w.box(t-x0, 12.7, .26, .2, 5.5, PALE, .02)
    m.box(-19.85, y0+.9, 18.2, 9.3, 1.8, .92, PALE, top=ROOF)
    m.box(-19.85, y0+.2, 12.7, 9.3, .3, 1.05, PALE)
    back = m.wall((tx0, ty), (tx1, ty))
    for i, s in enumerate((1.85, 4.85, 7.9)):
        window(m, back, s, 12.75, 2.0, 3.9, 2, 4, i != 1)
    m.light(-19.85, -10.8, 15.2, 5.5, "ffd29c")
    # A plain simplified flag hangs in the middle bay.
    q = lambda s, z, o: w.pt(s-x0, z, o)
    for o, flip in ((-.15, 1), (-.19, -1)):
        def cloth(a, b, lo, hi, tint, d=0):
            c = [q(a, lo, o+d*flip), q(b, lo, o+d*flip), q(b, hi, o+d*flip), q(a, hi, o+d*flip)]
            m.quad(*c[::flip], tint)
        cloth(-20.35, -18.8, 14.1, 18.1, "e6e1d9")
        for i in range(4):
            a = -20.35+i*.443
            cloth(a, a+.221, 14.1, 18.1, "a63a3c", .015)
        cloth(-20.35, -19.5, 16.4, 18.1, "35456b", .025)

    # Entrance portal and its domed bronze vestibule.
    portal(m, w, 2.65, 15.35, LEDGE, .55, 9, 2.7, 8.0, PALE)
    ledge(m, w, 9, 13.2, .55)
    r = 2.35
    octagon = [(-19.85+r*sin(tau*(i+.5)/8), -13.85-r*cos(tau*(i+.5)/8)) for i in range(8)]
    pavilion(m, octagon, None, 5.3, 0, DOME)
    n = 16 if m.detail else 10
    steps = 5 if m.detail else 3
    m.dome(-19.85, -13.85, 5.3, 2.25, 1.8, DOME, n, steps)
    m.light(-19.85, -16.6, 2.2, 4.8, "ffcf97")

    # Chestnut Street has the same portal, a flat-sided bay and three windows.
    w = f["n"]
    s = lambda y: y1-y
    portal(m, w, s(6.75), s(-5.75), LEDGE, .65, s(.6), 2.7, 8.0, PALE)
    ledge(m, w, s(.6), 13.1, .65)
    bay = [(-29.1, -1.9), (-29.1, 3.1), (-29.75, 3.1), (-30.75, 2.05), (-30.75, -.85), (-29.75, -1.9)]
    pavilion(m, bay, (-29.35, .6), 5.3, 6.55, DOME)
    m.light(.0-30.9, .6, 2.2, 4.2, "ffcf97")
    for i, y in enumerate((4.35, .6, -3.15)):
        window(m, w, s(y), 13.95, 2.45, 4.1, 4, 4, i == 1, .1, .32)
    if m.detail:
        w.box(s(.6), 18.4, 11., .3, .3, PALE, .1)
    for y in (10.45, -9.4):              # sculpture panels reduced to blank bronze
        w.box(s(y), .1, 6.4, .7, 1.1, GRANITE, .3)
        w.panel(s(y), 1.35, 6.0, 3.65, RELIEF, .1)
        w.panel(s(y), 5.9, 1.9, 4.2, PALE, .07)
        if m.detail:
            w.box(s(y), 5.02, 6.3, .7, .08, FRAME, .35)
            for i in range(4):
                w.panel(s(y)-2.25+1.5*i, .3, 1.25, .75, FRAME, .67)
    for i, y in enumerate((11.75, 4.85, -4.6, -12.65)):
        banner(m, w, s(y), ("35507c", "8d3337", "35507c", "8d3337")[i], .0 if i in (0, 3) else .65)
    for k, spans in dict(w=((0, 2.65), (15.35, 18.2)), n=((0, 7.35), (19.85, 27.2))).items():
        for a, b in spans:
            f[k].panel((a+b)/2, BAND, b-a, .42, PALE, .05)
            f[k].panel((a+b)/2, 0, b-a, .5, GRANITE, .05)
    # Blank panels beside the main doors, framed in bronze.
    for t in (4.25, 13.75):
        f["w"].panel(t, 1.35, 1.6, 3.6, BRONZE, .6)
        f["w"].panel(t, 1.5, 1.35, 3.3, "76736a", .64)

    # South clerestory in its shallow notch.
    m.box(27.4, .5, 12.7, 1.2, 9.8, 4.5, STONE, top=PALE)
    w = m.wall((28.0, -4.4), (28.0, 5.4))
    for i, t in enumerate((1.7, 4.9, 8.1)):
        window(m, w, t, 13.9, 2.3, 2.4, 2, 2, i == 2)


def alley(m):
    """The east range along the service alley."""
    x0, x1, y0, y1 = -25.25, 28.95, 14.1, 26.4
    block(m, x0, y0, x1, y1, 0, 12.75, RAIL, BRICK, ROOF, open="w")
    f = sides(m, x0, y0, x1, y1)
    for k in "nes":
        w = f[k]
        w.panel(w.length/2, BAND, w.length, .42, PALE, .05)
        w.panel(w.length/2, 0, w.length, .5, GRANITE, .05)
        w.panel(w.length/2, 12.2, w.length, .3, PALE, .05)
    w = f["e"]
    for i in range(7):
        s = 4.1+i*7.65
        if i in (1, 2):
            w.panel(s, .1, 3.6, 4.0, GREY, .07)
            if m.detail:
                for j in range(1, 6):
                    w.panel(s, .1+.65*j, 3.6, .06, "707476", .09)
        else:
            w.panel(s, 6.1, 4.8, 5.4, SHADE, .05)
    x0, x1, y1 = -24.8, 26.95, 25.85
    block(m, x0, y0, x1, y1, 12.75, 16.95, UPPER, STONE, SEDUM, cope=.4)
    f = sides(m, x0, y0, x1, y1)
    for k in "ns":
        for i, s in enumerate((2.55, 5.5, 8.45)):
            window(m, f[k], s, 13.9, 2.1, 2.4, 2, 2, (k, i) == ("n", 0))
    for i in range(12):
        if i % 4 != 3:
            window(m, f["e"], 3.4+i*4.05, 13.9, 2.2, 2.4, 2, 2, i in (4, 9))


def roofscape(m):
    # Clerestory monitor above the event room.
    x0, x1, y0, y1 = -26.4, -13.4, -5.75, 7.0
    block(m, x0, y0, x1, y1, 19.12, 24.12, 24.4, PALE, ROOF)
    for k, w in sides(m, x0, y0, x1, y1).items():
        for i in range(3):
            window(m, w, w.length*(i+.5)/3+(1-i)*.45, 20.5, 2.45, 2.6, 4, 4, (k+str(i)) in ("w1", "n0", "e2"))
        if m.detail:
            w.box(w.length/2, 23.4, w.length+.1, .2, .16, STONE, .06)
    # Stair and gallery enclosures.
    block(m, -5.5, -4.4, 10.1, 5.4, 19.12, 22.25, 22.5, brick("a88a76"), ROOF)
    # Tall gallery box, with a sunken plant well at its north-east corner.
    ring = [(-15.5, 6.8), (19.5, 6.8), (19.5, 24.0), (-8.3, 24.0), (-8.3, 14.4), (-15.5, 14.4)]
    m.prism(ring, 16.95, 21.65, BRICK, cap=SEDUM)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 21.25, w.length, .5, .65, PALE, -.2)
    m.box(-15.3, 19.2, 16.95, .4, 9.6, 4.9, BRICK, top=PALE)
    m.box(-11.7, 23.8, 16.95, 6.8, .4, 4.9, BRICK, top=PALE)
    m.box(-11.8, 18.8, 17.0, 6.6, 8.6, .06, "55585a")
    m.box(-11.6, 19.6, 17.0, 4.3, 6.6, 3.9, GREY)
    for y in (18.0, 21.2):
        m.column(-11.6, y, 20.9, 1.25, .4, "777b7d", 16 if m.detail else 8, cap="3c4043")
        if m.detail:
            m.column(-11.6, y, 21.3, .35, .08, GREY, 8)
    block(m, -15.4, 9.5, -10.6, 13.95, 21.65, 23.5, 23.8, BRICK, ROOF)
    # Planted areas and roof furniture seen from above.
    for a, b, c, d in ((-13.1, -4.3, -5.7, 6.7), (10.4, -3.5, 26.6, 6.6), (19.8, 6.6, 28.4, 13.6)):
        m.quad((a, b, 19.17), (c, b, 19.17), (c, d, 19.17), (a, d, 19.17), SEDUM)
    m.quad((-13., -6.0, 19.17), (10.1, -6.0, 19.17), (10.1, -4.75, 19.17), (-13., -4.75, 19.17), "898c8c")
    m.box(23.0, -10.4, 19.12, 3.3, 2.3, .38, "d9d7d0", top="45494c")
    m.box(2.2, -15.6, 16.95, 1.4, 1.2, .8, PALE)
    if m.detail:
        for x, y in ((-5.4, 13), (-1, 21), (4.6, 19.8), (12, 11), (13.5, 20)):
            m.box(x, y, 21.65, .7, .7, .22, "d9e2df")
        m.box(4.7, 16.2, 21.65, 1.2, 1.2, .45, PALE)
        for x in (-4.1, 1.1, 4.2, 8.4):
            m.column(x, 6.1, 19.12, .45, 1.2, GREY, 8)
        for x, y in ((-26, 9.5), (-22, 10.4), (-17, 9.1), (18, -8), (-2, -9.4), (9, -10)):
            m.box(x, y, 19.12, .5, .5, .5, GREY)
        for x in (12.3, 14.6, 16.8):           # cafe tables on the terrace
            m.column(x, -22.6, 12.75, .06, .75, FRAME, 5)
            m.column(x, -22.6, 13.5, .45, .05, "d5d1c6", 10)


def build(m):
    third_street(m)
    gallery(m)
    hall(m)
    alley(m)
    roofscape(m)
