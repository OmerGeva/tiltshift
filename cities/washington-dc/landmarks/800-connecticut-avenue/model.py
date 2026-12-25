"""800 Connecticut Avenue, a stepped marble office block with a round corner entrance."""
from math import cos, sin, radians, hypot
from art import glass, clear_glass, warm, metal, brass, lit, standing_seam, rectangle, edges
from details import flag, shrub

PLACE = dict(
    name="800 Connecticut Avenue",
    at=[-77.0385746, 38.9004993],
    angle=0,
    group="building",
    order=40,
    detail=62,
    replace=[[0, 0, 6, 6]],
    view=[3, -3, 19, 18.75, 58, -42],
)

STONE = "e9e1d5"
TRIM = "f2ebdf"
JOINT = "d2c7b8"
EAVE = "d6cbb9"
GRAVEL = "c9b38f"
GRANITE = "8d8a86"
STEEL = metal("40564f")
PANES = [glass("5f8198"), glass("557890"), glass("68899c")]
ROOM = [warm("5d707c"), warm("66757c")]

GROUND, BASE, BOW, ELEVEN, ROOF = -1.6, 14.3, 33.5, 36.75, 39.95
LOW = [(.75, 3.35), (5.0, 2.35), (8.25, 2.05), (11.45, 1.95)]
HIGH = [(BASE+3.2*j+.75, 1.95) for j in range(6)]
CX, CY, AX = 14.4, -10.4, radians(-31)


def uv(u, v):
    """Corner axis frame: u toward Lafayette Square, v along the entrance front."""
    return CX+u*cos(AX)-v*sin(AX), CY+u*sin(AX)+v*cos(AX)


def patch(a, b, c, d):
    return [uv(a, c), uv(b, c), uv(b, d), uv(a, d)]


def polar(r, degrees):
    a = AX+radians(degrees)
    return CX+r*cos(a), CY+r*sin(a)


def shift(ring, amounts):
    """Move each edge outward by its own distance and mitre the corners."""
    lines = []
    for ((x, y), (p, q)), d in zip(edges(ring), amounts):
        n = hypot(p-x, q-y)
        dx, dy = (p-x)/n, (q-y)/n
        lines.append((x+dy*d, y-dx*d, dx, dy))
    out = []
    for i, (x, y, dx, dy) in enumerate(lines):
        a, b, u, v = lines[i-1]
        cross = u*dy-v*dx
        t = ((x-a)*dy-(y-b)*dx)/cross
        out.append((a+u*t, b+v*t))
    return out


NW = [(6.27, 26.5), (-13.62, 17.54), (-11, 11.64), (-12.91, 8.6),
      (-18.35, 6.39), (-18.3, -13.13), (-19.1, -18.1), (-3.5, -17.85)]
NE = (14.2, 8.7)
ENDS = [(11.35, 7.45), NE]
TOWER = [uv(0, -8.3), uv(0, 8.3), uv(-6, 8.3), uv(-6, 10.8), uv(-8.6, 10.8),
         *ENDS, *NW, (-3.5, -15.1), uv(-8.6, -10.8), uv(-6, -10.8), uv(-6, -8.3)]
TOP = [uv(0, -5.9), uv(0, 5.9), uv(-2.6, 5.9), uv(-2.6, 8.3), uv(-8.6, 8.3),
       *ENDS, *NW, (-3.5, -15.1), uv(-8.6, -8.3), uv(-2.6, -8.3), uv(-2.6, -5.9)]


def pane(i, j, k):
    n = (i*29+j*17+k*41+i*j*7+k*j*3) % 23
    return ROOM[n % 2] if n < 4 else PANES[n % 3]


def opening(m, w, s, z, width, h, paint, out=.05):
    w.panel(s, z, width, h, paint, out)
    if m.detail:
        w.panel(s, z-.17, width+.24, .17, TRIM, out+.05)
        if width > 1.5:
            for d in (-.27, .27):
                w.panel(s+d*width, z, .085, h, TRIM, out+.03)
        w.panel(s, z+h*.7, width, .07, TRIM, out+.045)


def joints(m, w, heights):
    """Fine horizontal panel joints, kept away from the window openings."""
    if m.detail:
        for z in heights:
            w.panel(w.length/2, z, w.length, .07, JOINT, .025)


