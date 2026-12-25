"""Beckman Auditorium, California Institute of Technology.

A white drum inside a ring of 32 columns under one conical roof with a pierced
rim. +Y is north, away from the mall. Heights below are metres above 235.5 m,
the surveyed ground at the centre. Bay 0 is centred on the south entrance.
"""
from math import cos, pi, sin, tau
from art import circle, floodlit, glass, leaf, metal, pavers, warm, washed

PLACE = dict(name="Beckman Auditorium",
             at=[-118.12553125074873, 34.139190895945],
             angle=0, group="attraction", detail=62, replace=[],
             view=[0, -3, 6.5, 19.35, 69, 18], anchor=[0, 0, 22])

BAYS = 32
STEP = tau/BAYS
SOUTH = -pi/2

# Lidar: least-squares cone, radial medians and the outermost roof returns.
EAVE = 26.1
RIM = 9.97
ROOF = [(EAVE, RIM), (23.6, 10.12), (17.4, 12.26), (11.5, 14.2), (5.6, 16.1), (.22, 17.98)]
FINIAL = 20.4

# Published 120 ft hall diameter. The rest of the plan is estimated.
DRUM = 18.29
COLUMN = 21.2
SOFFIT = 9.62
FLOOR = .12
TERRACE = 27.4

# The map's 32 m terrain grid passes 0.48 m below the 8 m survey at the centre.
# Raising the whole model keeps the surveyed elevations and a level terrace.
DATUM = .48
# The drawn ground 33 m out, every 22.5 degrees from east, from that same grid.
LAWN = [-.77, -.69, -.44, -.18, .04, .21, .36, .48, .41, .22, -.01, -.22, -.46, -.62, -.77, -.83]


def polar(r, a, z=None):
    p = (r*cos(a), r*sin(a))
    return p if z is None else (*p, z)


def cluster(m, x, y, z, size, tint, n=6, rows=4):
    """Six touching globes, the motif shared by the lanterns and the finial."""
    r = size*.5
    for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        m.ellipsoid(x+dx*size*.68, y+dy*size*.68, z+dz*size*.68, r, r, r, tint, n, rows)


def eave(m, white, soffit):
    """The nearly flat outer ring, open to the sky through 64 half-round cuts."""
    n = BAYS*2
    pitch = tau/n
    arc = 7 if m.detail else 3
    outer, root = 25.52, 23.6
    half = pitch*.385
    top, low = RIM, SOFFIT
    # Heights follow the measured fall from the roof to the rim.
    def up(r):
        return RIM+(ROOF[1][1]-RIM)*(EAVE-r)/(EAVE-root)
    for i in range(n):
        a = SOUTH+i*pitch
        cut = []
        for j in range(arc+1):
            t = pi*j/arc
            cut.append((outer-1.02*sin(t), a-half*cos(t)))
        # Edge posts, the rim beyond the opening, and the web behind it.
        left, right = a-pitch/2, a+pitch/2
        cells = [[(EAVE, left), (EAVE, right), (outer, a+half), (outer, a-half)],
                 [(EAVE, left), (outer, a-half), (root, left)],
                 [(EAVE, right), (root, right), (outer, a+half)]]
        mid = (arc+1)//2
        for j in range(arc):
            corner = left if j < mid else right
            if j == mid:
                cells.append([(root, left), cut[mid], (root, right)])
            cells.append([(root, corner), cut[j], cut[j+1]])
        for cell in cells:
            up_face = [polar(r, b, up(r)) for r, b in cell]
            low_face = [polar(r, b, low) for r, b in cell]
            for k in range(1, len(cell)-1):
                for f, tint, sign in ((up_face, white, 1), (low_face, soffit, -1)):
                    p, q, s = f[0], f[k], f[k+1]
                    turn = (q[0]-p[0])*(s[1]-p[1])-(q[1]-p[1])*(s[0]-p[0])
                    if turn*sign > 0:
                        m.tri(p, q, s, tint)
                    else:
                        m.tri(p, s, q, tint)
        m.quad(polar(EAVE, left, low), polar(EAVE, right, low),
               polar(EAVE, right, top), polar(EAVE, left, top), white)
        if m.detail:
            loop = cut+[cut[0]]
            for (r, b), (s, c) in zip(loop, loop[1:]):
                m.quad(polar(r, b, low), polar(r, b, up(r)),
                       polar(s, c, up(s)), polar(s, c, low), soffit)


