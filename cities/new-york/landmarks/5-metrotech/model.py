"""A free-standing precast lattice before a glazed library, under silver drums."""
from math import cos, pi, sin
from art import glass, metal, warm, rectangle

PLACE = dict(name="5 MetroTech Center", at=[-73.9856379, 40.6946323], angle=-2.63,
             group="attraction", detail=60, view=[0, -3, 9, 18.95, 52, 24],
             anchor=[0, 0, 24], replace=[[0, 0, 9, 9]])

W, S, N, CORE = 31.27, -20.07, 20.1, -15.68   # half width, lattice face, back, glass line
ROOF, DRUM, STORY = 18.56, 23.83, 4.64
LEVELS = [ROOF-3*STORY, ROOF-2*STORY, ROOF-STORY, ROOF]   # tops of the four frame beams
BEAM = 1.12

stone = "e2d8c9"
shade = "c9beae"
silver = "bcc4c8"
seam = metal("8d979e")
dark = glass("31505c")
teal = glass("4f8796")


def rounded(x0, y0, x1, y1, r, n=6):
    out = []
    for cx, cy, a in ((x1-r, y0+r, -pi/2), (x1-r, y1-r, 0), (x0+r, y1-r, pi/2), (x0+r, y0+r, pi)):
        out += [(cx+r*cos(a+pi/2*i/n), cy+r*sin(a+pi/2*i/n)) for i in range(n+1)]
    return out


def occupied(side, bay, floor):
    return (bay*7+floor*5+side*3+bay*floor) % 13 in (0, 5)


def glazing(m, w, s, width, floor, side, bay, out, sill=0, head=BEAM):
    """One half bay of one floor. The same rooms stay lit at both scales."""
    low = -.2 if floor == 0 else LEVELS[floor-1]
    low += sill
    high = LEVELS[floor]-head
    tint = warm("66675c") if occupied(side, bay, floor) else dark
    w.panel(s, low, width, high-low, tint, out)
    if m.detail:
        w.panel(s, low+(high-low)*.62, width, .09, seam, out+.03)
        w.panel(s, low, .09, high-low, seam, out+.035)


def side_wall(m, w, side, spans):
    """Enclosed elevations: broad precast bays, flush ribbon windows."""
    x = 0
    k = 0
    for span in spans:
        halves = max(1, round(span/4.47))
        clear = (span-.95)/halves
        for j in range(halves):
            for floor in range(4):
                glazing(m, w, x+.475+clear*(j+.5), clear-.12, floor, side, k, .05)
            k += 1
        x += span
    edge = 0
    for span in [0]+spans:
        edge += span
        s = min(max(edge, .475), w.length-.475)
        w.box(s, -3, .95, .36, ROOF+3.03, stone, .18)
        if m.detail:
            for z in LEVELS:
                w.panel(s, z-.82, .46, .46, seam, .40)
    for z in LEVELS:
        w.box(w.length/2, z-BEAM, w.length-.06, .26, BEAM, stone, .13)
        if m.detail:
            w.panel(w.length/2, z-.70, w.length-.1, .30, shade, .285)


def lattice(m):
    """Four open tiers of precast frame standing 4.4 m in front of the library."""
    step = (2*W-.95)/14
    line = [-W+.475+i*step for i in range(15)]
    y = S+.55
    for i, x in enumerate(line):
        base = LEVELS[1]-BEAM if i == 1 else -2
        m.box(x, y, base, .95, 1.1, ROOF+.04-base, stone)
        if m.detail:
            for z in LEVELS:
                if z > base:
                    m.box(x, S-.02, z-.82, .46, .05, .46, seam)
    for k, z in enumerate(LEVELS):
        a = line[2] if k == 0 else -W+.1
        b = W-.1
        m.box((a+b)/2, y, z-BEAM, b-a, .84, BEAM, stone)
        if m.detail:
            m.box((a+b)/2, S+.115, z-.70, b-a, .04, .30, shade)
        for i in range(0, 15, 2):
            m.box(line[i], (S+1+CORE)/2, z-.95, .62, CORE-S-1, .92, stone)
    # Only the west pair of top bays is glazed out to the lattice and roofed.
    z = LEVELS[2]
    a, b = -W+.45, line[2]
    ring = [(a, S+.75), (b, S+.75), (b, CORE), (a, CORE)]
    m.prism(ring, z, ROOF-.05, teal, "d2cdc2", bottom=True)
    if m.detail:
        for i in (0, 1):
            c = (line[i]+line[i+1])/2
            m.box(c, S+.71, z, .1, .08, STORY-BEAM, seam)
            m.box(c, S+.70, z+1.75, step-.95, .08, .1, seam)
    return line, step