def rhythm(length):
    """Paired outer bays flank three broad openings on each street front."""
    step = length/5
    size = min(2.05, step*.62)
    out = [(step*k+step/2, size) for k in (1, 2, 3)]
    for k in (0, 4):
        out += [(step*(k+.5)+d*step*.21, step*.29) for d in (-1, 1)]
    return sorted(out)


def handrail(m, points, z, h=1.0):
    path = [(*p, z+h) for p in points]
    m.rail(path, .06, STEEL, 4)
    if m.detail:
        m.rail([(x, y, q-h*.45) for x, y, q in path], .035, STEEL, 3)
        for x, y, q in path:
            m.beam((x, y, z), (x, y, q), .045, STEEL, 4)


def street_wing(m, a, b, id):
    """One full-height street front, from pavement to roof."""
    w = m.wall(a, b)
    spots = rhythm(w.length)
    levels = LOW+HIGH+[(BOW+.75, 1.95), (ELEVEN+.7, 1.8)]
    for j, (z, h) in enumerate(levels):
        for k, (s, width) in enumerate(spots):
            opening(m, w, s, z, width, h, pane(id, j, k))
    joints(m, w, [z+h+.22 for z, h in levels])
    step = w.length/5
    # Projecting stone shelf above the fifth floor, a strong shadow line.
    w.box(w.length/2, 17.05, step*3.3, 1.2, .42, EAVE, .6)
    w.box(w.length/2, BOW-.12, w.length, .22, .26, TRIM, .11)
    if m.detail:
        w.box(w.length/2, 16.7, step*3.1, .7, .35, TRIM, .35)
        for k in (1, 2, 3):
            w.box(step*(k+.5), 20.55, 2.4, .8, .12, STEEL, .4)
        for k in range(6):
            w.box(min(w.length-.3, max(.3, k*step)), 0, .55, .24, 11, STONE, .12, top=TRIM)
        w.box(w.length/2, 0, w.length, .1, .55, GRANITE, .05)


def podium(m, a, b, id):
    """Four-storey front beside the round entrance with paired upper windows."""
    w = m.wall(a, b)
    joints(m, w, [z+h+.22 for z, h in LOW])
    step = w.length/5
    for k in range(5):
        c = step*(k+.5)
        for j, (z, h) in enumerate(LOW):
            if j < 2:
                opening(m, w, c, z, step*.6, h, pane(id, j, k))
            else:
                for d in (-1, 1):
                    opening(m, w, c+d*step*.22, z, step*.28, h, pane(id, j, 2*k+(d > 0)))
    if m.detail:
        for k in range(6):
            w.box(min(w.length-.25, max(.25, k*step)), 0, .5, .26, 7.6, STONE, .13, top=TRIM)
        w.box(w.length/2, 7.65, w.length, .3, .2, TRIM, .15)
        for k in range(6):
            s = min(w.length-.2, max(.2, k*step))
            m.beam(w.pt(s, 5.7, .25), w.pt(s, 4.5, 1.85), .035, STEEL, 3)
            w.box(s, 4.3, .12, 1.7, .16, STEEL, .85)
    w.panel(w.length/2, BASE-.35, w.length, .3, TRIM, .09)
    w.box(w.length/2, 4.44, w.length-.3, 1.65, .08, clear_glass("b9d3d2"), .95)
    w.box(w.length/2, 4.38, w.length-.2, .12, .2, STEEL, 1.83)
    # Parapet stands on the lower roof.
    w.box(w.length/2, BASE, w.length, .4, .85, STONE, -.2, top=TRIM)