def columns(m, white):
    """Slender lozenge shafts that open into diamond capitals.

    Neighbouring capitals touch, which leaves a round-headed arch per bay.
    """
    span = COLUMN*sin(STEP/2)
    rise = 1.95
    steps = 6 if m.detail else 2
    levels = [(FLOOR, .27, .34), (SOFFIT-rise, .31, .40)]
    for j in range(1, steps+1):
        t = pi/2*j/steps
        levels.append((SOFFIT-rise+rise*sin(t), .31+(span-.31)*(1-cos(t)),
                       .40+(2.35-.40)*(1-cos(t))))
    for i in range(BAYS):
        a = SOUTH+(i+.5)*STEP
        ca, sa = cos(a), sin(a)
        rings = []
        for z, side, deep in levels:
            rings.append([(ca*(COLUMN+u)-sa*v, sa*(COLUMN+u)+ca*v, z)
                          for u, v in ((deep, 0), (0, side), (-deep, 0), (0, -side))])
        for a0, b0 in zip(rings, rings[1:]):
            for k in range(4):
                m.quad(a0[k], a0[(k+1) % 4], b0[(k+1) % 4], b0[k], white)


def drum(m, wall):
    """Two facets per bay, so every scored line stays in the plane of a facet."""
    n = BAYS*2
    rows = 5
    height = (SOFFIT-FLOOR)/rows
    score = "a5a6a8"
    for i in range(n):
        if i in (0, n-1):       # the glazed entrance bay
            continue
        a, b = SOUTH+i*STEP/2, SOUTH+(i+1)*STEP/2
        m.quad(polar(DRUM, a, FLOOR), polar(DRUM, b, FLOOR),
               polar(DRUM, b, SOFFIT), polar(DRUM, a, SOFFIT), wall)
        if m.detail:
            for k in range(rows):
                z = FLOOR+k*height
                m.wire(polar(DRUM+.03, a, z), polar(DRUM+.03, b, z+height), .022, score)
                m.wire(polar(DRUM+.03, a, z+height), polar(DRUM+.03, b, z), .022, score)


def entrance(m, white):
    """Full-height glass on the mall axis with a pair of double doors."""
    half = DRUM*sin(STEP/2)
    y = -DRUM*cos(STEP/2)
    frame = metal("39454c")
    w = m.wall((-half, y), (half, y))
    mid = w.length/2
    # White jambs close the bay beside the glazing.
    for s in (.15, w.length-.15):
        w.panel(s, FLOOR, .3, SOFFIT-FLOOR, white, 0)
    wide = w.length-.6
    w.panel(mid, 2.75, wide, SOFFIT-2.75, glass("2b3a47"), -.12)
    w.panel(mid, FLOOR, wide, 2.63, glass("33424d"), -.12)
    # Two lit lobby panes at both detail levels. The others stay dark.
    for s in (-.75, .75):
        w.panel(mid+s, 2.95, 1.2, 2.75, warm("7d6a50"), -.05)
    if m.detail:
        for z in (2.65, 5.85):
            w.box(mid, z, wide, .14, .13, frame)
        for s in (-wide/2+.05, 0, wide/2-.05):
            w.box(mid+s, FLOOR, .1, .14, SOFFIT-FLOOR, frame, top=False)
        for s in (-.75, .75):
            w.box(mid+s, FLOOR, .08, .14, 2.53, frame, top=False)
        for s in (-.86, -.64, .64, .86):
            w.box(mid+s, 1.05, .035, .06, .5, metal("aeb6b5"), .1)