def entrance(m, line):
    """Double-height doors beneath the bright red triangular frame."""
    y = S+.30
    red = metal("d8232c")
    a, b = (line[0]+.62, y, LEVELS[0]-.15), (line[2]-.62, y, LEVELS[0]-.15)
    top = ((line[0]+line[2])/2, y, LEVELS[1]-BEAM-.05)
    for p, q in ((a, top), (top, b), (b, a)):
        m.beam(p, q, .24, red, 5 if m.detail else 4)
    w = m.wall((line[0], CORE), (line[2], CORE))
    w.panel(w.length/2, -.2, w.length-.9, LEVELS[1]-BEAM+.2, dark, .06)
    w.panel(w.length/2, .1, w.length*.5, 2.6, warm("6f6c5e"), .09)
    if m.detail:
        for j in range(1, 6):
            w.panel(w.length*j/6, -.2, .10, LEVELS[1]-BEAM+.2, "d5d6d2", .12)
        for z in (2.75, 4.1, 5.5, 6.9):
            w.panel(w.length/2, z, w.length-.9, .10, "d5d6d2", .13)


def vault(m, side, y0, y1, r):
    """Quarter-round metal hood between a drum and the end parapet."""
    cx, n = side*28.1, 6
    arc = [(cx+side*r*cos(pi/2*i/n), ROOF+r*sin(pi/2*i/n)) for i in range(n+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        near, far = (y0, y1) if side > 0 else (y1, y0)
        m.quad((a, near, z), (a, far, z), (b, far, t), (b, near, t), silver)
        m.tri((cx, near, ROOF), (a, near, z), (b, near, t), silver)
        m.tri((cx, far, ROOF), (b, far, t), (a, far, z), silver)


def rooftop(m):
    gravel = "a3907c"
    # West drum: a cantilevered crown over a shadowed recess, with an open fan well.
    west = rounded(-28.2, -9.35, 1.6, 5.25, 3)
    well = rectangle(-17.7, -1.7, 7.6, 7.6)
    under = ROOF+2.05
    m.sides(west, under, west, DRUM, silver)
    m.cap(west, DRUM, gravel, [well[::-1]])
    m.prism(rounded(-7.5, -9.33, 1.58, 5.23, 3), ROOF, under+.02, silver, cap=False)
    m.box(-17, -.5, ROOF, 20.6, 11.1, under-ROOF+.02, "6c7478", top=False, bottom=False)
    for a, b in zip(west, west[1:]+west[:1]):          # soffit of the overhang
        m.tri((-13.3, -2.05, under), (*b, under), (*a, under), "7d8588")
    pit = DRUM-1.7
    m.sides(well[::-1], pit, well[::-1], DRUM, "4a5054")
    m.cap(well, pit, "4a5054")
    for w in m.walls(well):
        w.box(w.length/2, DRUM-.02, w.length+.5, .34, .26, "eceae2", 0)
    for y in (-3.5, .1):
        m.box(-17.7, y, pit, 3.8, 3.2, 1.1, metal("9aa3a6"), bottom=False)
        m.column(-17.7, y, pit+1.1, 1.35, .3, "3c4448", 14 if m.detail else 8)
        if m.detail:
            for k in range(3):
                m.box(-17.7, y, pit+1.42, 2.5, .26, .06, "c3c9ca", k*pi/3)
    east = rounded(15.9, -9.35, 28.25, 5.2, 3)
    m.prism(east, ROOF, DRUM-.1, silver, gravel)
    if m.detail:
        for ring, z0, top in ((west, under, DRUM), (east, ROOF, DRUM-.1)):
            for w in m.walls(ring):
                for z in (top-.16, top-1.62, top-3.1, top-4.4):
                    if z > z0+.2:
                        w.panel(w.length/2, z, w.length, .07 if z < top-.2 else .16, seam, .04)
    vault(m, -1, -5.2, 2.8, 2.75)
    vault(m, 1, -8, -.4, 2.75)
    # Precast portals and a glazed slot join the two drums.
    for y, z in ((-5, 20.5), (.5, 21.5)):
        m.box(8.75, y, z, 14.4, .75, .85, stone)
        for x in (4, 12.8):
            m.box(x, y, ROOF, .75, .7, z-ROOF, stone, top=False, bottom=False)
    ridge = 20.1
    for y0, y1 in ((-4.3, -2.25), (-.2, -2.25)):
        q = [(1.7, y0, 19.1), (15.8, y0, 19.1), (15.8, y1, ridge), (1.7, y1, ridge)]
        m.quad(*(q if y0 < y1 else [q[1], q[0], q[3], q[2]]), glass("56808f"))
        if m.detail:
            for i in range(1, 11):
                x = 1.7+14.1*i/11
                m.beam((x, y0, 19.14), (x, y1, ridge+.04), .05, "dfe3e2", 4)
    for y in (-4.3, -.2):
        m.box(8.75, y, ROOF, 14.1, .2, .58, stone, bottom=False)
    m.box(8.75, 3.2, ROOF, 9, 1.8, 1.1, shade, bottom=False)
    # Flue and vents rise above the drum roofs.
    m.column(-25.2, 3, DRUM, .42, 1.3, metal("d0d5d7"), 10 if m.detail else 6)
    for x, y in ((-9.4, 1.1), (-5.2, -3.6), (22, 2.2), (22.3, -.4)):
        m.column(x, y, DRUM-.1, .36, .75, metal("c4c8c6"), 8 if m.detail else 5)
    if m.detail:
        for x in (-10.5, -7.8):                         # small roof antennas
            m.column(x, -12.1, ROOF, .09, .9, seam, 5)
            m.box(x, -12.3, ROOF+.75, 1.25, .1, .9, "e3e4df", .35)
        rail = [(-30.7, 8), (-30.7, -19.3), (-20, -19.3)]
        for h in (.55, 1.05):
            for a, b in zip(rail, rail[1:]):
                m.wire((*a, ROOF+h), (*b, ROOF+h), .025, "aeb4b4")
        for y in range(-19, 9, 3):
            m.wire((-30.7, y, ROOF), (-30.7, y, ROOF+1.05), .025, "aeb4b4")
        for x in range(-28, -19, 3):
            m.wire((x, -19.3, ROOF), (x, -19.3, ROOF+1.05), .025, "aeb4b4")
        for x in (-24, -14, -3, 8, 18, 27):
            m.box(x, 12.5, ROOF, .7, .7, .22, "a9a69d", bottom=False)


def build(m):
    core = [(W-.36, CORE), (W-.36, N-.36), (-W+.36, N-.36), (-W+.36, CORE)]
    m.prism(core, -3, ROOF-.03, stone, "d6d1c6")
    line, step = lattice(m)
    entrance(m, line)
    back = m.wall((-W+.36, CORE), (W-.36, CORE))
    for i in range(14):
        c = (line[i]+line[i+1])/2+W-.36
        for floor in range(4):
            if i < 2 and floor != 2:
                continue                              # entrance void and roofed room
            glazing(m, back, c, step-.3, floor, 0, i, .05, .5 if floor == 0 else .95, .3)
    run = (N-.36-CORE)/4
    side_wall(m, m.wall(core[0], core[1]), 1, [run]*4)
    side_wall(m, m.wall(core[1], core[2]), 2, [(2*W-.72)/7]*7)
    side_wall(m, m.wall(core[2], core[3]), 3, [run]*4)
    rooftop(m)
    for x in (-26.8, -13.4, 0, 13.4, 26.8):
        m.light(x, CORE-2, 3.4, 5.5, "ffc27c")