def rotunda(m):
    """Round corner with three deep loggias over the entrance."""
    r = 7.15
    n = 28 if m.detail else 18
    arc = [polar(r, -64+128*i/n) for i in range(n+1)]
    m.prism([uv(-1, -6), *arc, uv(-1, 6)], GROUND, 11.2, STONE, TRIM)
    drum = [polar(5.3, -72+144*i/12) for i in range(13)]
    for i, (a, b) in enumerate(zip(drum, drum[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 11.2, w.length, 2.8, STONE, 0)
        if i in (2, 3, 5, 6, 8, 9):
            w.panel(w.length/2, 11.35, w.length*.88, 2.2, pane(9, 3, i//3), .04)
    for low, high in ((-64, -47), (-25, -11), (11, 25), (47, 64)):
        rim = [polar(r, low+(high-low)*i/4) for i in range(5)]
        m.prism(rim+[polar(5.9, high), polar(5.9, low)], 11.2, 13.9, STONE, cap=False)
    lid = [polar(r, -64+128*i/n) for i in range(n+1)]
    m.prism([uv(-1, -6), *lid, uv(-1, 6)], 13.9, BASE, STONE, "cfccc4", bottom=True)
    # Cornice and parapet follow the curve.
    outer = [polar(7.65, -62+124*i/n) for i in range(n+1)]
    inner = [polar(6.75, 62-124*i/n) for i in range(n+1)]
    m.prism(outer+inner, BASE, 15.0, EAVE, TRIM, bottom=True)
    handrail(m, [polar(6.95, -58+116*i/12) for i in range(13)], 15.0, .65)
    for k, c in enumerate((-36, 0, 36)):
        for j, (z, h) in enumerate([(0.3, 3.4), (5.0, 2.3), (8.1, 2.1)]):
            cuts = (-11, -5.5, 5.5, 11)
            for g, (a, b) in enumerate(zip(cuts, cuts[1:])):
                w = m.wall(polar(r+.03, c+a), polar(r+.03, c+b))
                paint = pane(8, j, k) if j else glass("4b4a45")
                w.panel(w.length/2, z, w.length-.1, h, paint, .05)
                if j == 0:
                    for s in (.09, w.length-.09):
                        w.panel(s, z, .13, h, brass("c99a45"), .09)
                    w.panel(w.length/2, z+h-.15, w.length, .16, brass("c99a45"), .1)
                    w.panel(w.length/2, z+h, w.length, .75, GRANITE, .05)
        if m.detail:
            handrail(m, [polar(7.0, c-11+22*i/8) for i in range(9)], 11.2, 1.0)
    # Fan of glass and dark green steel above the doors.
    count = 18 if m.detail else 10
    edge = lambda radius, i: polar(radius, -54+108*i/count)
    for i in range(count):
        a, b, c, d = edge(r, i), edge(10.9, i), edge(10.9, i+1), edge(r, i+1)
        m.quad((*a, 4.45), (*b, 4.85), (*c, 4.85), (*d, 4.45), clear_glass("bfd8d5"))
    m.rail([(*edge(10.95, i), 4.85) for i in range(count+1)], .13, metal("77857f"), 5)
    if m.detail:
        for i in range(0, count+1, 2):
            m.beam((*edge(r, i), 4.3), (*edge(10.9, i), 4.72), .1, STEEL, 4)
        m.rail([(*edge(9, i), 4.52) for i in range(count+1)], .07, STEEL, 4)
        for c in (-54, -18, 18, 54):
            x, y = polar(7.38, c)
            m.column(x, y, 2.35, .16, .75, lit("ffe4b4"), 8)
            m.column(x, y, 2.25, .21, .12, brass("c99a45"), 8)
            m.column(x, y, 3.08, .21, .12, brass("c99a45"), 8)
    m.light(*polar(9.2, 0), 4.1, 7, "ffd293")


def round_bay(m, x, y, r, facing, id):
    """Curved bay that softens the break between tower and street wing."""
    ring = [(x+r*cos(radians(30*i+facing)), y+r*sin(radians(30*i+facing))) for i in range(12)]
    m.prism(ring, BASE, BOW, STONE, TRIM)
    for k in (0, 1, 2):
        w = m.wall(ring[(k*1-1) % 12], ring[k])
        for j, (z, h) in enumerate(HIGH):
            w.panel(w.length/2, z, w.length*.8, h, pane(id, j, k), .05)
            if m.detail:
                w.panel(w.length/2, z-.17, w.length, .17, TRIM, .09)
    handrail(m, [ring[k % 12] for k in range(-2, 5)], BOW, .9)


def entrance_front(m):
    """Broad tower face: a three-bay bow between two-bay masonry flanks."""
    face = m.wall(uv(0, -8.3), uv(0, 8.3))
    joints(m, face, [z+h+.22 for z, h in HIGH])
    for j, (z, h) in enumerate(HIGH):
        for k, v in enumerate((-7.1, -4.75, 4.75, 7.1)):
            opening(m, face, 8.3+v, z, 1.72, h, pane(5, j, k))
    for k, v in enumerate((-7.1, -4.7, -2.35, 0, 2.35, 4.7, 7.1)):
        opening(m, face, 8.3+v, BOW+.75, 1.65, 1.95, pane(5, 6, k))
        if abs(v) < 6:
            opening(m, face, 8.3+v, ELEVEN+.6, 1.65, 1.95, pane(5, 7, k))
    half, radius = 46.4, 4.83
    cuts = [-half+half*2*(g+t)/3 for g in range(3) for t in (0, .14, .86)]+[half]
    curve = [uv(radius*cos(radians(t))-3.33, radius*sin(radians(t))) for t in cuts]
    m.prism(curve, BASE, BOW, STONE, TRIM)
    for g in range(3):
        w = m.wall(curve[3*g+1], curve[3*g+2])
        for j, (z, h) in enumerate(HIGH):
            opening(m, w, w.length/2, z, w.length-.06, h, pane(6, j, g))
    if m.detail:
        for g in range(4):
            m.beam((*curve[3*g], BASE), (*curve[3*g], BOW), .13, TRIM, 5)
    handrail(m, curve, BOW, .95)
    if m.detail:
        for v in (-5.95, 5.95):
            face.box(8.3+v, BOW, .3, .16, 5.8, TRIM, .08)


def eaves(m, ring, amounts, z, thickness=.42):
    """Deep projecting cornice with a real raised rim around the gravel."""
    edge = shift(ring, amounts)
    inner = shift(ring, [-.45]*len(ring))
    m.sides(edge, z, edge, z+thickness, EAVE)
    m.cap(edge[::-1], z, EAVE)
    m.cap(edge, z+thickness, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], z+thickness, TRIM)
    m.cap(inner, ROOF, GRAVEL)
    if m.detail:
        lower = shift(ring, [d*.45 for d in amounts])
        m.sides(lower, z-.32, lower, z, TRIM)
        m.cap(lower[::-1], z-.32, TRIM)


def roof(m):
    # Penthouse, seen in plan as a faceted bar parallel to the entrance front.
    house = [(-12, -12.5), (-8.8, -12.8), (-5, -8), (4, 4.2), (2.8, 5.4),
             (-1.6, 7), (-4, 9.2), (-8.2, 3.2), (-12, 1.8)]
    rim = shift(house, [-.4]*len(house))
    m.sides(house, ROOF, house, 45.5, STONE)
    m.cap(house, 45.5, TRIM, holes=[rim[::-1]])
    m.sides(rim[::-1], 45.1, rim[::-1], 45.5, TRIM)
    m.cap(rim, 45.1, GRAVEL)
    # Open well with a twin-fan cooling tower.
    well = [(-1.6, 7), (2.8, 5.4), (6, 10.1), (2.9, 17.3), (-5.2, 13.6), (-4, 9.2)]
    bore = shift(well, [-.45]*len(well))
    m.sides(well, ROOF, well, 45.2, STONE)
    m.cap(well, 45.2, TRIM, holes=[bore[::-1]])
    m.sides(bore[::-1], 41, bore[::-1], 45.2, "aaa093")
    m.cap(bore, 41, "5d6060")
    turn = radians(24)
    m.box(.2, 11.6, 41, 5.4, 5.8, 3, metal("9caaaf"), turn)
    for k in (-1, 1):
        x, y = .2-k*1.4*sin(turn), 11.6+k*1.4*cos(turn)
        m.column(x, y, 44, 1.2, .3, metal("c4ced0"), 14 if m.detail else 8, cap="45535a")
        if m.detail:
            for q in range(3):
                m.box(x, y, 44.32, 2.1, .22, .06, "c4ced0", q*1.047)
    # Low metal service enclosures behind the west and H Street parapets.
    seam = standing_seam("8d9ba1")
    m.box(-17, -5.5, ROOF, 1.4, 18, 1.5, seam)
    m.box(-11.8, -15.1, ROOF, 9, 1.4, 1.5, seam)
    # Raised trellis repeats the cornice above the entrance axis.
    for ring in (patch(-2.1, .3, -5.9, 5.9), patch(-8.6, -2.1, 4.3, 5.9),
                 patch(-8.6, -2.1, -5.9, -4.3)):
        m.prism(ring, 42.25, 42.75, EAVE, TRIM, bottom=True)
    for v in (-4.9, -2.45, 0, 2.45, 4.9):
        m.prism(patch(-1.5, -.8, v-.35, v+.35), ROOF, 42.25, STONE, cap=False)
        if m.detail and abs(v) < 4:
            m.prism(patch(-10.4, -2.1, v-.13, v+.13), 42.3, 42.6, EAVE, bottom=True)
    for v in (-5.1, 5.1):
        for u in (-4.8, -8):
            m.prism(patch(u-.3, u+.3, v-.3, v+.3), ROOF, 42.25, STONE, cap=False)
    m.prism(patch(-10.7, -10.4, -5.9, 5.9), 42.3, 42.6, EAVE, bottom=True)
    for v in (-2.4, 2.4):
        flag(m, *uv(-.2, v), 42.75, 5.3, .85)


def build(m):
    left, right = (-3.5, -17.85), NE
    h_end, c_end = (13.2, -17.27), (20.7, -7.4)
    base = [left, h_end, c_end, right, *NW[:-1]]
    m.prism(base, GROUND, BASE, STONE, "cfccc4")
    m.prism(TOWER, BASE, ELEVEN, STONE, "d5cfc3")
    m.prism(TOP, ELEVEN, ROOF-.1, STONE, cap=False)
    street_wing(m, NW[-2], left, 1)
    street_wing(m, right, NW[0], 2)
    podium(m, left, h_end, 3)
    podium(m, c_end, right, 4)
    rotunda(m)
    entrance_front(m)
    round_bay(m, -2.2, -15.0, 2.45, -90, 10)
    round_bay(m, 11.75, 6.65, 2.45, -30, 11)
    # Single window columns turn each stepped corner.
    for id, (a, b, spots) in enumerate((
            (uv(0, 8.3), uv(-6, 8.3), (1.4, 4.4)), (uv(-6, 8.3), uv(-6, 10.8), (1.25,)),
            (uv(-6, 10.8), uv(-8.6, 10.8), (1.3,)), (uv(-6, -8.3), uv(0, -8.3), (1.6, 4.6)),
            (uv(-6, -10.8), uv(-6, -8.3), (1.25,)), (uv(-8.6, -10.8), uv(-6, -10.8), (1.3,)))):
        w = m.wall(a, b)
        for j, (z, h) in enumerate(HIGH+[(BOW+.75, 1.95)]):
            for k, s in enumerate(spots):
                opening(m, w, s, z, 1.15, h, pane(12+id, j, k))
    # Quieter alley and light-court fronts.
    for id, (a, b, n) in enumerate(((NW[4], NW[5], 6), (NW[3], NW[4], 2), (NW[1], NW[2], 2))):
        w = m.wall(a, b)
        for j, (z, h) in enumerate(LOW[1:]+HIGH+[(BOW+.75, 1.95), (ELEVEN+.7, 1.8)]):
            for k in range(n):
                w.panel(w.length*(k+.5)/n, z, 1.5, h, pane(20+id, j, k), .05)
    # Corner pavilions finish one floor below the main eaves.
    for s in (-1, 1):
        for a, b, c, d in ((-2.6, .85, 5.9, 9.15), (-8.6, -5.15, 8.3, 11.65)):
            lo, hi = sorted((s*c, s*d))
            m.prism(patch(a, b, lo, hi), ELEVEN, ELEVEN+.42, EAVE, TRIM, bottom=True)
            lo, hi = sorted((s*(c+.4), s*(d-1.2)))
            m.prism(patch(a+.4, b-1.2, lo, hi), ELEVEN+.42, ELEVEN+.5, GRAVEL)
    amounts = [.95]*len(TOP)
    for i, (a, b) in enumerate(edges(TOP)):
        if a in NW[:-2]:
            amounts[i] = .02
    eaves(m, TOP, amounts, ROOF-.1)
    roof(m)
    # Stone planters flank the entry.
    for c in (-71, 71):
        x, y = polar(9.2, c)
        m.box(x, y, -.5, 2.6, 1.5, 1.1, GRANITE, AX+radians(c+90), top="5f5140")
        for d in (-.6, .6) if m.detail else ():
            a = AX+radians(c+90)
            shrub(m, x+d*cos(a), y+d*sin(a), .6, .6, "5f8f78", 7)