def terrace(m):
    n = 64 if m.detail else 32
    stone = "d5cfc0"
    paving = pavers("d9d3c5")
    ring = circle(0, 0, TERRACE, n, SOUTH)
    m.prism(ring, -1.5, FLOOR, stone, paving)
    # A planted bank falls from the terrace to the lawn and runs under the steps.
    grass = leaf("8bb06f")
    for i in range(n):
        a, b = SOUTH+i*tau/n, SOUTH+(i+1)*tau/n
        def low(t):
            u = (t % tau)/(tau/16)
            k = int(u)
            return LAWN[k % 16]+(LAWN[(k+1) % 16]-LAWN[k % 16])*(u-k)-DATUM-.1
        m.quad(polar(TERRACE, a, FLOOR-.02), polar(33, a, low(a)),
               polar(33, b, low(b)), polar(TERRACE, b, FLOOR-.02), grass)
    # The landing continues the mall axis to a flight of six steps.
    m.prism([(-4.4, -32.2), (4.4, -32.2), (4.4, -26.9), (-4.4, -26.9)],
            -1.6, FLOOR-.015, stone, paving)
    risers = 6 if m.detail else 3
    fall = 1.04/risers
    tread = 2.1/risers
    for i in range(risers-1):
        m.box(0, -32.2-tread*(i+.5), -1.6, 8.8, tread,
              1.6+FLOOR-.015-fall*(i+1), "bcb8ae", bottom=False)
    if m.detail:
        dark = metal("3b4043")
        for x in (-4.25, 4.25):
            a, b = (x, -31.7, 1.0), (x, -34.1, .02)
            m.beam(a, b, .045, dark, 5)
            m.beam((x, -31.7, .1), a, .04, dark, 5)
            m.beam((x, -34.1, -1), b, .04, dark, 5)


def build(m):
    white = "f1efe7"
    shell = "e6e4dd"
    soffit = floodlit("e2bd86")
    wall = washed("ebe7dc")
    bronze = metal("59544a")
    terrace(m)
    drum(m, wall)
    entrance(m, wall)
    columns(m, washed("f3f0e7"))
    # Underside between the pierced ring and the wall head.
    n = 64
    for i in range(n):
        a, b = SOUTH+(i-.5)*tau/n, SOUTH+(i+.5)*tau/n
        m.quad(polar(DRUM-.4, b, SOFFIT), polar(DRUM-.4, a, SOFFIT),
               polar(23.6, a, SOFFIT), polar(23.6, b, SOFFIT), soffit)
    eave(m, white, soffit)
    profile = ROOF[1:] if m.detail else [ROOF[1], ROOF[3], ROOF[-1]]
    for (r, z), (s, t) in zip(profile, profile[1:]):
        m.column(0, 0, z, r, t-z, shell, 64, s, cap=False, phase=SOUTH-tau/n/2)
    if m.detail:
        # Interlaced roof seams. Each run crosses one flat facet of the cone.
        path = ROOF[1:4]
        path = [path[0], (20.5, 11.19), path[1], (14.45, 13.23), path[2]]
        for i in range(0, n, 2):
            for way in (-1, 1):
                for j, ((r, z), (s, t)) in enumerate(zip(path, path[1:])):
                    a = SOUTH+(i-.5+way*j)*tau/n
                    m.wire(polar(r, a, z+.03), polar(s, a+way*tau/n, t+.03), .014, "dddbd3")
    # Finial: mast, two globe clusters and a point.
    m.column(0, 0, 17.9, .1, FINIAL-17.9, bronze, 6, .03)
    for z in (18.72, 19.62):
        cluster(m, 0, 0, z, .36, bronze, 6 if m.detail else 4, 4 if m.detail else 2)
    # Hanging lanterns occupy every other bay, starting beside the entrance.
    for i in range(1, BAYS, 2):
        a = SOUTH+i*STEP
        x, y = polar(19.95, a)
        if m.detail:
            cluster(m, x, y, 3.35, .32, bronze, 6, 4)
            m.wire((x, y, 3.8), (x, y, SOFFIT), .02, "77736a")
        else:
            m.ellipsoid(x, y, 3.35, .5, .5, .5, bronze, 4, 2)
        m.light(x, y, 3.35, 3.4, "ffca8c", True)
    m.faces = [(*((x, y, z+DATUM) for x, y, z in face[:3]), face[3]) for face in m.faces]
    m.wires = [((*a[:2], a[2]+DATUM), (*b[:2], b[2]+DATUM), r, t) for a, b, r, t in m.wires]
    m.lights = [(x, y, z+DATUM, *rest) for x, y, z, *rest in m.lights]
